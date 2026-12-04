"""test_f7_camplio_p2.py (engineer 3-Dic) -- pares/configs/etiquetas de P2 aditivas y derivado de banda por ventana. Stubs y ficheros DISENO (solo lectura); 0 sims, no llama a cron_pesado. Uso: ulimit -v 3000000; python3 -m pytest -q test_f7_camplio_p2.py"""
import json, os, sys, types
from pathlib import Path
import pytest
AQUI = Path(__file__).resolve().parent
sys.path[:0] = [str(AQUI), '/root/polymarket-research-dev-bk-f4/experimentos/5m_barato/b_k_ejecutor', '/root/polymarket-research-dev-bk-f4']
import f7_camplio as CA, f7_camplio_p2 as P2, f7_porm as P, f7_porventana as PW, f7_porventana_banda as PWB
DS = ('2026-11-16', '2026-11-17', '2026-11-25')
def lineas_diseno():
    j = CA.lee_cola(); L = j['cola']['S1_DEV'] + [' '.join(l.split()) for l in open(CA.Z + '/tanda2/TOTAL/B/cola_B.txt') if l.strip() and not l.startswith('#')]
    return {l.split()[0]: l.split() for l in L}
def test_mitad_a_config_reproduce_env_de_la_cola():
    n = 0
    for nom, t in lineas_diseno().items():
        k = P2.partes(nom)
        if not k: continue
        c, ef = P.valida_cfg(P2.cfg_de({'eth': k, 'sol': k, 'xrp': k}))
        env = dict(x.split('=', 1) for x in t[3:]); e = ef['eth']
        pm = P.PorMoneda(c, 'x', 't', ef)
        assert (e['k_sem'], e['calma'], e['f']) == (env['F7_KSEM'], env.get('F7_CALMA', 'on'), env.get('K6R_F', 'ninguno')), nom
        assert (e['g250'], e['hold_ms']) == (env.get('F4_G250') == '1', int(env.get('F4_HOLD', 0))), nom
        assert {'L030': 'vigente'}.get(env.get('K6R_BANDA', 'vigente'), env.get('K6R_BANDA', 'vigente')) == e['banda'], nom
        assert pm.w_ms('eth') == int(t[2]), (nom, pm.w_ms('eth')); n += 1
    assert n > 40
def test_partes_rechaza_no_desplegables():
    for n in ('P0C8', 'P0', 'W1_K6R_on_PA_W0_c8', 'B_W1_K6R_on_G250_W0_c8_F1_G0_dup1', 'B_W1_K6R_on_G250_W0_c8_F1_G0_dup0+DEEPC250'):
        assert P2.partes(n) is None, n
    assert P2.partes('B_W1_K6R_on_G250_W0_c8_F1_L030_dup0') == ('W1_K6R_on_G250_W0_c8', 'F1', 'vigente')
def H():
    k = lambda i, b='vigente': (f'W1_K6R_on_G250_W0_c8', ['ninguno', 'F1', 'F3'][i % 3], b)
    a, b, c, g = k(0), k(1), k(2), k(0, 'G0')
    h = dict(us={a: dict(pnl=10, das=-0.01, lados=10), b: dict(pnl=5, das=0.02, lados=10), g: dict(pnl=9, das=0.0, lados=10), c: dict(pnl=-1, das=0.1, lados=10)},
             resto={a: dict(pnl=3, das=-0.01, lados=10), b: dict(pnl=4, das=0.01, lados=10), c: dict(pnl=1, das=0.02, lados=10), g: dict(pnl=2, das=0.0, lados=10)})
    return h, a, b, c, g
def test_elige_regla():
    h, a, b, c, g = H()
    sel, no = P2.elige(h, [dict(piezas=['B_W1_K6R_on_G250_W0_c8_ninguno_L030_dup0', 'P0C8'])], n_pnl=2, n_as=1, asabs=False)      # regla ANTERIOR (3-Dic)
    assert len(no) == 1 and [p['pnl_dia'] for p in sel[:2]] == [14, 13]
    assert [p['estado'] for p in sel[:2]] == ['SIMULABLE', 'NECESITA_CODIGO_BANDA']
    assert sel[2]['motivo'] == 'top_as_ok' and sel[2]['d_as'] >= 0
    assert all(h['us'][tuple(p['us'])]['pnl'] > 0 and p['us'] != p['resto'] for p in sel)
    sel, no = P2.elige(h, [dict(piezas=['B_W1_K6R_on_G250_W0_c8_ninguno_L030_dup0', 'B_W1_K6R_on_G250_W0_c8_F1_L030_dup0'])], 0, 0, asabs=False)
    assert sel[0]['us'][1] == 'ninguno' and sel[0]['pnl_dia'] == 14                          # orientacion de mas EV
