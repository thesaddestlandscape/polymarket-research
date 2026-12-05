#!/usr/bin/env python3
"""pl_sender_real.py -- ADAPTADOR REAL (NO se importa en dry-run ni en los tests de seguridad; solo `paquete_l.py --real` + fichero de confirmacion). Capa FINA sobre codigo ya revisado de la Sonda1 que va VENDORIZADO en vendor/ (sha256 en
vendor/VENDOR_HASHES.json; `pl_core.cargar_vendor` ejecuta EXACTAMENTE los bytes verificados, SIN tocar sys.path; el paquete NO importa nada de dev ni de main, ni `live_trade`, ni lee data/live/.env):
  * vendor/envio_real.py (extracto verbatim de sonda1.EnvioReal): firma local (create_order + hash EIP-712 antes del POST), get_order, cancel_order, saldo on-chain, abiertas. v3: `clase_envio` lo subclasifica (aqui, revisable) para el GTD de
    cota dura y para exigir el neg_risk de gamma.
  * vendor/vendor_main.py (GENERADO): cliente de la wallet DEDICADA (ruta fija, wallet exacta), redondeo CLOB (verbatim de live_trade, como texto), saldo on-chain por RPC publico.
  * vendor/cancel_evidencia.py (copia verbatim): canal de USUARIO del CLOB, alta/cancel_try y gate_envio. Sus avisos por Telegram (subproceso que importaria shadow_digest de main) se SUSTITUYEN por un aviso a fichero/log.
Mercados: gamma PUBLICO (solo GET), cada evento VALIDADO contra lo que el paquete supone (pl_core.verificar_mercado_gamma). NUNCA se ejecuta sin /code-review + OK final de Javi."""
import copy, glob
import os, sys, json, time, types, collections, threading
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import pl_core as C
import re

HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
VENDOR = HERE + 'vendor/'
GAMMA = 'https://gamma-api.polymarket.com'
CLOB = 'https://clob.polymarket.com'


