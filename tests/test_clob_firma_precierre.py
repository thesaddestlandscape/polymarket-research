"""Tests de clob_firma en el ejecutor de PRECIERRE (2-Dic, Protocol V2 fase 1). Sin red, sin .env, sin ordenes reales.
Ejecutar con el python del venv de produccion (SDK 1.0.1 en el venv; el 1.2.2 vendorizado se carga en SUBPROCESOS):
  /root/polymarket-research/.venv/bin/python -m pytest tests/test_clob_firma_precierre.py -q -p no:cacheprovider"""
import json
import types
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

import pytest

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))
import clob_firma  # noqa: E402
import mercado_version as MV  # noqa: E402

PY = sys.executable
VEC = str(RAIZ / "tests" / "clob_firma_vector.py")
TOK_UP = "71321045679252212594626385532706912750332728571942532289631379312455583992563"
TOK_DOWN = "52114319501245915516055106046884209969926127482827954674443846427813813222426"
COND = "0x" + "ab" * 32
CM = {"c": COND, "v": "v2", "t": [{"t": TOK_UP}, {"t": TOK_DOWN}]}
# Hash EIP-712 (sin firma) fijado con el SDK 1.2.2 vendorizado, caso fijo de clob_firma_vector.py
HASH_V2_LIMIT = "0x9ff92ea7ccf81758afcc3e969905435fdb97a0ceb237d84472faf74b52abc6d8"
HASH_V2_MARKET = "0xb383dee84666e8606f12ee7f315b3d87ecd164ee7ab8bc7110347aacddf21c0f"
HASH_V1_LIMIT = "0x4d5ed8bf7ae2a07f42c9f04d64513eb1e00cfe3aa7b67b7dc35bf32378ed44a5"
HASH_V1_MARKET = "0x3ca84bf7c5e61a1fc1ca9257bb1cd94367ba4696ca6e49a3c2870bdba8bbee26"
FAKE_TG = ("import sys, types\nTG = []\nm = types.ModuleType('shadow_digest'); m.enviar_telegram = lambda t, *a, **k: TG.append(t) or True\n"
           "sys.modules['shadow_digest'] = m\n")


