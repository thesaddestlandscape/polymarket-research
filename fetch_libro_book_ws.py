#!/usr/bin/env python3
"""
fetch_libro_book_ws.py — Captura continua, PUSH (no polling), del libro
real de Polymarket vía el websocket público y oficial del CLOB
(wss://ws-subscriptions-clob.polymarket.com/ws/market — distinto del RTDS
interno que ya usan fetch_chainlink_prices.py/fetch_polymarket_activity_ws.py).
Solo lectura, no toca dinero ni ninguna decisión.

Origen (01-Sep, CLAUDE.md pt.21b, propuesta #1 de "edge NO capturado" —
footprint pre-trade de wallets informadas): un fork de verificación marcó
esta idea "no factible" asumiendo que había que sondear el libro entero
cada 1-2s (coste de CPU/red no trivial con el sistema ya cargado). Javi
objetó ("hemos ampliado cores/ram/cpu, puede hacerse de alguna forma") —
al investigar se encontró que el fork solo conocía 2 de 3 fuentes: este
canal del CLOB no estaba usado en el repo hasta hoy y es PUSH (empuja un
snapshot inicial del libro + eventos `price_changes` incrementales con
best_bid/best_ask/size/side en tiempo real, sub-segundo, verificado en
vivo con un token real de BTC#5min) — mucho más barato que un poller: el
proceso está inactivo hasta que hay un cambio real, sin round-trip HTTP
repetido. Ver memoria idea_3_propuestas_edge_no_capturado_verificadas_01sep
(sección #1, corregida) para el detalle completo de la verificación.

Alcance deliberadamente ACOTADO (no todo el histórico, no todos los
mercados posibles): solo el universo activo AHORA MISMO de 6
monedas×{5,15,60}min (misma fuente que fetch_libro_ambos_lados.py,
`_universo_activo()` sobre data/markets/HOY.csv), y solo el token YES de
cada mercado (el NO es complementario, basta un lado para detectar
movimiento anómalo de libro). Esto mantiene el nº de asset_ids por
conexión pequeño (~12-18 mercados vivos a la vez, no cientos), coherente
con el hallazgo de esta misma sesión de que el VPS está con la memoria
muy ajustada (swap-in activo) — no se justifica ampliar el alcance sin
medir primero el coste real de esto en producción.

[03-Dic: SUPERADO -- ahora la suscripción se actualiza en caliente (operation subscribe/unsubscribe, en
producción en libro_estado_ws.py desde 30-Sep), sin reconectar; ver _correr_una_conexion.]
El canal no se probó para actualizar la suscripción en caliente (añadir/
quitar assets sin reconectar) — para no arriesgar perder mensajes con un
protocolo no verificado, este script simplemente RECONECTA cada
REFRESCO_UNIVERSO_S con la lista de tokens recalculada. Barato: el propio
snapshot inicial que manda el servidor al reconectar ya es información
útil (estado del libro en ese instante).

Salida: data/shadow/libro_book_ws_YYYY-MM-DD.csv (fuera del repo, en
DIR_DATALOGS — mismo patrón que polymarket_activity_*.csv, para no repetir
el incidente de HOY mismo con predictions_2026-09-01.csv >100MB bloqueando
GitHub). Este script SOLO captura; el cruce contra el timestamp real del
trade de una wallet (ya capturado por fetch_polymarket_activity_ws.py) es
un análisis posterior, pendiente de construir en otra sesión.

Pensado para correr como hilo async dentro de fetchers_fase0.py (mismo
patrón que los otros 5 fetchers ya consolidados ahí) — NO screen propia,
para no añadir un proceso persistente nuevo mientras el VPS está cargado.
Si se corre standalone (deploy inicial / debug), usar:
  screen -dmS libroBookWs bash -c "cd /root/polymarket-research && nice -n 10 .venv/bin/python fetch_libro_book_ws.py >> logs/libro_book_ws.log 2>&1"
"""

import csv
import json
import math
import random
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import asyncio
import websockets

sys.path.insert(0, str(Path(__file__).resolve().parent))
import live_trade as lt  # noqa: E402  -- solo lectura: _get_token_ids
from fetch_libro_ambos_lados import _universo_activo  # noqa: E402  -- solo lectura

REPO = Path(__file__).resolve().parent
DIR_SHADOW = REPO / "data" / "shadow"
DIR_DATALOGS = Path("/root/polymarket-research-datalogs")
DIR_DATALOGS.mkdir(parents=True, exist_ok=True)

