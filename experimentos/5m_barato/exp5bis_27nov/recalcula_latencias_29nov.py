#!/usr/bin/env python3
"""recalcula_latencias_29nov.py --run DIR [--run DIR ...] [--ancla-dir D] [--permite-previo] [--hoy ISO] [--sin-escribir]   (29-Nov, ANEXO6 punto 4/5).
Enganchado al final de CADA run del ensayo (P1b/BTC): (1) para cada --run sin salida de ancla en --ancla-dir, ejecuta ancla_p1b_28nov.py (firma de tamano, ventana por seq, censura contada) con nice/ulimit;
(2) reconstruye latencias_vigentes con TODAS las salidas de ancla del directorio (las guardas de latencias_vigentes.evalua_guardas deciden que run entra: edad <=14 d, envio vigente, chrony +-5 ms, run_manifest);
(3) escribe una VERSION nueva (latencias_vigentes_<sha16>.json, intocable) y actualiza el puntero. Fail-closed: sin ningun run aceptado => sale con codigo 3 SIN tocar el puntero.
0 red, 0 ordenes. Pesado solo el paso (1): lanzar por scripts/cron_pesado.sh, fuera de 06:00-09:30Z y de 22:00-02:45Z."""
import argparse, glob, os, subprocess, sys, json, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import latencias_vigentes as LV
ANCLA_DIR = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/ancla/'
PAQ = LV.PAQUETE_L_DIR


def _ancla_valida(path):
    """Un JSON de ancla cacheado solo vale si se parsea y trae `runs` (un fichero a medias por un crash NO se reutiliza)."""
    try:
        d = json.load(open(path))
        return isinstance(d.get('runs'), list) and bool(d.get('sha256_resultado'))
    except (OSError, ValueError, AttributeError):
        return False


def ancla_de(run_dir, ancla_dir):
    run = os.path.basename(run_dir.rstrip('/')); out = os.path.join(ancla_dir, f'ancla_{run}.json')
    meta = LV.meta_run(run_dir)
    if meta is None or meta.get('status_final') is None:                      # run sin manifest o aun en marcha: no se ancla ni se cachea (fail-closed; se reintenta cuando termine)
        raise SystemExit(f'run {run}: sin run_manifest o sin status_final (en marcha / ilegible): no se ancla')
    if os.path.exists(out) and _ancla_valida(out):
        return out
    if os.path.exists(out):                                                   # a medias/corrupto: se aparta, no se pisa en silencio
        os.replace(out, f'{out}.corrupto_{int(dt.datetime.now().timestamp())}')
    os.makedirs(ancla_dir, exist_ok=True)
    cmd = f"ulimit -v 3000000; exec nice -n 19 ionice -c3 python3 -I -B {HERE}/ancla_p1b_28nov.py --run {run_dir} --out {out}"
    try:
        r = subprocess.run(['bash', '-c', cmd], capture_output=True, text=True, timeout=1800)
    except subprocess.TimeoutExpired:
        raise SystemExit(f'ancla_p1b {run}: timeout 1800 s')
    if not _ancla_valida(out):                                                # el rc NO es fiable: se verifica el JSON recien escrito
        raise SystemExit(f'ancla_p1b no produjo {out} valido: {r.stderr[-600:]}')
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(allow_abbrev=False)
    ap.add_argument('--run', action='append', default=[]); ap.add_argument('--ancla-dir', default=ANCLA_DIR); ap.add_argument('--permite-previo', action='store_true')
    ap.add_argument('--hoy'); ap.add_argument('--sin-escribir', action='store_true'); ap.add_argument('--versiones-dir', default=LV.VERSIONES_DIR); ap.add_argument('--puntero', default=LV.JSON_VIGENTE)
    ns = ap.parse_args(argv)
    for r in ns.run:
        ancla_de(r if os.path.isabs(r) else os.path.join(PAQ, r), ns.ancla_dir)
    anclas = sorted(glob.glob(os.path.join(ns.ancla_dir, 'ancla_*.json')))
    if not anclas:
        print('BLOCKED: sin salidas de ancla'); return 3
    hoy = dt.datetime.fromisoformat(ns.hoy.replace('Z', '+00:00')) if ns.hoy else None
    if hoy is not None and hoy.tzinfo is None:
        hoy = hoy.replace(tzinfo=dt.timezone.utc)                              # un --hoy sin zona se toma UTC (restar naive-aware revienta)
    d = LV.construye(anclas, hoy=hoy, permite_previo=ns.permite_previo)
    ok = [r for r in d['runs'] if r.get('estado') == 'COMPLETE']
    if not ok:
        print('BLOCKED: ningun run pasa las guardas (puntero intacto):', json.dumps([(r.get('run'), r.get('motivos')) for r in d['runs']])[:800]); return 3
    prov = set((d.get('D_post') or {}).get('ack_runs_provisionales_excluidos') or [])
    no_prov = [r for r in ok if r['run'] not in prov]
    n_dpost = (d.get('D_post') or {}).get('n') or 0
    if not no_prov or n_dpost == 0:                                            # ronda 13: sin run NO provisional o sin D_post (n==0) no se escribe version ni se mueve el puntero (un D_post vacio degradaria el vigente)
        print(f'BLOCKED: sin run no provisional ({len(no_prov)}; provisionales {sorted(prov)}) o D_post n={n_dpost}==0: no se escribe version ni se mueve el puntero'); return 3
    if ns.sin_escribir:
        print('sin escribir; runs aceptados', [r['run'] for r in ok]); return 0
    ruta, d2 = LV.escribe_version(d, ns.versiones_dir, ns.puntero)
    print('latencias_vigentes', ruta, 'sha256_contenido', d2['sha256_contenido'][:16], 'runs aceptados', [r['run'] for r in ok], 'rechazados', [(r['run'], r.get('motivos')) for r in d['runs'] if r.get('estado') != 'COMPLETE'])
    for c in LV.MONEDAS:
        for t, tab in (('alta', 'L_alta_central'), ('cancel', 'L_cancel_central')):
            x = d2[tab][c]; print(c, t, 'rx', x['rx_ms'], 'n', x['n'], 'usable' if x['usable_central'] else 'NO_USABLE', '|', x['calidad'][:70])
    print('D_det', {k: d2['D_det_a_DELETE'].get(k) for k in ('estado', 'n', 'p50', 'p90')})
    return 0


if __name__ == '__main__':
    sys.exit(main())
