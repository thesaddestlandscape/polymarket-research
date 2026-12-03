#!/usr/bin/env python3
"""libro_estado_ws.py -- estado del libro L2 en memoria por token, mantenido
por WebSocket del CLOB (canal market) con histórico corto de imbalance/mejor
bid-ask con TIMESTAMP EN MS, para poder preguntar "¿cómo estaba el libro en
el instante T?" (29-Sep, principio Javi: micro-latencia/detección rápida).

Motivo: gbm_late_imbalance_fase0 medía el libro por REST ~0,5-22 s DESPUÉS
de la señal (ciclo de predictions ~100 s + poll); aquí el libro se conoce en
todo momento y se consulta en el ms exacto de la señal.

Uso (desde otro módulo, mismo proceso):
    import libro_estado_ws as LE
    LE.iniciar(filtro_marcos=("15min",))          # idempotente
    LE.en(token_id, t_ms)  -> dict|None           # último estado con t<=t_ms
Solo lectura, sin órdenes. Universo = mercados abiertos de los marcos pedidos
(fetch_libro_ambos_lados._universo_activo), refrescado cada 30 s con
suscripciones incrementales (sin reconectar, sin huecos).

02-Oct, LECTOR EN PROCESO SEPARADO (OK Javi): dentro de la screen `observadores` (~60 hilos, nice 10, máquina a
load 8-11) el hilo que leía el socket se quedaba sin turno y el servidor cortaba (1013 "slow consumer" / ping
vencido): ~85 caídas/h, ~10 s de hueco cada una. Subir el hilo a nice 0 lo dejó en ~27/h; un lector aislado no cae
nunca. Ahora:
  - HIJO (`python libro_estado_ws.py --hijo`, nice 0, solo stdlib + websockets): lee el socket, parsea, mantiene el
    libro L2, muestrea cada MUESTREO_MS y manda lotes de registros compactos por stdout (tramas longitud+pickle).
    Un hilo emisor desacopla el envío: el socket se lee siempre aunque el padre vaya lento. Logs por stderr.
  - PADRE (este módulo importado): calcula el universo (REST) y los tokens on-demand (pedir) y se los manda al hijo
    por stdin; un hilo lector aplica los lotes a _HIST/_TOP/_TRADES. La API pública no cambia.
  - Si el padre muere, el hijo ve EOF en stdin y sale. Si el hijo muere, el padre lo relanza en 2 s.
  Se usa subprocess y no multiprocessing: spawn/forkserver reimportarían el __main__ del padre (observadores_fase0
  con ~100 módulos).
"""
import asyncio
import fcntl
import gzip
import io
import queue
import signal
import random
import requests
import collections
import json
import os
import pickle
import struct
import subprocess
import sys
import threading
import time
from bisect import bisect_right
from collections import deque
from time import monotonic as _mono, sleep as _sleep_real
from datetime import datetime, timedelta, timezone
from pathlib import Path

import websockets

REPO = Path(__file__).resolve().parent
sys.path.insert(0, str(REPO))

WS_URL = "wss://ws-subscriptions-clob.polymarket.com/ws/market"
REFRESCO_S = 30
HIST_MAX = 3000            # eventos por token (>= varios minutos a ritmo alto)
PING_S = 10.0             # PING de texto que exige el canal de mercado del CLOB
RECV_TIMEOUT_S = 0.25      # corto: las altas on-demand (pedir) se atienden en <=0,25 s
MUESTREO_MS = 100
SUB_TROZO, SUB_PAUSA_S = 20, 0.25   # alta de tokens en trozos (ver _una_sesion)
LOTE_S = 0.02              # el hijo agrupa registros y los manda cada 20 ms
# 05-Oct (Javi: hacer explotable el hueco Binance -> Polymarket como MAKER que cancela antes que el tomador retrasado
# 150 ms): registro de día completo en ms para simularlo. Lo escribe el HIJO (CPU propia, cero conexiones nuevas al
# CLOB): h = top del libro (hora del exchange, muestreo MUESTREO_MS), t = TODAS las operaciones, b = mid de Binance
# por hora de RECEPCIÓN (bookTicker spot no trae hora de evento; es el reloj con el que cancelaríamos), k = mapa
# token -> moneda/marco/mercado/cierre/lado. gz diario fuera de git, retención en comprimir_data_historica.sh.
REGISTRO_MS_DIR = Path(os.environ.get("LIBRO_WS_REGISTRO_DIR", "/root/polymarket-research-datalogs"))
LIBRO5_DIR = Path(os.environ.get("LIBRO5_DIR", "/mnt/HC_Volume_106538179/libro5_ms"))   # 17-Oct: en el volumen
# 05-Oct noche (misión "monetizar la ventana Binance -> Polymarket"): además del bookTicker (sin hora de evento),
# aggTrade trae T (hora de la operación) y E (hora del evento) del exchange -> t0 real y latencia de red por evento.
# x = aggTrade (T, símbolo, precio, cantidad, comprador_es_maker, E, recepción); q = top de Polymarket SIN muestrear
# (cada cambio de precio o tamaño del mejor bid/ask, hora del exchange + recepción; t también lleva recepción): t1/t2 al ms. El top muestreado (h) se mantiene.
_SIMB_BN = ("btcusdt", "ethusdt", "solusdt", "xrpusdt", "dogeusdt", "bnbusdt")
BINANCE_WS = os.environ.get("BINANCE_WS_URL") or ("wss://stream.binance.com:9443/stream?streams=" + "/".join(
    [f"{s}@bookTicker" for s in _SIMB_BN] + [f"{s}@aggTrade" for s in _SIMB_BN]))   # BINANCE_WS_URL: solo pruebas en dev (servidor falso)
# 09-Nov (FASE 1 captura independiente, DISENO_CAPTURA_INDEPENDIENTE_L2_09nov.md): el registro Binance vive ahora en el proceso `bnreg` (binance_registro_ms.py). Este hijo CONSERVA el
# codigo pero queda en RESERVA: solo escribe Binance si consigue el mismo flock que bnreg (un solo escritor). Con bnreg vivo no escribe; si bnreg cae, asume en <=5 s. Marcha atras sin
# redeploy: borrar BNREG_HABILITADO (bnreg suelta el lock y el hijo asume).
# Retorno a bnreg: si bnreg vuelve y escribe estado `espera_lock` en su latido (binance_registro_estado.json, fresco <10 s) durante >=BNREG_CEDE_S (30 s de histeresis), el hijo que asumio CEDE el lock
# (cierra su socket Binance, suelta el flock, espera 10 s para que bnreg lo tome) UNA sola vez por episodio de cobertura (sin flapping). Mientras cubre deja marcas en binance_huecos_<dia>.csv
# (hijo_asume / hijo_conexion / hijo_cede; mismo formato que bnreg). BNREG_CEDE_S solo se cambia en pruebas (suelo 2 s).
BNREG_LOCK = REGISTRO_MS_DIR / ".binance_registro.lock"
BNREG_ESTADO = REGISTRO_MS_DIR / "binance_registro_estado.json"
BNREG_RESERVA_S = 5.0
BNREG_CEDE_S = max(2.0, float(os.environ.get("BNREG_CEDE_S", "30")))
BNREG_POST_CESION_S = 10.0
_BN_LOCK_FD = [None]       # (hijo) fd del flock mientras este proceso es el escritor de Binance

_LIB = {}                  # (hijo) token -> {"bids": {p: s}, "asks": {p: s}}
_ULT = {}                  # (hijo) token -> t_ms del último registro (muestreo mínimo entre registros)
_TOPQ = {}                 # (hijo) token -> último top registrado sin muestrear (registro q)
_L2Q = {}                  # (hijo) token -> últimos 3 niveles ask registrados (registro l)
_LFULL = {}                # (hijo) token -> último libro ask completo registrado (registro L, solo pares BTC)
_LFULL_T = {}              # (hijo) token -> hora del exchange de la última fila L (muestreo <= 1 cada MUESTREO_MS)
_T_RECV = [0]              # (hijo) hora local (ms) de recepción del mensaje WS en curso (registro q/t, auditoría de reloj)
_HIST = {}                 # token -> deque[(t_ms, bb, ba, i1, i5, i10, dask5, bid_size, ask_size)]
_LOCK = threading.Lock()
_EXTRA = {}                # token -> expiración (epoch s): tokens pedidos on-demand por otros módulos (suscripción inmediata)
_TRADES = {}               # token -> deque[(t_ms, price, side, size)] de last_trade_price (29-Sep, requote/maker sim)
_MARCOS = {}               # marco -> conjunto de activos permitidos (None = todos); unión de todos los llamantes
_TOP = {}                  # token -> (t_ms, best_bid, bid_size, best_ask, ask_size): último estado O(1) (detectores de alta frecuencia)
_ESTADO = {"iniciado": False, "n_tokens": 0, "n_eventos": 0, "ultimo_evento_ms": 0, "reinicios_hijo": 0}
_ES_HIJO = False


_LOG_FALLIDOS = [0]          # 2-Dic: logs que no se pudieron escribir (disco lleno...): solo en memoria, lo vuelca el log de cierre


def _log(msg):
    # en el hijo stdout es el canal de datos: los logs van SIEMPRE a stderr (mismo fichero de log de la screen)
    try:
        print(f"[{datetime.now(timezone.utc).isoformat(timespec='seconds')}] [libro_estado_ws] {msg}",
              file=sys.stderr if _ES_HIJO else sys.stdout, flush=True)
    except Exception:                  # 2-Dic: el logging JAMAS mata a un escritor ni salta un manejador de error (ENOSPC en el propio log)
        _LOG_FALLIDOS[0] += 1


def _trama(obj):
    b = pickle.dumps(obj, protocol=pickle.HIGHEST_PROTOCOL)
    return struct.pack("<I", len(b)) + b


def _leer_trama(f):
    cab = f.read(4)
    if len(cab) < 4:
        return None
    n = struct.unpack("<I", cab)[0]
    b = f.read(n)
    if len(b) < n:
        return None
    return pickle.loads(b)


def subir_prioridad_hilo():
    """02-Oct: los procesos de observación corren con nice 10 y, con la máquina a load 8-11 en 4 cores, un hilo que
    lee un socket se queda sin turno. Solo SUBE la prioridad del hilo que llama a 0 (nunca la baja si ya está a 0 o
    negativa); sin permisos, no hace nada. Lo usa binance_jump_leadlag (y el hijo de este módulo)."""
    try:
        tid = threading.get_native_id()
        if os.getpriority(os.PRIO_PROCESS, tid) > 0:
            os.setpriority(os.PRIO_PROCESS, tid, 0)
    except (OSError, AttributeError) as e:
        _log(f"no se pudo subir la prioridad del hilo: {e}")


# ----------------------------------------------------------------------------------------------- API (padre)

def en(token, t_ms):
    """Último estado del libro con timestamp <= t_ms: dict con edad_ms respecto a t_ms, o None."""
    with _LOCK:
        h = _HIST.get(token)
        if not h:
            return None
        arr = list(h)
    i = bisect_right([x[0] for x in arr], t_ms) - 1
    if i < 0:
        return None
    t, bb, ba, i1, i5, i10, d5, bbs, bas = arr[i]
    return {"t_ms": t, "edad_ms": t_ms - t, "best_bid": bb, "best_ask": ba, "imb1": i1, "imb5": i5, "imb10": i10,
            "depth_ask5_usd": d5, "bid_size": bbs, "ask_size": bas}


def pedir(tokens, ttl_s=900):
    """Pide seguimiento ms de tokens arbitrarios (p.ej. mercado de un evento recién detectado). Se suscribe en
    <=~0,3 s y se da de baja solo al expirar. Idempotente."""
    exp = time.time() + ttl_s
    nuevos = False
    for t in tokens:
        if t:
            nuevos |= t not in _EXTRA or _EXTRA[t] <= time.time()
            _EXTRA[t] = max(_EXTRA.get(t, 0), exp)
    if nuevos:
        _enviar_deseados()


def trades(token, t0_ms, t1_ms):
    with _LOCK:
        d = list(_TRADES.get(token, ()))
    return [x for x in d if t0_ms <= x[0] <= t1_ms]


def hist_rango(token, t0_ms, t1_ms):
    with _LOCK:
        h = list(_HIST.get(token, ()))
    return [x for x in h if t0_ms <= x[0] <= t1_ms]


def ultimo(token):
    """(t_ms, best_bid, bid_size, best_ask, ask_size) más reciente del token, O(1). None si sin datos."""
    return _TOP.get(token)


def estado():
    return dict(_ESTADO)


# ----------------------------------------------------------------------------------------------- padre

_HIJO = {"proc": None, "lock": threading.Lock()}
_UNIVERSO = {"toks": None, "claves": {}, "meta": {}}


# 13-Nov (huecos de libro5 cada 4 h): gamma-api devuelve 429 ~15 min desde xx:46 (horas 3 mod 4) y la version anterior daba de
# baja del universo cada mercado cuya consulta /markets/{id} fallaba (sin cache, `except: continue`): el padre mandaba un
# universo vacio/parcial y el hijo cerraba grupos (libro5 'baja'). Ahora:
#  - cache de tokens por mercado (inmutables): gamma solo para mercados NUEVOS; un fallo NUNCA saca un mercado conocido;
#  - la cache se PERSISTE a disco (JSON, versionado, con edt) COMPARTIDA entre procesos: flock + tmp con pid + FUSION con lo que
#    hay en disco antes de escribir (nunca se sobrescribe con un subconjunto de marcos); se carga al arrancar y el primer universo
#    se publica sin leer el CSV (5-30 s en frio);
#  - un CSV de mercados parcial/vacio/ilegible NO tira lo conocido: se retiene todo mercado cuyo edt siga vigente (se re-filtra
#    en cada publicacion);
#  - fuentes con sesion requests PROPIA (pool pequeno, timeouts acotados por el presupuesto restante), sin live_trade ni su
#    _SESSION: ningun proceso con ordenes reales comparte pool con esta consulta. Fallos clasificados:
#      transporte (429/5xx/timeout/JSON roto/error en JSON/AttributeError...) -> circuito de gamma + fallback a CLOB;
#      incompleto (mercado recien creado sin clobTokenIds/outcomes aun) -> CLOB inmediato y reintento corto, NUNCA cuarentena;
#      incoherente (outcomes raros, tokens iguales, condition_id distinto, gamma != CLOB) -> NO se suscribe (fail-closed),
#      cuarentena tras TOK_CUARENTENA_N seguidos (reintento cada ~60 s, log unico, contador visible);
#  - todo mercado nuevo resuelto por gamma se CONTRASTA con CLOB: difieren -> alarma (UNA por mercado, latch) y no se suscribe;
#    el contraste cae por transporte/incompleto -> se acepta gamma marcado 'sin_contraste'; CLOB incoherente -> dudoso, no se suscribe;
#  - circuito de gamma con decaimiento (+1 por fallo de transporte, x0,75 por respuesta; abierto >=5: 1 sonda por refresco);
#  - presupuesto DURO de TOK_PRESUPUESTO_S por refresco, comprobado antes de CADA llamada de red (timeout = min(timeout, restante));
#    la red va siempre fuera de los cerrojos: pedir()/_enviar_deseados (otros hilos) nunca esperan a la ronda de red;
#  - el universo se publica con UNA asignacion de un dict nuevo (toks+claves+meta), nunca mutado. _UNIVERSO es API PRIVADA del
#    modulo (grep repo+dev 13-Nov: nadie lo importa por referencia); fuera usar _universo().
# Hilo unico: solo _hilo_universo llama a _tokens_universo; _REFRESCO_LOCK (no bloqueante) lo hace seguro si hubiera otro.
_TOK = {}                  # mid -> (yes, no): solo tokens validados
_MKT = {}                  # mid -> (activo, marco, cid, edt): ultimo conocido (permite retener un mercado vigente)
_TOK_FALLO = {}            # mid -> (n_fallos, proximo_intento_epoch, n_incoherentes_seguidos)
_SIN_CONTRASTE = set()     # mids aceptados con una sola fuente
_SC_SRC = {}               # mid -> fuente unica usada ("gamma"|"clob"|"" si viene de una cache sin dato)
_SC_ESTADO = {}            # mid -> (n_intentos_recontraste, proximo_intento_epoch)
_TOMB = {}                 # mid -> epoch de expiracion: tombstones conocidos (propios o leidos del disco)
_AYER = {"clave": None, "mercados": {}}   # cache de la cola del CSV de ayer (clave = ino/size/mtime)
_ALARMA = {}               # mid -> n de refrescos con discrepancia gamma!=clob (latch: una sola linea de log por mercado)
_CACHE_ENTRIES = {}        # mid -> registro serializable (incremental; no se reconstruye en cada refresco)
_TOK_LOCK = threading.Lock()          # SOLO para mutar/leer las estructuras de arriba; jamas durante la red
_REFRESCO_LOCK = threading.Lock()     # un refresco a la vez; el que no lo coge devuelve el ultimo universo publicado
_REFRESCO_EVT = threading.Event()     # iniciar() lo activa: marcos nuevos -> refresco inmediato
_MARCOS_LOCK = threading.Lock()
_MARCOS_GEN = [0]                     # generacion de _MARCOS: el hilo de universo no se duerme si cambio durante su ronda
_GAMMA = {"score": 0.0}               # circuito con decaimiento
_CACHE = {"cargado": False, "sucio": False, "prox_intento": 0.0, "n_err": 0, "ult_log": 0.0, "borrar": {}, "liberar": set(), "mt": None}
_SESION = {"s": None}
TOK_BACKOFF = {"5min": (2.0, 10.0), "15min": (4.0, 20.0)}     # marco -> (base, tope) s ; resto (10, 60)
TOK_PRESUPUESTO_S = 20.0
TOK_GAMMA_TIMEOUT_S, TOK_CLOB_TIMEOUT_S, TOK_MIN_RESTANTE_S = 8.0, 6.0, 0.3
TOK_GAMMA_SCORE_MAX, TOK_GAMMA_DECAY = 5.0, 0.75
TOK_MKT_MAX = 3000
TOK_REFRESCO_PENDIENTES_S = 5.0
TOK_CUARENTENA_N, TOK_CUARENTENA_S = 5, 60.0
TOK_RECONTRASTE_MAX = 5        # re-contrastes de mercados sin_contraste por refresco (presupuesto acotado, tras los pendientes)
TOK_RECONTRASTE_BASE_S, TOK_RECONTRASTE_TOPE_S = 10.0, 120.0
# 13-Nov v3 (mitigacion de gamma para tokens "nmu"): los tokens sembrados desde el fichero NUNCA se re-contrastan contra gamma (el 12/12 de
# tokens WS = gamma ya esta medido; gamma es justo lo que da 429). Su unico contraste es CLOB (otra fuente, independiente de gamma y de WS):
# UNA vez por mercado cuando entra en la ventana de TOK_NMU_VENTANA_S (30 min) antes de su CIERRE, <= TOK_NMU_REFRESCO_MAX por refresco,
# >= TOK_NMU_INTERVALO_S entre llamadas (0,5 req/s), cualquier fallo de transporte (429 incluido) ABORTA los contrastes nmu del refresco,
# <= TOK_NMU_INTENTOS_MAX intentos fallidos por mercado (despues queda sin_contraste: tokens WS/capture ya validos). Gamma pausada
# (pausa 429 compartida en universo_5m_io) -> ni los pendientes ni los re-contrastes v5 llaman a gamma; un 429 de gamma la activa.
TOK_NMU_VENTANA_S = 1800.0
TOK_NMU_REFRESCO_MAX = 3
TOK_NMU_INTERVALO_S = 2.0
TOK_NMU_INTENTOS_MAX = 3
_NMU_ULT = [0.0]               # epoch de la ultima llamada CLOB de contraste nmu (rate limit entre refrescos)
TOK_CACHE_VERSION = 1
TOK_MARKETS_DIR = Path(__file__).resolve().parent / "data" / "markets"     # CSV diarios de capture_markets
TOK_AYER_VENTANA_S = 7200.0       # tras las 00:00Z se fusiona tambien la COLA del CSV de ayer (los 5m/15m/60m listados por delante)
TOK_CSV_VIEJO_S = 600.0           # CSV de hoy sin escrituras desde hace > N s = antiguo/parado
TOK_AYER_COLA_BYTES = 32 * 1024 * 1024
TOK_CACHE_LOCK_S = 3.0
TOK_CACHE_ERR_LOG_S = 300.0
TOK_CACHE_PATH = Path("/root/polymarket-research-datalogs/libro_tokens_cache.json")     # fuera de git
GAMMA_MARKET_URL = "https://gamma-api.polymarket.com/markets/"
CLOB_MARKET_URL = "https://clob.polymarket.com/markets/"


