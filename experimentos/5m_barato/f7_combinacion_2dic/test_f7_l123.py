#!/usr/bin/env python3
"""Pruebas de f7_l123.py v2 (tras REDTEAM_L123_B1_3dic) sobre salidas YA existentes + sinteticos puros. 0 re-simulaciones, 0 escritura fuera de un tmp. Uso: python3 -I -B test_f7_l123.py"""
import json, os, sys, tempfile
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import f7_l123 as L  # noqa: E402
import pandas as pd  # noqa: E402

tmp = tempfile.mkdtemp(prefix='f7l123_')
DIAS = list(L.V.DISENO) + list(L.V.EVAL)

# 1) guarda dura >= 29-N; sin2
try:
    L.guarda_dias(['2026-11-29']); raise AssertionError('guarda 29-N no salto')
except SystemExit:
    pass
assert L.sin2({'a': 1, 'b': 2, 'c': 3}).startswith('NO_CALCULABLE') and abs(L.sin2({'a': 1, 'b': 2, 'c': 3, 'd': 10, 'e': 20}) - 2.0) < 1e-12

# 2) contiguidad (N1): 2 huecos separados NO; 3 consecutivos SI; 3 faltantes no consecutivos con >=50 % en una hora SI
sl = [pd.Timestamp('2026-11-26', tz='UTC') + pd.Timedelta(minutes=5 * i) for i in range(288)]
cg = lambda idx: L.cobertura_desde_slots(sl, [sl[i] for i in idx])['tramo_contiguo']
assert cg([10, 200]) is False and cg([50, 51]) is False and cg([50, 51, 52]) is True and cg([60, 62, 64]) is True and cg([10, 100, 200]) is False and cg([]) is False

# 3) descomposicion sobre cache real: identidad exacta con VetoPre; nulo por bloque
a = L.carga('P0', DIAS, 'eth'); assert all(v == 'cache' for v in a['fuente'].values()), a['fuente']
T = L.tabla_lados(a, 'eth'); assert {'pnl_sf', 'k', 'fin'} <= set(T.columns)
d0 = L.descompone(T, T.copy(), 200)
assert d0['d_pnl_eur'] == 0 and d0['seleccion_eur'] == 0 and d0['veto_pre_armado_eur'] == 0 and d0['mecanismo_eur'] == 0 and d0['n_pares'] == len(T)
rel = T[T.rell & (T.pnl != 0)].index[:7]
Tx = T.drop(index=rel)
d1 = L.descompone(Tx, T, 200)                                  # sin veto clasificado: todo en Seleccion
assert abs(d1['seleccion_eur'] + T.loc[rel, 'pnl'].sum()) < 1e-12 and d1['veto_pre_armado_eur'] == 0 and d1['mecanismo_eur'] == 0
vx = set(rel[:3])                                              # 3 de los 7 solo-P0 vetados por la celda => VetoPre, Sel el resto; identidad exacta
d1v = L.descompone(Tx, T, 200, v_x=vx, veto_info=dict())
assert abs(d1v['veto_pre_armado_eur'] + T.loc[list(vx), 'pnl'].sum()) < 1e-12 and abs(d1v['seleccion_eur'] + T.loc[rel[3:], 'pnl'].sum()) < 1e-12
assert abs(d1v['seleccion_eur'] + d1v['veto_pre_armado_eur'] + d1v['mecanismo_eur'] - d1v['d_pnl_eur']) < 1e-12 and d1v['n_veto_pre_P0_vs_celda'] == 3
Ty = T.copy(); k0 = rel[0]; Ty.loc[k0, 'pnl'] = T.loc[k0, 'pnl'] + 1.25
d2 = L.descompone(Ty, T, 200); assert abs(d2['mecanismo_eur'] - 1.25) < 1e-12 and d2['seleccion_eur'] == 0
nu = d2['nulo_permutacion']; assert nu['n_bloques'] <= d2['n_pares'] and nu['p_dos_colas_mec_por_bloque'] is not None and 'por_par' in ''.join(nu)
Tz = T.copy(); Tz.loc[rel[1], 'sin_desenlace'] = True
d3 = L.descompone(Tz, T, 200); assert d3['n_no_medibles_sin_desenlace'] == 1 and d3['n_U'] == len(T) - 1
assert L.descompone(Ty, T, 200)['nulo_permutacion'] == nu

