"""test_f7_porventana.py (engineer 3-Dic) -- etiquetas causales, router por ventana (stubs), pegado/certificacion. 0 red, 0 ordenes. Uso: ulimit -v 2000000; python3 -m pytest -q test_f7_porventana.py"""
import sys, types, json, numpy as np, pandas as pd, pytest
from pathlib import Path
AQUI = Path(__file__).resolve().parent
sys.path[:0] = [str(AQUI), '/root/polymarket-research-dev-bk-f4/experimentos/5m_barato/b_k_ejecutor', '/root/polymarket-research-dev-bk-f4']
import f7_pw_labels as L, f7_porventana as PW, f7_cert_pegado as CP
T0 = 1_794_700_800   # multiplo de 300
def px(vals, t0=T0 - 7200, dt=40):
    return {'ETH': np.array([[t0 + i * dt, v] for i, v in enumerate(vals)], float)}
def test_causal_no_mira_futuro():
    base = px(np.linspace(100, 101, 300)); tw = T0
    v1 = L.rv(base, 'ETH', tw - 3600, tw)
    fut = {'ETH': np.vstack([base['ETH'], [[tw + 5, 1e6], [tw + 9, 1]]])}
    assert L.rv(fut, 'ETH', tw - 3600, tw) == v1                       # muestras en/tras t_w no cambian rv
def test_failclosed_pocas_muestras_o_moneda_ausente():
    assert np.isnan(L.rv({'ETH': np.array([[T0 - 100, 1.], [T0 - 50, 1.]])}, 'ETH', T0 - 3600, T0))
    assert L.etiquetas(px(np.ones(3)), [T0]) == {T0: True}            # NaN => c cierta (F)
def test_umbral_frontera_estricto():
    PX = {a: np.array([[T0 - 3600 + i * 40, 100 * (1 + (0.001 if i % 2 else -0.001))] for i in range(90)]) for a in ('ETH', 'SOL', 'XRP')}
    v = L.rv60_pool(PX, T0); assert L.etiquetas(PX, [T0], umbral=v) == {T0: False} and L.etiquetas(PX, [T0], umbral=v - 1e-6) == {T0: True}
class SH:   # sub-hook stub
    def __init__(s, n): s.n = n; s.quien = {n: 1}; s.tau = {}
    def no_armar(s, m, k, t, L): return s.n
    def key(s, m, o): return (s.n, m.mid)
M = lambda coin, fin, mid=1: types.SimpleNamespace(coin=coin, fin=fin, mid=mid)
def test_router_despacha_por_ventana_y_moneda():
    por = {(c, v): SH(f'{c}{v}') for c in ('eth', 'sol') for v in 'XF'}; lab = {T0: True, T0 + 300: False}
    h = PW.HookPorVentana(por, list(por.values()), lab)
    assert h.no_armar(M('ETH', T0 + 300), 0, 0, 0) == 'ethF'          # c cierta -> F
    assert h.no_armar(M('SOL', T0 + 600, 2), 0, 0, 0) == 'solX'       # c falsa -> X
    assert h.no_armar(M('SOL', T0 + 900, 3), 0, 0, 0) == 'solF'       # etiqueta ausente -> F (fail-closed)
    assert h.traza == {1: 'F', 2: 'X', 3: 'F'}
def test_router_failclosed():
    h = PW.HookPorVentana({('eth', 'X'): SH('a')}, [], {T0: False})
    with pytest.raises(KeyError): h.no_armar(M('XRP', T0 + 300), 0, 0, 0)
    with pytest.raises(KeyError): h.no_armar(types.SimpleNamespace(coin='eth', mid=1), 0, 0, 0)
def ords(fin, coin, pnl, n=2, off=0):
    return pd.DataFrame([dict(mid=fin + i + off, coin=coin, k=0, n_ord=0, L=0.2, size=5.0, t_dec=fin * 1000 + i, q=1.0, pnl=pnl, fin=fin) for i in range(n)])
def test_pegado_y_certificacion():
    w1, w2 = T0 + 300, T0 + 600; lab = {w1 - 300: False, w2 - 300: True}
    RX = pd.concat([ords(w1, 'eth', 1.0), ords(w2, 'eth', 9.0)]); RF = pd.concat([ords(w1, 'eth', 5.0), ords(w2, 'eth', -1.0)])
    RP = CP.pega(RX, RF, lab); assert set(RP.pnl) == {1.0, -1.0}      # w1->X, w2->F
    RE = RP.copy(); r = CP.compara(RP, RE); assert r['certifica'] and r['frac_identicas'] == 1.0
    RE2 = RE.copy(); RE2.loc[RE2.fin == w1, 'pnl'] += 1.0; r2 = CP.compara(RP, RE2); assert not r2['certifica'] and r2['identicas'] == 1
def test_ruptura_umbral_1pct_y_99pct():
    lab = {}; ws = [T0 + 300 * (i + 1) for i in range(200)]
    RP = pd.concat([ords(w, 'eth', 1.0, n=1) for w in ws], ignore_index=True)
    RE = RP.copy(); RE.loc[RE.index[:3], 'q'] = 0.5                    # 3/200 distintas = 98,5 % < 99 %
    assert not CP.compara(RP, RE)['certifica']
    RE = RP.copy(); RE.loc[RE.index[:1], 'q'] = 0.5; r = CP.compara(RP, RE); assert r['certifica'] and r['distintas'] == 1   # 99,5 %, dPnL 0
    RE = RP.copy(); RE['pnl'] = RE.pnl * 1.02; assert not CP.compara(RP, RE)['certifica']   # dPnL 2 % > 1 %
def test_nan_no_es_cero_y_duplicados():
    RP = ords(T0 + 300, 'eth', 1.0); RE = RP.copy(); RE.loc[0, 'pnl'] = np.nan
    r = CP.compara(RP, RE); assert r['con_nan'] == 1 and not r['certifica']
    with pytest.raises(ValueError): CP.compara(pd.concat([RP, RP]), RE)
def test_ventana_faltante_y_main_blocked(tmp_path):
    RP = ords(T0 + 300, 'eth', 1.0); RE = pd.concat([RP, ords(T0 + 600, 'sol', 1.0)]); r = CP.compara(RP, RE); assert r['distintas'] == 1 and not r['certifica']
    out = tmp_path / 'o.json'; assert CP.main(['--x', '/no', '--f', '/no', '--exacta', '/no', '--labels', '/no', '--out', str(out)]) == 3 and json.load(open(out))['estado'] == 'BLOCKED'
def test_main_idempotente(tmp_path):
    w = T0 + 300; RX = ords(w, 'eth', 1.0); RX.to_pickle(tmp_path / 'x.pkl'); RX.to_pickle(tmp_path / 'f.pkl'); RX.to_pickle(tmp_path / 'e.pkl'); json.dump({str(w - 300): False}, open(tmp_path / 'l.json', 'w'))
    a = ['--x', str(tmp_path / 'x.pkl'), '--f', str(tmp_path / 'f.pkl'), '--exacta', str(tmp_path / 'e.pkl'), '--labels', str(tmp_path / 'l.json'), '--out', str(tmp_path / 'o.json')]
    assert CP.main(a) == 0; j1 = json.load(open(tmp_path / 'o.json')); assert CP.main(a) == 0; assert json.load(open(tmp_path / 'o.json')) == j1