class _ErrTransporte(Exception):
    pass


class _ErrIncompleto(Exception):
    pass


class _ErrIncoherente(Exception):
    pass


def _universo():
    """Foto coherente (toks, claves, meta) del ultimo universo publicado. No mutar."""
    return _UNIVERSO


def _sesion_datos():
    """Sesion requests PROPIA de esta consulta (pool pequeno, sin reintentos); no se comparte con ejecucion."""
    if _SESION["s"] is None:
        from requests.adapters import HTTPAdapter
        s = requests.Session()
        a = HTTPAdapter(pool_connections=2, pool_maxsize=4, max_retries=0)
        s.mount("https://", a)
        s.headers["User-Agent"] = "libro_estado_ws/universo"
        _SESION["s"] = s
    return _SESION["s"]


def _gamma_429():
    """Un 429 de gamma activa la pausa COMPARTIDA (capture_markets, listener y este proceso dejan de llamar a gamma hasta xx+1:02 / 120 s)."""
    if _U5 is not None:
        try:
            _U5.marcar_429()
        except Exception:
            pass


def _gamma_pausado():
    if _U5 is None:
        return False
    try:
        return _U5.pausa_activa(time.time()) > 0
    except Exception:
        return False


def _get_json(sess, url, timeout):
    try:
        r = sess.get(url, timeout=(min(3.0, timeout), timeout))          # (connect, read) <= restante del presupuesto
        if getattr(r, "status_code", 0) == 429 and url.startswith(GAMMA_MARKET_URL):
            _gamma_429()
        r.raise_for_status()                      # 429 / 5xx / 404 -> transporte
        return r.json()                           # JSON roto -> transporte
    except Exception as e:                        # cualquier cosa de red/HTTP/JSON (incl. AttributeError/TypeError de respuestas raras)
        raise _ErrTransporte(f"{type(e).__name__}: {e}")


def _lista(x):
    """Lista desde list o string JSON; None si vacio/ausente; _ErrIncoherente si no es lista."""
    if isinstance(x, str):
        try:
            x = json.loads(x) if x.strip() else None
        except Exception:
            raise _ErrIncompleto("json interno ilegible")
    if x is None or x == []:
        return None
    if not isinstance(x, list):
        raise _ErrIncoherente("no es lista")
    return x


def _mapear(tokens, outcomes):
    """(yes, no) por etiqueta de outcome; _ErrIncompleto si falta info; _ErrIncoherente si hay algo raro."""
    tokens, outcomes = _lista(tokens), _lista(outcomes)
    if not tokens or not outcomes or len(tokens) < 2 or len(outcomes) < 2:
        raise _ErrIncompleto("sin tokens/outcomes aun")
    if len(tokens) != 2 or len(outcomes) != 2:
        raise _ErrIncoherente("n tokens/outcomes != 2")
    t = [str(x).strip() for x in tokens]
    o = [str(x).strip().lower() for x in outcomes]
    if not all(x.isdigit() for x in t) or t[0] == t[1]:
        raise _ErrIncoherente("tokens invalidos")
    if o[0] in ("yes", "up") and o[1] in ("no", "down"):
        return t[0], t[1]
    if o[0] in ("no", "down") and o[1] in ("yes", "up"):
        return t[1], t[0]
    raise _ErrIncoherente(f"outcomes inesperados {o}")


def _tokens_gamma(sess, mid, cid, timeout):
    j = _get_json(sess, GAMMA_MARKET_URL + str(mid), timeout)
    if not isinstance(j, dict):
        raise _ErrTransporte("respuesta no es objeto")
    if not any(k in j for k in ("clobTokenIds", "outcomes", "conditionId")):
        if any(k in j for k in ("error", "message", "detail", "status")):
            raise _ErrTransporte("error en el JSON")           # 429 / mantenimiento dentro de un 200
        raise _ErrIncompleto("objeto sin campos de mercado")
    c = j.get("conditionId")
    if cid and c and str(c).lower() != str(cid).lower():
        raise _ErrIncoherente("conditionId distinto del CSV")
    return _mapear(j.get("clobTokenIds"), j.get("outcomes"))


def _tokens_clob(sess, cid, timeout):
    """(yes, no) desde clob.polymarket.com/markets/<condition_id>."""
    if not cid or not str(cid).startswith("0x"):
        raise _ErrIncompleto("sin condition_id")
    j = _get_json(sess, CLOB_MARKET_URL + str(cid), timeout)
    if not isinstance(j, dict):
        raise _ErrTransporte("respuesta no es objeto")
    if str(j.get("condition_id", "")).lower() != str(cid).lower():
        if any(k in j for k in ("error", "message")) and "tokens" not in j:
            raise _ErrTransporte("error en el JSON")
        raise _ErrIncoherente("condition_id distinto")
    tk = j.get("tokens")
    if not tk:
        raise _ErrIncompleto("sin tokens")
    if not isinstance(tk, list) or len(tk) != 2:
        raise _ErrIncoherente("tokens != 2")
    por = {}
    for x in tk:
        if not isinstance(x, dict):
            raise _ErrIncoherente("token no es objeto")
        o, t = str(x.get("outcome", "")).strip().lower(), str(x.get("token_id", "")).strip()
        if not t.isdigit() or o in por:
            raise _ErrIncoherente("token/outcome invalido")
        por[o] = t
    if set(por) == {"up", "down"}:
        yes, no = por["up"], por["down"]
    elif set(por) == {"yes", "no"}:
        yes, no = por["yes"], por["no"]
    else:
        raise _ErrIncoherente(f"outcomes inesperados {sorted(por)}")
    if yes == no:
        raise _ErrIncoherente("tokens iguales")
    return yes, no


def _permitido(activo, marco):
    p = _MARCOS.get(marco, "no")
    return not (p == "no" or (p is not None and activo not in p))


# 13-Nov (cobertura 5m a +24 h en el CSV): el CSV puede traer los 5m con hasta ~24 h de antelacion (288 por moneda). Solo se RESUELVEN y
# se SUSCRIBEN los 5m cuyo inicio (cierre-300 s) cae dentro de HORIZONTE_5M_S desde ahora; el resto queda fuera del universo (ni gamma ni
# WS, ni libro5). Sigue siendo >> la ventana de 429 de gamma (~15 min). 0 o negativo = sin limite. Solo afecta al marco 5min.
HORIZONTE_5M_S = float(os.environ.get("LIBRO_WS_HORIZONTE_5M_S", "7200"))


def _fuera_de_horizonte(marco, edt, ahora):
    return HORIZONTE_5M_S > 0 and marco == "5min" and edt.timestamp() - 300 > ahora + HORIZONTE_5M_S


# 13-Nov (siembra de tokens desde el universo new_market, SIN gamma/CLOB): capture_markets (adelanto) y new_market_universo escriben
# datalogs/universo_5m/new_market_universo_<dia>.csv.gz con market_id, condition_id y tokens up/down (formato universo_5m_io). Aqui:
#  - los 5m de ese fichero (hoy+ayer: cubre la medianoche) con inicio dentro de HORIZONTE_5M_S ENTRAN en el universo aunque no esten
#    en data/markets/<dia>.csv; los 15m solo se siembran si ya vienen del CSV (no se amplian);
#  - sus tokens se dan por validos SIN consultar gamma ni CLOB (`_poner(..., sc="nmu")`); quedan en _SIN_CONTRASTE y el contraste
#    posterior es el de v5 (_recontrastar: <= TOK_RECONTRASTE_MAX por refresco, backoff, circuito de gamma, 429 -> abre el circuito);
#    si discrepan se desuscriben (tombstone) como siempre;
#  - fail-closed: fichero ausente/ilegible/sin modulo -> universo v5 intacto; el mismo mercado con tokens o condition_id distintos
#    dentro del fichero se EXCLUYE (lo hace universo_5m_io.leer); si el condition_id del CSV difiere del del fichero no se siembra y
#    se deja el camino v5; mercados con tombstone (discrepancia gamma!=clob previa) no se siembran. LIBRO_WS_NMU=0 lo apaga.
try:
    import universo_5m_io as _U5
except Exception:                                          # pragma: no cover
    _U5 = None
NMU_ACTIVO = os.environ.get("LIBRO_WS_NMU", "1") != "0" and _U5 is not None
_MARCO_NMU = {"5m": "5min", "15m": "15min"}


def _nmu_mercados(ahora):
    """{mid: (activo, marco, cid, edt, up, down)} vigentes y permitidos del fichero new_market_universo; {} ante cualquier fallo."""
    if not NMU_ACTIVO:
        return {}
    try:
        mk, st = _U5.leer(ahora)
    except Exception as e:
        if _GAMMA.get("nmu_err") != type(e).__name__:
            _GAMMA["nmu_err"] = type(e).__name__
            _log(f"universo: new_market_universo no utilizable ({type(e).__name__}: {e}); se usa solo el CSV")
        return {}
    if (st.get("conflictos") or st.get("truncados")) and _GAMMA.get("nmu_st") != (st["conflictos"], st["truncados"]):
        _GAMMA["nmu_st"] = (st["conflictos"], st["truncados"])
        _log(f"universo: new_market_universo con {st['conflictos']} mercados en conflicto (excluidos) y {st['truncados']} ficheros truncados")
    out = {}
    for mid, r in mk.items():
        marco = _MARCO_NMU.get(r.get("marco"))
        if marco is None or r["_cierre"] <= ahora:
            continue
        activo = r["activo"].upper()
        edt = datetime.fromtimestamp(r["_cierre"], timezone.utc)
        if not _permitido(activo, marco) or _fuera_de_horizonte(marco, edt, ahora):
            continue
        out[mid] = (activo, marco, r["condition_id"], edt, r["token_up"], r["token_down"])
    return out


def _backoff_s(marco, edt, ahora, nf):
    base, tope = TOK_BACKOFF.get(marco, (10.0, 60.0))
    tope = min(tope, max(1.0, (edt.timestamp() - ahora) / 4))
    return min(tope, base * 2 ** (nf - 1)) * random.uniform(0.8, 1.2)


def _olvidar(mid):
    """Saca un mercado de TODAS las estructuras. Llamar con _TOK_LOCK tomado."""
    for d in (_TOK, _MKT, _TOK_FALLO, _ALARMA, _CACHE_ENTRIES):
        d.pop(mid, None)
    _SIN_CONTRASTE.discard(mid)
    _SC_SRC.pop(mid, None)
    _SC_ESTADO.pop(mid, None)


def _poner(mid, yes, no, activo, marco, cid, edt, sc):
    """Alta de un mercado resuelto. Llamar con _TOK_LOCK tomado."""
    _TOK[mid] = (yes, no)
    _MKT[mid] = (activo, marco, cid, edt)
    _TOK_FALLO.pop(mid, None)
    _ALARMA.pop(mid, None)
    _SC_ESTADO.pop(mid, None)
    if mid in _CACHE["borrar"] or mid in _TOMB:                # re-resuelto con coherencia: se libera el tombstone (en disco tambien)
        _CACHE["borrar"].pop(mid, None)
        _TOMB.pop(mid, None)
        _CACHE["liberar"].add(mid)
    if sc:                                                     # sc = fuente unica usada ("gamma"|"clob")
        _SIN_CONTRASTE.add(mid)
        _SC_SRC[mid] = str(sc)
        _SC_ESTADO[mid] = (0, time.time() + TOK_RECONTRASTE_BASE_S * random.uniform(0.8, 1.2))      # no se re-contrasta en la misma ronda
    else:
        _SIN_CONTRASTE.discard(mid)
        _SC_SRC.pop(mid, None)
    _CACHE_ENTRIES[mid] = {"yes": yes, "no": no, "activo": activo, "marco": marco, "cid": cid, "edt": edt.isoformat(), "sc": bool(sc),
                           "src": str(sc) if sc else "", "ctr": not sc}
    _CACHE["sucio"] = True


def _validar_registro(mid, v, ahora):
    """(registro normalizado, edt) o None si es invalido/vencido."""
    try:
        yes, no, activo, marco, cid = (str(v[k]) for k in ("yes", "no", "activo", "marco", "cid"))
        edt = datetime.fromisoformat(str(v["edt"]))
        if edt.tzinfo is None:
            edt = edt.replace(tzinfo=timezone.utc)
        if not (mid and yes.isdigit() and no.isdigit() and yes != no and activo and marco and cid.startswith("0x")):
            return None
    except Exception:
        return None
    if edt.timestamp() <= ahora:
        return None
    return ({"yes": yes, "no": no, "activo": activo, "marco": marco, "cid": cid, "edt": edt.isoformat(), "sc": bool(v.get("sc")),
             "src": str(v.get("src") or ""), "ctr": bool(v.get("ctr"))}, edt)


def _leer_disco(ahora):
    """({mid: registro valido y vigente (sin los tombstoned)}, n_invalidos, {mid: expiracion} de tombstones vigentes).
    FileNotFoundError -> excepcion (el llamador decide). Fichero ilegible -> excepcion."""
    j = json.loads(TOK_CACHE_PATH.read_text())
    if not isinstance(j, dict) or j.get("v") != TOK_CACHE_VERSION or not isinstance(j.get("mercados"), dict):
        raise ValueError("version/estructura")
    tomb = {}
    tj = j.get("tombstones")
    if isinstance(tj, dict):
        for m, e in tj.items():
            try:
                if float(e) > ahora:
                    tomb[str(m)] = float(e)
            except (TypeError, ValueError):
                pass
    out, malos = {}, 0
    for mid, v in j["mercados"].items():
        if mid in tomb:
            continue
        r = _validar_registro(mid, v, ahora)
        if r is None:
            malos += 1
        else:
            out[mid] = r
    return out, malos, tomb


def _evictar_tombstones(tomb):
    """Otro proceso (o nosotros) desuscribio estos mercados por discrepancia gamma!=clob: fail-closed tambien aqui."""
    evictados = []
    with _TOK_LOCK:
        for mid, exp in tomb.items():
            _TOMB[mid] = exp
            if mid in _TOK or mid in _CACHE_ENTRIES:
                _TOK.pop(mid, None)
                _CACHE_ENTRIES.pop(mid, None)
                _SIN_CONTRASTE.discard(mid)
                _SC_SRC.pop(mid, None)
                _SC_ESTADO.pop(mid, None)
                _TOK_FALLO[mid] = (1, time.time() + TOK_CUARENTENA_S, TOK_CUARENTENA_N)
                evictados.append(mid)
        for mid in [m for m, e in _TOMB.items() if e <= time.time()]:
            _TOMB.pop(mid, None)                               # expirados
    for mid in evictados:
        _log(f"tombstone de otro proceso: mercado {mid} desuscrito (discrepancia gamma!=clob detectada fuera); cuarentena")


