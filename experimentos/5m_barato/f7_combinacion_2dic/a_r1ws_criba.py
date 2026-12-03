#!/usr/bin/env python3
"""a_r1ws_criba.py (3-Dic, engineer) -- CRIBA APROXIMADA (sin re-simular) del efecto del filtro A sobre una LISTA de configs/celdas F7 (salida de A1c8/B/C: cualquier celda motor/<celda>/*_inf).
Aproximacion ESTATICA: en las ordenes de la celda, el filtro A se evalua en t_dec de cada orden (a_r1ws_filtro, rx <= t_dec) y se descuenta lo que A habria impedido: un lado NO se arma si A es falso en su 1.a alta; un relleno se descarta si A es falso en la orden
que rellena. NO modela la reasignacion de cupo/hilo ni el re-armado posterior (por eso es una criba, no un resultado). Salida por celda x moneda: delta pnl y delta EV incondicional/lado (denominador fijo = lados armados de la celda), por dia, con IC90 por dias,
y la CLASIFICACION para la re-sim exacta: todo lo que no sea inequivocamente (IC90 por dias del delta, ampliado por el margen de error de la criba) del mismo signo y fuera del margen => 'EXACTA' (nunca solo top-k; ninguna celda se descarta por la criba sin ser inequivoca).
Uso: python3 -I -B a_r1ws_criba.py --celdas LISTA.txt --dias d1,d2 --out out.json [--margen M]   (LISTA: una celda por linea 'NOMBRE=DIR_CELDA' o solo 'DIR_CELDA')
El MARGEN por defecto (EV/lado) sale de la calibracion criba vs re-sim EXACTA sobre las celdas ya re-simuladas (a_r1ws_3dic/calibracion_criba.json); sin ella, se usa 0,05 (conservador) y se declara."""
import argparse
import json
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, '/root/polymarket-research-dev-bk-f4/experimentos/5m_barato/b_k_ejecutor', '/root/polymarket-research/experimentos/5m_barato/exp5bis_27nov']
import bk_frec_markout as MK  # noqa: E402
import bk_fee as BKFEE  # noqa: E402
import a_r1ws_filtro as AF  # noqa: E402
from a_r1ws_agrega import ic_dias, DEV, EVAL, MON  # noqa: E402

CAL = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/a_r1ws_3dic/calibracion_criba.json'


def celda_dia(celda, d, P, th=0.03):
    """-> dict coin -> (n_lados_celda, n_lados_A, pnl_celda, pnl_A_estatico, n_rell, n_rell_A). Solo ordenes/status (sin markouts)."""
    R, _ = MK.lee_celda(celda, d)
    R = R[~np.array([(c, d) in MK.PARTIAL for c in R.coin])]
    out = {}
    if not len(R):
        return out
    R = R.sort_values(['mid', 'lado', 'n_ord'], kind='stable')
    R1 = R.groupby(['mid', 'lado'], sort=False).head(1)
    ok1 = {}
    for r in R1.itertuples():
        b, _c = P.bid15(r.coin, r.fin, r.lado, int(r.t_dec))
        ok1[(r.mid, r.lado)] = (b is not None and round(b - r.L, 6) <= th + 1e-9)
    F = R[R.q > 1e-3].groupby(['mid', 'lado'], sort=False).head(1)
    pn = BKFEE.pnl_unidad(F.assign(dia=d, tf=F.tf_motor), 'principal', '5m', 'tf') if len(F) else pd.Series([], dtype=float)
    F = F.assign(pnl=pn.values if len(F) else [])
    okf = []
    for r in F.itertuples():
        b, _c = P.bid15(r.coin, r.fin, r.lado, int(r.t_dec))
        okf.append(b is not None and round(b - r.L, 6) <= th + 1e-9)
    F = F.assign(okA=okf)
    for c in MON:
        Rc = R1[R1.coin == c]; Fc = F[F.coin == c]
        if not len(Rc) and not len(Fc):
            continue
        out[c] = (int(len(Rc)), int(sum(ok1[(m, l)] for m, l in zip(Rc.mid, Rc.lado))), float(Fc.pnl.sum()), float(Fc[Fc.okA].pnl.sum()), int(len(Fc)), int(Fc.okA.sum()))
    return out


