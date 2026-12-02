"""
fetch_polybolt_prices.py -- captura continua de PolyBolt (websocket nuevo de
Polymarket, 15-Sep-2026), solo lectura.

Motivo (24-Sep, aviso del vigía de actualizaciones + petición Javi):
- `price.crypto.twap` (ventana 60 s) es el precio de REFERENCIA con el que se
  resuelven los mercados up/down de cripto desde el cambio TWAP (07/14-Ago).
  Hasta hoy lo reconstruíamos a mano desde el feed spot de Chainlink; aquí
  llega el número oficial en tiempo real (1 punto/s por moneda) -- base para
  precierre/resolution sniper (dirección de resolución casi fijada a T-2s).
- RTDS pasa a "legacy" para precios: `crypto_prices_chainlink` (lo que usa
  fetch_chainlink_prices.py) se retirará "un mes después del SDK 0.11.0",
  sin fecha fija. `price.crypto` es su sustituto -- se captura en paralelo
  para poder migrar sin hueco. El topic `activity` sigue en RTDS (docs:
  "It has no PolyBolt channel"), el firehose no se toca.

Docs: https://docs.polymarket.com/api-reference/wss/polybolt
Auth con credenciales CLOB (data/live/.env). Solo suscripción, nunca opera.

Salida: data/prices/polybolt_YYYY-MM-DD.csv (gitignorado, ~70 MB/día),
columnas timestamp_utc,asset,canal,value,event_ts_ms,snapshot
  canal = spot (price.crypto) | twap60 (price.crypto.twap, window 60)
  snapshot = 1 para los puntos del snapshot de 2 min tras (re)suscribir
             (duplican lo ya capturado; deduplicar por asset,canal,event_ts_ms)

Corre como hilo dentro de fetchers_fase0.py (screen `fetchers`).
"""

import asyncio
import csv
import json
import random
import time
from datetime import datetime, timezone
from pathlib import Path

import websockets
from dotenv import dotenv_values

REPO = Path(__file__).resolve().parent
DIR_PRICES = REPO / "data" / "prices"
ENV = REPO / "data" / "live" / ".env"

WS_URL = "wss://ws-live-v2.polymarket.com/ws"
SIMBOLOS = ["btcusd", "ethusd", "solusd", "xrpusd", "dogeusd", "bnbusd"]
CANALES = {"price.crypto": "spot", "price.crypto.twap": "twap60"}
# 24-Sep: failover de Chainlink. 02-Dic (incidente RTDS -> PolyBolt, OK Javi): RTDS
# `crypto_prices_chainlink` responde 400 "moved to PolyBolt" desde ~30-Nov 13:49Z, así que
# este hilo es la FUENTE PRIMARIA de data/prices/chainlink_YYYY-MM-DD.csv: escribe los ticks
# `price.crypto` provider=chainlink con source=chainlink (verificado idéntico al tick RTDS
# del mismo ws_timestamp en las 6 monedas, ver fetch_chainlink_prices._escribir_tick, que
# además aplica la regla anti-duplicados por activo y ws_timestamp). El spot PYTH YA NO se
# escribe en ese CSV (antes source=polybolt_fallback: los lectores que no filtran `source`
# lo mezclaban como si fuera Chainlink); Pyth sigue solo en polybolt_*.csv.
# Solo se activa si fetchers_fase0 lo habilita (FALLBACK_CHAINLINK=True), nunca al
# ejecutar este módulo suelto.
FALLBACK_CHAINLINK = False
RECV_TIMEOUT_S = 30          # mismo criterio que fetch_chainlink_prices.py (cuelgue silencioso 28-Jul)
RECONNECT_ESPERA_S = 5
ESPERA_FALLO_DURO_S = 300    # 4001 auth / 4008 policy: docs "do not blindly reconnect"


def _log(msg: str) -> None:
    ts = datetime.now(timezone.utc).isoformat(timespec="seconds")
    print(f"[{ts}] {msg}", flush=True)


def _asset(symbol) -> str | None:
    if symbol in SIMBOLOS:
        return symbol[:-3].upper()
    return None


