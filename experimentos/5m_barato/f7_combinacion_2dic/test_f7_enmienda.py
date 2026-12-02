#!/usr/bin/env python3
"""Tests de la ENMIENDA 1 de la regla B/C (2-Dic noche): banda del ejecutor (veto), clasificacion de piezas, D2 (la AS no filtra), calibracion no excluye exactas, DUP/PA/G3/DEEPC no finalistas, cupo homogeneo (A6), P0C8, cobertura real, sello de codigo.
python3 -B -m pytest -q test_f7_enmienda.py"""
import hashlib
import json
import os
import sys
import tempfile

import pytest

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
BKE = '/root/polymarket-research-dev-bk-f4/experimentos/5m_barato/b_k_ejecutor'
sys.path.insert(0, BKE)
import f7_banda_ejec as BE  # noqa: E402
import f7_bc as B  # noqa: E402
import f7_cobertura as CO  # noqa: E402
import f7_cribado as CR  # noqa: E402

CELDA = CO.nombre(CO.familias()[1]) + '_c8'


def rec(pnl, ev, das, nu=100):
    return dict(pnl=pnl, lados_U=nu, ev_inc=ev, d_as=das)


def T_con(entries):
    T = {c: {} for c in B.MON}
    for (c, n, cb), v in entries.items():
        T[c][(n, cb)] = v
    return T


# ---------------------------------------------------------------- banda del ejecutor (veto) == bk_k6r.veto_banda
class FakeHook:
    def __init__(self):
        self.llamadas = []

    def no_armar(self, m, k, t, L):
        self.llamadas.append((k, L)); return False


class FakeM:
    def __init__(self, coin):
        self.coin = coin


def test_banda_ejec_veta_antes_que_el_hook_y_no_toca_estado():
    import bk_k6r as K
    H = type('H', (FakeHook,), {})
    restaura = BE.instala(H, K.veto_banda, lambda coin: {'eth': 'G0', 'sol': 'vigente'}.get(coin, 'vigente'))
    h = H()
    assert h.no_armar(FakeM('eth'), 1, 0, 0.25) is True and h.llamadas == []              # fuera de [0,10; 0,19]: veto SIN consultar FSM/Calma/V5 (como ExpBKK6R.k_no_armar)
    assert h.no_armar(FakeM('eth'), 1, 0, 0.15) is False and h.llamadas == [(1, 0.15)]    # dentro: delega en el hook original
    assert h.no_armar(FakeM('sol'), 1, 0, 0.25) is False                                   # banda vigente de SOL: sin veto extra (por moneda)
    assert h.no_armar(FakeM('eth'), 1, 0, None) is False                                   # objetivo None: no decide la banda (lo hace el ejecutor/motor)
    assert h.no_armar(FakeM('eth'), 1, 0, 0.10) is False and h.no_armar(FakeM('eth'), 1, 0, 0.19) is False and h.no_armar(FakeM('eth'), 1, 0, 0.20) is True   # bordes inclusivos [0,10; 0,19]
    restaura(); h2 = H(); assert h2.no_armar(FakeM('eth'), 1, 0, 0.25) is False


def test_banda_ejec_misma_funcion_que_el_ejecutor():
    import bk_k6r as K
    assert K.BANDAS['G0'] == (0.10, 0.19) and K.veto_banda('G0', 0.25) and not K.veto_banda('G0', 0.15) and not K.veto_banda('vigente', 0.29) and not K.veto_banda('L030', 0.30)
    src = open(os.path.join(AQUI, 'f7_frec_k6r_v6.py')).read()
    assert 'F7BE.instala(KS.HookK6R, BKR.veto_banda' in src and "BEJ = os.environ.get('F7_BANDA_EJEC') == '1'" in src                    # el simulador v6 usa LA funcion del ejecutor
    assert "(None if BEJ else BKR.BANDAS[BD])" in src and "'vigente' for c in PMC.bandas} if BEJ" in src                                   # con BEJ no se anula el objetivo H35 (otra dinamica: cancela_banda)


