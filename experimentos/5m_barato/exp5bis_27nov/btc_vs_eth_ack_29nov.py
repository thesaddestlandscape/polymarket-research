#!/usr/bin/env python3
"""btc_vs_eth_ack_29nov.py --run DIR [--run DIR ...] [--out J]  (29-Nov, ANEXO6 punto 5, criterio de decision del ensayo BTC). Por run: p50 del ack HTTP (POST y DELETE) de BTC y de ETH/SOL/XRP de LOS MISMOS runs (round-robin, 1 orden en vuelo => sin congestion propia);
cociente BTC / mediana(ETH,SOL,XRP, cada una con >=10 acks) por run; IC90 por RUNS (t de Student sobre los cocientes por run; n_runs<2 => sin IC). Lectura: cociente p50 >= 2 con IC90 por runs > 1 => BTC es LENTO DE MERCADO; cociente ~1 (IC90 contiene 1) => ritmo comun. Solo LEE ledger.jsonl. 0 red, 0 ordenes."""
import argparse, collections, json, math, os, statistics, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import latencias_vigentes as LV
from tdist import t95
MIN_ACKS = 10                                                                                                            # un cociente por run solo con >=10 acks validos de BTC y de ETH en ESE run


def p50(x):
    return statistics.median(x) if x else None


def _intenciones(run_dir):
    n = collections.Counter()
    for ln in open(os.path.join(run_dir, 'ledger.jsonl')):
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        if r.get('k') == 'post':
            n[r.get('clase')] += 1
    return dict(n)


def por_run(run_dir):
    """Solo runs con run_manifest y status_final (un run en marcha/ilegible NO entra: fail-closed). Acks validos (clase ok / cancel ok, 1.er intento) como el kill y la calibracion; `posts_por_clase` expone lo NO valido (rechazo/ambiguo): la censura no se esconde."""
    meta = LV.meta_run(run_dir)
    if meta is None or meta.get('status_final') is None:
        raise SystemExit(f'run {run_dir}: sin run_manifest/status_final: no se usa')
    a = LV._ledger_ack(run_dir)
    f = lambda c, k: a.get(c, {}).get(k, [])
    km50 = lambda c, k, kc: (LV._km([(v, True) for v in f(c, k)] + [(v, False) for v in f(c, kc)], .5) if f(c, k) else None)       # review conf 1: p50 Kaplan-Meier con las censuradas (excepcion/timeout/ambiguo) como cotas inferiores
    out = {c: dict(post_n=len(f(c, 'post_http')), post_cens_n=len(f(c, 'post_cens')), post_p50=km50(c, 'post_http', 'post_cens'), del_n=len(f(c, 'delete_http')), del_cens_n=len(f(c, 'delete_cens')), del_p50=km50(c, 'delete_http', 'delete_cens')) for c in ('BTC', 'ETH', 'SOL', 'XRP')}
    out['_meta'] = dict(status_final=meta.get('status_final'), motivo_final=meta.get('motivo_final'), version=meta.get('version'), posts_por_clase=_intenciones(run_dir))
    return out


def ratio(runs, metrica):
    r = []
    nk = 'post_n' if metrica == 'post_p50' else 'del_n'
    for d in runs:
        b = d['BTC'][metrica]
        den = [d[c][metrica] for c in ('ETH', 'SOL', 'XRP') if c in d and d[c][metrica] and d[c][nk] >= MIN_ACKS]        # review conf 9: denominador = mediana de las monedas NO BTC del MISMO run (cada una con >=10 acks)
        if b and den and d['BTC'][nk] >= MIN_ACKS: r.append(b / statistics.median(den))
    return r


def ic90(r):
    if len(r) < 2: return None
    m = statistics.mean(r); se = statistics.stdev(r) / math.sqrt(len(r)); t = t95(len(r) - 1)
    return [m - t * se, m + t * se]


def veredicto(r):
    ic = ic90(r)
    if ic is None: return 'INSUFFICIENT (<2 runs con ambos)'
    med = statistics.median(r)
    if med >= 2 and ic[0] > 1: return 'BTC_LENTO_DE_MERCADO'
    if ic[0] <= 1 <= ic[1]: return 'RITMO_COMUN (IC90 contiene 1)'
    return 'AMBER (ni >=2 con IC>1 ni IC contiene 1)'


def main(argv=None):
    ap = argparse.ArgumentParser(allow_abbrev=False); ap.add_argument('--run', action='append', required=True); ap.add_argument('--out'); ns = ap.parse_args(argv)
    runs = {os.path.basename(r.rstrip('/')): por_run(r) for r in ns.run}
    out = dict(runs=runs, ratio_post=ratio(list(runs.values()), 'post_p50'), ratio_delete=ratio(list(runs.values()), 'del_p50'))
    for k in ('post', 'delete'):
        out[f'ic90_{k}'] = ic90(out[f'ratio_{k}']); out[f'veredicto_{k}'] = veredicto(out[f'ratio_{k}'])
    if ns.out: json.dump(out, open(ns.out, 'w'), indent=1, sort_keys=True)
    print(json.dumps({k: v for k, v in out.items() if k != 'runs'}, indent=1)); return 0


if __name__ == '__main__':
    sys.exit(main())
