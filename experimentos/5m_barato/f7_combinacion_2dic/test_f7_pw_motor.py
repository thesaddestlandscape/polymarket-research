"""test_f7_pw_motor.py (engineer 3-Dic, cola 5.7) -- hook por VENTANA contra los modulos REALES del motor/ejecutor (dev-bk-f4: HookK6R, HookPCPV, K5) con ticks GRABADOS (fixture ETH/SOL/XRP 25 min): humo MECANICO, sin EV, 0 sims de dia.
(1) el router PW decide EXACTAMENTE como el router por moneda de X en ventanas sin c y como el de F en ventanas con c (no_armar/cancela/quien/tau/t_end), intercalado; (2) no vacio (X y F difieren y ambos se ejercitan);
(3) W por (moneda, variante) en el hook FREC; (4) fail-closed: bandas/k_deep distintos, falta de variable, F7_CFG_POR_MONEDA a la vez; (5) anclas de la derivacion del frec/runner. Uso: ulimit -v 3000000; python3 -m pytest -q test_f7_pw_motor.py"""
import sys, json, types, pytest, numpy as np
from pathlib import Path
AQUI = Path(__file__).resolve().parent
BKE = '/root/polymarket-research-dev-bk-f4/experimentos/5m_barato/b_k_ejecutor'
for p in (str(AQUI), BKE, '/root/polymarket-research-dev-bk-f4'):
    if p not in sys.path: sys.path.insert(0, p)
import f7_porm as P, f7_porventana as PW, f7_frec_k6r_v7_pw as FPW, f7_runner_v7_pw as RPW
import bk_f7_config as C, bk_frecuencia_motor as FM
from test_f7_porm import mundo, router_sim, FIX            # fixture y constructor del router por moneda (mismo que f7_frec_k6r_v5)
CFG_X = {}                                                                                        # BASE del ejecutor
CFG_F = {"variante": {"k_sem": "K6R", "calma": "off"}, "pcp": {"g250": False, "hold_ms": 0}}      # distinta en k_sem, calma y PCP (G250)
def pm_de(d): cfg = C.valida(d); return P.PorMoneda(cfg, json.dumps(d, sort_keys=True), 't', C.efectiva(cfg))
COINS = ('eth', 'sol', 'xrp')
def test_union_failclosed():
    x = pm_de(CFG_X)
    with pytest.raises(SystemExit): PW.PMUnion(x, pm_de({"variante": {"banda": "G0"}}), 'l')                  # bandas distintas
    with pytest.raises(SystemExit): PW.PMUnion(x, pm_de({"k_deep": {"eth": 2}}), 'l')                         # k_deep distinto
    u = PW.PMUnion(x, pm_de(CFG_F), 'l'); assert len(u.grupos) == 2 and u.nombre.startswith('KX_PW_') and u.kd == x.kd
def test_carga_pw_env(tmp_path):
    def f(n, d): (tmp_path / n).write_text(json.dumps(d)); return str(tmp_path / n)
    env = dict(REARM_MODE='ack', F7_PW_X_CFG=f('x.json', CFG_X), F7_PW_F_CFG=f('f.json', CFG_F), F7_PW_LABELS=f('l.json', {'1794700800': True}))
    px, pf, u, lab = PW.carga_pw(env); assert lab == {1794700800: True} and u.sha_labels and len(u.grupos) == 2
    for k in ('F7_PW_X_CFG', 'F7_PW_F_CFG', 'F7_PW_LABELS'):
        e = dict(env); e.pop(k)
        with pytest.raises(SystemExit): PW.carga_pw(e)
    with pytest.raises(SystemExit): PW.carga_pw(dict(env, F7_CFG_POR_MONEDA=env['F7_PW_X_CFG']))              # una sola fuente de configuracion
    with pytest.raises(SystemExit): PW.carga_pw({k: v for k, v in env.items() if k != 'REARM_MODE'})          # exige ack (como el camino por moneda)
@pytest.fixture
def mundo_aislado(mundo):
    K5 = mundo['K5']; snap = dict(K5.POLITICAS_K6); ch = K5.construye_hook
    yield mundo
    K5.POLITICAS_K6.clear(); K5.POLITICAS_K6.update(snap); K5.construye_hook = ch      # no contaminar test_f7_porm (misma sesion)
