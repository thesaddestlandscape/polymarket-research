#!/usr/bin/env python3
"""
fetch_chainlink_prices.py — Captura continua de precios Chainlink vía el
websocket público de Polymarket (RTDS), solo lectura.

Motivo (20-Jul, investigación de las 13 roturas de garantía en
nested_arb_sim.csv): la fuente de resolución OFICIAL de los mercados
Up/Down de Polymarket es Chainlink (`resolutionSource` en gamma-api, p.ej.
https://data.chain.link/streams/btc-usd), NO Binance/Kraken (que es lo que
usa fetch_binance_klines.py). nested_arb_scanner.py estima o_inner/o_outer
con nuestros propios klines Binance/Kraken -- cuando el gap real entre
ambas aperturas es pequeño, el ruido normal Binance-vs-Chainlink basta
para invertir el orden percibido, hacer que se compre el combo equivocado,
y romper una garantía que en teoría es matemáticamente segura. Las 13
roturas medidas tenían el patrón exacto de este fallo (las 13 con AMBAS
patas perdiendo a la vez, imposible bajo el teorema si o_inner/o_outer son
correctos). Ver memoria idea_nested_arb_garantia_causa_chainlink_20jul.

Petición explícita de Javi (20-Jul): trackear Chainlink SIEMPRE, como
parte del pipeline diario -- no solo para arreglar nested_arb, sino para
tener presente la fuente de resolución oficial en general.

Fuente: Real-Time Data Socket de Polymarket (wss://ws-live-data.polymarket.com),
topic "crypto_prices_chainlink", sin autenticación. Mismo feed que Polymarket
expone también en Binance (crypto_prices_binance) -- este script solo pide
Chainlink porque Binance ya lo cubre fetch_binance_klines.py.

Salida: data/prices/chainlink_YYYY-MM-DD.csv (rota a medianoche UTC),
columnas timestamp_utc,asset,price_usd,ws_timestamp_ms,source -- mismo
espíritu que data/prices/YYYY-MM-DD.csv pero de una fuente distinta, no
se fusiona con ese fichero (evita mezclar/confundir qué precio viene de
dónde; cualquier consumidor que quiera Chainlink específicamente lee este
fichero explícitamente).

Corre en screen propio (igual que pfinish):
  screen -dmS chainlink bash -c "cd /root/polymarket-research && .venv/bin/python fetch_chainlink_prices.py >> logs/chainlink.log 2>&1"
"""

import asyncio
import csv
import json
import os
import threading
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import websockets

REPO = Path(__file__).resolve().parent
DIR_PRICES = REPO / "data" / "prices"

WS_URL = "wss://ws-live-data.polymarket.com"
SIMBOLOS = ["btc/usd", "eth/usd", "sol/usd", "xrp/usd", "doge/usd", "bnb/usd"]
# doge/bnb añadidos 28-Jul (diseño resolution_sniper_observer.py, P29/idea
# wallet_0bba): el topic bruto YA los trae (comentario en _correr_una_conexion),
# solo faltaba suscribirlos aquí -- coste marginal cero, mismo websocket.
PING_INTERVAL_S = 5
RECONNECT_ESPERA_S = 5
RECV_TIMEOUT_S = 30  # 28-Jul: bug real encontrado -- sin timeout, una conexión
# que muere en silencio (sin frame de cierre, TCP colgado) deja `async for raw
# in ws` bloqueado para siempre: el proceso sigue "vivo" pero no escribe nada,
# sin lanzar ninguna excepción que el bucle de reconexión de main() pudiera
# capturar. Confirmado en vivo: chainlink_2026-07-28.csv se congeló a las
# 16:08:37Z, el log se quedó sin ninguna línea nueva (ni ticks ni error), y
# nada del pipeline lo detectó hasta que resolution_sniper_observer.py (nuevo)
# encontró chainlink_price vacío. A ~4 ticks/s agregados, 30s sin ningún
# mensaje ya es anómalo -- fuerza un TimeoutError que main() ya captura y
# reconecta.

_SYMBOL_A_ASSET = {s: s.split("/")[0].upper() for s in SIMBOLOS}