WS_URL = "wss://ws-subscriptions-clob.polymarket.com/ws/market"
REFRESCO_UNIVERSO_S = 90.0  # cada cuánto se recalcula el universo activo (03-Dic: en caliente, sin reconectar)
SUB_TROZO, SUB_PAUSA_S = 20, 0.25  # 03-Dic: suscripción en trozos (mismo valor que libro_estado_ws.py)
MAX_QUEUE_FRAMES = 64  # 03-Dic: cola de frames POR CONEXIÓN del cliente websockets (por defecto 16; 18 conexiones)
MAX_SIZE_BYTES = 2 ** 18  # 03-Dic: frame máximo recibido. Medido 150 s con 18 grupos: 64,6 KB (fotos de 20 tokens,
# ETH#5min), media 618 B -> ×4 = 256 KiB. Peor caso teórico de colas: 18 × 64 × 256 KiB ≈ 288 MiB (real: ~KB).
WS_PING_INTERVAL_S, WS_PING_TIMEOUT_S = 20, 20  # keepalive de protocolo (como libro_estado_ws.py)
PING_INTERVAL_S = 10  # PING de texto que exige el canal; el servidor contesta "PONG"
RECONNECT_ESPERA_S = 5
# 03-Dic (sustituye a RECV_TIMEOUT_S, bug cazado en chainlink/polyactivity 28/29-Jul: una conexión muerta en
# silencio deja el lector bloqueado sin excepción): cada conexión anota la hora de su último mensaje, PONG incluido
# (llega cada PING_INTERVAL_S aunque el grupo no tenga tráfico, p. ej. XRP#60min), y se cierra tras SILENCIO_MAX_S.
SILENCIO_MAX_S = 60.0
ESCALON_APERTURA_S = 0.75  # 03-Dic: grupos abiertos escalonados (sin tormenta de 18 handshakes a la vez)
BACKOFF_MAX_S, BACKOFF_429_BASE_S, BACKOFF_429_MAX_S = 60.0, 30.0, 300.0

# 01-Sep, corrección tras probar EN VIVO el diseño original (loguear cada
# price_change crudo, 1 fila por evento): con 171 tokens suscritos a la vez
# (universo activo real) llegaron ~1.450 eventos/s -- a ese ritmo, ~34GB/día,
# EL MISMO incidente que se acaba de arreglar hoy mismo con
# predictions_2026-09-01.csv (>200MB bloqueando GitHub), solo que aquí fuera
# de git. Rediseñado a AGREGACIÓN por ventana: en vez de 1 fila por evento,
# 1 fila-resumen por (market, ventana de FLUSH_INTERVALO_S) -- acota el
# volumen a un techo fijo independiente de cuánto churn tenga el libro,
# preservando la señal que de verdad importa para "footprint pre-trade"
# (¿hubo movimiento/churn anómalo en los últimos N segundos?), no el replay
# tick-a-tick.
FLUSH_INTERVALO_S = 20.0  # 01-Sep: medido en vivo, ~158MB/día a 10s -- el
# disco raíz está al 92%/6.2GB libres (presión orgánica ya existente, no
# causada por este script -- ver hallazgo en la sesión), 20s reduce el
# volumen a la mitad manteniendo resolución suficiente para detectar
# churn anómalo pre-trade.

COLUMNS = [
    "timestamp_utc", "market", "asset_id", "activo", "marco", "market_id",
    "n_price_changes", "price_min", "price_max", "size_sum",
    "best_bid_ultimo", "best_ask_ultimo", "best_bid_inicio", "best_ask_inicio",
]


def _log(msg: str) -> None:
    ts = datetime.now(timezone.utc).isoformat(timespec="seconds")
    print(f"[{ts}] {msg}", flush=True)


def _archivo_hoy() -> Path:
    fecha = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    return DIR_DATALOGS / f"libro_book_ws_{fecha}.csv"