def _cache_sincronizar():
    """Una vez por refresco: si el fichero de caja cambio (mtime), lee sus tombstones y desuscribe los mercados que otro proceso tumbo."""
    try:
        mt = TOK_CACHE_PATH.stat().st_mtime_ns
    except OSError:
        return
    if mt == _CACHE["mt"]:
        return
    try:
        _, _, tomb = _leer_disco(time.time())
    except Exception:
        return
    _CACHE["mt"] = mt
    _evictar_tombstones(tomb)


def _cache_guardar():
    """Escritura COMPARTIDA entre procesos: flock + tmp con pid + FUSION con el disco (nunca se sobrescribe con un subconjunto).
    Un fallo solo se loguea (1 vez cada TOK_CACHE_ERR_LOG_S), cuenta en _ESTADO['cache_err'] y reintenta con backoff."""
    ahora = time.time()
    if ahora < _CACHE["prox_intento"]:
        return
    with _TOK_LOCK:
        mias = dict(_CACHE_ENTRIES)
        borrar = dict(_CACHE["borrar"])                        # tombstones propios: mid -> expiracion (vida del mercado)
        liberar = set(_CACHE["liberar"])
    fd = None
    tmp = TOK_CACHE_PATH.with_name(f"{TOK_CACHE_PATH.name}.tmp.{os.getpid()}")
    try:
        fd = os.open(str(TOK_CACHE_PATH.with_name(TOK_CACHE_PATH.name + ".lock")), os.O_CREAT | os.O_RDWR, 0o644)
        t0 = _mono()
        while True:
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except OSError:
                if _mono() - t0 > TOK_CACHE_LOCK_S:
                    raise TimeoutError("flock de la cache")
                _sleep_real(0.02)
        try:
            disco, _, tomb = _leer_disco(ahora)
        except FileNotFoundError:
            disco, tomb = {}, {}
        except Exception:
            disco, tomb = {}, {}                               # ilegible: se reescribe con lo nuestro
        tomb.update({m: e for m, e in borrar.items() if e > ahora})
        for m in liberar:
            tomb.pop(m, None)
        for mid, v in mias.items():
            if mid in tomb:
                continue                                       # tumbado (por mi o por otro proceso): NO se reescribe desde memoria
            r = _validar_registro(mid, v, ahora)
            if r is not None:
                disco[mid] = r
        for m in tomb:
            disco.pop(m, None)
        mercados = {m: r[0] for m, r in disco.items()}
        with open(tmp, "w") as f:
            f.write(json.dumps({"v": TOK_CACHE_VERSION, "guardado": ahora, "mercados": mercados, "tombstones": tomb}))
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, TOK_CACHE_PATH)
        _CACHE["sucio"] = False
        _CACHE["n_err"] = 0
        for m, e in borrar.items():
            if _CACHE["borrar"].get(m) == e:
                _CACHE["borrar"].pop(m, None)                  # ya persistido (el tombstone vive en el fichero hasta que venza el mercado)
        _CACHE["liberar"] -= liberar
        try:
            _CACHE["mt"] = TOK_CACHE_PATH.stat().st_mtime_ns
        except OSError:
            pass
        _evictar_tombstones(tomb)                              # lo que otro proceso tumbo y yo aun tenia en memoria
    except Exception as e:
        _CACHE["n_err"] += 1
        _CACHE["prox_intento"] = ahora + min(300.0, 5.0 * 2 ** min(_CACHE["n_err"], 6))
        _ESTADO["cache_err"] = _ESTADO.get("cache_err", 0) + 1
        if ahora - _CACHE["ult_log"] >= TOK_CACHE_ERR_LOG_S:
            _CACHE["ult_log"] = ahora
            _log(f"cache de tokens: no se pudo escribir {TOK_CACHE_PATH}: {type(e).__name__}: {e} (fallo {_CACHE['n_err']}; reintento con backoff)")
        try:
            os.unlink(tmp)
        except OSError:
            pass
    finally:
        if fd is not None:
            os.close(fd)                                       # libera el flock


def _cache_cargar(ahora):
    """Carga y VALIDA la cache de disco; los que vencen antes primero, tope TOK_MKT_MAX. Devuelve cuantos mercados entraron."""
    try:
        disco, malos, tomb = _leer_disco(ahora)
    except FileNotFoundError:
        return 0
    except Exception as e:
        _log(f"cache de tokens ilegible ({type(e).__name__}: {e}): se ignora")
        return 0
    n = 0
    with _TOK_LOCK:
        _TOMB.update(tomb)
        for mid, (r, edt) in sorted(disco.items(), key=lambda kv: kv[1][1])[:TOK_MKT_MAX]:
            if mid in _TOK:
                continue
            _TOK[mid] = (r["yes"], r["no"])
            _MKT[mid] = (r["activo"], r["marco"], r["cid"], edt)
            _CACHE_ENTRIES[mid] = r
            if r["sc"]:
                _SIN_CONTRASTE.add(mid)
                _SC_SRC[mid] = r["src"]
            n += 1
    _log(f"cache de tokens cargada de disco: {n} mercados vigentes ({malos} descartados por invalidos/vencidos)")
    return n


def _publicar(cand):
    """Arma toks/claves/meta de los candidatos resueltos Y VIGENTES AHORA y los publica con UNA asignacion de un dict nuevo."""
    global _UNIVERSO
    ahora = time.time()
    out, claves, meta = [], {}, {}
    with _TOK_LOCK:
        for mid, (activo, marco, cid, edt) in cand.items():
            par = _TOK.get(mid)
            if par is None or edt.timestamp() <= ahora:
                continue
            yes, no = par
            out += [yes, no]
            for t, lado in ((yes, "YES"), (no, "NO")):
                claves[t] = f"{activo}#{marco}"
                meta[t] = (activo, marco, str(mid), str(edt), lado)
    _UNIVERSO = {"toks": out, "claves": claves, "meta": meta}
    return out


def _resolver_mercado(sess, mid, cid, est, deadline):
    """-> (yes, no, sin_contraste, fallo). fallo: None | 'transporte' | 'incompleto' | 'incoherente' | 'discrepancia' | 'presupuesto'."""
    g = None
    gk = "omitido"
    if not _gamma_pausado() and (_GAMMA["score"] < TOK_GAMMA_SCORE_MAX or not est["sonda"]):
        est["sonda"] = est["sonda"] or _GAMMA["score"] >= TOK_GAMMA_SCORE_MAX
        r = deadline - time.time()
        if r < TOK_MIN_RESTANTE_S:
            return None, None, False, "presupuesto"
        try:
            g = _tokens_gamma(sess, mid, cid, min(TOK_GAMMA_TIMEOUT_S, r))
            gk = "ok"
            _GAMMA["score"] *= TOK_GAMMA_DECAY
        except _ErrTransporte:
            gk = "transporte"
            _GAMMA["score"] += 1.0
        except _ErrIncompleto:
            gk = "incompleto"
            _GAMMA["score"] *= TOK_GAMMA_DECAY                 # gamma contesto: no es caida
        except _ErrIncoherente:
            return None, None, False, "incoherente"            # gamma dice algo raro: fail-closed, sin preguntar a CLOB
    r = deadline - time.time()
    if r < TOK_MIN_RESTANTE_S:
        return (g[0], g[1], "gamma", None) if g else (None, None, False, "presupuesto")
    try:
        c = _tokens_clob(sess, cid, min(TOK_CLOB_TIMEOUT_S, r))
    except _ErrIncoherente:
        return None, None, False, "incoherente"                # CLOB incoherente: dudoso aunque gamma este bien
    except (_ErrTransporte, _ErrIncompleto) as e:
        if g:
            return g[0], g[1], "gamma", None                   # contraste imposible: gamma, marcado sin_contraste
        return None, None, False, "incompleto" if (gk == "incompleto" or isinstance(e, _ErrIncompleto)) else "transporte"
    if g is None:
        return c[0], c[1], "clob", None                        # fuente unica (CLOB)
    if c != g:
        return None, None, False, "discrepancia"
    return g[0], g[1], False, None


def _recontrastar(sess, cand, deadline, est):
    """Mercados aceptados con UNA sola fuente (429 de gamma -> solo CLOB; o el contraste CLOB cayo): cuando la OTRA fuente vuelve a
    responder se contrastan UNA vez, con presupuesto acotado (TOK_RECONTRASTE_MAX por refresco, tras los pendientes, backoff por
    mercado). Coinciden -> 'contrastado' (sale de sin_contraste y se persiste). Difieren -> se DESUSCRIBE, ALARMA latcheada y cuarentena."""
    ahora = time.time()
    with _TOK_LOCK:
        lista = sorted((m for m in _SIN_CONTRASTE if m in cand and m in _TOK), key=lambda m: cand[m][3])
        par = {m: _TOK[m] for m in lista}
        src = {m: _SC_SRC.get(m, "") for m in lista}
        estm = {m: _SC_ESTADO.get(m, (0, 0.0)) for m in lista}
    hechos = 0
    nmu_hechos, nmu_abort = 0, False
    for mid in lista:
        es_nmu = src[mid] == "nmu"
        if not es_nmu and hechos >= TOK_RECONTRASTE_MAX:
            if nmu_abort or nmu_hechos >= TOK_NMU_REFRESCO_MAX:
                break
            continue
        n, prox = estm[mid]
        if ahora < prox:
            continue
        activo, marco, cid, edt = cand[mid]
        if es_nmu:
            # nunca gamma; solo CLOB, una vez al entrar en la ventana de 30 min, 0,5 req/s, abortando ante cualquier fallo de transporte
            if nmu_abort or nmu_hechos >= TOK_NMU_REFRESCO_MAX or n >= TOK_NMU_INTENTOS_MAX \
                    or edt.timestamp() - ahora > TOK_NMU_VENTANA_S:
                continue
            espera = TOK_NMU_INTERVALO_S - (time.time() - _NMU_ULT[0])
            if espera > 0:
                if deadline - time.time() < espera + TOK_MIN_RESTANTE_S:
                    nmu_abort = True                           # sin presupuesto para respetar el ritmo: se deja al siguiente refresco
                    continue
                time.sleep(espera)
            con_gamma = False
        else:
            con_gamma = src[mid] != "gamma"                    # la otra fuente: si se acepto por gamma -> CLOB; si no -> gamma
            if con_gamma and (_gamma_pausado() or _GAMMA["score"] >= TOK_GAMMA_SCORE_MAX):
                if _gamma_pausado() or est["sonda"]:
                    continue                                   # gamma en pausa 429 / caida: no se martillea (1 sonda por refresco)
                est["sonda"] = True
        r = deadline - time.time()
        if r < TOK_MIN_RESTANTE_S:
            break
        if es_nmu:
            nmu_hechos += 1
            _NMU_ULT[0] = time.time()
        else:
            hechos += 1
        otra, kind = None, "ok"
        try:
            if con_gamma:
                otra = _tokens_gamma(sess, mid, cid, min(TOK_GAMMA_TIMEOUT_S, r))
                _GAMMA["score"] *= TOK_GAMMA_DECAY
            else:
                otra = _tokens_clob(sess, cid, min(TOK_CLOB_TIMEOUT_S, r))
        except _ErrTransporte:
            kind = "transporte"
            if con_gamma:
                _GAMMA["score"] += 1.0
            if es_nmu:
                nmu_abort = True                               # 429/5xx/timeout del CLOB: se aborta el resto de contrastes nmu del refresco
        except _ErrIncompleto:
            kind = "incompleto"
            if con_gamma:
                _GAMMA["score"] *= TOK_GAMMA_DECAY
        except _ErrIncoherente:
            kind = "incoherente"
        t_ahora = time.time()
        with _TOK_LOCK:
            if mid not in _TOK or mid not in _SIN_CONTRASTE:
                continue                                       # cambio mientras tanto
            if kind in ("transporte", "incompleto"):
                _SC_ESTADO[mid] = (n + 1, t_ahora + min(TOK_RECONTRASTE_TOPE_S, TOK_RECONTRASTE_BASE_S * 2 ** min(n, 5)) * random.uniform(0.8, 1.2))
            elif kind == "ok" and otra == par[mid]:
                _SIN_CONTRASTE.discard(mid)
                _SC_SRC.pop(mid, None)
                _SC_ESTADO.pop(mid, None)
                e = _CACHE_ENTRIES.get(mid)
                if e is not None:
                    e["sc"], e["ctr"], e["src"] = False, True, ""
                _CACHE["sucio"] = True
                _ESTADO["tok_contrastados"] = _ESTADO.get("tok_contrastados", 0) + 1
            else:                                              # difieren (o la otra fuente es incoherente): fail-closed
                _TOK.pop(mid, None)
                _CACHE_ENTRIES.pop(mid, None)
                _SIN_CONTRASTE.discard(mid)
                _SC_SRC.pop(mid, None)
                _SC_ESTADO.pop(mid, None)
                _CACHE["borrar"][mid] = edt.timestamp()           # tombstone persistente hasta que venza el mercado
                _CACHE["liberar"].discard(mid)
                _TOMB[mid] = edt.timestamp()
                _CACHE["sucio"] = True
                if mid not in _ALARMA:                         # latch: una alarma por mercado y episodio
                    _log(f"ALARMA: re-contraste de {mid} ({activo}#{marco}): {src[mid] or 'cache'} y la otra fuente DISCREPAN ({kind}): se DESUSCRIBE")
                _ALARMA[mid] = _ALARMA.get(mid, 0) + 1
                _TOK_FALLO[mid] = (_TOK_FALLO.get(mid, (0, 0.0, 0))[0] + 1, t_ahora + TOK_CUARENTENA_S * random.uniform(0.8, 1.2), TOK_CUARENTENA_N)
                _log(f"cuarentena: mercado {mid} ({activo}#{marco}) desuscrito por discrepancia en el re-contraste; reintento ~{TOK_CUARENTENA_S:.0f} s")


def _leer_cola_csv(f, ahora_dt):
    """{mid: (activo, marco, cid, edt)} de la COLA (ultimos TOK_AYER_COLA_BYTES) de un CSV de capture_markets, solo vigentes (edt > ahora).
    Misma clasificacion que fetch_libro_ambos_lados._universo_leer_nuevas (texto de la pregunta, MARCOS_TRACKEADOS, ACTIVOS).
    Separa por b'\\n' (como el lector original); una cola cortada a mitad de linea se descarta. Excepcion si no se puede abrir/leer."""
    import csv as _csv
    import fetch_libro_ambos_lados as FL
    mercados = {}
    with open(f, "rb") as fh:
        cab_raw = fh.readline()
        cab = next(_csv.reader([cab_raw.decode("utf-8", errors="replace").rstrip("\r\n")]))
        size = os.fstat(fh.fileno()).st_size
        ini = max(len(cab_raw), size - TOK_AYER_COLA_BYTES)
        fh.seek(ini)
        data = fh.read()
    partes = data.split(b"\n")
    if ini > len(cab_raw):
        partes = partes[1:]                                    # primera linea probablemente cortada
    if partes and partes[-1] == b"":
        partes.pop()
    elif partes:
        partes.pop()                                           # ultima linea sin \n: incompleta
    for raw in partes:
        try:
            vals = next(_csv.reader([raw.rstrip(b"\r").decode("utf-8", errors="replace")]))
        except (_csv.Error, StopIteration):
            continue
        r = dict(zip(cab, vals))
        question = r.get("question") or ""
        tipo, vent = FL._parse_updown_tipo(question)
        if tipo not in ("slot", "hourly") or vent not in FL.MARCOS_TRACKEADOS:
            continue
        activo = FL.identificar_activo(question)
        if activo not in FL.ACTIVOS:
            continue
        try:
            edt = datetime.fromisoformat((r.get("end_date") or "").replace("Z", "+00:00"))
        except ValueError:
            continue
        if edt.tzinfo is None:
            edt = edt.replace(tzinfo=timezone.utc)
        cid = r.get("condition_id", "")
        if edt > ahora_dt and r.get("market_id") and cid.startswith("0x"):
            mercados[r["market_id"]] = (activo, f"{vent}min", cid, edt)
    return mercados


def _csv_ayer(ahora_dt):
    """Mercados vigentes de la cola del CSV de AYER (cache por ino/size/mtime: el fichero ya no crece tras las 00:00Z)."""
    f = TOK_MARKETS_DIR / (ahora_dt - timedelta(days=1)).strftime("%Y-%m-%d.csv")
    st = f.stat()                                              # FileNotFoundError -> el llamador lo trata como "sin ayer"
    clave = (str(f), st.st_ino, st.st_size, st.st_mtime_ns, TOK_AYER_COLA_BYTES)
    if _AYER["clave"] != clave:
        _AYER["mercados"] = _leer_cola_csv(f, datetime(1970, 1, 1, tzinfo=timezone.utc))      # todos; la vigencia se filtra abajo
        _AYER["clave"] = clave
    return {m: v for m, v in _AYER["mercados"].items() if v[3] > ahora_dt}


