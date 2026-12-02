#!/usr/bin/env python3
"""test_f7_porm.py (engineer 2-Dic noche) -- tests de la variante POR MONEDA en el simulador (f7_porm.py, f7_frec_k6r_v5.py, f7_runner_v5.py, f7_bc.conjunta).
 (c) unitarios del enrutado: config (esquema bk_f7_config), traduccion a env, router por moneda (despacho, moneda ausente, sin contaminacion), W por moneda, banda por moneda, ancla del parche.
 (b) PARIDAD ejecutor<->sim por moneda sobre ticks GRABADOS (fixture del ejecutor, ETH/SOL/XRP, 25 min): el despachador REAL del ejecutor (bk_por_moneda.PoliticaPorMoneda con la config mixta) y el router del SIMULADOR (v5) toman las
     mismas decisiones (no_armar / cancela / quien) para cada moneda con SU variante, intercaladas en el mismo flujo; y router uniforme == hook v4 (identidad del mecanismo).
 (a) identidad y (b-real) sobre 1 dia: pruebas de integracion con salidas del motor en disco (skipif si faltan): ver f7_porm_cmp.py y ENGINEER_POR_MONEDA_2dic.md.
Uso: ulimit -v 2000000; /root/polymarket-research/.venv/bin/python -m pytest -q test_f7_porm.py   (0 red, 0 ordenes)"""
import copy
import json
import sys
from pathlib import Path

import numpy as np
import pytest

AQUI = Path(__file__).resolve().parent
DEVBK = '/root/polymarket-research-dev-bk-f4'
BKE = DEVBK + '/experimentos/5m_barato/b_k_ejecutor'
for p in (str(AQUI), BKE, DEVBK):
    if p not in sys.path:
        sys.path.insert(0, p)
import f7_porm as P                     # noqa: E402
import bk_f7_config as C                # noqa: E402
import bk_frecuencia_motor as FM        # noqa: E402

OVERRIDE = {"sol": {"variante": {"k_sem": "K6R", "calma": "off"}, "pcp": {"g250": False, "hold_ms": 0}, "rearme": {"w": "congelado"}, "k_deep": 2},
            "xrp": {"pcp": {"hold_ms": 250}, "k_deep": 2, "variante": {"banda": "G0"}}}       # ETH = BASE; SOL distinta de todo; XRP: otro HOLD + banda G0
ENV_OK = {"REARM_MODE": "ack", "F4_MODE": "pcp", "F4_UP": "vigente_sup"}


def escribe(tmp, d, nombre="cfg.json"):
    f = tmp / nombre
    f.write_text(json.dumps(d))
    return str(f)


def pm_de(tmp, por=None, extra=None, env=None):
    d = {"por_moneda": por or {}}
    d.update(extra or {})
    e = dict(ENV_OK, **(env or {}))
    e[P.ENV_CFG] = escribe(tmp, d)
    return P.desde_env(e)


# ------------------------------------------------------------------ (c) unitarios
def test_sin_variable_es_ruta_v4():
    assert P.desde_env({}) is None and P.desde_env({P.ENV_CFG: "  "}) is None


def test_config_base_y_mixta(tmp_path):
    a = pm_de(tmp_path)
    assert len(a.grupos) == 1 and a.coins == ("eth", "sol", "xrp") and set(a.bandas.values()) == {"vigente"} and a.kd == {}
    b = pm_de(tmp_path, OVERRIDE)
    assert len(b.grupos) == 3 and b.kd == {"sol": 2, "xrp": 2} and b.bandas == dict(eth="vigente", sol="vigente", xrp="G0")
    assert (b.ef["eth"]["k_sem"], b.ef["eth"]["g250"], b.ef["eth"]["hold_ms"]) == ("K6R30", True, 1000)
    assert b.ef == C.efectiva(C.valida({"por_moneda": OVERRIDE}))                          # MISMA fuente que el ejecutor
    assert b.nombre.startswith("KX_PORMONEDA_") and b.sha == pm_de(tmp_path, OVERRIDE).sha