def _log(msg: str) -> None:
    ts = datetime.now(timezone.utc).isoformat(timespec="seconds")
    print(f"[{ts}] {msg}", flush=True)


def _archivo_hoy() -> Path:
    fecha = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    return DIR_PRICES / f"chainlink_{fecha}.csv"


# 24-Sep: epoch del último tick escrito DESDE RTDS (informativo desde el 02-Dic).
ULTIMO_TICK_RTDS_TS = 0.0

# 02-Dic (incidente RTDS -> PolyBolt, OK Javi): desde ~30-Nov 13:49Z RTDS responde
# 400 "Price topics moved to PolyBolt" y ya no da ticks. El hilo de PolyBolt (mismo
# proceso fetchers_fase0.py) escribe aquí los ticks `price.crypto` provider=chainlink
# con source=chainlink: verificado 29-Nov en las 6 monedas, valor IDÉNTICO al tick
# RTDS del mismo ws_timestamp (|d| ~1e-11 bps, error de coma flotante; NO es la media
# [t-32,t-3] s: contra ella 1,0-1,6 bps), 1 tick/s, ws_timestamp en segundos enteros,
# recepción ~200 ms antes que RTDS. Informe: datalogs/exp5bis_27nov/paso3/
# sesgo_motor_29nov/INCIDENTE_RTDS_POLYBOLT_2dic.md.
# REGLA ANTI-DUPLICADOS (las dos fuentes pueden convivir si RTDS volviera): por activo
# solo se escribe un tick con ws_timestamp_ms ESTRICTAMENTE mayor que el último escrito
# (gana la fuente que llega primero; el valor es el mismo). Así el CSV queda, por activo,
# en orden de ws_timestamp y sin (asset, ws_timestamp) repetidos. Tras un reinicio el
# último ws_timestamp por activo se recupera de la cola del CSV de hoy (y de ayer).
_LOCK_ESCRITURA = threading.Lock()
_ULTIMO_WS_TS: dict | None = None
_COLA_BYTES = 262144  # ~8 min de las 6 monedas


def _cargar_ultimos_ws_ts() -> dict:
    ult: dict = {}
    hoy = datetime.now(timezone.utc)
    for d in (hoy - timedelta(days=1), hoy):
        archivo = DIR_PRICES / f"chainlink_{d:%Y-%m-%d}.csv"
        try:
            with open(archivo, "rb") as fh:
                fh.seek(0, 2)
                fh.seek(max(0, fh.tell() - _COLA_BYTES))
                lineas = fh.read().decode("utf-8", "replace").splitlines()[1:]
        except OSError:
            continue
        for linea in lineas:
            c = linea.split(",")
            if len(c) != 5 or c[4].strip() != "chainlink":
                continue
            try:
                ws = int(float(c[3]))
            except ValueError:
                continue
            if ws > ult.get(c[1], 0):
                ult[c[1]] = ws
    return ult


def _escribir_tick(asset: str, price: float, ws_ts_ms: int, source: str = "chainlink") -> bool:
    """Devuelve True si escribió la fila (False = duplicado/antiguo o ws_ts inválido)."""
    global _ULTIMO_WS_TS
    try:
        ws_ts_ms = int(ws_ts_ms)
    except (TypeError, ValueError):
        return False
    with _LOCK_ESCRITURA:
        if _ULTIMO_WS_TS is None:
            _ULTIMO_WS_TS = _cargar_ultimos_ws_ts()
        if ws_ts_ms <= _ULTIMO_WS_TS.get(asset, 0):
            return False
        _escribir_fila(asset, price, ws_ts_ms, source)
        _ULTIMO_WS_TS[asset] = ws_ts_ms
        return True


