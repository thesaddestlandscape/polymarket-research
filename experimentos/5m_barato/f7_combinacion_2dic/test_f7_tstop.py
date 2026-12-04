"""test_f7_tstop.py (engineer T_STOP, 4-Dic) -- T_STOP por moneda en el SIMULADOR F7 (f7_tstop, f7_porventana_pc, f7_frec_k6r_v8_ts, f7_runner_v8_ts).
(1) carga/validacion fail-closed; (2) el parche sustituye EXACTAMENTE los 7 usos de run_day y nada de la cabecera; con todo 60 el comportamiento de `paso`/`evtimes` es el de la constante (identidad);
(3) per-coin: el motor parcheado usa el T_STOP de SU moneda (dos mercados, dos monedas); (4) etiquetas por moneda: plano == sellado, anidado distinto por moneda, fail-closed; (5) anclas de las derivaciones;
(6) el DEF de T_STOP = el del ejecutor firmado (experimento_maker_h47.T_STOP_DEF); (7) 0 ordenes: ningun modulo toca red/ejecutor real. Uso: ulimit -v 3000000; python3 -m pytest test_f7_tstop.py -q"""
import json, sys, re, types, pytest
from pathlib import Path
AQUI = Path(__file__).resolve().parent
BKE = '/root/polymarket-research-dev-bk-f4/experimentos/5m_barato/b_k_ejecutor'
for p in (str(AQUI), BKE, '/root/polymarket-research-dev-bk-f4'):
    if p not in sys.path: sys.path.insert(0, p)
import f7_tstop as TS, f7_porventana as PW0, f7_porventana_pc as PC, f7_frec_k6r_v8_ts as V8, f7_runner_v8_ts as R8
BPS = '/root/polymarket-research/misiones/5m_barato/alpha_miner_B_F5_15nov/f5_v4_17nov/b_real_sim/b_policy_sim.py'
def cfg(tmp_path, d):
    p = tmp_path / 'ts.json'; p.write_text(json.dumps(d)); return {TS.ENV: str(p)}
def test_defecto_todo_60():
    ts, sha = TS.carga({}); assert sha == 'DEFECTO' and set(ts.values()) == {60.0} and set(ts) == set(TS.MONEDAS)
def test_carga_ok_y_failclosed(tmp_path):
    ts, sha = TS.carga(cfg(tmp_path, {'sol': 120, 'eth': 60.0})); assert ts['sol'] == 120.0 and ts['eth'] == 60.0 and ts['xrp'] == 60.0 and len(sha) == 64
    for mal in ({'sol': 45}, {'sol': 121}, {'sol': True}, {'sol': '120'}, {'doge': 120}, [1, 2], {'sol': None}):
        with pytest.raises(TS.TStopError): TS.carga(cfg(tmp_path, mal))
    with pytest.raises(TS.TStopError): TS.carga({TS.ENV: str(tmp_path / 'no_existe.json')})
def test_deep_exige_60(tmp_path):
    TS.exige_sin_deep({c: 60.0 for c in TS.MONEDAS}, {'F7_DEEP_V2': '250,1000'})        # con todo 60 se admite (como v7)
    with pytest.raises(TS.TStopError): TS.exige_sin_deep({**{c: 60.0 for c in TS.MONEDAS}, 'sol': 120.0}, {'F7_DEEP_V2': '250,1000'})
    with pytest.raises(TS.TStopError): TS.fn_ts({**cfg(tmp_path, {'sol': 120}), 'F7_DEEP': '250'})
def test_parche_sobre_fuente_real():
    src = open(BPS).read(); p = TS.parchea(src)
    cab = src[:src.find('\ndef run_day(')]
    assert p.startswith(cab) and 'T_STOP = NS[' in p.split('def run_day(')[0]                  # la definicion global NO se toca
    cuerpo = p.split('def run_day(', 1)[1]
    assert not TS.RE_USO.search(cuerpo) and cuerpo.count('_TS(m)') == TS.USOS_ESPERADOS
    compile(p, 'b_policy_sim_parcheado', 'exec')
    with pytest.raises(TS.TStopError): TS.parchea(src.replace('(T_STOP + 2)', '(T_STOP + 2) + 0*T_STOP'))   # un uso mas => fail-closed
    with pytest.raises(TS.TStopError): TS.parchea('x = 1\n')
def test_parche_sobre_fuente_con_parches_siml():
    """Los parches de lv_a_siml reescriben las lineas de t_hard/settle (siguen con T_STOP): el parche debe seguir contando 7."""
    src = open(BPS).read()
    src = src.replace("t_arr = t + LA; t_hard = int(m.fin * 1000 - T_STOP * 1000 + LC + 1000)", "t_arr = t + _la(m); t_hard = int(m.fin * 1000 - T_STOP * 1000 + _lc(m) + 1000)")
    src = src.replace("settle(m, m.o, int(m.fin * 1000 - T_STOP * 1000 + LC))", "settle(m, m.o, int(m.fin * 1000 - T_STOP * 1000 + _lc(m)))")
    assert len(TS.RE_USO.findall(TS.parchea(src).split('def run_day(', 1)[1])) == 0