def test_w_por_moneda_usa_la_funcion_del_ejecutor(tmp_path):
    b = pm_de(tmp_path, OVERRIDE)
    assert (b.w_ms("eth"), b.w_ms("sol"), b.w_ms("xrp")) == (0, 25, 0)


@pytest.mark.parametrize("env_extra", [{"F7_KSEM": "K6R"}, {"K6R_F": "F1"}, {"K6R_BANDA": "G0"}, {"K6R_KDEEP": "eth=2"}, {"F4_G250": "1"}, {"F4_HOLD": "250"}, {"F4_PL2_SHIFT_S": "60"}, {"F7_DEEP": "250"}, {"FREC_BANDA": "0.1,0.2"}, {"F7_CALMA": "off"}])
def test_conflicto_de_fuentes_fail_closed(tmp_path, env_extra):
    with pytest.raises(P.PMError):
        pm_de(tmp_path, {}, env=env_extra)


def test_exige_ack_y_config_valida_y_fichero(tmp_path):
    with pytest.raises(P.PMError):
        P.desde_env({P.ENV_CFG: escribe(tmp_path, {}), "REARM_MODE": "asentar"})
    for malo in ({"por_moneda": {"btc": {}}}, {"por_moneda": {"eth": {"variante": {"k_sem": "K6"}}}}, {"por_moneda": {"sol": {"pcp": {"g250": False}}}}, {"clave_rara": 1}, {"por_moneda": {"eth": {"pieza_m30": {"activo": True}}}}):
        with pytest.raises(P.PMError):
            P.desde_env(dict(ENV_OK, **{P.ENV_CFG: escribe(tmp_path, malo, "m.json")}))
    with pytest.raises(P.PMError):
        P.desde_env(dict(ENV_OK, **{P.ENV_CFG: str(tmp_path / "no_existe.json")}))
    (tmp_path / "x.json").write_text("{no json")
    with pytest.raises(P.PMError):
        P.desde_env(dict(ENV_OK, **{P.ENV_CFG: str(tmp_path / "x.json")}))


def test_traduce_a_env_uniforme_y_mixta(tmp_path):
    u = P.traduce_a_env(pm_de(tmp_path))
    assert u == {"F7_KSEM": "K6R30", "F4_MODE": "pcp", "F4_G250": "1", "F4_HOLD": "1000", "FREC_W": "0"}
    v = P.traduce_a_env(pm_de(tmp_path, {"sol": {"variante": {"calma": "off", "banda": "G0", "f": "F1"}, "pcp": {"g250": False, "hold_ms": 0}, "rearme": {"w": "congelado"}}, "xrp": {"variante": {"calma": "off", "banda": "G0", "f": "F1"}, "pcp": {"g250": False, "hold_ms": 0}, "rearme": {"w": "congelado"}}, }, extra={"monedas": ["sol", "xrp"]}))
    assert v == {"F7_KSEM": "K6R30", "F4_MODE": "pcp", "F7_CALMA": "off", "K6R_F": "F1", "K6R_BANDA": "G0", "FREC_W": "25"}
    assert P.traduce_a_env(pm_de(tmp_path, OVERRIDE)) is None


class Sub:
    """sub-hook de juguete: registra a quien llaman."""
    def __init__(self, n):
        self.n, self.llamadas, self.quien, self.tau = n, [], {(n, 0): n}, {(n, 1): 1}

    def __getattr__(self, nom):
        if nom.startswith("_"):
            raise AttributeError(nom)
        def f(*a, **k):
            self.llamadas.append((nom,) + tuple(getattr(x, "mid", x) for x in a))
            return (self.n, nom)
        return f


class M:
    def __init__(self, mid, coin):
        self.mid, self.coin = mid, coin