def _vec(*a):
    r = subprocess.run([PY, VEC, *a], cwd=str(RAIZ), capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr[-2000:]
    return json.loads(r.stdout.strip().splitlines()[-1])


def _py(code):
    return subprocess.run([PY, "-c", code], cwd=str(RAIZ), capture_output=True, text=True, timeout=120)


def _g(version="v2", neg=False):
    m = {"conditionId": COND, "clobTokenIds": json.dumps([TOK_UP, TOK_DOWN]), "negRisk": neg, "version": version,
         "endDate": "2099-01-01T00:00:00Z"}
    if version == "v2":
        m["positionIds"] = json.dumps([TOK_UP, TOK_DOWN])
    return [m]


@pytest.fixture(autouse=True)
def _limpia(monkeypatch, tmp_path):
    import types
    monkeypatch.setattr(clob_firma, "LATCH_AVISOS", tmp_path / "latch.json")
    tg = types.ModuleType("shadow_digest")                 # ningun test puede mandar un Telegram real
    tg.enviar_telegram = lambda t, *a, **k: True
    monkeypatch.setitem(sys.modules, "shadow_digest", tg)
    clob_firma._mem.clear()
    yield
    clob_firma.esperar_avisos()
    clob_firma._mem.clear()


# ------------------------------------------------------------------ firmas (subprocesos: un SDK por proceso)
@pytest.mark.parametrize("tipo,h", [("limit", HASH_V1_LIMIT), ("market", HASH_V1_MARKET)])
def test_v1_firma_identica_a_la_de_hoy_sdk101(tipo, h):
    hoy, nuevo = _vec("sdk101", "v1", tipo), _vec("clob_firma", "v1", tipo)
    assert nuevo["orden"] == hoy["orden"] and nuevo["hash"] == hoy["hash"] == h and nuevo["dominio"] == hoy["dominio"]


@pytest.mark.parametrize("extra", [["negrisk"], ["parche"]])
def test_v1_identica_con_negrisk_y_parche_de_redondeo(extra):
    hoy, nuevo = _vec("sdk101", "v1", "market", *extra), _vec("clob_firma", "v1", "market", *extra)
    assert nuevo["orden"] == hoy["orden"] and nuevo["hash"] == hoy["hash"]


@pytest.mark.parametrize("tipo,h", [("limit", HASH_V2_LIMIT), ("market", HASH_V2_MARKET)])
def test_v2_hash_coincide_con_sdk122_y_exchange_v3(tipo, h):
    ref, nuevo = _vec("sdk122", "v2", tipo), _vec("clob_firma", "v2", tipo)
    assert nuevo["orden"] == ref["orden"] and nuevo["hash"] == ref["hash"] == nuevo["hash_mv"] == h
    assert nuevo["dominio"]["verifyingContract"].lower() == MV.EXCHANGE_V3.lower() and nuevo["dominio"]["version"] == "3"


@pytest.mark.parametrize("ver,tipo", [("v1", "market"), ("v2", "market"), ("v2", "limit")])
def test_t45_firma_sin_red(ver, tipo):
    """Tras calentar, la red de clob_firma LANZA: la firma sale igual y sin ninguna llamada de red."""
    assert _vec("clob_firma", ver, tipo)["llamadas_red"] == 0


def test_t45_sin_calentar_veta_sin_red():
    r = _vec("clob_firma", "v2", "limit", "frio")
    assert r["veto"] == "version_no_en_cache" and r["llamadas_red"] == 0


def test_comprobar_firmada_rechaza_otro_exchange_o_dominio():
    r = _py("import clob_firma, mercado_version as MV\nclob_firma.instalar_sdk()\n"
            "from py_clob_client_v2.signer import Signer\nfrom py_clob_client_v2.order_utils.exchange_order_builder_v2 import ExchangeOrderBuilderV2\n"
            "from py_clob_client_v2.order_utils.model.order_data_v2 import SignedOrderV2\n"
            "s = Signer('0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcaff4ac2f30c4ab6a', 137)\n"
            "i2 = MV.InfoMercado('v2', '0x'+'ab'*32, ('1','2'), False, MV.EXCHANGE_V3, '3', True)\n"
            "i1 = MV.InfoMercado('v1', '0x'+'ab'*32, ('1','2'), False, MV.EXCHANGE_V2, '2', False)\n"
            "o = SignedOrderV2(salt=1, maker=s.address(), signer=s.address(), tokenId='1', makerAmount=1, takerAmount=2, side=0,\n"
            " signatureType=0, timestamp=1, metadata='0x'+'00'*32, builder='0x'+'00'*32, expiration=0)\n"
            "o.signature = ExchangeOrderBuilderV2(MV.EXCHANGE_V3, 137, s, domain_version='3').build_order_signature(MV.typed_data(o, i2))\n"
            "clob_firma.comprobar_firmada(s, o, i2, '1'); print('V2OK')\n"
            "try:\n clob_firma.comprobar_firmada(s, o, i1, '1'); print('MAL')\nexcept clob_firma.ErrVersion: print('RECHAZA')")
    assert "V2OK" in r.stdout and "RECHAZA" in r.stdout and "MAL" not in r.stdout, r.stdout + r.stderr[-2000:]


# ------------------------------------------------------------------ cache en memoria (preparar / adaptar / poda)
@dataclass
class _Args:
    token_id: Optional[str] = None
    position_id: Optional[str] = None


@dataclass
class _Opts:
    neg_risk: Optional[bool] = None
    version: Optional[int] = None


def _gamma(monkeypatch, resp, llamadas=None, dormir=0.0):
    def get(url, params, timeout=None):
        if llamadas is not None:
            llamadas.append(url)
        if dormir:
            time.sleep(dormir)
        if isinstance(resp, Exception):
            raise resp
        return resp
    monkeypatch.setattr(clob_firma, "_http_get", get)


class _Cli:
    """Cliente falso para preparar(): verificar_firma (contada) y get_clob_market_info."""
    def __init__(self, cm=CM, falla_cm=False, falla_firma=False):
        self.cm, self.falla_cm, self.falla_firma, self.firmas, self.cms = cm, falla_cm, falla_firma, [], []

    def verificar_firma(self, info, tok):
        if self.falla_firma:
            raise MV.ErrVersion("firma_no_corresponde")
        self.firmas.append((info.condition_id, info.version))

    def get_clob_market_info(self, cid):
        self.cms.append(cid)
        if self.falla_cm:
            raise TimeoutError("clob lento")
        return self.cm

    def cargar_market_info(self, cid, cm):
        self.cms.append(("cargado", cid))


def test_preparar_reutiliza_clob_markets_solo_pide_gamma_y_verifica_una_vez(monkeypatch):
    llam, cli = [], _Cli()
    _gamma(monkeypatch, _g("v2"), llam)
    assert clob_firma.preparar(TOK_UP, CM, cliente=cli).version == "v2" and len(llam) == 1 and llam[0].endswith("/markets")
    clob_firma.preparar(TOK_DOWN, CM, cliente=cli)                         # el otro token del mercado ya esta: sin red
    assert len(llam) == 1 and cli.firmas == [(COND, "v2")] and not cli.cms     # firma comprobada UNA vez por mercado
    a, o, info = clob_firma.adaptar(_Args(token_id=TOK_UP), None, _Opts)
    assert (a.token_id, a.position_id, o.version, o.neg_risk, info.exchange) == (None, TOK_UP, None, False, MV.EXCHANGE_V3)


@pytest.mark.parametrize("gamma,cli,motivo", [
    (_g("v2"), _Cli(cm=dict(CM, v="v1")), "clob_v"), (_g(None), _Cli(), "version"), (_g("v2", neg=True), _Cli(), "negRisk"),
    (ConnectionError("caida"), _Cli(), "gamma_fallo:ConnectionError"), ([], _Cli(), "0_mercados"),
    (_g("v2"), _Cli(cm=dict(CM, t=[{"t": "9"}, {"t": TOK_DOWN}])), "tokens"), (_g("v2"), _Cli(falla_firma=True), "firma_no_corresponde"),
    (_g("v2"), None, "sin_cliente")])
def test_preparar_fail_closed_con_causa_y_sin_negativos(monkeypatch, gamma, cli, motivo):
    _gamma(monkeypatch, gamma)
    with pytest.raises(MV.ErrVersion, match=motivo):
        clob_firma.preparar(TOK_UP, cli.cm if cli else CM, cliente=cli)
    assert not clob_firma._mem
    with pytest.raises(MV.ErrVersion, match="version_no_en_cache"):
        clob_firma.adaptar(_Args(token_id=TOK_UP), None, _Opts)
    _gamma(monkeypatch, _g("v2"))
    assert clob_firma.preparar(TOK_UP, CM, cliente=_Cli())                  # no se cacheo el fallo: se reintenta


def test_preparar_sin_cm_lo_pide_con_requests_acotado_y_su_fallo_tiene_causa(monkeypatch):
    vistos = []

    def get(url, params, timeout=None, falla=False):
        vistos.append((url.split("/")[3], timeout))
        if "clob-markets" in url:
            if falla:
                raise TimeoutError("clob lento")
            return CM
        return _g("v2")
    monkeypatch.setattr(clob_firma, "_http_get", lambda u, p, timeout=None: get(u, p, timeout, falla=True))
    with pytest.raises(MV.ErrVersion, match="clob_markets_fallo:TimeoutError"):
        clob_firma.preparar(TOK_UP, None, cliente=_Cli())
    monkeypatch.setattr(clob_firma, "_http_get", get)
    cli, vistos[:] = _Cli(falla_cm=True), []                     # el GET del SDK (httpx, 5 s) NO se usa
    assert clob_firma.preparar(TOK_UP, None, cliente=cli, limite=time.time() + 2.0)
    assert cli.cms == [("cargado", COND)] and [u for u, _ in vistos] == ["markets", "clob-markets"]
    assert all(0 < t <= 2.0 for _, t in vistos)                  # timeout explicito <= limite - ahora


def test_cargar_market_info_rellena_la_cache_del_sdk_sin_get():
    r = _py("import clob_firma\nclob_firma.instalar_sdk()\nfrom py_clob_client_v2.clob_types import ApiCreds\n"
            "c = clob_firma.crear_cliente('https://clob.polymarket.com', '0x' + 'ac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80',"
            " 137, ApiCreds('k', 's', 'p'), 0, None)\n"
            "c._get = lambda *a, **k: (_ for _ in ()).throw(RuntimeError('GET'))\n"
            "c.cargar_market_info('0xc', {'mts': 0.01, 'nr': False, 'fd': {'r': 0.07, 'e': 1}, 't': [{'t': '11'}, {'t': '12'}]})\n"
            "print('TICK', c.get_tick_size('12'), c.get_neg_risk('11'), c._ClobClient__fee_infos['11'].rate)")
    assert "TICK 0.01 False 0.07" in r.stdout, r.stdout + r.stderr[-2000:]


def test_preparar_respeta_el_limite(monkeypatch):
    vistos = []
    monkeypatch.setattr(clob_firma, "_http_get", lambda u, p, timeout=None: vistos.append(timeout) or _g("v2"))
    with pytest.raises(MV.ErrVersion, match="fuera_de_plazo"):
        clob_firma.preparar(TOK_UP, CM, cliente=_Cli(), limite=time.time() - 1)
    clob_firma.preparar(TOK_UP, CM, cliente=_Cli(), limite=time.time() + 1.0)
    assert 0 < vistos[-1] <= 1.0                                           # timeout = min(2,5, limite - ahora)
    clob_firma._mem.clear()
    monkeypatch.setattr(clob_firma, "_http_get", lambda u, p, timeout=None: (time.sleep(0.3), _g("v2"))[1])
    with pytest.raises(MV.ErrVersion, match="fuera_de_plazo_al_guardar"):
        clob_firma.preparar(TOK_UP, CM, cliente=_Cli(), limite=time.time() + 0.2)
    assert not clob_firma._mem


def test_poda_tokens_de_mercados_cerrados(monkeypatch):
    viejo = dict(_g("v2")[0], endDate="2026-01-01T00:00:00Z")
    _gamma(monkeypatch, [viejo])
    clob_firma.preparar(TOK_UP, CM, cliente=_Cli())
    assert clob_firma.en_cache(TOK_UP)
    otro = {"conditionId": "0x" + "cd" * 32, "clobTokenIds": json.dumps(["1", "2"]), "positionIds": json.dumps(["1", "2"]),
            "negRisk": False, "version": "v2", "endDate": "2099-01-01T00:00:00Z"}
    _gamma(monkeypatch, [otro])
    clob_firma.preparar("1", {"c": otro["conditionId"], "v": "v2", "t": [{"t": "1"}, {"t": "2"}]}, cliente=_Cli())
    assert clob_firma.en_cache(TOK_UP) is None and clob_firma.en_cache(TOK_DOWN) is None and clob_firma.en_cache("1")


def test_v1_fuerza_version_2_y_vetos_del_llamador(monkeypatch):
    _gamma(monkeypatch, _g("v1"))
    clob_firma.preparar(TOK_UP, dict(CM, v="v1"), cliente=_Cli())
    a, o, info = clob_firma.adaptar(_Args(token_id=TOK_DOWN), None, _Opts)
    assert (a.token_id, a.position_id, o.version, o.neg_risk, info.exchange) == (TOK_DOWN, None, 2, None, MV.EXCHANGE_V2)
    for args, opts in [(_Args(token_id=TOK_UP), _Opts(version=3)), (_Args(token_id=TOK_UP), _Opts(neg_risk=True)),
                       (_Args(position_id=TOK_UP), None), (_Args(), None)]:
        with pytest.raises(MV.ErrVersion):
            clob_firma.adaptar(args, opts, _Opts)


def test_ruta_caliente_no_repite_la_comprobacion_de_firma():
    """La comprobacion exchange/dominio se hace UNA vez en preparar (orden ficticia); la firma de T-45 no la repite."""
    r = _py("import sys\nsys.path.insert(0, 'tests')\nimport clob_firma_vector as V, clob_firma\nV._fijar_azar()\n"
            "clob_firma._http_get = lambda u, p, timeout=None: [V._gamma('v2')]\n"
            "cli = clob_firma.crear_cliente('https://clob.polymarket.com', V.KEY, 137, None, 3, V.FUNDER)\nV._stub(cli, False)\n"
            "n = [0]\nreal = clob_firma.comprobar_firmada\n"
            "def contar(*a):\n n[0] += 1\n return real(*a)\nclob_firma.comprobar_firmada = contar\n"
            "clob_firma.preparar(V.TOK_UP, {'c': V.COND, 'v': 'v2', 't': [{'t': V.TOK_UP}, {'t': V.TOK_DOWN}]}, cliente=cli)\n"
            "from py_clob_client_v2 import MarketOrderArgsV2\n"
            "for _ in range(5): cli.create_market_order(MarketOrderArgsV2(token_id=V.TOK_UP, amount=2.0, side='BUY', price=0.42))\n"
            "print('COMPROBACIONES', n[0])")
    assert r.stdout.strip().endswith("COMPROBACIONES 1"), r.stdout + r.stderr[-1500:]


# ------------------------------------------------------------------ SDK: reintento de instalacion y fail-loud
def test_reintento_de_instalacion_tras_fallo_de_arranque():
    r = _py(FAKE_TG + "import clob_firma, pathlib, tempfile\nclob_firma.LATCH_AVISOS = pathlib.Path(tempfile.mkdtemp()) / 'l.json'\n"
            "orig = clob_firma.RAIZ_SDK\nclob_firma.RAIZ_SDK = pathlib.Path('/no/existe')\n"
            "a = clob_firma.instalar_temprano(lambda m: None, 'precierre')\nclob_firma.esperar_avisos()\nprint('ARRANQUE', a, len(TG))\n"
            "clob_firma.RAIZ_SDK = orig\nclob_firma.instalar_sdk()\nimport py_clob_client_v2\n"
            "print('VENDOR', 'vendor_sdk122' in py_clob_client_v2.__file__)")
    assert "ARRANQUE False 1" in r.stdout and "VENDOR True" in r.stdout, r.stdout + r.stderr[-1500:]


def test_101_ya_cargado_es_errsdk_fail_loud_con_latch():
    r = _py(FAKE_TG + "import py_clob_client_v2, clob_firma, pathlib, tempfile\n"
            "clob_firma.LATCH_AVISOS = pathlib.Path(tempfile.mkdtemp()) / 'l.json'\n"
            "for _ in range(3):\n try:\n  clob_firma.instalar_sdk(); print('MAL')\n except clob_firma.ErrSDKOtroCargado as e:\n"
            "  clob_firma.avisar_estructural(e, 'precierre')\nclob_firma.esperar_avisos()\nprint('TG', len(TG))")
    assert "MAL" not in r.stdout and r.stdout.strip().endswith("TG 1"), r.stdout + r.stderr[-1500:]


def test_importar_precierre_no_carga_sdk_ni_toca_meta_path():
    r = _py("import sys\nantes = list(sys.meta_path)\nimport resolution_sniper_precierre_executor\n"
            "print('R', 'py_clob_client_v2' in sys.modules, antes == list(sys.meta_path))")
    assert r.stdout.strip().endswith("R False True"), r.stdout + r.stderr[-1500:]


def test_cliente_local_de_precierre_es_el_de_clob_firma_y_live_trade_intacto():
    r = _py("import os\nos.environ.update(POLY_PRIVATE_KEY='0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcaff4ac2f30c4ab6a',"
            " POLY_API_KEY='k', POLY_API_SECRET='s', POLY_API_PASSPHRASE='p', POLY_DEPOSIT_WALLET='0x'+'11'*20)\n"
            "import resolution_sniper_precierre_executor as P, sys\nc = P._crear_cliente_clob()\n"
            "print('R', type(c).__name__, 'vendor_sdk122' in sys.modules['py_clob_client_v2'].__file__)")
    assert r.stdout.strip().endswith("R ClienteFirmaPorMercado True"), r.stdout + r.stderr[-1500:]


# ------------------------------------------------------------------ precierre: 400 de firma, presupuesto y 2a pasada de calentamiento
class _Err400(Exception):
    status_code = 400


def test_400_de_firma_avisa_con_latch_y_repreparar_sin_invalidar(monkeypatch):
    import resolution_sniper_precierre_executor as P
    _gamma(monkeypatch, _g("v2"))
    clob_firma.preparar(TOK_UP, CM, cliente=_Cli())

    class Cli:
        def create_market_order(self, args):
            return "firmada"

        def post_order(self, signed, tipo):
            raise _Err400("PolyApiException[status_code=400, error_message={'error': 'invalid POLY_1271 signature'}]")
    pre = P._Precalculo("5min")
    pre.client, pre.ts_end = Cli(), int(time.time()) + 45
    enviados, avisos = [], []
    monkeypatch.setattr(pre._pool_calentar, "submit", lambda fn, *a: enviados.append((fn.__name__, a)))
    monkeypatch.setattr(clob_firma, "avisar", lambda causa, texto, enviar=None: avisos.append(causa) or True)
    monkeypatch.setattr(P, "DRY_RUN", False)
    monkeypatch.setattr(P, "_marcar_enviado_disco", lambda mid: None)
    monkeypatch.setattr(P.live_stake, "verificar_circuit_breaker", lambda: (False, ""))
    monkeypatch.setattr(P.lt, "enviar_telegram", lambda *a, **k: None)
    monkeypatch.setattr(P, "_log", lambda m: None)
    monkeypatch.setattr(clob_firma, "instalar_sdk", lambda: None)
    sys.modules.setdefault("py_clob_client_v2", __import__("py_clob_client_v2"))   # venv: solo para los nombres importados
    m = {"market_id": "m1", "question": "", "end_date": "", "condition_id": COND, "token_yes": TOK_UP, "token_no": TOK_DOWN}
    r = P._firmar_enviar_registrar(pre, m, "BTC", "BUY_YES", TOK_UP, 0.5, 1.0, P.STRATEGY, "", {}, time.time() + 30, 1.0)
    assert r["order_error"] and clob_firma.en_cache(TOK_UP) is None and clob_firma.en_cache(TOK_DOWN) is None   # expulsado
    assert avisos == ["precierre_firma_rechazada:5min:v2:POLY_1271"]                  # sin ids de mercado en la clave
    assert not enviados and TOK_UP in pre._rechazados                                  # sin re-preparacion
    assert pre._causas_version["BTC"] == "firma_rechazada:POLY_1271" and P._clase_causa("firma_rechazada:POLY_1271") == "firma_rechazada"
    clob_firma._mem.clear()
    _gamma(monkeypatch, _g("v2"))
    with pytest.raises(MV.ErrVersion, match="firma_rechazada:en_esta_ventana"):      # no se re-cachea en la ventana
        pre._preparar_version("BTC", m, CM, time.time() + 2, pre._causas_version, pre._rechazados)
    assert clob_firma.en_cache(TOK_UP) is None


def test_errsdk_antes_de_firmar_no_firma_y_avisa(monkeypatch):
    import resolution_sniper_precierre_executor as P
    av = []
    monkeypatch.setattr(clob_firma, "instalar_sdk", lambda: (_ for _ in ()).throw(clob_firma.ErrSDKOtroCargado("1.0.1")))
    monkeypatch.setattr(clob_firma, "avisar_estructural", lambda e, o, enviar=None: av.append(o) or True)
    pre = P._Precalculo("5min")
    r = P._firmar_enviar_registrar(pre, {"market_id": "m1"}, "BTC", "BUY_YES", TOK_UP, 0.5, 1.0, P.STRATEGY, "", {}, 0, 1.0)
    assert r["gate_confirmado"] is False and r["gate_motivo"].startswith("error_sdk_firma") and av == ["precierre"]


@pytest.fixture
def pre_falso(monkeypatch):
    import resolution_sniper_precierre_executor as P
    ts_end = int(time.time()) + 60
    mk = {a: {"id": f"m{a}", "question": "", "conditionId": "0x" + f"{i:02x}" * 32, "endDate": ""} for i, a in enumerate(P.ASSETS)}
    toks = {mk[a]["conditionId"]: (f"{i}1", f"{i}2") for i, a in enumerate(P.ASSETS)}
    monkeypatch.setattr(P._Precalculo, "_precalcular_guardas", lambda self: None)
    monkeypatch.setattr(P, "mercado_slot", lambda a, tag, ts: ("slug", mk[a]))
    tok_por_id = {mk[a]["id"]: toks[mk[a]["conditionId"]] for a in P.ASSETS}
    monkeypatch.setattr(P, "token_ids", lambda m: tok_por_id[m["id"]])
    monkeypatch.setattr(P._TAIL, "precio_en", lambda *a: 1.0)
    monkeypatch.setattr(P, "_media_tail", lambda *a: (1.0, 99))
    monkeypatch.setattr(P, "_hueco_max_tail", lambda *a: 0.0)
    monkeypatch.setattr(P, "_log", lambda m: None)
    monkeypatch.setattr(clob_firma, "instalar_sdk", lambda: None)

    class Cli:
        def get_clob_market_info(self, cid):
            return {"c": cid, "v": "v2", "t": [{"t": toks[cid][0]}, {"t": toks[cid][1]}]}

        def create_market_order(self, args):
            return None

        def verificar_firma(self, info, tok):
            return None

        def cargar_market_info(self, cid, cm):
            return None

    def gamma(url, params, timeout=None):
        if "clob-markets" in url:
            cid = url.rsplit("/", 1)[1]
            return {"c": cid, "v": "v2", "t": [{"t": toks[cid][0]}, {"t": toks[cid][1]}]}
        tok = params["clob_token_ids"]
        cid = next(c for c, t in toks.items() if tok in t)
        return [{"conditionId": cid, "clobTokenIds": json.dumps(list(toks[cid])), "positionIds": json.dumps(list(toks[cid])),
                 "negRisk": False, "version": "v2", "endDate": "2099-01-01T00:00:00Z"}]
    pre = P._Precalculo("5min")
    pre.client = Cli()
    return P, pre, ts_end, gamma


def test_calentamiento_cachea_todos_los_mercados(pre_falso, monkeypatch):
    P, pre, ts_end, gamma = pre_falso
    monkeypatch.setattr(clob_firma, "_http_get", gamma)
    pre.preparar(ts_end)
    assert all(clob_firma.en_cache(m["token_yes"]) and clob_firma.en_cache(m["token_no"]) for m in pre.mercados.values())


def test_calentamiento_respeta_el_presupuesto_con_gamma_lenta(pre_falso, monkeypatch):
    P, pre, ts_end, gamma = pre_falso
    ts_end = int(time.time()) - P.OFFSET_S + int(P.CALENTAR_MARGEN_FIN_S) + 3   # limite ~ +2-3 s: la 2a pasada no llega a guardar
    monkeypatch.setattr(clob_firma, "_http_get", lambda u, p, timeout=None: (time.sleep(P.CALENTAR_FIRMA_MAX_S + 1.5), gamma(u, p))[1])
    t0 = time.perf_counter()
    pre.preparar(ts_end)
    dt = time.perf_counter() - t0
    assert dt < P.CALENTAR_FIRMA_MAX_S + 0.5, dt                         # no espera a gamma mas alla del presupuesto
    assert not any(clob_firma.en_cache(m["token_yes"]) for m in pre.mercados.values())   # mercados NO calentados


def test_segunda_pasada_prepara_no_calentados_y_sin_condition_id(pre_falso, monkeypatch):
    P, pre, ts_end, gamma = pre_falso
    sin_cid = P.ASSETS[0]
    real_slot = P.mercado_slot
    monkeypatch.setattr(P, "mercado_slot", lambda a, tag, ts: (lambda r: (r[0], dict(r[1], conditionId="") if a == sin_cid else r[1]))(
        real_slot(a, tag, ts)))
    fallos = {"n": 0}

    def gamma_falla_una_vez(u, p, timeout=None):
        if p and p["clob_token_ids"] == "11" and fallos["n"] == 0:         # 2a moneda: falla la 1a vez (429)
            fallos["n"] += 1
            raise ConnectionError("429")
        return gamma(u, p)
    monkeypatch.setattr(clob_firma, "_http_get", gamma_falla_una_vez)
    pre.preparar(ts_end)
    t0 = time.time()
    while time.time() - t0 < 3 and not all(clob_firma.en_cache(m["token_yes"]) for m in pre.mercados.values()):
        time.sleep(0.05)
    assert all(clob_firma.en_cache(m["token_yes"]) for m in pre.mercados.values()), (pre._causas_version, {a: m.get("condition_id") for a, m in pre.mercados.items()})


def test_segunda_pasada_resuelve_con_2s_si_falla_el_clob_del_calentamiento(pre_falso, monkeypatch):
    P, pre, ts_end, gamma = pre_falso
    ts_end = int(time.time()) - P.OFFSET_S + int(P.CALENTAR_MARGEN_FIN_S) + 2   # limite ~ ahora + 2 s (< 5,5 s del SDK)
    monkeypatch.setattr(type(pre.client), "get_clob_market_info",
                        lambda self, cid: (_ for _ in ()).throw(OSError(11, "Resource temporarily unavailable")))
    monkeypatch.setattr(clob_firma, "_http_get", gamma)
    pre.preparar(ts_end)
    t0 = time.time()
    while time.time() - t0 < 2 and not all(clob_firma.en_cache(m["token_yes"]) for m in pre.mercados.values()):
        time.sleep(0.05)
    assert all(clob_firma.en_cache(m["token_yes"]) for m in pre.mercados.values()), (pre._causas_version, {a: m.get("condition_id") for a, m in pre.mercados.items()})


def test_calentar_colgado_que_falla_tarde_se_encola_y_resuelve(pre_falso, monkeypatch):
    P, pre, ts_end, gamma = pre_falso
    ts_end = int(time.time()) - P.OFFSET_S + int(P.CALENTAR_MARGEN_FIN_S) + 6   # limite ~ ahora + 6 s
    colgado = pre_falso[1].client.get_clob_market_info
    cid0 = None

    def get_cm(self, cid):
        if cid == cid0:
            time.sleep(3)                                              # colgado mas alla de la 1a pasada...
            raise OSError(11, "Resource temporarily unavailable")      # ...y falla tarde (httpx)
        return colgado(cid)
    monkeypatch.setattr(clob_firma, "_http_get", gamma)
    real_slot = P.mercado_slot
    cid0 = real_slot(P.ASSETS[0], None, 0)[1]["conditionId"]
    monkeypatch.setattr(type(pre.client), "get_clob_market_info", get_cm)
    pre.preparar(ts_end)
    m0 = pre.mercados[P.ASSETS[0]]
    assert clob_firma.en_cache(m0["token_yes"]) is None               # aun colgado al acabar preparar
    t0 = time.time()
    while time.time() - t0 < 5 and not clob_firma.en_cache(m0["token_yes"]):
        time.sleep(0.05)
    assert clob_firma.en_cache(m0["token_yes"])                        # 2a pasada encolada por la propia tarea


def _contar_clob_markets(gamma, cuenta):
    def get(u, p, timeout=None):
        if "clob-markets" in u:
            cuenta[u] = cuenta.get(u, 0) + 1
        return gamma(u, p)
    return get


def test_calentar_que_falla_justo_al_cerrar_la_1a_pasada_se_resuelve_sin_duplicados(pre_falso, monkeypatch):
    P, pre, ts_end, gamma = pre_falso
    ts_end = int(time.time()) - P.OFFSET_S + int(P.CALENTAR_MARGEN_FIN_S) + 5
    real = type(pre.client).get_clob_market_info
    cid0 = P.mercado_slot(P.ASSETS[0], None, 0)[1]["conditionId"]

    def get_cm(self, cid):
        if cid == cid0:
            time.sleep(P.CALENTAR_FIRMA_MAX_S)                         # falla justo cuando cierra la 1a pasada
            raise OSError(11, "Resource temporarily unavailable")
        return real(self, cid)
    cuenta = {}
    monkeypatch.setattr(clob_firma, "_http_get", _contar_clob_markets(gamma, cuenta))
    monkeypatch.setattr(type(pre.client), "get_clob_market_info", get_cm)
    pre.preparar(ts_end)
    tok0 = pre.mercados[P.ASSETS[0]]["token_yes"]
    t0 = time.time()
    while time.time() - t0 < 3 and not clob_firma.en_cache(tok0):
        time.sleep(0.05)
    time.sleep(0.3)
    assert clob_firma.en_cache(tok0) and list(cuenta.values()) == [1]   # resuelto, 1 sola 2a pasada


def test_clob_tarde_con_paso_de_version_fallido_se_reencola(pre_falso, monkeypatch):
    P, pre, ts_end, gamma = pre_falso
    ts_end = int(time.time()) - P.OFFSET_S + int(P.CALENTAR_MARGEN_FIN_S) + 5
    real = type(pre.client).get_clob_market_info
    cid0 = P.mercado_slot(P.ASSETS[0], None, 0)[1]["conditionId"]
    monkeypatch.setattr(type(pre.client), "get_clob_market_info",
                        lambda self, cid: (time.sleep(2.0) if cid == cid0 else None, real(self, cid))[1])   # CLOB tarde
    fallos = {"n": 0}

    def gamma_falla_una_vez(u, p, timeout=None):
        if p and p["clob_token_ids"] == "01" and fallos["n"] == 0:      # el paso de version falla la 1a vez
            fallos["n"] += 1
            raise ConnectionError("429")
        return gamma(u, p)
    monkeypatch.setattr(clob_firma, "_http_get", gamma_falla_una_vez)
    pre.preparar(ts_end)
    tok0 = pre.mercados[P.ASSETS[0]]["token_yes"]
    t0 = time.time()
    while time.time() - t0 < 3 and not clob_firma.en_cache(tok0):
        time.sleep(0.05)
    assert fallos["n"] == 1 and clob_firma.en_cache(tok0)


def test_reintentos_de_2a_pasada_escalonados_y_con_tope(pre_falso, monkeypatch):
    P, pre, ts_end, gamma = pre_falso
    horas = []

    def gamma_429_para_01(u, p, timeout=None):
        if p and p["clob_token_ids"] == "01":
            horas.append(time.time())
            raise ConnectionError("429")
        return gamma(u, p)
    monkeypatch.setattr(clob_firma, "_http_get", gamma_429_para_01)
    pre.preparar(ts_end)
    time.sleep(3 * P.VERSION_PASO_ESPERA_S * 2 + 0.5)
    assert len(horas) == 1 + P.VERSION_INTENTOS_TARDE                   # calentamiento + 3 intentos, sin bucle
    gaps = [b - a for a, b in zip(horas, horas[1:])]
    assert all(g >= k * P.VERSION_PASO_ESPERA_S - 0.05 for k, g in enumerate(gaps, 1)), gaps   # espera k*0,3 s
    assert pre._stats_tarde == {"intentos": 3, "recuperados": 0}


def test_causa_determinista_no_se_reintenta(pre_falso, monkeypatch):
    P, pre, ts_end, gamma = pre_falso
    llam = []

    def gamma_sin_enddate_para_01(u, p, timeout=None):
        r = gamma(u, p)
        if p and p["clob_token_ids"] == "01":
            llam.append(1)
            r = [dict(r[0], endDate=None)]
        return r
    monkeypatch.setattr(clob_firma, "_http_get", gamma_sin_enddate_para_01)
    pre.preparar(ts_end)
    time.sleep(1.0)
    assert llam == [1] and "gamma_sin_enddate" in pre._causas_version[P.ASSETS[0]] and pre._stats_tarde["intentos"] == 0


def test_tarea_de_2a_pasada_rezagada_usa_su_ventana(pre_falso, monkeypatch):
    P, pre, ts_end, gamma = pre_falso
    estado = {"falla": True}

    def gamma_429_luego_bien(u, p, timeout=None):
        if estado["falla"] and p and p["clob_token_ids"] == "01":
            raise ConnectionError("429")
        return gamma(u, p)
    monkeypatch.setattr(clob_firma, "_http_get", gamma_429_luego_bien)
    pre.preparar(ts_end)                                               # ventana 1: 1a moneda pendiente de 2a pasada
    mercados_v1, stats_v1, tok_eth = pre.mercados, pre._stats_tarde, pre.mercados[P.ASSETS[0]]["token_yes"]
    monkeypatch.setattr(P, "mercado_slot", lambda a, tag, ts: ("slug", None))
    pre.preparar(ts_end + 300)                                         # ventana 2: sin mercados (dict NUEVO)
    assert pre.mercados == {} and pre.mercados is not mercados_v1
    estado["falla"] = False
    t0 = time.time()
    while time.time() - t0 < 3 and not clob_firma.en_cache(tok_eth):
        time.sleep(0.05)
    time.sleep(0.1)
    assert clob_firma.en_cache(tok_eth) and stats_v1["recuperados"] == 1 and pre._stats_tarde["recuperados"] == 0


def test_clase_causa_y_http_get_con_timeout_por_fase(monkeypatch):
    import resolution_sniper_precierre_executor as P
    assert P._clase_causa("ErrVersion: gamma_fallo:HTTPError:429") == "gamma_fallo"
    assert P._clase_causa("OSError: [Errno 11] x") == "OSError" and P._clase_causa(None) == "desconocida"
    vistos = []

    class Ses:
        def get(self, url, params=None, timeout=None):
            vistos.append(timeout)
            return types.SimpleNamespace(raise_for_status=lambda: None, json=lambda: {})
    monkeypatch.setattr(clob_firma._tls, "ses", Ses(), raising=False)
    clob_firma._http_get("u", None, timeout=0.4)
    clob_firma._http_get("u", None, timeout=2.5)
    assert vistos == [(0.4, 0.4), (2.0, 2.5)]


def test_sin_enddate_no_se_cachea_y_la_causa_es_visible(monkeypatch):
    import resolution_sniper_precierre_executor as P
    _gamma(monkeypatch, [dict(_g("v2")[0], endDate=None)])
    with pytest.raises(MV.ErrVersion, match="gamma_sin_enddate") as e:
        clob_firma.preparar(TOK_UP, CM, cliente=_Cli())
    assert clob_firma.en_cache(TOK_UP) is None and P._clase_causa(f"ErrVersion: {e.value}") == "gamma_sin_enddate"


def test_tarea_rezagada_no_escribe_en_la_ventana_siguiente(pre_falso, monkeypatch):
    P, pre, ts_end, gamma = pre_falso
    monkeypatch.setattr(clob_firma, "_http_get", lambda u, p, timeout=None: (_ for _ in ()).throw(ConnectionError("429")))
    pre.preparar(ts_end)
    causas_v1, rechazados_v1 = pre._causas_version, pre._rechazados
    monkeypatch.setattr(clob_firma, "_http_get", gamma)
    pre.preparar(ts_end + 300)                                           # ventana siguiente: objetos nuevos
    assert pre._causas_version is not causas_v1 and pre._rechazados is not rechazados_v1
    pre._causas_version.clear()
    m = next(iter(pre.mercados.values()))
    monkeypatch.setattr(clob_firma, "_http_get", lambda u, p, timeout=None: (_ for _ in ()).throw(ConnectionError("tarde")))
    clob_firma._mem.clear()
    pre._preparar_version_tarde("BTC", m, None, time.time() + 2, causas_v1, rechazados_v1)   # tarea de la ventana 1
    assert "tarde" in causas_v1["BTC"] and not pre._causas_version


def test_fallo_masivo_de_version_avisa_con_latch(monkeypatch):
    import resolution_sniper_precierre_executor as P
    avisos = []
    monkeypatch.setattr(clob_firma, "avisar", lambda causa, texto, enviar=None: avisos.append(causa) or True)
    monkeypatch.setattr(P, "_log", lambda m: None)
    pre = P._Precalculo("5min")
    pre.client = object()
    pre.mercados = {a: {"token_yes": f"t{a}"} for a in ("BTC", "ETH", "SOL")}
    pre._causas_version = {"BTC": "ErrVersion: gamma_fallo:HTTPError:429", "ETH": "ErrVersion: gamma_fallo:HTTPError:429"}
    pre._evaluar_cobertura_version()
    assert avisos == ["precierre_sin_version:5min:desconocida,gamma_fallo"]          # mayoria; clase de error, sin ids
    avisos.clear()
    pre2 = P._Precalculo("5min")
    pre2.client = object()
    clob_firma._mem["tETH"] = clob_firma._mem["tSOL"] = "info"
    pre2.mercados = {a: {"token_yes": f"t{a}"} for a in ("BTC", "ETH", "SOL")}
    for _ in range(2):
        pre2._evaluar_cobertura_version()
    assert not avisos                                                  # 1/3 en 2 ventanas: aun no
    pre2._evaluar_cobertura_version()
    assert len(avisos) == 1                                            # 3 ventanas seguidas con algun mercado sin version


def test_fallo_de_arranque_bloquea_el_101_y_el_reintento_instala_el_vendorizado():
    r = _py(FAKE_TG + "import clob_firma, pathlib, tempfile\nclob_firma.LATCH_AVISOS = pathlib.Path(tempfile.mkdtemp()) / 'l.json'\n"
            "orig = clob_firma.RAIZ_SDK\nclob_firma.RAIZ_SDK = pathlib.Path('/no/existe')\n"
            "clob_firma.instalar_temprano(lambda m: None, 'precierre')\n"
            "try:\n import py_clob_client_v2; print('MAL', py_clob_client_v2.__file__)\nexcept ImportError as e: print('BLOQUEADO', type(e).__name__)\n"
            "clob_firma.RAIZ_SDK = orig\nclob_firma.instalar_sdk()\nimport py_clob_client_v2\n"
            "print('VENDOR', 'vendor_sdk122' in py_clob_client_v2.__file__, any(type(f).__name__ == '_Bloqueo101' for f in sys.meta_path))")
    assert "BLOQUEADO ErrSDK" in r.stdout and "MAL" not in r.stdout and "VENDOR True False" in r.stdout, r.stdout + r.stderr[-1500:]


# ------------------------------------------------------------------ paridad 1.0.1 vs 1.2.2 de lo que precierre usa sin firmar
_PARIDAD = """
import json, os, sys
sys.path.insert(0, 'tests')
os.environ['POLY_DEPOSIT_WALLET'] = '0x' + '11' * 20
modo = sys.argv[1]
if modo == '122':
    import clob_firma
    clob_firma.instalar_sdk()
from py_clob_client_v2 import ClobClient, ApiCreds
from py_clob_client_v2.order_builder import builder as B
import live_trade as lt
lt.time.sleep = lambda s: None
creds = ApiCreds('k', 'c2VjcmV0c2VjcmV0c2VjcmV0c2VjcmV0c2VjcmV0MTI=', 'p')
KEY = '0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcaff4ac2f30c4ab6a'
cli = (clob_firma.crear_cliente if modo == '122' else lambda *a: ClobClient(a[0], key=a[1], chain_id=a[2], creds=a[3],
       signature_type=a[4], funder=a[5]))('https://clob.polymarket.com', KEY, 137, creds, 3, '0x' + '11' * 20)
pedidos = []
trade = {'maker_address': '0x' + '11' * 20, 'trader_side': 'TAKER', 'taker_order_id': '0xord', 'price': '0.55'}
def fake_get(url, headers=None, params=None):
    pedidos.append((url.split('.com')[-1], {k: v for k, v in (params or {}).items()}))
    return {'next_cursor': 'LTE=', 'data': [dict(trade, taker_order_id='otra')] if len(pedidos) == 1 else [trade]}
cli._get = fake_get
t = lt._verificar_fill_real(cli, '0xcond', '0xord', 1796200000.0)
lt._parchear_redondeo_clob()
amts = [list(map(str, B.OrderBuilder.get_market_order_amounts(None, s, a, p, B.ROUNDING_CONFIG[tk])))
        for s in ('BUY', 'SELL') for a in (1.05, 1.37, 2.0, 5.13) for p in (0.01, 0.487, 0.55, 0.99) for tk in ('0.01', '0.001')]
vers = []
cli.get_version = lambda: vers.append(1) or 2
cli._post = lambda *a, **k: {'error': 'order_version_mismatch', 'success': False}
class S: pass
from py_clob_client_v2.order_utils.model.order_data_v2 import SignedOrderV2
o = SignedOrderV2(salt=1, maker='0x' + '11' * 20, signer='0x' + '22' * 20, tokenId='1', makerAmount=1, takerAmount=2, side=0,
                  signatureType=3, timestamp=1, metadata='0x' + '00' * 32, builder='0x' + '00' * 32, expiration=0, signature='0x')
try:
    cli.post_order(o)
except Exception as e:
    pass
print(json.dumps({'trade': t, 'pedidos': pedidos, 'amts': amts, 'get_version_tras_post': len(vers)}))
"""


def test_paridad_sdk_fill_real_redondeo_y_version():
    out = {}
    for modo in ("101", "122"):
        r = subprocess.run([PY, "-c", _PARIDAD, modo], cwd=str(RAIZ), capture_output=True, text=True, timeout=120)
        assert r.returncode == 0, r.stderr[-2000:]
        out[modo] = json.loads(r.stdout.strip().splitlines()[-1])
    assert out["122"]["trade"] and out["122"]["trade"] == out["101"]["trade"]        # _verificar_fill_real no devuelve None
    assert out["122"]["pedidos"] == out["101"]["pedidos"]                             # mismos GET /data/trades y parametros
    assert out["122"]["amts"] == out["101"]["amts"]                                   # parche de redondeo identico
    assert out["122"]["get_version_tras_post"] == 0                                   # sin GET /version extra tras un mismatch
    assert out["101"]["get_version_tras_post"] == 1                                   # (el 1.0.1 de hoy si lo hace)


# ------------------------------------------------------------------ review de confirmacion: avisos
def test_avisar_no_escribe_latch_si_telegram_falla(monkeypatch):
    assert clob_firma.avisar_ya("c1", "t", enviar=lambda t: False) is False and not clob_firma.LATCH_AVISOS.exists()
    enviados = []
    assert clob_firma.avisar_ya("c1", "t", enviar=lambda t: enviados.append(t) or True) is True
    assert clob_firma.avisar_ya("c1", "t", enviar=lambda t: enviados.append(t) or True) is False and len(enviados) == 1


def test_clave_de_latch_de_firma_rechazada_no_lleva_ids(monkeypatch):
    import resolution_sniper_precierre_executor as P
    claves = []
    monkeypatch.setattr(clob_firma, "avisar", lambda causa, texto, enviar=None: claves.append(causa))
    pre = P._Precalculo("15min")
    pre.client, pre.ts_end = None, 0
    for cid in ("0x" + "aa" * 32, "0x" + "bb" * 32):
        P._firma_rechazada(pre, "BTC", {"condition_id": cid, "token_yes": "t"}, "400 invalid POLY_1271")
    assert claves == ["precierre_firma_rechazada:15min:?:POLY_1271"] * 2


def test_worker_de_envio_no_espera_a_telegram(monkeypatch):
    """Con Telegram bloqueante (2 s), la ruta de envio (400 de firma + ErrSDK) vuelve al instante: el aviso va en segundo plano."""
    import types
    import resolution_sniper_precierre_executor as P
    fake = types.ModuleType("shadow_digest")
    fake.enviar_telegram = lambda t, *a, **k: (time.sleep(2), True)[1]
    monkeypatch.setitem(sys.modules, "shadow_digest", fake)
    monkeypatch.setattr(P, "_log", lambda m: None)
    pre = P._Precalculo("5min")
    pre.client, pre.ts_end = None, 0
    t0 = time.perf_counter()
    P._firma_rechazada(pre, "BTC", {"condition_id": COND, "token_yes": TOK_UP}, "400 invalid POLY_1271")
    clob_firma.avisar_estructural(clob_firma.ErrSDKOtroCargado("1.0.1"), "precierre")
    assert (time.perf_counter() - t0) * 1000 < 5
    clob_firma.esperar_avisos()                    # que el hilo termine con el Telegram FALSO antes de restaurar nada