def router_pw(w, pmX, pmF, labels, bsrc):
    """Construido EXACTAMENTE como la derivacion f7_frec_k6r_v7_pw (CFGS/instala_pcp_por_variante sobre la UNION + construye_router_pw)."""
    K5, KS, BKR, PV, TB = w["K5"], w["KS"], w["BKR"], w["PV"], w["TB"]
    u = PW.PMUnion(pmX, pmF, 'l')
    CFGS = {cl: BKR.ConfigK6R(cl[0], cl[1] == "on", cl[2], "vigente") for cl in u.grupos}
    for c in CFGS.values(): K5.POLITICAS_K6[c.nombre_politica] = c.fila_tabla()
    ct = P.instala_pcp_por_variante(K5, PV, dict(F4_MODE="pcp", F4_UP="vigente_sup", F4_SEED="F4-v1"), list(u.grupos))
    a = ("x", K5.POLITICAS_K6, lambda k: TB.SerieStub(), bsrc, K5.lee_cortes(), 1.0, lambda: {})
    cx = {cl: (ct[cl], CFGS[cl], CFGS[cl].nombre_politica) for cl in pmX.grupos}; cf = {cl: (ct[cl], CFGS[cl], CFGS[cl].nombre_politica) for cl in pmF.grupos}
    return PW.construye_router_pw(K5, KS, BKR, cx, cf, pmX, pmF, labels, a, {})
@pytest.mark.skipif(not FIX.exists(), reason="fixture de ticks grabados ausente")
def test_router_pw_igual_a_X_o_F_segun_etiqueta(mundo_aislado):
    w = mundo_aislado; TB, VB = w["TB"], w["VB"]; z = np.load(FIX)
    bsrc = {c: VB.ordena_rx(z[f"{c}_t"], z[f"{c}_p"]) for c in COINS}
    pmX, pmF = pm_de(CFG_X), pm_de(CFG_F)
    rX, _ = router_sim(w, pmX, bsrc); rF, _ = router_sim(w, pmF, bsrc)
    T0 = 1_794_700_800; labels = {T0 + 300 * i: bool(i % 2) for i in range(40)}      # alternas: impar => c cierta => F ; par => X
    rp, subs = router_pw(w, pmX, pmF, labels, bsrc)
    assert len(subs) == 2 and rp.por[('eth', 'X')] is not rp.por[('eth', 'F')]
    rng = np.random.default_rng(13); cont = {'X': dict(no_armar=0, cancela=0), 'F': dict(no_armar=0, cancela=0)}; difXF = 0
    for i in range(1200):
        c = COINS[i % 3]; q = int(rng.integers(int(z[f"{c}_t"][0]) + 500, int(z[f"{c}_t"][-1]))); j = int(rng.integers(0, 40))
        m = TB.MStub(f"p{i}", coin=c); m.fin = T0 + 300 * j + 300; v = 'F' if labels[T0 + 300 * j] else 'X'; ref = rF if v == 'F' else rX; k = int(rng.integers(0, 2))
        a, b = rp.no_armar(m, k, q + 300, 0.1), ref.no_armar(m, k, q + 300, 0.1); assert a == b, (i, v); cont[v]['no_armar'] += int(a)
        difXF += int(rX.no_armar(m, k, q + 300, 0.1) != rF.no_armar(m, k, q + 300, 0.1))
        o = dict(k=k, t_arr=q - int(rng.integers(0, 4000)), n_ord=i); r1, r2 = rp.cancela(m, dict(o), q), ref.cancela(m, dict(o), q); assert r1 == r2, (i, v)
        if r1:
            cont[v]['cancela'] += 1; assert rp.quien[rp.key(m, o)] == ref.quien[ref.key(m, o)] and rp.tau[rp.key(m, o)] == ref.tau[ref.key(m, o)] and rp.t_end(m, o, q) == ref.t_end(m, o, q)
    assert all(cont[v][t] > 0 for v in cont for t in cont[v]), cont                 # los dos brazos se ejercitan
    assert difXF > 20                                                                # X y F realmente difieren (la prueba no es vacia)
    assert set(rp.traza.values()) == {'X', 'F'}