def test_router_despacha_por_moneda_y_no_contamina():
    e, s, x = Sub("e"), Sub("s"), Sub("x")
    r = P.HookPorMoneda({"eth": e, "sol": s, "xrp": x}, [e, s, x])
    for coin, sub in (("eth", e), ("SOL", s), ("xrp", x)):
        m = M("m_" + coin, coin)
        assert r.extra_events(m, 5) == (sub.n, "extra_events") and r.no_armar(m, 0, 1, 0.1) == (sub.n, "no_armar") and r.cancela(m, {}, 1) == (sub.n, "cancela")
        assert r.t_end(m, {}, 1) == (sub.n, "t_end") and r.registra(m, {}, 1) == (sub.n, "registra") and r.k6_cierra(m, {}, 1) == (sub.n, "k6_cierra") and r.f5_primera(m, 0, 1) == (sub.n, "f5_primera")
        assert r.key(m, {}) == (sub.n, "key")
    assert {c: [l[0] for l in sub.llamadas] for c, sub in (("e", e), ("s", s), ("x", x))} == {k: ["extra_events", "no_armar", "cancela", "t_end", "registra", "k6_cierra", "f5_primera", "key"] for k in "esx"}
    assert all(all(str(l[1]).lower().endswith(n) for l in sub.llamadas) for n, sub in (("eth", e), ("sol", s), ("xrp", x)))      # cada sub-hook solo vio mercados de SU moneda
    assert r.quien == {("e", 0): "e", ("s", 0): "s", ("x", 0): "x"} and r.tau == {("e", 1): 1, ("s", 1): 1, ("x", 1): 1}
    with pytest.raises(NotImplementedError):
        r.comps


def test_router_moneda_sin_variante_fail_closed():
    r = P.HookPorMoneda({"eth": Sub("e")}, [])
    for f in (lambda m: r.no_armar(m, 0, 1, 0.1), lambda m: r.cancela(m, {}, 1), lambda m: r.extra_events(m, 1), lambda m: r.k6_cierra(m, {}, 1), lambda m: r.t_end(m, {}, 1)):
        with pytest.raises(KeyError):
            f(M("m", "btc"))


def test_w_por_moneda_en_el_hook_frec(tmp_path):
    pm = pm_de(tmp_path, OVERRIDE)
    f = P.frec_por_moneda(FM, FM.FlagsFrec(rearm="ack", tvis_floor_ms=0, w_ms=0, hyst_up=2, hyst_down=1), pm, 7, "2026-11-16")
    class MM:
        def __init__(self, coin): self.mid, self.coin = "mid_igual", coin
    R = {}
    for coin in ("eth", "sol", "xrp"):
        o = dict(n_ord=0, k=0)
        f.ctx(MM(coin), o, 1_000_000, "regla", 0, 1700)                                   # lc=0: el suelo no muerde; misma clave de muestreo => misma confirmacion
        R[coin] = f.R(MM(coin), o)
        assert f.f is f.f0                                                              # restaurado
    assert R["sol"] - R["eth"] == 25 and R["xrp"] == R["eth"]                          # W: eth 0, sol 25 (congelado), xrp 0
    with pytest.raises(KeyError):
        f.ctx(MM("btc"), dict(n_ord=1, k=0), 1_000_000, "regla", 0, 1700)
    assert f.hy(0.20, 0.15) and not f.hy(0.16, 0.15) and f.hy(0.12, 0.15)             # histeresis 2/1 comun (no por moneda)


def test_banda_por_moneda_y_ancla():
    ns = {"objetivo_h35": lambda b, a, kx: round(b + 0.05 * kx, 2)}
    OBJ = P.obj_fn(ns, {"eth": "vigente", "sol": "G0", "xrp": "L030"}, {"vigente": None, "L030": (0.0, 0.30), "G0": (0.10, 0.19)})
    class MK:
        def __init__(self, coin, kx): self.coin, self.kx = coin, kx
    assert OBJ(MK("eth", 2), 0.20, 0.3) == 0.30 and OBJ(MK("sol", 2), 0.20, 0.3) is None and OBJ(MK("sol", 1), 0.10, 0.3) == 0.15
    assert OBJ(MK("xrp", 2), 0.30, 0.4) is None and OBJ(MK("xrp", 1), 0.20, 0.4) == 0.25 and OBJ(MK("btc", 2), 0.2, 0.3) == 0.30      # moneda no listada = vigente
    assert P.parchea_obj("x = objetivo_h35(b, a, m.kx) if v else None") == "x = OBJ(m, b, a) if v else None"
    for mal in ("sin ancla", "objetivo_h35(b, a, m.kx); objetivo_h35(b, a, m.kx)"):
        with pytest.raises(P.PMError):
            P.parchea_obj(mal)