def _escribir_fila(asset: str, price: float, ws_ts_ms: int, source: str) -> None:
    """Abre-escribe-cierra en CADA tick (22-Jul, bug fix -- ver memoria
    idea_bug_chainlink_fd_huerfano_git_22jul). Antes mantenía un file handle
    abierto entre ticks (reabierto solo al detectar rotación de día por
    nombre de fichero) -- pero run_slow.sh commitea/hace pull --rebase sobre
    data/prices/*.csv cada ~11min, y esa operación de git puede REEMPLAZAR
    el fichero en disco (nuevo inodo). El handle ya abierto sigue "escribiendo
    con éxito" en el inodo viejo, ahora huérfano (sin entrada de directorio) --
    cero errores en el log, pero el fichero visible en disco deja de crecer
    para siempre. Confirmado 22-Jul: chainlink_2026-07-22.csv se congeló a
    las 00:06:46Z, exactamente cuando 2 commits "ciclo slow" tocaron ese
    fichero a las 00:06Z/00:17Z, pese a 14.500+ ticks recibidos después según
    el log. A ~4 ticks/s el coste de abrir+cerrar por tick es insignificante
    y elimina la clase de bug entera (no hace falta detectar la rotación de
    fichero de ninguna manera especial, open('a') ya crea el fichero correcto
    del día actual cada vez)."""
    archivo = _archivo_hoy()
    with open(archivo, "a", newline="", encoding="utf-8") as f:
        # nuevo se decide por la posición REAL del fd ya abierto (f.tell()
        # en modo append = tamaño del fichero), no por un archivo.exists()
        # previo (22-Jul, code-review: ese check-then-open tenía una
        # ventana TOCTOU real -- confirmado con strace que git usa
        # unlink()+open(O_CREAT|O_EXCL), no rename atómico, así que
        # .exists() podía ver False justo cuando run_slow.sh está
        # reemplazando el fichero, escribiendo una cabecera duplicada en
        # medio del CSV). Preguntarle al propio fd elimina la carrera.
        nuevo = f.tell() == 0
        w = csv.writer(f)
        if nuevo:
            w.writerow(["timestamp_utc", "asset", "price_usd", "ws_timestamp_ms", "source"])
        ts = datetime.now(timezone.utc).isoformat(timespec="milliseconds")
        w.writerow([ts, asset, price, ws_ts_ms, source])


async def _mantener_ping(ws):
    try:
        while True:
            await asyncio.sleep(PING_INTERVAL_S)
            await ws.send("PING")
    except (asyncio.CancelledError, websockets.exceptions.ConnectionClosed):
        pass


async def _correr_una_conexion() -> None:
    async with websockets.connect(WS_URL, open_timeout=10, close_timeout=5) as ws:
        # El campo "filters" documentado no funciona en la práctica (probado
        # 20-Jul: con o sin él, con string u objeto, la suscripción se queda
        # muda) -- se suscribe al topic entero (trae BTC/ETH/SOL/XRP/BNB/DOGE/...)
        # y se filtra por símbolo del lado cliente en el bucle de abajo.
        sub = {
            "action": "subscribe",
            "subscriptions": [
                {"topic": "crypto_prices_chainlink", "type": "update"},
            ],
        }
        await ws.send(json.dumps(sub))
        _log(f"Conectado a {WS_URL}, suscrito a {SIMBOLOS}")
        ping_task = asyncio.create_task(_mantener_ping(ws))
        n_ticks = 0
        try:
            while True:
                raw = await asyncio.wait_for(ws.recv(), timeout=RECV_TIMEOUT_S)
                try:
                    msg = json.loads(raw)
                except (json.JSONDecodeError, TypeError):
                    continue
                if msg.get("statusCode") is not None and str(msg.get("statusCode")) != "200":
                    raise _RechazoRTDS(msg)
                if msg.get("topic") != "crypto_prices_chainlink":
                    continue
                payload = msg.get("payload") or {}
                symbol = payload.get("symbol")
                asset = _SYMBOL_A_ASSET.get(symbol)
                if not asset:
                    continue
                try:
                    price = float(payload.get("value"))
                except (TypeError, ValueError):
                    continue
                ws_ts_ms = payload.get("timestamp") or msg.get("timestamp")
                _escribir_tick(asset, price, ws_ts_ms)
                global ULTIMO_TICK_RTDS_TS
                ULTIMO_TICK_RTDS_TS = time.time()
                _rtds_recuperado()
                n_ticks += 1
                if n_ticks % 500 == 0:
                    _log(f"{n_ticks} ticks recibidos en esta conexión")
        finally:
            ping_task.cancel()


