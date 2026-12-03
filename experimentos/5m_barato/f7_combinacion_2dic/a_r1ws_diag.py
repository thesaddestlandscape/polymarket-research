#!/usr/bin/env python3
"""a_r1ws_diag.py (3-Dic, engineer; contrato sec.3 'diagnostico') -- compara NUESTROS rellenos (control, estatico por A en t_dec / al relleno) con la POBLACION (units2) sobre los mismos dias y monedas:
precio de entrada (L vs pc: media y p10/50/90), T del relleno, EV por EUR por grupo A/no A, dif A-noA por dia (concordancia de signo y regresion nuestro~poblacion), y composicion por moneda/dia. Entrada: pickles de `a_r1ws_agrega --estatico` (F) y units2.
Uso: python3 -I -B a_r1ws_diag.py --estaticos F1.pkl F2.pkl --out out.json"""
import argparse
import json
import os

import numpy as np
import pandas as pd

DIAS = ['2026-11-16', '2026-11-17', '2026-11-25', '2026-11-26', '2026-11-27', '2026-11-28']


def ev(x, col='pnl'):
    c = x.cost.sum() if 'cost' in x else x.c.sum()
    return float(x[col].sum() / c) if c > 0 else None


def q(x, ps=(10, 50, 90)):
    return [float(np.percentile(x, p)) for p in ps] if len(x) else None


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--estaticos', nargs='+', required=True); ap.add_argument('--out', required=True); a = ap.parse_args()
    F = pd.concat([pd.read_pickle(p) for p in a.estaticos], ignore_index=True); F = F[F.dia.isin(DIAS)]
    U = F[F.tipo == 'relleno'].copy(); Ls = F[F.tipo == 'lado']
    P = pd.concat([pd.read_csv(f'/root/polymarket-research-datalogs/sa_r1/units2_{d}.csv.gz') for d in sorted(U.dia.unique())]); P['act'] = P.act.str.lower(); P = P[P.b15.notna()]
    res = dict(dias=sorted(U.dia.unique()), por_moneda={}, por_dia={})
    for c in ('eth', 'sol', 'xrp', 'todas'):
        Uc = U if c == 'todas' else U[U.coin == c]; Pc = P if c == 'todas' else P[P.act == c]
        o = dict(n_rell_nuestros=int(len(Uc)), n_unidades_poblacion=int(len(Pc)), lados_nuestros=int(len(Ls if c == 'todas' else Ls[Ls.coin == c])))
        for g, X, Y in (('A', Uc[Uc.A_dec == True], Pc[Pc.A == True]), ('noA', Uc[Uc.A_dec == False], Pc[Pc.A == False])):
            o[g] = dict(nuestro=dict(n=int(len(X)), ev_eur_sin_fee=ev(X, 'pnl_sin_fee'), ev_eur_rebate=ev(X, 'pnl'), L_medio=(float(X.L.mean()) if len(X) else None), L_p10_50_90=q(X.L), T_medio=(float(X['T'].mean()) if len(X) else None)),
                        poblacion=dict(n=int(len(Y)), ev_eur=ev(Y, 'p'), pc_medio=(float(Y.pc.mean()) if len(Y) else None), pc_p10_50_90=q(Y.pc), T_medio=(float(Y['T'].mean()) if len(Y) else None)))
        o['frac_A_de_rellenos'] = dict(nuestro=(float((Uc.A_dec == True).mean()) if len(Uc) else None), poblacion=(float((Pc.A == True).mean()) if len(Pc) else None))
        res['por_moneda'][c] = o
    rows = []
    for d in res['dias']:
        for c in ('eth', 'sol', 'xrp'):
            Uc = U[(U.dia == d) & (U.coin == c)]; Pc = P[(P.dia == d) & (P.act == c)]
            if not len(Uc):
                continue
            def dif(X, flag, col, cst):
                a_, n_ = X[X[flag] == True], X[X[flag] == False]
                ea = (a_[col].sum() / a_[cst].sum()) if a_[cst].sum() > 0 else np.nan; en = (n_[col].sum() / n_[cst].sum()) if n_[cst].sum() > 0 else np.nan
                return ea - en, len(a_), len(n_)
            dn, na, nn = dif(Uc, 'A_dec', 'pnl_sin_fee', 'cost'); dp, pa, pn_ = dif(Pc.rename(columns={'A': 'A_'}), 'A_', 'p', 'c')
            rows.append(dict(dia=d, coin=c, dif_nuestra=None if dn != dn else float(dn), n_A=na, n_noA=nn, dif_poblacion=None if dp != dp else float(dp), n_A_pob=pa, n_noA_pob=pn_))
    D = pd.DataFrame(rows); res['por_dia'] = rows
    ok = D.dropna(subset=['dif_nuestra', 'dif_poblacion'])
    if len(ok) >= 4:
        w = ok.n_A + ok.n_noA
        res['concordancia'] = dict(n_celdas_dia_moneda=int(len(ok)), signo_igual=float((np.sign(ok.dif_nuestra) == np.sign(ok.dif_poblacion)).mean()), corr=float(np.corrcoef(ok.dif_nuestra, ok.dif_poblacion)[0, 1]),
                                   pendiente_nuestra_sobre_pob=float(np.polyfit(ok.dif_poblacion, ok.dif_nuestra, 1)[0]), media_dif_nuestra=float(ok.dif_nuestra.mean()), media_dif_pob=float(ok.dif_poblacion.mean()),
                                   nota='dif = EV/EUR(A) - EV/EUR(no A) por moneda-dia; nuestros n son 5-40 rellenos por celda: la correlacion es orientativa')
    json.dump(res, open(a.out, 'w'), indent=1, default=float); print('OK', a.out)


if __name__ == '__main__':
    main()
