#!/usr/bin/env python3
"""Tests E-2 (f7_deepc: P1v-DEEP condicionado + E1b S1). Sin motor ni datos: python3 -B -m pytest -q test_f7_deepc.py (<2 s). La identidad 'sin F7_DEEP_V2 = bit a bit f7_frec_k6r.py' y la corrida real: test_f7_e2_e5_real.py (necesita dia-sim)."""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f7_deepc as DC  # noqa: E402

LA = {'ETH': 141, 'SOL': 146}; LC = {'ETH': 62, 'SOL': 62}; TS = 3000.0
FIN = 1_000_000                                                  # s (fin*1000 = 1e9 ms)


def ordenes(filas):
    cols = dict(mid='m1', coin='eth', k=1, lado='YES', L=0.15, size=5.0, t_arr=1000, n_ord=0, fin=FIN, gana=1.0, q=0.0, motivo_fin='regla')
    return pd.DataFrame([{**cols, **f} for f in filas])


def corre(R, quien, tau, adv=None, no_armar=None, Hs=(250, 1000), corte=DC.DISPAROS_RETIRA):
    llam = []
    def rs(k, L, ta, te, size):
        llam.append((k, L, ta, te, size)); return 5.0, ta + 10, 'ok'
    adv = adv or (lambda n, c, l: np.array([], np.int64)); no_armar = no_armar or (lambda n, c, l, t: False)
    return DC.deepc_filas(R, quien, tau, adv, no_armar, LA, LC, rs, TS, Hs, corte), llam


def test_clasifica_mapeo_quien():
    assert DC.clasifica('CALMA') == 'DEEPC'
    for q in ('V5', 'V6', 'G250', 'V5+CALMA', 'CALMA+G250', 'V6+G250', 'V5+V6+CALMA+G250'):
        assert DC.clasifica(q) == 'RETIRA', q
    assert DC.clasifica('') == 'SIN_TAU' and DC.clasifica(None) == 'SIN_TAU' and DC.clasifica('XYZ') == 'SIN_TAU'


def test_conservacion_y_columnas():
    R = ordenes([dict(n_ord=0, t_arr=1000), dict(n_ord=1, t_arr=5000), dict(n_ord=2, t_arr=9000), dict(n_ord=3, t_arr=13000),
                 dict(n_ord=4, t_arr=17000, q=5.0), dict(n_ord=5, t_arr=20000, motivo_fin='repega')])
    quien = {('m1', 0): 'CALMA', ('m1', 1): 'V6', ('m1', 2): 'CALMA+G250', ('m1', 4): 'CALMA', ('m1', 5): 'CALMA'}
    tau = {('m1', 0): 1500, ('m1', 1): 5500, ('m1', 2): 9500, ('m1', 4): 17500, ('m1', 5): 20500}     # n_ord 3 sin tau/quien -> SIN_TAU
    D, _ = corre(R, quien, tau)
    por = D.drop_duplicates(['mid', 'n_ord']).set_index('n_ord').modo.to_dict()
    assert por == {0: 'DEEPC', 1: 'RETIRA', 2: 'RETIRA', 3: 'SIN_TAU'}                      # rellena (4) y no-regla (5) quedan fuera
    assert list(D.columns) == DC.COLS and len(D) == 4 * 2                                  # 4 ordenes x 2 holds
    assert (D[D.modo != 'DEEPC'].q == 0).all() and D[D.modo != 'DEEPC'].t_arr.isna().all() # RETIRA/SIN_TAU: q=0 y nada imputado


def test_llegada_con_latencia_de_alta_no_t_end():
    R = ordenes([dict(n_ord=0, t_arr=1000)])
    D, llam = corre(R, {('m1', 0): 'CALMA'}, {('m1', 0): 2000}, Hs=(250,))
    r = D.iloc[0]
    assert r.t_dec == 2003 and r.t_arr == 2000 + 3 + 141 and r.t_arr >= r.t_dec + 141       # t_arr' = tau + D_DEC + LA
    assert r.t_end == r.t_arr + 250 + 62 and r.corte == 'H'                                 # vive H y se cancela con cola LC
    assert llam == [(1, 0.14, 2144, 2144 + 250 + 62, 5.0)] and r.Ld == 0.14 and r.q == 5.0