# 02-Dic: RTDS rechaza el topic con {"statusCode":400,"body":{"message":"Price topics
# moved to PolyBolt ..."}}. Antes se ignoraba (no tiene `topic`) y se reconectaba cada
# 30 s en silencio. Ahora: fallo RUIDOSO (log + Telegram con latch por CAUSA, sin ids ni
# valores variables en la clave) y espera larga. Los ticks Chainlink llegan por PolyBolt
# (fetch_polybolt_prices.py); este hilo sigue intentándolo cada 5 min por si RTDS vuelve.
ESPERA_RECHAZO_S = 300
# Latch PERSISTENTE (3-Dic): en memoria se perdía en cada reinicio de la screen fetchers (watchdog) y el
# aviso se repetía por Telegram en cada reinicio. Estado en disco: {"causa": str|null}.
LATCH_PATH = REPO / "data" / "live" / "rtds_chainlink_latch.json"


def _leer_latch() -> str | None:
    try:
        return json.loads(LATCH_PATH.read_text()).get("causa")
    except Exception:
        return None


def _guardar_latch(causa: str | None) -> None:
    try:
        tmp = LATCH_PATH.with_name(LATCH_PATH.name + f".{os.getpid()}.part")
        tmp.write_text(json.dumps({"causa": causa, "ts": datetime.now(timezone.utc).isoformat()}))
        os.replace(tmp, LATCH_PATH)
    except Exception as e:
        _log(f"(no se pudo guardar el latch RTDS: {e})")


_latch_causa: str | None = _leer_latch()


class _RechazoRTDS(Exception):
    def __init__(self, msg: dict):
        body = msg.get("body") if isinstance(msg.get("body"), dict) else {}
        self.status = str(msg.get("statusCode"))
        self.texto = str(body.get("message") or msg)[:300]
        self.causa = "rtds_movido_polybolt" if "polybolt" in self.texto.lower() else f"rtds_status_{self.status}"
        super().__init__(f"{self.status}: {self.texto}")


def _avisar(texto: str) -> None:
    try:
        from shadow_digest import enviar_telegram
        enviar_telegram(texto)
    except Exception as e:
        _log(f"(no se pudo avisar por Telegram: {e})")


def _rechazo(e: "_RechazoRTDS") -> None:
    global _latch_causa
    _log(f"🚨 RTDS rechaza crypto_prices_chainlink ({e.status}): {e.texto} -- "
         f"Chainlink llega por PolyBolt (fetch_polybolt_prices, source=chainlink); reintento en {ESPERA_RECHAZO_S}s")
    if _latch_causa != e.causa:
        _latch_causa = e.causa
        _guardar_latch(_latch_causa)
        _avisar(f"🚨 RTDS Chainlink rechazado ({e.causa}, status {e.status}): {e.texto[:160]}. "
                f"chainlink_*.csv se alimenta de PolyBolt provider=chainlink; vigía: vigia_chainlink_fuente_real.py.")


def _rtds_recuperado() -> None:
    global _latch_causa
    if _latch_causa is not None:
        _log(f"✅ RTDS vuelve a dar ticks Chainlink (causa previa {_latch_causa})")
        _avisar(f"✅ RTDS Chainlink vuelve a dar ticks (causa previa {_latch_causa}). Dedup por ws_timestamp con PolyBolt activo.")
        _latch_causa = None
        _guardar_latch(None)


async def main() -> None:
    DIR_PRICES.mkdir(parents=True, exist_ok=True)
    while True:
        espera = RECONNECT_ESPERA_S
        try:
            await _correr_una_conexion()
        except _RechazoRTDS as e:
            _rechazo(e)
            espera = ESPERA_RECHAZO_S
        except (websockets.exceptions.ConnectionClosed, OSError, asyncio.TimeoutError) as e:
            _log(f"Conexión perdida ({type(e).__name__}: {e}) — reintentando en {RECONNECT_ESPERA_S}s")
        except Exception as e:
            _log(f"Error inesperado ({type(e).__name__}: {e}) — reintentando en {RECONNECT_ESPERA_S}s")
        await asyncio.sleep(espera)


if __name__ == "__main__":
    asyncio.run(main())
