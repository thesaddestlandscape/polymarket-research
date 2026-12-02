"""Vector de firma deterministico para tests/test_clob_firma.py (se ejecuta en SUBPROCESO: cada SDK en su propio proceso).

Uso: python tests/clob_firma_vector.py {sdk101|clob_firma} {v1|v2} {limit|market} [negrisk] [parche] [frio]
  clob_firma: calentamiento (preparar con /clob-markets falso + gamma falso) y despues la red de clob_firma LANZA: la firma debe salir
  sin red (`llamadas_red` = 0). frio = sin calentamiento: debe vetar con ErrVersion sin tocar la red.
  sdk101     -> SDK de produccion del venv (py_clob_client_v2 1.0.1), firma "como hoy" (token_id, version del servidor = 2).
  clob_firma -> clob_firma.crear_cliente (SDK 1.2.2 vendorizado), cache de version calentada con gamma/CLOB FALSOS (v1 o v2).
Imprime JSON: campos de la orden firmada + typed data (dominio) + hash EIP-712 local. Sin red, sin .env: clave de PRUEBA publica
(cuenta 0 de hardhat), funder ficticio. Tiempo y salt fijados para que la firma sea reproducible."""
import dataclasses
import json
import random
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

KEY = "0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcaff4ac2f30c4ab6a"   # hardhat #0 (publica, solo test)
FUNDER = "0x1111111111111111111111111111111111111111"
TOK_UP = "71321045679252212594626385532706912750332728571942532289631379312455583992563"
TOK_DOWN = "52114319501245915516055106046884209969926127482827954674443846427813813222426"
COND = "0x" + "ab" * 32
T_NS = 1_796_200_000_123_456_789


def _fijar_azar():
    time.time_ns = lambda: T_NS
    random.random = lambda: 0.5


TICK = ["0.01"]


def _stub(cli, neg_risk):
    cli.get_tick_size = lambda tok: TICK[0]
    cli.get_neg_risk = lambda tok: neg_risk
    cli.get_version = lambda: 2                              # /version del servidor hoy (2-Dic): {"version":2}
    for n in dir(cli):
        if n.endswith("__ensure_market_info_cached"):
            setattr(cli, n, lambda tok: None)


def _gamma(version, neg_risk=False, pos=True):
    m = {"conditionId": COND, "clobTokenIds": json.dumps([TOK_UP, TOK_DOWN]), "negRisk": neg_risk, "version": version,
         "endDate": "2099-01-01T00:00:00Z"}
    if version == "v2" and pos:
        m["positionIds"] = json.dumps([TOK_UP, TOK_DOWN])
    return m