def test_semantica_por_moneda(tmp_path):
    """`_TS(m)` evalua con la moneda de SU mercado; con T_STOP=60 igual a la constante (identidad)."""
    f = TS.fn_ts(cfg(tmp_path, {'sol': 120, 'eth': 60}))
    M = lambda c: types.SimpleNamespace(coin=c)
    assert f(M('sol')) == 120.0 and f(M('SOL')) == 120.0 and f(M('eth')) == 60.0 and f(M('xrp')) == 60.0
    with pytest.raises(TS.TStopError): f(M('doge'))
    assert TS.fn_ts({})(M('sol')) == TS.DEF_S
def test_efecto_en_el_calculo_de_ventana():
    """evtimes parcheado: hi = (fin - _TS(m))*1000 + 1000; sol (120) corta 60 s antes que eth (60), en el mismo mercado sintetico."""
    cuerpo = TS.parchea(open(BPS).read()).split('def run_day(', 1)[1]
    linea = [l for l in cuerpo.splitlines() if 'hi = int(' in l][0]; expr = linea.split('hi = ')[1].split(';')[0].strip()
    ns = {'int': int, '_TS': TS.fn_ts({})}
    for c, T in (('eth', 60.0), ('sol', 60.0)):
        ns['m'] = types.SimpleNamespace(fin=1000, coin=c); assert eval(expr, ns) == int((1000 - T) * 1000) + 1000
def test_def_igual_al_ejecutor_firmado():
    h47 = open('/root/polymarket-research-dev-bk-f4/experimento_maker_h47.py').read()
    assert float(re.search(r'^T_STOP_DEF = ([0-9.]+)', h47, re.M).group(1)) == TS.DEF_S
def test_etiquetas_plano_igual_sellado():
    class M: pass
    m = M(); m.fin = 1794787500 + 300; m.coin = 'sol'
    assert PW0.variante({1794787500: True}, m) == PC.variante({'sol': {1794787500: True}, 'eth': {1794787500: True}}, m) == 'F'
    assert PW0.variante({1794787500: False}, m) == PC.variante({'sol': {1794787500: False}}, m) == 'X'
    assert PC.variante({'sol': {}}, m) == 'F'                                                       # etiqueta ausente => F (fail-closed hacia c cierta)
def test_etiquetas_por_moneda_difieren():
    class M: pass
    lab = {'xrp': {100: False}, 'eth': {100: True}}
    a, b = M(), M(); a.fin = b.fin = 400; a.coin, b.coin = 'xrp', 'eth'
    assert PC.variante(lab, a) == 'X' and PC.variante(lab, b) == 'F'
    c = M(); c.fin = 400; c.coin = 'sol'
    with pytest.raises(KeyError): PC.variante(lab, c)                                                # moneda sin mapa: fail-closed
    with pytest.raises(KeyError): PC.variante(lab, types.SimpleNamespace(coin='xrp'))                # mercado sin fin
def test_normaliza_labels():
    assert PC._normaliza({'100': True}, ('eth', 'sol')) == {'eth': {100: True}, 'sol': {100: True}}
    assert PC._normaliza({'xrp': {'100': False}, 'eth': {'100': True}}, ('eth', 'xrp')) == {'xrp': {100: False}, 'eth': {100: True}}
    with pytest.raises(SystemExit): PC._normaliza({'xrp': {'100': False}}, ('eth', 'xrp'))        # falta una moneda del brazo
def test_derivaciones_anclas():
    s = V8.fuente(); r = R8.fuente()
    assert s.count('F7TS.parchea(s4)') == 1 and s.count("'_TS': F7TS.fn_ts()") == 1 and s.count('F7TS.escribe(OUT, dia)') == 1 and 'import f7_porventana_pc as F7PW' in s and 'import f7_porventana as F7PW' not in s
    assert 'f7_frec_k6r_v8_ts' in r and 'f7_frec_k6r_v7_pw' not in r.replace('f7_frec_k6r_v7_pw.py', '')
    compile(s, 'v8', 'exec'); compile(r, 'r8', 'exec')
def test_origen_intacto():
    import hashlib
    for n, h in (('f7_frec_k6r_v7.py', 'e0d3e77733150183'), ('f7_runner_v7.py', '65775941b33fa36e')): assert hashlib.sha256(open(AQUI / n, 'rb').read()).hexdigest()[:16] == h
def test_sin_ordenes_ni_red():
    for n in ('f7_tstop.py', 'f7_porventana_pc.py', 'f7_frec_k6r_v8_ts.py', 'f7_runner_v8_ts.py'):
        t = open(AQUI / n).read()
        assert not re.search(r'requests|urllib|socket|py_clob|live_trade|post_order|create_order|live/\.env', t.replace('0 red', '').replace('0 ordenes', ''))
