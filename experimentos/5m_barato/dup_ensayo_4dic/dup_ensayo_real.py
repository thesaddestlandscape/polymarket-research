#!/usr/bin/env python3
"""dup_ensayo_real.py -- (b) ENSAYO REAL DE DELETE PAREADO (DUP), ficha FICHA_ENSAYO_DUP_PAREADO_4dic.md (sha256 eac76718...), FIRMADA por Javi el 4-Dic (coste maximo 0,20 $).
⚠️ ENVIA ORDENES REALES (GTD post-only BUY 5 acc a 0,01 = 0,05 $/orden, lejos del toque) con la wallet DEDICADA. HERRAMIENTA MANUAL: nunca en cron/screen/watchdog. Exige: /code-review medium LIMPIO + FIRMA verificada + `python3 -I`
+ --confirmo-dinero-real. Una sesion por ejecucion (`--sesion 1|2|3`, 3 sesiones en >= 2 dias).
BRAZOS (aleatorizados por hash(semilla|slot)): PAR (2 ordenes gemelas O1,O2 mismo token y precio; DELETE simultaneo de O1 por la via A y de O2 por la via B => (up_a, up_b) observados por separado), DOBLE (1 orden, el MISMO DELETE
por A y B a la vez = el objeto del ejecutor real), CTRL (1 orden, DELETE por UNA pierna: v4 A, v4 B o v6, alternando). Las piernas A y B = conexiones HTTP/2 propias a DOS IPs v4 DISTINTAS de Cloudflare (nunca v6); el v6 solo existe como control.
Los POST/get_order van por el cliente del SDK (lo que se mide es la cancelacion). cancel-all/cancel-market/DELETE /orders PROHIBIDOS: la lista blanca del transporte lo impide.
ABORTOS (fail-closed, ficha 4): A1 cualquier 429 | A2 2 rellenos/sesion, 3 total o gasto >= 0,10 $ | A3 error de firma V1/V2 (por moneda; las 3 => total) | A4 DELETE 'invalidada' en > 5 % | A5 sin_respuesta > 2 % o orden viva al final |
A6 rechazo por min notional/precio o excepcion no clasificada | A7 saldo/suelo, escrituras fallidas, reloj (chrony > 5 ms / salto), volumen HC < 10 GB, carga | A8 corte de eficiencia (40 pares/moneda).
Reinicio: ledger idempotente por clave (slot/orden/intento); los slots a medias se reconcilian (cancelacion individual por oid + get_order + saldo) y se QUEMAN (no se repiten ordenes)."""
import argparse, collections, dataclasses, datetime as dt, json, os, signal, sys, time

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import dup_core as D
import dup_analiza as A
C = D.C

DEFINITIVAS = ('limpia',)


class MonedaCaida(Exception):
    """A3 para UNA moneda: error de firma V1/V2 de su mercado. La moneda sale del plan; las 3 caidas => Abort total."""
    def __init__(self, coin, motivo):
        super().__init__(f'{coin}: {motivo}'); self.coin, self.motivo = coin, motivo


def contadores_desde_ledger(filas, skew_max_ms):
    """Reconstruye los contadores de aborto (A1/A4/A5/skew...) desde el LEDGER (la verdad): un reinicio NO los pone a 0. Devuelve (Counter, saltos_seguidos_finales)."""
    c = collections.Counter(); slots_par = set(); slots_doble = set(); por_doble = collections.defaultdict(list); saltos = 0
    for r in filas:
        k = r.get('k')
        if k == 'delete':
            modo = r.get('modo')
            if 'poly-ratelimit-warning' in (r.get('rl') or {}):
                c['rl_warning'] += 1
            if modo == 'retry':
                c['retry_delete'] += 1
                if r.get('status') == 429 or D.es_429_texto(r.get('err')):
                    c['http429'] += 1
                continue
            if not r.get('sin_envio'):
                c['delete_total'] += 1
            if r.get('rl'):
                c['rl_con_cabeceras'] += 1
            cl = r.get('clase')
            if cl == 'sin_respuesta':
                c['sin_respuesta'] += 1
            if cl == 'http429' or r.get('status') == 429:
                c['http429'] += 1
            if modo == 'par' or (modo or '').startswith('ctrl_'):
                c['delete_par_ctrl'] += 1
                if cl in ('invalidada', 'casada_o_terminal', 'otra'):
                    c['invalidada_par_ctrl'] += 1
            if modo in ('doble', 'doble_b'):
                c['delete_doble'] += 1; por_doble[r.get('clave')].append(cl)
            sk = r.get('skew_ms')
            if modo == 'par' and r.get('slot') not in slots_par:
                slots_par.add(r.get('slot'))
                if sk is None or sk > skew_max_ms:
                    c['pares_skew_malos'] += 1
            if modo == 'doble' and r.get('slot') not in slots_doble:
                slots_doble.add(r.get('slot'))
                if sk is None or sk > skew_max_ms:
                    c['pares_skew_malos'] += 1
        elif k == 'slot_cerrado':
            mt = r.get('motivo')
            if mt == 'sin_mercado':
                c['saltados'] += 1; saltos += 1
            else:
                saltos = 0
                if mt == 'reinicio_quemado':
                    c['quemados'] += 1
                elif mt == 'A3_firma':
                    c['monedas_caidas'] += 1
                else:
                    c['slots_cerrados'] += 1
        elif k == 'cerrada' and r.get('indeterminada'):
            c['indeterminadas'] += 1
        elif k == 'post' and r.get('clase') == '429':
            c['http429'] += 1
    for cls in por_doble.values():
        if not any(x == 'limpia' for x in cls):
            c['doble_ninguna_limpia'] += 1
    return c, saltos


