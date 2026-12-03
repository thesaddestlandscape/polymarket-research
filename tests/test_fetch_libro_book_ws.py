"""Tests de fetch_libro_book_ws (03-Dic): caché de token ids, acumulación sin cambios de formato,
suscripción por trozos y refresco en caliente sin reconectar."""
import asyncio
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import fetch_libro_book_ws as m  # noqa: E402

FUT = datetime.now(timezone.utc) + timedelta(hours=1)


def test_cache_token_ids_una_llamada_por_mercado(monkeypatch):
    llamadas = []
    univ = {"m1": ("BTC", "5min", "c1", FUT), "m2": ("ETH", "15min", "c2", FUT)}
    monkeypatch.setattr(m, "_universo_activo", lambda: dict(univ))
    monkeypatch.setattr(m.lt, "_get_token_ids", lambda mid: (llamadas.append(mid), (mid + "Y", mid + "N", None))[1])
    monkeypatch.setattr(m, "_TOKEN_CACHE", {})
    t = m._tokens_activos()
    assert t["m1Y"] == ("m1", "BTC", "5min", "YES") and t["m2N"] == ("m2", "ETH", "15min", "NO")
    m._tokens_activos()
    assert sorted(llamadas) == ["m1", "m2"]          # 2ª vez: todo de caché
    del univ["m1"]
    univ["m3"] = ("SOL", "5min", "c3", FUT)
    t = m._tokens_activos()
    assert sorted(llamadas) == ["m1", "m2", "m3"] and "m1" not in m._TOKEN_CACHE and "m1Y" not in t


def test_cache_no_guarda_fallos(monkeypatch):
    monkeypatch.setattr(m, "_universo_activo", lambda: {"m1": ("BTC", "5min", "c", FUT)})
    monkeypatch.setattr(m, "_TOKEN_CACHE", {})
    def boom(mid):
        raise RuntimeError("gamma caída")
    monkeypatch.setattr(m.lt, "_get_token_ids", boom)
    assert m._tokens_activos() == {} and m._TOKEN_CACHE == {}


def test_acumular_y_flush_mismas_columnas(tmp_path, monkeypatch):
    monkeypatch.setattr(m, "DIR_DATALOGS", tmp_path)
    ag = {}
    n = m._acumular(ag, {"market": "0xm", "price_changes": [
        {"asset_id": "a", "price": "0.4", "size": "10", "best_bid": "0.39", "best_ask": "0.41"},
        {"asset_id": "a", "price": "0.5", "size": "5", "best_bid": "0.45", "best_ask": None},
        {"asset_id": "", "price": "0.5"}]})
    assert n == 3
    assert m._acumular(ag, {"asset_id": "b", "market": "0xm", "bids": [{"price": "0.2"}, {"price": "0.3"}],
                            "asks": [{"price": "0.7"}]}) == 1
    assert m._acumular(ag, {"event_type": "otro"}) == 0
    a = ag["a"]
    assert (a["n"], a["price_min"], a["price_max"], a["size_sum"]) == (2, 0.4, 0.5, 15.0)
    assert (a["best_bid_inicio"], a["best_bid_ultimo"], a["best_ask_ultimo"]) == (0.39, 0.45, 0.41)
    assert (ag["b"]["best_bid_ultimo"], ag["b"]["best_ask_ultimo"], ag["b"]["n"]) == (0.3, 0.7, 0)
    assert m._flush_agregados(ag, {"a": ("m1", "BTC", "5min", "YES")}) == 2
    lineas = m._archivo_hoy().read_text().splitlines()
    assert lineas[0].split(",") == m.COLUMNS and len(lineas) == 3


def test_trozos():
    assert m._trozos(list(range(45)), 20) == [list(range(20)), list(range(20, 40)), list(range(40, 45))]


