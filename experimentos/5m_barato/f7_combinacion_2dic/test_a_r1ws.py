"""Tests de a_r1ws_prep.py / a_r1ws_filtro.py / a_r1ws_runner (guardas). Sin red, sin datos reales: fixtures sinteticas."""
import importlib
import json
import os
import subprocess
import sys
import types

import numpy as np
import pytest

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import a_r1ws_filtro as AF  # noqa: E402

T0 = 1_794_000_000_000
FIN15 = 1_794_000_900 // 900 * 900 + 900  # multiplo de 900


def hace_ms2(tmp, qrows, trows=()):
    """tokens: 0=ETH 15m YES, 1=ETH 15m NO, 2=ETH 5m YES (mid m5), 3=ETH 5m NO, 4=BTC 15m YES. qrows: (k, ex_rel, rx_rel, bid) ; trows: (k, rx_rel, sz)."""
    iso = lambda s: __import__('datetime').datetime.fromtimestamp(s, __import__('datetime').timezone.utc).strftime('%Y-%m-%d %H:%M:%S+00:00')
    tm = np.array([['ETH', '15min', '111', iso(FIN15), 'YES'], ['ETH', '15min', '111', iso(FIN15), 'NO'], ['ETH', '5min', '222', iso(FIN15 - 300), 'YES'],
                   ['ETH', '5min', '222', iso(FIN15 - 300), 'NO'], ['BTC', '15min', '333', iso(FIN15), 'YES']])
    q = np.array(qrows, float).reshape(-1, 4)
    tr = np.array(list(trows), float).reshape(-1, 3)
    np.savez(tmp / 'ms2_2026-11-16.npz', tokens=np.array([f't{i}' for i in range(5)]), tmap=tm, t0=np.int64(T0), q_k=q[:, 0].astype(np.int16), q_t_ex=q[:, 1].astype(np.int32), q_t_rx=q[:, 2].astype(np.int32),
             q_v0=q[:, 3].astype(np.float32), q_v1=(q[:, 3] + 0.01).astype(np.float32), q_v2=np.ones(len(q), np.float32), q_v3=np.ones(len(q), np.float32),
             t_k=tr[:, 0].astype(np.int16), t_t_ex=tr[:, 1].astype(np.int32), t_t_rx=tr[:, 1].astype(np.int32), t_pr=np.full(len(tr), 0.2, np.float32), t_sd=np.ones(len(tr), np.float32), t_sz=tr[:, 2].astype(np.float32))


@pytest.fixture
def prep(tmp_path, monkeypatch):
    import a_r1ws_prep as PR
    importlib.reload(PR)
    out = tmp_path / 'out/'; out.mkdir()
    monkeypatch.setattr(PR, 'SA2', str(tmp_path) + '/'); monkeypatch.setattr(PR, 'OUT', str(out) + '/')
    q = [(0, 1000, 1010, 0.40), (0, 3000, 3010, 0.40), (0, 5000, 5020, 0.34), (0, 9000, 9010, 0.60),   # k0 desordenado abajo
         (0, 2000, -1, 0.99),                                                                           # sin rx: se descarta
         (1, 1000, 1005, 0.10), (4, 1000, 1005, 0.5), (2, 1000, 1002, 0.2)]                              # BTC y 5m no entran en s15
    trows = [(2, 4000, 10.0), (3, 4500, 20.0), (2, 29000, 7.0), (2, 31000, 100.0)]
    hace_ms2(tmp_path, q[::-1], trows)
    assert PR.dia('2026-11-16') == 0
    return PR, AF.Prep.desde_dia('2026-11-16', ruta=str(out) + '/'), out


def test_prep_comprime_orden_y_sin_rx(prep):
    PR, P, out = prep
    man = json.load(open(str(out) + '/a15_2026-11-16.json'))
    assert man['n_q15_sin_rx_descartadas'] == 1 and man['n_q15_con_rx'] == 5     # k0: 4 con rx + k1: 1 (BTC y 5m fuera)
    assert man['n_bid_cambios'] == 4                                              # k0: 0.40, 0.40 (comprimido), 0.34, 0.60 + k1
    assert ('BTC', FIN15, 'YES') not in P.s15 and ('ETH', FIN15, 'YES') in P.s15
    t, b = P.s15[('ETH', FIN15, 'YES')]
    assert list(t - T0) == [1010, 5020, 9010] and list(np.round(b, 2)) == [0.40, 0.34, 0.60]


def test_prep_idempotente(prep):
    PR, P, out = prep
    f = str(out) + '/a15_2026-11-16.npz'; m1 = os.path.getmtime(f)
    assert PR.dia('2026-11-16') == 0 and os.path.getmtime(f) == m1                # mismo sha de entrada: no rehace