def _universo_csv(_universo_activo, ahora):
    """Universo del CSV de HOY, fusionado por market_id con la cola del CSV de AYER cuando hoy falta, esta parado (>TOK_CSV_VIEJO_S sin
    escrituras), es ilegible, o estamos en las primeras TOK_AYER_VENTANA_S tras las 00:00Z (hoy es parcial o aun no existe). Hoy manda."""
    ahora_dt = datetime.fromtimestamp(ahora, timezone.utc)
    err = False
    try:
        hoy = dict(_universo_activo())
    except Exception as e:
        err = True
        hoy = {}
        _log(f"universo: no se pudo leer el CSV de mercados ({type(e).__name__}: {e}); se usa lo conocido vigente")
    try:
        edad = ahora - (TOK_MARKETS_DIR / ahora_dt.strftime("%Y-%m-%d.csv")).stat().st_mtime
    except OSError:
        edad = None
    sec_dia = ahora - ahora_dt.replace(hour=0, minute=0, second=0, microsecond=0).timestamp()
    if err or edad is None or edad > TOK_CSV_VIEJO_S or sec_dia < TOK_AYER_VENTANA_S:
        try:
            ayer = _csv_ayer(ahora_dt)
        except FileNotFoundError:
            ayer = {}
        except Exception as e:
            ayer = {}
            if _GAMMA.get("ayer_err") != type(e).__name__:
                _GAMMA["ayer_err"] = type(e).__name__
                _log(f"universo: CSV de ayer no utilizable ({type(e).__name__}: {e})")
        n0 = len(hoy)
        for m, v in ayer.items():
            hoy.setdefault(m, v)
        if len(hoy) > n0 and _GAMMA.get("ayer_log") != len(hoy) - n0:
            _GAMMA["ayer_log"] = len(hoy) - n0
            _log(f"universo: {len(hoy) - n0} mercados vigentes aportados por la cola del CSV de ayer (hoy: {n0})")
    return hoy


def _tokens_universo(filtro_marcos=None):
    from fetch_libro_ambos_lados import _universo_activo
    if not _REFRESCO_LOCK.acquire(blocking=False):
        return list(_UNIVERSO["toks"] or [])
    try:
        ahora = time.time()
        if not _CACHE["cargado"]:                              # arranque en frio: cache de disco, publicar YA sin leer el CSV
            _CACHE["cargado"] = True
            if _cache_cargar(ahora):
                with _TOK_LOCK:
                    cand0 = {m: i for m, i in _MKT.items() if i[3].timestamp() > ahora and _permitido(i[0], i[1])}
                _ESTADO["tok_pendientes"] = 1                  # refresco corto: el siguiente fusiona con el CSV
                return _publicar(cand0)
        cand = {}                                              # mid -> (activo, marco, cid, edt)
        vivos_csv = set()
        _cache_sincronizar()                                   # tombstones de otros procesos
        csv_vivos = _universo_csv(_universo_activo, ahora)     # hoy (+ cola de ayer si procede); ilegible -> se usa lo conocido
        for mid, (activo, marco, cid, edt) in csv_vivos.items():
            if _permitido(activo, marco) and not _fuera_de_horizonte(marco, edt, ahora):
                cand[mid] = (activo, marco, cid, edt)
                vivos_csv.add(mid)
        nmu = _nmu_mercados(ahora)
        for mid, (activo, marco, cid, edt, _up, _dn) in list(nmu.items()):
            c0 = cand.get(mid)
            if c0 is not None:
                if c0[2] and c0[2] != cid:                     # el CSV y el fichero discrepan en condition_id: camino v5 (gamma/CLOB)
                    nmu.pop(mid)
            elif marco == "5min":                              # 5m por delante del CSV: entran (solo 5m; los 15m no se amplian)
                cand[mid] = (activo, marco, cid, edt)
                vivos_csv.add(mid)
            else:
                nmu.pop(mid)
        with _TOK_LOCK:
            sembrados = 0
            for mid, (activo, marco, cid, edt, up, dn) in nmu.items():
                if mid in cand and mid not in _TOK and mid not in _TOMB and _TOK_FALLO.get(mid, (0, 0.0, 0))[2] < TOK_CUARENTENA_N:
                    _poner(mid, up, dn, activo, marco, cid, edt, "nmu")
                    sembrados += 1
            if sembrados:
                _ESTADO["tok_sembrados"] = _ESTADO.get("tok_sembrados", 0) + sembrados
            retenidos = 0
            for mid, inf in _MKT.items():                      # CSV parcial/vacio: se retiene lo conocido y vigente
                if mid not in cand and inf[3].timestamp() > ahora and _permitido(inf[0], inf[1]) \
                        and not _fuera_de_horizonte(inf[1], inf[3], ahora):
                    cand[mid] = inf
                    retenidos += 1
            if retenidos > TOK_MKT_MAX:                        # tope: se CONSERVAN los que vencen antes, se descartan los mas lejanos
                ret = sorted((m for m in cand if m in _MKT and m not in vivos_csv), key=lambda m: cand[m][3])
                for m in ret[TOK_MKT_MAX:]:
                    cand.pop(m, None)
                    _olvidar(m)
                retenidos = TOK_MKT_MAX
            for m in [m for m in _MKT if m not in cand and _MKT[m][3].timestamp() <= ahora]:      # poda: solo lo VENCIDO
                _olvidar(m)                                    # (lo no permitido aun por marco se conserva)
            for m in [m for m in _TOK_FALLO if m not in cand]:
                _TOK_FALLO.pop(m, None)
            for m in [m for m in _ALARMA if m not in cand]:
                _ALARMA.pop(m, None)
            _SIN_CONTRASTE.intersection_update(_MKT)
            pend = [m for m in cand if m not in _TOK]
            fallo = dict(_TOK_FALLO)
        if retenidos and retenidos != _GAMMA.get("ret_log"):
            _GAMMA["ret_log"] = retenidos
            _log(f"universo parcial: {retenidos} mercados vigentes retenidos de la cache (CSV con {len(cand) - retenidos})")
        deadline = time.time() + TOK_PRESUPUESTO_S             # presupuesto DURO de red (empieza tras leer el CSV)
        est = {"sonda": False}
        sin_resolver = en_cuarentena = 0
        sess = _sesion_datos() if pend else None
        pend.sort(key=lambda m: cand[m][3])                    # primero los que vencen antes (los vivos ya)
        for i, mid in enumerate(pend):
            activo, marco, cid, edt = cand[mid]
            nf, prox, nd = fallo.get(mid, (0, 0.0, 0))
            if ahora < prox:
                if nd >= TOK_CUARENTENA_N:
                    en_cuarentena += 1
                else:
                    sin_resolver += 1
                continue
            yes, no, sc, kind = _resolver_mercado(sess, mid, cid, est, deadline)
            if kind == "presupuesto":                          # presupuesto agotado: el resto, al siguiente refresco
                sin_resolver += len(pend) - i
                break
            with _TOK_LOCK:
                if kind is None:
                    _poner(mid, yes, no, activo, marco, cid, edt, sc)
                    continue
                n2 = nf + 1
                nd2 = nd + 1 if kind in ("incoherente", "discrepancia") else 0     # cuarentena SOLO por incoherencia de datos
                t_ahora = time.time()
                if kind == "discrepancia":
                    primera = mid not in _ALARMA
                    _ALARMA[mid] = _ALARMA.get(mid, 0) + 1
                    if primera:                                # latch: una alarma por mercado y episodio
                        _log(f"ALARMA: gamma y clob DISCREPAN en {mid} ({activo}#{marco}): NO se suscribe")
                if nd2 >= TOK_CUARENTENA_N:
                    espera = min(TOK_CUARENTENA_S, max(5.0, (edt.timestamp() - t_ahora) / 4)) * random.uniform(0.8, 1.2)
                    en_cuarentena += 1
                    if nd2 == TOK_CUARENTENA_N:
                        _log(f"cuarentena: mercado {mid} ({activo}#{marco}) con datos incoherentes tras {nd2} intentos; reintento cada ~{TOK_CUARENTENA_S:.0f} s")
                else:
                    espera = _backoff_s(marco, edt, t_ahora, n2)
                    sin_resolver += 1
                _TOK_FALLO[mid] = (n2, t_ahora + espera, nd2)
        if _SIN_CONTRASTE:
            _recontrastar(sess or _sesion_datos(), cand, deadline, est)
            with _TOK_LOCK:                                    # los desuscritos entran en la cuenta de cuarentena
                en_cuarentena = sum(1 for m, f in _TOK_FALLO.items() if m in cand and f[2] >= TOK_CUARENTENA_N)
        out = _publicar(cand)
        _ESTADO["tok_pendientes"] = sin_resolver               # solo lo NO en cuarentena acorta el refresco
        _ESTADO["tok_cuarentena"] = en_cuarentena
        _ESTADO["tok_sin_contraste"] = len(_SIN_CONTRASTE)
        _ESTADO["tok_discrepancias"] = len(_ALARMA)
        if _CACHE["sucio"]:
            _cache_guardar()
        return out
    finally:
        _REFRESCO_LOCK.release()


def _enviar_deseados():
    """Manda al hijo el conjunto completo deseado (universo + on-demand vigentes; los on-demand primero)."""
    ahora = time.time()
    extra = [t for t, e in list(_EXTRA.items()) if e > ahora]
    u = _universo()                              # foto: _tokens_universo publica un dict nuevo de una vez
    univ = u["toks"]
    if univ is None:
        return                                   # sin universo aún: se mandará en cuanto exista
    with _HIJO["lock"]:
        p = _HIJO["proc"]
        if p is None or p.poll() is not None:
            return
        try:
            p.stdin.write(_trama(("tokens", list(univ), extra, dict(u["claves"]), dict(u["meta"]))))
            p.stdin.flush()
        except (BrokenPipeError, OSError, ValueError):
            pass


def _podar(vivos):
    """Fuga del 30-Sep: tokens que ya no están en el universo ni pedidos se tiran del histórico (3.000 muestras/token)."""
    with _LOCK:
        for d in (_HIST, _TRADES, _TOP):
            for t in [t for t in d if t not in vivos]:
                d.pop(t, None)


def _hilo_universo():
    while True:
        _REFRESCO_EVT.clear()
        gen0 = _MARCOS_GEN[0]                    # si iniciar() cambia los marcos durante esta ronda no nos dormimos
        try:
            toks = _tokens_universo()
            ahora = time.time()
            for t in [t for t, e in list(_EXTRA.items()) if e <= ahora]:
                _EXTRA.pop(t, None)
            _ESTADO["n_tokens"] = len(set(toks) | set(_EXTRA))
            _podar(set(toks) | set(_EXTRA))
            _enviar_deseados()
        except Exception as e:
            _log(f"refresco de universo falló: {type(e).__name__}: {e}")
        if _MARCOS_GEN[0] != gen0:
            continue
        _REFRESCO_EVT.wait(TOK_REFRESCO_PENDIENTES_S if _ESTADO.get("tok_pendientes") else REFRESCO_S)   # iniciar() lo despierta


def _hilo_lector(proc):
    """Aplica los lotes del hijo. Si el padre va lento, los lotes esperan en la tubería / el emisor del hijo, nunca
    en el socket: el servidor no ve un consumidor lento."""
    f = proc.stdout
    eof_limpio = False
    try:
        while True:
            try:
                lote = _leer_trama(f)
            except Exception as e:
                _log(f"lector del hijo: {type(e).__name__}: {e}")
                return                               # (el finally termina al hijo)
            if lote is None:
                eof_limpio = True
                return                               # EOF: el hijo murió (el supervisor lo relanza)
            ult = None
            with _LOCK:
                for tipo, tk, rec in lote:
                    if tipo == "h":
                        _HIST.setdefault(tk, deque(maxlen=HIST_MAX)).append(rec)
                        _TOP[tk] = (rec[0], rec[1], rec[7], rec[2], rec[8])
                        ult = rec[0]
                        _ESTADO["n_eventos"] += 1
                    elif tipo == "t":
                        _TRADES.setdefault(tk, deque(maxlen=500)).append(rec)
            if ult is not None:
                _ESTADO["ultimo_evento_ms"] = ult
    finally:
        if not eof_limpio:
            try:
                proc.terminate()                     # 2-Dic: hijo vivo sin que nadie lea su tuberia -> SIGTERM (cierre limpio)
            except Exception:
                pass


def _supervisor():
    while True:
        try:
            proc = subprocess.Popen([sys.executable, "-u", str(Path(__file__).resolve()), "--hijo"],
                                    stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=None, cwd=str(REPO))
        except Exception as e:
            _log(f"no se pudo lanzar el lector hijo: {type(e).__name__}: {e}; reintento en 5 s")
            time.sleep(5)
            continue
        with _HIJO["lock"]:
            _HIJO["proc"] = proc
        _log(f"lector hijo lanzado (pid {proc.pid})")
        _enviar_deseados()
        lector = threading.Thread(target=_hilo_lector, args=(proc,), daemon=True, name="libro_ws_lector")
        lector.start()
        proc.wait()
        lector.join(timeout=5)
        _ESTADO["reinicios_hijo"] += 1
        _log(f"lector hijo terminó (rc {proc.returncode}); relanzo en 2 s")
        time.sleep(2)


def iniciar(filtro_marcos=("15min",), activos=None):
    """Idempotente y ACUMULATIVO: cada llamante añade sus marcos (activos=None -> todos)."""
    with _MARCOS_LOCK:
        antes = {m: (None if v is None else frozenset(v)) for m, v in _MARCOS.items()}
        for m in filtro_marcos:
            if m in _MARCOS and _MARCOS[m] is None:
                continue
            if activos is None:
                _MARCOS[m] = None
            else:
                _MARCOS[m] = set(_MARCOS.get(m) or ()) | set(activos)
        if antes != {m: (None if v is None else frozenset(v)) for m, v in _MARCOS.items()}:
            _MARCOS_GEN[0] += 1                  # cambio de marcos o de activos de un marco: el universo debe recalcularse ya
            _REFRESCO_EVT.set()
    if _ESTADO["iniciado"]:
        return
    _ESTADO["iniciado"] = True
    threading.Thread(target=_supervisor, daemon=True, name="libro_estado_ws").start()
    threading.Thread(target=_hilo_universo, daemon=True, name="libro_ws_universo").start()


# ----------------------------------------------------------------------------------------------- hijo

def _imb(bids, asks, n):
    sb = sum(s for _, s in bids[:n])
    sa = sum(s for _, s in asks[:n])
    t = sb + sa
    return round((sb - sa) / t, 4) if t > 0 else None


def _registrar(token, t_ms, salida):
    L = _LIB.get(token)
    if L is None:
        return
    bids = sorted(((p, s) for p, s in L["bids"].items() if s > 0), reverse=True)
    asks = sorted((p, s) for p, s in L["asks"].items() if s > 0)
    bb = bids[0][0] if bids else None
    ba = asks[0][0] if asks else None
    dask5 = round(sum(p * s for p, s in asks[:5]), 2)
    salida.append(("h", token, (t_ms, bb, ba, _imb(bids, asks, 1), _imb(bids, asks, 5), _imb(bids, asks, 10), dask5,
                                bids[0][1] if bids else None, asks[0][1] if asks else None)))


def _aplicar(msg, salida, k=None):          # k: grupo/conexión de origen (libro5 graba solo la del dueño)
    t_ev = int(msg.get("timestamp") or time.time() * 1000)
    if msg.get("event_type") == "last_trade_price":
        tk = msg.get("asset_id")
        if tk in _LIB:
            try:
                salida.append(("t", tk, (t_ev, float(msg["price"]), msg.get("side"), float(msg.get("size") or 0))))
                if _REGISTRO is not None:
                    _REGISTRO.put(f"t,{t_ev},{tk},{msg.get('price')},{msg.get('side')},{msg.get('size')},{_T_RECV[0]},\n")
                if _LIBRO5 is not None and _LIBRO5.activo:
                    try:
                        _LIBRO5.operacion(t_ev, tk, msg, k)
                    except Exception as e:
                        _LIBRO5.desactivar(f"{type(e).__name__}: {e}")
            except (KeyError, TypeError, ValueError):
                pass
        return
    if "price_changes" in msg:
        tocados = set()
        filas5 = [] if (_LIBRO5 is not None and _LIBRO5.activo) else None   # libro5: filas d de este mensaje
        for pc in msg["price_changes"]:
            tk = pc.get("asset_id")
            L = _LIB.get(tk)
            if L is None:
                continue
            try:
                p, s = float(pc["price"]), float(pc.get("size") or 0)
            except (KeyError, TypeError, ValueError):
                continue
            lado = "bids" if pc.get("side") == "BUY" else "asks"
            if s <= 0:
                L[lado].pop(p, None)
            else:
                L[lado][p] = s
            tocados.add(tk)
            if filas5 is not None and _LIBRO5.grabable(tk, k):
                filas5.append(("d", t_ev, tk, "B" if lado == "bids" else "A", p, s))   # tupla: el texto, en el escritor
        if _REGISTRO is not None:
            for tk in tocados:
                L = _LIB[tk]
                bb = max((p for p, s in L["bids"].items() if s > 0), default=None)
                ba = min((p for p, s in L["asks"].items() if s > 0), default=None)
                top = (bb, ba, L["bids"].get(bb) if bb is not None else None, L["asks"].get(ba) if ba is not None else None)
                if _TOPQ.get(tk) != top:                # precio O tamaño del top (cancelación vs relleno; ~1 GB/día)
                    _TOPQ[tk] = top
                    _REGISTRO.put(f"q,{t_ev},{tk},{top[0]},{top[1]},{top[2]},{top[3]},{_T_RECV[0]}\n")
                cie = _REGISTRO.l2.get(tk)
                if cie is not None and (cie - 305) * 1000 <= t_ev <= cie * 1000:
                    niv = tuple(sorted((p, s) for p, s in L["asks"].items() if s > 0)[:3])
                    if _L2Q.get(tk) != niv:              # l = ask nivel 1..3 (precio, tamaño) + recepción
                        _L2Q[tk] = niv
                        cols = [str(x) for ps in niv for x in ps] + [""] * (6 - 2 * len(niv))
                        _REGISTRO.put(f"l,{t_ev},{tk},{','.join(cols)},{_T_RECV[0]}\n")
                    if tk in _REGISTRO.l2full and t_ev - _LFULL_T.get(tk, 0) >= MUESTREO_MS:   # L: libro ask COMPLETO,
                        full = tuple(sorted((p, s) for p, s in L["asks"].items() if s > 0))  # solo pares BTC, <= 1 cada 100 ms
                        if _LFULL.get(tk) != full:           # L = todos los niveles ask "p:s;p:s;..." + recepción
                            _LFULL[tk] = full
                            _LFULL_T[tk] = t_ev
                            _REGISTRO.put(f"L,{t_ev},{tk},{';'.join(f'{p}:{s}' for p, s in full)},{_T_RECV[0]}\n")
        if filas5:
            try:
                _LIBRO5.put(filas5)
            except Exception as e:                      # libro5 nunca tumba la sesión WS
                _LIBRO5.desactivar(f"{type(e).__name__}: {e}")
        for tk in tocados:
            if t_ev - _ULT.get(tk, 0) >= MUESTREO_MS:   # el libro se actualiza siempre; se muestrea el histórico
                _ULT[tk] = t_ev
                _registrar(tk, t_ev, salida)
    elif "asset_id" in msg and ("bids" in msg or "asks" in msg):
        tk = msg["asset_id"]
        _LIB[tk] = {"bids": {float(b["price"]): float(b["size"]) for b in (msg.get("bids") or [])},
                    "asks": {float(a["price"]): float(a["size"]) for a in (msg.get("asks") or [])}}
        _ULT[tk] = t_ev
        _registrar(tk, t_ev, salida)
        if _LIBRO5 is not None and _LIBRO5.activo:
            try:
                _LIBRO5.libro(t_ev, tk, msg, k)
            except Exception as e:
                _LIBRO5.desactivar(f"{type(e).__name__}: {e}")