class FakeWS:
    close_code = None

    def __init__(self, mensajes):
        self.enviados, self._m = [], list(mensajes)
    async def send(self, s):
        self.enviados.append(s)
    def __aiter__(self):
        return self
    async def __anext__(self):
        await asyncio.sleep(0.05)
        if not self._m:
            raise StopAsyncIteration  # como websockets en cierre normal
        return self._m.pop(0)
    async def close(self):
        self._m.clear()
    async def __aenter__(self):
        return self
    async def __aexit__(self, *a):
        return False


def test_grupos_por_moneda_marco():
    t = {"a": ("m1", "BTC", "5min", "YES"), "b": ("m1", "BTC", "5min", "NO"),
         "c": ("m2", "ETH", "15min", "YES"), "d": ("m3", "BTC", "5min", "YES")}
    assert m._grupos(t) == {("BTC", "5min"): {"a", "d"}, ("ETH", "15min"): {"c"}}


def test_conexion_trozos_y_refresco_en_caliente(tmp_path, monkeypatch):
    monkeypatch.setattr(m, "DIR_DATALOGS", tmp_path)
    monkeypatch.setattr(m, "SUB_PAUSA_S", 0.0)
    k = ("BTC", "5min")
    u1 = {f"y{i}": (f"m{i}", "BTC", "5min", "YES") for i in range(45)}
    u2 = {f"y{i}": (f"m{i}", "BTC", "5min", "YES") for i in range(5, 50)}
    u2["e1"] = ("mx", "ETH", "5min", "YES")              # otro grupo: no se suscribe en esta conexión
    estado = {"ag": {}, "tokens": dict(u1), "tokens_ult": u1, "ver": 1, "n": 0, "filas": 0, "caidas": 0}
    msgs = [json.dumps({"market": "0x", "price_changes": [{"asset_id": "y1", "price": "0.5", "size": "1"}]})] * 40
    ws = FakeWS(msgs)
    monkeypatch.setattr(m.websockets, "connect", lambda *a, **kw: ws)

    async def go():
        tarea = asyncio.create_task(m._correr_una_conexion(k, estado))
        await asyncio.sleep(0.3)
        estado["tokens_ult"], estado["ver"] = u2, 2      # refresco del universo (lo hace main)
        await tarea
    asyncio.run(go())
    env = [json.loads(s) for s in ws.enviados if s != "PING"]
    assert env[0]["type"] == "market" and len(env[0]["assets_ids"]) == 20
    subs = [e for e in env if e.get("operation") == "subscribe"]
    unsubs = [e for e in env if e.get("operation") == "unsubscribe"]
    assert sum(len(e["assets_ids"]) for e in subs[:2]) == 25          # resto de la 1ª suscripción
    assert sorted(sum((e["assets_ids"] for e in unsubs), [])) == sorted(f"y{i}" for i in range(5))
    assert sorted(sum((e["assets_ids"] for e in subs[2:]), [])) == sorted(f"y{i}" for i in range(45, 50))
    assert max(len(e["assets_ids"]) for e in env) <= m.SUB_TROZO
    assert estado["n"] == 40 and estado["ag"]["y1"]["n"] == 40       # ningún evento perdido


def test_grupo_vacio_cierra_conexion(monkeypatch):
    monkeypatch.setattr(m, "SUB_PAUSA_S", 0.0)
    k = ("BTC", "5min")
    u1 = {"y1": ("m1", "BTC", "5min", "YES")}
    estado = {"ag": {}, "tokens": dict(u1), "tokens_ult": u1, "ver": 1, "n": 0, "filas": 0, "caidas": 0}
    cerrado = []

    class WS(FakeWS):
        async def close(self):
            cerrado.append(1)
            self._m.clear()
    ws = WS(["{}"] * 1000)
    monkeypatch.setattr(m.websockets, "connect", lambda *a, **kw: ws)

    async def go():
        tarea = asyncio.create_task(m._correr_una_conexion(k, estado))
        await asyncio.sleep(0.2)
        estado["tokens_ult"], estado["ver"] = {"e": ("m2", "ETH", "5min", "YES")}, 2
        await asyncio.wait_for(tarea, 5)
    asyncio.run(go())
    assert cerrado == [1]