# ---------------------------------------------------------------- clasificacion
def test_clases_de_pieza():
    f_g250 = ('K6R30', 'on', 'G250', 1000, 'W0'); n = CO.nombre(f_g250) + '_c8'
    assert B.clase_pieza(n) == 'B_PURO' and B.clase_pieza(n, 'F1|vigente') == 'B_PURO' and B.clase_pieza(n, 'F1|G0') == 'B_BANDA'
    assert B.clase_pieza(n, None, dict(familia=list(f_g250), f='F1', banda='G0', dup=0)) == 'B_BANDA'
    assert B.clase_pieza(n, 'DUP') == 'DUP_SOLO_DESCARTE' and B.clase_pieza('B_x_ninguno_vigente_dup1') == 'DUP_SOLO_DESCARTE'
    assert B.clase_pieza('B_x+DEEPC250') == 'NO_DESPLEGABLE_SIN_CODIGO' and B.clase_pieza(n, 'R2_us') == 'NO_DESPLEGABLE_SIN_CODIGO'
    pa = [f for f in CO.familias() if f[2] in ('PA', 'G3')][0]
    assert B.clase_pieza(CO.nombre(pa) + '_c8') == 'NO_DESPLEGABLE_SIN_CODIGO' and B.clase_pieza('B_zz', None, dict(familia=list(pa), f='F1', banda='G0', dup=0)) == 'NO_DESPLEGABLE_SIN_CODIGO'
    assert 'OTRA_ESTRATEGIA_G0_SIN_REPEGADO' in B.CLASES                      # G0 del motor (escalera sin repegado) no existe en F7: va aparte, despues de B


# ---------------------------------------------------------------- D2
def test_d2_la_as_no_filtra_cribado_ni_final():
    r = B.resume({d: rec(5, 0.05, -0.9) for d in B.DEV})
    assert B.viable_cribado(r) and B.viable_final(r)                              # d_as muy negativa: NO descarta una combinacion con mas EV
    r2 = B.resume({d: rec(5, 0.05, None) for d in B.DEV}); assert B.viable_cribado(r2) and B.viable_final(r2) and r2['d_as'] is None           # d_as ausente: se publica None, no filtra
    assert not B.viable_cribado(B.resume({d: rec(-1, -0.01, 0.9) for d in B.DEV})) and not B.viable_final(B.resume({d: rec(0, 0.0, 0.9) for d in B.DEV}))
    r3 = B.resume({d: rec(p, 0.0, 0.0) for d, p in zip(B.DEV, (3, 3, -1))}); assert r3['dias_ev_pos'] == 2 and B.viable_final(r3)
    r4 = B.resume({d: rec(p, 0.0, 0.0) for d, p in zip(B.DEV[:2], (3, -1))}); assert not B.viable_final(r4)                                     # 2 dias validos (XRP): hacen falta los 2


def test_finalistas_calibracion_no_excluye_exactas_dup_pa_deepc_no_finalistas():
    f = ('K6R30', 'on', 'G250', 1000, 'W0'); n = CO.nombre(f) + '_c8'; pa = [x for x in CO.familias() if x[2] in ('PA', 'G3')][0]
    buena = {d: rec(5, 0.05, 0.0) for d in B.DEV}; mejor = {d: rec(50, 0.5, 0.0) for d in B.DEV}
    cfgs = [dict(coin='eth', combo='F1|G0', etiqueta='B_a', celda_origen=n, familia=list(f), f='F1', banda='G0', dup=0, kd=None),
            dict(coin='eth', combo='DUP', etiqueta='B_dup', celda_origen=n, familia=list(f), f='ninguno', banda='vigente', dup=1, kd=None),
            dict(coin='eth', combo='F1|vigente', etiqueta='B_pa', celda_origen='x', familia=list(pa), f='F1', banda='vigente', dup=0, kd=None)]
    T = T_con({('eth', n, None): buena, ('eth', 'B_a', None): {d: rec(8, 0.08, 0.0) for d in B.DEV}, ('eth', 'B_dup', None): mejor, ('eth', 'B_pa', None): mejor, ('eth', 'B_x+DEEPC250', None): mejor, ('eth', CO.nombre(pa) + '_c8', None): mejor})
    fin = B.finalistas(T, cfgs, {'eth': dict(pasa=False)})
    assert fin['eth']['celda'] == 'B_a' and fin['eth']['clase'] == 'B_BANDA'          # exacta B_BANDA elegible aunque la calibracion falle; DUP/PA/G3/DEEPC (mas EV) NO son finalistas
    cc = B.candidatas_con_codigo(T)
    assert {x['celda'] for x in cc['eth']} == {'B_x+DEEPC250', CO.nombre(pa) + '_c8'} and all(x['codigo'] != '?' for x in cc['eth'])