def test_bid15_causal_sin_mirar_futuro(prep):
    _, P, _ = prep
    fin5 = FIN15 - 300
    assert P.bid15('eth', fin5, 'YES', T0 + 1009) == (None, 'sin_q_previo')
    assert P.bid15('eth', fin5, 'YES', T0 + 1010)[0] == pytest.approx(0.40)
    assert P.bid15('eth', fin5, 'YES', T0 + 5019)[0] == pytest.approx(0.40)        # el q de rx 5020 aun no existe para t=5019
    assert P.bid15('eth', fin5, 'YES', T0 + 5020)[0] == pytest.approx(0.34)
    assert P.bid15('eth', fin5, 'YES', T0 + 99999)[0] == pytest.approx(0.60)
    assert P.bid15('eth', fin5, 'NO', T0 + 2000)[0] == pytest.approx(0.10)
    assert P.bid15('sol', fin5, 'YES', T0 + 2000) == (None, 'sin_15m')


def test_fin15_techo_900():
    assert -(-int(1000) // 900) * 900 == 1800 and -(-int(900) // 900) * 900 == 900 and -(-int(1) // 900) * 900 == 900
    # 5m que acaba en el multiplo de 900 pertenece al 15m que acaba ahi
    p = AF.Prep.__new__(AF.Prep); p.s15 = {('ETH', 900, 'YES'): (np.array([0]), np.array([0.5], np.float32))}; p.tr = {}
    assert p.bid15('eth', 900, 'YES', 5)[0] == pytest.approx(0.5) and p.bid15('eth', 600, 'YES', 5)[0] == pytest.approx(0.5)
    assert p.bid15('eth', 901, 'YES', 5) == (None, 'sin_15m')


@pytest.mark.parametrize('b,L,esperado', [(0.33, 0.30, True), (0.34, 0.30, False), (0.30, 0.30, True), (0.10, 0.28, True), (0.5, 0.10, False), (0.13, 0.10, True), (0.131, 0.10, False)])
def test_A_frontera_y_redondeo(b, L, esperado):
    p = AF.Prep.__new__(AF.Prep); p.s15 = {('ETH', 900, 'YES'): (np.array([0]), np.array([b], np.float32))}; p.tr = {}
    r = AF.evalua(p, 'A', 0.03, 'eth', 'm', 900, 'YES', L, 10)
    assert r['A'] is esperado and r['veto'] is (not esperado)


def test_faltante_veta_y_off_no_veta():
    p = AF.Prep.__new__(AF.Prep); p.s15 = {}; p.tr = {}
    r = AF.evalua(p, 'A', 0.03, 'eth', 'm', 900, 'YES', 0.2, 10)
    assert r['veto'] and r['causa'] == 'sin_15m' and r['A'] is None
    assert not AF.evalua(p, 'off', 0.03, 'eth', 'm', 900, 'YES', 0.2, 10)['veto']
    p.s15 = {('ETH', 900, 'YES'): (np.array([0]), np.array([np.nan], np.float32))}
    assert AF.evalua(p, 'A', 0.03, 'eth', 'm', 900, 'YES', 0.2, 10)['causa'] == 'bid_invalido'
    p.s15 = {('ETH', 900, 'YES'): (np.array([0]), np.array([0.0], np.float32))}
    assert AF.evalua(p, 'A', 0.03, 'eth', 'm', 900, 'YES', 0.2, 10)['causa'] == 'bid_invalido'


def test_vol30_ventana_y_R1(prep):
    _, P, _ = prep
    # trades 5m (recepcion): 4000:10, 4500:20, 29000:7, 31000:100 ; ventana (t-30000, t]
    assert P.vol30('222', T0 + 4400) == 10.0
    assert P.vol30('222', T0 + 31000 - 1) == 37.0   # (999, 30999]: 10+20+7
    assert P.vol30('222', T0 + 34500) == pytest.approx(107.0)                      # (4500, 34500]: 7+100 (4000 y 4500 fuera: el limite izq es abierto)
    assert P.vol30('999', T0) == 0.0
    # AR1: A y vol>=26 y hora>=4
    P.s15[('ETH', FIN15, 'YES')] = (np.array([T0]), np.array([0.3], np.float32))
    t_ok = T0 + 34500
    assert AF.hora_utc(t_ok) == (t_ok // 3600000) % 24
    r = AF.evalua(P, 'AR1', 0.03, 'eth', '222', FIN15 - 300, 'YES', 0.28, t_ok)
    assert r['vol30'] >= 26 and (r['veto'] == (AF.hora_utc(t_ok) < 4))
    r2 = AF.evalua(P, 'AR1', 0.03, 'eth', '222', FIN15 - 300, 'YES', 0.28, T0 + 4400)
    assert r2['veto'] and r2['causa'] in ('R1ws_falso',)


class FakeHook:
    llamadas = []

    def no_armar(self, m, k, t, L):
        FakeHook.llamadas.append((m.mid, k, t, L)); return False


def test_instala_orden_banda_A_interno_y_alta_vs_repegado():
    def inst(HookCls, vb, bd):
        o = HookCls.no_armar
        def na(self, m, k, t, L):
            return True if vb(bd(m.coin), L) else o(self, m, k, t, L)
        HookCls.no_armar = na
        return lambda: setattr(HookCls, 'no_armar', o)
    p = AF.Prep.__new__(AF.Prep); p.s15 = {('ETH', 900, 'YES'): (np.array([0]), np.array([0.5], np.float32))}; p.tr = {}
    for modo, alta_vetada, repeg_vetado in (('A', True, True), ('A_alta', True, False), ('off', False, False)):
        class H:
            llamadas = []
            def no_armar(self, m, k, t, L):
                H.llamadas.append(t); return False
        F7BE = types.SimpleNamespace(instala=inst)
        f = AF.Filtro(p, modo); AF.instala(F7BE, f)
        F7BE.instala(H, lambda banda, L: L > 0.9, lambda c: 'vigente')
        h = H(); m = types.SimpleNamespace(mid='m', coin='eth', ku=1, kd=2, fin=900, o=None)
        assert h.no_armar(m, 1, 10, 0.20) is alta_vetada                           # A=falso (0.5-0.2>0.03): alta
        m.o = {'L': 0.2}
        assert h.no_armar(m, 1, 20, 0.20) is repeg_vetado
        assert h.no_armar(m, 1, 30, 0.95) is True                                    # banda: veto previo, sin llamada al interno ni log de A
        assert h.no_armar(m, 1, 40, 0.49) is False                                   # A verdadero -> pasa al interno
        assert H.llamadas[-1] == 40 and 30 not in H.llamadas and all(r[4] != 30 for r in f.log)


def test_filtro_log_y_k_lado():
    p = AF.Prep.__new__(AF.Prep); p.s15 = {('ETH', 900, 'NO'): (np.array([0]), np.array([0.2], np.float32))}; p.tr = {}
    f = AF.Filtro(p, 'A'); m = types.SimpleNamespace(mid='m', coin='eth', ku=7, kd=8, fin=600, o=None)
    assert f.decide(m, 8, 5, 0.19) is False and f.log[-1][2] == 'NO' and f.log[-1][6] is True
    assert f.decide(m, 7, 5, 0.19) is True and f.log[-1][10] == 'sin_15m'


def run_runner(args, env=None):
    e = dict(os.environ, **(env or {}))
    return subprocess.run([sys.executable, '-I', '-B', os.path.join(AQUI, 'a_r1ws_runner.py')] + args, capture_output=True, text=True, env=e)


def test_runner_rechaza_dia_ciego_modo_malo_y_sin_banda():
    assert 'CIEGOS' in run_runner(['2026-11-29', 'inf'], dict(A_R1WS_MODE='A')).stderr
    assert 'invalido' in run_runner(['2026-11-16', 'inf'], dict(A_R1WS_MODE='zz')).stderr
    r = run_runner(['2026-11-16', 'inf'], dict(A_R1WS_MODE='A', F7_BANDA_EJEC='0'))
    assert 'F7_BANDA_EJEC' in r.stderr and r.returncode != 0


# ---------------------------------------------------------------- cola / identidad / criba
def test_cola_reescribe_celdas_y_es_idempotente(tmp_path):
    c1 = tmp_path / 'c1.txt'
    c1.write_text('# x\nW1_K6R30 2026-11-16 0 F7_KSEM=K6R30 F7_BANDA_EJEC=1 F7_CFG_POR_MONEDA=/x/y.json\nW1_K6R30 2026-11-26 25 F7_KSEM=K6R30\nW1_K6R30 2026-11-29 0 F7_KSEM=K6R30\n')
    out = tmp_path / 'o.txt'
    cmd = [sys.executable, '-I', '-B', os.path.join(AQUI, 'a_r1ws_cola.py'), '--colas', str(c1), '--celdas', '*', '--dias', '2026-11-16,2026-11-26', '--out', str(out)]
    r = subprocess.run(cmd, capture_output=True, text=True); assert r.returncode == 0, r.stderr
    L = out.read_text().splitlines()
    assert L == ['AR_W1_K6R30 2026-11-16 0 F7_KSEM=K6R30 F7_BANDA_EJEC=1 F7_CFG_POR_MONEDA=/x/y.json A_R1WS_MODE=A', 'AR_W1_K6R30 2026-11-26 25 F7_KSEM=K6R30 A_R1WS_MODE=A']
    assert json.loads(r.stdout)['jobs'] == 2
    r2 = subprocess.run(cmd, capture_output=True, text=True); assert out.read_text().splitlines() == L and json.loads(r2.stdout)['jobs_nuevos'] == 0     # idempotente
    bad = subprocess.run(cmd[:-3] + ['--dias', '2026-11-29', '--out', str(out)], capture_output=True, text=True); assert bad.returncode != 0               # dia ciego rechazado


def test_identidad_detecta_diferencias(tmp_path):
    import pandas as pd
    for n, v in (('a', 0.2), ('b', 0.2), ('c', 0.3)):
        d = tmp_path / n; d.mkdir()
        pd.DataFrame(dict(x=[1, 2], L=[v, np.nan])).to_pickle(d / 'ordenes_K_base_2026-11-16.pkl'); pd.DataFrame(dict(y=[1.0, 2.0])).to_pickle(d / 'status_motor_2026-11-16.pkl')
    f = os.path.join(AQUI, 'a_r1ws_identidad.py')
    assert subprocess.run([sys.executable, '-I', '-B', f, str(tmp_path / 'a'), str(tmp_path / 'b'), '2026-11-16'], capture_output=True).returncode == 0
    assert subprocess.run([sys.executable, '-I', '-B', f, str(tmp_path / 'a'), str(tmp_path / 'c'), '2026-11-16'], capture_output=True).returncode == 1
    assert subprocess.run([sys.executable, '-I', '-B', f, str(tmp_path / 'a'), str(tmp_path / 'zz'), '2026-11-16'], capture_output=True).returncode == 2


def test_criba_clasifica_nunca_descarta_ambiguo():
    sys.path.insert(0, '/root/polymarket-research-dev-bk-f4/experimentos/5m_barato/b_k_ejecutor'); sys.path.insert(0, '/root/polymarket-research/experimentos/5m_barato/exp5bis_27nov')
    import a_r1ws_criba as CB
    assert CB.clasifica([0.30, 0.35, 0.32], 0.05)[0] == 'CRIBA_CLARA_POS'
    assert CB.clasifica([-0.30, -0.35, -0.32], 0.05)[0] == 'CRIBA_CLARA_NEG'
    assert CB.clasifica([0.30, -0.35, 0.02], 0.05)[0] == 'EXACTA'                  # ambiguo -> re-sim exacta
    assert CB.clasifica([0.01, 0.02, 0.015], 0.05)[0] == 'EXACTA'                  # dentro del margen
    assert CB.clasifica([0.3, 0.3], 0.05)[0] == 'EXACTA'                            # <3 dias: nunca criba clara
    assert CB.clasifica([0.3], 0.05)[0] == 'EXACTA'


def test_agrega_ic_dias_y_resumen_estatico():
    import pandas as pd
    sys.path.insert(0, '/root/polymarket-research-dev-bk-f4/experimentos/5m_barato/b_k_ejecutor'); sys.path.insert(0, '/root/polymarket-research/experimentos/5m_barato/exp5bis_27nov')
    import a_r1ws_agrega as AG
    m, lo, hi, n = AG.ic_dias([0.1, 0.2, 0.3])
    assert n == 3 and m == pytest.approx(0.2) and lo < 0.2 < hi
    assert AG.ic_dias([0.1])[1] is None and AG.ic_dias([])[0] is None and AG.ic_dias([0.1, np.nan, 0.3])[3] == 2   # missing != 0: NaN no cuenta
    F = pd.DataFrame([dict(dia='d', tipo='lado', coin='eth', A_dec=True), dict(dia='d', tipo='lado', coin='eth', A_dec=False), dict(dia='d', tipo='lado', coin='eth', A_dec=None),
                      dict(dia='d', tipo='relleno', coin='eth', A_dec=True, A_fill=True, pnl=-1.0, pnl_sin_fee=-1.0, cost=1.0, L=0.2), dict(dia='d', tipo='relleno', coin='eth', A_dec=False, A_fill=False, pnl=2.0, pnl_sin_fee=2.0, cost=1.0, L=0.2)])
    r = AG.resumen_estatico(F)['eth']
    assert r['lados_sin_dato'] == 1 and r['lados_A_dec_verdadero'] == pytest.approx(0.5) and r['A_dec=True']['ev_eur'] == pytest.approx(-1.0) and r['A_dec=False']['ev_eur'] == pytest.approx(2.0)
    assert r['cruce_A_dec_x_A_fill']['True|True'] == 1 and r['cruce_A_dec_x_A_fill']['False|False'] == 1