def test_snapshot_regresion_precios_invalidos_y_lista():
    ag = {}
    assert m._acumular(ag, {"asset_id": "s", "market": "0x", "bids": [{"price": "0.2"}, "basura", {"price": None},
                            {"price": "x"}], "asks": [{"price": "0.8"}, {"sin": 1}]}) == 1
    assert (ag["s"]["best_bid_ultimo"], ag["s"]["best_ask_ultimo"]) == (0.2, 0.8)
    assert m._acumular(ag, {"asset_id": "t", "bids": [{"price": "nan?"}], "asks": []}) == 1
    assert ag["t"]["best_bid_ultimo"] is None
    # fotos en LISTA: se descartan como antes del cambio (no generan filas)
    assert m._acumular(ag, [{"asset_id": "u", "bids": [{"price": "0.1"}], "asks": []}]) == 0 and "u" not in ag


class WSMudo(FakeWS):
    """Conexión muerta en silencio: ni mensajes ni cierre."""
    async def __anext__(self):
        await asyncio.sleep(3600)


def _estado(u):
    return {"ag": {}, "tokens": dict(u), "tokens_ult": u, "ver": 1, "n": 0, "filas": 0, "caidas": 0,
            "flush_en_curso": None, "hueco_max": {}}


def test_grupo_silencioso_se_cierra(monkeypatch):
    monkeypatch.setattr(m, "SILENCIO_MAX_S", 0.4)
    u = {"y1": ("m1", "XRP", "60min", "YES")}
    estado = _estado(u)
    monkeypatch.setattr(m.websockets, "connect", lambda *a, **kw: WSMudo([]))
    t0 = __import__("time").time()
    try:
        asyncio.run(asyncio.wait_for(m._correr_una_conexion(("XRP", "60min"), estado), 5))
        raise AssertionError("debía cerrar por silencio")
    except TimeoutError as e:
        assert "sin mensajes" in str(e)
    assert __import__("time").time() - t0 < 2 and estado["hueco_max"][("XRP", "60min")] > 0.4


def test_pong_cuenta_como_vida(monkeypatch):
    monkeypatch.setattr(m, "SILENCIO_MAX_S", 0.4)
    u = {"y1": ("m1", "XRP", "60min", "YES")}
    ws = FakeWS(["PONG"] * 30)  # un PONG cada 0,05 s durante 1,5 s, sin tráfico de libro
    monkeypatch.setattr(m.websockets, "connect", lambda *a, **kw: ws)
    asyncio.run(m._correr_una_conexion(("XRP", "60min"), _estado(u)))  # cierre normal, sin TimeoutError


def test_connect_parametros_memoria_y_keepalive(monkeypatch):
    vistos = {}
    def conn(*a, **kw):
        vistos.update(kw)
        return FakeWS([])
    monkeypatch.setattr(m.websockets, "connect", conn)
    asyncio.run(m._correr_una_conexion(("BTC", "5min"), _estado({"y1": ("m1", "BTC", "5min", "YES")})))
    assert vistos["max_queue"] == m.MAX_QUEUE_FRAMES <= 64 and 4 * 64578 <= vistos["max_size"] <= 2 ** 20
    assert (vistos["ping_interval"], vistos["ping_timeout"]) == (20, 20)


def test_backoff_jitter_y_429():
    class R:
        status_code = 429
    class E429(Exception):
        response = R()
    for _ in range(200):
        assert 2.5 <= m._espera_reintento(1) <= 7.5
        assert m._espera_reintento(10) <= m.BACKOFF_MAX_S * 1.5
        assert 15 <= m._espera_reintento(1, E429()) <= 45
        assert m._espera_reintento(10, E429()) <= m.BACKOFF_429_MAX_S * 1.5
    assert len({round(m._espera_reintento(3), 6) for _ in range(20)}) > 1          # hay jitter