def test_elige_asabs_enmienda_4dic():
    """Enmienda 4-Dic (OK Javi): la aditiva final exige as_abs del par >= 0; solo pares de MISMA banda se simulan; sin as_abs => fuera; forzado con as_abs<0 => no_sim."""
    h, a, b, c, g = H()
    for fr in h:
        for k, v in h[fr].items():
            v['as_abs'] = None
    h['us'][a]['as_abs'], h['resto'][a]['as_abs'], h['resto'][b]['as_abs'], h['resto'][c]['as_abs'] = 0.02, -0.01, 0.01, 0.03          # us:a +0.02 | resto: a -0.01, b +0.01, c +0.03
    h['us'][g]['as_abs'], h['resto'][g]['as_abs'] = 0.05, 0.05                                                                       # banda G0 (otra banda que a/b/c)
    sel, no = P2.elige(h, [dict(piezas=['B_W1_K6R_on_G250_W0_c8_ninguno_L030_dup0', 'B_W1_K6R_on_G250_W0_c8_F1_L030_dup0'])], n_pnl=7)
    assert sel and all(p['as_abs'] is not None and p['as_abs'] >= 0 for p in sel) and all(p['estado'] == 'SIMULABLE' for p in sel)
    assert all(p['us'][2] == p['resto'][2] for p in sel)                                                                              # misma banda
    assert not any(tuple(p['us']) == a and tuple(p['resto']) == a for p in sel)                                                      # nunca el par con as_abs < 0 ni mitades identicas
    assert any('NECESITA_CODIGO_BANDA' in x.get('motivo', '') for x in no)                                                           # pares G0|vigente que cumplen: registrados, no simulados
    assert all(h['us'][tuple(p['us'])]['pnl'] > 0 for p in sel)
    pnls = [p['pnl_dia'] for p in sel if p['motivo'] == 'top_pnl_asabs']
    assert pnls == sorted(pnls, reverse=True)
    h['us'][a]['as_abs'] = -0.5
    sel, no = P2.elige(h, [dict(piezas=['B_W1_K6R_on_G250_W0_c8_ninguno_L030_dup0', 'B_W1_K6R_on_G250_W0_c8_F1_L030_dup0'])], n_pnl=7)
    assert any('AS absoluta del par' in x.get('motivo', '') for x in no)
    for fr in h:
        for v in h[fr].values(): v['as_abs'] = None
    sel, no = P2.elige(h, [], n_pnl=7)
    assert sel == []                                                                                                                  # sin AS absoluta medida (missing) nada pasa: missing != 0
def test_labels_franja(tmp_path):
    lab = {int(k): v for k, v in json.load(open(P2.labels_dia(DS[0], str(tmp_path)))).items()}
    t0 = min(lab); assert len(lab) == 288 and t0 % 86400 == 0
    assert lab[t0 + 13 * 3600] is False and lab[t0 + 13 * 3600 - 300] is True and lab[t0 + 21 * 3600 - 300] is False and lab[t0 + 21 * 3600] is True
    m = lambda h: types.SimpleNamespace(fin=t0 + h * 3600 + 300)
    assert PW.variante(lab, m(14)) == 'X' and PW.variante(lab, m(2)) == 'F'
def env_pw(tmp_path, x, f, banda=True):
    for n, d in (('x', x), ('f', f)): (tmp_path / n).write_text(json.dumps(d))
    (tmp_path / 'l').write_text(json.dumps({'1794700800': True}))
    return dict(REARM_MODE='ack', F7_BANDA_EJEC='1' if banda else '0', F7_PW_X_CFG=str(tmp_path / 'x'), F7_PW_F_CFG=str(tmp_path / 'f'), F7_PW_LABELS=str(tmp_path / 'l'))
def mit(b): return {c: ('W1_K6R_on_G250_W0_c8', 'ninguno', b) for c in ('eth', 'sol', 'xrp')}
def test_pw_sellado_acepta_par_misma_banda_y_rechaza_distinta(tmp_path):
    y = {c: ('W1_K6R30_off_sinG_W25_c8', 'F3', 'vigente') for c in ('eth', 'sol', 'xrp')}
    _, _, u, _ = PW.carga_pw(env_pw(tmp_path, P2.cfg_de(mit('vigente')), P2.cfg_de(y))); assert len(u.grupos) == 2
    with pytest.raises(SystemExit): PW.carga_pw(env_pw(tmp_path, P2.cfg_de(mit('G0')), P2.cfg_de(mit('vigente'))))
def test_derivado_banda(tmp_path):
    px, pf, u, lab = PWB.carga_pw(env_pw(tmp_path, P2.cfg_de(mit('G0')), P2.cfg_de(mit('vigente'))))
    assert u.nombre.startswith('KX_PW_')
    with pytest.raises(SystemExit): PWB.carga_pw(env_pw(tmp_path, P2.cfg_de(mit('G0')), P2.cfg_de(mit('vigente')), banda=False))
    vistos = []
    class Hk:
        def no_armar(self, m, k, t, L): return False
    r = PWB.instala_banda(Hk, lambda banda, L: vistos.append(banda) or banda == 'G0', px, pf, {1000: False, 1300: True})
    m = lambda fin: types.SimpleNamespace(fin=fin, coin='ETH')
    assert Hk().no_armar(m(1300), 0, 0, 0.2) is True and Hk().no_armar(m(1600), 0, 0, 0.2) is False and vistos == ['G0', 'vigente']
    with pytest.raises(KeyError): Hk().no_armar(types.SimpleNamespace(fin=1300, coin='btc'), 0, 0, 0.2)
    r()
def test_anclas_derivado():
    import f7_frec_k6r_v7_pwb as F, f7_runner_v7_pwb as R
    s = F.fuente(); compile(s, 'f', 'exec'); assert 'instala_banda' in s and 'F7BE.instala(' not in s
    s = R.fuente(); compile(s, 'r', 'exec'); assert 'f7_frec_k6r_v7_pwb' in s
def test_pares_reales_solo_diseno(tmp_path):
    """Humo con los agregados crudos DISENO (A1c8 posthoc) ya existentes: forzados/top/as_ok salen y las configs validan."""
    M = P2.mitades(CA.Z + '/tanda2/TOTAL/B/agg')
    for c in ('eth', 'sol', 'xrp'):
        sel, no = P2.elige(M[c], CA.lee_cola()['pares_franja'][c]['forzados'])
        assert len(sel) <= 10 and all(p['as_abs'] >= 0 for p in sel)
        for p in sel:
            for mm in (p['us'], p['resto']): P.valida_cfg(P2.cfg_de({k: tuple(mm) for k in ('eth', 'sol', 'xrp')}))
