"""test_f7_btc_stoprule.py -- SR1 automatica (Enmienda A4): decide lado conservador, filtro PCP, EV ponderado con missing != 0. Ligero."""
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); sys.dont_write_bytecode = True
import f7_btc_stoprule as SR  # noqa: E402


def df(q, pnl, cost):
    return pd.DataFrame(dict(q=q, pnl=pnl, cost=cost))


def test_decide_conservador():
    assert SR.decide(0.8, 0.01, {'a': 0.02}) == ('PCP_OK', [])
    d, m = SR.decide(0.4, 0.01, {'a': 0.02}); assert d == 'AVISO_PCP' and 'carreras' in m[0]
    assert SR.decide(None, 0.01, {'a': 0.02})[0] == 'AVISO_PCP'                       # no evaluable => STOP
    assert SR.decide(0.8, None, {'a': 0.02})[0] == 'AVISO_PCP'
    assert SR.decide(0.8, 0.05, {'a': 0.02, 'b': None})[0] == 'AVISO_PCP'              # ninguna supera a P0B; la incompleta no cuenta como mejor
    assert SR.decide(0.8, 0.05, {})[0] == 'AVISO_PCP'


def test_sr1_informativa_no_poda():
    L = ['A d 25 F7_KSEM=K6R F4_MODE=pcp F4_UP=x', 'B d 25 F7_KSEM=K6R F7_CALMA=off']
    assert SR.filtra(L, 'AVISO_PCP') == L and SR.filtra(L, 'PCP_OK') == L                       # A5: nunca poda
    s = open(os.path.join(AQUI, 'lanza_f7_btc.sh')).read()
    assert '--filtra' not in s and 'cola $TI > $T/cola_$TI.txt' in s


def test_ev_pond_y_missing(tmp_path):
    a = tmp_path / 'a.pkl'; b = tmp_path / 'b.pkl'
    df([5, 0, 5], [1.0, 0.0, -0.5], [2.0, 0.0, 3.0]).to_pickle(a); df([5], [0.5], [1.0]).to_pickle(b)
    ev, n = SR.ev_pond([str(a), str(b)]); assert n == 3 and abs(ev - (1.0 - 0.5 + 0.5) / 6.0) < 1e-12
    df([5], [np.nan], [1.0]).to_pickle(b)
    assert SR.ev_pond([str(a), str(b)]) == (None, 0)                                   # pnl NaN => no evaluable (missing != 0)
    df([0], [0.0], [0.0]).to_pickle(b); df([0], [0.0], [0.0]).to_pickle(a)
    assert SR.ev_pond([str(a), str(b)])[0] is None


def test_pkls_celda_exige_un_pkl_por_dia(tmp_path):
    m = str(tmp_path) + '/'
    for d in SR.DEV[:2]:
        os.makedirs(m + 'C/tag', exist_ok=True); open(m + f'C/tag/ordenes_K_base_{d}.pkl', 'w').write('x') if not os.path.exists(m + f'C/tag/ordenes_K_base_{d}.pkl') else None
    assert SR.pkls_celda('C', SR.DEV, motor=m) is None                                  # falta el 25-N
    open(m + f'C/tag/ordenes_K_base_{SR.DEV[2]}.pkl', 'w').write('x')
    assert len(SR.pkls_celda('C', SR.DEV, motor=m)) == 3