class _Emisor:
    """Cola de salida del hijo + hilo que la vuelca a stdout por lotes. El bucle del socket solo hace append."""

    def __init__(self):
        self.buf = []
        self.cv = threading.Condition()
        threading.Thread(target=self._loop, daemon=True, name="emisor").start()

    def extend(self, recs):
        if recs:
            with self.cv:
                self.buf.extend(recs)
            if _REGISTRO is not None:
                for tipo, tk, r in recs:
                    if tipo == "h":
                        _REGISTRO.put(f"h,{r[0]},{tk},{r[1]},{r[2]},{r[7]},{r[8]},\n")

    def _loop(self):
        out = sys.stdout.buffer
        while True:
            time.sleep(LOTE_S)
            with self.cv:
                lote, self.buf = self.buf, []
            if lote:
                try:
                    out.write(_trama(lote))
                    out.flush()
                except (BrokenPipeError, OSError):
                    _cerrar_todo(1)
                    _salir_ya()                     # el padre murió (2-Dic: cierre completo compartido; unica ruta de salida, rc 1)


class _Registro:
    """Hijo: escribe h/t/b/k a REGISTRO_MS_DIR/maker_ms_YYYY-MM-DD_<pid>.csv.gz: un fichero por arranque y día (un
    corte brusco deja truncado el final del gzip; si se siguiera añadiendo al mismo fichero, lo posterior sería
    ilegible). Los lectores leen todos los del día y toleran el final truncado (vuelco cada 5 s).
    Hilo propio con cola acotada: si el disco va lento se DESCARTA (y se cuenta), nunca se frena la lectura del socket."""

    ESCRITURA_FALLOS_MAX = 8        # 2-Dic (como _Libro5): errores de escritura seguidos sin un periodo sano -> PAUSA (no se crean ficheros; se sondea y se reanuda sola)
    SANO_FLUSHES = 12               # ~1 min de volcados correctos (con datos) seguidos para dar por sano el disco
    BACKOFF_MAX_S = 30              # techo BAJO del backoff (5,10,20,30,30...): un incidente corto pierde poco
    SONDEO_S = 30.0                 # en PAUSA: cada 30 s se sondea el disco (escritura+fsync de prueba en un fichero fijo que se borra)
    K_GRACIA_S = 900.0              # un token ausente de meta() conserva su k este tiempo (> backoff maximo 30 s): sus filas en cola tras una espera larga no quedan sin k

    def __init__(self):
        self.q = queue.Queue(maxsize=200000)
        self.descartes = 0                  # TOTAL de lineas no escritas; desglose en self.dc
        self.dc = {"llena": 0, "error": 0, "post": 0, "sin": 0, "pausa": 0}   # cola llena / error de escritura / post-cierre / cola no vaciada / puts durante la PAUSA
        self.k_vista = {}                   # token -> ultima vez que aparecio en meta() (poda de k_lineas con K_GRACIA_S)
        self.k_lineas = {}                  # 2-Dic: token -> fila k de los mercados VIVOS (solo la toca meta()); todo fichero nuevo la reescribe ANTES de cualquier dato
        self.pausa = False                  # tras ESCRITURA_FALLOS_MAX errores seguidos: put() solo cuenta hasta que la sonda del disco salga bien
        self.ks_f = set()                   # tokens cuyo k ya esta en el fichero actual (su k en cola seria un duplicado; solo el hilo escritor)
        self.fin = threading.Event()        # 2-Dic: cierre limpio: el hilo escritor vuelca (acotado) y cierra el miembro gzip
        self.cerrado = threading.Event()
        self.lk = threading.Lock()          # 2-Dic: UN lock para fin/pausa + encolar + contadores (put desde el hilo del socket, contadores desde el escritor)
        self.n_e = 0                        # 2-Dic: contador de sufijo (<pid>0<NNNN>, ver _sufijo): nunca se reescribe un fichero existente
        self.dia_ne = None
        self.ruta_f = None                  # (v12) ruta del fichero actual (para fijar su mtime si se suelta roto)
        self.nb_lineas = 0                  # lineas/bytes escritos desde el ultimo flush correcto (su destino no esta garantizado si falla el fichero)
        self.nb_bytes = 0
        self.perdida_buffer_bytes = 0
        # 06-Oct (OK Javi): niveles ask 1-3 (fila l) SOLO de los 5m que cierran con un 15m y SOLO en su último tramo,
        # para que vigia_5m_barato_forward.py reconstruya el VWAP multinivel. token -> cierre (epoch s)
        self.l2 = {}
        # 14-Oct (Javi: "necesitamos llegar a todos los niveles"): tokens 5m BTC que cierran con un 15m -> fila L con el
        # libro ask COMPLETO en su último tramo (capacidad real de 5m barato / V7). Tipo nuevo: la fila l (3 niveles) no
        # cambia porque la lee el vigía congelado v4.
        self.l2full = set()
        self._limpiar_sondas()              # 2-Dic: sondas huerfanas de pids muertos
        threading.Thread(target=self._loop, daemon=True, name="registro_ms").start()

    def _c(self, n, causa):
        """Cuenta n lineas no escritas (el llamante tiene `lk`)."""
        self.descartes += n
        self.dc[causa] += n

    def _desc(self, n, causa):
        with self.lk:
            self._c(n, causa)

    def put(self, linea):
        with self.lk:                       # check-fin/pausa + encolar + contar, atomico: lo que entra antes del cierre lo ve el drenaje final, lo posterior se cuenta
            if self.fin.is_set():
                self._c(1, "post")
                return
            if self.pausa:
                self._c(1, "pausa")
                return
            try:
                self.q.put_nowait(linea)
            except queue.Full:
                self._c(1, "llena")

    def meta(self, meta):
        nuevos = {}
        for t, (a, m, mid, fin, lado) in meta.items():
            if m == "5min" and t not in self.l2:
                try:
                    cie = int(datetime.fromisoformat(str(fin)).timestamp())
                    if cie % 900 == 0:
                        self.l2[t] = cie
                        if a == "BTC":
                            self.l2full.add(t)
                except (TypeError, ValueError):
                    pass
            if t not in self.k_lineas:
                nuevos[t] = f"k,{int(time.time() * 1000)},{t},{a},{m},{mid},{fin},{lado}\n"
        ahora = time.time()
        for t in meta:
            self.k_vista[t] = ahora
        ausentes = [t for t, v in self.k_vista.items() if t not in meta and ahora - v > self.K_GRACIA_S]
        if nuevos or ausentes:       # (v14) copia-al-escribir: UN dict nuevo por meta() (el escritor itera/lee un dict que nunca se muta: sin RuntimeError ni lock); solo meta() lo reemplaza
            self.k_lineas = {t: ln for t, ln in {**self.k_lineas, **nuevos}.items() if t not in ausentes}
        for ln in nuevos.values():   # publicado ANTES de encolar: una fila de datos que llegue al escritor ya encuentra su k
            self.put(ln)
        for t in ausentes:     # solo se poda lo AUSENTE de un meta() que llego (nunca por reloj sin meta)    # acotado: un token que vuelve tras la gracia reemite su k
            self.k_vista.pop(t, None)

    @staticmethod
    def _soltar_roto(f):
        """2-Dic: tras un error NUNCA se hace flush/close del GzipFile/TextIOWrapper (recomprimiria el buffer y escribiria un trailer/CRC falso
        sobre un flujo roto): solo se cierra el fichero crudo del SO y el GzipFile se desvia a un BytesIO desechable (lo que su GC intente volcar
        no llega a ningun fichero ni imprime "Exception ignored"). El fichero queda truncado, igual que tras un corte (los lectores lo toleran)."""
        try:
            g = f.buffer
            if g.fileobj is None:           # ya cerrado (un f.close() que fallo lo deja cerrado y con el crudo liberado): NO se desvia (reabririe su close -> zlib.error en el GC);
                g.fileobj = io.BytesIO()    # solo se vacia a un sumidero lo que retenga su BufferedWriter (si no, su GC imprimiria "lost gzip_file") y se vuelve a dejar cerrado
                try:
                    g._buffer.flush()
                except Exception:
                    pass
                finally:
                    g.fileobj = None
                return
            raw = g.myfileobj
            g.fileobj = io.BytesIO()        # PRIMERO el desvio (el close del crudo puede fallar al volcar su buffer: ENOSPC/EFBIG) ...
        except Exception:
            return
        try:
            raw.close()                     # ... y despues el fd crudo: el SO lo cierra aunque el volcado falle
        except Exception:
            pass

    @staticmethod
    def _sufijo(n):
        """(v13) n=0 -> '' ; 1..9999 -> '0'+4 digitos ; despues '1'+12 digitos (sin fin practico). Solo digitos, ancho fijo por tramo y tramos en orden de caracter:
        el orden por nombre es el de creacion y la clave de familia del vigia no cambia."""
        if n <= 0:
            return ""
        return f"0{n:04d}" if n <= 9999 else f"1{n - 9999:012d}"

    def _escribir(self, f, linea):
        """(v12) Escribe una fila de la cola en el fichero actual. `ks_f` = tokens cuya k esta REALMENTE escrita en este fichero: una k duplicada no se
        escribe (devuelve False) y una fila de datos de un token sin k (su k se descarto: cola llena / PAUSA) la lleva delante, copiada de k_lineas con
        t_ms = ahora (como las del arranque del fichero). x/b llevan un simbolo, no un token: sin k."""
        c = linea[0]
        if c == "k":
            tk = linea.split(",", 3)[2]
            if tk in self.ks_f:
                return False
            f.write(linea)
            self.ks_f.add(tk)
            return True
        if c in "hqtlL":
            tk = linea.split(",", 3)[2]
            if tk not in self.ks_f:
                kl = self.k_lineas.get(tk)
                if kl is not None:
                    f.write(f"k,{int(time.time() * 1000)},{kl.split(',', 2)[2]}")
                    self.ks_f.add(tk)
        f.write(linea)
        return True

    def _roto(self, f):
        """(v12) Suelta el fichero roto (_soltar_roto) y pone su mtime en now-300 s: cxb60_dryrun_fase0 solo trata como ACTIVO (y min() de W) un fichero con
        mtime < 120 s, y uno roto ya no crece: sin esto congelaria W hasta 2 min."""
        self._soltar_roto(f)
        try:
            t = time.time() - 300
            os.utime(self.ruta_f, (t, t))
        except Exception:
            pass

    def _cerrar_fichero(self, f):
        """2-Dic: vuelca lo encolado (max 0,5 s) y cierra el gzip (trailer); acotado para no pasar el plazo del cierre compartido. Si la escritura
        falla no se cierra el GzipFile roto (se suelta el fd crudo) y su buffer sin garantia se cuenta como perdido. Todo lo que sigue en cola al
        terminar se cuenta (cola no vaciada) y lo posterior lo cuenta put() (post-cierre). Medianoche: las pocas lineas (<=0,5 s) van al fichero del
        dia saliente; cada linea lleva su t_ms."""
        roto = False
        en_curso = None
        try:
            limite = time.time() + 0.5
            while f is not None and time.time() < limite:
                en_curso = self.q.get_nowait()
                if self._escribir(f, en_curso):         # mismo filtro/k que _loop
                    self.nb_lineas += 1
                    self.nb_bytes += len(en_curso)
                en_curso = None
        except queue.Empty:
            pass
        except Exception:
            roto = True
            if en_curso is not None:
                self._desc(1, "error")              # la linea en curso no llego a escribirse
        with self.lk:                               # tras esto put() cuenta como post-cierre (fin esta puesto): el recuento de la cola es exacto
            resto = self.q.qsize()
            self._c(resto, "sin")
        if f is None:
            return
        if roto:
            self._desc(self.nb_lineas, "error")
            self.perdida_buffer_bytes += self.nb_bytes
            self._roto(f)
            return
        try:
            f.close()
        except Exception:
            self._desc(self.nb_lineas, "error")     # el cierre fallo: el buffer sin volcar no esta garantizado
            self.perdida_buffer_bytes += self.nb_bytes
            self._roto(f)

    def _pausar(self):
        """ESCRITURA_FALLOS_MAX errores seguidos: PAUSA (no se crean mas ficheros). El estado se pone bajo `lk`; la cola pendiente se drena y cuenta FUERA del lock
        (put() no se bloquea en el hilo del socket); desde aqui put() solo cuenta. Se reanuda sola cuando _sonda() sale bien."""
        with self.lk:
            self.pausa = True
        n = 0
        try:
            while True:
                self.q.get_nowait()
                n += 1
        except queue.Empty:
            pass
        if n:
            self._desc(n, "error")              # (v14) lo que ya estaba en cola al entrar en PAUSA es de la rotura (error); "pausa" = lo que llega despues (put)
        _log(f"registro_ms: PAUSA tras {self.ESCRITURA_FALLOS_MAX} errores de escritura seguidos; se sondea el disco cada {self.SONDEO_S:.0f} s y todo lo que llegue se cuenta ({self._resumen()})")

    def _sonda(self):
        """Sondeo BARATO y sin crear ficheros de datos: escritura + fsync de 64 KB en UN fichero oculto fijo que se borra SIEMPRE (finally). Decide SOLO la escritura
        de prueba (la verdad del disco para ESTE proceso: root escribe en la reserva, donde statvfs.f_bavail diria 0)."""
        p = REGISTRO_MS_DIR / f".sonda_maker_ms_{os.getpid()}"
        try:
            with open(p, "wb") as fh:
                fh.write(b"0" * 65536)
                fh.flush()
                os.fsync(fh.fileno())
            return True
        except Exception:
            return False
        finally:
            try:
                os.unlink(p)
            except OSError:
                pass

    @staticmethod
    def _limpiar_sondas():
        """Al arrancar: borra las sondas de pids que ya no existen (un kill durante el sondeo) y las de mtime > 5 min aunque el pid exista (pid reutilizado: una sonda
        viva dura milisegundos)."""
        try:
            for p in REGISTRO_MS_DIR.glob(".sonda_maker_ms_*"):
                try:
                    try:
                        os.kill(int(p.name.rsplit("_", 1)[1]), 0)
                        vivo = True
                    except ProcessLookupError:
                        vivo = False
                    except (ValueError, OSError):
                        vivo = True
                    if not vivo or time.time() - p.stat().st_mtime > 300:
                        p.unlink()
                except OSError:
                    pass
        except OSError:
            pass

    def _resumen(self):
        d = self.dc
        return (f"{self.descartes} lineas descartadas: cola llena {d['llena']}, error de escritura {d['error']}, pausa {d['pausa']}, "
                f"post-cierre {d['post']}, cola no vaciada {d['sin']}")

    def _loop(self):
        dia, f, t_flush, desc_log = None, None, time.time(), 0
        fallos = sanos = 0                          # errores de escritura seguidos / volcados sanos seguidos
        while True:
            if self.fin.is_set():
                self._cerrar_fichero(f)
                self.cerrado.set()
                return
            if self.pausa:                          # sin ficheros: cada SONDEO_S se sondea el disco y, si esta sano, se reanuda sola (sin reinicio)
                self.fin.wait(self.SONDEO_S)
                if not self.fin.is_set() and self._sonda():
                    with self.lk:
                        self.pausa = False
                    fallos, sanos = self.ESCRITURA_FALLOS_MAX - 1, 0     # a prueba: si el disco falla otra vez a la primera, vuelve a PAUSA (<=1 fichero por ciclo); 12 volcados sanos limpian el contador
                    _log(f"registro_ms: REANUDADO: el disco vuelve a aceptar escrituras ({self._resumen()})")
                continue
            try:
                linea = self.q.get(timeout=0.2)     # 2-Dic: 1,0 -> 0,2 s para reaccionar a `fin` dentro del plazo del cierre
            except queue.Empty:
                linea = None
            hoy = datetime.now(timezone.utc).strftime("%Y-%m-%d")
            try:
                if hoy != dia:
                    if f is not None:
                        f.close()                   # si falla, f sigue puesto: el manejador lo suelta
                        f = None
                        self.nb_lineas = self.nb_bytes = 0
                    if hoy != self.dia_ne:
                        self.n_e, self.dia_ne = 0, hoy      # el sufijo se reinicia cada dia
                    while True:
                        # sufijo SOLO de digitos: <pid> el 1o del dia y despues <pid>0<NNNN> (NNNN=0001..9999, ancho fijo: ordena bien por nombre y la clave de familia de
                        # vigia_loggers_silenciosos lo quita); agotado el tramo "0" sigue el tramo "1" (<pid>1<NNNNNNNNNNNN>: '1' > '0', ancho fijo): NUNCA se para por falta de
                        # sufijo. Modo "x": nunca se trunca un fichero existente (mismo pid el mismo dia, fichero de un error previo)
                        ruta = REGISTRO_MS_DIR / f"maker_ms_{hoy}_{os.getpid()}{self._sufijo(self.n_e)}.csv.gz"
                        try:
                            nf = gzip.open(ruta, "xt", encoding="utf-8", compresslevel=9)   # 14-Oct (Javi): máxima compresión
                            break
                        except FileExistsError:
                            self.n_e += 1
                    self.ruta_f = ruta
                    try:
                        nf.write("tipo,t_ms,id,c1,c2,c3,c4,c5\n")
                        nks = set()
                        ahora_ms = int(time.time() * 1000)
                        for t, ln in list(self.k_lineas.items()):   # mapa k de los mercados vivos ANTES de cualquier dato (clasifica() decide pm/bn por la 1a fila); t_ms = ahora
                            nf.write(f"k,{ahora_ms},{ln.split(',', 2)[2]}")
                            nks.add(t)
                    except BaseException:
                        self._roto(nf)
                        raise
                    f, dia, self.ks_f = nf, hoy, nks
                    self.nb_lineas = self.nb_bytes = 0      # (cabecera y k copiados no son lineas de la cola)
                if linea:
                    if self._escribir(f, linea):    # k duplicada: no se escribe; fila de un token sin k: lleva su k delante
                        self.nb_lineas += 1
                        self.nb_bytes += len(linea)
                    linea = None                    # escrita: si falla el flush de abajo no se cuenta aparte
                if time.time() - t_flush > 5:
                    f.flush()
                    t_flush = time.time()
                    if self.nb_lineas:              # solo cuenta un volcado CON datos nuevos
                        sanos += 1
                    self.nb_lineas = self.nb_bytes = 0      # volcado correcto: lo anterior esta en disco
                    if sanos >= self.SANO_FLUSHES:  # disco sano un rato: el contador de fallos vuelve a 0
                        fallos = 0
                    if self.descartes != desc_log:
                        _log(f"registro_ms: {self._resumen()}")
                        desc_log = self.descartes
            except Exception as e:
                fallos += 1
                sanos = 0
                _log(f"registro_ms: {type(e).__name__}: {e} (fallo {fallos}/{self.ESCRITURA_FALLOS_MAX})")
                if linea:                           # sacada de la cola y no escrita: se cuenta (NO se reintenta: sin replay)
                    self._desc(1, "error")
                if self.nb_lineas:                  # lo escrito desde el ultimo flush correcto ya no esta garantizado: se cuenta
                    self._desc(self.nb_lineas, "error")
                    self.perdida_buffer_bytes += self.nb_bytes
                    _log(f"registro_ms: perdida_buffer: {self.nb_lineas} lineas ~{self.nb_bytes} bytes sin garantia")
                    self.nb_lineas = self.nb_bytes = 0
                if f is not None:                   # fichero roto: solo se suelta el fd crudo; el siguiente open (modo "x") sube el sufijo solo
                    self._roto(f)
                    f, dia = None, None
                if fallos >= self.ESCRITURA_FALLOS_MAX:
                    self._pausar()
                else:
                    self.fin.wait(min(self.BACKOFF_MAX_S, 5 * 2 ** (fallos - 1)))     # backoff 5, 10, 20, 30, 30 ... s; despierta si hay cierre


