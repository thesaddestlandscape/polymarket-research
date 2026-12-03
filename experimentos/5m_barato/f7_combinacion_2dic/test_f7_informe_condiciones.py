#!/usr/bin/env python3
"""Smoke/pruebas de f7_informe_condiciones.py sobre salidas YA existentes (cache units/ de P0 y F7_K30_*; tanda1). 0 re-simulaciones, 0 escritura fuera de un tmp. Uso: python3 -I -B test_f7_informe_condiciones.py"""
import json, os, sys, tempfile
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import f7_informe_condiciones as I  # noqa: E402

V, AG = I.V, I.AG
DIAS = list(V.DISENO) + list(V.EVAL)
tmp = tempfile.mkdtemp(prefix='f7inf_')


def mkW(fin, name):
    W = f'{tmp}/{name}'; os.makedirs(W + '/C'); json.dump(dict(finalistas=fin, cartera_aditiva_no_validada=True), open(W + '/C/finalistas_C.json', 'w')); return W


def run(W, monedas, extra=()):
    return I.main(['--w', W, '--out', W + '/out', '--smoke', '--p0', 'P0', '--sin-gemela', '--monedas', monedas, *extra])


# 1) campos presentes, wallet NO MEDIDA, XRP SIN POTENCIA no entra en cartera ni como 0
W = mkW(dict(eth=dict(celda='F7_K30_P1vW0H'), sol=dict(celda='F7_K30_P1vW0'), xrp=dict(celda='F7_K30_P1vW0H')), 'ok')
rc = run(W, 'eth,sol,xrp'); rep = json.load(open(W + '/out/informe_condiciones.json'))
assert rc == 0 and rep['estado'] == 'COMPLETE', (rc, rep['estado'])
assert os.path.exists(W + '/out/run_manifest.json')
for c in ('eth', 'sol'):
    r = rep['monedas'][c]
    assert r['concentracion_wallet'] == 'NO MEDIDA' and r['estado'] == 'COMPLETE'
    assert set(r['escenarios']) == {'con_todos_los_dias', 'sin_excluidos', 'solo_excluidos_marcado'}, r['escenarios'].keys()
    s = r['escenarios']['con_todos_los_dias']['cifras']['sup']
    for f in ('ev_inc', 'ev_cond_unidad', 'ev_cond_eur', 'ic90', 'sin2', 'tasa_no_relleno_armado', 'p_armar', 'pnl_por_dia'):
        assert f in s, f
    assert 'epoca_medida' in r['rx_ex']['por_escenario']['con_todos_los_dias'] and r['rx_ex']['validacion_rx20_vs_cache'] == 'OK'
    # EV invariante a RX_EX
    evs = {v['ev_inc_control'] for v in r['rx_ex']['por_escenario']['con_todos_los_dias'].values()}
    assert len(evs) == 1, evs
    assert set(r['rx_ex']['por_escenario']['con_todos_los_dias']) == {'rx20', 'rx28', 'rx38', 'epoca_medida'}
    assert r['inversion']  # claves por escenario con potencia
x = rep['monedas']['xrp']
assert x['estado'] == 'SIN_POTENCIA' and x['cifras'] == 'SIN POTENCIA' and 'escenarios' not in x and x['concentracion_wallet'] == 'NO MEDIDA', x
for sk, cc in rep['cartera'].items():
    if isinstance(cc, dict) and cc.get('estado') == 'MEDIDA':
        assert 'xrp' not in cc['monedas'] and 'xrp' in cc['excluidas']
assert rep['cartera']['concentracion_wallet'] == 'NO MEDIDA'
print('OK 1: campos, wallet NO MEDIDA, XRP SIN POTENCIA fuera de cartera, EV invariante a RX_EX')

