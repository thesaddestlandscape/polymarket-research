#!/usr/bin/env python3
"""
fetchers_fase0.py — Consolida 4 fetchers de datos externos (ninguno ejecuta
dinero real, ninguno decide nada) en UN SOLO proceso, cada uno en su propio
hilo daemon ejecutando su main() EXISTENTE SIN MODIFICAR NINGUNA LÍNEA de
los 4 ficheros originales. Mismo patrón exacto que observadores_fase0.py
(05-Ago, 10 observadores fusionados) — ver ese fichero para el razonamiento
completo de por qué fusionar procesos es la mitigación real de CPU
sobresuscrita cuando no hay presupuesto para subir el VPS.

Origen (07-Ago, petición explícita Javi: "consolidación de más procesos"
tras el barrido de salud de la sesión, load5=8.46-9.61 en 2 cores, ratio
4.2-4.8x sobre el umbral 3.0x). Estos 4 (chainlink, liqs, libroambos,
polyactivity) son la siguiente familia más segura de fusionar: puro fetch
de datos externos (websocket o polling HTTP), ninguno lee `pares_permitidos_live`
ni llama nada de live_trade.py que ordene, ninguno tiene DRY_RUN=False.

Diferencia con observadores_fase0.py: 3 de los 4 (chainlink, liqs,
polyactivity) tienen `async def main()` sobre websockets — se lanzan en su
hilo vía `asyncio.run(mod.main())`, que crea un event loop propio y aislado
por hilo (patrón estándar, cada asyncio loop vive confinado a su hilo). El
4º (libroambos) es `def main()` síncrono con su propio time.sleep — se
lanza igual que los 10 de observadores_fase0.py.

Verificado ANTES de fusionar (AST, no solo grep): los 4 módulos NO ejecutan
ningún trabajo real a nivel de módulo, solo definiciones y asignaciones de
constantes — import estático seguro.

NO cambia ninguna fuente, fichero de salida, ni columna de ninguno de los
4 — solo el proceso que los ejecuta. Verificar tras desplegar que los 4
ficheros de salida (data/prices/chainlink_*.csv, data/shadow/bybit_liquidations_state.json,
data/shadow/libro_ambos_lados_*.csv, data/shadow/polymarket_activity_*.csv)
siguen creciendo con la misma cadencia que antes de la fusión.

pipeline_watchdog.py::check_chainlink_fresh / check_polyactivity_fresh
apuntan ahora a la screen "fetchers" (antes "chainlink"/"polyactivity") —
un hilo colgado fuerza el reinicio del proceso entero, mismo trade-off ya
aceptado en observadores_fase0.py (pierde granularidad de reinicio
individual, gana menos procesos persistentes).

Corre en screen propia:
  screen -dmS fetchers bash -c "cd /root/polymarket-research && nice -n 10 .venv/bin/python fetchers_fase0.py >> logs/fetchers_fase0.log 2>&1"
"""
import asyncio
import ctypes
import sys
import threading
import time
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent
sys.path.insert(0, str(REPO))
LOGS = REPO / "logs"

# Imports ESTÁTICOS a propósito (ver observadores_fase0.py): verify_deploy.py
# detecta STALE siguiendo el cierre transitivo de imports por regex sobre el
# texto fuente -- con import estático, tocar cualquiera de los 4 SÍ marca
# esta screen como STALE hasta reiniciarla, igual que antes de la fusión.
import fetch_chainlink_prices
import fetch_bybit_liquidations
import fetch_libro_ambos_lados
import fetch_polymarket_activity_ws
import fetch_kalshi_btc  # 19-Ago: 5º fetcher, REST polling público sin
# auth, sync (mismo patrón que libroambos) -- ver idea_kalshi_lidera_binance_leadlag_19ago
# (renombrado de fetch_kalshi_btc15m.py el mismo día al extender a KXBTCD hourly)
import fetch_libro_book_ws  # 01-Sep: 6º fetcher, websocket oficial del CLOB
# (wss://ws-subscriptions-clob.polymarket.com/ws/market), push no polling --
# ver docstring del módulo (CLAUDE.md pt.21b propuesta #1, footprint pre-trade)
import fetch_polybolt_prices  # 24-Sep: 7º fetcher, PolyBolt (price.crypto + TWAP60
import fetch_binance_bookticker  # 24-Sep: 8º fetcher, bookTicker Binance a 100 ms (lead sobre Chainlink en BTC/ETH)
# oficial de resolución) -- sustituto de crypto_prices_chainlink de RTDS (legacy)
fetch_polybolt_prices.FALLBACK_CHAINLINK = True  # failover si RTDS Chainlink calla (ver el módulo)

# (modulo, fichero_log_propio -- EXACTO el que ya usaba pipeline_watchdog.SCREEN_RESTART,
#  nombre_funcion_log_a_reemplazar, es_async)
FETCHERS = [
    (fetch_chainlink_prices, "chainlink.log", "_log", True),
    (fetch_bybit_liquidations, "bybit_liquidations.log", "_log", True),
    (fetch_libro_ambos_lados, "libro_ambos_lados.log", "_log", False),
    (fetch_polymarket_activity_ws, "polymarket_activity.log", "_log", True),
    (fetch_kalshi_btc, "kalshi_btc15m.log", "_log", False),
    (fetch_libro_book_ws, "libro_book_ws.log", "_log", True),
    (fetch_polybolt_prices, "polybolt.log", "_log", True),
    # 24-Sep (Javi: adelantarse en BTC/ETH): mid bookTicker Binance a 100 ms -> datalogs, para medir
    # el lead de Binance sobre Chainlink y sobre los trades de Polymarket. Solo captura.
    (fetch_binance_bookticker, "binance_bookticker.log", "_log", True),
]


