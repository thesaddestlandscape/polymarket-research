#!/usr/bin/env python3
"""Tests de f7_cobertura. python3 -B -m pytest -q test_f7_cobertura.py (<5 s)."""
import os
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f7_cobertura as C  # noqa: E402


def test_5184_nominales_3600_efectivas_80_familias():
    assert len(C.nominales()) == 5184 and len(C.efectivas()) == 3600 and len(C.familias()) == 80
    assert len({C.canon(c) for c in C.nominales()}) == 3600


def test_colapsos_hold_sin_gatillo_y_w_sin_rearme():
    a = ('K6R', 'on', 'sinG', 0, 'W0', 1, 0, 'ninguno', 'vigente'); b = ('K6R', 'on', 'sinG', 1000, 'W0', 1, 0, 'ninguno', 'vigente')
    assert C.canon(a) == C.canon(b)
    k1 = ('K6', 'on', 'G250', 250, 'W0', 1, 0, 'F3', 'G0'); k2 = ('K6', 'on', 'G250', 250, 'W25', 1, 0, 'F3', 'G0')
    assert C.canon(k1) == C.canon(k2) and C.familia(k1) == ('K6R', 'on', 'G250', 250, 'W0')           # K6 se deriva de la familia K6R (H3)
    assert C.canon(('K6R', 'on', 'G250', 250, 'W0', 1, 0, 'ninguno', 'vigente')) != C.canon(('K6R', 'on', 'G250', 250, 'W25', 1, 0, 'ninguno', 'vigente'))


def test_env_y_cola():
    env, w = C.env_familia(('K6R30', 'on', 'G250', 1000, 'W0'))
    assert w == '0' and env == ['F7_KSEM=K6R30', 'F4_MODE=pcp', 'F4_UP=vigente_sup', 'F4_G250=1', 'F4_HOLD=1000']                  # = P1vW0H de tanda1 (F7_K30_P1vW0H)
    env, w = C.env_familia(('K6R', 'off', 'PA', 250, 'W25'))
    assert w == '25' and 'F7_CALMA=off' in env and 'F4V_G_THR=0.7' in env and 'F4V_G_W=100' in env
    env, _ = C.env_familia(('K6R30', 'on', 'sinG', 0, 'W0'))
    assert 'F4_G250=1' not in env                                                                                                  # = F7_K30_P1vW0
    L, sk = C.cola_familias(C.familias(), ['2026-11-16', '2026-11-17', '2026-11-25'])
    assert len(L) == 77 * 3 and len(sk) == 3 and len({(l.split()[0], l.split()[1]) for l in L}) == len(L)                           # unicidad (celda, dia)
    assert all(l.split()[1] in ('2026-11-16', '2026-11-17', '2026-11-25') for l in L)                                                 # solo DISENO: EVAL intacta
    L2, _ = C.cola_familias(C.familias()[:2], ['2026-11-16'], kd_rot=C.KD_ROT[0], sufijo='A')
    assert len(L2) == 2 and L2[0].endswith('K6R_KDEEP=eth=1,sol=2,xrp=2') and L2[0].split()[0].endswith('_kdA')


def test_empaquetado_k_cubre_los_3_valores_por_moneda():
    for c in C.MONEDAS:
        assert {C.KD_DEFECTO[c], C.KD_ROT[0][c], C.KD_ROT[1][c]} == {1, 2, 3}


def test_cobertura_y_dia_sims():
    r = C.cubiertas(16); full = C.cubiertas(80)
    assert r['eth']['efectivas'] == 3600 and r['eth']['L1_cribadas'] + r['eth']['sin_cubrir'] == 3600 and r['eth']['L1_cribadas'] < 3600
    assert full['eth']['L1_cribadas'] == 3600 and full['eth']['sin_cubrir'] == 0 and full['eth']['L2_exactas'] == 240
    d = C.dia_sims(16)
    assert d['A1_cribado_familias'] == 77 * 3 and d['A2_rotaciones_K'] == 16 * 2 * 3 and d['total'] == sum(v for k, v in d.items() if k != 'total')


def test_calendario_respeta_ventanas_y_el_freeze():
    ini = datetime(2026, 12, 3, 2, 30, tzinfo=timezone.utc); fr = datetime(2026, 12, 4, 12, 0, tzinfo=timezone.utc)
    f0 = C.V.FLAG_NOCHE; C.V.FLAG_NOCHE = '/nonexistente/NOCHE_ABIERTA'                                 # 2-Dic noche: el test no depende de la bandera real (la franja noche esta abierta esta noche)
    try:
        uso = C.minutos_usables(ini, fr)
    finally:
        C.V.FLAG_NOCHE = f0
    assert 1100 <= uso <= 1300                                                                          # ~20,7 h usables (sin 06:00-09:15, puertas P1b, 21:50-02:30)
    cal = C.calendario([('A1', 231)], 1.65, 1.5, ini, fr)
    assert cal['A1']['antes_del_freeze'] and cal['A1']['fin'] > '2026-12-03T06:00Z'                       # el racimo 06:00-09:15 se salta
    assert not C.calendario([('X', 5000)], 1.65, 1.5, ini, fr)['X']['antes_del_freeze']
    inf = C.informe(16)
    assert inf['coste_recomendado']['cabe_en_ventana'] and not inf['coste_completo']['cabe_en_ventana']