def test_frec_w_por_ventana(tmp_path):
    pmX = pm_de(CFG_X); pmF = pm_de({"rearme": {"w": "congelado"}}); T0 = 1_794_700_800; lab = {T0: True, T0 + 300: False}
    f = PW.frec_por_ventana(FM, FM.FlagsFrec(rearm="ack", tvis_floor_ms=0, w_ms=0, hyst_up=2, hyst_down=1), pmX, pmF, lab, 7, "2026-11-16")
    class MM:
        def __init__(self, fin): self.mid, self.coin, self.fin = "mid_igual", "sol", fin
    R = {}
    for nom, fin in (('F', T0 + 300), ('X', T0 + 600)):
        o = dict(n_ord=0, k=0); f.ctx(MM(fin), o, 1_000_000, "regla", 0, 1700); R[nom] = f.R(MM(fin), o); assert f.f is f.f0
    assert R['F'] - R['X'] == pmF.w_ms('sol') - pmX.w_ms('sol') == 25 or R['F'] != R['X']            # W de F (congelado) != W de X (w0), por ventana
    with pytest.raises(KeyError): f.ctx(types.SimpleNamespace(mid='z', coin='btc', fin=T0), dict(n_ord=1, k=0), 1_000_000, "regla", 0, 1700)
def test_derivaciones_anclas_y_sha(monkeypatch, tmp_path):
    for M_ in (FPW, RPW):
        s = M_.fuente(); compile(s, 'd', 'exec')
        f = tmp_path / 'o.py'; f.write_text('x=1'); monkeypatch.setattr(M_, 'ORIG', str(f))
        with pytest.raises(SystemExit): M_.fuente()
        monkeypatch.undo()
    s = FPW.fuente(); assert 'carga_pw()' in s and 'construye_router_pw' in s and 'F7PM.construye_router(' not in s and 'F7PM.frec_por_moneda(' not in s
    r = RPW.fuente(); assert 'f7_frec_k6r_v7_pw' in r and "runpy.run_path(os.path.join(AQUI, 'f7_frec_k6r_v7.py')" not in r and "sys.argv[1] >= '2026-11-29'" in r     # la guarda de dias ciegos se conserva
# ---- sello y lanzador (rutas de bloqueo; no simulan)
import subprocess, os
def test_sello_pw_ciclo(tmp_path, monkeypatch):
    import f7_pw_sello as S
    monkeypatch.setattr(S, 'SELLO', str(tmp_path / 's.json'))
    assert not S.verifica()[0]                                                      # sin sello => no verifica (fail-closed)
    import f7_g1_sello as G
    if not G.verifica()[0]: pytest.skip('sello G-1 base no verifica ahora')
    d = S.sella(); assert set(d['nuevos']) == set(S.NUEVOS) and S.verifica()[0]
    with pytest.raises(SystemExit): S.sella()                                       # no sobrescribe
    monkeypatch.setattr(S, 'NUEVOS', S.NUEVOS); (tmp_path / 's.json').write_text((tmp_path / 's.json').read_text().replace('"nuevos"', '"nuevos" '));  assert not S.verifica()[0]   # json alterado => sidecar no cuadra
def cp_falla(tmp_path):
    f = tmp_path / 'cp_falla.sh'; f.write_text(f'#!/bin/bash\ntouch {tmp_path}/CP_LLAMADO\nexit 99\n'); f.chmod(0o755); return str(f)