def test_b_policy_sim_tiene_el_ancla_obj_exactamente_una_vez():
    f = Path("/root/polymarket-research/misiones/5m_barato/alpha_miner_B_F5_15nov/f5_v4_17nov/b_real_sim/b_policy_sim.py")
    if not f.exists():
        pytest.skip("b_policy_sim.py ausente")
    assert f.read_text().count(P.ANCLA_OBJ) == 1


# ------------------------------------------------------------------ (b) paridad ejecutor <-> simulador por moneda (ticks grabados)
FIX = Path(BKE) / "fixtures" / "ticks_eth_sol_xrp_2026-11-26_25min.npz"


@pytest.fixture
def mundo(tmp_path):
    import test_experimento_maker_bk as TB
    import experimento_maker_bk as B
    import experimento_maker_bk_f4 as F4
    import bk_por_moneda as BPM
    import bk_ejecutor_piezas as PZ
    import experimento_maker_h47 as H
    import bk_f4_pcp_up_vigente as PV
    import k6r_sim as KS
    import bk_k6r as BKR
    K5, VB, CG = B.importa_rf5()
    pk, eb, pz, pcp, kd = B.PoliticaK, B.ExpBK, dict(PZ.PIEZAS_CFG), dict(F4.PCP_CFG), dict(H.K_POR_MONEDA)
    ch0 = K5.construye_hook
    yield dict(TB=TB, B=B, F4=F4, BPM=BPM, PV=PV, KS=KS, BKR=BKR, K5=K5, VB=VB, tmp=tmp_path)
    K5.construye_hook = ch0
    B.PoliticaK, B.ExpBK = pk, eb
    PZ.PIEZAS_CFG.clear(); PZ.PIEZAS_CFG.update(pz)
    F4.PCP_CFG.clear(); F4.PCP_CFG.update(pcp)
    H.K_POR_MONEDA.clear(); H.K_POR_MONEDA.update(kd)


def router_sim(w, pm, bsrc):
    """El router del SIMULADOR construido EXACTAMENTE como f7_frec_k6r_v5 (instala_pcp_por_variante + construye_router)."""
    K5, KS, BKR, PV, TB = w["K5"], w["KS"], w["BKR"], w["PV"], w["TB"]
    CFGS = {cl: BKR.ConfigK6R(cl[0], cl[1] == "on", cl[2], "vigente") for cl in pm.grupos}
    for c in CFGS.values():
        K5.POLITICAS_K6[c.nombre_politica] = c.fila_tabla()
    ct = P.instala_pcp_por_variante(K5, PV, dict(F4_MODE="pcp", F4_UP="vigente_sup", F4_SEED="F4-v1"), list(pm.grupos))
    a = ("x", K5.POLITICAS_K6, lambda k: TB.SerieStub(), bsrc, K5.lee_cortes(), 1.0, lambda: {})
    r, subs = P.construye_router(K5, KS, BKR, pm, {cl: (ct[cl], CFGS[cl], CFGS[cl].nombre_politica) for cl in pm.grupos}, a, {})
    return r, subs


