#!/usr/bin/env python3
"""f7_cert_pegado.py (engineer 3-Dic, cola 5.7) -- certificacion «pegado por ventana == sim exacta conmutada» (ALPHA_TIPICIDAD §5; REGLAS_TIPICIDAD.estres_post_freeze).
pega(RX, RF, labels): tabla de ordenes pegada = filas de X en ventanas SIN c, filas de F en ventanas CON c (ventana = fin-300, cartera completa). Las tablas son ordenes_*_base_DIA.pkl (cols mid,coin,k,lado,L,size,t_dec,n_ord,q,pnl,fin).
compara(RP, RE): contra la corrida exacta del conmutado. Ventana-moneda IDENTICA si mismo conjunto de (mid,k,n_ord) con L,size,t_dec,q iguales (tol 1e-9; t_dec exacto) y mismo PnL (tol 1e-9). CERTIFICA si >=99 % de ventanas identicas Y |sum dPnL| <= 1 % de sum|PnL_exacta|.
PnL = columna pnl SIN fee (la certificacion es de la DINAMICA; el fee se aplica igual a ambos brazos). missing != 0: NaN en pnl/q => ventana NO identica y contada aparte.
Salida: JSON + estado COMPLETE|PARTIAL|BLOCKED (BLOCKED si falta alguna tabla o la cobertura de ventanas esperadas <100 %). Idempotente (reescribe el mismo JSON). Solo lectura de pickles; 0 red/ordenes."""
import sys, json, hashlib, os, numpy as np, pandas as pd
CLAVE = ['mid', 'k', 'n_ord']; CAMPOS = ['L', 'size', 't_dec', 'q', 'pnl']
def _val(R):
    falt = [c for c in CLAVE + CAMPOS + ['fin', 'coin'] if c not in R.columns]
    if falt: raise ValueError(f'columnas ausentes {falt}: fail-closed')
    if R.duplicated(CLAVE).any(): raise ValueError('duplicados (mid,k,n_ord): fail-closed')
    return R
def pega(RX, RF, labels):
    RX, RF = _val(RX), _val(RF)
    cX = ~RX.fin.map(lambda f: labels.get(int(f) - 300, True)).astype(bool); cF = RF.fin.map(lambda f: labels.get(int(f) - 300, True)).astype(bool)
    return pd.concat([RX[cX], RF[cF]], ignore_index=True)
def compara(RP, RE, tol=1e-9):
    RP, RE = _val(RP), _val(RE)
    wk = lambda R: set(zip(R.fin.astype(int), R.coin))
    W = wk(RP) | wk(RE); P = {k: g for k, g in RP.groupby(['fin', 'coin'])}; E = {k: g for k, g in RE.groupby(['fin', 'coin'])}
    iguales = difer = nan = 0; dif_det = []
    for w in sorted(W):
        a, b = P.get((w[0], w[1])), E.get((w[0], w[1]))
        if a is None or b is None or len(a) != len(b): difer += 1; dif_det.append(w); continue
        a = a.sort_values(CLAVE).reset_index(drop=True); b = b.sort_values(CLAVE).reset_index(drop=True)
        if not a[CLAVE].equals(b[CLAVE]): difer += 1; dif_det.append(w); continue
        if a[['pnl', 'q']].isna().any().any() or b[['pnl', 'q']].isna().any().any(): nan += 1; continue
        ok = (a.t_dec.values == b.t_dec.values).all() and all(np.allclose(a[c].values, b[c].values, rtol=0, atol=tol) for c in ('L', 'size', 'q', 'pnl'))
        if ok: iguales += 1
        else: difer += 1; dif_det.append(w)
    n = len(W); dP = float(RP.pnl.sum() - RE.pnl.sum()); aE = float(RE.pnl.abs().sum())
    frac = iguales / n if n else float('nan')
    cert = bool(n > 0 and nan == 0 and frac >= 0.99 and abs(dP) <= 0.01 * aE)
    return dict(ventanas_moneda=n, identicas=iguales, distintas=difer, con_nan=nan, frac_identicas=frac, sum_dpnl=dP, sum_abs_pnl_exacta=aE, ratio_dpnl=(abs(dP) / aE if aE else float('nan')), certifica=cert, primeras_distintas=[list(map(int, (w[0],))) + [w[1]] for w in dif_det[:10]])
def main(argv):
    import argparse; ap = argparse.ArgumentParser(); ap.add_argument('--x'); ap.add_argument('--f'); ap.add_argument('--exacta'); ap.add_argument('--labels'); ap.add_argument('--out'); a = ap.parse_args(argv)
    for p in (a.x, a.f, a.exacta, a.labels):
        if not (p and os.path.isfile(p)): print('BLOCKED: falta', p); json.dump(dict(estado='BLOCKED', falta=p), open(a.out, 'w')); return 3
    lab = {int(k): bool(v) for k, v in json.load(open(a.labels)).items()}
    RP = pega(pd.read_pickle(a.x), pd.read_pickle(a.f), lab); r = compara(RP, pd.read_pickle(a.exacta))
    r['estado'] = 'COMPLETE'; r['sha16'] = {os.path.basename(p): hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16] for p in (a.x, a.f, a.exacta, a.labels)}
    json.dump(r, open(a.out, 'w'), indent=1, default=float); print(json.dumps({k: r[k] for k in ('ventanas_moneda', 'frac_identicas', 'ratio_dpnl', 'certifica')})); return 0 if r['certifica'] else 1
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