def lanza(tmp_path, *a, **env):
    """aislamiento total: stub de cron_pesado que falla si se llama, motor/sello/salida/ciega en tmp_path; el helper comprueba que el stub NO se llamo."""
    (tmp_path / 'pwz').mkdir(exist_ok=True)
    e = dict(os.environ, F7_CERT_TEST='1', F7_CP=cp_falla(tmp_path), F7_F4_ROOT=str(tmp_path / 'f4'), F7_PW_Z=str(tmp_path / 'pwz') + '/', F7_CERT_OUT=str(tmp_path / 'o'), F7_CIEGA_OUT=str(tmp_path / 'ciega0'),
             F7_FINBC=str(tmp_path / 'noexiste'), F7_BC_PID=str(tmp_path / 'bcpid0'), F7_BC_PGREP='[n]o_existe_este_orq_xyz'); e.update(env)
    r = subprocess.run(['bash', str(AQUI / 'lanza_cert_pegado.sh'), *a], capture_output=True, text=True, env=e, timeout=60)
    assert not (tmp_path / 'CP_LLAMADO').exists(), 'el stub de cron_pesado fue llamado: un test de lanzador debe pararse antes'; return r
def test_lanzador_rechaza_dia_regla_y_espera_finbc(tmp_path):
    assert lanza(tmp_path, '2026-12-01', 'R-T1').returncode == 4 and lanza(tmp_path, '2026-11-16', 'R-X').returncode == 2
    r = lanza(tmp_path, '2026-11-16', 'R-T1', '2020-01-01T00:00:00Z'); assert r.returncode == 5                      # sin FIN_BC y plazo vencido => PARTIAL, NO simula
    m = json.load(open(tmp_path / 'o/run_manifest_R-T1_2026-11-16.json')); assert m['estado'] == 'PARTIAL'
    assert not (tmp_path / 'o/labels_R-T1_2026-11-16.json').exists()
def test_cert_espera_bc_parado_y_ciega_no_corriendo(tmp_path):
    import time
    (tmp_path / 'FIN_BC').write_text(''); (tmp_path / 'bcpid').write_text('999999'); co = tmp_path / 'ciega'; co.mkdir(); (co / 'lanza.lock').write_text('')
    base = dict(F7_FINBC=str(tmp_path / 'FIN_BC'), F7_BC_PID=str(tmp_path / 'bcpid'), F7_CIEGA_OUT=str(co), F7_BC_PGREP='[n]o_existe_este_orq_xyz')
    h = subprocess.Popen(['flock', '-n', str(co / 'lanza.lock'), 'sleep', '20'], start_new_session=True); time.sleep(0.5)
    try:
        r = lanza(tmp_path, '2026-11-16', 'R-T1', '2020-01-01T00:00:00Z', **base); assert r.returncode == 5 and 'ciega' in open(tmp_path / 'o/lanza_R-T1_2026-11-16.log').read()      # ciega corriendo => no arranca
    finally: os.killpg(h.pid, 9); h.wait()
    f = tmp_path / 'lanza_total_v2_fake.sh'; f.write_text('#!/bin/bash\nsleep 20\n'); p = subprocess.Popen(['bash', str(f)]); (tmp_path / 'bcpid').write_text(str(p.pid))
    try: assert lanza(tmp_path, '2026-11-16', 'R-T1', '2020-01-01T00:00:00Z', **base).returncode == 5                                                            # B/C vivo (bc_vivo compartido) => no arranca
    finally: p.kill(); p.wait()
    (tmp_path / 'bcpid').write_text('999999'); r = lanza(tmp_path, '2026-11-16', 'R-T1', '2020-01-01T00:00:00Z', **base); assert r.returncode == 3      # libres: pasa la espera y se para en SELLO_PW (F7_PW_Z de tmp, sin sello); el helper garantiza que cron_pesado no se llamo
def test_cert_overrides_sin_flag_y_modo_test_sin_aislamiento_rc3(tmp_path):
    assert lanza(tmp_path, '2026-11-16', 'R-T1', F7_CERT_TEST='').returncode == 3                                   # overrides de prueba sin F7_CERT_TEST=1
    e = {k: v for k, v in os.environ.items() if not k.startswith('F7_')}; e['F7_CERT_TEST'] = '1'; e['F7_CERT_OUT'] = str(tmp_path / 'o')
    r = subprocess.run(['bash', str(AQUI / 'lanza_cert_pegado.sh'), '2026-11-16', 'R-T1'], capture_output=True, text=True, env=e, timeout=30); assert r.returncode == 3 and 'exige' in r.stderr   # modo test sin F7_CP/F7_F4_ROOT/F7_PW_Z/F7_CIEGA_OUT
