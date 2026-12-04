#!/usr/bin/env python3
"""dup_medicion_previa.py -- (a) MEDICION PREVIA DUP con 0 ORDENES REALES (firma de Javi 4-Dic, punto 2): pares de DELETE /order de un HASH INEXISTENTE con la clave de la wallet dedicada (la de B/P1b).
Una DELETE de un oid que no existe no puede cancelar nada ni crear nada: no hay POST en este script (el transporte solo admite DELETE /order y GET /time; ademas el firmador real neutraliza post_order). Cuesta ~160 tokens de cancelacion
(Standard: 80/s, rafaga 120; el ritmo aqui es <= 2 req/s). Mide RTT HTTP de cada pierna (NO latencia de efecto: eso solo lo da el ensayo real (b)).
BRAZOS (orden determinista por hash(semilla|run|slot)):
  PAR  : el MISMO hash inexistente por la pierna A (IP v4 #1 de Cloudflare) y por la B (IP v4 #2) a la vez (barrera) => independencia/correlacion de RTT entre IPs distintas.
  CTRL : un DELETE por UNA pierna, alternando A / V6 / B / V6 (la pierna v6 es SOLO control: Hetzner->v6 de Cloudflare tiene un desvio de ~22 ms) => Delta v4-v6 dentro del MISMO run.
Se registran las cabeceras Poly-RateLimit-* y Retry-After de CADA respuesta (coste real en tokens de un DELETE duplicado / a hash inexistente).
ABORTOS (fail-closed): cualquier 429 o Poly-RateLimit-Warning | 401/403 | clase de respuesta != 'invalidada' (semantica inesperada: se para y se revisa) | sin_respuesta > 2 % (o >= 3) | peer != IP fijada o v6 en una pierna v4 |
> 3 pares con skew > 5 ms | entorno (carga, disco). Reinicio: ledger idempotente; un slot a medias se REPITE (DELETE de hash inexistente: sin efecto) con un numero de intento nuevo y solo cuenta el intento cerrado.
Uso: python3 -I dup_medicion_previa.py [--ejecuta] [--out DIR]   (sin --ejecuta: seco, 0 peticiones, imprime el plan)"""
import argparse, collections, dataclasses, hashlib, json, os, sys, time

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import dup_core as D
C = D.C


@dataclasses.dataclass(frozen=True)
class CfgPrevia:
    n_par: int = 40
    n_ctrl: int = 80                         # rotacion A,V6,B,V6 => 20 A, 40 V6, 20 B  (>= 40 v4 y >= 40 v6 con las piernas A/B de control)
    slot_s: float = 1.0                      # <= 1 slot/s => <= 2 DELETE/s
    timeout_s: float = 1.5
    skew_max_ms: float = 5.0
    pares_skew_malos_max: int = 3
    a5_umbral: float = 0.02
    abs_min: int = 3
    min_den: int = 20
    max_delete: int = 200                    # tope duro de DELETE del run
    seed: int = 20261204
    rotacion: tuple = ('A', 'V6', 'B', 'V6')
    carga_max_por_nucleo: float = 3.0
    hc_min_libre_gb: float = 10.0
    raiz_min_libre_gb: float = 0.5

    def sha(self): return hashlib.sha256(json.dumps(dataclasses.asdict(self), sort_keys=True).encode()).hexdigest()


def plan(cfg, run_id):
    """[(slot_id, arm, leg)] determinista: PAR (leg '') y CTRL (leg de la rotacion), mezclados por hash(semilla|run|clave)."""
    items = [('PAR', '', k) for k in range(cfg.n_par)] + [('CTRL', cfg.rotacion[k % len(cfg.rotacion)], k) for k in range(cfg.n_ctrl)]
    items.sort(key=lambda t: D._h(cfg.seed, run_id, t[0], t[2]))
    return [(f'p{i:03d}', arm, leg) for i, (arm, leg, _k) in enumerate(items)]


def hash_inexistente(cfg, run_id, slot_id):
    """oid de 32 bytes (0x + 64 hex) DERIVADO de (semilla, run, slot): un reinicio reproduce el mismo y no puede coincidir con ninguna orden real (no se firmo nada con el)."""
    return '0x' + hashlib.sha256(f'{cfg.seed}|dup-prev|{run_id}|{slot_id}'.encode()).hexdigest()