# ---- router por ventana con etiquetas POR MONEDA contra los modulos reales del motor (mismo fixture de ticks grabados que test_f7_pw_motor)
import numpy as np
import f7_porm as P
import bk_f7_config as C
from test_f7_porm import mundo, router_sim, FIX
from test_f7_pw_motor import pm_de, CFG_X, CFG_F, COINS, mundo_aislado
def _router(w, mod, pmX, pmF, labels, bsrc):
    K5, KS, BKR, PV, TB = w["K5"], w["KS"], w["BKR"], w["PV"], w["TB"]
    u = PW0.PMUnion(pmX, pmF, 'l')
    CFGS = {cl: BKR.ConfigK6R(cl[0], cl[1] == "on", cl[2], "vigente") for cl in u.grupos}
    for c in CFGS.values(): K5.POLITICAS_K6[c.nombre_politica] = c.fila_tabla()
    ct = P.instala_pcp_por_variante(K5, PV, dict(F4_MODE="pcp", F4_UP="vigente_sup", F4_SEED="F4-v1"), list(u.grupos))
    a = ("x", K5.POLITICAS_K6, lambda k: TB.SerieStub(), bsrc, K5.lee_cortes(), 1.0, lambda: {})
    cx = {cl: (ct[cl], CFGS[cl], CFGS[cl].nombre_politica) for cl in pmX.grupos}; cf = {cl: (ct[cl], CFGS[cl], CFGS[cl].nombre_politica) for cl in pmF.grupos}
    return mod.construye_router_pw(K5, KS, BKR, cx, cf, pmX, pmF, labels, a, {})
@pytest.mark.skipif(not FIX.exists(), reason="fixture de ticks grabados ausente")
def test_router_pc_por_moneda_y_plano_igual_a_sellado(mundo_aislado):
    w = mundo_aislado; TB, VB = w["TB"], w["VB"]; z = np.load(FIX)
    bsrc = {c: VB.ordena_rx(z[f"{c}_t"], z[f"{c}_p"]) for c in COINS}
    pmX, pmF = pm_de(CFG_X), pm_de(CFG_F)
    rX, _ = router_sim(w, pmX, bsrc); rF, _ = router_sim(w, pmF, bsrc)
    T0 = 1_794_700_800; plano = {T0 + 300 * i: bool(i % 2) for i in range(40)}
    rs, _ = _router(w, PW0, pmX, pmF, plano, bsrc)                                                          # el sellado (f7_porventana)
    rp, _ = _router(w, PC, pmX, pmF, {c: dict(plano) for c in COINS}, bsrc)                                 # PC con el MISMO plano replicado
    lab = {'eth': {T0 + 300 * i: bool(i % 2) for i in range(40)}, 'sol': {T0 + 300 * i: not (i % 2) for i in range(40)}, 'xrp': {T0 + 300 * i: bool((i // 2) % 2) for i in range(40)}}
    rc, _ = _router(w, PC, pmX, pmF, lab, bsrc)                                                             # PC con etiquetas DISTINTAS por moneda
    rng = np.random.default_rng(7); vistos = set(); difXF = 0
    for i in range(900):
        c = COINS[i % 3]; q = int(rng.integers(int(z[f"{c}_t"][0]) + 500, int(z[f"{c}_t"][-1]))); j = int(rng.integers(0, 40)); k = int(rng.integers(0, 2))
        m = TB.MStub(f"p{i}", coin=c); m.fin = T0 + 300 * j + 300
        assert rp.no_armar(m, k, q + 300, 0.1) == rs.no_armar(m, k, q + 300, 0.1), i                         # plano replicado == sellado
        v = 'F' if lab[c][T0 + 300 * j] else 'X'; ref = rF if v == 'F' else rX; vistos.add((c, v))
        assert rc.no_armar(m, k, q + 300, 0.1) == ref.no_armar(m, k, q + 300, 0.1), (i, c, v)                # por moneda: cada mercado con SU etiqueta
        difXF += int(rX.no_armar(m, k, q + 300, 0.1) != rF.no_armar(m, k, q + 300, 0.1))
        o = dict(k=k, t_arr=q - int(rng.integers(0, 4000)), n_ord=i); assert rc.cancela(m, dict(o), q) == ref.cancela(m, dict(o), q), (i, c, v)
    assert len(vistos) == 6 and difXF > 20 and set(rc.traza.values()) == {'X', 'F'}
    class MM:
        def __init__(self, c): self.mid, self.coin, self.fin = 'm', c, T0 + 300
    with pytest.raises(KeyError): rc.no_armar(MM('btc'), 0, T0 * 1000, 0.1)                                  # moneda sin etiquetas: fail-closed