def main():
    modo, ver, tipo = sys.argv[1:4]
    neg_risk = "negrisk" in sys.argv[4:]
    parche = "parche" in sys.argv[4:]          # + parche de redondeo de live_trade (tick 0.001, importe con 5o decimal)
    _fijar_azar()
    if modo == "sdk101":
        from py_clob_client_v2 import ClobClient, ApiCreds, OrderArgsV2, MarketOrderArgsV2
        assert "1.2.2" not in str(Path(sys.modules["py_clob_client_v2"].__file__))
        cli = ClobClient("https://clob.polymarket.com", key=KEY, chain_id=137, creds=ApiCreds("k", "s", "p"),
                         signature_type=3, funder=FUNDER)
    elif modo == "sdk122":
        # Referencia INDEPENDIENTE del wrapper: el SDK 1.2.2 vendorizado "a pelo" (ClobClient normal), con position_id para v2
        # (su camino nativo hacia ExchangeV3) o token_id + version 2 para v1.
        import clob_firma
        clob_firma.instalar_sdk()
        from py_clob_client_v2 import ClobClient, ApiCreds, OrderArgsV2, MarketOrderArgsV2, PartialCreateOrderOptions
        cli = ClobClient("https://clob.polymarket.com", key=KEY, chain_id=137, creds=ApiCreds("k", "s", "p"),
                         signature_type=3, funder=FUNDER)
        _stub(cli, neg_risk)
        kw = {"position_id": TOK_UP} if ver == "v2" else {"token_id": TOK_UP}
        op = PartialCreateOrderOptions(version=None if ver == "v2" else 2, neg_risk=False if ver == "v2" else neg_risk)
        if tipo == "limit":
            signed = cli.create_order(OrderArgsV2(price=0.37, size=5.0, side="BUY", expiration=1796200600, **kw), op)
        else:
            signed = cli.create_market_order(MarketOrderArgsV2(amount=2.0, side="BUY", price=0.42, **kw), op)
        import mercado_version as MV
        info = MV.info_de_gamma(_gamma(ver, neg_risk))
        d = dataclasses.asdict(signed)
        print(json.dumps({"orden": {k: str(v) for k, v in d.items()}, "hash": MV.hash_orden(signed, info),
                          "dominio": {k: str(v) for k, v in MV.typed_data(signed, info)["domain"].items()},
                          "sdk_file": str(sys.modules["py_clob_client_v2"].__file__)}, sort_keys=True))
        return
    else:
        import clob_firma
        import mercado_version as MV
        red = []

        def get_lanza(url, params, timeout=None):
            red.append(url)
            raise ConnectionError("red prohibida en la ruta caliente")

        def get_gamma(url, params, timeout=None):
            red.append(url)
            return [_gamma(ver, neg_risk)]
        cli = clob_firma.crear_cliente("https://clob.polymarket.com", KEY, 137, None, 3, FUNDER)
        from py_clob_client_v2 import OrderArgsV2, MarketOrderArgsV2
        import py_clob_client_v2.client as _sdkc
        _stub(cli, neg_risk)
        if "frio" not in sys.argv[4:]:                       # calentamiento: /clob-markets del llamador + 1 GET gamma (falso)
            clob_firma._http_get = get_gamma                 # + comprobacion de la firma con una orden ficticia
            assert clob_firma.preparar(TOK_UP, {"c": COND, "v": ver, "t": [{"t": TOK_UP}, {"t": TOK_DOWN}]}, cliente=cli)
        n_cal = len(red)
        clob_firma._http_get = get_lanza                     # desde aqui (T-45) cualquier red de clob_firma o del SDK LANZA
        _sdkc.get = _sdkc.post = lambda *a, **k: get_lanza(a[0] if a else "?", None)
        if "frio" in sys.argv[4:]:
            _stub(cli, neg_risk)
            try:
                cli.create_order(OrderArgsV2(token_id=TOK_UP, price=0.37, size=5.0, side="BUY"))
                print(json.dumps({"veto": None, "llamadas_red": len(red) - n_cal}))
            except clob_firma.ErrVersion as e:
                print(json.dumps({"veto": str(e), "llamadas_red": len(red) - n_cal}))
            return
    _stub(cli, neg_risk)
    precio_l, size_l, imp_m, precio_m = 0.37, 5.0, 2.0, 0.42
    if parche:
        import live_trade
        live_trade._parchear_redondeo_clob()
        TICK[0] = "0.001"
        precio_l, size_l, imp_m, precio_m = 0.485, 5.13, 1.37, 0.487
    if tipo == "limit":
        signed = cli.create_order(OrderArgsV2(token_id=TOK_UP, price=precio_l, size=size_l, side="BUY", expiration=1796200600))
    else:
        signed = cli.create_market_order(MarketOrderArgsV2(token_id=TOK_UP, amount=imp_m, side="BUY", price=precio_m))
    d = dataclasses.asdict(signed)
    out = {"orden": {k: str(v) for k, v in d.items()}}
    from py_clob_client_v2.order_utils.exchange_order_builder_v2 import ExchangeOrderBuilderV2
    from py_clob_client_v2.order_utils.model.order_data_v2 import OrderV2
    from py_clob_client_v2.config import get_contract_config
    cc = get_contract_config(137)
    if modo == "sdk101":
        exch = cc.neg_risk_exchange_v2 if neg_risk else cc.exchange_v2
        b = ExchangeOrderBuilderV2(exch, 137, None)
    else:
        import mercado_version as MV
        info = clob_firma.en_cache(TOK_UP)
        out["llamadas_red"] = len(red) - n_cal
        b = ExchangeOrderBuilderV2(info.exchange, 137, None, **({} if info.dominio_version == "2" else {"domain_version": "3"}))
        out["hash_mv"] = MV.hash_orden(signed, info)
    td = b.build_order_typed_data(OrderV2(**{k: v for k, v in d.items() if k != "signature"}))
    out["dominio"] = {k: str(v) for k, v in td["domain"].items()}
    out["hash"] = b.build_order_hash(td)
    out["sdk_file"] = str(sys.modules["py_clob_client_v2"].__file__)
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