def test_apertura_escalonada_y_backoff_en_sesion(monkeypatch):
    import time as _t
    u = {"y1": ("m1", "BTC", "5min", "YES")}
    estado = _estado(u)
    llamadas, esperas = [], []
    async def falla(k, est):
        llamadas.append(_t.time())
        if len(llamadas) == 3:
            est["tokens_ult"] = {}                       # el grupo se vacía: la sesión termina
        raise OSError("rechazado")
    monkeypatch.setattr(m, "_correr_una_conexion", falla)
    monkeypatch.setattr(m, "_espera_reintento", lambda f, e=None: (esperas.append(f), 0.01)[1])
    t0 = _t.time()
    asyncio.run(m._sesion(("BTC", "5min"), estado, retraso=0.3))
    assert llamadas[0] - t0 >= 0.3 and esperas == [1, 2, 3] and estado["caidas"] == 3


def test_cierre_por_keepalive_es_caida(monkeypatch):
    class WSPing(FakeWS):
        close_code = 1011  # keepalive ping timeout: el iterador termina sin excepción
    monkeypatch.setattr(m.websockets, "connect", lambda *a, **kw: WSPing([]))
    try:
        asyncio.run(m._correr_una_conexion(("BTC", "5min"), _estado({"y1": ("m1", "BTC", "5min", "YES")})))
        raise AssertionError("un cierre 1011 debía contar como caída")
    except ConnectionError as e:
        assert "1011" in str(e)
    class WSOk(FakeWS):
        close_code = 1000
    monkeypatch.setattr(m.websockets, "connect", lambda *a, **kw: WSOk([]))
    asyncio.run(m._correr_una_conexion(("BTC", "5min"), _estado({"y1": ("m1", "BTC", "5min", "YES")})))


def test_cierre_espera_flush_en_curso_y_suma_filas(tmp_path, monkeypatch):
    import threading
    import time as _t
    monkeypatch.setattr(m, "DIR_DATALOGS", tmp_path)
    monkeypatch.setattr(m, "FLUSH_INTERVALO_S", 0.05)
    monkeypatch.setattr(m, "REFRESCO_UNIVERSO_S", 0.05)
    monkeypatch.setattr(m, "_tokens_activos", lambda: {})
    lento = threading.Event()
    real = m._flush_agregados
    def flush_lento(ag, tok):
        if ag:
            lento.set()
            _t.sleep(0.3)
        return real(ag, tok)
    monkeypatch.setattr(m, "_flush_agregados", flush_lento)
    estados = []
    orig_sleep = asyncio.sleep
    async def go():
        tarea = asyncio.create_task(m.main())
        await orig_sleep(0.01)
        # inyecta un agregado en el estado vivo de main a través del flusher
        for t in asyncio.all_tasks():
            c = t.get_coro()
            if getattr(c, "__name__", "") == "_flusher":
                est = c.cr_frame.f_locals["estado"]
                estados.append(est)
                est["ag"]["a"] = {"market": "0x", "n": 1, "price_min": None, "price_max": None, "size_sum": 0.0,
                                  "best_bid_inicio": None, "best_ask_inicio": None,
                                  "best_bid_ultimo": None, "best_ask_ultimo": None}
        while not lento.is_set():
            await orig_sleep(0.01)
        tarea.cancel()                                  # cancelar main en mitad del flush
        try:
            await tarea
        except asyncio.CancelledError:
            pass
    asyncio.run(go())
    assert estados and estados[0]["filas"] == 1         # el flush a medias se esperó y se contó
    assert len(m._archivo_hoy().read_text().splitlines()) == 2


def test_price_changes_no_dict_y_no_finitos():
    ag = {}
    n = m._acumular(ag, {"market": "0x", "price_changes": ["basura", None, 3,
                          {"asset_id": "a", "price": "nan", "size": "inf", "best_bid": "-inf", "best_ask": "0.6"}]})
    assert n == 1 and ag["a"]["price_min"] is None and ag["a"]["size_sum"] == 0.0
    assert ag["a"]["best_bid_ultimo"] is None and ag["a"]["best_ask_ultimo"] == 0.6
    assert m._f("nan") is None and m._f(float("inf")) is None and m._f("0.5") == 0.5