def clasifica(deltas, margen):
    """deltas: lista de delta EV/lado por dia. 'EXACTA' salvo que el IC90 por dias (ampliado en +-margen) excluya 0 con el mismo signo: entonces 'CRIBA_CLARA_POS/NEG'. Con <3 dias o IC no estimable => EXACTA."""
    m, lo, hi, n = ic_dias(deltas)
    if lo is None or n < 3:
        return 'EXACTA', m, lo, hi
    if lo - margen > 0:
        return 'CRIBA_CLARA_POS', m, lo, hi
    if hi + margen < 0:
        return 'CRIBA_CLARA_NEG', m, lo, hi
    return 'EXACTA', m, lo, hi


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--celdas', required=True); ap.add_argument('--dias', required=True); ap.add_argument('--out', required=True); ap.add_argument('--margen', type=float, default=None)
    a = ap.parse_args()
    dias = [x for x in a.dias.split(',') if x]
    if any(d >= '2026-11-29' or d not in DEV + EVAL for d in dias):
        raise SystemExit('dias fuera de DEV/EVAL o >= 29-N (fail-closed)')
    if a.margen is not None:
        margen, fuente = a.margen, 'cli'
    elif os.path.exists(CAL):
        margen, fuente = float(json.load(open(CAL))['margen_ev_lado']), CAL
    else:
        margen, fuente = 0.05, 'defecto conservador 0,05 (sin calibracion criba-vs-exacta todavia)'
    celdas = {}
    for l in open(a.celdas):
        l = l.strip()
        if not l or l.startswith('#'):
            continue
        n, _, d = l.partition('=') if '=' in l else (os.path.basename(os.path.dirname(l.rstrip('/'))), '', l)
        celdas[n.strip()] = (d or n).strip()
    Ps = {d: AF.Prep.desde_dia(d) for d in dias}
    res = dict(job='a_r1ws_criba', margen_ev_lado=margen, margen_fuente=fuente, dias=dias, n_celdas=len(celdas), celdas={}, faltan={})
    for nom, dr in celdas.items():
        por = {c: {} for c in MON}; falta = []
        for d in dias:
            if not os.path.exists(os.path.join(dr, f'frec_{d}.json')):
                falta.append(d); continue
            for c, v in celda_dia(dr, d, Ps[d]).items():
                por[c][d] = v
        if falta:
            res['faltan'][nom] = falta
        res['celdas'][nom] = {}
        for c in MON:
            if not por[c]:
                continue
            ds = sorted(por[c])
            dEV = [(v[3] - v[2]) / v[0] for v in (por[c][d] for d in ds) if v[0]]            # delta pnl / lados de la celda (denominador fijo)
            cl, m, lo, hi = clasifica(dEV, margen)
            res['celdas'][nom][c] = dict(dias=ds, delta_ev_lado_por_dia=dEV, delta_ev_lado=m, ic90=[lo, hi], clase=cl, delta_pnl=sum(por[c][d][3] - por[c][d][2] for d in ds), pnl_celda=sum(por[c][d][2] for d in ds),
                                         p_lado_A=sum(por[c][d][1] for d in ds) / max(1, sum(por[c][d][0] for d in ds)), rell_celda=sum(por[c][d][4] for d in ds), rell_A=sum(por[c][d][5] for d in ds))
    ex = sum(1 for n in res['celdas'] for c, x in res['celdas'][n].items() if x['clase'] == 'EXACTA'); tot = sum(len(v) for v in res['celdas'].values())
    res['resumen'] = dict(celda_moneda_total=tot, a_re_simular_exacta=ex, criba_clara=tot - ex)
    tmp = a.out + '.tmp'; json.dump(res, open(tmp, 'w'), indent=1, default=float); os.replace(tmp, a.out); print('OK', a.out, res['resumen'])


if __name__ == '__main__':
    main()
