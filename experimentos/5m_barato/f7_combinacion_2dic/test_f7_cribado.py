#!/usr/bin/env python3
"""Tests de f7_cribado con una salida sintetica de f7_agrega_v2 (claves reales: metricas[nom][coin].todos/piezas, emparejado_P0[nom][coin].as_emparejado). python3 -B -m pytest -q test_f7_cribado.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f7_cobertura as CO  # noqa: E402
import f7_cribado as CR  # noqa: E402


def sint(celdas):
    """celdas: {nombre: {coin: (pnl, n_dias, as_celda, as_p0, sin2)}}"""
    res = dict(metricas={'P0': {c: dict(todos=dict(n_dias=3, pnl=0.0, ev_inc=0.0, sin2=None, rell_dia=10), piezas=0) for c in CR.MON}}, emparejado_P0={})
    for n, d in celdas.items():
        res['metricas'][n] = {c: dict(todos=dict(n_dias=nd, pnl=p, ev_inc=p / 100.0, sin2=s2, rell_dia=20.0), piezas=2) for c, (p, nd, ac, a0, s2) in d.items()}
        res['emparejado_P0'][n] = {c: dict(as_emparejado=dict(celda=ac, p0=a0, n=50)) for c, (p, nd, ac, a0, s2) in d.items()}
    return res


def test_registros_y_marca_sin2_3_dias():
    n = CO.nombre(('K6R30', 'on', 'G250', 250, 'W0'))
    res = sint({n: {c: (9.0, 3, -0.01, -0.02, None) for c in CR.MON}})
    r = CR.registros(res, 'eth')
    assert len(r) == 1 and r[0]['pnl_dia'] == 3.0 and abs(r[0]['d_as'] - 0.01) < 1e-12 and r[0]['sin2_no_disponible'] and r[0]['ev_sin2'] == 0.09
    res2 = sint({n: {'eth': (9.0, 6, -0.01, -0.02, 0.02), 'sol': (9.0, 6, None, -0.02, 0.02), 'xrp': (9.0, 6, 0, 0, 0.0)}})
    assert not CR.registros(res2, 'eth')[0]['sin2_no_disponible'] and CR.registros(res2, 'sol')[0]['d_as'] is None                  # missing != 0


def test_top_familias_ronda_robin_y_viables_primero():
    fams = CO.familias()
    nom = [CO.nombre(f) for f in fams[:6]]
    res = sint({nom[0]: {'eth': (30.0, 3, -0.05, 0.0, None), 'sol': (1.0, 3, 0.0, 0.0, None), 'xrp': (1.0, 3, 0.0, 0.0, None)},         # ETH: mayor EV pero AS peor que la base (no viable, si Pareto)
                nom[1]: {'eth': (9.0, 3, 0.0, 0.0, None), 'sol': (5.0, 3, 0.0, 0.0, None), 'xrp': (2.0, 3, 0.0, 0.0, None)},
                nom[2]: {'eth': (3.0, 3, 0.1, 0.0, None), 'sol': (8.0, 3, 0.0, 0.0, None), 'xrp': (3.0, 3, 0.0, 0.0, None)}})
    el, traza = CR.top_familias(res, 3)
    assert el[0] == fams[1] and len(el) == 3 and len(set(el)) == 3                                  # 1.o la viable de mayor EV de ETH (la de AS peor queda detras)
    assert traza[CO.nombre(fams[1])] == 'eth#1' and fams[0] in el                                    # la de mayor EV pero no viable entra por la frontera de Pareto (intercambio visible)


def test_cola_a2_rotaciones_sin_duplicados_y_solo_diseno():
    L = CR.cola_a2(CO.familias()[:3])
    assert len(L) == 3 * 2 * 3 and len({(l.split()[0], l.split()[1]) for l in L}) == len(L)
    assert all(l.split()[1] in ('2026-11-16', '2026-11-17', '2026-11-25') for l in L) and any(l.endswith('K6R_KDEEP=eth=3,sol=3,xrp=3') for l in L)


def test_cola_b_env_exacto():
    L = CR.cola_b([dict(familia=('K6R30', 'on', 'G250', 1000, 'W0'), f='F1', banda='G0', dup=1, kd=dict(eth=3, sol=2, xrp=2), etiqueta='W1B_x')], dias=('2026-11-16',))
    assert L == ['W1B_x 2026-11-16 0 F7_KSEM=K6R30 F4_MODE=pcp F4_UP=vigente_sup F4_G250=1 F4_HOLD=1000 K6R_F=F1 K6R_BANDA=G0 F7_DUP=1 K6R_KDEEP=eth=3,sol=2,xrp=2']
