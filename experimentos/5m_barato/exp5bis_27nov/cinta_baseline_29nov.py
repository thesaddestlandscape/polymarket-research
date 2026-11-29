#!/usr/bin/env python3
"""cinta_baseline_29nov.py (29-Nov, ronda de cierre, punto 1 prueba minima). SOLO LECTURA. Filas y hash por moneda x dia de la cinta ACTUAL del motor (tape_DIA.pkl de precursores_barrido/out, SIN cadena V3)
= linea base de invariancia bit a bit para la cinta reconstruida. Hash = sha256 de hash_pandas_object(filas ordenadas por (tx,log_index,token_id,maker), index=False) sobre columnas fijas.
Uso: cinta_baseline_29nov.py [ruta_dir_cinta] [salida.json]"""
import sys, os, json, hashlib, glob, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, pandas as pd
import cadena_v2v3 as CV
PB = '/root/polymarket-research-dev/misiones/5m_barato/sonda1/p2/precursores_barrido/out/'
COLS = ['token_id', 'price', 'sh', 'side', 't_ws_ms', 'src', 'tx', 'log_index', 'maker', 'ts_est']


def hash_df(g):
    g = g[COLS].sort_values(['tx', 'log_index', 'token_id', 'maker']).reset_index(drop=True)
    h = pd.util.hash_pandas_object(g, index=False).values
    return hashlib.sha256(h.tobytes()).hexdigest()


def resumen_dir(d, dias=None):
    out = {}
    for f in sorted(glob.glob(d + 'tape_20*.pkl')):
        dia = os.path.basename(f)[5:15]
        if dias and dia not in dias: continue
        t = pd.read_pickle(f)
        if not len(t): out[dia] = {'_total': 0}; continue
        mapa = CV.mapa_token_moneda(dia)
        c = t.token_id.astype(str).map(mapa).fillna('sin_mapa')
        r = {'_total': int(len(t)), '_sha_total': hash_df(t)}
        for m, g in t.groupby(c): r[m] = dict(filas=int(len(g)), sha256=hash_df(g))
        out[dia] = r
    return out


if __name__ == '__main__':
    d = sys.argv[1] if len(sys.argv) > 1 else PB
    o = sys.argv[2] if len(sys.argv) > 2 else '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/cierre_29nov/cinta/baseline_cinta_previa.json'
    res = resumen_dir(d)
    json.dump(dict(fuente=d, generado=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), codigo_sha=hashlib.sha256(open(__file__, 'rb').read()).hexdigest()[:8], dias=res), open(o, 'w'), indent=1)
    for dia, r in res.items(): print(dia, {k: (v['filas'] if isinstance(v, dict) else v) for k, v in r.items() if not k.startswith('_sha')})