def _escribir(filas: list) -> None:
    """Abre-escribe-cierra por mensaje (ver _escribir_tick de
    fetch_chainlink_prices.py: un handle abierto puede quedar escribiendo en
    un inodo huérfano si otro proceso reemplaza el fichero)."""
    if not filas:
        return
    archivo = DIR_PRICES / f"polybolt_{datetime.now(timezone.utc):%Y-%m-%d}.csv"
    with open(archivo, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if f.tell() == 0:
            w.writerow(["timestamp_utc", "asset", "canal", "value", "event_ts_ms", "snapshot", "source"])
        w.writerows(filas)


def _filas_de(msg: dict) -> list:
    canal = CANALES.get(msg.get("channel"))
    payload = msg.get("payload")
    if not canal or not isinstance(payload, dict):
        return []
    ahora = datetime.now(timezone.utc).isoformat(timespec="milliseconds")
    snap = 1 if msg.get("snapshot") else 0
    # 30-Sep: `source` = proveedor del precio (changelog PolyBolt 29-Sep). En un snapshot
    # viene una vez por lote (payload); en un update, en el propio punto.
    src_lote = payload.get("source") or ""
    puntos = payload.get("data") if snap and isinstance(payload.get("data"), list) else [payload]
    filas = []
    for p in puntos:
        asset = _asset(p.get("symbol") or payload.get("symbol"))
        if not asset:
            continue
        v = p.get("full_accuracy_value") or p.get("value")
        try:
            v = float(v)
        except (TypeError, ValueError):
            continue
        src = p.get("source") or src_lote
        _vigilar_proveedor(canal, asset, src)
        filas.append([ahora, asset, canal, v, p.get("timestamp"), snap, src])
    return filas


# 30-Sep (hallazgo real): el canal `price.crypto` (nuestro "spot") lo sirve PYTH, no
# Chainlink -- el código lo daba por "el mismo precio que Chainlink" (0 % de coincidencias
# exactas en 4 días, mediana 0,2-0,5 bps, máx 45 bps). `price.crypto.twap` ("twap60") SÍ es
# Chainlink y es con lo que se valida la resolución. Se vigila el proveedor por (canal,
# activo): aviso si no es el esperado o si cambia (puede cambiar entre conexiones).
# 02-Oct: el spot se pide con los dos proveedores fijados (ver la suscripción). Si PolyBolt
# no tiene el fijado, sirve el de por defecto ("fallback to default"): por eso, además de
# avisar de un proveedor inesperado, se vigila que llegue pyth de cada activo.
PROVEEDORES_SPOT = ("pyth", "chainlink")
PROVEEDOR_ESPERADO = {"spot": set(PROVEEDORES_SPOT), "twap60": {"chainlink"}}
PYTH_CALLADO_S = 120
_proveedor_aviso_ts: dict = {}
_ultimo_pyth: dict = {}
_t_conexion = time.time()


def _aviso_limitado(clave, txt: str, telegram: str) -> None:
    _log(f"⚠️ {txt}")
    if time.time() - _proveedor_aviso_ts.get(clave, 0.0) >= 3600:   # máx. 1 Telegram/hora por clave
        _proveedor_aviso_ts[clave] = time.time()
        _avisar(telegram)


def _vigilar_proveedor(canal: str, asset: str, src: str) -> None:
    if not src:
        return
    ahora = time.time()
    if canal == "spot" and src == "pyth":
        _ultimo_pyth[asset] = ahora
    if src not in PROVEEDOR_ESPERADO.get(canal, ()):
        txt = f"PolyBolt {canal} {asset}: proveedor inesperado {src} (esperado {sorted(PROVEEDOR_ESPERADO.get(canal, ()))})"
        if canal == "twap60":
            _aviso_limitado((canal, asset, "src"), txt, f"🚨 {txt}. El twap60 valida la resolución: revisar YA.")
        else:
            _aviso_limitado((canal, asset, "src"), txt, f"⚠️ {txt}.")
    if canal == "spot" and ahora - max(_ultimo_pyth.get(asset, 0.0), _t_conexion) > PYTH_CALLADO_S:
        txt = f"PolyBolt spot {asset}: sin filas pyth {PYTH_CALLADO_S}s pese a pedirlo (provider=pyth)"
        _aviso_limitado(("spot", asset, "pyth"), txt,
                        f"⚠️ {txt}. Sin pyth: el método TWAP solo-PolyBolt queda sin entrada "
                        f"(chainlink_*.csv no depende de pyth).")


def _avisar(texto: str) -> None:
    try:
        from shadow_digest import enviar_telegram
        enviar_telegram(texto)
    except Exception as e:
        _log(f"(no se pudo avisar por Telegram: {e})")


def _failover_chainlink(filas: list) -> int:
    """Escribe en chainlink_*.csv los ticks spot provider=chainlink de `filas` (updates y
    puntos de snapshot: estos rellenan el hueco de una reconexión; la regla anti-duplicados
    de fcp._escribir_tick descarta los ya escritos). Nunca escribe pyth ni twap60.
    Devuelve cuántas filas escribió.
    Semántica (medida 02-Dic con 29-Nov, 6 monedas, ~85 k ticks/moneda): el tick chainlink de
    PolyBolt = tick RTDS del mismo ws_timestamp (|d| ~1e-11 bps); contra la media RTDS de
    [t-32, t-3] s, 1,0-1,6 bps. El comportamiento del 02-Oct (serie = media de ~35 s) NO está
    presente hoy; vigia_chainlink_fuente_real.py comprueba cada 5 min que la media [e-62, e-3]
    de estos ticks reproduce el twap60 oficial (si PolyBolt volviera a servir medias, salta)."""
    import fetch_chainlink_prices as fcp
    n = 0
    puntos = [f for f in filas if f[2] == "spot" and f[6] == "chainlink"]
    try:
        puntos.sort(key=lambda f: int(f[4]))
    except (TypeError, ValueError):
        pass  # un ws_ts inválido lo descarta _escribir_tick
    for _, asset, _canal, v, ev_ts, _snap, _src in puntos:
        if fcp._escribir_tick(asset, v, ev_ts, source="chainlink"):
            n += 1
    return n


class _FalloDuro(Exception):
    pass


async def _correr_una_conexion(cred: dict) -> None:
    async with websockets.connect(WS_URL, open_timeout=10, close_timeout=5,
                                  ping_interval=None) as ws:  # el servidor hace ping cada 25 s; la lib responde pong sola
        await ws.send(json.dumps({"op": "auth", "rid": "a1", "auth": cred}))
        resp = json.loads(await asyncio.wait_for(ws.recv(), timeout=10))
        if resp.get("op") != "authed":
            raise _FalloDuro(f"auth rechazada: {str(resp)[:200]}")
        # 02-Oct: el proveedor por defecto del spot pasó de pyth a chainlink (serie = media de
        # [t-32, t-3] s de los ticks Chainlink, no un spot). `filter.provider` (changelog 29-Sep)
        # fija cada proveedor; se piden LOS DOS y se distinguen por la columna `source`:
        # pyth = nivel en tiempo real (~0,2 s), chainlink = medias exactas del oráculo.
        subs = [{"channel": "price.crypto", "filter": {"symbol": s, "provider": prov}}
                for s in SIMBOLOS for prov in PROVEEDORES_SPOT]
        subs += [{"channel": "price.crypto.twap", "filter": {"symbol": s, "window_seconds": 60}}
                 for s in SIMBOLOS]
        await ws.send(json.dumps({"op": "subscribe", "rid": "s1", "subscriptions": subs}))
        global _t_conexion
        _t_conexion = time.time()
        _log(f"Conectado a {WS_URL}, suscrito a {len(subs)} (canal,símbolo)")
        n = 0
        while True:
            raw = await asyncio.wait_for(ws.recv(), timeout=RECV_TIMEOUT_S)
            try:
                msg = json.loads(raw)
            except (json.JSONDecodeError, TypeError):
                continue
            if msg.get("op") == "error":
                _log(f"error del servidor: {str(msg)[:300]}")
                continue
            if msg.get("dropped"):
                _log(f"⚠️ el servidor reporta {msg['dropped']} frames perdidos en {msg.get('channel')}")
            filas = _filas_de(msg)
            _escribir(filas)
            if FALLBACK_CHAINLINK and filas:
                _failover_chainlink(filas)
            n += 1
            if n % 5000 == 0:
                _log(f"{n} mensajes en esta conexión")


async def main() -> None:
    DIR_PRICES.mkdir(parents=True, exist_ok=True)
    while True:
        espera = RECONNECT_ESPERA_S
        try:
            e = dotenv_values(ENV)
            cred = {"apiKey": e.get("POLY_API_KEY"), "secret": e.get("POLY_API_SECRET"),
                    "passphrase": e.get("POLY_API_PASSPHRASE")}
            if not all(cred.values()):
                raise _FalloDuro("faltan credenciales CLOB en data/live/.env")
            await _correr_una_conexion(cred)
        except _FalloDuro as ex:
            _log(f"🚨 {ex} -- reintento en {ESPERA_FALLO_DURO_S}s")
            espera = ESPERA_FALLO_DURO_S
        except websockets.exceptions.ConnectionClosed as ex:
            code = getattr(ex.rcvd, "code", None) if getattr(ex, "rcvd", None) else None
            if code in (4001, 4008):
                _log(f"🚨 cierre {code} (auth/policy) -- no se reconecta a ciegas, espera {ESPERA_FALLO_DURO_S}s")
                espera = ESPERA_FALLO_DURO_S
            elif code == 4003:
                espera = random.uniform(0, 10)  # server draining: docs piden 0-10 s uniforme
                _log(f"cierre 4003 (server draining) -- reconexión en {espera:.1f}s")
            else:
                _log(f"Conexión cerrada ({code}: {ex}) -- reintentando en {espera}s")
        except (OSError, asyncio.TimeoutError) as ex:
            _log(f"Conexión perdida ({type(ex).__name__}: {ex}) -- reintentando en {espera}s")
        except Exception as ex:
            _log(f"Error inesperado ({type(ex).__name__}: {ex}) -- reintentando en {espera}s")
        await asyncio.sleep(espera)


if __name__ == "__main__":
    asyncio.run(main())