def contadores_desde_ledger(filas, skew_max_ms):
    """Contadores de aborto (P1/P4/P5/LIM) reconstruidos del LEDGER: un reinicio NO los pone a 0 (cuentan TODOS los DELETE enviados, tambien los de intentos repetidos)."""
    c = collections.Counter(); par_vistos = set()
    for r in filas:
        k = r.get('k')
        if k == 'delete':
            if not r.get('sin_envio'):
                c['delete_total'] += 1
            if r.get('rl'):
                c['con_cabeceras_rl'] += 1
                if 'poly-ratelimit-warning' in r['rl']:
                    c['rl_warning'] += 1
            if r.get('clase') == 'sin_respuesta':
                c['sin_respuesta'] += 1
            if r.get('clase') == 'http429' or r.get('status') == 429:
                c['http429'] += 1
            if r.get('modo') == 'par' and (r.get('clave'), r.get('intento')) not in par_vistos:
                par_vistos.add((r.get('clave'), r.get('intento')))
                if r.get('skew_ms') is None or r['skew_ms'] > skew_max_ms:
                    c['pares_skew_malos'] += 1
        elif k == 'slot_cerrado':
            c['slots_cerrados'] += 1
    return c


class Previa:
    def __init__(self, cfg, firmar, tA, tB, tV6, corrida, run_id, reloj_ns=time.time_ns, mono=time.monotonic, dormir=time.sleep, par=D.lanzar_par, entorno_fn=None):
        self.cfg, self.firmar, self.tA, self.tB, self.tV6, self.cr, self.run_id = cfg, firmar, tA, tB, tV6, corrida, run_id
        self.now, self.mono, self.dormir, self.par = reloj_ns, mono, dormir, par
        self.entorno_fn = entorno_fn or (lambda: D.estado_entorno(cfg))
        self.led = corrida.led; self.cont = contadores_desde_ledger(corrida.led.filas, cfg.skew_max_ms); self.plan = plan(cfg, run_id)
        self.cerrados = {r['clave'] for r in self.led.filas if r.get('k') == 'slot_cerrado'}

    def _ledger(self, k, clave, n=0, **kw):
        row = self.led.add(k, clave, n, t_ns=self.now(), seq=n, **kw)
        if self.led.fallos_escritura:
            raise D.Abort('A7', 'escrituras fallidas del ledger', 'FAILED')
        return row

    FATALES = ('P1', 'P2', 'P3', 'P4', 'P5', 'INV', 'EXC')

    def chequea_reanudacion(self):
        """Un run abortado por P1 (429/Warning), P2 (auth), P3 (semantica), P4 (sin_respuesta), P5 (skew), INV o excepcion NO se reanuda (abrir run nuevo tras revisar): fila `abort` del ledger, 429/Warning
        contados en el ledger o manifiesto previo FAILED con esos codigos => BLOCKED antes de cualquier peticion."""
        mot = []; cod = None
        if self.cont['http429'] > 0:
            mot.append(f"{self.cont['http429']} respuestas 429 en el ledger"); cod = 'P1'
        if self.cont['rl_warning'] > 0:
            mot.append(f"{self.cont['rl_warning']} Poly-RateLimit-Warning en el ledger"); cod = cod or 'P1'
        for r in self.led.filas:
            if r.get('k') == 'abort' and r.get('codigo') in self.FATALES:
                mot.append(f"abort previo {r.get('codigo')}"); cod = cod or r.get('codigo')
        pm = getattr(self.cr, 'prev_manifest', None) or {}
        if pm.get('status') == 'FAILED' and pm.get('codigo_abort') in self.FATALES:
            mot.append(f"manifiesto previo FAILED {pm.get('codigo_abort')}"); cod = cod or pm.get('codigo_abort')
        if mot:
            raise D.Abort(cod or 'P1', 'no se reanuda un run abortado por seguridad (abrir run nuevo tras revisar): ' + '; '.join(mot), 'BLOCKED')

    def _intento(self, sid):
        return sum(1 for r in self.led.filas if r.get('k') == 'slot_intento' and r.get('clave') == sid)

    def _registra(self, sid, intento, idx, r, oid, modo, skew):
        self._ledger('delete', sid, intento * 10 + idx, intento=intento, leg=r.get('leg'), familia=r.get('familia'), ip=r.get('ip'), modo=modo, oid=oid, t_send_ns=r.get('t_send_ns'), t_resp_ns=r.get('t_resp_ns'),
                     rtt_ms=r.get('rtt_ms'), status=r.get('status'), clase=r.get('clase'), cuerpo=r.get('cuerpo'), cuerpo_txt=r.get('cuerpo_txt'), rl=r.get('rl'), http_version=r.get('http_version'), peer=r.get('peer'),
                     local=r.get('local'), skew_ms=skew, exc_tipo=r.get('exc_tipo'), exc=r.get('exc'), sin_envio=r.get('sin_envio'), hilo_colgado=r.get('hilo_colgado'), invariante=r.get('invariante'))
        if not r.get('sin_envio'):
            self.cont['delete_total'] += 1
        if r.get('rl'):
            self.cont['con_cabeceras_rl'] += 1

    def _chequea_rl(self, rs):
        """Warning en CUALQUIER pierna => P1, DESPUES de registrar todas las respuestas del slot (la 2.a pierna tambien queda en el ledger)."""
        for r in rs:
            if r.get('rl') and 'poly-ratelimit-warning' in r['rl']:
                raise D.Abort('P1', f"Poly-RateLimit-Warning: {r['rl']}", 'FAILED')

    def _evalua(self, rs):
        c = self.cfg
        r429 = [r for r in rs if r.get('clase') == 'http429' or r.get('status') == 429]          # PRIMERO todas las respuestas (un 429 en la 2.a pierna gana a un invariante/auth/clase de la 1.a)
        if r429:
            self.cont['http429'] += len(r429); raise D.Abort('P1', f"HTTP 429 leg {r429[0].get('leg')} rl={r429[0].get('rl')}", 'FAILED')
        for r in rs:
            if r.get('invariante'):
                raise D.Abort('INV', f"transporte: {r['invariante']}", 'FAILED')
            cl = r.get('clase')
            if cl == 'auth':
                raise D.Abort('P2', f"auth {r.get('status')}: credencial/derivacion API (no se reintenta)", 'FAILED')
            if cl == 'sin_respuesta':
                self.cont['sin_respuesta'] += 1
            elif cl != 'invalidada':
                raise D.Abort('P3', f"clase inesperada {cl!r} (status {r.get('status')}, cuerpo {str(r.get('cuerpo') or r.get('cuerpo_txt'))[:200]}): semantica del DELETE de hash inexistente por revisar", 'FAILED')
        n = max(self.cont['delete_total'], 1); k = self.cont['sin_respuesta']
        if k >= c.abs_min or (n >= c.min_den and k / n > c.a5_umbral):
            raise D.Abort('P4', f'sin_respuesta {k}/{n}', 'FAILED')

    def slot(self, sid, arm, leg):
        c = self.cfg; oid = hash_inexistente(c, self.run_id, sid); intento = self._intento(sid)
        self._ledger('slot_intento', sid, intento, arm=arm, leg=leg, oid=oid)
        if self.cont['delete_total'] + (2 if arm == 'PAR' else 1) > c.max_delete:
            raise D.Abort('LIM', f'tope de {c.max_delete} DELETE', 'PARTIAL')
        if arm == 'PAR':
            pa, pb = self.tA.preparar('DELETE', '/order', {'orderID': oid}, self.firmar), self.tB.preparar('DELETE', '/order', {'orderID': oid}, self.firmar)
            ra, rb = self.par(lambda: self.tA.enviar(pa), lambda: self.tB.enviar(pb), c.timeout_s + 1.5)
            sk = D.skew_ms(ra, rb)
            self._registra(sid, intento, 0, ra, oid, 'par', sk); self._registra(sid, intento, 1, rb, oid, 'par', sk)
            self._chequea_rl([ra, rb]); self._evalua([ra, rb])          # 429/auth/clase ANTES del chequeo de skew (si no, un 429 saldria como P5)
            if sk is None or sk > c.skew_max_ms:
                self.cont['pares_skew_malos'] += 1
                if self.cont['pares_skew_malos'] > c.pares_skew_malos_max:
                    raise D.Abort('P5', f"{self.cont['pares_skew_malos']} pares con skew > {c.skew_max_ms} ms", 'FAILED')
            rs = []                                                     # ya evaluadas arriba (no se cuentan dos veces)
        else:
            t = {'A': self.tA, 'B': self.tB, 'V6': self.tV6}[leg]
            p = t.preparar('DELETE', '/order', {'orderID': oid}, self.firmar); r = t.enviar(p)
            self._registra(sid, intento, 0, r, oid, 'ctrl_' + leg.lower(), None); rs = [r]; self._chequea_rl(rs)
        self._evalua(rs)
        self._ledger('slot_cerrado', sid, 0, ok=True, intento=intento, arm=arm, leg=leg)
        self.cerrados.add(sid); self.cont['slots_cerrados'] += 1
        self.cr.checkpoint(dict(ultimo_slot=sid, cont=dict(self.cont)))

    def ejecutar(self, ips):
        status = 'PARTIAL'; motivo = codigo = None
        try:
            self.chequea_reanudacion()
            mot = self.entorno_fn()
            if mot:
                raise D.Abort('P6', '; '.join(mot), 'BLOCKED')
            for t in (self.tA, self.tB, self.tV6):
                r = t.calienta()
                if r.get('status') != 200 or r.get('invariante'):
                    raise D.Abort('P6', f"pierna {t.nombre} ({t.ip}) sin GET /time 200: {r.get('status')} {r.get('exc_tipo')} {r.get('invariante')}", 'BLOCKED')
                self._ledger('calentamiento', t.nombre, self._n_cal(t.nombre), leg=t.nombre, ip=t.ip, rtt_ms=r.get('rtt_ms'), peer=r.get('peer'), local=r.get('local'), http_version=r.get('http_version'))
            for sid, arm, leg in self.plan:
                if sid in self.cerrados:
                    continue
                t0 = self.mono(); self.slot(sid, arm, leg)
                resto = self.cfg.slot_s - (self.mono() - t0)
                if resto > 0:
                    self.dormir(resto)
            status = 'COMPLETE' if len(self.cerrados) == len(self.plan) else 'PARTIAL'
        except D.Abort as a:
            status, motivo, codigo = a.status, a.motivo, a.codigo; self.cr.log(f'ABORT {a}', err=True); self._registra_abort(a)
        except BaseException as e:
            status, motivo, codigo = 'FAILED', f'{type(e).__name__}: {str(e)[:200]}', 'EXC'; self.cr.log(f'EXCEPCION {motivo}', err=True); self._registra_abort(D.Abort('EXC', motivo, 'FAILED'))
        inf = dict(status=status, codigo_abort=codigo, motivo=motivo, ordenes_reales=0, cobertura=self.cobertura(), analisis=resumen_previa(self.led.filas), ips=ips,
                   reproduccion=f'{D.PY_REAL} -I {D.HERE}dup_medicion_previa.py --ejecuta --out {self.cr.dir}', nota='RTT de GET/DELETE (no latencia de efecto); mecanico, no veredicto')
        C.escribir_con_fallback(self.cr.P('informe_final.json'), inf, f'dup_prev_{self.run_id}_informe.json')
        self.cr.manifiesto(status, dict(codigo_abort=codigo, motivo=motivo, cobertura=inf['cobertura']))
        self.cr.log(f'FIN status={status} codigo={codigo} motivo={motivo}')
        return inf

    def _registra_abort(self, a):
        try:
            self._ledger('abort', 'run', 1 + sum(1 for r in self.led.filas if r.get('k') == 'abort'), codigo=a.codigo, motivo=str(a.motivo)[:300], status=a.status)
        except Exception as e:
            self.cr.log(f'no se pudo registrar la fila abort: {type(e).__name__}', err=True)

    def _n_cal(self, nombre):
        return sum(1 for r in self.led.filas if r.get('k') == 'calentamiento' and r.get('clave') == nombre)

    def cobertura(self):
        cerr = {r['clave']: r for r in self.led.filas if r.get('k') == 'slot_cerrado'}
        esperado = collections.Counter(a for _s, a, _l in self.plan); hecho = collections.Counter(a for s, a, _l in self.plan if s in cerr)
        return dict(esperado=dict(esperado), procesado=dict(hecho), missing={a: esperado[a] - hecho.get(a, 0) for a in esperado}, delete_total=self.cont['delete_total'], http429=self.cont['http429'],
                    sin_respuesta=self.cont['sin_respuesta'], pares_skew_malos=self.cont['pares_skew_malos'], duplicados_ledger=self.led.duplicadas, filas_corruptas_ledger=self.led.corruptas,
                    escrituras_fallidas=self.led.fallos_escritura, reintentos_de_slot=sum(1 for r in self.led.filas if r.get('k') == 'slot_intento' and r.get('seq', 0) > 0))