TXLOG_DIR = Path(os.environ.get("TXLOG_DIR", "/mnt/HC_Volume_106538179/libro5_tx"))
_TX = {"dia": None, "f": None, "vistos": set(), "flush": 0.0, "n": 0, "malos": 0}
_TXLK = threading.Lock()


def _txlog(t_ev, tk, tx):
    """Registra (t_ev, token, tx) de cada casado en un fichero de texto propio (≈15 MB/día), SIN tocar libro5 ni su formato.
    Una fila por (token, tx); hex validado; cualquier excepción se traga: esto nunca puede apagar libro5 ni la sesión WS."""
    try:
        if not (isinstance(tx, str) and len(tx) == 66 and tx.startswith("0x")):
            return
        int(tx, 16)
        ahora = time.time()
        dia = time.strftime("%Y-%m-%d", time.gmtime(ahora))
        with _TXLK:
            if _TX.get("cerrado"):
                _TX["tras_cierre"] = _TX.get("tras_cierre", 0) + 1     # 2-Dic: lineas llegadas tras cerrar (salida inminente): contadas y logueadas
                return
            if _TX["dia"] != dia:
                if _TX["f"] is not None:
                    _TX["f"].close()
                TXLOG_DIR.mkdir(parents=True, exist_ok=True)
                _TX["f"] = open(TXLOG_DIR / f"libro5_tx_{dia}_{os.getpid()}.csv", "a", encoding="utf-8")
                _TX["dia"], _TX["vistos"] = dia, set()
            clave = (tk, tx)
            if clave in _TX["vistos"]:
                return
            _TX["vistos"].add(clave)
            _TX["f"].write(f"{t_ev},{tk},{tx},{int(ahora * 1000)}\n")
            _TX["n"] += 1
            if ahora - _TX["flush"] >= 5:
                _TX["f"].flush()
                _TX["flush"] = ahora
    except Exception:
        _TX["malos"] += 1


_SIN_LK = threading.Lock()      # (solo para _Libro5 construidos con __new__ en tests, sin self.lk)


class _Libro5:
    """17-Oct (OK Javi, misión 5m barato H35: "la cola tiene que ser conocida"). Graba el feed CRUDO del libro y de las
    operaciones de TODOS los tokens 5m de todas las monedas durante toda su vida, directamente en el VOLUMEN
    (LIBRO5_DIR/libro5_ms_YYYY-MM-DD_<pid>.csv.gz; no en el disco raíz ni en maker_ms_*, que el vigía congelado v4 y el
    resto de lectores leen entero). Aquí NO se reconstruye nada: la cola se reconstruye después, en el análisis.
    El hilo del socket NO formatea: valida (lo mismo que _aplicar), encola TUPLAS (una escritura en cola por mensaje) y
    sigue; el texto, seq, ficheros, errores y marcas los hace el hilo escritor.
    Filas (8 columnas):
      B,t_ms,token,bids "p:s;..." (orden del servidor),asks,,recepción,seq   libro completo enviado por el servidor
      d,t_ms,token,B|A,precio,tamaño,recepción,seq                         price_change (tamaño absoluto; 0 = vacío)
      T,t_ms,token,precio,BUY|SELL,tamaño,recepción,seq                    last_trade_price (relleno vs cancelación)
      G,t_ms,token|*,motivo[+motivo],,,recepción,seq                       hueco: arranque/caida/cancelada/fin_sesion/
                                     baja/traspaso/json_ilegible/cola_llena/pausa/error_escritura/reanudado/
                                     interruptor/fin_proceso/libro5_desactivado
    Lectura: un proceso (pid) = un flujo; sus ficheros (diarios y _e<n> tras un error) se encadenan por seq. seq NUNCA se
    repite; solo salta justo antes de una G,* con error_escritura (gzip guarda en búfer: lo no volcado se pierde). La
    última línea de un fichero puede estar incompleta (corte): se descarta. Por token: estado = último B + d posteriores
    en orden de seq (NUNCA por t_ms, sello de lote del WS). Tras una G del token o una G,* no hay continuidad hasta su
    siguiente B (el servidor manda B al suscribir y tras cada operación; un token sin operaciones puede tardar).
    Espacio: libro5 se mantiene por debajo de PRESUPUESTO_GB borrando sus propios ficheros más antiguos (nunca el que
    escribe); no depende de lo que ocupen otros. Seguridad: cualquier excepción aquí desactiva libro5 sin tocar la
    sesión WS. Se PAUSA (el socket deja de encolar) y se reanuda solo: con el volumen por debajo de MIN_LIBRE_GB,
    durante el reintento de un error de escritura, o mientras exista el fichero INTERRUPTOR (persistente a reinicios).
    Con ESCRITURA_FALLOS_MAX errores sin un periodo sano (con datos escritos) entre medias, se desactiva. Cada minuto
    deja su estado en ESTADO (activo/pausa/apagado/muerto) para que el vigía de loggers no avise en falso."""

    MAXQ = 20000                   # lotes (uno por mensaje del WS)
    PRESUPUESTO_GB = 20.0          # tope de libro5 en el volumen: por encima se borran sus ficheros más antiguos
    MIN_LIBRE_GB = 10.0            # seguridad: con el volumen por debajo, pausa (los archivos de 60 d recortan a 8)
    ESCRITURA_FALLOS_MAX = 8
    SANO_FLUSHES = 12              # ~1 min de volcados correctos seguidos para dar por sano el disco
    INTERRUPTOR = Path("/root/polymarket-research-datalogs/LIBRO5_OFF")   # fuera de git: el bucle no lo toca
    ESTADO = Path("/root/polymarket-research-datalogs/libro5_estado.json")   # lo lee vigia_loggers_silenciosos

    def __init__(self):
        vol = "/mnt/HC_Volume_106538179"
        if str(LIBRO5_DIR).startswith(vol) and not os.path.ismount(vol):
            raise RuntimeError(f"{vol} no está montado: libro5 no escribe en el disco raíz")
        LIBRO5_DIR.mkdir(parents=True, exist_ok=True)
        self.q = queue.Queue(maxsize=self.MAXQ)
        self.lk = threading.Lock()     # transiciones activo/muerto
        self.activo = True
        self.muerto = False
        self.descartes = 0
        self.perdida = False           # solo la toca el hilo del socket (marca G,*,cola_llena en banda)
        self.cie = {}                  # token 5m -> cierre (epoch s); solo hilo de stdin
        self.rechazados = set()        # tokens 5m cerrados o con cierre ilegible; solo hilo de stdin
        self.toks = frozenset()        # tokens 5m vivos: se SUSTITUYE entera (lectura atómica desde el socket)
        self.dueno = {}                # token 5m vivo -> grupo cuya conexión se graba (la última alta manda; solo socket)
        self.fin = threading.Event()
        self.cerrado = threading.Event()
        threading.Thread(target=self._loop, daemon=True, name="registro_libro5").start()

    # ---------- estado (cualquier hilo) ----------
    def desactivar(self, motivo, definitivo=True):
        with self.lk:
            if definitivo:
                self.muerto = True
            era = self.activo
            self.activo = False
        if era or definitivo:
            _log(f"registro_libro5 {'DESACTIVADO' if definitivo else 'EN PAUSA'}: {motivo}")

    def _reanudar(self):
        with self.lk:
            if self.muerto:
                return False
            self.activo = True
            return True

    # ---------- hilo del socket: solo tuplas ----------
    def put(self, items, recv=None):
        """Una sola escritura en cola por mensaje del WS. Único dueño de self.perdida: la pérdida se marca EN BANDA (la
        G,*,cola_llena va al frente del primer lote que sí entra, en su punto real del flujo)."""
        if not items:
            return
        r = _T_RECV[0] if recv is None else recv
        with (getattr(self, "lk", None) or _SIN_LK):      # 2-Dic: fin + encolar + contar ATOMICO (como _Registro.put): lo que entra antes del cierre lo ve el drenaje final, lo posterior se cuenta
            if not self.activo:                   # (v14) desactivado (pausa por volumen/interruptor, reintento tras error, autodesactivacion): nadie vaciaria esto -> CONTADO (antes se perdia sin contar)
                self.descartes += len(items)
                self.desc_desact = getattr(self, "desc_desact", 0) + len(items)
                return
            fin = getattr(self, "fin", None)      # (los tests construyen _Libro5 con __new__, sin fin ni lk)
            if fin is not None and fin.is_set():   # tras el cierre no se encola (nadie lo vaciaria): contado (desc_cierre: post-cierre o cola no vaciada)
                self.descartes += len(items)
                self.desc_cierre = getattr(self, "desc_cierre", 0) + len(items)
                return
            if self.perdida:
                items = [("G", int(time.time() * 1000), "*", "cola_llena")] + items
            try:
                self.q.put_nowait((r, items))
                self.perdida = False
            except queue.Full:
                self.descartes += len(items)
                self.desc_llena = getattr(self, "desc_llena", 0) + len(items)
                self.perdida = True

    def grabable(self, tk, k):
        """Solo los 5m vivos y solo desde la conexión de su grupo dueño (un token no se graba dos veces)."""
        return tk in self.toks and self.dueno.get(tk) == k

    def libro(self, t_ev, tk, msg, k):
        if self.grabable(tk, k):
            # texto compacto con los valores tal cual (sin float): ~1-2 KB en cola, no las listas de dicts del JSON
            b = ";".join(f"{x.get('price')}:{x.get('size')}" for x in (msg.get("bids") or []) if isinstance(x, dict))
            a = ";".join(f"{x.get('price')}:{x.get('size')}" for x in (msg.get("asks") or []) if isinstance(x, dict))
            self.put([("B", t_ev, tk, b, a)])

    def operacion(self, t_ev, tk, msg, k):
        if not self.grabable(tk, k):
            return
        try:
            p, s = float(msg["price"]), float(msg.get("size") or 0)
        except (KeyError, TypeError, ValueError):
            return
        self.put([("T", t_ev, tk, p, msg.get("side") if msg.get("side") in ("BUY", "SELL") else "", s)])
        _txlog(t_ev, tk, msg.get("transaction_hash"))   # 24-Oct: tx del casado en fichero APARTE (no toca el formato libro5)

    def alta(self, k, toks):
        """Grupo k suscribe toks: pasa a ser su dueño (si venía de otro grupo: G traspaso, la reconstrucción espera al B
        que el servidor manda al suscribir)."""
        vivos, t, items = self.toks, int(time.time() * 1000), []
        for tk in toks:
            if tk in vivos:
                if self.dueno.get(tk) not in (None, k):
                    items.append(("G", t, tk, "traspaso"))
                self.dueno[tk] = k
        self.put(items, recv=t)
        if len(self.dueno) > 4 * len(vivos) + 1000:
            for tk in [x for x in self.dueno if x not in vivos]:
                del self.dueno[tk]

    def hueco(self, k, toks, motivo):
        """Hueco en la conexión del grupo k: G para los tokens de los que k es dueño. Con baja/fin_sesion k deja de
        ser su dueño; con caida/cancelada/json_ilegible sigue siéndolo (al reconectar: alta y el B del servidor)."""
        t, items = int(time.time() * 1000), []
        for tk in toks:
            if self.dueno.get(tk) != k:
                continue
            items.append(("G", t, tk, motivo))
            if motivo in ("baja", "fin_sesion"):
                del self.dueno[tk]
        self.put(items, recv=t)

    # ---------- hilo de stdin ----------
    def meta(self, meta):
        """Alta de tokens 5m nuevos y poda de los cerrados; publica un frozenset nuevo solo si algo cambió."""
        ahora, cambio = time.time(), False
        for t, (a, m, mid, fin, lado) in meta.items():
            if m != "5min" or t in self.cie or t in self.rechazados:
                continue
            try:
                c = int(datetime.fromisoformat(str(fin)).timestamp())
            except (TypeError, ValueError):
                self.rechazados.add(t)
                continue
            if c >= ahora - 600:
                self.cie[t] = c
                cambio = True
            else:
                self.rechazados.add(t)
        for t in [t for t, c in self.cie.items() if c < ahora - 600]:
            self.cie.pop(t, None)
            self.rechazados.add(t)
            cambio = True
        if len(self.rechazados) > 50000:
            self.rechazados = set(list(self.rechazados)[-20000:])
        if cambio:
            self.toks = frozenset(self.cie)

    def cerrar(self, timeout=3.5):
        """Al salir el proceso: el escritor vuelca (acotado) lo pendiente, G,*,fin_proceso y cierra el gzip."""
        self.fin.set()
        self.cerrado.wait(timeout)

    # ---------- hilo escritor ----------
    def _texto(self, it):
        if it[0] == "d":
            return f"d,{it[1]},{it[2]},{it[3]},{it[4]},{it[5]}"
        if it[0] == "B":
            return f"B,{it[1]},{it[2]},{it[3]},{it[4]},"
        if it[0] == "T":
            return f"T,{it[1]},{it[2]},{it[3]},{it[4]},{it[5]}"
        return f"G,{it[1]},{it[2]},{it[3]},,"

    def _libre(self):
        st = os.statvfs(LIBRO5_DIR)
        return st.f_bavail * st.f_frsize / 1e9

    def _ajustar_presupuesto(self, actual):
        """Borra los libro5_ms más antiguos (nunca `actual`, el fichero abierto) mientras la familia pase de
        PRESUPUESTO_GB. Devuelve el espacio libre del volumen."""
        fs = []
        for p in LIBRO5_DIR.glob("libro5_ms_*.csv.gz"):
            try:
                stp = p.stat()
            except OSError:
                continue
            fs.append((stp.st_mtime, stp.st_size, p))
        total = sum(x[1] for x in fs) / 1e9
        reciente = time.time() - 3 * 86400            # los 3 últimos días de captura nunca se borran por presupuesto
        for mt, tam, p in sorted(fs):
            if total <= self.PRESUPUESTO_GB:
                break
            if (actual is not None and p.name == actual) or mt >= reciente:
                continue
            try:
                p.unlink()
                total -= tam / 1e9
                _log(f"registro_libro5: presupuesto {self.PRESUPUESTO_GB} GB superado, borrado {p.name}")
            except OSError:
                continue
        return self._libre()

    def _estado(self, txt, motivo=""):
        try:
            if txt != getattr(self, "_estado_txt", None):
                self._estado_txt, self._estado_desde = txt, int(time.time())
            tmp = self.ESTADO.with_suffix(".json.tmp")
            tmp.write_text(json.dumps({"ts": int(time.time()), "estado": txt, "desde": self._estado_desde,
                                       "motivo": motivo}))
            tmp.replace(self.ESTADO)
        except OSError:
            pass

    def _vaciar(self):
        """(v14) Vacia la cola de un escritor desactivado (pausa/error): cada fila vaciada se CUENTA (descartes + desc_desact) bajo el lock de put()."""
        try:
            while True:
                n = len(self.q.get_nowait()[1])
                with (getattr(self, "lk", None) or _SIN_LK):
                    self.descartes += n
                    self.desc_desact = getattr(self, "desc_desact", 0) + n
        except queue.Empty:
            pass

    def _abrir(self, dia_txt, n):
        """Nunca sobrescribe: modo 'x' y, si el nombre existe (mismo PID tras reiniciar, error previo), contador _e<n>."""
        while True:
            suf = f"{os.getpid()}" if n == 0 else f"{os.getpid()}_e{n}"
            try:
                return gzip.open(LIBRO5_DIR / f"libro5_ms_{dia_txt}_{suf}.csv.gz", "xt", encoding="utf-8",
                                 compresslevel=3), n   # CPU baja: comparte proceso con el lector WS
            except FileExistsError:
                n += 1

    def _loop(self):
        st = {"f": None, "dia": None, "n": 0, "seq": 0, "intento": 0, "escrito": False}
        pendiente = {"arranque"}       # motivos de la próxima G,* (se escriben juntos: ninguno pisa a otro)
        fallos, sanos, escrito = 0, 0, False
        t_flush = t_chk = 0.0
        desc_log = 0

        def escribir(recv, items):
            hoy = datetime.now(timezone.utc).strftime("%Y-%m-%d")
            if st["f"] is None or hoy != st["dia"]:
                if st["f"] is not None:
                    st["f"].close()
                    st["f"] = None
                st["f"], st["n"] = self._abrir(hoy, 0 if hoy != st["dia"] else st["n"])
                st["f"].write("tipo,t_ms,token,c1,c2,c3,recepcion,seq\n")
                st["dia"] = hoy
            s, lineas = st["seq"], []
            if pendiente:
                s += 1
                t_g = int(time.time() * 1000)
                lineas.append(f"G,{t_g},*,{'+'.join(sorted(pendiente))},,,{t_g},{s}\n")
            for it in items:
                s += 1
                lineas.append(f"{self._texto(it)},{recv},{s}\n")
            st["intento"] = s                  # si la escritura falla a medias, estos seq ya no se reutilizan
            st["f"].write("".join(lineas))
            st["seq"] = s
            st["escrito"] = True
            pendiente.clear()

        def cerrar_fichero():
            try:
                if st["f"] is not None:
                    st["f"].close()
            except Exception:
                pass
            st["f"] = None

        def volcar_y_marcar(motivo):
            """Vuelca (máx. 1 s) lo encolado, marca el final y cierra pase lo que pase."""
            try:
                limite = time.time() + 1.0
                try:
                    while time.time() < limite:
                        escribir(*self.q.get_nowait())
                except queue.Empty:
                    pass
                pendiente.add(motivo)
                t_g = int(time.time() * 1000)
                escribir(t_g, [])
            except Exception:
                pass
            finally:
                cerrar_fichero()
                try:                                    # 2-Dic: lo que siga en cola se pierde al salir: se CUENTA (descartes; log de cierre), bajo el mismo lock que put()
                    with self.lk:
                        causa = "desc_cierre" if self.fin.is_set() else "desc_desact"     # (v11) cierre del proceso vs autodesactivacion/error: cada uno con su causa
                        while True:
                            n = len(self.q.get_nowait()[1])
                            self.descartes += n
                            setattr(self, causa, getattr(self, causa, 0) + n)
                except queue.Empty:
                    pass
                except Exception:
                    self._vaciar()

        while True:
            try:
                if self.fin.is_set():
                    if self.activo:            # en pausa no se abre ningún fichero nuevo
                        volcar_y_marcar("fin_proceso")
                    else:
                        cerrar_fichero()
                    self.cerrado.set()
                    return
                if self.muerto:
                    volcar_y_marcar("libro5_desactivado")
                    self._estado("muerto")
                    self.cerrado.set()
                    return
                if time.time() - t_chk > 60:
                    t_chk = time.time()
                    apagado = self.INTERRUPTOR.exists()
                    actual = None
                    if st["f"] is not None and st["dia"]:
                        actual = Path(getattr(st["f"], "name", "") or "").name or None
                    libre = self._ajustar_presupuesto(actual)
                    if self.activo and (apagado or libre < self.MIN_LIBRE_GB):
                        self.desactivar("interruptor LIBRO5_OFF" if apagado else
                                        f"volumen con {libre:.1f} GB libres (< {self.MIN_LIBRE_GB})", definitivo=False)
                        pendiente.add("interruptor" if apagado else "pausa")
                    elif not self.activo and not apagado and libre >= self.MIN_LIBRE_GB + 0.5:   # sin estado absorbente
                        self._vaciar()         # lo encolado durante la pausa es de antes del hueco
                        if self._reanudar():
                            pendiente.add("reanudado")
                            _log(f"registro_libro5 REANUDADO: volumen con {libre:.1f} GB libres")
                    self._estado("activo" if self.activo else ("apagado" if apagado else "pausa"),
                                 "" if self.activo else f"libre={libre:.1f}GB fallos={fallos}")
                if not self.activo:
                    self._vaciar()
                    cerrar_fichero()
                    time.sleep(1.0)
                    continue
                try:
                    item = self.q.get(timeout=1.0)
                except queue.Empty:
                    item = None
                if item is not None:
                    escribir(*item)
                if st["f"] is not None and time.time() - t_flush > 5:
                    st["f"].flush()
                    t_flush = time.time()
                    if st["escrito"]:                  # solo cuenta un volcado CON datos nuevos
                        sanos += 1
                        st["escrito"] = False
                    if sanos >= self.SANO_FLUSHES:     # disco sano un rato: el contador de fallos vuelve a 0
                        fallos = 0
                    if self.descartes != desc_log:
                        dcr, dds, dll = getattr(self, "desc_cierre", 0), getattr(self, "desc_desact", 0), getattr(self, "desc_llena", 0)     # 2-Dic/v14: contadores propios por causa (llena + cierre + desact == total)
                        _log(f"registro_libro5: {self.descartes} filas descartadas (cola llena {dll}, post-cierre o cola no vaciada {dcr}, desactivacion/pausa/error {dds})")
                        desc_log = self.descartes
            except Exception as e:
                fallos += 1
                sanos = 0
                _log(f"registro_libro5: {type(e).__name__}: {e} (fallo {fallos}/{self.ESCRITURA_FALLOS_MAX})")
                cerrar_fichero()
                st["seq"] = max(st["seq"], st["intento"])   # seq nunca se repite entre ficheros
                st["n"] += 1
                pendiente.add("error_escritura")
                if fallos >= self.ESCRITURA_FALLOS_MAX:
                    self.desactivar(f"{fallos} errores de escritura")
                    volcar_y_marcar("libro5_desactivado")   # protegido: si el disco sigue fallando, solo cierra
                    self._estado("muerto", f"{fallos} errores de escritura")
                    self.cerrado.set()
                    return
                self.desactivar("reintento tras error de escritura", definitivo=False)   # el socket deja de encolar
                self._vaciar()
                self.fin.wait(min(300, 5 * 2 ** (fallos - 1)))   # se despierta si el proceso termina
                if self.fin.is_set():
                    continue
                self._vaciar()                 # lo que entrase en la carrera de la pausa es de antes del hueco
                try:
                    ok = self._ajustar_presupuesto(None) >= self.MIN_LIBRE_GB and not self.INTERRUPTOR.exists()
                except OSError:
                    ok = False
                if ok and self._reanudar():
                    _log("registro_libro5: se reanuda tras el error de escritura")


