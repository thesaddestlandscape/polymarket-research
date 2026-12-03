#!/usr/bin/env python3
"""a_r1ws_clase.py (3-Dic, engineer) -- EV|relleno por EUR y PnL por CLASE DE SUELO (lo/hi, columna `clase` de las ordenes) de cada brazo/celda: sensibilidad obligatoria (CLAUDE.md: epoca de reloj por ventana, no por fecha).
Uso: python3 -I -B a_r1ws_clase.py --celdas NOM=DIR [NOM=DIR ...] --dias d1,d2 --out out.json. Reutiliza las cachas de a_r1ws_agrega (misma definicion de unidad y fee)."""
import argparse
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), '/root/polymarket-research-dev-bk-f4/experimentos/5m_barato/b_k_ejecutor', '/root/polymarket-research/experimentos/5m_barato/exp5bis_27nov']
import a_r1ws_agrega as AG  # noqa: E402
import bk_fee as BKFEE  # noqa: E402
import bk_frec_markout as MK  # noqa: E402


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--celdas', nargs='+', required=True); ap.add_argument('--dias', required=True); ap.add_argument('--out', required=True); a = ap.parse_args()
    dias = a.dias.split(','); res = {}
    for kv in a.celdas:
        nom, dr = kv.split('=', 1); filas = []
        for d in dias:
            c = AG.carga_celda(dr, d)
            if c is None:
                continue
            U, R, S = c
            if not len(U):
                continue
            cl = R[['mid', 'lado', 'n_ord', 'clase']].drop_duplicates(['mid', 'lado', 'n_ord'])
            X = U.merge(cl, on=['mid', 'lado', 'n_ord'], how='left'); X = X[X.gana.notna()]
            X = X.assign(pnl=BKFEE.pnl_unidad(X.assign(dia=d), 'principal', '5m', 'tf').values, cost=X.q * X.L, dia=d)
            filas.append(X[['dia', 'coin', 'clase', 'pnl', 'cost']])
        F = pd.concat(filas, ignore_index=True) if filas else pd.DataFrame(columns=['dia', 'coin', 'clase', 'pnl', 'cost'])
        F = F[~np.array([(c, d) in MK.PARTIAL for c, d in zip(F.coin, F.dia)])] if len(F) else F
        res[nom] = {}
        for coin in ('eth', 'sol', 'xrp', 'todas'):
            G = F if coin == 'todas' else F[F.coin == coin]
            res[nom][coin] = {str(k): dict(n=int(len(g)), pnl=float(g.pnl.sum()), ev_eur=(float(g.pnl.sum() / g.cost.sum()) if g.cost.sum() > 0 else None), dias=sorted(g.dia.unique().tolist())) for k, g in G.groupby(G.clase.fillna('sin_clase'))}
    json.dump(res, open(a.out, 'w'), indent=1); print('OK', a.out)


if __name__ == '__main__':
    main()