def test_candidatas_b_top10_margen_diversidad_y_sin_PA_G3():
    pa = [x for x in CO.familias() if x[2] in ('PA', 'G3')][0]; fams = [x for x in CO.familias() if x[2] in ('G250', 'sinG')][:14]
    E = {}
    for i, f in enumerate(fams):
        E[('eth', CO.nombre(f) + '_c8', 'ninguno|vigente')] = {d: rec(20 - i, 0.20 - i * 0.001, 0.0) for d in B.DEV}               # 14 celdas, ev decrece 0,001: todas dentro de 0,005 salvo las ultimas
    E[('eth', CO.nombre(fams[13]) + '_c8', 'F1|G0')] = {d: rec(1.0, 0.01, 0.0) for d in B.DEV}                                       # la mejor G0 es peor: entra por diversidad
    E[('eth', CO.nombre(pa) + '_c8', 'F1|vigente')] = {d: rec(99, 0.9, 0.0) for d in B.DEV}                                           # PA/G3: nunca a B
    cfgs, tz = B.candidatas_b(T_con(E))
    et = [c for c in cfgs if c['coin'] == 'eth' and c['combo'] != 'DUP']
    assert not any(c['clase'] == 'NO_DESPLEGABLE_SIN_CODIGO' for c in cfgs) and all(CO.nombre(pa) not in c['celda_origen'] for c in cfgs)
    assert len(et) <= B.CAP_B_MONEDA + 2 and len(et) >= 10 and any(c['banda'] == 'G0' for c in et) and sum(1 for c in et if c['deepc']) == 3
    assert [c['combo'] for c in cfgs if c['combo'] == 'DUP'] == []                                                           # sin celdas exactas viables: no hay DUP


# ---------------------------------------------------------------- colas y cupo
def test_cola_p0_6_dias_cupo8_y_a1_c8():
    L = B.cola_p0()
    assert len(L) == 6 and all(l.startswith('P0C8 ') and ' 25 ' in l and 'F7_KSEM=K6R' in l and all(e in l for e in B.PARIDAD_ENV) for l in L) and {l.split()[1] for l in L} == set(B.DEV + B.EVAL)
    A1 = CR.cola_a1_c8(); assert len(A1) == 240 and all(all(e in l for e in B.PARIDAD_ENV) for l in A1)
    assert all('F4_UP=vigente_sup' in l for l in A1)                                              # A1 = SUP exploratorio; la gemela INF solo llega en C
    c = B.cola_c({'eth': dict(celda=CELDA)}); assert all(all(e in l for e in B.PARIDAD_ENV) for l in B.con_paridad(c))


def test_celdas_completas_y_fallo_de_una_familia_no_tumba():
    with tempfile.TemporaryDirectory() as d:
        for c, dias in (('OK_c8', B.DEV), ('MAL_c8', B.DEV[:2])):
            for x in dias:
                p = f'{d}/{c}/ack_f0_w0_h21_inf'; os.makedirs(p, exist_ok=True); open(f'{p}/frec_{x}.json', 'w').write('{}')
        cola = d + '/cola.txt'; open(cola, 'w').write('# c\n' + '\n'.join(f'{c} {x} 0 A=1' for c in ('OK_c8', 'MAL_c8') for x in B.DEV) + '\n')
        ok, mal = B.celdas_completas(cola, B.DEV, d + '/'); assert ok == ['OK_c8'] and mal == ['MAL_c8']                           # incompleta => omitida del agregado (missing != 0), no aborta


def test_parse_celda_c8():
    f = CO.familias()[2]; assert B.parse_celda(CO.nombre(f) + '_c8') == (f, None) and B.parse_celda(CO.nombre(f, 'A') + '_c8') == (f, CO.KD_ROT[0])