def _escribir_filas(filas: list) -> None:
    if not filas:
        return
    archivo = _archivo_hoy()
    nuevo = not archivo.exists()
    with open(archivo, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        if nuevo:
            w.writeheader()
        for fila in filas:
            w.writerow(fila)


# 03-Dic: caché de token ids por market_id. Antes cada reconexión (cada 90 s) hacía ~160 GET síncronos a
# gamma DENTRO del bucle asyncio (~7 s sin leer el socket + hueco de datos). Los token ids de un mercado no
# cambian: se piden una sola vez, solo para mercados nuevos, y siempre desde un hilo (asyncio.to_thread).
_TOKEN_CACHE: dict = {}  # market_id -> (yes_token, no_token)


def _tokens_activos() -> dict:
    """{asset_id: (market_id, activo, marco, lado)} del universo activo AHORA
    (misma fuente que fetch_libro_ambos_lados.py, cacheada 15s ahí). Incluye
    AMBOS lados (YES y NO) -- el canal de mercado del CLOB manda price_changes
    de los dos tokens del mismo "market" aunque solo te suscribas a uno, así
    que sin esto la mitad de las filas quedaban con activo/marco vacíos.
    SÍNCRONO (red a gamma solo para mercados no cacheados): llamarlo con asyncio.to_thread."""
    universo = _universo_activo()
    tokens = {}
    for mid, (activo, marco, _cid, _edt) in universo.items():
        par = _TOKEN_CACHE.get(mid)
        if par is None:
            try:
                yes_token, no_token, _cid_real = lt._get_token_ids(mid)
            except Exception:
                continue  # se reintenta en el siguiente refresco
            par = _TOKEN_CACHE[mid] = (yes_token, no_token)
        yes_token, no_token = par
        if yes_token:
            tokens[yes_token] = (mid, activo, marco, "YES")
        if no_token:
            tokens[no_token] = (mid, activo, marco, "NO")
    for mid in [m for m in _TOKEN_CACHE if m not in universo]:  # mercados vencidos: fuera de la caché
        del _TOKEN_CACHE[mid]
    return tokens


async def _mantener_ping(ws):
    try:
        while True:
            await asyncio.sleep(PING_INTERVAL_S)
            await ws.send("PING")
    except (asyncio.CancelledError, websockets.exceptions.ConnectionClosed):
        pass


def _flush_agregados(agregados: dict, tokens: dict) -> int:
    """Vuelca a CSV una fila-resumen por asset_id con actividad en la ventana
    (min/max/último de precio y libro, nº de eventos, size acumulado) y
    limpia el acumulador. Devuelve nº de filas escritas."""
    if not agregados:
        return 0
    ahora_iso = datetime.now(timezone.utc).isoformat(timespec="seconds")
    filas = []
    for asset_id, ag in agregados.items():
        info = tokens.get(asset_id)
        filas.append({
            "timestamp_utc": ahora_iso,
            "market": ag["market"],
            "asset_id": asset_id,
            "activo": info[1] if info else "",
            "marco": info[2] if info else "",
            "market_id": info[0] if info else "",
            "n_price_changes": ag["n"],
            "price_min": ag["price_min"] if ag["price_min"] is not None else "",
            "price_max": ag["price_max"] if ag["price_max"] is not None else "",
            "size_sum": round(ag["size_sum"], 4),
            "best_bid_ultimo": ag["best_bid_ultimo"] if ag["best_bid_ultimo"] is not None else "",
            "best_ask_ultimo": ag["best_ask_ultimo"] if ag["best_ask_ultimo"] is not None else "",
            "best_bid_inicio": ag["best_bid_inicio"] if ag["best_bid_inicio"] is not None else "",
            "best_ask_inicio": ag["best_ask_inicio"] if ag["best_ask_inicio"] is not None else "",
        })
    _escribir_filas(filas)
    return len(filas)


def _f(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def _acumular(agregados: dict, msg) -> int:
    """Acumula en `agregados` un mensaje ya decodificado del canal (snapshot de libro con
    "bids"/"asks" o evento incremental con "price_changes"). Solo memoria, NUNCA una fila por
    evento -- ver FLUSH_INTERVALO_S (evita el ~34GB/día del diseño original). Devuelve nº de eventos."""
    if not isinstance(msg, dict):
        return 0
    if "price_changes" in msg:
        market = msg.get("market", "")
        n = 0
        for pc in msg.get("price_changes") or []:
            if not isinstance(pc, dict):
                continue
            n += 1
            asset_id = pc.get("asset_id", "")
            if not asset_id:
                continue
            price, bb, ba = _f(pc.get("price")), _f(pc.get("best_bid")), _f(pc.get("best_ask"))
            size = _f(pc.get("size") or 0) or 0.0
            ag = agregados.get(asset_id)
            if ag is None:
                ag = agregados[asset_id] = {
                    "market": market, "n": 0, "price_min": None, "price_max": None,
                    "size_sum": 0.0, "best_bid_inicio": bb, "best_ask_inicio": ba,
                    "best_bid_ultimo": bb, "best_ask_ultimo": ba,
                }
            ag["n"] += 1
            ag["size_sum"] += size
            if price is not None:
                ag["price_min"] = price if ag["price_min"] is None else min(ag["price_min"], price)
                ag["price_max"] = price if ag["price_max"] is None else max(ag["price_max"], price)
            if bb is not None:
                ag["best_bid_ultimo"] = bb
            if ba is not None:
                ag["best_ask_ultimo"] = ba
        return n
    if "asset_id" in msg and ("bids" in msg or "asks" in msg):
        asset_id = msg.get("asset_id", "")
        if not asset_id:
            return 1
        bids = msg.get("bids") or []
        asks = msg.get("asks") or []
        pb = [x for x in (_f(b.get("price")) for b in bids if isinstance(b, dict)) if x is not None]
        pa = [x for x in (_f(a.get("price")) for a in asks if isinstance(a, dict)) if x is not None]
        bb = max(pb) if pb else None
        ba = min(pa) if pa else None
        ag = agregados.get(asset_id)
        if ag is None:
            ag = agregados[asset_id] = {
                "market": msg.get("market", ""), "n": 0, "price_min": None, "price_max": None,
                "size_sum": 0.0, "best_bid_inicio": bb, "best_ask_inicio": ba,
                "best_bid_ultimo": bb, "best_ask_ultimo": ba,
            }
        if bb is not None:
            ag["best_bid_ultimo"] = bb
        if ba is not None:
            ag["best_ask_ultimo"] = ba
        return 1
    return 0


def _grupos(tokens: dict) -> dict:
    """{(activo, marco): set(token YES)}. 03-Dic: una conexión por grupo (ver _sesion)."""
    g: dict = {}
    for aid, (_mid, activo, marco, lado) in tokens.items():
        if lado == "YES":
            g.setdefault((activo, marco), set()).add(aid)
    return g


def _trozos(ids, n=None):
    n = n or SUB_TROZO
    ids = list(ids)
    return [ids[i:i + n] for i in range(0, len(ids), n)]


async def _suscribir_por_trozos(ws, ids, primero: bool) -> None:
    """03-Dic (patrón de libro_estado_ws.py:_una_sesion, en producción desde 30-Sep): suscribir muchos tokens de
    golpe hace que el servidor mande todas las fotos del libro en ráfaga, llene SU buffer de envío y corte con
    1013 "slow consumer". Trozos de SUB_TROZO cada SUB_PAUSA_S; el lector sigue leyendo entre medias (tarea aparte)."""
    for i, trozo in enumerate(_trozos(ids)):
        if primero and i == 0:
            await ws.send(json.dumps({"type": "market", "assets_ids": trozo}))
        else:
            await asyncio.sleep(SUB_PAUSA_S)
            await ws.send(json.dumps({"assets_ids": trozo, "operation": "subscribe"}))


async def _correr_una_conexion(k, estado: dict) -> None:
    """Una conexión para el grupo k = (activo, marco). Sin reconexión programada: las altas/bajas del universo
    se aplican en caliente (operation subscribe/unsubscribe, verificado en producción por libro_estado_ws.py
    desde 30-Sep). Antes: UNA conexión con ~160 tokens rehecha cada 90 s (~12 s sin datos cada vez) y caídas
    1013 "slow consumer" -- el buffer de envío del servidor es POR CONEXIÓN (trampa CLAUDE.md, 05-Oct)."""
    suscritos = set(_grupos(estado["tokens_ult"]).get(k, ()))
    ver = estado["ver"]  # capturada JUNTO con suscritos: un refresco durante el connect no se pierde
    if not suscritos:
        return
    # max_queue: con el defecto (16) websockets deja de leer el TCP y el servidor corta con 1013; acotado por
    # conexión para que un consumidor lento no crezca en memoria sin techo.
    async with websockets.connect(WS_URL, open_timeout=10, close_timeout=5, max_queue=MAX_QUEUE_FRAMES,
                                  max_size=MAX_SIZE_BYTES, ping_interval=WS_PING_INTERVAL_S,
                                  ping_timeout=WS_PING_TIMEOUT_S) as ws:
        _log(f"Conectado [{k[0]}#{k[1]}] a {WS_URL}, suscribiendo {len(suscritos)} tokens en trozos de {SUB_TROZO} "
             f"(agregando cada {FLUSH_INTERVALO_S:.0f}s)")
        ultimo = [time.time()]

        async def _altas_bajas():
            nonlocal ver
            await _suscribir_por_trozos(ws, sorted(suscritos), primero=True)
            while True:
                if estado["ver"] == ver:
                    await asyncio.sleep(1.0)
                    continue
                ver = estado["ver"]
                deseados = _grupos(estado["tokens_ult"]).get(k, set())
                if not deseados:
                    await ws.close()  # grupo sin mercados vivos: cerrar (main lo reabre cuando vuelva)
                    return
                altas, bajas = sorted(deseados - suscritos), sorted(suscritos - deseados)
                for trozo in _trozos(bajas):
                    await ws.send(json.dumps({"assets_ids": trozo, "operation": "unsubscribe"}))
                suscritos.difference_update(bajas)
                if altas:
                    suscritos.update(altas)
                    await _suscribir_por_trozos(ws, altas, primero=False)

        async def _vigia_silencio():
            while True:
                await asyncio.sleep(min(5.0, SILENCIO_MAX_S / 4))
                hueco = time.time() - ultimo[0]
                hm = estado.setdefault("hueco_max", {})
                hm[k] = max(hm.get(k, 0.0), hueco)
                if hueco > SILENCIO_MAX_S:
                    raise TimeoutError(f"{hueco:.0f}s sin mensajes (ni PONG) en [{k[0]}#{k[1]}]")

        async def _lector():
            # sin wait_for por mensaje (creaba una Task por mensaje a ~4.000 eventos/s)
            loads = json.loads
            async for raw in ws:
                ultimo[0] = time.time()
                if not raw or raw == "PONG":
                    continue
                try:
                    msg = loads(raw)
                except (json.JSONDecodeError, TypeError, ValueError):
                    continue
                estado["n"] += _acumular(estado["ag"], msg)  # lista (no-dict) se descarta, como antes

        tareas = [asyncio.create_task(c) for c in (_lector(), _mantener_ping(ws), _altas_bajas(), _vigia_silencio())]
        n0 = estado["n"]
        try:
            # la primera que termine (lector por cierre, vigía por silencio, error en altas/bajas) cierra la conexión
            hechas, _ = await asyncio.wait(tareas, return_when=asyncio.FIRST_COMPLETED)
        finally:
            for t in tareas:
                t.cancel()
            await asyncio.gather(*tareas, return_exceptions=True)
        for t in hechas:
            if not t.cancelled() and t.exception() is not None:
                raise t.exception()
        if ws.close_code not in (None, 1000):  # cierre por keepalive/servidor sin excepción: es una caída
            raise ConnectionError(f"cerrada con código {ws.close_code} {getattr(ws, 'close_reason', '')}")
        _log(f"conexión cerrada [{k[0]}#{k[1]}] (~{estado['n'] - n0} eventos de todas las conexiones mientras vivió)")


def _espera_reintento(fallos: int, e=None) -> float:
    """Backoff exponencial con jitter ×[0,5-1,5]; más largo si el servidor rechaza el handshake por 429."""
    st = getattr(getattr(e, "response", None), "status_code", None)
    if st == 429:
        base = min(BACKOFF_429_MAX_S, BACKOFF_429_BASE_S * 2 ** max(fallos - 1, 0))
    else:
        base = min(BACKOFF_MAX_S, RECONNECT_ESPERA_S * 2 ** max(fallos - 1, 0))
    return base * random.uniform(0.5, 1.5)


async def _sesion(k, estado: dict, retraso: float = 0.0) -> None:
    """Mantiene viva la conexión del grupo k; termina cuando el grupo ya no tiene mercados vivos."""
    await asyncio.sleep(retraso)  # apertura escalonada (ver main)
    fallos = 0
    while _grupos(estado["tokens_ult"]).get(k):
        t0, err = time.time(), None
        try:
            await _correr_una_conexion(k, estado)
        except (websockets.exceptions.ConnectionClosed, websockets.exceptions.InvalidStatus,
                OSError, asyncio.TimeoutError) as e:
            err = e
            _log(f"Conexión perdida [{k[0]}#{k[1]}] ({type(e).__name__}: {e})")
        except Exception as e:
            err = e
            _log(f"Error inesperado [{k[0]}#{k[1]}] ({type(e).__name__}: {e})")
        if err is not None:
            estado["caidas"] += 1
        fallos = 1 if time.time() - t0 > 60 else fallos + 1  # una conexión que vivió >60 s reinicia el backoff
        await asyncio.sleep(_espera_reintento(fallos, err))


async def _flusher(estado: dict) -> None:
    while True:
        await asyncio.sleep(FLUSH_INTERVALO_S)
        ag, estado["ag"] = estado["ag"], {}
        f = estado["flush_en_curso"] = asyncio.ensure_future(
            asyncio.to_thread(_flush_agregados, ag, dict(estado["tokens"])))
        try:
            estado["filas"] += await asyncio.shield(f)  # si cancelan al flusher, el flush sigue y main lo espera
            estado["flush_en_curso"] = None
        except asyncio.CancelledError:
            raise
        except Exception as e:
            estado["flush_en_curso"] = None
            _log(f"flush falló ({type(e).__name__}: {e}) — {len(ag)} filas-resumen perdidas")


async def main() -> None:
    DIR_SHADOW.mkdir(parents=True, exist_ok=True)
    estado = {"ag": {}, "tokens": {}, "tokens_ult": {}, "ver": 0, "n": 0, "filas": 0, "caidas": 0,
              "flush_en_curso": None, "hueco_max": {}}
    sesiones: dict = {}
    flusher = asyncio.create_task(_flusher(estado))
    t_log = 0.0
    try:
        while True:
            try:
                nuevos = await asyncio.to_thread(_tokens_activos)  # gamma FUERA del bucle (y casi siempre de caché)
            except Exception as e:
                _log(f"universo: error ({type(e).__name__}: {e})")
                nuevos = {}
            if nuevos:
                # mapa = este refresco + el anterior: las filas de la ventana en curso de un token recién dado de
                # baja siguen atribuyéndose; lo vencido sale en el refresco siguiente.
                estado["tokens"] = {**estado["tokens_ult"], **nuevos}
                estado["tokens_ult"] = nuevos
                estado["ver"] += 1
                i = 0
                for k in _grupos(nuevos):
                    if k not in sesiones or sesiones[k].done():
                        sesiones[k] = asyncio.create_task(_sesion(k, estado, retraso=i * ESCALON_APERTURA_S))
                        i += 1
            else:
                _log("universo activo vacío (sin mercados abiertos ahora) — reintentando en breve")
            if time.time() - t_log >= 300:
                vivas = sum(1 for t in sesiones.values() if not t.done())
                _log(f"estado: {vivas} conexiones, {len(_grupos(estado['tokens_ult']))} grupos, "
                     f"{sum(len(v) for v in _grupos(estado['tokens_ult']).values())} tokens; acumulado {estado['n']} "
                     f"eventos, {estado['filas']} filas-resumen, {estado['caidas']} caídas; hueco máx. por grupo (s) "
                     f"{ {f'{a}#{b}': round(v) for (a, b), v in sorted(estado['hueco_max'].items())} }")
                t_log = time.time()
                estado["hueco_max"] = {}  # hueco máx. por periodo de 300 s (y fuera los grupos expirados)
            await asyncio.sleep(REFRESCO_UNIVERSO_S if nuevos else RECONNECT_ESPERA_S)
    finally:
        for t in [flusher, *sesiones.values()]:
            t.cancel()
        await asyncio.gather(flusher, *sesiones.values(), return_exceptions=True)
        f = estado["flush_en_curso"]
        if f is not None:  # flush cancelado a medias (o terminado sin contar): esperarlo y sumar sus filas
            try:
                estado["filas"] += await f  # el flush en curso termina antes del final
            except Exception as e:
                _log(f"flush en curso falló al cerrar ({type(e).__name__}: {e})")
        try:
            estado["filas"] += _flush_agregados(estado["ag"], estado["tokens"])  # no perder la ventana parcial
        except Exception as e:
            _log(f"flush final falló ({type(e).__name__}: {e}) — {len(estado['ag'])} filas-resumen perdidas")


if __name__ == "__main__":
    asyncio.run(main())
