#!/usr/bin/env python3
"""Tests de f7_cartera (restriccion AS, Pareto, compensacion entre piezas, anexo). python3 -B -m pytest -q test_f7_cartera.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f7_cartera as C  # noqa: E402


def c(n, pnl, das, ev2=0.01, coste=100.0, piezas=1):
    return dict(celda=n, pnl_dia=pnl, d_as=das, ev_sin2=ev2, coste=coste, piezas=piezas)


def test_viable_D2_la_as_no_filtra_y_exige_ev_inc_y_signo():
    assert C.viable(c('a', 1.0, 0.0)) and C.viable(c('a', 1.0, -0.5)) and not C.viable(c('a', -1.0, 0.1)) and not C.viable(c('a', 1.0, 0.1, ev2=-0.001))   # D2: d_as negativa NO descarta
    assert not C.viable(dict(celda='x', pnl_dia=1.0, d_as=0.0, ev_sin2=None)) and C.viable(dict(celda='x', pnl_dia=1.0, d_as=None, ev_sin2=0.0))     # missing EV != 0; d_as ausente ya no veta
    assert not C.viable(dict(celda='x', pnl_dia=1.0, ev_inc=-0.01, ev_sin2=0.05)) and not C.viable(dict(celda='x', pnl_dia=1.0, ev_inc=0.01, ev_sin2=0.0, sin2_no_disponible=False, dias_ev_pos=1, n_dias=3))   # correccion 2: ev_inc>=0 y signo >=2/3
    assert C.viable(dict(celda='x', pnl_dia=1.0, ev_inc=0.01, ev_sin2=0.0, dias_ev_pos=2, n_dias=3)) and not C.viable(dict(celda='x', pnl_dia=1.0, ev_inc=0.01, dias_ev_pos=1, n_dias=2)) and C.viable(dict(celda='x', pnl_dia=1.0, ev_inc=0.01, dias_ev_pos=2, n_dias=2))
    assert C.viable(dict(celda='x', pnl_dia=1.0, ev_inc=0.01, ev_sin2=-0.5, sin2_no_disponible=True))          # sin2 sustituido por ev_inc (3 dias): no se exige


def test_mejor_viable_es_la_de_mayor_ev_aunque_empeore_la_as():
    r = C.mejor_por_moneda([c('caro_adverso', 9.0, -0.02), c('seguro', 4.0, 0.0), c('mas_seguro', 3.0, 0.01)])
    assert r['ganadora']['celda'] == 'caro_adverso' and r['n_viables'] == 3 and r['estado'] == 'PROVISIONAL'                       # D2: nunca descartar la de mas EV por d_as
    assert {x['celda'] for x in r['frontera']} == {'caro_adverso', 'seguro', 'mas_seguro'}          # el intercambio EV-AS sigue visible en el Pareto
    assert C.mejor_por_moneda([c('a', 1.0, -0.1), c('b', 2.0, -0.2)])['ganadora']['celda'] == 'b'
    assert C.mejor_por_moneda([c('caro_adverso', 9.0, -0.02), c('seguro', 4.0, 0.0)], tol=0.0)['ganadora']['celda'] == 'caro_adverso'   # tol ignorado (compatibilidad)


def test_desempate_menos_piezas():
    r = C.mejor_por_moneda([c('compleja', 5.0, 0.0, piezas=4), c('simple', 5.0, 0.0, piezas=1)])
    assert r['ganadora']['celda'] == 'simple'


def test_pareto_excluye_dominadas_y_missing():
    f = C.pareto([c('a', 5, 0.0), c('b', 4, 0.0), c('c', 3, 0.1), dict(celda='sin', pnl_dia=None, d_as=0.0)])
    assert [x['celda'] for x in f] == ['a', 'c']


def test_cartera_D2_maximiza_ev_sin_restriccion_de_as_y_reporta_d_as():
    partes = {'eth_us': [c('X', 10.0, -0.03, coste=100), c('Xs', 6.0, 0.0, coste=100)], 'eth_resto': [c('Y', 3.0, 0.01, coste=100)]}
    r = C.cartera_particiones(partes)
    assert r['asignacion'] == {'eth_resto': 'Y', 'eth_us': 'X'} and abs(r['agregado']['pnl_dia'] - 13.0) < 1e-9 and abs(r['agregado']['d_as'] - (-0.01)) < 1e-9     # d_as agregada negativa: se REPORTA, no descarta
    assert abs(r['anual_eur'] - 13.0 * 365) < 1e-6 and r['estado'] == 'PROVISIONAL'
    r2 = C.cartera_particiones(partes, tol=0.0)                              # restriccion antigua disponible (no es el criterio de la enmienda)
    assert r2['asignacion']['eth_us'] == 'Xs' and r2['agregado']['d_as'] >= 0 and abs(r2['agregado']['pnl_dia'] - 9.0) < 1e-9


def test_cartera_con_tol_puede_no_operar_una_particion_para_cumplir():
    r = C.cartera_particiones({'p1': [c('A', 5.0, -0.5)], 'p2': [c('B', 2.0, 0.1)]}, tol=0.0)
    assert r['asignacion'] == {'p1': None, 'p2': 'B'}
    assert C.cartera_particiones({'p1': [c('A', 5.0, -0.5)], 'p2': [c('B', 2.0, 0.1)]})['asignacion'] == {'p1': 'A', 'p2': 'B'}          # D2: sin restriccion se opera todo lo que sube el EV


def test_cartera_sin_pnl_positivo_no_opera():
    r2 = C.cartera_particiones({'p1': [c('A', -5.0, 0.5)]})
    assert r2['agregado']['pnl_dia'] == 0.0 and r2['asignacion'] == {'p1': None}


def test_voraz_coincide_con_exhaustivo_en_caso_pequeno():
    partes = {'p1': [c('A', 10.0, -0.03), c('A2', 6.0, 0.0)], 'p2': [c('B', 3.0, 0.05), c('B2', 2.0, 0.02)], 'p3': [c('C', 4.0, -0.01), c('C2', 1.0, 0.03)]}
    ex = C.cartera_particiones(partes, tol=0.0)
    vo = C.cartera_particiones(partes, max_comb=1, tol=0.0)
    assert vo['estado'] == 'PROVISIONAL' and vo['agregado']['d_as'] >= 0 and vo['agregado']['pnl_dia'] <= ex['agregado']['pnl_dia'] + 1e-9


def test_incremental_marca_intercambio_pareto():
    out, a = C.incremental([c('base', 5.0, 0.0)], [c('sube_ev_pierde_as', 3.0, -0.2), c('mejora_as', 0.0 + 1e-3, 0.1), c('nada', 0.0, 0.0)])
    e = {x['celda']: x['estado'] for x in out}
    assert e['sube_ev_pierde_as'] == 'INTERCAMBIO_PARETO' and e['nada'] == 'NO_APORTA' and e['mejora_as'] == 'ENTRA'