_REGISTRO = None
_LIBRO5 = None
_SUSC = {}                 # grupo -> tokens suscritos por su sesión viva (libro5: huecos al caer)
_DESEADOS = {"univ": [], "extra": [], "claves": {}, "ver": 0}
_DES_LOCK = threading.Lock()


def _hilo_stdin():
    f = sys.stdin.buffer
    while True:
        try:
            m = _leer_trama(f)
        except Exception:
            m = None
        if m is None:
            _cerrar_todo(1)
            _salir_ya()                             # EOF: el padre murió o cerró -> el hijo sale (2-Dic: cierre completo compartido; unica ruta de salida, rc 1)
        if m[0] == "tokens":
            if len(m) > 4 and _LIBRO5 is not None:      # ANTES de publicar la versión: el token ya está en libro5
                try:                                    # cuando el gestor lo suscriba (no se pierde su primer B)
                    _LIBRO5.meta(m[4])
                except Exception as e:
                    _LIBRO5.desactivar(f"{type(e).__name__}: {e}")
            with _DES_LOCK:
                _DESEADOS["univ"], _DESEADOS["extra"] = m[1], m[2]
                _DESEADOS["claves"] = m[3] if len(m) > 3 else {}
                if len(m) > 4 and _REGISTRO is not None:
                    try:
                        _REGISTRO.meta(m[4])
                    except Exception as e:
                        _log(f"registro_ms: meta fallida: {type(e).__name__}: {e}")
                _DESEADOS["ver"] += 1


# 05-Oct: UNA conexión por moneda#marco (+ "extra" para on-demand fuera del universo). Medido aislado (10 min, mismos
# tokens, a la vez): 1 conexión ~13 caídas 1013 y ~40 % menos mensajes recibidos; 3/6 conexiones por hash de token
# 10-12 caídas (los mercados en ventana viva -- ~10 mercados = 90 % de los price_changes -- caen juntos en un mismo
# trozo); 4 grupos por peso 4 caídas; 15 conexiones por moneda#marco 0 caídas y flujo completo. El límite es el buffer
# de envío del servidor POR CONEXIÓN, no nuestra lectura (Recv-Q ~0, RTT ~1,5 ms).
_GRUPOS = {}               # (hijo) grupo -> lista ordenada de tokens deseados (on-demand primero)
_GRUPOS_VER = {}           # (hijo) grupo -> versión (cambia cuando cambia su conjunto)


def _calcular_grupos():
    with _DES_LOCK:
        ver, univ, extra, claves = (_DESEADOS["ver"], list(_DESEADOS["univ"]), list(_DESEADOS["extra"]),
                                    dict(_DESEADOS["claves"]))
    grupos = {}
    for t in dict.fromkeys(extra + univ):            # on-demand por delante dentro de su grupo
        grupos.setdefault(claves.get(t, "extra"), []).append(t)
    return ver, grupos


def _huerfano(t):
    return not any(t in g for g in _GRUPOS.values())


async def _gestor(emisor):
    # esperar al primer conjunto deseado ANTES de conectar: el servidor cierra con 1008 "no subscribe received" si
    # el socket queda abierto sin suscripción (el padre tarda ~35 s en su primer universo al arrancar observadores)
    ver_vista, tareas = -1, {}
    if _REGISTRO is not None:
        tareas["__binance__"] = asyncio.create_task(_binance_registro())
    while True:
        ver, grupos = _calcular_grupos()
        if ver and ver != ver_vista:
            ver_vista = ver
            for k in list(_GRUPOS):
                if k not in grupos:
                    _GRUPOS.pop(k)
                    _GRUPOS_VER[k] = _GRUPOS_VER.get(k, 0) + 1
            for k, toks in grupos.items():
                if _GRUPOS.get(k) != toks:
                    _GRUPOS[k] = toks
                    _GRUPOS_VER[k] = _GRUPOS_VER.get(k, 0) + 1
            for t in [t for t in _LIB if _huerfano(t)]:
                _LIB.pop(t, None)
                _ULT.pop(t, None)
                _TOPQ.pop(t, None)
        if _REGISTRO is not None and tareas["__binance__"].done():
            tareas["__binance__"] = asyncio.create_task(_binance_registro())
        for k in list(_GRUPOS):
            if k not in tareas or tareas[k].done():
                tareas[k] = asyncio.create_task(_sesion_grupo(k, emisor))
        await asyncio.sleep(0.2)


def _bn_tomar_lock():
    """True si este proceso es (o pasa a ser) el escritor de Binance: flock exclusivo no bloqueante sobre BNREG_LOCK. El kernel lo libera al morir el proceso."""
    if _BN_LOCK_FD[0] is not None:
        return True
    try:
        REGISTRO_MS_DIR.mkdir(parents=True, exist_ok=True)
        fd = os.open(str(BNREG_LOCK), os.O_CREAT | os.O_RDWR, 0o644)
    except OSError as e:
        _log(f"registro_ms: no se puede abrir el lock de Binance ({type(e).__name__}: {e}); sigo en reserva")
        return False
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        os.close(fd)
        return False
    os.ftruncate(fd, 0)
    os.write(fd, f"hijo libro_estado_ws pid={os.getpid()}\n".encode())
    _BN_LOCK_FD[0] = fd
    return True


def _bn_soltar_lock():
    fd, _BN_LOCK_FD[0] = _BN_LOCK_FD[0], None
    if fd is not None:
        try:
            os.close(fd)
        except OSError:
            pass


