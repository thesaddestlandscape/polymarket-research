#!/usr/bin/env python3
"""a_r1ws_agrega.py (3-Dic, engineer; contrato MC-AR1WS-CAPT-v1 C2/C3) -- agrega brazos del experimento A_R1ws sobre el MISMO motor/politica (celdas de f7_runner_v6 / a_r1ws_runner).
Uso: python3 -I -B a_r1ws_agrega.py --control DIR_CELDA --brazos NOM=DIR_CELDA [NOM=DIR_CELDA ...] --dias d1,d2,... --out RUTA.json [--md RUTA.md] [--estatico]
Unidad = 1.er relleno mercado-lado (bk_frec_markout.unidades, la misma que el agregador F7). PnL con fee real por mercado/fecha (bk_fee 'principal' = rebate maker 0,2*fee_tomador; 'sin_fee' = comparable con la poblacion).
Denominador FIJO por (moneda, dia): U* = union de lados armados en control y en el brazo + lados vetados por A (alta evaluada) => EV incondicional por lado ELEGIBLE comparable entre brazos (no armado = 0).
Por brazo x moneda x tramo (DEV/EVAL/TODOS): P(armar)=armados/U*, P(relleno|armado), EV|relleno por EUR (Σpnl/Σcoste) y por unidad, EV incondicional/lado de U*, PnL total y por dia, IC90 t por DIAS (de la media diaria), sin los 2 mejores dias (>=4 dias),
y delta pareado brazo-control por dia con IC90. Por clase de suelo (lo/hi) si la columna `clase` esta. XRP: dias PARTIAL de bk_frec_markout excluidos (missing != 0, se declara).
--estatico: sobre las ordenes del CONTROL (sin re-simular): A evaluado en t_dec de la orden que rellena (y de la primera alta del lado) y A al relleno (tf-4 s, como la poblacion): EV por grupo y tabla cruzada (cuantifica el sesgo de condicionar en rellenos)."""
import argparse
import glob
import json
import os
import sys

import numpy as np
import pandas as pd

BKE = '/root/polymarket-research-dev-bk-f4/experimentos/5m_barato/b_k_ejecutor'
sys.path[:0] = [BKE, '/root/polymarket-research/experimentos/5m_barato/exp5bis_27nov', os.path.dirname(os.path.abspath(__file__))]
import bk_frec_markout as MK  # noqa: E402
import bk_fee as BKFEE  # noqa: E402
import bk_ev_inc as EVI  # noqa: E402
from tdist import t95  # noqa: E402

DEV = ['2026-11-16', '2026-11-17', '2026-11-25']
EVAL = ['2026-11-26', '2026-11-27', '2026-11-28']
MON = ('eth', 'sol', 'xrp')
CACHE = os.environ.get('A_R1WS_CACHE', '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/a_r1ws_3dic/units_cache/')


def ic_dias(v):
    v = np.array([x for x in v if x is not None and x == x], float)
    if len(v) < 2:
        return (float(v.mean()) if len(v) else None, None, None, int(len(v)))
    m = v.mean(); se = v.std(ddof=1) / np.sqrt(len(v)); t = t95(len(v) - 1)
    return (float(m), float(m - t * se), float(m + t * se), int(len(v)))


def carga_celda(celda, d):
    """-> (U, R, S) U unidades (1.er relleno), R ordenes, S set de lados armados {(coin, mid, lado)}. Cache por (celda, dia) invalidada por mtime."""
    os.makedirs(CACHE, exist_ok=True)
    nom = celda.rstrip('/').replace('/', '_')[-120:]
    fj = glob.glob(os.path.join(celda, f'frec_{d}.json'))
    if not fj:
        return None
    cache = os.path.join(CACHE, f'{nom}_{d}.pkl')
    if os.path.exists(cache) and os.path.getmtime(cache) > os.path.getmtime(fj[0]) and os.path.getmtime(cache) > os.path.getmtime(MK.__file__):
        U, R = pd.read_pickle(cache)
    else:
        U, meta, R = MK.unidades(celda, d); pd.to_pickle((U, R), cache + '.tmp'); os.replace(cache + '.tmp', cache)
    S = {(r.coin, r.mid, r.lado) for r in R[['coin', 'mid', 'lado']].drop_duplicates().itertuples()}
    return U, R, S


def vetados(celda, d):
    f = os.path.join(celda, f'a_r1ws_veto_{d}.pkl')
    if not os.path.exists(f):
        return set()
    V = pd.read_pickle(f)
    V = V[V.alta & V.veto]
    return {(str(c).lower(), str(m), str(l)) for c, m, l in zip(V.coin, V.mid, V.lado)}