# 3b) clasificacion de vetos con hook_eventos reales de dos celdas c8 (si existen): conjunto vetado => en Seleccion se mueve a VetoPre, identidad intacta
c8 = L.universo_c8()
if len(c8) >= 2:
    c = 'eth'; dd = [d for d in L.V.DISENO]
    ax, bx = L.carga(c8[0], dd, c), L.carga('P0C8' if 'P0C8' in c8 else c8[1], dd, c)
    if L.dias_ok(ax, dd) and L.dias_ok(bx, dd):
        rr = L.par_completo(ax, bx, dd, c, 100, 'veto/real')
        assert rr['identidad'].startswith('OK') and rr['veto_clasificado'] and rr['control_crudo'].startswith('OK')
        assert abs(rr['seleccion_eur'] + rr['veto_pre_armado_eur'] + rr['mecanismo_eur'] - rr['d_pnl_eur']) < 1e-9
        ok, mot = L.motor_comparable(c8[0], 'P0C8'); assert ok is True, mot       # mismo motor v6 y sin anclas en P0C8 (sin PCP)

# 4) fail-loud
x_mal = dict(U=a['U'].copy(), R=a['R'][a['R'].mid.astype(str) != str(a['U'].mid.iloc[0])].copy(), celda='malo', fuente={})
try:
    L.tabla_lados(x_mal, 'eth'); raise AssertionError('no detecto unidad sin lado armado')
except L.Falta:
    pass
try:
    L.tabla_lados(dict(U=pd.concat([a['U'], a['U'].iloc[:1]], ignore_index=True), R=a['R'], celda='dup', fuente={}), 'eth'); raise AssertionError('no detecto duplicado')
except L.Falta:
    pass
orig = L.control_crudo; n_ll = [0]
def _roto(x, T_, c, nom=()):
    n_ll[0] += 1
    return orig(x, T_, c, nom) + (1.0 if n_ll[0] == 1 else 0.0)
L.control_crudo = _roto
b = L.carga('F7_K30_P1vW0H', DIAS, 'eth')
try:
    L.par_completo(b, a, DIAS, 'eth', 50, 'x'); raise AssertionError('control crudo no salto')
except L.Identidad:
    pass
L.control_crudo = orig
r = L.par_completo(b, a, DIAS, 'eth', 200, 'eth/real')
cats = r['desglose_mecanismo']['categorias']
assert r['control_crudo'].startswith('OK') and sum(v['n'] for v in cats.values()) == r['n_pares'] and abs(sum(v['d_pnl'] for v in cats.values()) - r['mecanismo_eur']) < 1e-9

# 5) motor comparable (I6): sin f4_cfg => no comparable con motivo; pares con motor distinto excluidos con motivo; rol inferencia/diagnostico
ok, mot = L.motor_comparable('P0', 'F7_K30_P1vW0H'); assert ok is False and 'sin f4_cfg' in mot
cf = 'F7_K30_P1vW0H'; im = L.identidad_motor(cf); assert im is not None and set(L.MOTOR_CLAVES) <= set(im)
orig_m = L.identidad_motor
L.identidad_motor = lambda n, raiz=None: dict(orig_m(cf), seed='otra') if n == 'F7_K0_P1vW0H' else orig_m(n, raiz)
inc, exc, _ = L.pares_ablacion(cf, 'F7_K30_P1vW0', ['F7_K0_P1vW0H', 'F7_K30_P1vW0H', 'F7_K30_P1vW0'])
assert any(e['celda'] == 'F7_K0_P1vW0H' and 'seed' in e['motivo'] for e in exc) and all(len(t) == 4 for t in inc), (inc, exc)
L.identidad_motor = orig_m
inc2, exc2, _ = L.pares_ablacion(cf, 'F7_K30_P1vW0', ['F7_K0_P1vW0H', 'F7_K30_P1vW0H', 'F7_K30_P1vW0'])
assert all(t[3].startswith(('inferencia', 'diagnostico')) for t in inc2)

# 6) A3 LODO sintetico: ranking informativo => p pequeno; ruido => p alto; pliegue sin coste => no se rellena; closure sin fuga entre pliegues
rng = np.random.default_rng(3)
cand = [f'c{i}' for i in range(30)]; dev = ['d1', 'd2', 'd3']
def mkD(f):
    return {n: {d: (lambda pn: dict(pnl=pn, pnl_sf=pn, cost=10.0, n_arm=40, n_fill=10))(f(i)) for d in dev} for i, n in enumerate(cand)}