def _bn_marca(evento, conn_id="", motivo=""):
    """Marca en binance_huecos_<dia>.csv (columnas de bnreg: evento,t_ms,conn_id,pid,motivo). O_APPEND: seguro con bnreg escribiendo el mismo fichero."""
    try:
        t = int(time.time() * 1000)
        ruta = REGISTRO_MS_DIR / f"binance_huecos_{time.strftime('%Y-%m-%d', time.gmtime(t / 1000))}.csv"
        fd = os.open(str(ruta), os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
        try:
            if os.fstat(fd).st_size == 0:
                os.write(fd, b"evento,t_ms,conn_id,pid,motivo\n")
            os.write(fd, f"{evento},{t},{conn_id},{os.getpid()},{str(motivo).replace(',', ';')}\n".encode())
        finally:
            os.close(fd)
    except OSError as e:
        _log(f"registro_ms: marca de hueco {evento} fallida: {type(e).__name__}: {e}")


def _bn_bnreg_espera():
    """True si bnreg anuncia `espera_lock` con latido fresco (<10 s): quiere recuperar el registro."""
    try:
        e = json.loads(BNREG_ESTADO.read_text())
        return e.get("estado") == "espera_lock" and time.time() - e["ts"] / 1000 < 10
    except Exception:
        return False


async def _binance_registro():
    """Mid de Binance (6 monedas) al registro cuando cambia, con hora de RECEPCIÓN en ms. Solo si este proceso tiene el lock de Binance (si no, RESERVA: reintenta cada 5 s, avisa UNA vez).
    Si asume y bnreg vuelve (espera_lock >= BNREG_CEDE_S), cede el lock una vez por episodio y vuelve a la reserva."""
    ult = {}
    avisado = False
    while True:                                                   # un episodio por vuelta: reserva -> cobertura -> (cesion) -> reserva
        while not _bn_tomar_lock():
            if not avisado:
                _log("registro_ms: Binance lo registra bnreg (lock tomado); este hijo queda en RESERVA y asume en <=5 s si bnreg cae")
                avisado = True
            await asyncio.sleep(BNREG_RESERVA_S)
        if avisado:
            _log("registro_ms: lock de Binance libre -> este hijo ASUME el registro de Binance")
        _bn_marca("hijo_asume", motivo="toma el lock de Binance" + (" tras reserva" if avisado else " (sin bnreg)"))
        avisado = False
        cede = [False]
        espera_desde = [None]

        async def vigilar_cesion(ws_ref):
            while not cede[0]:
                await asyncio.sleep(1.0)
                if _bn_bnreg_espera():
                    espera_desde[0] = espera_desde[0] or time.time()
                    if time.time() - espera_desde[0] >= BNREG_CEDE_S:
                        cede[0] = True
                        if ws_ref[0] is not None:
                            await ws_ref[0].close()
                else:
                    espera_desde[0] = None

        ws_ref = [None]
        vig = asyncio.create_task(vigilar_cesion(ws_ref))
        cid = 0
        try:
            while not cede[0]:
                try:
                    async with websockets.connect(BINANCE_WS, ping_interval=20, ping_timeout=20, max_queue=None) as ws:
                        ws_ref[0] = ws
                        cid += 1
                        _log("registro_ms: conectado a Binance bookTicker + aggTrade")
                        _bn_marca("hijo_conexion", cid)
                        async for raw in ws:
                            t_ms = int(time.time() * 1000)
                            try:
                                d = json.loads(raw).get("data")
                            except Exception:
                                d = None
                            if not isinstance(d, dict):        # no JSON / sin `data` dict: ignorar sin cerrar la conexion
                                continue
                            if d.get("e") == "aggTrade":
                                _REGISTRO.put(f"x,{d.get('T')},{d.get('s')},{d.get('p')},{d.get('q')},{int(bool(d.get('m')))},"
                                              f"{d.get('E')},{t_ms}\n")
                                continue
                            s, b, a = d.get("s"), d.get("b"), d.get("a")
                            if s and b and a and ult.get(s) != (b, a):
                                ult[s] = (b, a)
                                _REGISTRO.put(f"b,{t_ms},{s},{b},{a},{d.get('B')},{d.get('A')},\n")
                    if not cede[0]:
                        await asyncio.sleep(1)                 # cierre normal sin cesion: no reconectar en bucle cerrado
                except Exception as e:
                    if cede[0]:
                        break
                    _log(f"registro_ms: Binance caído: {type(e).__name__}: {e}; reconecta en 2 s")
                    _bn_marca("hijo_caida", cid, f"{type(e).__name__}")
                    await asyncio.sleep(2)
                finally:
                    ws_ref[0] = None
        finally:
            vig.cancel()
        # cesion: el socket ya esta cerrado; soltar el lock y dar tiempo a que bnreg lo tome (poll 1 s) antes de volver a competir
        _bn_soltar_lock()
        _bn_marca("hijo_cede", motivo=f"bnreg en espera_lock >= {BNREG_CEDE_S:.0f} s")
        _log(f"registro_ms: bnreg espera el lock >= {BNREG_CEDE_S:.0f} s: este hijo CEDE el registro de Binance y vuelve a la reserva")
        await asyncio.sleep(BNREG_POST_CESION_S)


async def _sesion_grupo(k, emisor):
    while k in _GRUPOS:
        try:
            await _una_sesion(k, emisor)
        except asyncio.CancelledError:
            _hueco_libro5(k, _SUSC.pop(k, ()), "cancelada")
            raise
        except Exception as e:
            _log(f"sesión caída [{k}]: {type(e).__name__}: {e}; reconecta en 2 s")
            _hueco_libro5(k, _SUSC.pop(k, ()), "caida")
            await asyncio.sleep(2)
        else:
            _hueco_libro5(k, _SUSC.pop(k, ()), "fin_sesion")


def _cerrar_libro5():
    if _LIBRO5 is not None:
        try:
            _LIBRO5.cerrar()
        except Exception:
            pass


_CIERRE_LK = threading.Lock()
_CIERRE = {"iniciado": False, "rc": 1}
_CIERRE_HECHO = threading.Event()
_CIERRE_PLAZO_S = 5.0          # plazo comun de los escritores; el failsafe duro es PLAZO + 2 s
_LISTOS = threading.Event()    # los escritores (libro5, maker_ms) ya estan construidos (o su construccion fallo)


def _salir_ya():
    """UNICA ruta de salida del hijo tras un cierre (rutas de senal, EOF/BrokenPipe y failsafe): el codigo lo fija quien inicio el cierre
    (128+senal, o 1 si fue perdida del padre), asi que es el mismo para el que cierra y para los que esperan."""
    os._exit(_CIERRE["rc"])


def _cerrar_tx():
    """libro5_tx es texto plano con buffer de 8 KB: un os._exit sin flush dejaba una linea cortada a mitad en cada reinicio.
    Marca `cerrado`: _txlog deja de escribir. Si el hilo del socket tiene el lock colgado (0,5 s) solo se marca (no se toca un fichero con un write en vuelo)
    y queda CONTADO en _TX['sin_cerrar']. flush y close en try independientes."""
    tomado = _TXLK.acquire(timeout=0.5)
    try:
        _TX["cerrado"] = True
        if not tomado:
            _TX["sin_cerrar"] = True
            return
        f = _TX.get("f")
        _TX["f"] = None
        if f is not None:
            try:
                if not f.closed:                 # tras una rotacion fallida puede quedar un fichero ya cerrado
                    f.flush()
            except Exception:
                pass
            finally:
                try:
                    f.close()
                except Exception:
                    pass
    finally:
        if tomado:
            _TXLK.release()


def _cerrar_todo(rc=1):
    """2-Dic: UN cierre compartido e idempotente de libro5 + maker_ms + libro5_tx para las RUTAS DE SALIDA del hijo (senal, EOF de stdin, BrokenPipe
    del emisor). El primero que llega lo ejecuta y fija el codigo de salida `rc` (avisa a los dos escritores a la vez y espera a ambos hasta un plazo
    comun); los demas BLOQUEAN hasta que acaba. Quien llama sale despues SIEMPRE por _salir_ya(). FAILSAFE: un Timer duro (plazo + 2 s) llama a
    _salir_ya pase lo que pase (flush/close colgados en el volumen): el hijo nunca queda vivo sin grabar. `_cerrar_libro5()` conserva su semantica
    original (solo libro5; la usan tests y llamantes ajenos)."""
    with _CIERRE_LK:
        primero = not _CIERRE["iniciado"]
        if primero:
            _CIERRE["iniciado"], _CIERRE["rc"] = True, rc
    if not primero:
        _CIERRE_HECHO.wait(_CIERRE_PLAZO_S + 3.0)
        return
    t_ini = time.time()
    vigilante = threading.Timer(_CIERRE_PLAZO_S + 2.0, _salir_ya)
    vigilante.daemon = True
    try:
        try:
            vigilante.start()
        except Exception:                        # sin hilos disponibles: se sigue sin failsafe (los cierres estan acotados por su plazo)
            pass
        _LISTOS.wait(max(0.5, _CIERRE_PLAZO_S - 1.0))   # una senal durante la construccion de los escritores espera a que existan (_main_hijo no construye los que falten)
        limite_esc = max(t_ini + _CIERRE_PLAZO_S, time.time() + 2.0)   # (v14) plazo UNICO desde t_ini (incluye la espera de _LISTOS), con >= 2 s tras ella: peor caso LISTOS 4,0 + 2,0 = 6,0 s < failsafe (PLAZO+2 = 7,0 s)
        escritores = [x for x in (_LIBRO5, _REGISTRO) if x is not None]
        d0 = {id(x): getattr(x, "descartes", 0) for x in escritores}     # snapshot: el log reporta los descartes DEL CIERRE (diferencia), no los acumulados
        for x in escritores:
            try:
                x.fin.set()
            except Exception:
                pass
        try:
            _cerrar_tx()                         # (v12) independiente de los escritores (acotado 0,5 s): se cierra en cuanto se avisa a los escritores, no al final
        except Exception:
            pass
        for x in escritores:
            try:
                x.cerrado.wait(max(0.0, limite_esc - time.time()))     # (v14) UN plazo compartido por ambos escritores
            except Exception:
                pass
        try:
            def dc(x):
                return getattr(x, "descartes", 0) - d0.get(id(x), 0) if x is not None else "n/d"
            _log(f"cierre limpio (rc {rc}): descartes_del_cierre registro_ms={dc(_REGISTRO)} (post_cierre={getattr(_REGISTRO, 'dc', {}).get('post', 'n/d')} "
                 f"cola_sin_vaciar={getattr(_REGISTRO, 'dc', {}).get('sin', 'n/d')} perdida_buffer_bytes={getattr(_REGISTRO, 'perdida_buffer_bytes', 'n/d')}) "
                 f"libro5={dc(_LIBRO5)} tx_tras_cierre={_TX.get('tras_cierre', 0)} tx_sin_cerrar={int(bool(_TX.get('sin_cerrar')))} log_fallidos={_LOG_FALLIDOS[0]} "
                 f"(descartes acumulados registro_ms={getattr(_REGISTRO, 'descartes', 'n/d')}) en {time.time() - t_ini:.2f} s")
        except Exception:
            pass
    finally:
        vigilante.cancel()
        _CIERRE_HECHO.set()


_SENAL_PIPE = [None, None]
_CERRADOR_OK = [True]
_SENALES = (signal.SIGHUP, signal.SIGTERM, signal.SIGINT)


def _noop_senal(signum, frame):
    """Existe para que el manejador C de CPython escriba en la tuberia (set_wakeup_fd). Si el hilo cerrador murio de forma anomala se restaura
    el comportamiento por defecto y se reenvia la senal (el proceso muere como antes del parche, nunca queda sordo)."""
    if not _CERRADOR_OK[0]:
        signal.signal(signum, signal.SIG_DFL)
        os.kill(os.getpid(), signum)


def _hilo_cerrador(r):
    """UNICO hilo que reacciona a las senales. Bloquea en la tuberia de despertar: el manejador a nivel C (signal.set_wakeup_fd) escribe ahi el numero
    de senal sin tomar ningun lock ni ejecutar codigo de la aplicacion, asi que no puede bloquear ni reentrar (una rafaga SIGHUP+SIGTERM solo apila
    bytes). Se lee hasta un byte de HUP/TERM/INT (otros se ignoran): las siguientes senales quedan sin leer (ignoradas) mientras dura el cierre,
    acotado por el failsafe de _cerrar_todo."""
    b = None
    try:
        while True:
            b = os.read(r, 1)
            if not b or b[0] in _SENALES:
                break
    except OSError:                              # incluye InterruptedError
        b = None
    if b:
        try:
            _cerrar_todo(128 + b[0])
        finally:
            _salir_ya()
    _CERRADOR_OK[0] = False                      # salida anomala sin cerrar: la proxima senal vuelve al comportamiento por defecto


def _instalar_cierre_limpio():
    """SIGHUP (screen -X quit de verify_deploy --restart: el hijo comparte grupo de procesos con el padre) / SIGTERM / SIGINT cerraban el hijo
    EN SECO y dejaban sin trailer el gzip de libro5_ms_* (03:20/10:20/22:20). SIGKILL/OOM no se pueden atrapar (<=5 s perdidos, legible).
    Debe llamarse desde el hilo principal. Si algo falla al instalar, se deja el comportamiento anterior (el hijo sigue funcionando)."""
    try:
        r, w = os.pipe()
        _SENAL_PIPE[0], _SENAL_PIPE[1] = r, w
        os.set_blocking(w, False)
        threading.Thread(target=_hilo_cerrador, args=(r,), daemon=True, name="cerrador").start()
        signal.set_wakeup_fd(w, warn_on_full_buffer=False)
        for sg in _SENALES:
            if signal.getsignal(sg) == signal.SIG_IGN:
                continue                         # heredada como ignorada (nohup, &): se respeta
            signal.signal(sg, _noop_senal)
    except Exception as e:
        _log(f"cierre limpio no instalado: {type(e).__name__}: {e}")


def _alta_libro5(k, toks):
    if _LIBRO5 is not None and not _LIBRO5.muerto:
        try:
            _LIBRO5.alta(k, list(toks))
        except Exception as e:
            _LIBRO5.desactivar(f"{type(e).__name__}: {e}")


def _hueco_libro5(k, toks, motivo):
    if _LIBRO5 is not None and not _LIBRO5.muerto:     # también en pausa: actualiza dueños (las G no se escriben)
        try:
            _LIBRO5.hueco(k, list(toks), motivo)
        except Exception as e:
            _LIBRO5.desactivar(f"{type(e).__name__}: {e}")


async def _una_sesion(k, emisor):
    async with websockets.connect(WS_URL, ping_interval=20, ping_timeout=20, open_timeout=10, max_queue=None) as ws:
        toks, ver_aplicada = list(_GRUPOS.get(k, [])), _GRUPOS_VER.get(k)
        if not toks:
            return
        # 30-Sep: suscribir 150+ tokens de golpe hace que el servidor mande todas las fotos del libro en una ráfaga,
        # llene SU buffer de envío y corte con 1013. Se suscribe en trozos de SUB_TROZO, uno cada SUB_PAUSA_S,
        # leyendo el socket entre medias; lo mismo para las altas posteriores.
        cola_sub, t_sub = collections.deque(toks[SUB_TROZO:]), time.time()
        t_ping = time.time()
        await ws.send(json.dumps({"type": "market", "assets_ids": toks[:SUB_TROZO]}))
        suscritos = set(toks)
        _alta_libro5(k, toks)
        _SUSC[k] = suscritos                            # libro5: mismos tokens que esta sesión (se marcan si cae)
        for t in toks:
            _LIB.setdefault(t, {"bids": {}, "asks": {}})
        _log(f"conectado [{k}], {len(toks)} tokens (lector en proceso separado, pid {os.getpid()})")
        while True:
            try:
                raw = await asyncio.wait_for(ws.recv(), RECV_TIMEOUT_S)
            except asyncio.TimeoutError:
                raw = None
            if _GRUPOS_VER.get(k) != ver_aplicada:
                ver_aplicada = _GRUPOS_VER.get(k)
                if k not in _GRUPOS:
                    return                                  # grupo retirado: cerrar la conexión
                deseados = _GRUPOS[k]
                nuevos = [t for t in deseados if t not in suscritos]
                _alta_libro5(k, nuevos)
                cola_sub.extend(nuevos)
                for t in nuevos:
                    _LIB.setdefault(t, {"bids": {}, "asks": {}})
                suscritos.update(nuevos)
                viejos = [t for t in suscritos if t not in set(deseados)]
                if viejos:
                    await ws.send(json.dumps({"assets_ids": viejos, "operation": "unsubscribe"}))
                    _hueco_libro5(k, viejos, "baja")
                    for t in viejos:
                        suscritos.discard(t)
                        if _huerfano(t):
                            _LIB.pop(t, None)
                            _ULT.pop(t, None)
            if cola_sub and time.time() - t_sub >= SUB_PAUSA_S:
                trozo = [cola_sub.popleft() for _ in range(min(SUB_TROZO, len(cola_sub)))]
                trozo = [t for t in trozo if t in suscritos]          # por si se dio de baja mientras esperaba
                if trozo:
                    await ws.send(json.dumps({"assets_ids": trozo, "operation": "subscribe"}))
                t_sub = time.time()
            # 05-Oct 16:40Z: con una conexión por moneda#marco, las tranquilas (60 min) caían con 1008 "no ping
            # received" (~30/h): el canal de mercado exige un PING de texto cada 10 s; el ping de protocolo no basta.
            if time.time() - t_ping >= PING_S:
                await ws.send("PING")
                t_ping = time.time()
            if not raw or raw == "PONG":
                continue
            _T_RECV[0] = int(time.time() * 1000)
            try:
                j = json.loads(raw)
            except Exception:
                if isinstance(raw, (bytes, bytearray)) or (isinstance(raw, str) and raw[:1] in "[{"):   # mensaje perdido
                    _hueco_libro5(k, suscritos, "json_ilegible")
                continue
            salida = []
            for e in (j if isinstance(j, list) else [j]):
                if isinstance(e, dict):
                    _aplicar(e, salida, k)
            emisor.extend(salida)


def _main_hijo():
    global _ES_HIJO
    _ES_HIJO = True
    _instalar_cierre_limpio()                       # 2-Dic: SIGHUP/SIGTERM/SIGINT -> cierre limpio de libro5, maker_ms y libro5_tx
    try:
        # 17-Oct (Javi: "hazlo con las otras vías", VPS descartado): el lector a nice -10. Medido con renice a mano
        # (12:18Z): sello->recepción p90 ~280 -> ~115 ms y p99 a la mitad con la máquina a load 12-23; la mediana ya
        # está en el suelo de red (~44 ms). Es ligero (~20 % de un núcleo): apenas resta CPU al resto.
        if os.getpriority(os.PRIO_PROCESS, 0) > -10:
            os.setpriority(os.PRIO_PROCESS, 0, -10)  # el padre corre a nice 10; el lector, por delante
    except OSError as e:
        _log(f"no se pudo subir la prioridad del hijo: {e}")
    global _REGISTRO, _LIBRO5
    try:
        if not _CIERRE["iniciado"]:                 # 2-Dic: senal durante el arranque: no se construyen escritores nuevos (nadie los cerraria)
            _REGISTRO = _Registro()
    except Exception as e:
        _log(f"registro_ms desactivado: {type(e).__name__}: {e}")
    if _REGISTRO is not None and not _CIERRE["iniciado"]:   # libro5 se apaga con el fichero _Libro5.INTERRUPTOR (persistente)
        try:
            _LIBRO5 = _Libro5()
        except Exception as e:
            _log(f"registro_libro5 desactivado: {type(e).__name__}: {e}")
    _LISTOS.set()                                   # 2-Dic: el cierre limpio puede asumir que los escritores existen (o no van a existir)
    emisor = _Emisor()
    threading.Thread(target=_hilo_stdin, daemon=True, name="stdin").start()
    while True:
        try:
            asyncio.run(_gestor(emisor))
        except Exception as e:
            _log(f"sesión caída: {type(e).__name__}: {e}; reconecta en 2 s")
        time.sleep(2)


if __name__ == "__main__":
    if "--hijo" in sys.argv:
        _main_hijo()
    else:
        iniciar(("5min", "15min"))
        while True:
            time.sleep(10)
            print(estado(), flush=True)