# ---------------------------------------------------------------- agregador: cupo homogeneo
def test_agrega_v2_A6_cupo_y_politica():
    import f7_agrega_v2 as V
    assert V.cupo_de(None) == ('5', '0', '0')
    p8 = dict(max_vivas='8', slug_cap='1', banda_ejec='1'); p5 = dict(max_vivas='', slug_cap='', banda_ejec='')
    assert V.cupo_de(p8) == ('8', '1', '1') and V.cupo_de(p5) == ('5', '0', '0')
    j = lambda mv: dict(cfg=dict(mode='pcp', up='vigente_sup'), f7=dict(max_vivas=mv, slug_cap='1' if mv else '', banda_ejec='1' if mv else ''), sha_modulo='x' * 20)
    assert V.politica(j('8'))['max_vivas'] == '8' and V.politica(j(''))['max_vivas'] == '' and V.politica(j('8')) != V.politica(j(''))       # una celda con dias mezclados de cupo aborta (A2)
    datos = {'P0': dict(cfg={'d': None}, dir='/x/', pseudo=False), 'C8': dict(cfg={'d': j('8')}, dir='/x/', pseudo=False)}
    with pytest.raises(SystemExit):                                                                                                       # P0 historico (cupo 5) vs celda cupo 8: A6
        V.comprueba_manifiesto(datos, ['d'])
    datos['P0']['cfg'] = {'d': j('8')}
    V.sha_fich = lambda p: 'igual'; V.comprueba_manifiesto(datos, ['d'])                                                                    # P0C8 homogeneo: pasa


# ---------------------------------------------------------------- cobertura real
def test_cobertura_real_solo_cuenta_lo_que_tiene_metrica():
    todas = {CO.nombre(f) for f in CO.familias()}
    r = B.cobertura_real(todas)
    for c in B.MON:
        v = r[c]; assert v['efectivas'] == 3600 and v['exactas'] == 80 and v['aprox'] == 240 and v['exactas'] + v['aprox'] + v['sin_metrica'] == 3600
        assert v['por_causa']['K6_sin_derivar'] == 720 and v['por_causa']['DUP_solo_cota'] == 480 and v['por_causa']['F3_supuesto_igual_F1'] == 160 and v['cobertura_con_metrica'] < 0.10          # honestidad: <10 %, no «3.600/3.600»
    assert B.cobertura_real(set())['eth']['exactas'] == 0
    f = CO.familias()[0]; rb = B.cobertura_real(todas, [(list(f), 'F1', 'G0', 1, 'eth')])['eth']; assert rb['exactas'] == 81 or rb['exactas'] >= 80
    assert any('K6' in x for x in B.SIN_CALCULAR) and any('DUP' in x for x in B.SIN_CALCULAR) and any('F3' in x for x in B.SIN_CALCULAR) and any('M30' in x for x in B.SIN_CALCULAR) and any('0,16-0,19' in x for x in B.SIN_CALCULAR)


# ---------------------------------------------------------------- sello de la enmienda
def test_sello_enmienda_fail_closed():
    with tempfile.TemporaryDirectory() as d:
        base = d + '/cod'; os.makedirs(base)
        shas = {}
        for f in B.CODIGO_SELLADO:
            open(f'{base}/{f}', 'w').write('x ' + f); shas[f] = hashlib.sha256(open(f'{base}/{f}', 'rb').read()).hexdigest()
        p = d + '/e.json'; json.dump(dict(sha256_codigo=shas), open(p, 'w')); open(p + '.sha256', 'w').write(hashlib.sha256(open(p, 'rb').read()).hexdigest() + '\n')
        assert len(B.sello_enmienda(p, base)) == 64
        open(f'{base}/f7_cartera.py', 'a').write(' '); 
        with pytest.raises(SystemExit): B.sello_enmienda(p, base)                                      # cualquier fichero de codigo sellado cambiado => se niega a operar
        open(f'{base}/f7_cartera.py', 'w').write('x f7_cartera.py'); B.sello_enmienda(p, base)
        open(p, 'a').write(' ')
        with pytest.raises(SystemExit): B.sello_enmienda(p, base)                                      # JSON cambiado
        with pytest.raises(SystemExit): B.sello_enmienda(d + '/no_existe.json', base)                   # ausente => BLOCKED


def test_cartera_franja_particiones():
    f1, f2 = [x for x in CO.familias() if x[2] in ('G250', 'sinG')][:2]
    E = {}
    for f, us, rs in ((f1, 4.0, -1.0), (f2, 1.0, 3.0)):
        n = CO.nombre(f) + '_c8'
        E[('eth', n, 'R2_us')] = {d: rec(us, 0.05, 0.0) for d in B.DEV}; E[('eth', n, 'R2_resto')] = {d: rec(rs, 0.05, 0.0) for d in B.DEV}
    r = B.cartera_franja(T_con(E), 'eth')
    assert r['asignacion'] == {'eth|resto': CO.nombre(f2) + '_c8|R2_resto', 'eth|us': CO.nombre(f1) + '_c8|R2_us'} and abs(r['agregado']['pnl_dia'] - 7.0) < 1e-9
    assert B.cartera_franja(T_con({}), 'eth') is None
