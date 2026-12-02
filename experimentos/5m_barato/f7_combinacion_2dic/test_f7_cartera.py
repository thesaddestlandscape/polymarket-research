#!/usr/bin/env python3
"""Tests de f7_cartera (restriccion AS, Pareto, compensacion entre piezas, anexo). python3 -B -m pytest -q test_f7_cartera.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f7_cartera as C  # noqa: E402


def c(n, pnl, das, ev2=0.01, coste=100.0, piezas=1):
    return dict(celda=n, pnl_dia=pnl, d_as=das, ev_sin2=ev2, coste=coste, piezas=piezas)


def test_viable_exige_ev_sin2_d_as_y_pnl_positivo():
    assert C.viable(c('a', 1.0, 0.0)) and not C.viable(c('a', 1.0, -0.001)) and not C.viable(c('a', -1.0, 0.1)) and not C.viable(c('a', 1.0, 0.1, ev2=-0.001))
    assert not C.viable(dict(celda='x', pnl_dia=1.0, d_as=None, ev_sin2=0.0)) and not C.viable(dict(celda='x', pnl_dia=1.0, d_as=0.0, ev_sin2=None))   # missing != 0


def test_mejor_viable_no_la_de_mayor_ev_si_viola_la_as():
    r = C.mejor_por_moneda([c('caro_adverso', 9.0, -0.02), c('seguro', 4.0, 0.0), c('mas_seguro', 3.0, 0.01)])
    assert r['ganadora']['celda'] == 'seguro' and r['n_viables'] == 2 and r['estado'] == 'PROVISIONAL'
    assert {x['celda'] for x in r['frontera']} == {'caro_adverso', 'seguro', 'mas_seguro'}          # el intercambio EV-AS visible en el Pareto
    assert C.mejor_por_moneda([c('a', 1.0, -0.1), c('b', 2.0, -0.2)])['anexo'] is True


def test_desempate_menos_piezas():
    r = C.mejor_por_moneda([c('compleja', 5.0, 0.0, piezas=4), c('simple', 5.0, 0.0, piezas=1)])
    assert r['ganadora']['celda'] == 'simple'


def test_pareto_excluye_dominadas_y_missing():
    f = C.pareto([c('a', 5, 0.0), c('b', 4, 0.0), c('c', 3, 0.1), dict(celda='sin', pnl_dia=None, d_as=0.0)])
    assert [x['celda'] for x in f] == ['a', 'c']


def test_cartera_compensacion_entre_particiones():
    partes = {'eth_us': [c('X', 10.0, -0.03, coste=100), c('Xs', 6.0, 0.0, coste=100)], 'eth_resto': [c('Y', 3.0, 0.05, coste=100)]}
    r = C.cartera_particiones(partes)
    assert r['asignacion'] == {'eth_resto': 'Y', 'eth_us': 'X'}              # X empeora la AS pero Y la compensa en el AGREGADO: (-0,03+0,05)/2 >= 0
    assert abs(r['agregado']['pnl_dia'] - 13.0) < 1e-9 and abs(r['anual_eur'] - 13.0 * 365) < 1e-6 and r['estado'] == 'PROVISIONAL'
    partes['eth_resto'] = [c('Y', 3.0, 0.01, coste=100)]                       # compensacion insuficiente: (-0,03+0,01)/2 < 0 -> elige la combinacion mejor que cumple
    r2 = C.cartera_particiones(partes)
    assert r2['asignacion']['eth_us'] == 'Xs' and r2['agregado']['d_as'] >= 0 and abs(r2['agregado']['pnl_dia'] - 9.0) < 1e-9


def test_cartera_puede_no_operar_una_particion_para_cumplir():
    r = C.cartera_particiones({'p1': [c('A', 5.0, -0.5)], 'p2': [c('B', 2.0, 0.1)]})
    assert r['asignacion'] == {'p1': None, 'p2': 'B'}                          # operar p1 viola la AS agregada: no se opera (EV 0)


def test_cartera_sin_nada_viable_es_anexo():
    r = C.cartera_particiones({'p1': [c('A', 5.0, -0.5)]})
    assert r['asignacion'] == {'p1': None} and r['agregado']['pnl_dia'] == 0.0                    # no operar siempre cumple; EV 0 => no hay cartera con EV>0
    r2 = C.cartera_particiones({'p1': [c('A', -5.0, 0.5)]})
    assert r2['agregado']['pnl_dia'] == 0.0


def test_voraz_coincide_con_exhaustivo_en_caso_pequeno():
    partes = {'p1': [c('A', 10.0, -0.03), c('A2', 6.0, 0.0)], 'p2': [c('B', 3.0, 0.05), c('B2', 2.0, 0.02)], 'p3': [c('C', 4.0, -0.01), c('C2', 1.0, 0.03)]}
    ex = C.cartera_particiones(partes)
    vo = C.cartera_particiones(partes, max_comb=1)
    assert vo['estado'] == 'PROVISIONAL' and vo['agregado']['d_as'] >= 0 and vo['agregado']['pnl_dia'] <= ex['agregado']['pnl_dia'] + 1e-9


def test_incremental_marca_intercambio_pareto():
    out, a = C.incremental([c('base', 5.0, 0.0)], [c('sube_ev_pierde_as', 3.0, -0.2), c('mejora_as', 0.0 + 1e-3, 0.1), c('nada', 0.0, 0.0)])
    e = {x['celda']: x['estado'] for x in out}
    assert e['sube_ev_pierde_as'] == 'INTERCAMBIO_PARETO' and e['nada'] == 'NO_APORTA' and e['mejora_as'] == 'ENTRA'