def _remaining(rl):
    try:
        return float(rl.get('poly-ratelimit-remaining'))
    except (TypeError, ValueError, AttributeError):
        return None


def resumen_previa(filas):
    """Pura. Solo cuentan los DELETE del intento CERRADO de cada slot. -> RTT por brazo/familia, correlacion y ganancia G de rtt (PAR), Delta v4-v6 (CTRL), clases/estados y cabeceras de tasa vistas."""
    cerr = {r['clave']: r for r in filas if r.get('k') == 'slot_cerrado' and r.get('ok')}
    dele = collections.defaultdict(list)
    for r in filas:
        if r.get('k') == 'delete' and r['clave'] in cerr and r.get('intento') == cerr[r['clave']].get('intento'):
            dele[r['clave']].append(r)
    par, ctrl = [], collections.defaultdict(list); clases = collections.Counter(); estados = collections.Counter(); rl_claves = set(); rem = []
    for sid, rs in dele.items():
        for r in rs:
            clases[r.get('clase')] += 1; estados[str(r.get('status'))] += 1; rl_claves.update((r.get('rl') or {}).keys())
            if _remaining(r.get('rl')) is not None:
                rem.append(_remaining(r['rl']))
        arm = cerr[sid]['arm']
        if arm == 'PAR':
            a = next((r for r in rs if r.get('leg') == 'A'), None); b = next((r for r in rs if r.get('leg') == 'B'), None)
            if a and b and a.get('rtt_ms') is not None and b.get('rtt_ms') is not None and (a.get('skew_ms') is not None and a['skew_ms'] <= 5.0) and a['clase'] == b['clase'] == 'invalidada':
                par.append((a['rtt_ms'], b['rtt_ms'], a.get('skew_ms')))
        else:
            r = rs[0]
            if r.get('rtt_ms') is not None and r.get('clase') == 'invalidada':
                ctrl['v6' if r['leg'] == 'V6' else 'v4'].append(r['rtt_ms'])
    A_, B_ = [x[0] for x in par], [x[1] for x in par]; M = [min(x[0], x[1]) for x in par]; G = [(abs(x[0] - x[1])) / 2 for x in par]
    c4, c6 = ctrl.get('v4', []), ctrl.get('v6', [])
    return dict(par=dict(n=len(par), spearman_rtt=D.spearman(A_, B_), rtt_a=D.resumen(A_), rtt_b=D.resumen(B_), rtt_min=D.resumen(M), G_rtt_simetrica=D.resumen(G), skew_ms=D.resumen([x[2] for x in par]),
                         reduccion_p90_min_vs_a=(1 - D.percentil(M, 90) / D.percentil(A_, 90)) if par and D.percentil(A_, 90) else None),
                ctrl=dict(v4=D.resumen(c4), v6=D.resumen(c6), delta_p50_v4_menos_v6=(D.percentil(c4, 50) - D.percentil(c6, 50)) if c4 and c6 else None, n_v4=len(c4), n_v6=len(c6), exploratorio=(len(c4) < 40 or len(c6) < 40)),
                clases=dict(clases), estados_http=dict(estados), cabeceras_ratelimit_vistas=sorted(rl_claves), remaining=D.resumen(rem),
                nota_tasa='sin cabeceras Poly-RateLimit-* en ninguna respuesta: no se puede medir el coste en tokens' if not rl_claves else 'ver remaining (primeros valores en el ledger)')