def _logger_dedicado(nombre_log: str):
    """Escribe directamente al fichero .log propio de ese fetcher, igual
    que antes cuando la screen redirigía su stdout ahí."""
    path = LOGS / nombre_log
    lock = threading.Lock()

    def _fn(msg, *extra) -> None:
        ts = datetime.now(timezone.utc).isoformat(timespec="seconds")
        linea = f"[{ts}] {msg}"
        if extra:
            linea += " " + " ".join(str(e) for e in extra)
        with lock:
            try:
                with open(path, "a", encoding="utf-8") as f:
                    f.write(linea + "\n")
            except Exception:
                pass  # nunca tumbar al fetcher por un fallo de logging
    return _fn


def _correr_fetcher(mod, nombre_log: str, nombre_fn_log: str, es_async: bool) -> None:
    """Bucle de supervisión: inyecta el logger dedicado y corre main() (o
    asyncio.run(main()) si es async). Si retorna o lanza (no debería --
    los 4 main() son bucles infinitos con su propio try/except interno de
    reconexión), reintenta a los 10s en vez de dejar el fetcher muerto en
    silencio."""
    nombre_modulo = mod.__name__
    setattr(mod, nombre_fn_log, _logger_dedicado(nombre_log))
    while True:
        try:
            print(f"[fetchers_fase0] arrancando {nombre_modulo} "
                  f"(log dedicado en logs/{nombre_log})", flush=True)
            if es_async:
                asyncio.run(mod.main())
            else:
                mod.main()
            print(f"[fetchers_fase0] ⚠️ {nombre_modulo}.main() retornó "
                  f"(inesperado, sus main() son bucles infinitos) -- reintenta en 10s", flush=True)
        except Exception as e:
            print(f"[fetchers_fase0] 🚨 {nombre_modulo} murió: "
                  f"{type(e).__name__}: {e} -- reintenta en 10s", flush=True)
        time.sleep(10)


# 3-Dic (fuga de la screen `fetchers`, ~100-150 MB/h hasta colgar hilos; informes/
# FUGA_FETCHERS_3dic.md): el heap Python está plano (tracemalloc) y crece la memoria NATIVA
# del hilo fetch_libro_book_ws. Causa: el umbral DINÁMICO de mmap de glibc -- al liberar un
# bloque grande mmapeado (buffer SSL de 256 KB por conexión de asyncio, fotos del libro
# de cientos de KB) glibc sube el umbral hasta 32 MB y los siguientes bloques grandes van
# al heap de la arena del HILO, que se fragmenta y no se devuelve. Fijar el umbral
# (mallopt M_MMAP_THRESHOLD, que además desactiva el ajuste dinámico) hace que todo bloque
# >=128 KB vaya y vuelva por mmap/munmap. malloc_trim cada 60 s, cinturón para lo pequeño.
# Medido aislado (harness 20-30 min): base +2,6 MB/min; umbral fijo ~+0,1-0,4 MB/min.
_M_MMAP_THRESHOLD = -3
_MMAP_THRESHOLD_BYTES = 128 * 1024
_LIBC = None


def _libc():
    global _LIBC
    if _LIBC is None:
        _LIBC = ctypes.CDLL("libc.so.6")
    return _LIBC


def _fijar_umbral_mmap() -> bool:
    """Llamar ANTES de arrancar los hilos. Fail-silent (devuelve False si no se pudo)."""
    try:
        return bool(_libc().mallopt(_M_MMAP_THRESHOLD, _MMAP_THRESHOLD_BYTES))
    except Exception:
        return False


def _devolver_memoria() -> None:
    """malloc_trim(0): devuelve al SO los huecos libres dentro de las arenas (glibc solo
    recorta la cima). ctypes suelta el GIL durante la llamada. Fail-silent."""
    try:
        _libc().malloc_trim(0)
    except Exception:
        pass


def main() -> int:
    LOGS.mkdir(parents=True, exist_ok=True)
    print(f"[fetchers_fase0] umbral mmap fijo {_MMAP_THRESHOLD_BYTES // 1024} KB: "
          f"{'OK' if _fijar_umbral_mmap() else 'NO aplicado'}", flush=True)
    print(f"[fetchers_fase0] arrancando {len(FETCHERS)} fetchers "
          f"en hilos separados (1 proceso, antes {len(FETCHERS)} procesos)", flush=True)
    hilos = {}
    for mod, nombre_log, nombre_fn_log, es_async in FETCHERS:
        t = threading.Thread(
            target=_correr_fetcher, args=(mod, nombre_log, nombre_fn_log, es_async),
            daemon=True, name=mod.__name__,
        )
        t.start()
        hilos[mod.__name__] = t
        time.sleep(1.0)  # arranque escalonado -- evita golpear las APIs externas a la vez

    print(f"[fetchers_fase0] {len(hilos)} hilos arrancados, supervisando cada 60s", flush=True)
    while True:
        time.sleep(60)
        _devolver_memoria()
        muertos = [n for n, h in hilos.items() if not h.is_alive()]
        if muertos:
            print(f"[fetchers_fase0] ⚠️ hilos no vivos (el supervisor interno de "
                  f"_correr_fetcher ya debería haberlos reintentado): {muertos}", flush=True)


if __name__ == "__main__":
    sys.exit(main() or 0)