def test_corte_por_disparo_posterior_de_regla_y_cola_lc():
    R = ordenes([dict(n_ord=0, t_arr=1000)])
    adv = lambda n, c, l: np.array([2144 + 100], np.int64) if n == 'V6' else np.array([], np.int64)
    D, llam = corre(R, {('m1', 0): 'CALMA'}, {('m1', 0): 2000}, adv=adv, Hs=(1000,))
    r = D.iloc[0]
    assert r.corte == 'regla' and r.t_end == 2244 + 3 + 62                                   # t_disparo + D_DEC + LC
    adv2 = lambda n, c, l: np.array([2144 - 1], np.int64)                                    # disparo ANTES de llegar: no cancela (semantica del motor: solo desde la llegada)
    D2, _ = corre(R, {('m1', 0): 'CALMA'}, {('m1', 0): 2000}, adv=adv2, Hs=(250,))
    assert D2.iloc[0].corte == 'H'
    D3, _ = corre(R, {('m1', 0): 'CALMA'}, {('m1', 0): 2000}, adv=lambda n, c, l: np.array([2144 + 100]) if n == 'CALMA' else np.array([]), Hs=(1000,))
    assert D3.iloc[0].corte == 'H'                                                           # CALMA no corta por defecto (spec literal); si se incluye en corte_set, si:
    D4, _ = corre(R, {('m1', 0): 'CALMA'}, {('m1', 0): 2000}, adv=lambda n, c, l: np.array([2144 + 100]) if n == 'CALMA' else np.array([]), Hs=(1000,), corte=('V5', 'V6', 'G250', 'CALMA'))
    assert D4.iloc[0].corte == 'regla'


def test_acotada_por_siguiente_orden_y_t_stop():
    R = ordenes([dict(n_ord=0, t_arr=1000), dict(n_ord=1, t_arr=2300)])                       # la siguiente del lado llega a 2300 < 2144+1000
    D, _ = corre(R, {('m1', 0): 'CALMA', ('m1', 1): 'V5'}, {('m1', 0): 2000, ('m1', 1): 2400}, Hs=(1000,))
    r = D[D.n_ord == 0].iloc[0]
    assert r.corte == 'siguiente' and r.t_end == 2300 + 62
    R2 = ordenes([dict(n_ord=0, t_arr=1000, fin=10)])                                          # fin = 10 s -> 10000 ms; T_STOP 3000 -> 7000
    D2, _ = corre(R2, {('m1', 0): 'CALMA'}, {('m1', 0): 6900}, Hs=(1000,))
    r2 = D2.iloc[0]
    assert r2.status == 'sin_ventana' or r2.t_end <= 10000                                    # nunca mas alla del cierre
    assert r2.corte == 'T_STOP'


def test_no_armar_y_tamano_minimo():
    R = ordenes([dict(n_ord=0, t_arr=1000)])
    D, llam = corre(R, {('m1', 0): 'CALMA'}, {('m1', 0): 2000}, no_armar=lambda n, c, l, t: n == 'V6', Hs=(250,))
    assert D.iloc[0].status == 'bloq_no_armar' and llam == [] and D.iloc[0].q == 0
    R2 = ordenes([dict(n_ord=0, t_arr=1000, size=4.0)])
    D2, llam2 = corre(R2, {('m1', 0): 'CALMA'}, {('m1', 0): 2000}, Hs=(250,))
    assert D2.iloc[0].status == 'sin_orden' and llam2 == []


def test_tick_y_primer_disparo():
    assert DC.tick_prev(0.15) == 0.14 and DC.tick_prev(0.04) == 0.039 and DC.tick_prev(0.05) == 0.04
    j = np.array([10, 20, 30])
    assert DC.primer_disparo(j, 20, 25) == 20 and DC.primer_disparo(j, 21, 29) is None and DC.primer_disparo(j, 21, 30) == 30 and DC.primer_disparo([], 0, 9) is None


def test_ventana_sin_hueco():
    a, tdc, te, c = DC.ventana_deepc(2000, 141, 62, 250, None, FIN * 1000, 3000)
    assert (a, tdc, te, c) == (2144, 2394, 2456, 'H')
    a, tdc, te, c = DC.ventana_deepc(2000, 141, 62, 250, float('nan'), FIN * 1000, 3000)    # NaN de la ultima orden del lado = sin siguiente
    assert c == 'H'