def construir_parser():
    ap = argparse.ArgumentParser(description='Medicion previa DUP: 0 ordenes reales (DELETE pareado de hash inexistente). Sin --ejecuta: seco.')
    ap.add_argument('--ejecuta', action='store_true'); ap.add_argument('--out', default=None); ap.add_argument('--ip-a', default=None); ap.add_argument('--ip-b', default=None); ap.add_argument('--ip-v6', default=None)
    return ap


def main(argv=None):
    a = construir_parser().parse_args(argv); cfg = CfgPrevia(); cfgd = D.CfgDup()
    ok, mot = D.verificar_firma()
    v4, v6 = D.resolver_ips(D.HOST, 'v4'), D.resolver_ips(D.HOST, 'v6')
    ip_a, ip_b, ip_v6 = D.elegir_ips(v4, v6, a.ip_a, a.ip_b, a.ip_v6)
    run_id = time.strftime('%Y%m%dT%H%M%SZ', time.gmtime()); out = a.out or os.path.join(D.BASE_OUT, 'prev_' + run_id)
    if a.out and os.path.exists(os.path.join(out, 'run_manifest.json')):
        run_id = json.load(open(os.path.join(out, 'run_manifest.json')))['parametros']['run_id']            # reanudar: mismo run_id => mismos hashes y plan
    if not a.ejecuta:
        print(json.dumps(dict(modo='SECO', firma_ok=ok, firma_motivo=mot, ips=dict(a=ip_a, b=ip_b, v6=ip_v6, v4_resueltas=v4, v6_resueltas=v6), out=out, run_id=run_id, cfg_sha=cfg.sha(), slots=len(plan(cfg, run_id)),
                          delete_previstos=2 * cfg.n_par + cfg.n_ctrl, ordenes_reales=0), indent=1))
        return 0
    try:
        out = D.exigir_out_en_base(out, ('prev_',))
    except D.Invariante as e:
        sys.exit(str(e))
    if not ok:
        sys.exit(f'firma de Javi NO verificada ({mot}): NO ejecuto')
    D.exigir_aislamiento()
    mot_env = D.estado_entorno(cfgd)
    if mot_env:
        sys.exit('entorno no apto: ' + '; '.join(mot_env))
    fds = C.tomar_locks(cfgd.wallet, out, wallet_lock=True)
    if fds is None:
        sys.exit('otra instancia usa esta wallet o este --out (lock): NO ejecuto')
    fds_aj, mot_aj = D.exclusion_mutua()
    if mot_aj:
        C.liberar_locks(fds); sys.exit('exclusion mutua (P1b / paquete_l / ejecutor B-K / otro DUP): ' + '; '.join(mot_aj) + ': NO ejecuto')
    fds = list(fds) + list(fds_aj)
    import dup_backend_real as B
    firmador = B.FirmadorReal(cfgd)
    tA, tB, tV6 = D.Transporte('A', 'v4', ip_a, timeout_s=cfg.timeout_s), D.Transporte('B', 'v4', ip_b, timeout_s=cfg.timeout_s), D.Transporte('V6', 'v6', ip_v6, timeout_s=cfg.timeout_s)
    ips = dict(a=ip_a, b=ip_b, v6=ip_v6)
    cr = D.Corrida(out, f'dup_prev_{run_id}', dict(cfg=dataclasses.asdict(cfg), cfg_sha=cfg.sha(), run_id=run_id), dict(ficha_sha256=D.FICHA_SHA256, firma_sha256=D.sha256_fichero(D.FIRMA), ips=ips, v4_resueltas=v4, v6_resueltas=v6),
                  D.sha_codigo(extra=[D.PL_DIR + '/pl_core.py', D.PL_DIR + '/pl_sender_real.py']))
    try:
        inf = Previa(cfg, firmador.firmar_delete, tA, tB, tV6, cr, run_id).ejecutar(ips)
    finally:
        cr.cerrar(); C.liberar_locks(fds)
    print(json.dumps(dict(status=inf['status'], codigo=inf['codigo_abort'], motivo=inf['motivo'], out=out), indent=1))
    return 0 if inf['status'] in ('COMPLETE', 'PARTIAL') else 2


if __name__ == '__main__':
    sys.exit(main())