# 2) inversion con la regla ORACULO (selecciona los lados con pnl>0 de P0) debe superar inversa y placebo; regla inversa debe perder; regla vacia = NO_APLICABLE
c = 'eth'; P0 = I.carga_celda('P0', DIAS, c); U0 = P0['U']; K0 = P0['K']
Ug = U0[U0.gana.notna()]; pn = AG.pnl_u(Ug, 'principal').values
pos = {(d, c, m, l) for d, m, l, p in zip(Ug.dia, Ug.mid, Ug.lado, pn) if p > 0}; neg = {(d, c, m, l) for d, m, l, p in zip(Ug.dia, Ug.mid, Ug.lado, pn) if p < 0}
fill = {(d, c, m, l) for d, m, l in zip(U0.dia, U0.mid, U0.lado)}
nofill = K0 - fill
orac = I.inversion(U0, K0, pos | nofill, c, DIAS, nperm=300)
assert orac['estado'] == 'MEDIDA' and orac['regla_supera_inversa'] and orac['placebo']['p_diff_vs_placebo'] < 0.05, orac
anti = I.inversion(U0, K0, neg | nofill, c, DIAS, nperm=300)
assert anti['estado'] == 'MEDIDA' and not anti['regla_supera_inversa'] and not anti['regla_supera_placebo'], anti
rng = np.random.default_rng(1); lst = sorted(K0); az = {k for k in lst if rng.random() < 0.5}
alea = I.inversion(U0, K0, az, c, DIAS, nperm=300)
assert alea['estado'] == 'MEDIDA' and alea['placebo']['p_diff_vs_placebo'] > 0.01, alea['placebo']
assert I.inversion(U0, K0, set(K0), c, DIAS, nperm=50)['estado'] == 'NO_APLICABLE'          # no rechaza nada: inversa vacia
assert I.inversion(U0, K0, set(), c, DIAS, nperm=50)['estado'] == 'NO_APLICABLE'
print('OK 2: inversion oraculo>inversa y placebo; anti-oraculo no; aleatoria ~placebo; vacias NO_APLICABLE')

# 3) fail-loud: sin finalistas_C.json rc 3; sin cache de unidades -> FALLO de la moneda y rc 2; sin decide (modo real) -> FALLO; gemela obligatoria fuera de smoke
Wn = f'{tmp}/vacio'; os.makedirs(Wn + '/C')
assert I.main(['--w', Wn, '--out', Wn + '/o']) == 3
Wb = mkW(dict(eth=dict(celda='CELDA_QUE_NO_EXISTE'), sol=None, xrp=None), 'sinunits')
assert run(Wb, 'eth,sol,xrp') == 2
rb = json.load(open(Wb + '/out/informe_condiciones.json'))
assert rb['monedas']['eth']['estado'] == 'FALLO' and 'sin cache de unidades' in rb['monedas']['eth']['causa'] and rb['estado'] == 'PARTIAL' and rb['errores'], rb['estado']
assert rb['monedas']['sol']['estado'] == 'SIN_FINALISTA' and rb['monedas']['sol']['cifras'] == 'SIN POTENCIA'
assert rb['cartera']['sin_excluidos']['estado'] == 'SIN_MONEDAS_CON_POTENCIA'
Wd = mkW(dict(eth=dict(celda='F7_K30_P1vW0H'), sol=None, xrp=None), 'sindecide')
assert I.main(['--w', Wd, '--out', Wd + '/out', '--p0', 'P0', '--monedas', 'eth']) == 2           # real: sin decide_eth.json y sin gemela => FALLO
rd = json.load(open(Wd + '/out/informe_condiciones.json'))
assert rd['monedas']['eth']['estado'] == 'FALLO' and rd['monedas']['eth']['cifras'] == 'NO MEDIDA'
try:
    I.main(['--w', Wd, '--out', Wd + '/o2', '--sin-gemela']); raise AssertionError('--sin-gemela sin --smoke debe abortar')
except SystemExit:
    pass
print('OK 3: fail-loud (sin finalistas rc3; sin units/decide/gemela -> FALLO, nunca 0)')
print('TODO OK; tmp =', tmp)