def dia_brazo(U, Ustar_n, coin, d, modo='principal'):
    Uc = U[(U.coin == coin)] if len(U) else U
    Uc = Uc[Uc.gana.notna()] if len(Uc) else Uc
    if len(Uc):
        pnl = BKFEE.pnl_unidad(Uc.assign(dia=d), modo, '5m', 'tf').values; cost = (Uc.q * Uc.L).values
    else:
        pnl = np.array([]); cost = np.array([])
    return pnl, cost


def agrega(control, brazos, dias):
    """-> dict por brazo (incl. 'control') -> moneda -> tramo -> metricas."""
    cel = {'control': control, **brazos}
    D = {n: {d: carga_celda(c, d) for d in dias} for n, c in cel.items()}
    faltan = {n: [d for d in dias if D[n][d] is None] for n in cel}
    out = {'_faltan': faltan, '_partial_excluido': sorted(f'{c}:{d}' for c, d in MK.PARTIAL if d in dias)}
    ust = {}
    for coin in MON:
        for d in dias:
            if (coin, d) in MK.PARTIAL:
                continue
            S = set()
            for n, c in cel.items():
                if D[n][d] is None:
                    continue
                S |= {x for x in D[n][d][2] if x[0] == coin} | {x for x in vetados(c, d) if x[0] == coin}
            ust[(coin, d)] = S
    for n in cel:
        out[n] = {}
        for coin in MON:
            filas = {}
            for d in dias:
                if D[n][d] is None or (coin, d) in MK.PARTIAL or (coin, d) not in ust:
                    continue
                U, R, S = D[n][d]
                pnl, cost = dia_brazo(U, len(ust[(coin, d)]), coin, d, 'principal'); pnl0, _ = dia_brazo(U, 0, coin, d, 'sin_fee')
                Sc = {x for x in S if x[0] == coin}
                filas[d] = dict(n_ustar=len(ust[(coin, d)]), n_armados=len(Sc), n_rell=int(len(pnl)), pnl=float(pnl.sum()), pnl_sin_fee=float(pnl0.sum()), cost=float(cost.sum()), n_vetados_alta=len(vetados(cel[n], d) & {x for x in vetados(cel[n], d) if x[0] == coin}))
            out[n][coin] = {}
            for tr, ds in (('DEV', DEV), ('EVAL', EVAL), ('TODOS', dias)):
                ds = [d for d in ds if d in filas and d in dias]
                if not ds:
                    out[n][coin][tr] = dict(estado='MISSING'); continue
                us = sum(filas[d]['n_ustar'] for d in ds); ar = sum(filas[d]['n_armados'] for d in ds); nr = sum(filas[d]['n_rell'] for d in ds)
                p = sum(filas[d]['pnl'] for d in ds); p0 = sum(filas[d]['pnl_sin_fee'] for d in ds); c = sum(filas[d]['cost'] for d in ds)
                evd = {d: filas[d]['pnl'] / filas[d]['n_ustar'] for d in ds if filas[d]['n_ustar']}
                pd_ = {d: filas[d]['pnl'] for d in ds}
                s2 = None
                if len(ds) >= 4:
                    top2 = sorted(ds, key=lambda x: -pd_[x])[:2]; rest = [d for d in ds if d not in top2]
                    s2 = sum(pd_[d] for d in rest) / max(1, sum(filas[d]['n_ustar'] for d in rest))
                ic = ic_dias(list(evd.values()))
                out[n][coin][tr] = dict(dias=ds, n_ustar=us, n_armados=ar, p_armar=(ar / us if us else None), n_rell=nr, p_rell_armado=(nr / ar if ar else None), ev_inc_lado=(p / us if us else None), ev_inc_lado_sin_fee=(p0 / us if us else None),
                                        ev_rell_eur=(p / c if c > 0 else None), ev_rell_eur_sin_fee=(p0 / c if c > 0 else None), pnl=p, pnl_dia=p / len(ds), coste=c, ev_por_dia=evd, ic90=[ic[1], ic[2]], sin2_ev_inc=s2, dias_pos=sum(1 for v in evd.values() if v > 0), n_dias=len(ds))
    # delta pareado vs control (mismos dias, EV incondicional por lado de U*)
    for n in brazos:
        for coin in MON:
            for tr in ('DEV', 'EVAL', 'TODOS'):
                a = out[n][coin].get(tr); b = out['control'][coin].get(tr)
                if not a or not b or a.get('estado') == 'MISSING' or b.get('estado') == 'MISSING':
                    continue
                ds = [d for d in a['dias'] if d in b['dias']]
                dl = [a['ev_por_dia'][d] - b['ev_por_dia'][d] for d in ds]
                ic = ic_dias(dl)
                a['delta_ev_inc_vs_control'] = dict(media=ic[0], ic90=[ic[1], ic[2]], n_dias=ic[3], por_dia={d: x for d, x in zip(ds, dl)}, delta_pnl_dia=a['pnl_dia'] - b['pnl_dia'])
    return out


