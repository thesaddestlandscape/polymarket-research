#!/usr/bin/env python3
"""Tests E-3 (M30-X / M30-R, 0 sims). Sin libro real: funciones inyectadas. python3 -B -m pytest -q test_f7_salida_m30.py"""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f7_salida_m30 as M  # noqa: E402

FIN = 100000


def U(filas):
    base = dict(dia='2026-11-16', coin='eth', mid='m1', lado='YES', k=1, L=0.15, q=10.0, gana=0.0, tf=1000.0, fin=FIN)
    return pd.DataFrame([{**base, **f} for f in filas])


rate = lambda c, t: 0.01
mid_bajo = lambda k, t: (0.10, None)          # mid - L = -0,05 : adverso
mid_alto = lambda k, t: (0.20, None)
bid5 = lambda k, t: (0.08, None)


def test_u_infinito_no_vende_nunca_dpnl_cero():
    r = M.m30x(U([dict(), dict(mid='m2')]), bid5, mid_bajo, rate, u=float('inf'))
    assert not r.vende.any() and r.delta_hi.sum() == 0 and r.delta_lo.sum() == 0
    assert M.resumen_x(r)['veredicto'] == 'NEUTRO'


def test_relleno_menor_de_5_acciones_mantiene():
    r = M.m30x(U([dict(q=4.0)]), bid5, mid_bajo, rate, u=0.0)
    assert r.iloc[0].causa == 'q<5' and not r.iloc[0].vende and r.iloc[0].delta_hi == 0


def test_libro_cruzado_invalido_o_ausente_mantiene_sin_imputar_bid():
    for causa in ('invalido', 'sin_libro'):
        r = M.m30x(U([dict()]), lambda k, t: (float('nan'), causa), mid_bajo, rate, u=0.0)
        assert r.iloc[0].causa == 'sin_bid_' + causa and r.iloc[0].delta_hi == 0 and not r.iloc[0].vende
    r = M.m30x(U([dict()]), bid5, lambda k, t: (float('nan'), 'invalido'), rate, u=0.0)
    assert r.iloc[0].causa.startswith('sin_mid') and not r.iloc[0].vende


def test_no_adverso_mantiene_y_fuera_de_mercado_y_sin_desenlace():
    assert M.m30x(U([dict()]), bid5, mid_alto, rate, u=0.0).iloc[0].causa == 'no_adverso'
    assert M.m30x(U([dict(fin=31)]), bid5, mid_bajo, rate, u=0.0).iloc[0].causa == 'fuera_mercado'   # t_sell = 1000+20+30000+3+213 > 31000
    assert M.m30x(U([dict(gana=float('nan'))]), bid5, mid_bajo, rate, u=0.0).iloc[0].causa == 'sin_desenlace'


def test_dpnl_y_fee_tomador_sin_rebate_y_horquilla():
    r = M.m30x(U([dict(gana=0.0)]), bid5, mid_bajo, rate, u=0.0).iloc[0]
    # vende 10 acc a 0,08 y el desenlace habria sido 0: dPnL = 10*(0,08-0) - fee(0,01*0,08*0,92*10)
    assert abs(r.delta_hi - (10 * 0.08 - 0.01 * 0.08 * 0.92 * 10)) < 1e-12
    assert abs(r.delta_lo - (10 * 0.07 - 0.01 * 0.07 * 0.93 * 10)) < 1e-12 and r.delta_lo < r.delta_hi
    r2 = M.m30x(U([dict(gana=1.0)]), bid5, mid_bajo, rate, u=0.0).iloc[0]                  # vender al 0,08 lo que valia 1: pierde
    assert r2.delta_hi < 0 and r2.delta_lo < 0


def test_horquilla_cambia_de_signo_es_insufficient():
    # la ganancia de vender (gana=0) es pequena y el fee mas el tick la dan la vuelta: bid 0,011 -> hi>0, lo (0,001) apenas
    res = pd.DataFrame(dict(vende=[True, True], delta_hi=[0.5, 0.2], delta_lo=[-0.1, -0.05], causa=['vende', 'vende']))
    assert M.resumen_x(res)['veredicto'] == 'INSUFFICIENT'
    res2 = pd.DataFrame(dict(vende=[True], delta_hi=[0.5], delta_lo=[0.1], causa=['vende']))
    assert M.resumen_x(res2, lados=10)['veredicto'] == 'ROBUSTO_POSITIVO' and abs(M.resumen_x(res2, lados=10)['dpnl_lado_hi'] - 0.05) < 1e-12


def test_u_se_fija_con_diseno_y_prefiere_vender_menos_en_empate():
    u, t = M.elige_u(U([dict(gana=0.0)]), bid5, mid_bajo, rate)
    assert t[0.0] == t[0.01] == t[0.02] and u == 0.02                                         # mid-L=-0,05 < -u en todos: empate -> mayor u
    u2, t2 = M.elige_u(U([dict(gana=1.0)]), bid5, mid_bajo, rate)
    assert all(v < 0 for v in t2.values())


def test_m30r_quita_solo_ordenes_posteriores_a_30s_si_adverso():
    R = pd.DataFrame([dict(dia='2026-11-16', mid='m1', lado='YES', k=1, L=0.15, q=10.0, gana=1.0, tf=1000.0, t_dec=500, coin='eth'),        # 1.er relleno (no se quita)
                      dict(dia='2026-11-16', mid='m1', lado='YES', k=1, L=0.15, q=10.0, gana=1.0, tf=40000.0, t_dec=35000, coin='eth'),     # t_dec >= 1000+30000: se quita
                      dict(dia='2026-11-16', mid='m1', lado='YES', k=1, L=0.15, q=0.0, gana=1.0, tf=-1, t_dec=36000, coin='eth')])          # quitada pero sin relleno: 0
    U1 = U([dict()])
    pnl = lambda df: df.q * (df.gana - df.L)
    r = M.m30r(R, U1, mid_bajo, pnl, u=0.0)
    assert r['n_quitadas'] == 2 and r['n_quitadas_rellenas'] == 1 and abs(r['dpnl'] - (-(10 * 0.85))) < 1e-12     # perder un 2.o relleno ganador cuesta
    assert M.m30r(R, U1, mid_alto, pnl, u=0.0)['dpnl'] == 0.0 and M.m30r(R, U1, mid_bajo, pnl, u=float('inf'))['n_quitadas'] == 0
