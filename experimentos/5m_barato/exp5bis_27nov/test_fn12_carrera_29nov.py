"""Tests de la carrera FN12 (fn12_carrera_29nov). python3 -m pytest -q test_fn12_carrera_29nov.py"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fn12_carrera_29nov as C


def test_km_y_cola_acotada_por_censura():
    obs = [(30.0, True), (40.0, True), (50.0, False), (500.0, False)]                 # la censura deja cola S=0,5 sin resolver
    k = C.km(obs)
    assert list(k[0]) == [30.0, 40.0] and list(k[1]) == [0.75, 0.5]
    assert C.surv(k, [20.0], 'lo')[0] == 1.0 and C.surv(k, [35.0], 'lo')[0] == 0.75
    assert C.surv(k, [100.0], 'lo')[0] == 0.0 and C.surv(k, [100.0], 'hi')[0] == 0.5   # cota baja: cola ya cancelada; alta: nunca cancelada


def test_censurada_cuenta_en_el_riesgo_no_se_excluye():
    # la censura a 35 ms estaba en riesgo en t=30: S(30)=2/3 (n=3); excluirla daria 1/2 (sesgo hacia los rapidos)
    k = C.km([(30.0, True), (35.0, False), (40.0, True)]); assert abs(k[1][0] - 2 / 3) < 1e-12 and k[1][-1] == 0.0
    assert C.km([(30.0, True), (40.0, True)])[1][0] == 0.5


def test_prob_flip_extremos_y_monotonia():
    k = C.km([(float(x), True) for x in range(30, 70)]); D = np.full(100, 3.0)
    assert C.prob_flip(k, D, 10.0, 'lo') == 1.0 and C.prob_flip(k, D, 1000.0, 'hi') == 0.0     # c0 pequeno: siempre flip; c0 enorme: nunca
    p = [C.prob_flip(k, D, c, 'lo') for c in (20, 40, 60, 80)]; assert p == sorted(p, reverse=True)   # mas lejos el casado => menos flips
    assert C.prob_flip(k, D, 50.0, 'lo', 21.0) >= C.prob_flip(k, D, 50.0, 'lo')              # desplazar L hacia arriba nunca reduce el flip


def test_cuantil_d_pasa_por_los_cuantiles_medidos():
    DD = dict(libro=dict(p50=3.0, p90=5.1, p99=12.0, max=107.0))
    assert abs(C.cuantil_d(DD, 0.5) - 3.0) < 1e-9 and abs(C.cuantil_d(DD, 0.9) - 5.1) < 1e-9 and C.cuantil_d(DD, 1.0) == 107.0