Di = mkD(lambda i: (i - 15) * 0.3 + rng.normal(0, 0.1)); Dn = mkD(lambda i: rng.normal(0, 3))
ri, rn = L.a3_nucleo(cand, Di, dev, 3, 500), L.a3_nucleo(cand, Dn, dev, 3, 500)
assert ri['estado'] == 'MEDIDA' and ri['p'] < 0.01 and ri['pliegues_positivos'] == 3 and rn['p'] > 0.05
assert all(v['top'] != v['peor'] for v in ri['pliegues'].values())
Dm = mkD(lambda i: 1.0)
for n in cand:
    Dm[n]['d2']['cost'] = 0.0
assert L.a3_nucleo(cand, Dm, dev, 3, 50)['estado'] in ('NO_APLICABLE', 'PARCIAL')       # pliegue(s) sin coste: no se publica estadistico
assert L.a3_nucleo(cand[:5], Di, dev, 3, 50)['estado'] == 'NO_APLICABLE'
sp = L.spec_a3(3, 500); assert sp['sha256'] == L.spec_a3(3, 500)['sha256'] and 'NO es inversion DEV->EVAL' in sp['tipo'] and 'NO es limpio' in sp['rejilla'] and '0.07' in sp['sensibilidad']
assert L.bonferroni(dict(eth=dict(estado='MEDIDA', principal_con_fee_por_fecha=ri, sensibilidad_fee_comun_cero=ri), sol=dict(estado='NO_APLICABLE'))) == 1
assert L.a3_estabilidad('xrp', cand[:2], L.V.DISENO, 3, 50, {})['estado'] == 'NO_APLICABLE'

# 7) tape A1 (N2): mids del borde de un hueco fuera; cobertura L2 real 18/24-N (I2): bimodal ~0,43, no el tape (=1,0)
sl_, cub, mids = L._slots_con_tape('xrp', '2026-11-26')
faltan = [s for s in sl_ if cub.get(s, 0) <= 0]; mt = L.mids_con_tape('xrp', '2026-11-26')
assert faltan and all(mids.get(s + pd.Timedelta(minutes=5)) not in mt for s in faltan) and len(mt) <= 288 - 3 * len(faltan) + 2
cv = L.cobertura_l2('2026-11-24'); rs = L.resumen_l2(cv, 'eth', '2026-11-24')
assert 0.40 < rs['fraccion_usada'] < 0.47 and rs['distribucion']['cero'] > 100 and rs['distribucion']['intermedio'] < 10 and L.cobertura_por_hora_l2(cv, 'eth', '2026-11-24')['patron'] != 'TODO_EL_DIA'
assert L.resumen_l2(L.cobertura_l2('2026-11-24'), 'eth', '2026-11-24')['n_mercados'] == 288
try:
    L.cobertura_l2('2026-12-31'); raise AssertionError('sin L2 debia fallar (fail-closed)')
except L.Falta:
    pass

# 8) corrida completa (celdas existentes, P0 historico): A1 con PARTIAL, A2, A3 sellado antes de calcular, idempotente
out1, out2 = tmp + '/o1', tmp + '/o2'
arg = lambda o: ['--w', '/nonexistent', '--out', o, '--p0', 'P0', '--celdas', 'eth=F7_K30_P1vW0H,sol=F7_K30_P1vW0,xrp=F7_K30_P1vW0H', '--nperm', '100', '--a3-regex', '^(F7_K|OLD_P)']
rc1, rc2 = L.main(arg(out1)), L.main(arg(out2))
j1, j2 = json.load(open(out1 + '/l123.json')), json.load(open(out2 + '/l123.json'))
assert not j1['errores'], j1['errores']
x = j1['a1_xrp']; assert x['estado'] == 'COMPLETE' and x['dias_parciales'] and 'BAJA_POTENCIA' in x['etiqueta'] and x['escenarios']['todos']['n_U'] > 0
assert all(v['estado'] == 'MEDIDA' for v in x['cobertura_horaria_parciales'].values())
assert 'sin_XRP/con_todos_los_dias' in j1['cartera'] and 'IN-SAMPLE' in j1['a2']['eth']['lectura'] and set(j1['a2']['eth']['descomposicion']) >= {'DEV_IN_SAMPLE', 'EVAL_IN_SAMPLE'}
assert j1['a3_sellado']['sha256'] == L.spec_a3(3, 100)['sha256'] and all(v['estado'] in ('MEDIDA', 'NO_APLICABLE') for v in j1['a3'].values())
for c in ('eth', 'sol', 'xrp'):
    assert j1['a2'][c]['estado'] == 'COMPLETE' and j1['a2'][c]['descomposicion']['todos_IN_SAMPLE']['identidad'].startswith('OK')