# ------------------------------------------------------------------ estatico (control)
def estatico(control, dias, th=0.03):
    import a_r1ws_filtro as AF
    filas = []
    for d in dias:
        c = carga_celda(control, d)
        if c is None:
            continue
        U, R, S = c
        P = AF.Prep.desde_dia(d)
        R = R[~np.array([(x, d) in MK.PARTIAL for x in R.coin])]
        # primera alta del lado
        R1 = R.sort_values(['mid', 'lado', 'n_ord'], kind='stable').groupby(['mid', 'lado'], sort=False).head(1)
        for r in R1.itertuples():
            bd, _ = P.bid15(r.coin, r.fin, r.lado, int(r.t_dec))
            filas.append(dict(dia=d, tipo='lado', coin=r.coin, mid=r.mid, lado=r.lado, A_dec=(None if bd is None else bool(round(bd - r.L, 6) <= th + 1e-9)), b15=bd, L=r.L))
        for r in U.itertuples():
            ro = R[(R.mid == r.mid) & (R.lado == r.lado) & (R.n_ord == r.n_ord)].iloc[0]
            bd, _ = P.bid15(r.coin, r.fin, r.lado, int(ro.t_dec))
            bf, _ = P.bid15(r.coin, r.fin, r.lado, int(r.tf) - 4000)
            pn = float(BKFEE.pnl_unidad(pd.DataFrame([dict(coin=r.coin, dia=d, L=r.L, q=r.q, gana=r.gana, tf=r.tf)]), 'principal', '5m', 'tf').iloc[0]); pn0 = r.q * (r.gana - r.L)
            filas.append(dict(dia=d, tipo='relleno', coin=r.coin, mid=r.mid, lado=r.lado, A_dec=(None if bd is None else bool(round(bd - r.L, 6) <= th + 1e-9)),
                              A_fill=(None if bf is None else bool(round(bf - r.L, 6) <= th + 1e-9)), pnl=pn, pnl_sin_fee=float(pn0), cost=float(r.q * r.L), L=float(r.L), T=float(r.fin - r.tf / 1000.0), clase=ro.get('clase', None)))
    return pd.DataFrame(filas)


def resumen_estatico(F):
    o = {}
    for coin in list(MON) + ['TODAS']:
        G = F if coin == 'TODAS' else F[F.coin == coin]
        L = G[G.tipo == 'lado']; U = G[G.tipo == 'relleno']
        e = dict(n_lados=int(len(L)), lados_A_dec_verdadero=(float((L.A_dec == True).sum() / max(1, L.A_dec.notna().sum()))), lados_sin_dato=int(L.A_dec.isna().sum()), n_rell=int(len(U)))
        for col in ('A_dec', 'A_fill'):
            for v in (True, False):
                X = U[U[col] == v]
                e[f'{col}={v}'] = dict(n=int(len(X)), ev_eur=(float(X.pnl.sum() / X.cost.sum()) if X.cost.sum() > 0 else None), ev_eur_sin_fee=(float(X.pnl_sin_fee.sum() / X.cost.sum()) if X.cost.sum() > 0 else None), L_medio=(float(X.L.mean()) if len(X) else None), pnl=float(X.pnl.sum()))
        e['cruce_A_dec_x_A_fill'] = {f'{a}|{b}': int(((U.A_dec == a) & (U.A_fill == b)).sum()) for a in (True, False) for b in (True, False)}
        o[coin] = e
    return o


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--control', required=True); ap.add_argument('--brazos', nargs='*', default=[]); ap.add_argument('--dias', required=True); ap.add_argument('--out', required=True); ap.add_argument('--estatico', action='store_true')
    a = ap.parse_args()
    dias = [x for x in a.dias.split(',') if x]
    bad = [d for d in dias if d >= '2026-11-29' or d not in DEV + EVAL]
    if bad:
        raise SystemExit(f'dias fuera de DEV/EVAL o >= 29-N: {bad} (fail-closed)')
    brazos = dict(x.split('=', 1) for x in a.brazos)
    res = dict(job='a_r1ws_agrega', dias=dias, control=a.control, brazos=brazos, resultado=agrega(a.control, brazos, dias))
    if a.estatico:
        F = estatico(a.control, dias); res['estatico'] = resumen_estatico(F); F.to_pickle(a.out + '.estatico.pkl')
    tmp = a.out + '.tmp'; json.dump(res, open(tmp, 'w'), indent=1, default=float); os.replace(tmp, a.out)
    print('OK', a.out)


if __name__ == '__main__':
    main()
