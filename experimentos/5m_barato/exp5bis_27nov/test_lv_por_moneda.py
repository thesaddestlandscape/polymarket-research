"""Tests del P por moneda (lv_a_siml): anclas unicas sobre el fuente SIM-L real, reversibles, HookL con l1 por moneda, fail-closed sin moneda. Sin sims pesadas."""
import sys, os, importlib, types
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
BKE = '/root/polymarket-research-dev-bk/experimentos/5m_barato/b_k_ejecutor'; sys.path[:0] = [BKE, '/root/polymarket-research-dev-bk']
import pytest, lv_a_siml as LVA


def fuente_siml():
    import siml as SL
    K5, RP, RV = SL.importa_rf5()
    p = RV.parchea(open(RV.SRC, encoding='utf-8').read()); q = RP.parchea_rapido(p)
    return SL, q, SL.parchea_siml(q)


def test_anclas_unicas_y_reversibles():
    SL, q, s = fuente_siml()
    s2 = LVA.pc_patch(s)
    assert s2 != s and LVA.pc_unpatch(s2) == s and '_la(m)' in s2 and "P['canc_block']" not in s2.split('def run_day')[1].split('busy[0] = max')[1][:60]


def test_ancla_ausente_falla():
    with pytest.raises(LVA.LatenciasBase):
        LVA.pc_patch('x = 1')


def test_tabla_por_moneda_difiere_y_sello_cambia():
    t = LVA.tabla_por_moneda()
    assert set(t) == {'ETH', 'SOL', 'XRP'} and len({tuple(v.values()) for v in t.values()}) == 3 and 'BTC' not in t
    assert LVA.sello() != LVA.sello(por_moneda=False)


def test_hookl_cancela_usa_l1_de_la_moneda_y_falla_sin_ella():
    import subprocess, json
    code = r'''
import sys; sys.path[:0]=["%s","%s","%s"]
import siml as SL, siml_run as SR, lv_a_siml as LVA, numpy as np
meta = LVA.parchea_siml(SL, SR)
seen = []
class HK:
    def cancela(self, m, o, trx): seen.append(o["t_arr"]); return False
H = SL.HookL(HK(), SR.cfg_de("base"), None)
M = lambda c: type("M", (), dict(coin=c))()
H.cancela(M("sol"), {"t_arr": 1000}, 0); H.cancela(M("XRP"), {"t_arr": 1000}, 0)
try: H.cancela(M("BTC"), {"t_arr": 1000}, 0); btc = "NO_FALLA"
except KeyError: btc = "KeyError"
P = SL.parametros_sim(SR.cfg_de("base"))
print(seen, btc, sorted(P["por_moneda"]))
SL.carga(); print("carga OK")
''' % (HERE, BKE, '/root/polymarket-research-dev-bk')
    r = subprocess.run([sys.executable, '-I', '-c', code], capture_output=True, text=True, timeout=300)
    assert r.returncode == 0, r.stderr[-800:]
    assert "[928, 934] KeyError ['ETH', 'SOL', 'XRP']" in r.stdout and 'carga OK' in r.stdout, r.stdout


def test_override_l1_47_cambia_tabla_y_sello(monkeypatch):
    base = LVA.tabla_por_moneda(); s0 = LVA.sello()
    monkeypatch.setenv('LV_L1_OVERRIDE', '47')
    t = LVA.tabla_por_moneda()
    assert all(v['l1'] == 47 for v in t.values()) and all(t[c]['LA'] < base[c]['LA'] for c in t) and LVA.sello() != s0