for k in ('inicio_utc', 'fin_utc', 'salida'):
    j1.pop(k); j2.pop(k)
assert j1 == j2, 'no idempotente'
assert os.path.exists(out1 + '/run_manifest_l123.json') and os.path.exists(out1 + '/l123_resumen.txt')

# 9) B1 (I2): restriccion por cobertura L2 inyectada; los lados fuera son no medibles (contados, no 0); sin cobertura => Falta (fail-closed)
fake = tmp + '/b1root/'
for nom, d0 in (('F7_K30_P1vW0H', L.dir_celda('F7_K30_P1vW0H')), ('P0', L.dir_celda('P0'))):
    os.makedirs(f'{fake}motor/{nom}'); os.symlink(d0.rstrip('/'), f'{fake}motor/{nom}/' + os.path.basename(d0.rstrip('/')))
L.B1_DIAS = ('2026-11-25', '2026-11-26')
real_cov = {d: L.cobertura_l2 for d in L.B1_DIAS}
cov_mitad = lambda d: {('eth', str(m)): (1.0 if int(m) % 2 == 0 else 0.0) for m in T.index.get_level_values(1).unique()}
rb = L.b1_pareado({'eth': 'F7_K30_P1vW0H'}, 'P0', 100, raiz=fake, cov_fn=cov_mitad)['eth']
assert rb['estado'] == 'COMPLETE' and set(rb['celda_vs_P0']) == {'2026-11-25', '2026-11-26', 'ambos_dias'} and rb['lados_fuera_cobertura_L2_no_medibles']['celda'] > 0
assert all(0.4 < v['fraccion_usada'] < 0.6 and v['umbral'] == L.UMBRAL_L2 for v in rb['cobertura_L2'].values()) and rb['gemela_vs_celda']['ambos_dias'] == 'NO MEDIDA' and 'ev_inc' not in json.dumps(rb)
n_all = rb['celda_vs_P0']['ambos_dias']['n_U']
rb2 = L.b1_pareado({'eth': 'F7_K30_P1vW0H'}, 'P0', 100, raiz=fake, cov_fn=lambda d: {('eth', str(m)): 1.0 for m in T.index.get_level_values(1).unique()})['eth']
assert rb2['celda_vs_P0']['ambos_dias']['n_U'] > n_all and rb2['lados_fuera_cobertura_L2_no_medibles']['celda'] == 0
def sin_cov(d):
    raise L.Falta('sin L2')
try:
    L.b1_pareado({'eth': 'F7_K30_P1vW0H'}, 'P0', 50, raiz=fake, cov_fn=sin_cov); raise AssertionError('B1 no fallo sin cobertura')
except L.Falta:
    pass

# 10) f7_b1_plan
import f7_b1_plan as BP
Wp = tmp + '/Wb1'; os.makedirs(Wp + '/C'); os.makedirs(Wp + '/P0C8')
assert BP.main(['--w', Wp]) == 3
json.dump(dict(finalistas=dict(eth=dict(celda='CX'), sol=dict(celda='CX'), xrp=None)), open(Wp + '/C/finalistas_C.json', 'w'))
open(Wp + '/C/cola_C.txt', 'w').write('CX 2026-11-26 0 F7_KSEM=K6R30 F7_MAX_VIVAS=8\nCX 2026-11-27 0 F7_MAX_VIVAS=8 F7_KSEM=K6R30\nCX_INF 2026-11-26 0 F7_KSEM=K6R30 F4_UP=vigente_inf\nOTRA 2026-11-26 0 A=1\n')
open(Wp + '/P0C8/cola_P0C8.txt', 'w').write('P0C8 2026-11-16 25 F7_KSEM=K6R\n')
assert BP.main(['--w', Wp]) == 0
cl = open(Wp + '/B1/cola_B1.txt').read().split('\n')[:-1]
assert len(cl) == 6 and all(l.split()[1] in ('2026-11-18', '2026-11-24') for l in cl) and 'P0C8 2026-11-24 25 F7_KSEM=K6R' in cl
open(Wp + '/C/cola_C.txt', 'a').write('CX 2026-11-28 0 F7_KSEM=K6R\n')
assert BP.main(['--w', Wp]) == 2
print('OK test_f7_l123')
