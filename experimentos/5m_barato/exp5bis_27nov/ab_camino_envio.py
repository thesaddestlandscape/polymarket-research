#!/usr/bin/env python3
"""ab_camino_envio.py -- A/B de un CAMINO DE ENVIO nuevo frente a runs de referencia (5-Dic, ronda 12). Solo LEE los runs; solo escribe el informe y, con --registrar, UNA entrada en `latencias_versiones/caminos_validados.json`.

  python3 ab_camino_envio.py --run-nuevo DIR --runs-ref DIR [DIR...] [--ancla-dir D] [--informe F] [--registrar --aprobado-por NOMBRE]

Por moneda calcula dp50 = p50(nuevo) - p50(referencias agrupadas) y su IC90 por bootstrap (semilla fija) para L_alta y L_cancel (anclas `lo`, lat_ex_ms) y D_post (ledger: t_send - t_decision).
Veredicto PASA solo si en ETH/SOL/XRP las TRES metricas tienen n>=10 en ambos grupos y |dp50| <= 10 ms; BTC es informativo. Datos insuficientes => NO_CONCLUYE (nunca PASA). Falla => FALLA.
--registrar solo escribe si el veredicto es PASA en ESTA ejecucion, `--aprobado-por` no esta vacio, el run nuevo tiene `sha_camino_envio` y pasa el resto de guardas (edad/chrony/status) y las referencias tienen un camino YA validado. Nunca registra solo.
Las anclas se toman de `ancla_<run>.json` (`recalcula_latencias_29nov.ancla_de`, que las genera con `ancla_p1b_28nov.py` si faltan: pesado; nice 19, fuera de 06-09Z)."""
import argparse, datetime as dt, fcntl, json, os, random, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import latencias_vigentes as LV

UMBRAL_MS = 10.0; N_MIN = 10; B_BOOT = 2000; SEED = 12345
DECISIVAS = ('ETH', 'SOL', 'XRP'); METRICAS = ('L_alta', 'L_cancel', 'D_post'); MONEDAS = ('BTC', 'ETH', 'SOL', 'XRP')


def _anclas(run_dir, ancla_dir):
    import recalcula_latencias_29nov as RC
    return json.load(open(RC.ancla_de(run_dir, ancla_dir)))


def muestras_de_run(run_dir, ancla_dir):
    """-> {metrica: {coin: [ms...]}} de UN run: L_alta/L_cancel = lat_ex_ms de anclas `lo` (estado ancla); D_post = ledger (t_send - t_decision)."""
    out = {m: {c: [] for c in MONEDAS} for m in METRICAS}
    for r in _anclas(run_dir, ancla_dir)['runs']:
        if r.get('estado') != 'COMPLETE': continue                                                  # ronda 13: como `construye`, solo entradas COMPLETE
        firma = bool((r.get('cobertura') or {}).get('firma_tamano'))
        for f in r.get('anclas', []):
            if f.get('coin') == 'BTC' and not firma: continue                                       # ... y BTC sin firma de tamano nunca (ANEXO6 §4)
            if f.get('estado') == 'ancla' and f.get('clase') == 'lo' and f.get('coin') in MONEDAS:
                out['L_alta' if f['tipo'] == 'alta' else 'L_cancel'][f['coin']].append(float(f['lat_ex_ms']))
    for c, d in LV._ledger_ack(run_dir).items():
        if c in MONEDAS: out['D_post'][c].extend(d.get('d_post', []))
    return out


def _p50(v): return statistics.median(v)


def dp50_boot(nuevo, ref, rng):
    """dp50 y su IC90 (percentiles 5-95 de B_BOOT remuestreos de cada grupo). None si algun grupo tiene n < N_MIN."""
    if len(nuevo) < N_MIN or len(ref) < N_MIN: return dict(n_nuevo=len(nuevo), n_ref=len(ref), dp50_ms=None, ic90=None)
    d = _p50(nuevo) - _p50(ref); bs = sorted(_p50([rng.choice(nuevo) for _ in nuevo]) - _p50([rng.choice(ref) for _ in ref]) for _ in range(B_BOOT))
    return dict(n_nuevo=len(nuevo), n_ref=len(ref), dp50_ms=round(d, 3), ic90=[round(bs[int(0.05 * B_BOOT)], 3), round(bs[int(0.95 * B_BOOT) - 1], 3)])


def compara(nuevo, refs):
    """nuevo: {metrica:{coin:[]}}; refs: lista de lo mismo. -> (tabla {metrica:{coin:{...}}}, veredicto)."""
    rng = random.Random(SEED); tabla = {}; veredicto = 'PASA'
    for m in METRICAS:
        tabla[m] = {}
        for c in MONEDAS:
            ref = [x for R in refs for x in R[m][c]]; t = tabla[m][c] = dp50_boot(nuevo[m][c], ref, rng)
            if c not in DECISIVAS: t['informativo'] = True; continue
            if t['dp50_ms'] is None: veredicto = 'NO_CONCLUYE' if veredicto == 'PASA' else veredicto
            elif abs(t['dp50_ms']) > UMBRAL_MS: veredicto = 'FALLA'
            elif t['ic90'][0] < -UMBRAL_MS or t['ic90'][1] > UMBRAL_MS: veredicto = 'NO_CONCLUYE' if veredicto == 'PASA' else veredicto      # ronda 13: PASA exige TODO el IC90 dentro de +-UMBRAL_MS
    return tabla, veredicto