@pytest.mark.skipif(not FIX.exists(), reason="fixture de ticks grabados ausente")
def test_paridad_ejecutor_sim_por_moneda_mixta_intercalada(mundo):
    w = mundo
    TB, B, F4, BPM, VB = w["TB"], w["B"], w["F4"], w["BPM"], w["VB"]
    cfg = C.valida({"por_moneda": OVERRIDE})
    pm = P.PorMoneda(cfg, "t", "t", C.efectiva(cfg))
    # ejecutor REAL: despachador por moneda (config mixta)
    plan = BPM.plan(pm.ef)
    f = BPM.fabrica(plan["grupos"], B.PoliticaK, F4.kf4_de, F4.PCP_CFG)
    pol = f("KX", lambda k: TB.SerieStub(), coins=("eth", "sol", "xrp"), t_proc=1.0)
    for s in pol.subs:
        s.feed_ok = lambda *a, **k: True
    z = np.load(FIX)
    bsrc = {c: VB.ordena_rx(z[f"{c}_t"], z[f"{c}_p"]) for c in ("eth", "sol", "xrp")}
    rt, _ = router_sim(w, pm, bsrc)
    # un unico flujo: ticks de las 3 monedas por tiempo + consultas intercaladas
    ev = sorted([(int(t), c, i, float(p)) for c in ("eth", "sol", "xrp") for i, (t, p) in enumerate(zip(z[f"{c}_t"], z[f"{c}_p"]))])
    qs_by = {c: sorted(np.random.default_rng(3 + j).integers(int(z[f"{c}_t"][0]) + 500, int(z[f"{c}_t"][-1]), 400).tolist()) for j, c in enumerate(("eth", "sol", "xrp"))}
    consultas = sorted([(q, c) for c, qs in qs_by.items() for q in qs])
    ptr = 0
    rng = np.random.default_rng(11)
    cont = {c: dict(no_armar=0, cancela=0, quien=0) for c in ("eth", "sol", "xrp")}
    for i, (q, c) in enumerate(consultas):
        while ptr < len(ev) and ev[ptr][0] <= q:
            pol.tick(ev[ptr][1], ev[ptr][0], ev[ptr][3]); ptr += 1                 # el feed entra por el despachador del ejecutor; el router del sim lee las series completas (J precomputado, causal por construccion)
        m = TB.MStub(f"m{i}", coin=c)
        k = int(rng.integers(0, 2))
        a, b = pol.no_armar(m, k, q + 300, 0.1), rt.no_armar(m, k, q + 300, 0.1)
        assert a == b, f"{c} no_armar {i}"
        cont[c]["no_armar"] += int(a)
        o = dict(k=k, t_arr=q - int(rng.integers(0, 4000)), n_ord=i)
        r1, r2 = pol.cancela(m, dict(o), q), rt.cancela(m, dict(o), q)
        assert r1 == r2, f"{c} cancela {i}"
        if r1:
            cont[c]["cancela"] += 1
            assert pol.quien(m, o) == rt.quien[rt.key(m, o)], f"{c} quien {i}"
            cont[c]["quien"] += 1
    for c in cont:
        assert cont[c]["cancela"] > 0 and cont[c]["no_armar"] > 0, (c, cont[c])      # no es una comparacion vacia
    # la variante de cada moneda llego al sub-hook correcto: SOL sin Calma ni G250, ETH/XRP con G250; HOLD 1000 vs 250
    sh = {c: rt.por[c] for c in ("eth", "sol", "xrp")}
    assert sh["sol"]._hk.g250 is None and sh["sol"]._hk.calma is None and sh["eth"]._hk.g250 is not None and sh["xrp"]._hk.g250 is not None and sh["eth"]._hk.calma is not None
    assert sh["eth"]._hk.cfg.hold == 1000 and sh["xrp"]._hk.cfg.hold == 250 and sh["eth"].cfg.tau_ms == 30000 and sh["sol"].cfg.tau_ms == 0
    assert sh["eth"] is not sh["xrp"] and sh["sol"] is not sh["eth"]


