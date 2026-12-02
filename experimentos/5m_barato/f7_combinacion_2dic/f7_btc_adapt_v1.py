#!/usr/bin/env python3
"""f7_btc_adapt_v1.py (engineer 2-Dic noche; F7-BTC PASO 0-ORDENES, opcion A) -- adaptador sa_ms2 (ms2.1) -> sa_ms v1 (el formato que consume capt.Day / el motor K6 v4). Solo lectura de la entrada; escribe en datalogs propios (f7btc/sa_ms_btc/).
SEMANTICA v1 (comprobada con ETH 25-N bit a bit, ver `identidad`): q_t / t_t = reloj EXCHANGE (= q_t_ex / t_t_ex de ms2), int64, ofsets relativos a t0; q_k/t_k int16; q_v0..3, t_pr, t_sd, t_sz float32; claves y ORDEN de claves de v1:
tokens, tmap, t0, q_t, q_k, q_v0, q_v1, q_v2, q_v3, t_t, t_k, t_pr, t_sd, t_sz. Se DESCARTAN q_t_rx / t_t_rx (v1 no las tiene; el motor v4 no usa recepcion).
Fail-closed por moneda: la salida BTC solo acepta tmap con act == {'BTC'} (CoinError rc 4); `identidad` (prueba) acepta cualquier universo pero exige que ENTRADA y v1 real tengan el mismo.
CLI: python3 f7_btc_adapt_v1.py convierte DIA [--out DIR]      # ms2 BTC -> f7btc/sa_ms_btc/ms_DIA.npz
     python3 f7_btc_adapt_v1.py identidad DIA [--coins ETH,SOL,XRP]  # adaptador(ms2 ajeno) vs v1 REAL: array_equal por clave (dtype y valores) + enumeracion de diferencias"""
import json
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f7_btc_paso0 as G0  # noqa: E402

DL = G0.DL
SA_V1 = DL + 'sa_ms/'
OUT_DEF = G0.ROOT + 'sa_ms_btc/'
CLAVES_V1 = ('tokens', 'tmap', 't0', 'q_t', 'q_k', 'q_v0', 'q_v1', 'q_v2', 'q_v3', 't_t', 't_k', 't_pr', 't_sd', 't_sz')
TIPOS_V1 = dict(q_t=np.int64, q_k=np.int16, t_t=np.int64, t_k=np.int16, q_v0=np.float32, q_v1=np.float32, q_v2=np.float32, q_v3=np.float32, t_pr=np.float32, t_sd=np.float32, t_sz=np.float32)


def a_v1(z, solo_btc=True):
    """z = np.load(ms2.npz). Devuelve dict con las claves v1. Falla si no es ms2.1 o (solo_btc) si hay otra moneda."""
    for k in ('q_t_ex', 't_t_ex', 'q_t_rx', 't_t_rx'):
        if k not in z.files:
            raise G0.CoinError(f'no es ms2.1: falta {k}')
    import pandas as pd
    tm = pd.DataFrame(z['tmap'], columns=['act', 'marco', 'mid', 'fin', 'lado'])
    if solo_btc:
        G0.exige_npz_btc(tm)
    d = dict(tokens=z['tokens'], tmap=z['tmap'], t0=z['t0'], q_t=z['q_t_ex'].astype(np.int64), q_k=z['q_k'], q_v0=z['q_v0'], q_v1=z['q_v1'], q_v2=z['q_v2'], q_v3=z['q_v3'],
             t_t=z['t_t_ex'].astype(np.int64), t_k=z['t_k'], t_pr=z['t_pr'], t_sd=z['t_sd'], t_sz=z['t_sz'])
    for k, t in TIPOS_V1.items():
        if d[k].dtype != t:
            d[k] = d[k].astype(t)
    return d


def convierte(dia, out=OUT_DEF, sa=G0.SA_BTC):
    os.makedirs(out, exist_ok=True)
    z = np.load(sa + f'ms2_{dia}.npz', allow_pickle=True)
    d = a_v1(z, solo_btc=True)
    p = out + f'ms_{dia}.npz'
    np.savez(p + '.tmp.npz', **{k: d[k] for k in CLAVES_V1}); os.replace(p + '.tmp.npz', p)
    return p


def identidad_btc(dia):
    """adaptador(ms2_btc) vs el v1 BTC historico sa_ms/btc_ms_DIA.npz (otro constructor, anterior): 14 claves, NaN-aware."""
    z1 = np.load(SA_V1 + f'btc_ms_{dia}.npz', allow_pickle=True); a = a_v1(np.load(G0.SA_BTC + f'ms2_{dia}.npz', allow_pickle=True)); dif = []
    for k in z1.files:
        b, x = z1[k], a[k]
        eq = b.shape == x.shape and b.dtype == x.dtype and (np.array_equal(b, x) if b.dtype.kind != 'f' else bool(np.all((b == x) | (np.isnan(b) & np.isnan(x)))))
        if not eq:
            dif.append(k)
    return dict(dia=dia, ok=(not dif and list(z1.files) == list(CLAVES_V1)), claves_distintas=dif)


def identidad(dia, coins=('ETH', 'SOL', 'XRP')):
    """adaptador(ms2 real) == v1 real, clave a clave. Devuelve dict con ok y las diferencias (n filas distintas, primer indice)."""
    z2 = np.load(G0.SA_AJENO + f'ms2_{dia}.npz', allow_pickle=True); z1 = np.load(SA_V1 + f'ms_{dia}.npz', allow_pickle=True)
    d = a_v1(z2, solo_btc=False); rep = dict(dia=dia, claves_v1=list(z1.files), claves_adaptador=list(CLAVES_V1), mismas_claves_y_orden=list(z1.files) == list(CLAVES_V1), por_clave={})
    ok = rep['mismas_claves_y_orden']
    for k in CLAVES_V1:
        a, b = d[k], z1[k]
        r = dict(dtype_adaptador=str(a.dtype), dtype_v1=str(b.dtype), forma_adaptador=list(a.shape), forma_v1=list(b.shape))
        if a.shape != b.shape or a.dtype != b.dtype:
            r['igual'] = False
        else:
            if a.dtype.kind == 'f':
                eq = (a == b) | (np.isnan(a) & np.isnan(b))
            else:
                eq = (a == b)
            r['igual'] = bool(np.all(eq))
            if not r['igual']:
                bad = np.where(~np.atleast_1d(eq).reshape(len(a), -1).all(axis=1))[0] if a.ndim >= 1 else []
                r['n_filas_distintas'] = int(len(bad)); r['primeras'] = [int(x) for x in bad[:5]]
        ok &= r['igual']; rep['por_clave'][k] = r
    rep['ok'] = bool(ok)
    return rep


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] not in ('convierte', 'identidad', 'identidad-btc'):
        raise SystemExit(__doc__)
    if a[0] == 'convierte':
        print(convierte(a[1], a[a.index('--out') + 1] if '--out' in a else OUT_DEF))
    elif a[0] == 'identidad-btc':
        r = identidad_btc(a[1]); print(json.dumps(r)); sys.exit(0 if r['ok'] else 4)
    else:
        r = identidad(a[1]); print(json.dumps(r, indent=1)); sys.exit(0 if r['ok'] else 4)