class MercadosReal:
    """Mercados 5m de las 4 monedas (slug {coin}-updown-5m-{ini}) por gamma publico, con cache de TTL corto. Solo lectura. `get` inyectable (tests)."""
    def __init__(self, coins=('BTC', 'ETH', 'SOL', 'XRP'), get=None, ttl_s=15.0, reloj=time.time):
        self.coins = coins; self.get = get; self.ttl = ttl_s; self.reloj = reloj; self.cache = {}; self.libros = {}; self.rechazados = {}; self._sel = None

    @property
    def sel(self):
        """26-Nov (Protocol V2 por mercado): selector de version de firma. En produccion del paquete es el global del proceso (lo comparte `EnvioPaquete.poner`); con `get` inyectado (tests) uno privado que usa ese `get`."""
        if self._sel is None:
            MV = C.cargar_vendor('mercado_version', HERE)
            self._sel = MV.Selector(get=lambda u, p: self._get(u, p)) if self.get else MV.selector_global()
        return self._sel

    def _get(self, url, params, timeout=2.5):                      # v4 (hallazgo 9): timeout acotado (la seleccion de mercado ocurre con 0 vivas, pero no debe colgarse)
        if self.get: return self.get(url, params)
        import requests
        return requests.get(url, params=params, timeout=timeout).json()

    def _slug(self, coin, ini):
        slug = f'{coin.lower()}-updown-5m-{ini}'; t = self.reloj(); c = self.cache.get(slug)
        if c and t - c[0] < self.ttl: return c[1]
        r = None
        try:
            ev = self._get(f'{GAMMA}/events', {'slug': slug}); ok, why, toks, neg = C.verificar_mercado_gamma(coin, ini, ev[0] if ev else None)
            if ok:
                self.sel.resolver(ev[0]['markets'][0], ev[0])                                   # 26-Nov: version por mercado (gamma `version`/`positionIds` + CLOB `/clob-markets` `v`); ausente/discrepante => mercado RECHAZADO (no se firma)
                r = (toks, neg)
            else: self.rechazados[slug] = why
        except Exception as e: self.rechazados[slug] = f'gamma:{type(e).__name__}' if type(e).__name__ != 'ErrVersion' else f'version:{str(e)[:80]}'
        self.cache[slug] = (t, r); return r

    def mercados(self, coin=None):
        """v4 (hallazgo 9): con `coin` solo se consultan los 2 slots de ESA moneda (el orquestador pide la del slot); sin `coin`, las 4 (solo `--verificar-mercados`)."""
        ahora = self.reloj(); base = int(ahora // 300) * 300; out = []
        for c in (self.coins if coin is None else [x for x in self.coins if x == coin]):
            for k in (0, 1):
                ini = base + 300 * k; slug = f'{c.lower()}-updown-5m-{ini}'; r = self._slug(c, ini)
                if r: out.append((slug, c, ini + 300, r[0], r[1]))                 # toks = [Up, Down] VERIFICADO por etiqueta
        return out

    def libro(self, tok):
        r = self._get(f'{CLOB}/book', {'token_id': tok}, timeout=1.5)                         # v3: el libro justo antes del POST no puede tardar (hallazgo 2)
        bids = sorted(((float(x['price']), float(x['size'])) for x in r.get('bids', [])), reverse=True); asks = sorted((float(x['price']), float(x['size'])) for x in r.get('asks', []))
        return bids, asks


def leer_chrony():
    """Offset del reloj del sistema segun chrony (solo lectura de `chronyc tracking`); None si no esta disponible. Se registra en el manifiesto de un run con reloj real."""
    import subprocess
    try: out = subprocess.run(['chronyc', 'tracking'], capture_output=True, text=True, timeout=3).stdout
    except Exception: return None
    m = re.search(r'System time\s*:\s*([0-9.eE+-]+) seconds (fast|slow) of NTP time', out); n = re.search(r'Last offset\s*:\s*([+-]?[0-9.eE+-]+) seconds', out)
    if not m: return None
    g = lambda pat: (re.search(pat, out) or [None, None])[1]; f = lambda v: float(v) if v is not None else None
    # v5 (hallazgo 3): ademas del offset, el estado de sincronizacion (un chrony SIN sincronizar tambien imprime 'System time : 0.0 seconds'): se juzga en pl_core.reloj_sincronizado
    return dict(system_time_s=float(m.group(1)) * (1 if m.group(2) == 'fast' else -1), last_offset_s=float(n.group(1)) if n else None, stratum=f(g(r'Stratum\s*:\s*(\d+)')), ref_id=g(r'Reference ID\s*:\s*([0-9A-Fa-f]+)'),
                leap=(g(r'Leap status\s*:\s*(.+)') or '').strip() or None, root_dispersion_s=f(g(r'Root dispersion\s*:\s*([0-9.eE+-]+) seconds')), root_delay_s=f(g(r'Root delay\s*:\s*([0-9.eE+-]+) seconds')))


class SenderReal:
    """Interfaz de pl_sender.SenderSim sobre sonda1.EnvioReal + cancel_evidencia."""
    real = True

    def __init__(self, env, reg, res, ce, evid_dir, espera_gate_s=6.0):
        self.env, self.reg, self.res, self.ce, self.evid_dir = env, reg, res, ce, evid_dir; self.espera_gate_s = espera_gate_s; self._t_envio = {}
        self._tail = C.EvidTail(os.path.join(evid_dir, 'cancel_evid_*.jsonl*'))

    def tick(self, tok): return self.env.tick(tok)

    def preparar(self, tok):
        """Resuelve el conditionId del token y espera (hasta espera_gate_s) a que el canal de usuario este suscrito al mercado ANTES de firmar/enviar. False => no se envia (fail-closed)."""
        sel = getattr(self.env, '_selector', None)
        if sel is not None:                                                                                      # 26-Nov: la version de firma se REFRESCA aqui (0 vivas, fuera del camino caliente): la firma de `colocar` encuentra la cache vigente y no hace red; sin version verificable => no se envia
            try: sel().por_token(tok, refrescar=True)
            except Exception: return False
        try: self.res.pedir(tok)
        except Exception: pass
        ok, motivo = self.reg.gate_envio(tok, self.env, espera_s=self.espera_gate_s, fase='paquete_l')
        return ok

    def version_firma(self, tok):
        """27-Nov (L3b de SIM-L): (gamma_version, clob_v) del mercado del token, LEIDOS DE LA CACHE del selector que YA firmo la orden (`colocar` -> `por_token`): 0 llamadas de red, no toca envio/kill/firma. El selector solo guarda un InfoMercado tras contrastar gamma `version`
        con CLOB `/clob-markets` `v` (discrepancia => ErrVersion => no se firma), asi que ambos valen lo mismo por construccion; no se re-consultan por separado (eso seria una llamada nueva). Cualquier ausencia/error => (None, None): el slot simplemente no cuenta en L3b."""
        try:
            sel = getattr(self.env, '_selector', None)
            s = sel() if sel is not None else None
            if s is None: return None, None
            with s._lk: cond = s._por_tok.get(str(tok).strip()); c = s._c.get(cond) if cond else None
            v = getattr(c[1], 'version', None) if c else None
            return (v, v) if v in ('v1', 'v2') else (None, None)
        except Exception: return None, None

    def colocar(self, tok, precio, size, clave, neg_risk=None, expira_s=None):
        """Firma local (NO envia). v3: el neg_risk de gamma es OBLIGATORIO (el cliente lo contrasta y se niega a firmar si difiere) y `expira_s` fija la expiracion dura GTD."""
        if neg_risk is None: raise _pre_firma(RuntimeError('neg_risk de gamma ausente: no firmo'))                                            # ronda 12: toda excepcion previa a firmar lleva `_pre_firma` (no quema k)
        if not isinstance(expira_s, (int, float)) or expira_s < 185: raise _pre_firma(RuntimeError('orden sin GTD (expira_s >= 185 s obligatorio): no firmo (v6: no existe modo GTC)'))
        oid, signed = self.env.poner(tok, precio, size, clave, neg_risk=neg_risk, expira_s=expira_s)
        return oid, dict(oid=oid, signed=signed, tok=tok, precio=precio, gtd=bool(expira_s))

    def enviar(self, handle):
        """POST. v3 (hallazgo 8): el POST pasa por el camino `Puja.lanzar` de cancel_evidencia (hilo marcado en `CE._TL`), cuyo re-chequeo del gate es INSTANTANEO (espera_s=0.0, sin dormir): el camino 'suelto' esperaba hasta 2 s DENTRO del
        POST, lo que retrasaba cualquier cancelacion vencida y contaminaba t_send/d_red. La ESPERA real del gate ocurre en `preparar` (con 0 ordenes vivas). t0 se toma justo antes de la llamada."""
        TL = self.ce._TL; TL.env, TL.tok, TL.gate, TL.bloqueado = self.env, handle['tok'], True, False
        t0 = time.time_ns() // 1_000_000; resp = None
        try: resp = self.env.enviar(handle['signed'], gtd=bool(handle.get('gtd')))
        finally:
            t1 = time.time_ns() // 1_000_000; bloqueado = bool(getattr(TL, 'bloqueado', False)); TL.env = TL.tok = None; TL.gate = False; TL.bloqueado = False
            # v4 (hallazgo 7): el alta de cancel_evidencia se registra con el oid que DEVUELVE el servidor (el que usaran PLACEMENT/CANCELLATION del canal de usuario); sin respuesta (excepcion), con el local.
            oid_srv = C.id_servidor(resp, handle['oid']); oid_alta = oid_srv or handle['oid']
            if oid_srv and getattr(self.reg, 'avisar', None):
                try: self.reg.avisar(f'ALARMA oid del servidor {oid_srv} != oid local {handle["oid"]}: alta registrada con el del servidor')
                except Exception: pass
            if not bloqueado: self.reg.alta(types.SimpleNamespace(oid=oid_alta, slug=None, tok=handle['tok'], precio=handle['precio'], t_envio=t0, t_ack=t1))        # un envio bloqueado por el gate NO es un alta: nada salio
        return resp

    def estado(self, oid): return self.env.estado(oid)
    def cancelar(self, oid): return self.env.cancelar(oid)
    def saldo(self): return self.env.saldo()
    def abiertas_todas(self): return self.env.abiertas_todas()

    def chrony(self): return leer_chrony()

    def fills_push(self):
        """Rellenos de nuestras ordenes que el canal de usuario ya escribio (lectura LOCAL de los JSONL del escritor; sin red). El escritor tiene un retraso de volcado de fracciones de segundo."""
        return self._tail.sondear()

    def anclas(self, filas):
        """v7 (hallazgo 10): UNA sola lectura de los cancel_evid por lote (espera 1,5 s y volcado del escritor). Devuelve (total, por_moneda, eventos, ilegibles): el orquestador reutiliza los eventos en el informe final (sin releer)."""
        time.sleep(1.5)
        try: self.reg.w.vaciar(timeout=5.0)
        except Exception: pass
        ev, ileg = C.leer_evid(os.path.join(self.evid_dir, 'cancel_evid_*.jsonl*')); tot, por = C.anclas_de_eventos(ev, filas)
        return tot, por, ev, ileg

    def cerrar(self):
        try: self.reg.w.cerrar()
        except Exception: pass


def _pre_firma(e):
    """Marca la excepcion `e` como lanzada ANTES de firmar (`post_slot` no quema el k de la tabla de tamanos por ella)."""
    try: e._pre_firma = True
    except Exception: pass
    return e


def clase_envio(ER):
    """Subclase REVISABLE de vendor/envio_real.EnvioReal (el extracto verbatim no se edita). v3: (a) `poner` exige el neg_risk de gamma y lo contrasta con el del cliente (hallazgo 10); (b) `expira_s` -> expiracion GTD (hallazgo 3: cota dura de vida
    en el exchange; en el struct EIP-712 V2 la expiracion NO entra, asi que el orderID local no cambia); (c) `enviar` manda SIEMPRE GTD post-only: v6, sin modo GTC (sin expiracion `poner` y `enviar` lanzan). NO verificado contra el CLOB real: si rechazara GTD+post-only
    saldria 'rechazo' => BLOCKED tras 2 rechazos y SIN gasto (fail-safe)."""
    class EnvioPaquete(ER.EnvioReal):
        def _selector(self):
            """26-Nov: el selector de version (el MISMO que usa `MercadosReal`); en tests se inyecta como `_sel`."""
            return self.__dict__.get('_sel') or C.cargar_vendor('mercado_version', HERE).selector_global()

        def poner(self, tok, precio, size, clave, neg_risk=None, expira_s=None):
            """Envoltorio (ronda 11): marca con `e._pre_firma = True` toda excepcion lanzada ANTES de `create_order` (neg_risk dudoso, ErrVersion, parametros): `post_slot` NO quema el k de la tabla de tamanos por ellas (un error previo a firmar no dice nada del tamano). Ver `_poner`."""
            est = {'firmando': False}
            try: return self._poner(tok, precio, size, clave, neg_risk, expira_s, est)
            except Exception as e:
                if not est['firmando']: _pre_firma(e)
                raise

        def _poner(self, tok, precio, size, clave, neg_risk, expira_s, est):
            """Firma LOCAL (no envia), SIN llamadas de red nuevas (ronda 9: nada de relecturas dentro de la ventana t_dec..t_send; solo lo que ya hacia v24: caches del selector y del cliente).
            Errores: (a) `C.ErrImportesFirma` (importes firmados != esperados) y `C.ErrFirmador` (tokenId/position_id firmado ajeno) = firmador roto DETERMINISTA: `post_slot` bloquea el run (BLOCKED al primero). (b) `C.ErrFirmadorDudoso` (neg_risk gamma != selector o != cliente en v1; 'token_no_pertenece_al_mercado'): posible cache vieja; `post_slot` SALTA el slot (como v24), cuenta y alerta, nunca bloquea. (c) el resto de ErrVersion/RuntimeError: transitorios, saltan el slot.
            v26: precio y size se ajustan a centimos (`round(x, 2)`) y ESE numero es el que se firma y el que da los importes esperados (`C.importes_esperados`); un valor de verdad sub-centimo se rechaza antes de firmar. SOLO admite tick 0,01 (precio en centimos enteros): otro tick => Invariante/ErrImportesFirma."""
            from py_clob_client_v2 import OrderArgsV2, PartialCreateOrderOptions
            MV = C.cargar_vendor('mercado_version', HERE)
            if neg_risk is None: raise RuntimeError('neg_risk de gamma ausente: no firmo')
            if not expira_s: raise RuntimeError('sin expiracion GTD: no firmo (v6: no existe modo GTC)')
            def _det(e):                                                                                  # ErrVersion 'token_no_pertenece_al_mercado' puede venir de una cache vieja de gamma => DUDOSO (sin red aqui); el resto de ErrVersion se propaga (transitorio: salta el slot)
                return C.ErrFirmadorDudoso(f'token_no_pertenece_al_mercado: {tok}') if str(e) == 'token_no_pertenece_al_mercado' else e
            try: info = self._selector().por_token(tok)                                                   # 26-Nov: version del MERCADO (como v24: cache del selector; ErrVersion = falta/error/discrepancia => no firmo). Ronda 9: SIN relecturas de red dentro de poner (ventana t_dec..t_send)
            except MV.ErrVersion as e: raise _det(e)
            if bool(neg_risk) != info.neg_risk: raise C.ErrFirmadorDudoso(f'neg_risk de gamma ({bool(neg_risk)}) != selector de version ({info.neg_risk}): cache posiblemente vieja, salto el slot')
            if info.version == 'v1':
                nr = self._neg_risk(tok)                                                                  # v1: como v24 (neg_risk del cliente, cache del SDK) contrastado con gamma
                if bool(neg_risk) != bool(nr): raise C.ErrFirmadorDudoso(f'neg_risk del mercado (gamma {bool(neg_risk)}) != cliente ({bool(nr)}): cache posiblemente vieja, salto el slot')
            else: nr = False                                                                              # v2: ExchangeV3, sin variante neg-risk (el selector ya rechazo v2+negRisk)
            exp = int(time.time()) + int(expira_s)                                                        # el orquestador exige chrony legible y |offset| <= 1 s ANTES de cada lote (v4, hallazgo 4)
            try: em, et = C.importes_esperados(precio, size)                                           # v26: los importes esperados se calculan ANTES de firmar sobre el valor ajustado a centimos; un Invariante (sub-centimo / no entero) = parametros rotos => ErrImportesFirma (BLOCKED al primero)
            except C.Invariante as e: raise C.ErrImportesFirma(f'importes esperados no calculables para precio={precio} size={size}: {e}')
            try: args = MV.args_orden(info, OrderArgsV2, tok, round(float(precio), 2), round(float(size), 2), 'BUY', expiration=exp)
            except MV.ErrVersion as e: raise _det(e)
            est['firmando'] = True
            signed = self.cli.create_order(args, PartialCreateOrderOptions(neg_risk=bool(nr)))      # v26: se FIRMA el mismo numero (en centimos) del que salen los esperados (5.069999999999999 -> 5.07)
            gm, gt = getattr(signed, 'makerAmount', None), getattr(signed, 'takerAmount', None)       # v24/v25: los importes FIRMADOS deben ser exactamente los esperados para ESE size (TODOS, tambien 5,0); el SDK sin parche de redondeo falla en 5,02/5,06/5,10; si no, NO se envia
            if gm is None or gt is None or str(gm) != em or str(gt) != et: raise C.ErrImportesFirma(f'importes firmados ({gm},{gt}) != esperados ({em},{et}) para size {size}: no envio')
            if str(getattr(signed, 'tokenId', '')) != str(tok): raise C.ErrFirmador(f'la orden firmada no lleva el {"token_id" if info.version == "v1" else "position_id"} del mercado ({info.version}): no envio')       # v26 (ronda 6): tambien en v1 (args_orden usa token_id)
            if info.version == 'v1': return self.M.hash_orden(signed, bool(nr)), signed
            return MV.hash_orden(signed, info), signed                                                    # v2: hash contra ExchangeV3 / dominio "3"

        def enviar(self, signed, gtd=False):
            from py_clob_client_v2 import OrderType
            if not gtd: raise RuntimeError('orden sin GTD: no envio (v6: no existe modo GTC)')
            return self.cli.post_order(signed, OrderType.GTD, post_only=True)

        def abiertas_todas(self):
            """v5 (hallazgo 4): get_open_orders SIN filtro de asset (toda la wallet), todas las paginas; None si ilegible/paginacion no garantizada. (El `abiertas(tok)` verbatim filtra por token y no se usa.)"""
            from py_clob_client_v2 import OpenOrderParams
            try:
                res = self.cli.get_open_orders(OpenOrderParams(), only_first_page=False)
                if not isinstance(res, list) or not all(isinstance(o, dict) for o in res): return None
                return [str(o.get('id') or '') for o in res]
            except Exception: return None
    return EnvioPaquete


def aviso_a_fichero(evid_dir):
    """Sustituye `Registro.avisar` (que lanzaba un subproceso con `shadow_digest` de main = codigo fuera de codigo_sha): el aviso queda en run.log (via stderr) y en ALERTA_paquete_l.txt."""
    def avisar(msg):
        try:
            print(f'ALERTA registro: {msg}', file=sys.stderr, flush=True)
            with open(os.path.join(evid_dir, 'ALERTA_paquete_l.txt'), 'a') as f: f.write(f'{time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())} {msg}\n')
        except Exception: pass
    return avisar


def cargar_env(cfg):
    """v5 (hallazgo 9): UNICO camino que usan `construir` (envio real) y `preflight`: vendor verificado por hash, wallet del vendor == cfg.wallet, cliente dedicado (fail-closed: sys.exit si la wallet de deposito no es exactamente la autorizada
    o si comparte credenciales con produccion) y wallet del cliente == cfg.wallet. Devuelve (env, CE). TODO se carga de vendor/ con `C.cargar_vendor` (sys.path intacto); jamas de dev ni de main."""
    ok, mal = C.verificar_vendor(HERE)
    if not ok: sys.exit(f'vendor/ alterado o incompleto ({mal}): NO envio (regenerar con vendor/regenerar_vendor.py y re-revisar)')
    MV = C.cargar_vendor('mercado_version', HERE); MV.cargar_sdk(VENDOR + 'sdk122', C.hashes_sdk(HERE))                      # 26-Nov: py_clob_client_v2 1.2.2 vendorizado (hash verificado, aislado del venv de produccion) ANTES de que nada importe el SDK
    V = C.cargar_vendor('vendor_main', HERE); ER = C.cargar_vendor('envio_real', HERE); CE = C.cargar_vendor('cancel_evidencia', HERE); C.cargar_vendor('plan_paquete_l', HERE)
    if V.WALLET_DEDICADA.lower() != cfg.wallet.lower(): sys.exit('vendor_main.WALLET_DEDICADA != cfg.wallet: NO envio')
    env = clase_envio(ER)()
    wallet = str(getattr(env, 'wallet', '') or '')
    if wallet.lower() != cfg.wallet.lower(): sys.exit(f'wallet del cliente ({wallet}) != wallet dedicada autorizada ({cfg.wallet}): NO envio')
    return env, CE


def armar_envio(cfg, evid_dir, env=None, ce=None):
    """v18 (C): UNICO constructor de la ruta de envio (cliente dedicado + registro/escritor de cancel_evidencia + canal de usuario + SenderReal). Lo usan `construir` (run real) y `preflight` (misma clase y mismo constructor, sin rama distinta): el preflight pasa su `env` ya blindado contra POST. Fail-closed (sys.exit) si el canal no queda adjuntado. Devuelve (sender, env, reg)."""
    if env is None: env, CE = cargar_env(cfg)
    else:
        ok, mal = C.verificar_vendor(HERE)
        if not ok: sys.exit(f'vendor/ alterado o incompleto ({mal}): NO envio')
        CE = ce or C.cargar_vendor('cancel_evidencia', HERE)
    os.makedirs(evid_dir, exist_ok=True)
    reg = CE.Registro(CE.Escritor(evid_dir)); res = CE.Resolutor(reg); reg.resolutor = res; reg.avisar = aviso_a_fichero(evid_dir)
    CE.adjuntar_env(env, reg, markets=(), canal=True, resolutor=res, modo_markets='lista')           # modo explicito: no se lee SONDA1_CANCEL_EVIDENCIA_MARKETS del entorno
    if not getattr(env, '_cancel_evid', False) or reg.canal is None: sys.exit('canal de usuario NO adjuntado: NO envio')
    return SenderReal(env, reg, res, CE, evid_dir), env, reg


def construir(cfg, evid_dir):
    """Devuelve (sender, mercados, libro_fn). Fail-closed. v8 (hallazgo 8): UNA sola via de anclas en real (`sender.anclas(filas)`); sin anclas_directas/por_fn. v18: el armado es `armar_envio` (compartido con el preflight)."""
    sender, _env, _reg = armar_envio(cfg, evid_dir); mercados = MercadosReal()
    return sender, mercados, mercados.libro


# ------------------------------------------------------------------------------------------------ PREFLIGHT (R1, 12-Nov): SOLO LECTURA, jamas un POST
def _prohibido(*a, **k): raise AssertionError('PREFLIGHT: envio PROHIBIDO (modo solo lectura)')


def _esperado_orden(precio, size, tok, wallet, exp_aprox, ahora):
    """Forma esperada de una orden V2 BUY a `precio` de `size` acciones, firmada por la wallet dedicada (POLY_1271 = 3): importes en micro-unidades (6 decimales)."""
    em, et = C.importes_esperados(precio, size)                                                   # v25: UNA sola formula (pl_core), Decimal exacto
    return dict(makerAmount=em, takerAmount=et, tokenId=str(tok), maker=wallet.lower(), signatureType=3, exp_min=int(ahora) + exp_aprox - 5, exp_max=int(ahora) + exp_aprox + 5)


def comprobar_orden_firmada(signed, oid, esperado):
    """Compara la orden firmada LOCALMENTE (sin enviar) con la forma esperada; devuelve {comprobacion: bool}. No imprime ni devuelve ninguna clave/firma (solo booleanos)."""
    g = lambda n: getattr(signed, n, None)
    side = g('side'); side_ok = str(getattr(side, 'name', side)).upper().endswith('BUY') or side in (0, '0')
    try: exp = int(g('expiration'))
    except (TypeError, ValueError): exp = -1
    try: st = int(getattr(g('signatureType'), 'value', g('signatureType')))
    except (TypeError, ValueError): st = -1
    oid_s = str(oid or '')
    return dict(importe_maker=str(g('makerAmount')) == esperado['makerAmount'], importe_taker=str(g('takerAmount')) == esperado['takerAmount'], token=str(g('tokenId')) == esperado['tokenId'],
                lado_buy=side_ok, maker_es_wallet_dedicada=str(g('maker') or '').lower() == esperado['maker'], signature_type_1271=(st == esperado['signatureType']),
                expiracion_en_rango=(esperado['exp_min'] <= exp <= esperado['exp_max']), firma_presente=bool(g('signature')),
                hash_formato_32_bytes=bool(re.fullmatch(r'0x[0-9a-fA-F]{64}', oid_s)))


def _tam_dir(d):
    """Tamano total y mtime_ns maximo de los ficheros de `d` (para comprobar que el escritor VUELCA: tiene que CRECER entre antes y despues)."""
    tot = 0; mt = 0
    for f in glob.glob(os.path.join(d, 'cancel_evid_*.jsonl*')):
        try: st = os.stat(f); tot += st.st_size; mt = max(mt, st.st_mtime_ns)
        except OSError: pass
    return tot, mt


def _sonda_en_dir(d, marca):
    """v20: True si la marca de la sonda aparece en algun fichero cancel_evid_* (texto plano o .gz); errores de lectura => False (fail-closed)."""
    import gzip
    for f in glob.glob(os.path.join(d, 'cancel_evid_*.jsonl*')):
        try:
            op = gzip.open if f.endswith('.gz') else open
            with op(f, 'rb') as fh:
                if marca.encode() in fh.read(): return True
        except (OSError, EOFError): continue          # .gz aun abierto/truncado: se sigue con el resto
    return False


def _verificar_canal(cfg, env, ce, toks_up, evid_dir, timeout_s):
    """v18 (C) / v19 (2,3,4): (2) el directorio de evidencia es NUEVO (creacion exclusiva) y escribible, y el escritor VUELCA: el tamano total de cancel_evid_* CRECE tras `reg.evento('preflight_sonda')` + vaciar (un fichero viejo no da verde);
    (1) con `armar_envio` (MISMO constructor que el run real) el canal de usuario se conecta y queda SUSCRITO a los 4 mercados 5m vigentes (`SenderReal.preparar` = gate_envio fail-closed). TODO (armado, preparar x tokens, vaciar) corre en un hilo
    daemon y el llamador hace `join(timeout_s)` como LIMITE DURO TOTAL: al vencer => ok=False, error='timeout_canal' y el hilo queda en segundo plano. Solo lectura: no firma ni envia (el `env` llega con el envio anulado por `_prohibido`).
    El gate NO deja rastro en produccion: avisos anulados, `envio_bloqueado` (evento y fichero) suprimidos y el estado `_bloq` del registro se RESTAURA siempre; los fallos de cierre se reportan (`cierre_error`) y impiden ok. Solo booleanos/motivos."""
    R = dict(ok=False, evid_escribible=False, escritor_vuelca=False, suscrito={}, error=None, cierre_error=[]); H = dict(reg=None, bloq0=None)
    try:
        os.makedirs(evid_dir, exist_ok=False); sonda = os.path.join(evid_dir, '.preflight_escritura'); open(sonda, 'w').write('x'); os.unlink(sonda); R['evid_escribible'] = True
    except OSError as e: R['error'] = f'directorio de evidencia NO escribible/no nuevo: {type(e).__name__}'; return R
    fin = time.monotonic() + timeout_s; H['cancelado'] = False
    def restaurar_bloq():
        reg = H['reg']; b0 = H['bloq0']
        if reg is None or b0 is None: return
        try:
            with reg._gl: reg._bloq.clear(); reg._bloq.update(copy.deepcopy(b0))
        except Exception as e: R['cierre_error'].append(f'restaurar_bloq: {type(e).__name__}: {str(e)[:60]}')
    def cerrar():
        reg = H['reg']
        if reg is None: return
        try:
            if getattr(reg, 'canal', None) is not None: reg.canal.parar()
        except BaseException as e: R['cierre_error'].append(f'canal.parar: {type(e).__name__}: {str(e)[:60]}')
        try: reg.w.cerrar()
        except BaseException as e: R['cierre_error'].append(f'w.cerrar: {type(e).__name__}: {str(e)[:60]}')
    def trabajo():
        try:
            sender, _env, reg = armar_envio(cfg, evid_dir, env=env, ce=ce); H['reg'] = reg
            if H['cancelado']: return                                                                                    # v20 (review 17, 3): el llamador ya se fue por timeout: este hilo cierra lo que armo (finally) sin tocar nada mas
            with reg._gl: H['bloq0'] = copy.deepcopy(reg._bloq)
            reg.avisar = lambda msg: None; reg._guardar_bloq = lambda copia: None; ev0 = reg.evento
            reg.evento = lambda kind, **kw: None if kind == 'envio_bloqueado' else ev0(kind, **kw)                      # el preflight no emite `envio_bloqueado` ni avisos
            reg.w.vaciar(timeout=max(0.0, min(2.0, fin - time.monotonic()))); antes = _tam_dir(evid_dir); marca = f'preflight_sonda_{time.time_ns()}'             # v20 (review 17, 2): vaciar ANTES de medir (los eventos del armado no cuentan) y exigir la SONDA concreta en el contenido
            reg.evento('preflight_sonda', n=1, marca=marca); reg.w.vaciar(timeout=max(0.0, min(2.0, fin - time.monotonic()))); despues = _tam_dir(evid_dir)
            R['escritor_vuelca'] = despues[0] > antes[0] and _sonda_en_dir(evid_dir, marca) and not getattr(reg.w, 'errores', 0)
            for coin, _lado, tok in toks_up:
                sender.espera_gate_s = max(0.0, fin - time.monotonic()); R['suscrito'][coin] = bool(sender.preparar(tok))
            R['ok'] = bool(R['evid_escribible'] and R['escritor_vuelca'] and len(R['suscrito']) == len(C.COINS) and all(R['suscrito'].values()))
        except SystemExit as e: R['error'] = f'canal NO armado: {str(e)[:120]}'
        except BaseException as e: R['error'] = f'{type(e).__name__}: {str(e)[:120]}'
        finally:
            if not H['cancelado']: restaurar_bloq()                                                                   # tras timeout el llamador ya restauro: no competir por _bloq
            cerrar()
            if R['cierre_error'] and not H['cancelado']: R['ok'] = False
    h = threading.Thread(target=trabajo, daemon=True, name='preflight_canal'); h.start(); h.join(timeout_s)
    if h.is_alive():
        H['cancelado'] = True; out = dict(R, suscrito=dict(R['suscrito']), cierre_error=list(R['cierre_error']), ok=False, error='timeout_canal'); restaurar_bloq()
        reg = H['reg']                                                                                                 # v20 (review 17, 3): si ya habia canal/escritor se cierran AQUI tambien (canal.parar + w.cerrar); si el hilo sigue dentro de armar_envio, cierra el al volver (flag cancelado)
        if reg is not None:
            try:
                if getattr(reg, 'canal', None) is not None: reg.canal.parar()
            except BaseException as e: out['cierre_error'].append(f'canal.parar: {type(e).__name__}: {str(e)[:60]}')
            try: reg.w.cerrar()
            except BaseException as e: out['cierre_error'].append(f'w.cerrar: {type(e).__name__}: {str(e)[:60]}')
        return out
    out = dict(R, suscrito=dict(R['suscrito']), cierre_error=list(R['cierre_error']))
    if out['cierre_error']: out['ok'] = False
    return out


def preflight(cfg, autenticado=True, get=None, env_factory=None, chrony=None, ahora=time.time, evid_dir=None, ce=None, canal_check=True, canal_timeout_s=8.0):
    """Comprobacion SOLO LECTURA (R1). NUNCA envia: antes de tocar nada `enviar`/`post_order` del cliente se sustituyen por una funcion que lanza.
    A) PUBLICO (sin credenciales): por moneda (BTC/ETH/SOL/XRP) el mercado 5m (el de mas vida) por gamma + las mismas validaciones del envio real, y GET /book de sus 2 tokens: tick_size 0,01, min_order_size <= 5, neg_risk == gamma, el libro (asks/bids) se
       informa como `operable_ahora` sin ser requisito.
    B) AUTENTICADO (`autenticado=True`; lee el fichero de credenciales de la wallet DEDICADA en `cliente_dedicado`; wallet exacta, credenciales != produccion): API creds derivadas == las del fichero (GET /auth/derive-api-key, firma L1 de autenticacion),
       saldo on-chain (GET RPC), open orders de TODA la wallet sin filtro de asset (GET autenticado: [] esperado), reloj (chrony SINCRONIZADO: leap Normal, stratum 1-9, ref id externo (!= 0, offset y root dispersion acotados) y UNA orden de prueba firmada EN LOCAL (no se envia) cuya forma se compara con lo esperado.
       NOTA (v5, hallazgo 8): el hash EIP-712 local NO se valida aqui contra nada independiente (recalcularlo con la misma funcion seria tautologico): solo se comprueba su FORMATO (32 bytes). Se valida de verdad en el 1.er POST real: el orderID que devuelve el servidor debe ser el hash local (si no, alarma + BLOCKED, hallazgo 7 v4).
    Devuelve dict `ok` + secciones; solo booleanos/cifras/ids publicos (ninguna clave, secreto ni firma)."""
    R = dict(ok=False, version=C.VERSION, ts_utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(ahora())), monedas={}, autenticado=None, errores=[])
    mk = MercadosReal(get=get, reloj=ahora); fallos = R['errores']; tokens = []; neg_de = {}; vinfo_de = {}; ok_de = {}
    for c in C.COINS:
        info = dict(mercado=None, tokens=[], ok=False)
        try: ms = mk.mercados(c)
        except Exception as e: ms = []; fallos.append(f'{c}: gamma {type(e).__name__}')
        if not ms: fallos.append(f'{c}: sin mercado 5m verificado ({list(mk.rechazados.values())[-2:]})'); R['monedas'][c] = info; continue
        slug, coin, fin, toks, neg = max(ms, key=lambda m: m[2]); info['mercado'] = slug; info['neg_risk_gamma'] = neg; ok_c = True
        try: vinfo = mk.sel.por_token(toks[0]); info.update(version=vinfo.version, version_clob=vinfo.version, exchange=vinfo.exchange, dominio_version=vinfo.dominio_version, usa_position_id=vinfo.usa_position_id, position_ids_son_los_token_ids=(vinfo.usa_position_id or None))        # 26-Nov: ya verificadas (gamma version/positionIds + CLOB v) al aceptar el mercado
        except Exception as e: vinfo = None; ok_c = False; fallos.append(f'{c}: version de firma no verificable ({type(e).__name__}: {str(e)[:80]})')                  # el de MAS vida (el 5m actual puede estar ya decidido: ask 0,01 sin bids)
        for lado, tok in zip(('Up', 'Down'), toks):
            t = dict(lado=lado, token_fin=str(tok)[-8:])
            try:
                r = mk._get(f'{CLOB}/book', {'token_id': tok}, timeout=2.5)
                bids = [float(x['price']) for x in r.get('bids', [])]; asks = [float(x['price']) for x in r.get('asks', [])]
                t.update(tick_size=str(r.get('tick_size')), min_order_size=str(r.get('min_order_size')), neg_risk_book=r.get('neg_risk'), version=r.get('version'), n_bids=len(bids), n_asks=len(asks), mejor_ask=(min(asks) if asks else None), mejor_bid=(max(bids) if bids else None))
                t['ok'] = (abs(float(r.get('tick_size')) - 0.01) < 1e-9 and float(r.get('min_order_size')) <= cfg.size + 1e-9 and isinstance(r.get('neg_risk'), bool) and r.get('neg_risk') == neg)                      # DURO: tick/minsize/neg_risk. El estado del libro es INFORMATIVO (operable_ahora): cambia cada segundo
                if vinfo is not None:
                    ok_vl, mot_vl = C.cargar_vendor('mercado_version', HERE).comprobar_libro(vinfo, r); t['version_libro'] = r.get('version'); t['version_libro_ok'] = ok_vl
                    t['ok'] = bool(t['ok'] and ok_vl)                                                            # 26-Nov: el libro de un token v2 debe declarar version v2 (y uno v1 no declarar otra)
                t['operable_ahora'] = bool(asks) and min(asks) >= cfg.ask_min - 1e-9 and bool(bids) and max(bids) >= cfg.bid_min_lejos - 1e-9
            except Exception as e: t['ok'] = False; t['error'] = f'{type(e).__name__}: {str(e)[:80]}'
            if not t['ok']: fallos.append(f'{c} {lado}: libro/tick/minsize/neg_risk no valido {t}'); ok_c = False
            info['tokens'].append(t); tokens.append((c, lado, tok)); neg_de[tok] = neg; vinfo_de[tok] = vinfo; ok_de[tok] = bool(t['ok'])
        info['ok'] = ok_c; R['monedas'][c] = info
    pub_ok = all(v.get('ok') for v in R['monedas'].values()) and len(R['monedas']) == len(C.COINS)
    if not autenticado: R['ok'] = bool(pub_ok); return R
    A = R['autenticado'] = dict(ok=False); ch = (chrony or leer_chrony)(); A['reloj_chrony'] = ch if isinstance(ch, dict) else None; A['reloj_ok'] = C.reloj_sincronizado(ch, cfg)       # v5 (R3): sincronizado de verdad, no solo offset 0
    ce_box = []
    def _fac_real(c): e_, ce_ = cargar_env(c); ce_box.append(ce_); return e_
    try:
        env = (env_factory or _fac_real)(cfg)
    except SystemExit as e: A['error'] = f'cliente_dedicado se nego a arrancar: {str(e)[:160]}'; fallos.append(A['error']); return R
    except Exception as e: A['error'] = f'cliente: {type(e).__name__}: {str(e)[:120]}'; fallos.append(A['error']); return R
    env.enviar = _prohibido                                                                       # ANTES de cualquier otra cosa: imposible hacer un POST desde aqui
    if getattr(env, 'cli', None) is not None:
        for n in ('post_order', 'post_orders', 'create_and_post_order', 'create_and_post_market_order'): setattr(env.cli, n, _prohibido)
    A['wallet_es_la_dedicada'] = str(getattr(env, 'wallet', '') or '').lower() == cfg.wallet.lower()
    try:                                                                                          # credenciales API: las derivadas de la clave == las del fichero
        d = env.cli.derive_api_key(); c0 = env.cli.creds; A['api_creds_derivadas_coinciden'] = bool(d.api_key == c0.api_key and d.api_secret == c0.api_secret and d.api_passphrase == c0.api_passphrase)
    except Exception as e: A['api_creds_derivadas_coinciden'] = False; A['error_derive'] = f'{type(e).__name__}: {str(e)[:100]}'
    try: sal = env.saldo(); A['saldo_onchain_usd'] = sal; A['saldo_dentro_de_lo_autorizado'] = isinstance(sal, (int, float)) and cfg.max_simultaneas * cfg.coste_orden - 1e-9 <= sal <= cfg.saldo_autorizado + 0.05           # v6 (hallazgo 8): ademas del tope, el minimo para sostener las 12 vivas a la vez (12 x 0,05 = 0,60 $)
    except Exception as e: A['saldo_dentro_de_lo_autorizado'] = False; A['error_saldo'] = f'{type(e).__name__}: {str(e)[:100]}'
    try: ab = env.abiertas_todas()                                                                # v5 (hallazgo 4): TODA la wallet, sin filtro de asset
    except Exception: ab = None
    A['open_orders_total'] = len(ab) if isinstance(ab, list) else None; A['open_orders_legibles_y_vacias'] = isinstance(ab, list) and not ab
    if tokens:                                                                                    # orden de prueba EN LOCAL (no se envia): token BTC Up
        tok = tokens[0][2]; nr = neg_de[tok]; t0 = ahora()
        try:
            oid, signed = env.poner(tok, cfg.precio, cfg.size, 'preflight', neg_risk=nr, expira_s=cfg.gtd_expira_s)
            A['orden_firmada_local'] = comprobar_orden_firmada(signed, oid, _esperado_orden(cfg.precio, cfg.size, tok, cfg.wallet, cfg.gtd_expira_s, t0))
        except Exception as e: A['orden_firmada_local'] = dict(error=f'{type(e).__name__}: {str(e)[:120]}')
    v2t = [t for t in tokens if (vinfo_de.get(t[2]) is not None and vinfo_de[t[2]].version == 'v2')][:1]                       # 26-Nov: ademas de la primera orden de prueba, UNA firmada en local de un mercado v2 (si lo hay): dominio ExchangeV3/"3" y position_id
    if v2t:
        tok2 = v2t[0][2]; vi2 = vinfo_de[tok2]; t0 = ahora()
        try:
            oid2, signed2 = env.poner(tok2, cfg.precio, cfg.size, 'preflight_v2', neg_risk=neg_de[tok2], expira_s=cfg.gtd_expira_s)
            comp2 = comprobar_orden_firmada(signed2, oid2, _esperado_orden(cfg.precio, cfg.size, tok2, cfg.wallet, cfg.gtd_expira_s, t0)); MV = C.cargar_vendor('mercado_version', HERE); td = MV.typed_data(signed2, vi2)['domain']
            comp2['dominio_exchange_v3_version_3'] = bool(td['verifyingContract'].lower() == MV.EXCHANGE_V3.lower() and td['version'] == '3'); comp2['hash_local_coincide_con_dominio_v3'] = bool(oid2 == MV.hash_orden(signed2, vi2))
            A['orden_firmada_local_v2'] = comp2
        except Exception as e: A['orden_firmada_local_v2'] = dict(error=f'{type(e).__name__}: {str(e)[:120]}')
    if cfg.firma_tamano and tokens:                                                               # v25/v26 (review): con firma de tamano el preflight EJERCE la guarda de importes: firma en LOCAL (sin enviar) por MERCADO (un token de muestra por (VERSION, neg_risk) presente, con version verificada y libro/tick ok) TODOS los tamanos de la tabla configurada (incluidos los malos conocidos del SDK sin parche 5,02/5,06/5,10)
        tabla_c = {int(round(z * 100)) for z in C.sizes_firma(cfg)}; tams = [c / 100 for c in sorted(tabla_c)]                                                      # v26: la tabla COMPLETA (249 tamanos) sobre la muestra de cada version: solo firma local, sin red ni POST
        pares = sorted({(vinfo_de[t_[2]].version, bool(neg_de[t_[2]])) for t_ in tokens if vinfo_de.get(t_[2]) is not None}); A['firma_tamano_local'] = {}; A['error_firma_tamano'] = {}                  # una muestra por (version, neg_risk) presentes
        if not pares: A['firma_tamano_local']['sin_muestra'] = {'sin_muestra_verificada': False}
        for ver0, nr0 in pares:
            ver = ver0 if not nr0 else f'{ver0}+neg_risk'
            mu = next((t_[2] for t_ in tokens if vinfo_de.get(t_[2]) is not None and vinfo_de[t_[2]].version == ver0 and bool(neg_de[t_[2]]) == nr0 and ok_de.get(t_[2])), None)
            if mu is None: A['firma_tamano_local'][ver] = {'sin_muestra_valida': False}; fallos.append(f'firma_tamano: {ver} no tiene ningun token de muestra con version y libro verificados'); continue
            nr = neg_de[mu]; ft = A['firma_tamano_local'][ver] = {}
            for z in tams:
                try:
                    oid_z, signed_z = env.poner(mu, cfg.precio, z, 'preflight_firma', neg_risk=nr, expira_s=cfg.gtd_expira_s); em, et = C.importes_esperados(cfg.precio, z)
                    ft[f'{z:.2f}'] = bool(str(getattr(signed_z, 'makerAmount', None)) == em and str(getattr(signed_z, 'takerAmount', None)) == et)       # `poner` real ya lanza ErrImportesFirma si no cuadran; esta comprobacion es defensa en profundidad para un `env_factory` distinto
                    if not ft[f'{z:.2f}']: A['error_firma_tamano'][f'{ver}:{z:.2f}'] = 'importes firmados != esperados (comprobacion del preflight)'
                except Exception as e:
                    ft[f'{z:.2f}'] = False; A['error_firma_tamano'][f'{ver}:{z:.2f}'] = f'{type(e).__name__}: {str(e)[:120]}'      # un error por (mercado, tamano): no se sobrescriben
                    if isinstance(e, C.ErrFirmadorDudoso) or (isinstance(e, C.ErrFirmador) and not isinstance(e, C.ErrImportesFirma)):    # ronda 9-10: ErrFirmadorDudoso o un ErrFirmador que NO sea de importes (p. ej. tokenId ajeno) corta el par; ErrImportesFirma SIGUE recorriendo los tamanos. Ronda 8: firmador/mercado incoherente = DETERMINISTA: el resto de tamanos de ESTE par fallaria igual; se corta (y no se repite la red por cada tamano)
                        A['error_firma_tamano'][f'{ver}:resto'] = f'omitidos {len(tams) - len(ft)} tamanos tras el primer ErrFirmador/ErrFirmadorDudoso'; break
    elif cfg.firma_tamano: A['firma_tamano_local'] = {'sin_tokens': {'sin_tokens': False}}
    ftl = A.get('firma_tamano_local'); ftl_ok = (not cfg.firma_tamano) or (isinstance(ftl, dict) and bool(ftl) and all(isinstance(d, dict) and bool(d) and all(v is True for v in d.values()) for d in ftl.values()))
    if not A.get('error_firma_tamano'): A.pop('error_firma_tamano', None)
    f = A.get('orden_firmada_local') or {}; f2 = A.get('orden_firmada_local_v2', True)
    if canal_check:                                                                               # v18 (C): canal de usuario REAL suscrito, directorio de evidencia escribible y escritor que vuelca (SOLO LECTURA, sin POST)
        A['canal'] = _verificar_canal(cfg, env, ce or (ce_box[0] if ce_box else None), [t for t in tokens if t[1] == 'Up'], evid_dir or os.path.join(C.OUT_BASE, 'preflight', 'cancel_evid_' + time.strftime('%Y%m%dT%H%M%SZ', time.gmtime(ahora())) + f'_{time.time_ns()}'), canal_timeout_s)
    if canal_check and (A.get('canal') or {}).get('cierre_error'): fallos.extend(f'canal.cierre: {x}' for x in A['canal']['cierre_error'])
    A['ok'] = bool(A['wallet_es_la_dedicada'] and A.get('api_creds_derivadas_coinciden') and A.get('saldo_dentro_de_lo_autorizado') and A['open_orders_legibles_y_vacias'] and A['reloj_ok'] and f and all(v is True for v in f.values()) and (f2 is True or (isinstance(f2, dict) and all(v is True for v in f2.values()))) and ftl_ok and (not canal_check or (A.get('canal') or {}).get('ok') is True))
    for k, v in list(A.items()):
        if v is False: fallos.append(f'autenticado.{k} = False')
    if not ftl_ok:                                                                                 # v26 (ronda 6): resumen acotado (conteo + 5 primeros tamanos que fallan por par), no el dict de 249 x pares
        MARC_ = ('sin_muestra_valida', 'sin_muestra', 'sin_tokens', 'sin_muestra_verificada')                # claves marcadoras: no son tamanos
        for k_, d_ in (A.get('firma_tamano_local') or {}).items():
            tam_ = {z_: v_ for z_, v_ in d_.items() if z_ not in MARC_}; mal_ = [z_ for z_, v_ in tam_.items() if v_ is not True]; marc_ = [z_ for z_ in d_ if z_ in MARC_]
            if marc_: fallos.append(f'autenticado.firma_tamano_local[{k_}]: sin muestra verificable ({marc_[0]}); tamanos firmados: {len(tam_)}')
            if mal_: fallos.append(f'autenticado.firma_tamano_local[{k_}]: {len(mal_)}/{len(tam_)} tamanos con importes firmados != esperados; primeros: {mal_[:5]}')
        if A.get('error_firma_tamano'): fallos.append(f'autenticado.error_firma_tamano: {len(A["error_firma_tamano"])} errores; primero: {next(iter(A["error_firma_tamano"].items()))}')
    R['ok'] = bool(pub_ok and A['ok']); return R