def main(argv=None):
    ap = argparse.ArgumentParser(allow_abbrev=False)
    ap.add_argument('--run-nuevo', required=True); ap.add_argument('--runs-ref', nargs='+', required=True); ap.add_argument('--ancla-dir', default=None); ap.add_argument('--informe', default=None)
    ap.add_argument('--registrar', action='store_true'); ap.add_argument('--aprobado-por', default=''); ap.add_argument('--registro', default=LV.CAMINOS_VALIDADOS); ap.add_argument('--hoy')
    ns = ap.parse_args(argv)
    import recalcula_latencias_29nov as RC
    ancla_dir = ns.ancla_dir or RC.ANCLA_DIR
    hoy = dt.datetime.fromisoformat(ns.hoy.replace('Z', '+00:00')) if ns.hoy else dt.datetime.now(dt.timezone.utc)
    if hoy.tzinfo is None: hoy = hoy.replace(tzinfo=dt.timezone.utc)                                 # ronda 13: --hoy sin zona = UTC
    mn = LV.meta_run(ns.run_nuevo); mrs = [LV.meta_run(r) for r in ns.runs_ref]
    if mn is None or any(m is None for m in mrs): print('BLOCKED: run_manifest ilegible/ausente'); return 3
    sha_n = mn.get('sha_camino_envio'); validados = {e['sha_camino_envio'] for e in LV.carga_caminos_validados(ns.registro)}
    motivos = []
    if not sha_n: motivos.append('el run nuevo no tiene sha_camino_envio')
    b, _a = LV.evalua_guardas(mn, True, hoy, permite_previo=True, validados=validados); motivos += [f'guarda_run_nuevo:{x}' for x in b]
    _ok_av = ('requiere_ab', 'sin_firma_de_tamano')
    motivos += [f'aviso_run_nuevo:{x}' for x in _a if not str(x).startswith(_ok_av)]                  # ronda 13: cualquier aviso salvo requiere_ab/sin_firma_de_tamano (bloqueado_por_firmador, firmador_roto_en_fase_b, run_parcial...) => NO_CONCLUYE
    for m in mrs:
        if LV.sha_camino_efectivo(m) not in validados: motivos.append(f'referencia {m.get("run_id")} con camino NO validado')
        bm, am = LV.evalua_guardas(m, True, hoy, permite_previo=False, validados=validados)           # ronda 13: cada referencia pasa por las guardas (sin permiso de previo)
        motivos += [f'guarda_ref:{m.get("run_id")}:{x}' for x in bm]
        motivos += [f'aviso_ref:{m.get("run_id")}:{x}' for x in am if str(x).startswith(('bloqueado_por_firmador', 'firmador_roto_en_fase_b'))]
    nuevo = muestras_de_run(ns.run_nuevo, ancla_dir); refs = [muestras_de_run(r, ancla_dir) for r in ns.runs_ref]
    tabla, veredicto = compara(nuevo, refs)
    if motivos and veredicto == 'PASA': veredicto = 'NO_CONCLUYE'
    inf = dict(version='ab_camino_envio_5dic_v1', generado_utc=hoy.strftime('%Y-%m-%dT%H:%M:%SZ'), run_nuevo=ns.run_nuevo, sha_camino_envio_nuevo=sha_n, runs_ref=ns.runs_ref, sha_camino_envio_ref=[LV.sha_camino_efectivo(m) for m in mrs],
               umbral_ms=UMBRAL_MS, n_min=N_MIN, bootstrap=dict(B=B_BOOT, seed=SEED, ic='90%'), decisivas=list(DECISIVAS), tabla=tabla, motivos_no_concluye=motivos, veredicto=veredicto)
    ruta = ns.informe or os.path.join(LV.VERSIONES_DIR, f'ab_{(sha_n or "sin_sha")[:12]}_{hoy.strftime("%Y%m%dT%H%M%SZ")}.json')
    os.makedirs(os.path.dirname(os.path.abspath(ruta)), exist_ok=True); tmp = ruta + '.tmp'; json.dump(inf, open(tmp, 'w'), indent=1, sort_keys=True); os.replace(tmp, ruta)
    print(f'veredicto={veredicto} informe={ruta}')
    if not ns.registrar: return 0 if veredicto == 'PASA' else 2
    if veredicto != 'PASA' or not str(ns.aprobado_por).strip() or not sha_n: print('NO REGISTRADO (exige veredicto PASA, --aprobado-por no vacio y sha_camino_envio)'); return 2
    if sha_n in validados: print('ya registrado: nada que escribir'); return 0
    if not os.path.exists(ns.registro): print(f'NO REGISTRADO: registro {ns.registro} ausente (no se recrea vacio)'); return 4
    with open(ns.registro + '.lock', 'a') as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)                                                                # ronda 13: leer-anadir-reemplazar bajo flock
        try: reg = json.load(open(ns.registro))
        except (OSError, ValueError): print(f'NO REGISTRADO: registro {ns.registro} ilegible (no se recrea vacio; rc!=0, nada escrito)'); return 4
        if not isinstance(reg, dict) or not isinstance(reg.get('entradas', []), list): print('NO REGISTRADO: registro con formato inesperado'); return 4
        if any(isinstance(e, dict) and e.get('sha_camino_envio') == sha_n for e in reg.get('entradas', [])): print('ya registrado: nada que escribir'); return 0
        reg.setdefault('entradas', []).append(dict(sha_camino_envio=sha_n, validado_utc=inf['generado_utc'], informe_ab=os.path.abspath(ruta),
                                                   dp50_ms={m: {c: tabla[m][c]['dp50_ms'] for c in MONEDAS} for m in METRICAS}, aprobado_por=ns.aprobado_por.strip()))
        tmp = ns.registro + '.tmp'; json.dump(reg, open(tmp, 'w'), indent=1, ensure_ascii=False); os.replace(tmp, ns.registro)
    print(f'REGISTRADO {sha_n[:12]} en {ns.registro}'); return 0


if __name__ == '__main__':
    sys.exit(main())
