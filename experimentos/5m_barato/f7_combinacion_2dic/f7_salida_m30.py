#!/usr/bin/env python3
"""f7_salida_m30.py (E-3, F7 tanda2, engineer 2-Dic) -- M30-X (salida al bid) y M30-R (no re-armar) A POSTERIORI (0 simulaciones). Spec: F7_INVENTARIO_Y_PLAN_TANDA2_2dic 3.1 E-3 + CONTRATO_DATOS C.2.
M30-X: por cada 1.er relleno (U: dia, coin, mid, lado, k, L, q, gana, tf, fin), DECISION a t = tf + RX_EX_MS + 30 s (RECEPCION). Si mid_rx(t) - L < -u (u en {0; 0,01; 0,02}, fijado SOLO con DISENO, EVAL mirada unica)
  se vende a t + D_DEC + FOK (213 ms medidos, NO 41) al bid del top (sa_ms2). Mantener (no se imputa nada) si: sin libro / invalido / cruzado (bid_en da NaN), q < 5 (min_order_size), fuera de mercado.
  Fee del TOMADOR de salida = rate(moneda, 5m, t) * p(1-p) * q SIN rebate. sa_ms2 solo trae el TOP (sin tamano): HORQUILLA {bid, bid - 1 tick}; si el signo del dPnL total cambia dentro de ella => INSUFFICIENT (hace falta libro5 L2).
  dPnL = q*(bid_ej - gana) - fee_venta (el rebate del maker de entrada es comun a vender y a mantener). Emparejado sobre los MISMOS rellenos; por lado armado = dPnL / lados (denominador lo da el llamador).
M30-R: PnL del LADO COMPLETO desde las ordenes (fee por bk_fee): se quitan las ordenes con t_dec >= tf1 + 30 s del mismo (dia, mid, lado) si el markout a +30 s del 1.er relleno es adverso (mismo criterio y u).
Para NO vender nunca: u = +inf (umbral -u = -inf). Logica pura con funciones inyectables (bid_fn, mid_fn, rate_fn, pnl_fn): testable sin libro."""
import json
import math
import os
import sys

import numpy as np
import pandas as pd

HOLD_MS = 30000
D_DEC = 3
FOK_MS = 213
RX_EX_MS = 20
MIN_ACC = 5.0
TICK = 0.01
U_GRID = (0.0, 0.01, 0.02)


def _nan(x):
    return x is None or (isinstance(x, float) and math.isnan(x))


def m30x(U, bid_fn, mid_fn, rate_fn, u, tick=TICK, rx_ms=RX_EX_MS):
    """U: DataFrame de 1.os rellenos. bid_fn(k, t)->(bid|nan, causa); mid_fn(k, t)->(mid|nan, causa); rate_fn(coin, t_ms)->rate. -> DataFrame por unidad con vende, delta_hi (al bid), delta_lo (bid - 1 tick), causa."""
    out = []
    for r in U.itertuples():
        base = dict(dia=r.dia, coin=r.coin, mid=r.mid, lado=r.lado, vende=False, delta_hi=0.0, delta_lo=0.0, causa='mantiene')
        if _nan(r.gana) or _nan(r.tf):
            out.append({**base, 'causa': 'sin_desenlace'}); continue          # missing != 0: no entra
        fin_ms = float(r.fin) * 1000.0
        t_dec = float(r.tf) + rx_ms + HOLD_MS
        t_sell = t_dec + D_DEC + FOK_MS
        if t_sell >= fin_ms:
            out.append({**base, 'causa': 'fuera_mercado'}); continue
        m, cm = mid_fn(int(r.k), t_dec)
        if _nan(m):
            out.append({**base, 'causa': 'sin_mid_' + str(cm)}); continue
        if not (m - float(r.L) < -u):
            out.append({**base, 'causa': 'no_adverso'}); continue
        b, cb = bid_fn(int(r.k), t_sell)
        if _nan(b):
            out.append({**base, 'causa': 'sin_bid_' + str(cb)}); continue
        if float(r.q) < MIN_ACC - 1e-9:
            out.append({**base, 'causa': 'q<5'}); continue
        rate = rate_fn(r.coin, t_sell)
        def d(p):
            return float(r.q) * (p - float(r.gana)) - rate * p * (1 - p) * float(r.q)
        lo = round(float(b) - tick, 4)
        out.append({**base, 'vende': True, 'delta_hi': d(float(b)), 'delta_lo': (d(lo) if lo > 0 else d(0.0)), 'causa': 'vende'})
    return pd.DataFrame(out)


def resumen_x(res, lados=None):
    """-> dict con dPnL total (hi/lo), n, y veredicto de horquilla. lados: denominador (armados) para dPnL por lado."""
    if not len(res):
        return dict(n_unidades=0, n_vende=0, dpnl_hi=0.0, dpnl_lo=0.0, veredicto='SIN_UNIDADES')
    hi, lo = float(res.delta_hi.sum()), float(res.delta_lo.sum())
    if hi == 0.0 and lo == 0.0:
        v = 'NEUTRO'
    elif hi > 0 and lo > 0:
        v = 'ROBUSTO_POSITIVO'
    elif hi < 0 and lo < 0:
        v = 'ROBUSTO_NEGATIVO'
    else:
        v = 'INSUFFICIENT'                                                     # el signo cambia dentro de la horquilla {bid, bid-1 tick}: libro5 L2
    o = dict(n_unidades=int(len(res)), n_vende=int(res.vende.sum()), dpnl_hi=hi, dpnl_lo=lo, veredicto=v, causas=res.causa.value_counts().to_dict())
    if lados:
        o.update(dpnl_lado_hi=hi / lados, dpnl_lado_lo=lo / lados)
    return o


