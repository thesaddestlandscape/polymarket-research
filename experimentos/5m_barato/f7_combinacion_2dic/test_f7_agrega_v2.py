#!/usr/bin/env python3
"""Tests de f7_agrega_v2 (fail-closed). Sin datos reales ni motor: python3 -I -B test_f7_agrega_v2.py (o pytest). Ligeros (<1 s, <300 MB)."""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f7_agrega_v2 as V  # noqa: E402

D6 = ['2026-11-16', '2026-11-17', '2026-11-25', '2026-11-26', '2026-11-27', '2026-11-28']


def aborta_con(f, *a, **k):
    try:
        f(*a, **k)
    except V.Aborta as e:
        return e.code == V.EXIT_ABORTA
    return False


def test_max_stat_alinea_por_fecha():
    a = dict(zip(D6, [0.05, 0.02, 0.04, 0.01, 0.03, 0.06]))
    b = dict(zip(D6, [0.01, -0.02, 0.00, 0.02, -0.01, 0.01]))
    b_desordenado = {d: b[d] for d in reversed(D6)}
    r1 = V.max_stat_fecha({'A': a, 'B': b})
    r2 = V.max_stat_fecha({'A': a, 'B': b_desordenado})
    assert r1['A']['p_max_stat'] == r2['A']['p_max_stat'] and r1['B']['p_max_stat'] == r2['B']['p_max_stat']
    assert abs(r1['A']['p_min_alcanzable'] - 1 / 64) < 1e-12 and r1['A']['n_perm'] == 64
    assert r1['A']['p_max_stat'] >= 1 / 64 - 1e-12                     # el vector observado esta en la enumeracion


def test_max_stat_aborta_si_fechas_distintas():
    a = dict(zip(D6[:3], [0.05, 0.02, 0.04]))                            # ENG_* (solo DEV)
    b = dict(zip(D6[3:], [0.01, -0.02, 0.00]))                           # otra celda (solo EVAL): el bug posicional los mezclaba
    assert aborta_con(V.max_stat_fecha, {'ENG': a, 'F7': b})
    c = dict(zip(D6, [0.01] * 6))
    assert aborta_con(V.max_stat_fecha, {'ENG': a, 'F7': c})               # 3 vs 6 dias


def test_max_stat_dedup():
    a = dict(zip(D6, [0.05, 0.02, 0.04, 0.01, 0.03, 0.06]))
    r = V.max_stat_fecha({'X_sup': a, 'X_inf': dict(a)})
    assert r['X_inf'].get('duplicada_de') == 'X_sup' and r['X_sup']['m_efectiva'] == 1


def _celda(dias_por_moneda, faltan=()):
    K = set()
    for c, ds in dias_por_moneda.items():
        for d in ds:
            K.add((d, c, f'm{d}', 'Up'))
    return dict(K=K, faltan=list(faltan))


def test_comprueba_dias_aborta_y_pasa():
    xrp_ok = [d for d in D6 if ('xrp', d) not in V.MK.PARTIAL]
    full = {'eth': D6, 'sol': D6, 'xrp': xrp_ok}
    falta17 = {'eth': [d for d in D6 if d != '2026-11-17'], 'sol': D6, 'xrp': xrp_ok}
    assert not aborta_con(V.comprueba_dias, {'P0': _celda(full), 'A': _celda(full)}, D6)
    assert aborta_con(V.comprueba_dias, {'P0': _celda(full), 'A': _celda(falta17)}, D6)          # caso F7_K0 sin 17/25 del resumen 14:50Z
    assert aborta_con(V.comprueba_dias, {'P0': _celda(full), 'A': _celda(full, faltan=['2026-11-25'])}, D6)


def test_metrica_denominador_fijo():
    orig = V.AG.pnl_u
    V.AG.pnl_u = lambda U, modo: pd.Series((U.q * (U.gana - U.L)).values, index=U.index)
    try:
        d = '2026-11-16'
        Ustar = {(d, 'eth', f'm{i}', 'Up') for i in range(10)}                 # 10 lados en el universo
        S = {(d, 'eth', f'm{i}', 'Up') for i in range(4)}                       # la celda solo arma 4
        U = pd.DataFrame(dict(dia=[d] * 2, coin=['eth'] * 2, mid=['m0', 'm1'], lado=['Up'] * 2, gana=[1.0, 0.0], q=[5.0, 5.0], L=[0.2, 0.2], mkb1=[np.nan] * 2, mkm1=[np.nan] * 2))
        m = V.metrica(U, S, Ustar, 'eth', [d])
        pnl = 5 * 0.8 - 5 * 0.2
        assert abs(m['pnl'] - pnl) < 1e-12 and abs(m['ev_inc'] - pnl / 10) < 1e-12       # / |U*| = 10, no / 4
        assert m['lados_U'] == 10 and m['lados_armados'] == 4 and abs(m['p_armar'] - 0.4) < 1e-12
    finally:
        V.AG.pnl_u = orig