@pytest.mark.skipif(not FIX.exists(), reason="fixture de ticks grabados ausente")
def test_router_uniforme_identico_al_hook_v4(mundo):
    """Mecanismo: con UNA variante para las 3 monedas, el router (1 sub-hook) decide EXACTAMENTE como el hook v4 (PV.instala global + HookK6R)."""
    w = mundo
    TB, VB, K5, PV, KS, BKR = w["TB"], w["VB"], w["K5"], w["PV"], w["KS"], w["BKR"]
    cfg = C.valida({})
    pm = P.PorMoneda(cfg, "t", "t", C.efectiva(cfg))
    z = np.load(FIX)
    bsrc = {c: VB.ordena_rx(z[f"{c}_t"], z[f"{c}_p"]) for c in ("eth", "sol", "xrp")}
    rt, subs = router_sim(w, pm, bsrc)
    assert len(subs) == 1
    env = dict(F4_MODE="pcp", F4_UP="vigente_sup", F4_SEED="F4-v1", F4_G250="1", F4_HOLD="1000")
    limpio = K5.construye_hook
    try:
        PV.instala(K5, PV.CfgV(env))
        k6r = BKR.ConfigK6R("K6R30", True, "ninguno", "vigente"); K5.POLITICAS_K6[k6r.nombre_politica] = k6r.fila_tabla()
        h4 = KS.HookK6R(K5.construye_hook(k6r.nombre_politica, K5.POLITICAS_K6, lambda k: TB.SerieStub(), bsrc, K5.lee_cortes(), 1.0, lambda: {}), k6r)
    finally:
        K5.construye_hook = limpio
    rng = np.random.default_rng(5)
    n = 0
    for i in range(900):
        c = ("eth", "sol", "xrp")[i % 3]
        q = int(rng.integers(int(z[f"{c}_t"][0]) + 500, int(z[f"{c}_t"][-1])))
        m = TB.MStub(f"u{i}", coin=c); k = int(rng.integers(0, 2))
        assert rt.no_armar(m, k, q + 300, 0.1) == h4.no_armar(m, k, q + 300, 0.1)
        o = dict(k=k, t_arr=q - int(rng.integers(0, 4000)), n_ord=i)
        r1, r2 = rt.cancela(m, dict(o), q), h4.cancela(m, dict(o), q)
        assert r1 == r2
        if r1:
            n += 1
            assert rt.quien[rt.key(m, o)] == h4.quien[h4.key(m, o)] and rt.tau[rt.key(m, o)] == h4.tau[h4.key(m, o)]
            assert rt.t_end(m, o, q) == h4.t_end(m, o, q)
    assert n > 20 and rt.k6_cierra(TB.MStub("z", "eth"), dict(k=0), 123) is False and h4.k6_cierra(TB.MStub("z", "eth"), dict(k=0), 123) is False


# ------------------------------------------------------------------ f7_bc.conjunta (enganche)
def test_conjunta_config_y_gate_de_paridad():
    import f7_bc as BC
    fin = {"eth": dict(celda="W1_K6R30_on_G250h1000_W0"), "sol": dict(celda="W1_K6R_on_sinG_W0"), "xrp": None}
    cfg_de = {}
    r = BC.conjunta(fin, cfg_de, paridad_ok=False)
    assert r["estado"] == "SIMULABLE" and r["cartera_aditiva_no_validada"] is True and any("F7_CFG_POR_MONEDA=" in l for l in r["lineas"]) and "F7_COINS=eth,sol" in r["lineas"][0]
    assert r["config"]["por_moneda"]["sol"]["variante"]["k_sem"] == "K6R" and r["config"]["por_moneda"]["sol"]["pcp"] == {"g250": False, "hold_ms": 0}
    c = C.valida(r["config"])
    ef = C.efectiva(c)
    assert ef["eth"]["k_sem"] == "K6R30" and ef["eth"]["g250"] and ef["sol"]["k_sem"] == "K6R" and not ef["sol"]["g250"]
    r2 = BC.conjunta(fin, cfg_de, paridad_ok=True)
    assert r2["cartera_aditiva_no_validada"] is False