def elige_u(U_diseno, bid_fn, mid_fn, rate_fn, grid=U_GRID):
    """u fijado SOLO con DISENO: el de mayor dPnL total en el extremo CONSERVADOR (delta_lo); empate -> el mayor u (vende menos). Devuelve (u, tabla)."""
    tabla = {}
    for u in grid:
        tabla[u] = float(m30x(U_diseno, bid_fn, mid_fn, rate_fn, u).delta_lo.sum())
    best = max(tabla.items(), key=lambda kv: (round(kv[1], 9), kv[0]))
    return best[0], tabla


def m30r(R, U1, mid_fn, pnl_fn, u, rx_ms=RX_EX_MS):
    """R: ordenes (dia, mid, lado, k, L, q, gana, tf, t_dec, coin); U1: 1.os rellenos (dia, mid, lado, k, L, tf). pnl_fn(df)->Series pnl por fila (fee real). Quita las ordenes del lado con t_dec >= tf1 + 30 s
    si el 1.er relleno es adverso a +30 s. -> dict(dpnl, n_quitadas, n_quitadas_rellenas, n_lados_adversos)."""
    adv = {}
    for r in U1.itertuples():
        m, _ = mid_fn(int(r.k), float(r.tf) + rx_ms + HOLD_MS)
        if not _nan(m) and m - float(r.L) < -u:
            adv[(r.dia, r.mid, r.lado)] = float(r.tf)
    if not adv or not len(R):
        return dict(dpnl=0.0, n_quitadas=0, n_quitadas_rellenas=0, n_lados_adversos=len(adv))
    k = [(d, m_, l) for d, m_, l in zip(R.dia, R.mid, R.lado)]
    quita = np.array([(kk in adv) and float(t) >= adv[kk] + HOLD_MS for kk, t in zip(k, R.t_dec)], bool)
    Q = R[quita]
    Qf = Q[(Q.q > 1e-3) & Q.gana.notna()]
    p = float(pnl_fn(Qf).sum()) if len(Qf) else 0.0
    return dict(dpnl=-p, n_quitadas=int(quita.sum()), n_quitadas_rellenas=int(len(Qf)), n_lados_adversos=len(adv))


# ---------------------------------------------------------------- CLI: usa los cargadores del agregador (solo lectura); NO edita f7_agrega_v2.py
def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--celda', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--diseno', default='2026-11-16,2026-11-17,2026-11-25'); ap.add_argument('--eval', default='2026-11-26,2026-11-27,2026-11-28')
    a = ap.parse_args(argv)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import f7_agrega_v2 as V
    MK, AG, AV = V.MK, V.AG, V.AV
    import bk_fee as BKFEE
    dd, de = a.diseno.split(','), a.eval.split(',')
    d0 = V.dir_celda(a.celda, {})
    B = V.carga_real(a.celda, d0, dd + de)
    U, R = B['U'], B['R']
    top = {}
    def getbook(dia, k):
        if (dia, k) not in top:
            top[(dia, k)] = MK.carga_top(dia, {k}).get(k)
        return top[(dia, k)]
    dia_act = {'d': None}
    def mkfn(fn):
        return lambda k, t: fn(getbook(dia_act['d'], k), t)
    rate_fn = lambda c, t: BKFEE.fee(c, '5m', t)
    res = dict(celda=a.celda, u_grid=list(U_GRID), por_moneda={})
    for c in V.MON:
        Uc = U[U.coin == c]
        r_c = {}
        for tramo, ds in (('diseno', dd), ('eval', de)):
            partes = []
            for d in ds:
                dia_act['d'] = d
                x = Uc[Uc.dia == d]
                if len(x):
                    partes.append((d, x))
            r_c[tramo] = partes
        # u con DISENO (conservador)
        def correr(partes, u):
            out = []
            for d, x in partes:
                dia_act['d'] = d
                out.append(m30x(x, mkfn(MK.bid_en), mkfn(MK.mid_en), rate_fn, u))
            return pd.concat(out, ignore_index=True) if out else pd.DataFrame()
        tabla = {u: float(correr(r_c['diseno'], u).delta_lo.sum()) if r_c['diseno'] else 0.0 for u in U_GRID}
        ubest = max(tabla.items(), key=lambda kv: (round(kv[1], 9), kv[0]))[0]
        lados_e = sum(1 for k in B['K'] if k[1] == c and k[0] in de)
        res['por_moneda'][c] = dict(u_diseno=ubest, tabla_diseno_delta_lo=tabla, diseno=resumen_x(correr(r_c['diseno'], ubest)), eval=resumen_x(correr(r_c['eval'], ubest), lados_e or None))
    json.dump(res, open(a.out, 'w'), indent=1, default=str)
    print('M30 X escrito', a.out)


if __name__ == '__main__':
    main()