def test_moneda_dia_partial_sale_na_y_el_resto_sigue(tmp=None):
    """XRP 16-N (MK.PARTIAL) corrido solo: antes TypeError None-None; ahora NA/MISSING (nunca 0). ETH del mismo dia da cifras."""
    import json
    import tempfile
    d = '2026-11-16'
    assert ('xrp', d) in V.MK.PARTIAL
    U = pd.DataFrame(dict(dia=[d], coin=['eth'], mid=['m0'], lado=['Up'], gana=[1.0], q=[5.0], L=[0.2], mkb1=[np.nan], mkm1=[np.nan]))
    x = lambda: dict(U=U, R=U.iloc[:0], K={(d, 'eth', 'm0', 'Up')}, faltan=[], dir='/nx/', cfg={d: None, '2026-11-26': None})
    orig = (V.MON, V.carga_real, V.dir_celda, V.comprueba_manifiesto, V.AG.pnl_u, V.FA.registra, V.AV.as_media, V.AV.sub_u)
    V.carga_real = lambda *a: x()
    V.dir_celda = lambda *a: '/nx/'
    V.comprueba_manifiesto = lambda datos, dias: None
    V.AG.pnl_u = lambda U, modo: pd.Series((U.q * (U.gana - U.L)).values, index=U.index)
    V.FA.registra = lambda: dict(P0='/nx/')
    V.AV.as_media = lambda *a: None
    V.AV.sub_u = lambda U, S, c: U[U.coin == c]
    try:
        with tempfile.TemporaryDirectory() as td:
            for mon in (('xrp',), ('eth', 'xrp')):
                for modo in ('explora',):
                    V.MON = mon
                    r = V.main(['--celdas', 'A', '--dias', d, '--modo', modo, '--out', td + '/o.json', '--md', td + '/o.md'])
                    m, e = r['metricas']['A']['xrp']['todos'], r['emparejado_P0']['A']['xrp']
                    assert m['estado'] == 'MISSING' and m['pnl'] is None and m['ev_inc'] is None
                    assert e['d_ev_inc'] is None and e['d_pnl'] is None
                    assert json.load(open(td + '/o.json'))['metricas']['A']['xrp']['todos']['pnl'] is None
                    assert 'XRP' in open(td + '/o.md').read()
                    if 'eth' in mon:
                        assert r['metricas']['A']['eth']['todos']['estado'] == 'OK' and abs(r['emparejado_P0']['A']['eth']['d_pnl']) < 1e-12
            V.MON = ('xrp',)                                                    # decide: moneda sin ningun dia valido -> ganadora MISSING, sin cifra
            r = V.main(['--celdas', 'A', '--dias', d + ',2026-11-26', '--modo', 'decide', '--out', td + '/d.json'])
            assert r['ganadora']['xrp'] == dict(celda=None, estado='MISSING', pnl=None)
    finally:
        (V.MON, V.carga_real, V.dir_celda, V.comprueba_manifiesto, V.AG.pnl_u, V.FA.registra, V.AV.as_media, V.AV.sub_u) = orig


def test_gemela_inf_obligatoria():
    pol = dict(mode='pcp', g250=True, hold=1000, ksem='K6R30')
    datos = {'A': dict(pol=pol, up='vigente_sup'), 'B': dict(pol=dict(pol), up='vigente_sup')}
    assert aborta_con(V.comprueba_gemelas, ['A'], datos, 'eth')
    datos['A_INF'] = dict(pol=dict(pol), up='vigente_inf')
    assert V.comprueba_gemelas(['A'], datos, 'eth') == {'A': 'A_INF'}
    datos['A_INF2'] = dict(pol=dict(pol, hold=250), up='vigente_inf')       # politica distinta no vale como gemela
    assert V.gemela_inf('A', {'A': datos['A'], 'A_INF2': datos['A_INF2']}) is None


def test_decide_exige_dev_y_eval_y_rechaza_ciegos(tmp=None):
    out = '/tmp/claude-0/f7v2_test.json'
    assert aborta_con(V.main, ['--celdas', 'X', '--out', out, '--dias', '2026-11-16,2026-11-17', '--modo', 'decide'])
    assert aborta_con(V.main, ['--celdas', 'X', '--out', out, '--dias', '2026-11-29', '--modo', 'explora'])


if __name__ == '__main__':
    n = 0
    for k, f in sorted(globals().items()):
        if k.startswith('test_') and callable(f):
            f()
            n += 1
            print('OK', k)
    print(f'{n} tests OK')