class Ensayo:
    def __init__(self, cfg, backend, tA, tB, tV6, corrida, sesion, reloj_ns=time.time_ns, mono=time.monotonic, dormir=time.sleep, par=D.lanzar_par, entorno_fn=None, eficiencia_fn=None, base_out=D.BASE_OUT, previos=None, firma_fn=None, sonda_fn=None):
        self.cfg, self.be, self.tA, self.tB, self.tV6, self.cr, self.sesion = cfg, backend, tA, tB, tV6, corrida, sesion
        self.now, self.mono, self.dormir, self.par = reloj_ns, mono, dormir, par
        self.entorno_fn = entorno_fn or (lambda: D.estado_entorno(cfg))
        self._parando = False; self._senal = None                                         # lo pone el handler de senales; se mira entre pasos del bucle de slots (KeyboardInterrupt SOLO ahi)
        self._entorno_real = entorno_fn is None                                            # solo el entorno REAL aplica el umbral de ARRANQUE (1,5): los tests inyectan entorno_fn
        self.sonda_fn = sonda_fn or D.sonda_carga
        self.eficiencia_fn = eficiencia_fn or (lambda: A.corte_eficiencia(base_out, cfg, excluir_dir=corrida.dir))
        self.firma_fn = firma_fn or D.verificar_firma; self.base_out = base_out; self.led = corrida.led; self.lim = D.Limitador(cfg.req_por_s, mono=mono, dormir=dormir)
        self.vivas = {}                                   # oid -> dict(clave, slot, coin): ordenes enviadas (o posiblemente enviadas) SIN cierre confirmado
        self.cont, self.saltos_seguidos = contadores_desde_ledger(self.led.filas, cfg.skew_max_ms)               # reinicio: A1/A4/A5/skew salen del LEDGER, no de 0
        self.excluir = A.monedas_a3(base_out, dir_actual=corrida.dir) if previos is None else {r['coin'] for r in self.led.filas if r.get('k') == 'slot_cerrado' and r.get('motivo') == 'A3_firma' and r.get('coin')}
        self.saldo0 = None; self.t_ini = mono(); self.ack_lentos = 0; self.sin_delete = self.cont['http429'] > 0 or self.cont['rl_warning'] > 0 or any(r.get('k') == 'abort' and r.get('codigo') == 'A1' for r in self.led.filas) or (getattr(corrida, 'prev_manifest', None) or {}).get('codigo_abort') == 'A1'          # sin_delete: tras un 429/Warning solo se permite UN DELETE individual por orden (cerrar exposicion) y ningun reintento; la GTD de 200 s es la cota dura
        self.fill_coste = {}                                                         # clave -> coste ACUMULADO (max de las filas fill de esa orden; un 2o paso con mas matched sube la cifra, nunca la duplica)
        for r in self.led.filas:
            if r.get('k') == 'fill':
                self.fill_coste[r['clave']] = max(self.fill_coste.get(r['clave'], 0.0), float(r.get('coste') or 0.0))
        self.fills_ses = len(self.fill_coste); self.gasto_ses = round(sum(self.fill_coste.values()), 6)     # reinicio: los contadores salen del LEDGER (verdad), no de la memoria
        self.pasada = collections.Counter()                                           # clave -> n.o de pasadas de cierre ya hechas (cada pasada usa eids propios: no pisa filas de la anterior)
        for r in self.led.filas:
            if r.get('pasada') is not None:
                self.pasada[r['clave']] = max(self.pasada[r['clave']], int(r['pasada']))
        self.previos = previos if previos is not None else A.acumulado_global(base_out, excluir_dir=corrida.dir)
        self.deriva_ult = None; self.t_chrony = 0.0; self.abort = None; self.slots_plan = []
        self.cerradas = {r['clave'] for r in self.led.filas if r.get('k') == 'slot_cerrado'}

    # ------------------------------------------------------------------ utilidades
    def log(self, m, err=False): self.cr.log(m, err)

    def _a1(self, msg):
        self.sin_delete = True
        return D.Abort('A1', msg, 'FAILED')

    def _ledger(self, k, clave, n=0, **kw):
        row = self.led.add(k, clave, n, t_ns=self.now(), seq=n, **kw)             # pl_core.Ledger no guarda `n` en la fila: se guarda como `seq`
        if self.led.fallos_escritura:
            raise D.Abort('A7', 'escrituras fallidas del ledger', 'FAILED')
        return row

    def _fila(self, k, clave, n=0):
        return next((r for r in self.led.filas if r.get('k') == k and r.get('clave') == clave and r.get('seq', 0) == n), None)

    def gasto_global(self): return round(self.previos['gasto'] + self.gasto_ses, 6)
    def fills_total(self): return self.previos['fills'] + self.fills_ses

    def puede_enviar(self, n_nuevas):
        """Invariante estructural: vivas + nuevas <= 2 y gasto_global + (vivas + nuevas) x coste <= 0,20 $ (peor caso de la ficha)."""
        v = len(self.vivas) + n_nuevas
        return v <= self.cfg.max_vivas and self.gasto_global() + v * self.cfg.coste_orden <= self.cfg.peor_caso_total + 1e-9

    def chequea_topes(self):
        c = self.cfg
        if self.fills_ses >= c.tope_rellenos_sesion or self.fills_total() >= c.tope_rellenos_total or self.gasto_ses >= c.tope_gasto_sesion - 1e-9 \
                or self.gasto_global() + len(self.vivas) * c.coste_orden >= c.peor_caso_total - 1e-9:
            raise D.Abort('A2', f'rellenos sesion {self.fills_ses}, total {self.fills_total()}, gasto sesion {self.gasto_ses:.2f} $', 'FAILED')

    # ------------------------------------------------------------------ A4/A5 con denominador minimo
    def _umbral(self, k, n, u):
        return k >= self.cfg.abs_min or (n >= self.cfg.min_den and k / n > u)

    def chequea_tasas(self):
        n_par = self.cont['delete_par_ctrl']; inv = self.cont['invalidada_par_ctrl'] + self.cont['doble_ninguna_limpia']
        if self._umbral(inv, max(n_par, 1), self.cfg.a4_umbral):
            raise D.Abort('A4', f"DELETE invalidada/not found {inv}/{n_par}", 'FAILED')
        k_s, n_s = D.slots_a5(self.led.filas)                                       # 4-Dic: A5 por SLOT (el ledger es la verdad), no por peticion: dos patas del mismo slot = UN evento
        self.cont['a5_slots_sin_respuesta'], self.cont['a5_slots_con_delete'] = k_s, n_s
        n_p = self.cont['delete_total']
        if self._umbral(self.cont['sin_respuesta'], max(n_p, 1), self.cfg.a5_umbral) or self._umbral(k_s, max(n_s, 1), self.cfg.a5_umbral):       # el chequeo ANTIGUO por PETICION (abs_min 3 / min_den 20 y 2 %) se conserva junto al de SLOT: aborta si salta cualquiera
            raise D.Abort('A5', f"sin_respuesta en {k_s}/{n_s} slots ({self.cont['sin_respuesta']}/{self.cont['delete_total']} peticiones)", 'FAILED')

    # ------------------------------------------------------------------ entorno / reloj
    def chequea_reloj_y_entorno(self, inicio=False):
        mot = self.entorno_fn()
        if mot:
            raise D.Abort('A7', '; '.join(mot), 'BLOCKED' if inicio else 'FAILED')
        ch = self.be.chrony()
        if not D.reloj_ok(self.cfg, ch):
            raise D.Abort('A7', f'chrony no sincronizado o |offset| > {self.cfg.chrony_max_offset_s * 1000:.0f} ms ({ch})', 'BLOCKED' if inicio else 'FAILED')
        self.t_chrony = self.mono()
        return ch

    def chequea_salto_reloj(self):
        d = (self.now() - int(self.mono() * 1e9)) / 1e6                          # deriva = wall - monotonic (ms): un salto de reloj la mueve de golpe
        if self.deriva_ult is not None and abs(d - self.deriva_ult) > self.cfg.salto_reloj_max_ms:
            raise D.Abort('A7', f'salto de reloj {d - self.deriva_ult:.1f} ms entre slots', 'FAILED')
        self.deriva_ult = d

    def _esperado_saldo(self):
        """Gasto que explica una caida de saldo desde el PRIMER arranque del run: el de esta sesion (ledger) + el de OTRAS sesiones registrado DESPUES de ese arranque (nunca negativo)."""
        return round(self.gasto_ses + max(0.0, self.previos['gasto'] - getattr(self, 'gasto_otros_ref', self.previos['gasto'])), 6)

    def fija_saldo_ref(self, sal):
        """Fija el saldo de referencia (el del PRIMER arranque del run, o el actual si es el primero) y el gasto de otras sesiones ya contado en el. Idempotente; se llama ANTES de reconciliar (el cierre de
        `inexistente_nunca_llego` necesita la referencia). -> filas sesion_inicio previas."""
        ini = [r for r in self.led.filas if r.get('k') == 'sesion_inicio' and isinstance(r.get('saldo0'), (int, float))]
        self.saldo0 = float(ini[0]['saldo0']) if ini else float(sal)           # tras reanudar, el saldo de referencia es el del PRIMER arranque del run (el gasto previo ya esta en gasto_ses)
        self.gasto_otros_ref = float(ini[0].get('gasto_previo') or 0.0) if ini else float(self.previos['gasto'])      # gasto de OTRAS sesiones ya contado en ese saldo
        return ini

    def saldo_coherente_con_ledger(self):
        """True SOLO si el saldo on-chain legible no cae mas que el gasto del ledger (+0,004): como paquete_l (`_saldo_cae_mas_que_ledger`). Sin referencia o sin lectura => False (no se da nada por verificado)."""
        if self.saldo0 is None:
            return False
        self.lim.esperar(); sal = self.be.saldo()
        return isinstance(sal, (int, float)) and round(self.saldo0 - sal, 6) <= round(self._esperado_saldo() + 0.004, 6)

    def chequea_saldo(self, inicio=False):
        sal = self.be.saldo()
        if not isinstance(sal, (int, float)):
            raise D.Abort('A7', 'saldo on-chain ilegible', 'BLOCKED' if inicio else 'FAILED')
        if inicio:
            ini = self.fija_saldo_ref(sal)
            if ini and round(self.saldo0 - sal, 6) > round(self._esperado_saldo() + 0.004, 6):
                raise D.Abort('A7', f'al reanudar: saldo cae {self.saldo0 - sal:.4f} $ desde el primer arranque > gasto esperado {self._esperado_saldo():.4f} $ (+0,004): relleno no visto u otro uso de la wallet', 'BLOCKED')
            return sal
        esperado = self._esperado_saldo()
        if round(self.saldo0 - sal, 6) > round(esperado + 0.004, 6):
            raise D.Abort('A7', f'saldo cae {self.saldo0 - sal:.4f} $ > gasto del ledger {esperado:.4f} $ (+0,004): relleno no visto u otro uso de la wallet', 'FAILED')
        return sal

    # ------------------------------------------------------------------ arranque, reconciliacion de reinicio
    def arranque(self, ips):
        ok, mot = self.firma_fn()
        if not ok:
            raise D.Abort('A7', f'firma de Javi no verificada: {mot}', 'BLOCKED')
        ch = self.chequea_reloj_y_entorno(inicio=True)
        self.lim.esperar(); ab = self.be.abiertas_todas()
        if ab is None:
            raise D.Abort('A7', 'abiertas ilegibles', 'BLOCKED')
        sal0 = self.be.saldo()
        if not isinstance(sal0, (int, float)):
            raise D.Abort('A7', 'saldo on-chain ilegible', 'BLOCKED')
        ini = self.fija_saldo_ref(sal0)
        if ini:                                                                 # el limite de duracion cuenta desde el PRIMER arranque del run, no desde cada reanudacion
            self.t_ini = self.mono() - max(0.0, (self.now() - int(ini[0].get('t_ns') or self.now())) / 1e9)
        self.reconcilia_reinicio(ab)                                            # cierra exposicion (con sin_delete si hubo 429), pero NO envia ordenes nuevas
        self.chequea_topes()                                                    # un run reanudado con rellenos ya en el tope (o el global agotado) NO envia nada
        self.chequea_reanudacion()
        self.lim.esperar(); ab = self.be.abiertas_todas()
        if ab:
            raise D.Abort('A7', f'la wallet tiene {len(ab)} ordenes abiertas ANTES de empezar (otro proceso?): no empiezo', 'BLOCKED')
        self.chequea_saldo(inicio=True)
        for t in (self.tA, self.tB, self.tV6):
            r = t.calienta()
            if r.get('status') != 200 or r.get('invariante'):
                raise D.Abort('A7', f"pierna {t.nombre} ({t.ip}) no responde a GET /time: {r.get('status')} {r.get('exc_tipo')} {r.get('invariante')}", 'BLOCKED')
            self.cont['warm_' + t.nombre] += 1
        n_ini = 1 + sum(1 for r in self.led.filas if r.get('k') == 'sesion_inicio')      # una fila POR arranque (antes el eid fijo perdia la de cada reanudacion)
        self._ledger('sesion_inicio', 'run', n_ini, sesion=self.sesion, saldo_arranque=sal0, ips=ips, chrony=ch, saldo0=self.saldo0, fills_previos=self.previos['fills'], gasto_previo=self.previos['gasto'])
        self.deriva_ult = None; self.chequea_salto_reloj()

    def instala_handlers(self):
        """SIGINT/SIGTERM/SIGHUP: el handler SOLO pone `_parando` (nunca lanza). `_chequea_parada` lo mira entre pasos del bucle de slots y en los dormir del hold y lanza KeyboardInterrupt alli (ejecutar => barrido). No pisa una senal heredada como SIG_IGN. Devuelve {senal: handler_previo} (tests)."""
        def _h(sig, frame):
            self._parando = True; self._senal = sig
        prev = {}
        for s in _SENALES:
            cur = signal.getsignal(s)
            if cur == signal.SIG_IGN:
                continue
            prev[s] = signal.signal(s, _h)
        return prev

    def _chequea_parada(self):
        if self._parando:
            raise KeyboardInterrupt(f'senal {self._senal}')

    def _dormir_parable(self, s):
        """dormir en tramos de <= 0,25 s mirando la bandera de parada (PEP 475: sleep se reanuda tras un handler que no lanza)."""
        while s > 0:
            self._chequea_parada(); d = min(0.25, s); self.dormir(d); s -= d
        self._chequea_parada()

    def puerta_carga(self):
        """Chequeo de carga INSTANTANEO (load5/nproc <= carga_max_inicio_por_nucleo) tras reconciliar y antes de calentar/enviar ordenes NUEVAS; no espera (la espera es del lanzador externo). Solo con el entorno REAL (los tests inyectan entorno_fn). Incumplido => A7 BLOCKED."""
        if not self._entorno_real:
            return
        ok, mot = D.carga_inicio_ok(self.cfg, lambda: (os.getloadavg()[1], len(os.sched_getaffinity(0)) or 1))
        self._ledger('puerta_carga', 'run', 1 + sum(1 for r in self.led.filas if r.get('k') == 'puerta_carga'), ok=ok, motivo=mot, umbral=self.cfg.carga_max_inicio_por_nucleo)
        if not ok:
            raise D.Abort('A7', f'puerta de carga: {mot}', 'BLOCKED')

    FATALES = ('A1', 'A4', 'A5', 'A6', 'INV', 'EXC')

    def chequea_reanudacion(self):
        """FAIL-CLOSED: un run que ya abortó por una causa de seguridad NO se reanuda (se abre uno nuevo tras revisar): http429>0 en el ledger, filas `abort` fatales (A1/A4/A5/A6/A7-FAILED/INV/EXC), el manifiesto previo
        FAILED con esos codigos, o las tasas A4/A5 ya incumplidas con los contadores reconstruidos. Se llama tras reconciliar (cerrar lo vivo), antes de colocar nada."""
        mot = []
        if self.cont['http429'] > 0:
            mot.append(f"{self.cont['http429']} respuestas 429 en el ledger"); cod = 'A1'
        else:
            cod = None
        if self.cont['rl_warning'] > 0:
            mot.append(f"{self.cont['rl_warning']} cabeceras Poly-RateLimit-Warning en el ledger"); cod = cod or 'A1'
        for r in self.led.filas:
            if r.get('k') == 'abort' and (r.get('codigo') in self.FATALES or (r.get('codigo') == 'A7' and r.get('status') == 'FAILED')):
                mot.append(f"abort previo {r.get('codigo')} ({str(r.get('motivo'))[:80]})"); cod = cod or r.get('codigo')
        pm = getattr(self.cr, 'prev_manifest', None) or {}
        if pm.get('status') == 'FAILED' and (pm.get('codigo_abort') in self.FATALES or pm.get('codigo_abort') == 'A7'):
            mot.append(f"manifiesto previo FAILED {pm.get('codigo_abort')}"); cod = cod or pm.get('codigo_abort')
        if mot:
            raise D.Abort(cod or 'A1', 'no se reanuda un run abortado por seguridad (abrir run nuevo tras revisar): ' + '; '.join(mot), 'BLOCKED')
        self.chequea_tasas()                                                    # A4/A5 ya incumplidas con los contadores del ledger => aborta (FAILED) antes de enviar

    def reconcilia_reinicio(self, abiertas):
        """Slots con `intencion` y SIN `slot_cerrado` (el proceso murio a medias): cada orden se trata como VIVA hasta reconciliar. Se cancela por oid (individual), se lee su estado, se registran los rellenos y el slot se QUEMA
        (jamas se reenvia). Una orden que no se puede cerrar => Abort A5."""
        cerr = {r['clave'] for r in self.led.filas if r.get('k') == 'slot_cerrado'}
        pend = {}
        for r in self.led.filas:
            if r.get('k') == 'intencion' and r.get('slot') not in cerr:
                pend[r['clave']] = r
        for clave, r in pend.items():
            post = self._fila('post', clave); oids = {x for x in (r.get('oid_local'), (post or {}).get('oid'), (post or {}).get('oid_servidor')) if x}
            for oid in oids:
                self.vivas[oid] = dict(clave=clave, slot=r['slot'], coin=r['coin'])
            self._ledger('reconciliando', clave, 0, slot=r['slot'], oids=sorted(oids))
        for oid, v in list(self.vivas.items()):
            self.cierra_orden(oid, v['clave'], v['slot'], clase_delete=None, reinicio=True, topes=False)
        for s in sorted({r['slot'] for r in pend.values()}):
            self._ledger('slot_cerrado', s, 0, ok=False, motivo='reinicio_quemado'); self.cerradas.add(s); self.cont['quemados'] += 1

    # ------------------------------------------------------------------ cierre/verificacion de una orden
    def _t_alta_ns(self, clave):
        """Instante (ns) mas reciente de la intencion/POST de la orden `clave` en el ledger (None si no hay)."""
        ts = [r.get('t_ns') for r in self.led.filas if r.get('clave') == clave and r.get('k') in ('intencion', 'post') and isinstance(r.get('t_ns'), int)]
        return max(ts) if ts else None

    def cierra_orden(self, oid, clave, slot, clase_delete, reinicio=False, topes=True):
        """Verifica que la orden esta cerrada (cancelada) y registra rellenos. Lee get_order hasta `cancel_lecturas_estado` veces; si no queda terminal reintenta el DELETE individual (jamas cancel-all)
        `cancel_reintentos` veces; si sigue sin cerrar => INDETERMINADA y Abort A5 (la orden se trata como viva). Cada pasada lleva su numero (`pasada`) en los eids: un 2.o cierre de la misma orden
        (barrido, reinicio) NO pierde filas, y un `matched` MAYOR que el registrado suma solo la diferencia. Cierre verificado ademas de terminal: `NO_EXISTE` + DELETE limpia o invalidada + ausente de las abiertas
        (orden que nunca llego al exchange: una invalidada NO se queda atascada en A5 para siempre), con >= no_existe_min_s desde su intencion/POST (get_order devuelve null los primeros ~1,4 s)."""
        c = self.cfg; matched = 0.0; cerrada = False; motivo = None
        self.pasada[clave] += 1; p = self.pasada[clave]; base_n = p * 10000
        for intento in range(0 if clase_delete is not None else 1, c.cancel_reintentos + 1):          # sin DELETE previo (A3/reinicio/barrido) se CANCELA primero
            if intento > 1 and self.sin_delete:
                break                                                              # tras 429/Warning: como mucho UN DELETE individual por orden (cerrar exposicion), sin reintentos
            if intento > 0:
                self.lim.esperar(); resp, err = self.be.cancelar_individual(oid)
                es429 = D.es_429_texto(err) or C.es_429(err) or (isinstance(resp, dict) and resp.get('status_code') == 429)
                self._ledger('delete', clave, base_n + 100 + intento, leg='SDK', modo='retry', resp=resp, err=str(err)[:200] if err else None, oid=oid, pasada=p, status=429 if es429 else None)
                self.cont['retry_delete'] += 1
                if es429:
                    self.cont['http429'] += 1
                    raise self._a1(f'HTTP 429 en el DELETE de reintento de {clave}: {str(err)[:160]}')
                if isinstance(resp, dict):
                    cl = D.clase_delete(oid, 200, resp, '', False)
                    if cl in ('limpia', 'invalidada'):
                        clase_delete = cl if clase_delete != 'limpia' else clase_delete
            lecturas = c.cancel_lecturas_estado if clase_delete == 'limpia' else 2          # se recalcula en CADA intento: un reintento que pasa a limpia gana las lecturas largas
            for lec in range(lecturas):
                self.lim.esperar(); m, st = self.be.estado(oid)
                self._ledger('estado', clave, base_n + intento * 100 + lec, matched=m, status=st, pasada=p)
                if isinstance(m, (int, float)) and m > matched:
                    matched = float(m)
                if C.es_terminal(st):
                    cerrada, motivo = True, str(st); break
                if st == 'NO_EXISTE' and clase_delete in ('limpia', 'invalidada'):
                    t_alta = self._t_alta_ns(clave)
                    if t_alta is None or (self.now() - t_alta) / 1e9 >= c.no_existe_min_s:
                        self.lim.esperar(); ab = self.be.abiertas_todas()
                        if isinstance(ab, list) and str(oid).lower() not in {str(x).lower() for x in ab} and self.saldo_coherente_con_ledger():
                            cerrada, motivo = True, ('inexistente_verificada' if clase_delete == 'limpia' else 'inexistente_nunca_llego'); break
                self.dormir(c.cancel_lectura_espera_s)
            if cerrada:
                break
        prev = self.fill_coste.get(clave, 0.0); coste = round(matched * c.precio, 6)
        if matched > 1e-9 and coste > prev + 1e-9:                                  # relleno nuevo o MAYOR que el ya registrado: fila `fill` con el coste ACUMULADO; el contador solo suma la diferencia
            self._ledger('fill', clave, p, oid=oid, matched=matched, coste=coste, slot=slot, pasada=p)
            if prev <= 0:
                self.fills_ses += 1
            self.gasto_ses = round(self.gasto_ses + coste - prev, 6); self.fill_coste[clave] = coste
            self.log(f'RELLENO {clave} oid={oid[:10]} matched={matched}', err=True)
        self._ledger('cerrada', clave, p, oid=oid, cerrada=cerrada, motivo=motivo, indeterminada=not cerrada, size_matched=matched, slot=slot, pasada=p)
        if cerrada:
            self.vivas.pop(oid, None)
        else:
            self.cont['indeterminadas'] += 1
            raise D.Abort('A5', f'orden {clave} ({oid[:12]}) sin cierre confirmado tras {c.cancel_reintentos} reintentos: se trata como VIVA', 'FAILED')
        if topes:
            self.chequea_topes()
        return matched

    # ------------------------------------------------------------------ alta de una orden
    def coloca(self, slot, k, mk):
        c = self.cfg; clave = f'{slot.id}:{k}'
        self.chequea_topes()                                                    # A2 antes de CADA alta, no solo tras cerrar una orden
        if not self.puede_enviar(1):
            raise D.Abort('A2', 'puede_enviar: vivas/gasto incumplirian el peor caso 0,20 $', 'FAILED')
        try:
            oid, handle = self.be.colocar(mk['tok'], c.precio, c.size, clave, mk['neg_risk'], c.gtd_expira_s)
        except Exception as e:
            if D.firma_error_v1_v2(e) or type(e).__name__ in ('ErrVersion',):
                raise MonedaCaida(slot.coin, f'firma/version: {type(e).__name__}: {str(e)[:120]}')
            raise D.Abort('A6', f'no se pudo firmar/construir la orden {clave}: {type(e).__name__}: {str(e)[:160]}', 'FAILED')
        self._ledger('intencion', clave, 0, slot=slot.id, orden=k, coin=slot.coin, arm=slot.arm, slug=mk['slug'], tok=mk['tok'], precio=c.precio, size=c.size, oid_local=oid, t_decision_ns=self.now(),
                     mejor_bid=mk['mejor_bid'], mejor_ask=mk['mejor_ask'], libro_ms=mk['libro_ms'])
        self.vivas[oid] = dict(clave=clave, slot=slot.id, coin=slot.coin)         # desde ANTES del POST: ambigua = viva
        self.lim.esperar()
        resp = exc = None; t_send = self.now()
        try:
            resp = self.be.enviar(handle)
        except Exception as e:
            exc = e
        t_ack = self.now(); ack_ms = (t_ack - t_send) / 1e6
        if exc is not None:
            if C.es_429(exc) or D.es_429_texto(f'{exc} {getattr(exc, "error_msg", "")} {getattr(exc, "errorMsg", "")}'):
                self._ledger('post', clave, 0, oid=oid, t_send_ns=t_send, t_ack_ns=t_ack, clase='429', exc=f'{type(exc).__name__}: {str(exc)[:200]}')
                self.cont['http429'] += 1
                raise self._a1(f'HTTP 429 en POST {clave}')
            cl = C.clasificar_excepcion_post(exc)
            self._ledger('post', clave, 0, oid=oid, t_send_ns=t_send, t_ack_ns=t_ack, clase=cl, exc=f'{type(exc).__name__}: {str(exc)[:200]}', status=getattr(exc, 'status_code', None))
            if D.firma_error_v1_v2(exc):
                self.vivas.pop(oid, None); raise MonedaCaida(slot.coin, f'400 firma: {str(exc)[:120]}')
            if cl == 'rechazo':
                self.vivas.pop(oid, None)
                raise D.Abort('A6', f'POST rechazado {clave}: {type(exc).__name__} {str(exc)[:200]} (min notional/precio?)', 'FAILED')
            raise D.Abort('A6', f'POST ambiguo {clave} ({type(exc).__name__}): orden tratada como viva', 'FAILED')
        if isinstance(resp, dict) and (resp.get('status_code') == 429 or D.es_429_texto(f"{resp.get('errorMsg')} {resp.get('error')}")):
            self._ledger('post', clave, 0, oid=oid, t_send_ns=t_send, t_ack_ns=t_ack, clase='429', status=C.post_status(resp), resp=resp)
            self.cont['http429'] += 1
            raise self._a1(f'HTTP 429 / rate limit en la respuesta del POST {clave}')
        cl = C.clasificar_post(resp); st = C.post_status(resp); oid_srv = C.id_servidor(resp, oid)
        self._ledger('post', clave, 0, oid=oid_srv or oid, oid_servidor=oid_srv, t_send_ns=t_send, t_ack_ns=t_ack, clase=cl, status=st, ack_ms=round(ack_ms, 3))
        if oid_srv:
            self.vivas[oid_srv] = dict(clave=clave, slot=slot.id, coin=slot.coin)      # la orden REAL (id del servidor) existe aunque no coincida con el hash local: el barrido la cancela y la cuenta como nuestra
            raise D.Abort('A6', f'oid del servidor {oid_srv} != hash local {oid} ({clave})', 'FAILED')
        if cl == 'rechazo':
            self.vivas.pop(oid, None)
            if D.firma_error_v1_v2(json.dumps(resp, default=str)):
                raise MonedaCaida(slot.coin, f'rechazo firma: {str(resp)[:120]}')
            raise D.Abort('A6', f'POST rechazado {clave}: {str(resp)[:200]}', 'FAILED')
        if cl != 'ok' or st != 'live':
            raise D.Abort('A6', f'POST {clave}: clase {cl} status {st!r} (esperado live): anomalia/relleno posible', 'FAILED')
        if ack_ms > self.cfg.ack_max_duro_ms:
            raise D.Abort('A6', f'ack {ack_ms:.0f} ms > {self.cfg.ack_max_duro_ms}', 'FAILED')
        self.ack_lentos = self.ack_lentos + 1 if ack_ms > self.cfg.ack_max_ms else 0
        if self.ack_lentos >= 2:
            raise D.Abort('A6', '2 acks seguidos lentos', 'FAILED')
        return oid, t_ack

    # ------------------------------------------------------------------ DELETE de un slot
    def _registra_delete(self, slot, clave, oid, r, modo, skew):
        self._ledger('delete', clave, 0 if modo != 'doble_b' else 1, leg=r.get('leg'), familia=r.get('familia'), ip=r.get('ip'), modo=modo, oid=oid, t_send_ns=r.get('t_send_ns'), t_resp_ns=r.get('t_resp_ns'),
                     rtt_ms=r.get('rtt_ms'), status=r.get('status'), clase=r.get('clase'), cuerpo=r.get('cuerpo'), cuerpo_txt=r.get('cuerpo_txt'), rl=r.get('rl'), http_version=r.get('http_version'), peer=r.get('peer'),
                     local=r.get('local'), skew_ms=skew, exc_tipo=r.get('exc_tipo'), exc=r.get('exc'), sin_envio=r.get('sin_envio'), hilo_colgado=r.get('hilo_colgado'), invariante=r.get('invariante'), slot=slot.id)
        if r.get('t_send_ns') is not None:                                       # ancla `cancel_try` de la pierna en el canal de evidencia (hora local en ms)
            try:
                self.be.cancel_try(oid, r['t_send_ns'] // 1_000_000, (r.get('t_resp_ns') or r['t_send_ns']) // 1_000_000, r.get('cuerpo'), None)
            except Exception:
                self.cont['cancel_try_fallo'] += 1
        if not r.get('sin_envio'):
            self.cont['delete_total'] += 1
        if r.get('rl'):
            self.cont['rl_con_cabeceras'] += 1

    def _chequea_rl(self, slot, rs):
        """Poly-RateLimit-Warning en CUALQUIER pierna => A1. Se llama DESPUES de registrar todas las respuestas del slot (la 2.a pierna tambien queda en el ledger)."""
        for r in rs:
            if r.get('rl') and 'poly-ratelimit-warning' in r['rl']:
                raise self._a1(f"cabecera Poly-RateLimit-Warning en DELETE (leg {r.get('leg')}): {r['rl']}")

    def _evalua(self, slot, rs):
        """Reglas de aborto sobre las respuestas de un slot (ya registradas). Orden: 429 > invariante > auth > sin_respuesta/tasas."""
        r429 = [r for r in rs if r.get('clase') == 'http429' or r.get('status') == 429]          # PRIMERO todas las respuestas: un 429 en la 2.a pierna gana a un invariante/auth/otra de la 1.a
        if r429:
            self.cont['http429'] += len(r429)
            raise self._a1(f"HTTP 429 en DELETE (leg {r429[0].get('leg')}) rl={r429[0].get('rl')}")
        for r in rs:
            if r.get('invariante'):
                raise D.Abort('INV', f"invariante de transporte: {r['invariante']}", 'FAILED')
            if r.get('clase') == 'auth':
                raise D.Abort('A6', f"auth {r.get('status')} en DELETE", 'FAILED')
            if r.get('clase') == 'sin_respuesta':
                self.cont['sin_respuesta'] += 1
            if r.get('clase') == 'otra' and r.get('status') not in (None, 200):
                raise D.Abort('A6', f"respuesta de DELETE no clasificada: {r.get('status')} {str(r.get('cuerpo') or r.get('cuerpo_txt'))[:160]}", 'FAILED')

    def _prep(self, t, oid, firmar):
        return t.preparar('DELETE', '/order', {'orderID': oid}, firmar)

    def borra(self, slot, ords):
        """Lanza el/los DELETE segun el brazo y devuelve [(oid, clave, [resultados])]. PAR: O1 por una via y O2 por la otra, simultaneos; DOBLE: el mismo oid por A y B; CTRL: una pierna."""
        f = self.be.firmar_delete; out = []
        if slot.arm == 'PAR':
            (o1, k1), (o2, k2) = ords
            ta, tb = (self.tA, self.tB) if slot.ab == 0 else (self.tB, self.tA)
            p1, p2 = self._prep(ta, o1, f), self._prep(tb, o2, f)
            self.lim.esperar(2)
            r1, r2 = self.par(lambda: ta.enviar(p1), lambda: tb.enviar(p2), self.cfg.timeout_delete_s + 1.5)
            sk = D.skew_ms(r1, r2)
            self._registra_delete(slot, k1, o1, r1, 'par', sk); self._registra_delete(slot, k2, o2, r2, 'par', sk)
            self._chequea_rl(slot, [r1, r2]); self._evalua(slot, [r1, r2])                  # 429/invariante/auth ANTES del chequeo de skew (si no saldrian como A7 y sin_delete quedaria en False)
            if sk is None or sk > self.cfg.skew_max_ms:
                self.cont['pares_skew_malos'] += 1
                if self.cont['pares_skew_malos'] > self.cfg.pares_skew_malos_max:
                    raise D.Abort('A7', f"{self.cont['pares_skew_malos']} pares con skew > {self.cfg.skew_max_ms} ms: instrumento defectuoso", 'FAILED')
            self.cont['delete_par_ctrl'] += 2
            self.cont['invalidada_par_ctrl'] += sum(1 for r in (r1, r2) if r.get('clase') in ('invalidada', 'casada_o_terminal', 'otra'))
            out = [(o1, k1, [r1]), (o2, k2, [r2])]; rs = [r1, r2]
        elif slot.arm == 'DOBLE':
            (o1, k1), = ords
            pa, pb = self._prep(self.tA, o1, f), self._prep(self.tB, o1, f)
            self.lim.esperar(2)
            ra, rb = self.par(lambda: self.tA.enviar(pa), lambda: self.tB.enviar(pb), self.cfg.timeout_delete_s + 1.5)
            sk = D.skew_ms(ra, rb)
            self._registra_delete(slot, k1, o1, ra, 'doble', sk); self._registra_delete(slot, k1, o1, rb, 'doble_b', sk)
            self._chequea_rl(slot, [ra, rb]); self._evalua(slot, [ra, rb])
            if sk is None or sk > self.cfg.skew_max_ms:
                self.cont['pares_skew_malos'] += 1
                if self.cont['pares_skew_malos'] > self.cfg.pares_skew_malos_max:
                    raise D.Abort('A7', f"{self.cont['pares_skew_malos']} pares con skew > {self.cfg.skew_max_ms} ms: instrumento defectuoso", 'FAILED')
            if not any(r.get('clase') == 'limpia' for r in (ra, rb)):
                self.cont['doble_ninguna_limpia'] += 1                                      # el 'invalidada' del PERDEDOR es esperado y se mide; que NINGUNA sea limpia no
            self.cont['delete_doble'] += 2
            out = [(o1, k1, [ra, rb])]; rs = [ra, rb]
        else:
            (o1, k1), = ords
            t = {'A': self.tA, 'B': self.tB, 'V6': self.tV6}[slot.ctrl_leg]
            p = self._prep(t, o1, f); self.lim.esperar(1); r = t.enviar(p)
            self._registra_delete(slot, k1, o1, r, 'ctrl_' + slot.ctrl_leg.lower(), None)
            self._chequea_rl(slot, [r]); self._evalua(slot, [r])
            self.cont['delete_par_ctrl'] += 1
            self.cont['invalidada_par_ctrl'] += 1 if r.get('clase') in ('invalidada', 'casada_o_terminal', 'otra') else 0
            out = [(o1, k1, [r])]; rs = [r]
        self.chequea_tasas()
        return out

    # ------------------------------------------------------------------ un slot
    def slot(self, slot):
        c = self.cfg
        if slot.id in self.cerradas:
            return
        self.chequea_salto_reloj()
        mk = None
        for _ in range(3):
            mk = self.be.mercado(slot.coin, slot.i % 2)
            if mk:
                break
            self._dormir_parable(2.0)
        if mk is None:
            self.saltos_seguidos += 1; self.cont['saltados'] += 1; self._ledger('slot_cerrado', slot.id, 0, ok=False, motivo='sin_mercado', coin=slot.coin, arm=slot.arm)
            if self.saltos_seguidos >= c.max_saltos_seguidos:
                raise D.Abort('A7', f'{self.saltos_seguidos} slots seguidos sin mercado valido (ask>={c.ask_min}, bid>={c.bid_min}, vida>={c.min_vida_mercado_s}s)', 'BLOCKED')
            self.cerradas.add(slot.id); return
        self.saltos_seguidos = 0
        self.lim.esperar(); self.be.preparar(mk['tok']) or self._sin_gate(slot)
        if D.en_franja_prohibida(self.cfg, dt.datetime.fromtimestamp(self.now() / 1e9, dt.timezone.utc)):       # repetido JUSTO antes de colocar (mercado/preparar pudieron tardar): PARTIAL sin colocar nada
            raise D.Abort('LIM', f'franja {self.cfg.franja_prohibida_utc} UTC alcanzada antes de colocar el slot {slot.id}: nada colocado', 'PARTIAL')
        self._chequea_parada()
        ords = []; t_acks = []
        pre = self._sonda()                                                          # ANTES de coloca(): ninguna orden viva todavia, el sleep de la sonda no alarga la vida de ninguna ni retrasa cancelaciones
        try:
            for k in range(slot.n_ordenes):
                if k:
                    self._chequea_parada()                                           # entre la 1.a y la 2.a orden: una senal no deja una pata sola colocada sin barrido
                oid, t_ack = self.coloca(slot, k, mk); ords.append((oid, f'{slot.id}:{k}')); t_acks.append(t_ack)
            espera = (max(t_acks) + int(slot.hold_s * 1e9) - self.now()) / 1e9
            if espera > 0:
                self._dormir_parable(espera)
            self._chequea_parada()
            tarde_ms = (self.now() - (max(t_acks) + int(slot.hold_s * 1e9))) / 1e6             # >0: los DELETE salen despues del hold previsto
            dele_tardio = bool(tarde_ms > self.cfg.delete_tardio_tol_ms)
            res = self.borra(slot, ords)
        except MonedaCaida as mc:
            self.excluir.add(mc.coin); self.cont['monedas_caidas'] += 1; self.log(f'A3 {mc.coin}: {mc.motivo} -> moneda fuera del plan', err=True)
            for oid, clave in ords:
                self.cierra_orden(oid, clave, slot.id, None, topes=False)
            self._ledger('slot_cerrado', slot.id, 0, ok=False, motivo='A3_firma', coin=slot.coin, arm=slot.arm); self.cerradas.add(slot.id)
            if set(c.coins) <= self.excluir:
                raise D.Abort('A3', 'error de firma en las 3 monedas', 'FAILED')
            return
        ok = True
        for oid, clave, rs in res:
            clase = next((r['clase'] for r in rs if r.get('clase') == 'limpia'), rs[0].get('clase'))
            self.cierra_orden(oid, clave, slot.id, clase)
            if slot.arm == 'PAR' and rs[0].get('clase') != 'limpia':
                ok = False
        post = self._sonda()                                                         # DESPUES de la limpieza (solo camino normal): las ordenes ya estan cerradas, el sleep no retrasa nada
        lag = max((x.get('lag_ms') for x in (pre, post) if isinstance(x.get('lag_ms'), (int, float))), default=None)
        self._ledger('slot_carga', slot.id, 0, coin=slot.coin, arm=slot.arm, pre=pre, post=post, lag_max_ms=lag, invalido_lag=bool(lag is not None and lag > self.cfg.lag_slot_max_ms), tarde_ms=round(tarde_ms, 1), dele_tardio=dele_tardio)      # solo MARCA (el analisis excluye invalidos); no cambia A5
        self._ledger('slot_cerrado', slot.id, 0, ok=ok, motivo=None if ok else 'delete_no_limpio', coin=slot.coin, arm=slot.arm, slug=mk['slug'])
        self.cerradas.add(slot.id); self.cont['slots_cerrados'] += 1
        self.cr.checkpoint(dict(sesion=self.sesion, ultimo_slot=slot.id, cont=dict(self.cont), fills_ses=self.fills_ses, gasto_ses=self.gasto_ses))
        C.escribir_con_fallback(self.cr.P('resumen_parcial.json'), self.resumen_parcial(), f'dup_{self.cr.job_id}_parcial.json')

    def _sonda(self):
        try:
            return self.sonda_fn()
        except Exception as e:                                                      # la sonda nunca debe tumbar ni decidir un envio
            return dict(error=type(e).__name__)

    def _sin_gate(self, slot):
        mot = getattr(self.be, 'ultimo_motivo_gate', None)
        raise D.Abort('A7', f'canal de usuario no suscrito al mercado de {slot.coin} (motivo gate: {mot}; interprete {sys.executable}): no se envia (fail-closed)', 'FAILED')

    # ------------------------------------------------------------------ resumen / cobertura
    def resumen_parcial(self):
        return dict(sesion=self.sesion, cont=dict(self.cont), fills_ses=self.fills_ses, fills_total=self.fills_total(), gasto_ses=self.gasto_ses, gasto_global=self.gasto_global(), vivas=list(self.vivas), excluidas=sorted(self.excluir))

    def cobertura(self):
        esperado = collections.Counter(); procesado = collections.Counter(); por_dia = collections.Counter(); por_mercado = collections.Counter(); invalidos = collections.Counter(); faltan = collections.Counter()
        for s in self.slots_plan:
            esperado[(s.coin, s.arm)] += 1
        cerr = {r['clave']: r for r in self.led.filas if r.get('k') == 'slot_cerrado'}
        por_id = {s.id: s for s in self.slots_plan}
        for sid, r in cerr.items():
            s = por_id.get(sid)
            if s is None:
                continue
            if r.get('ok'):
                procesado[(s.coin, s.arm)] += 1
                por_dia[time.strftime('%Y-%m-%d', time.gmtime(r['t_ns'] / 1e9))] += 1
                if r.get('slug'):
                    por_mercado[r['slug']] += 1
            else:
                invalidos[(r.get('motivo') or '?')] += 1
        for k, n in esperado.items():
            faltan[f'{k[0]}:{k[1]}'] = n - procesado.get(k, 0)
        return dict(esperado={f'{k[0]}:{k[1]}': n for k, n in esperado.items()}, procesado={f'{k[0]}:{k[1]}': n for k, n in procesado.items()}, invalidos=dict(invalidos),
                    saltados=self.cont['saltados'], quemados=self.cont['quemados'], missing_por_celda=dict(faltan), por_dia_utc=dict(por_dia), mercados_distintos=len(por_mercado),
                    duplicados_ledger=self.led.duplicadas, filas_corruptas_ledger=self.led.corruptas, escrituras_fallidas=self.led.fallos_escritura, fills=self.fills_ses, delete_total=self.cont['delete_total'],
                    http429=self.cont['http429'], vivas_al_final=len(self.vivas))

    # ------------------------------------------------------------------ parada segura y ejecucion
    def barrido(self):
        """Parada segura: cada oid sin cierre confirmado se cancela POR OID (individual; jamas cancel-all) y se verifica; despues, abiertas de la wallet: las NUESTRAS (en el ledger) que sigan vivas = viva_al_final;
        las ajenas se reportan y NO se tocan."""
        errores = []
        for oid, v in list(self.vivas.items()):
            try:
                self.cierra_orden(oid, v['clave'], v['slot'], None, topes=False)
            except D.Abort as a:
                errores.append(str(a))
            except Exception as e:
                errores.append(f'{type(e).__name__}: {str(e)[:120]}')
        try:
            self.lim.esperar(); ab = self.be.abiertas_todas()
        except Exception:
            ab = None
        nuestras = {x for r in self.led.filas if r.get('k') in ('intencion', 'post') for x in (r.get('oid_local'), r.get('oid'), r.get('oid_servidor')) if x}      # incluye el id del SERVIDOR si difiere del hash local
        nuestras = {str(x).lower() for x in nuestras}
        vivas_nuestras = [o for o in (ab or []) if str(o).lower() in nuestras]
        return dict(abiertas_legibles=isinstance(ab, list), abiertas_total=len(ab) if isinstance(ab, list) else None, vivas_nuestras=vivas_nuestras, ajenas=[o for o in (ab or []) if str(o).lower() not in nuestras], errores=errores)

    def registra_abort(self, a):
        """Fila `abort` en el ledger (la verdad que lee chequea_reanudacion; el manifiesto es solo la 2.a fuente). Eid por numero de aborts previos: no se pisan."""
        try:
            n = 1 + sum(1 for r in self.led.filas if r.get('k') == 'abort')
            self._ledger('abort', 'run', n, codigo=a.codigo, motivo=str(a.motivo)[:300], status=a.status)
        except Exception as e:                                                    # no poder escribirlo no oculta el abort original; el manifiesto lo recoge
            self.log(f'no se pudo registrar la fila abort: {type(e).__name__}', err=True)

    def ejecutar(self, ips):
        status, motivo, codigo = 'PARTIAL', None, None
        self.slots_plan = D.plan_sesion(self.cfg, self.sesion)
        try:
            self.arranque(ips)
            try:
                ef = self.eficiencia_fn()
            except D.Abort:
                raise
            except Exception as e:                                                  # fail-closed: no poder evaluar A8 no autoriza a seguir gastando a ciegas
                raise D.Abort('A8', f'corte de eficiencia no evaluable ({type(e).__name__}: {str(e)[:120]}): no se envia', 'BLOCKED')
            for coin, caida in ef.items():
                if caida:
                    self.excluir.add(coin); self.log(f'A8: {coin} descartada por corte de eficiencia (ficha 2.3)')
            if set(self.cfg.coins) <= self.excluir:
                raise D.Abort('A8', 'corte de eficiencia en las 3 monedas: DUP improductiva (ensayo detenido sin gasto adicional)', 'PARTIAL')
            self.puerta_carga()                                                     # 4-Dic: tras reconciliar (arranque), eficiencia y plan, JUSTO antes del bucle de slots/ordenes nuevas (chequeo instantaneo; la espera es del lanzador externo)
            for i, s in enumerate(D.plan_sesion(self.cfg, self.sesion, excluir=self.excluir)):
                self._chequea_parada()
                if (self.mono() - self.t_ini) / 60.0 > self.cfg.max_minutos:
                    raise D.Abort('LIM', f'tope de {self.cfg.max_minutos} min por sesion', 'PARTIAL')
                if not (s.id in self.cerradas or s.coin in self.excluir) and D.en_franja_prohibida(self.cfg, dt.datetime.fromtimestamp(self.now() / 1e9, dt.timezone.utc)):
                    raise D.Abort('LIM', f'franja {self.cfg.franja_prohibida_utc} UTC (racimo pesado): ningun slot nuevo; relanzar fuera de ella con --out NUEVO (el tope de 90 min cuenta desde el 1er arranque del run)', 'PARTIAL')
                if i and i % 10 == 0:
                    self.chequea_reloj_y_entorno(); self.lim.esperar(); self.chequea_saldo()
                if s.id in self.cerradas or s.coin in self.excluir:
                    continue                                                      # un slot ya cerrado (reanudacion) no consume su slot_s
                t0 = self.mono()
                self.slot(s)
                resto = self.cfg.slot_s - (self.mono() - t0)
                if resto > 0:
                    self._dormir_parable(resto)
            self.lim.esperar(); self.chequea_saldo()
            cob = self.cobertura()
            status = 'COMPLETE' if (not any(cob['missing_por_celda'].values()) and not self.excluir and not self.cont['quemados'] and not self.cont['saltados']) else 'PARTIAL'
        except D.Abort as a:
            status, motivo, codigo = a.status, a.motivo, a.codigo
            self.log(f'ABORT {a}', err=True); self.abort = a
            self.registra_abort(a)
        except BaseException as e:                                              # cualquier excepcion no prevista: FAILED, con barrido
            if isinstance(e, KeyboardInterrupt) and self._parando:                # parada limpia por senal: reanudable (SIG no es fatal); si el barrido deja vivas, _cierre lo vuelve EXC
                status, motivo, codigo = 'PARTIAL', f'parada por senal {self._senal} (limpia, 0 vivas); relanzar con --out NUEVO si han pasado >90 min desde el 1er arranque', 'SIG'
                self.log(f'SIG {motivo}', err=True)
                self.registra_abort(D.Abort('SIG', motivo, 'PARTIAL'))
            else:
                status, motivo, codigo = 'FAILED', f'{type(e).__name__}: {str(e)[:200]}', 'EXC'
                self.log(f'EXCEPCION {motivo}', err=True)
                self.registra_abort(D.Abort('EXC', motivo, 'FAILED'))
        old = signal.pthread_sigmask(signal.SIG_BLOCK, _SENALES)                  # barrido + abort + informe NO se interrumpen: las senales quedan pendientes (el handler solo pone la bandera)
        try:
            return self._cierre(status, motivo, codigo)
        finally:
            signal.pthread_sigmask(signal.SIG_SETMASK, old)

    def _cierre(self, status, motivo, codigo):
        fin = self.barrido()
        if not fin['abiertas_legibles']:                                         # no se pudo verificar que no quedan ordenes vivas: ni COMPLETE ni PARTIAL
            codigo = codigo or 'A5'; status = 'FAILED'; motivo = (motivo or '') + ' | abiertas_todas ilegible al final: ordenes vivas NO verificadas'
            self.registra_abort(D.Abort('A5', 'abiertas_todas ilegible al final del run', 'FAILED'))
        if fin['vivas_nuestras'] or fin['errores']:
            if codigo == 'SIG':                                                  # la parada por senal NO cerro limpio: fatal, no reanudable
                codigo = 'EXC'; self.registra_abort(D.Abort('EXC', 'parada por senal con ordenes vivas/errores en el barrido', 'FAILED'))
            status = 'FAILED'; motivo = (motivo or '') + f" | viva_al_final={fin['vivas_nuestras']} errores_barrido={fin['errores']}"
        return self.informe(status, codigo, motivo, fin)

    def informe(self, status, codigo, motivo, fin):
        filas = self.led.filas
        self.dormir(2.0)                                                          # las CANCELLATION del canal de usuario llegan ~decenas de ms despues; B5 espero 1,5 s antes de leer
        try:
            evid, ileg = self.be.anclas_leer()
        except Exception as e:
            evid, ileg = [], [dict(error=f'{type(e).__name__}')]
        try:
            analisis = A.resumen_run(A.construir(filas, evid, self.cfg.skew_max_ms), self.cfg)
        except Exception as e:                                                    # el informe final se escribe SIEMPRE: un fallo del analisis no puede dejar el run sin informe/manifiesto
            analisis = dict(error_analisis=f'{type(e).__name__}: {str(e)[:200]}'); self.log(f'ANALISIS FALLO {analisis["error_analisis"]}', err=True)
        inf = dict(status=status, codigo_abort=codigo, motivo=motivo, sesion=self.sesion, cobertura=self.cobertura(), barrido_final=fin, evid_ilegibles=ileg, analisis=analisis,
                   gasto_sesion=self.gasto_ses, rellenos_sesion=self.fills_ses, rellenos_total=self.fills_total(), gasto_global=self.gasto_global(), excluidas=sorted(self.excluir),
                   reproduccion=f'{D.PY_REAL} -I {D.HERE}dup_ensayo_real.py --sesion {self.sesion} --confirmo-dinero-real --out {self.cr.dir}', nota='metricas mecanicas; NO es veredicto (lo da el validador estadistico + red team)')
        C.escribir_con_fallback(self.cr.P('informe_final.json'), inf, f'dup_{self.cr.job_id}_informe.json')
        self.cr.manifiesto(status, dict(codigo_abort=codigo, motivo=motivo, cobertura=inf['cobertura']))
        self.log(f'FIN status={status} codigo={codigo} motivo={motivo}')
        return inf


def construir_parser():
    ap = argparse.ArgumentParser(description='Ensayo real DUP (DELETE pareado). Sin --confirmo-dinero-real: ensayo en seco (valida configuracion, firma, IPs; 0 peticiones con clave).')
    ap.add_argument('--sesion', type=int, required=True, choices=(1, 2, 3))
    ap.add_argument('--confirmo-dinero-real', action='store_true')
    ap.add_argument('--out', default=None, help='directorio del run (por defecto BASE_OUT/ses<N>_<UTC>); reutilizarlo = reanudar')
    ap.add_argument('--ip-a', default=None); ap.add_argument('--ip-b', default=None); ap.add_argument('--ip-v6', default=None)
    ap.add_argument('--coins', default=None, help='subconjunto de monedas, p.ej. ETH (por defecto ETH,SOL,XRP); cambia cfg_sha y el plan (cuotas POR moneda)')
    return ap


_SENALES = tuple(getattr(signal, n) for n in ('SIGINT', 'SIGTERM', 'SIGHUP') if hasattr(signal, n))


def main(argv=None):
    a = construir_parser().parse_args(argv)
    try:
        cfg = D.CfgDup(coins=tuple(x.strip().upper() for x in a.coins.split(','))) if a.coins else D.CfgDup()
    except Exception as e:
        sys.exit(f'--coins invalido: {e}')
    if cfg.coins != D.CfgDup().coins:          # chief 4-Dic (review): --coins DESACTIVADO para envio real; las cuotas/topes son por run y un subconjunto/duplicado/reanudacion con otro plan los rompe. Solo el modo seco lo admite.
        if a.confirmo_dinero_real:
            sys.exit('--coins distinto del plan completo ETH,SOL,XRP no se admite con envio real (topes por sesion/cuotas por moneda no son cruzados entre runs)')
    ok, mot = D.verificar_firma()
    v4, v6 = D.resolver_ips(D.HOST, 'v4'), D.resolver_ips(D.HOST, 'v6')
    ip_a, ip_b, ip_v6 = D.elegir_ips(v4, v6, a.ip_a, a.ip_b, a.ip_v6)
    out = a.out or os.path.join(D.BASE_OUT, f'ses{a.sesion}_' + time.strftime('%Y%m%dT%H%M%SZ', time.gmtime()))
    if a.confirmo_dinero_real:
        try:
            out = D.exigir_out_en_base(out, ('ses',))                              # fail-closed: fuera de BASE_OUT escaparia al tope global (3 rellenos / 0,20 $)
        except D.Invariante as e:
            sys.exit(str(e))
    if not a.confirmo_dinero_real:
        print(json.dumps(dict(modo='SECO', firma_ok=ok, firma_motivo=mot, ips=dict(a=ip_a, b=ip_b, v6=ip_v6), out=out, cfg_sha=cfg.sha(), plan_slots=len(D.plan_sesion(cfg, a.sesion)),
                              ordenes=sum(s.n_ordenes for s in D.plan_sesion(cfg, a.sesion))), indent=1))
        return 0
    if not ok:
        sys.exit(f'firma de Javi NO verificada ({mot}): NO envio')
    D.exigir_aislamiento()
    mot_env = D.estado_entorno(cfg)
    if mot_env:
        sys.exit('entorno no apto (A7): ' + '; '.join(mot_env))
    fds = C.tomar_locks(cfg.wallet, out, wallet_lock=True)
    if fds is None:
        sys.exit('otra instancia usa esta wallet o este --out (lock): NO envio')
    fds_aj, mot_aj = D.exclusion_mutua()
    if mot_aj:
        C.liberar_locks(fds); sys.exit('exclusion mutua (P1b / paquete_l / ejecutor B-K / otro DUP): ' + '; '.join(mot_aj) + ': NO envio')
    fds = list(fds) + list(fds_aj)
    import dup_backend_real as B
    be = B.BackendReal(cfg, os.path.join(out, 'cancel_evid'))
    tA, tB, tV6 = D.Transporte('A', 'v4', ip_a, timeout_s=cfg.timeout_delete_s), D.Transporte('B', 'v4', ip_b, timeout_s=cfg.timeout_delete_s), D.Transporte('V6', 'v6', ip_v6, timeout_s=cfg.timeout_delete_s)
    entradas = dict(ficha_sha256=D.FICHA_SHA256, firma_sha256=D.sha256_fichero(D.FIRMA), ips=dict(a=ip_a, b=ip_b, v6=ip_v6, v4_resueltas=v4, v6_resueltas=v6), vendor_hashes=D.sha256_fichero(D.PL_DIR + '/vendor/VENDOR_HASHES.json'))
    cr = D.Corrida(out, f'dup_ses{a.sesion}', dict(cfg=dataclasses.asdict(cfg), sesion=a.sesion, cfg_sha=cfg.sha()), entradas, D.sha_codigo(extra=[D.PL_DIR + '/pl_core.py', D.PL_DIR + '/pl_sender_real.py']))
    prev_h = {}
    try:
        en = Ensayo(cfg, be, tA, tB, tV6, cr, a.sesion)                           # dentro del try: si __init__ falla, el finally cierra canal/Corrida/locks
        prev_h = en.instala_handlers()
        A.registrar_run(D.BASE_OUT, out, a.sesion)                                  # registro global DESPUES de crear el ledger (un sys.exit antes no deja un run registrado sin ledger) y ANTES de enviar nada
        inf = en.ejecutar(entradas['ips'])
    finally:
        for s_, h_ in prev_h.items():
            signal.signal(s_, h_)
        be.cerrar(); cr.cerrar(); C.liberar_locks(fds)
    print(json.dumps(dict(status=inf['status'], codigo=inf['codigo_abort'], motivo=inf['motivo'], out=out), indent=1))
    return 0 if inf['status'] in ('COMPLETE', 'PARTIAL') else 2


if __name__ == '__main__':
    sys.exit(main())
