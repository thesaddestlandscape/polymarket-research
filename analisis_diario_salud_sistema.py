#!/usr/bin/env python3
"""
analisis_diario_salud_sistema.py — Auditoría diaria de salud del pipeline
completo: rendimiento (¿algún paso se ha vuelto lento?), procesos (¿algo
lleva atascado?), disco, memoria RAM, integridad de datos (¿se ha perdido
algo?) y estado de despliegue (verify_deploy.py).

Origen (04-Ago, petición explícita Javi tras el incidente del mismo día:
shadow_postmortem.py atascado >10min en un fit O(n²)-ish que nadie había
medido, bloqueando resolve/nuevas señales con dinero real, sin que ningún
vigía existente lo detectara hasta que se investigó a mano por qué 3
trades no cerraban). "Tiene que funcionar engrasado perfectamente... no
podemos permitirnos otro incidente de estos" — este script es la versión
"convertido en código que se audite solo" de esa petición (mismo
principio que el resto del proyecto: nunca prometer acordarse mejor).

Compara SIEMPRE contra una línea base persistida (data/shadow/
salud_sistema_historico.json) -- un pipeline que tarda 8s hoy y tardaba
8s ayer es sano; uno que tarda 8s hoy pero tardaba 90s hace una semana ya
merece mirarlo aunque no haya cruzado ningún umbral fijo todavía.

Cero llamadas de red -- todo se lee de logs/ficheros/ps locales. Solo
lectura, no toca dinero ni config. Avisa por Telegram SOLO si encuentra
una anomalía real (mismo patrón que el resto de vigías) -- el reporte
completo (anomalía o no) siempre se persiste en salud_sistema_diaria.json
y se loguea, para que el protocolo de arranque de sesión lo revise cada
día, encuentre o no encuentre algo.

Cron sugerido (franja tranquila, después del resto de análisis diarios
06:xx, antes de la ventana de trading 08:30 UTC):
  08 7 * * * flock -n /tmp/salud_sistema.lock /root/polymarket-research/.venv/bin/python /root/polymarket-research/analisis_diario_salud_sistema.py >> /root/polymarket-research/logs/analisis_diario_salud_sistema.log 2>&1
"""
import csv
import json
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent
sys.path.insert(0, str(REPO))

DIR_SHADOW = REPO / "data" / "shadow"
DIR_LIVE = REPO / "data" / "live"
DIR_SPORTS = REPO / "data" / "sports"
FAST_LOG = REPO / "logs" / "fast.log"
HIST_PATH = DIR_SHADOW / "salud_sistema_historico.json"
HOY_PATH = DIR_SHADOW / "salud_sistema_diaria.json"

# Umbrales absolutos, además de la comparación contra histórico -- ver
# docstring del módulo: ambos criterios importan, no solo uno.
UMBRAL_CICLO_LENTO_S = 400  # 28-Sep (barrido de salud, hallazgo real): el
# valor original (120s) se fijó antes del rediseño del 18-Ago que desacopló
# shadow_postmortem.py del loop de resolve y lo throttleó a como mucho una
# vez cada POSTMORTEM_MIN_INTERVAL_S=600s (run_fast_mantenimiento.sh) --
# desde entonces esa pasada completa tarda 180-335s POR DISEÑO (documentado
# en el propio run_fast_mantenimiento.sh, crece con results.csv), no es un
# cuelgue. Con el umbral en 120s, resolve_postmortem_max_s (el máximo del
# día) lo cruza CADA día sin excepción -- falso positivo crónico que se
# mezclaba con anomalías reales de verdad (ej. el aviso del 28-Sep, 335s,
# junto al OOM real de analisis_fade_regimen_arquetipoA.py). La regresión
# de verdad (un ciclo que empieza a tardar mucho más que su propia línea
# base histórica, no solo más que un número fijo) ya la cubre el chequeo de
# abajo (p50 hoy > 3x p50 de ayer). 400s da margen sobre el máximo
# legítimo observado (334.9s, 28-Sep) sin acercarse al incidente real que
# motivó este check (04-Ago, >10min/600s+).
UMBRAL_PROCESO_COLGADO_S = 180  # un script de un solo ciclo (postmortem/
# resolve/predict/live_trade) vivo más de esto probablemente está atascado
UMBRAL_DISCO_LIBRE_PCT = 10.0
UMBRAL_TRADE_ABIERTO_TRAS_CIERRE_MIN = 20  # posición OPEN con end_date ya
# pasado hace más de esto -- exactamente el síntoma del incidente de hoy
UMBRAL_LOAD_RATIO = 3.0  # load average (5min) / nproc -- por encima de esto
# el sistema está sobresuscrito (05-Ago: load 9.6-15.4 en 2 cores, ratio
# 4.8-7.7, causó que git push fallara silenciosamente 4+ horas)
UMBRAL_PUSH_LAG_COMMITS = 15  # commits locales por delante de origin/main
# (ref local, sin fetch -- si el push lleva fallando un rato esto crece)


def _log(msg: str) -> None:
    ts = datetime.now(timezone.utc).isoformat(timespec="seconds")
    print(f"[{ts}] {msg}", flush=True)


def _sh(cmd: list[str]) -> str:
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=15).stdout
    except Exception as e:
        return f"__error__: {e}"


def medir_ciclos_pipeline(horas: float = 24) -> dict:
    """Duración de cada tramo resolve→postmortem de las últimas 24h
    (el tramo que hoy se atascó) + huecos entre ciclos live_trade
    consecutivos (detecta un stall aunque no pase por resolve/postmortem).

    08-Sep (barrido de salud, hallazgo real -- dos bugs que se enmascaraban
    entre sí): la versión anterior emparejaba cada línea "=== Shadow
    resolve ===" con la SIGUIENTE línea "=== Fin postmortem ===" de
    shadow_postmortem.py. Dos problemas:
    (1) desde que POSTMORTEM_MIN_INTERVAL_S=600 (04-Sep) hace que
    shadow_postmortem.py se salte la mayoría de ciclos de resolve, varios
    "Shadow resolve" consecutivos quedaban emparejados con el MISMO "Fin
    postmortem" futuro y distante -- inflando el conteo de "ciclos lentos"
    hasta 4x (verificado 08-Sep: 21 resolves vs solo 5 postmortems reales
    en una hora con la alerta disparada).
    (2) el propio "=== Fin postmortem ===" reutiliza el `ts` capturado al
    INICIO de shadow_postmortem.py::main() (nunca se refresca antes del
    print final) -- el timestamp que dice "Fin" es en realidad el de
    inicio, así que ni siquiera un emparejamiento 1:1 mediría el final
    real.
    Fix: usar las líneas `⏱ shadow_resolve.py: Xms` / `⏱ shadow_postmortem.py:
    Xms` / `⏭ shadow_postmortem.py: saltado` que escribe el WRAPPER
    (run_fast_mantenimiento.sh, vía time.time() real alrededor del
    subproceso) -- no dependen de ningún timestamp interno de los scripts,
    y cada resolve se empareja SOLO con el resultado (ejecutado o saltado)
    de su propia iteración, nunca con uno de una iteración futura.

    `horas`: ventana hacia atrás (default 24h, el snapshot diario). El
    vigía horario (vigia_pipeline_latencia.py) llama a esta misma función
    con horas=1 en vez de mantener su propia copia -- una sola
    implementación, sin que las dos puedan volver a divergir."""
    if not FAST_LOG.exists():
        return {"error": "fast.log no existe"}
    corte = datetime.now(timezone.utc) - timedelta(hours=horas)
    re_resolve_dur = re.compile(
        r"^\[([\d\-T:]+)Z\] \[mantenimiento\]\s+⏱ shadow_resolve\.py: (\d+)ms")
    re_postmortem_dur = re.compile(
        r"^\[([\d\-T:]+)Z\] \[mantenimiento\]\s+⏱ shadow_postmortem\.py: (\d+)ms")
    re_postmortem_skip = re.compile(
        r"^\[([\d\-T:]+)Z\] \[mantenimiento\]\s+⏭ shadow_postmortem\.py: saltado")
    re_live = re.compile(r"^\[([\d\-T:+]+)\] === live_trade ciclo")

    duraciones = []
    live_trade_ts = []
    pendiente_resolve_ms = None
    try:
        with open(FAST_LOG, encoding="utf-8", errors="replace") as f:
            for linea in f:
                m = re_resolve_dur.match(linea)
                if m:
                    try:
                        ts = datetime.strptime(m.group(1), "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc)
                    except ValueError:
                        pendiente_resolve_ms = None
                        continue
                    pendiente_resolve_ms = int(m.group(2)) if ts >= corte else None
                    continue
                m = re_postmortem_dur.match(linea)
                if m and pendiente_resolve_ms is not None:
                    duraciones.append((pendiente_resolve_ms + int(m.group(2))) / 1000.0)
                    pendiente_resolve_ms = None
                    continue
                m = re_postmortem_skip.match(linea)
                if m and pendiente_resolve_ms is not None:
                    # postmortem saltado a propósito (min interval) -- no es
                    # un ciclo resolve+postmortem lento, resolve solo cerró
                    # trades reales y siguió, no cuenta para este umbral.
                    pendiente_resolve_ms = None
                    continue
                m = re_live.match(linea)
                if m:
                    try:
                        ts = datetime.fromisoformat(m.group(1))
                    except ValueError:
                        continue
                    if ts >= corte:
                        live_trade_ts.append(ts)
    except Exception as e:
        return {"error": f"no se pudo leer fast.log: {e}"}

    huecos_live_trade = [
        (live_trade_ts[i + 1] - live_trade_ts[i]).total_seconds()
        for i in range(len(live_trade_ts) - 1)
    ]

    def _pctl(xs, p):
        if not xs:
            return None
        xs = sorted(xs)
        return xs[min(len(xs) - 1, int(len(xs) * p))]

    return {
        "n_ciclos_resolve_postmortem": len(duraciones),
        "resolve_postmortem_p50_s": round(_pctl(duraciones, 0.5), 1) if duraciones else None,
        "resolve_postmortem_p95_s": round(_pctl(duraciones, 0.95), 1) if duraciones else None,
        "resolve_postmortem_max_s": round(max(duraciones), 1) if duraciones else None,
        "resolve_postmortem_duraciones_s": [round(d, 1) for d in duraciones],
        "n_ciclos_live_trade": len(live_trade_ts),
        "hueco_live_trade_max_s": round(max(huecos_live_trade), 1) if huecos_live_trade else None,
    }


def medir_procesos_colgados() -> list[dict]:
    """Scripts de un solo ciclo (no procesos persistentes) que llevan
    vivos más de UMBRAL_PROCESO_COLGADO_S -- mismo síntoma que
    shadow_postmortem.py hoy. Los procesos persistentes normales (fast,
    slow, screens de ejecutores) se excluyen a propósito, viven días."""
    objetivo = {"shadow_postmortem.py", "shadow_resolve.py", "shadow_predict.py",
                "live_trade.py", "fetch_binance_klines.py", "shadow_resumen.py"}
    out = _sh(["ps", "-eo", "pid,etimes,cmd", "--no-headers"])
    colgados = []
    for linea in out.splitlines():
        partes = linea.strip().split(None, 2)
        if len(partes) < 3:
            continue
        pid, etimes, cmd = partes
        if not any(obj in cmd for obj in objetivo):
            continue
        try:
            etimes_i = int(etimes)
        except ValueError:
            continue
        if etimes_i > UMBRAL_PROCESO_COLGADO_S:
            colgados.append({"pid": pid, "cmd": cmd.strip(), "segundos_vivo": etimes_i})
    return colgados


def medir_deploy_stale() -> dict:
    """Reutiliza verify_deploy.py -- que ninguna screen persistente esté
    corriendo código de disco distinto del que tiene cargado."""
    try:
        import verify_deploy
        est = verify_deploy.estado()
        stale = [n for n, d in est.items() if d["veredicto"] not in ("FRESH", "PAUSADA")]
        return {"n_screens": len(est), "stale": stale}
    except Exception as e:
        return {"error": str(e)}


def medir_disco() -> dict:
    df = _sh(["df", "/"]).splitlines()
    pct_usado = None
    gb_libres = None
    if len(df) >= 2:
        partes = df[1].split()
        if len(partes) >= 5:
            try:
                pct_usado = float(partes[4].rstrip("%"))
                gb_libres = round(int(partes[3]) / 1024 / 1024, 2)
            except ValueError:
                pass

    def _du(path: Path) -> float | None:
        if not path.exists():
            return None
        out = _sh(["du", "-sm", str(path)])
        try:
            return round(int(out.split()[0]) / 1024, 2)
        except (ValueError, IndexError):
            return None

    return {
        "pct_usado": pct_usado,
        "gb_libres": gb_libres,
        "git_gb": _du(REPO / ".git"),
        "data_gb": _du(REPO / "data"),
        "datalogs_gb": _du(Path("/root/polymarket-research-datalogs")),
    }


def medir_ram() -> dict:
    try:
        info = {}
        with open("/proc/meminfo", encoding="utf-8") as f:
            for linea in f:
                k, v = linea.split(":", 1)
                info[k] = int(v.strip().split()[0])  # kB
        total = info.get("MemTotal", 0)
        disponible = info.get("MemAvailable", 0)
        return {
            "ram_total_gb": round(total / 1024 / 1024, 2),
            "ram_disponible_gb": round(disponible / 1024 / 1024, 2),
            "ram_pct_libre": round(100 * disponible / total, 1) if total else None,
        }
    except Exception as e:
        return {"error": str(e)}


def medir_integridad_datos() -> dict:
    """(a) trades.csv: filas OPEN cuyo end_date ya pasó hace más de
    UMBRAL_TRADE_ABIERTO_TRAS_CIERRE_MIN -- exactamente el síntoma del
    incidente de hoy (3 trades reales sin cerrar). (b) results.csv/
    trades.csv: el nº de filas NO puede haber bajado respecto de ayer --
    una caída real indicaría pérdida de datos (corrupción, sobrescritura
    accidental), nunca es normal en ficheros append-only."""
    salida = {}
    ahora = datetime.now(timezone.utc)

    trades_path = DIR_LIVE / "trades.csv"
    atascados = []
    n_trades = 0
    try:
        with open(trades_path, encoding="utf-8") as f:
            for row in csv.DictReader(f):
                n_trades += 1
                if row.get("status") != "OPEN":
                    continue
                end_str = (row.get("end_date") or "").replace("Z", "+00:00")
                try:
                    end_dt = datetime.fromisoformat(end_str)
                    if end_dt.tzinfo is None:
                        end_dt = end_dt.replace(tzinfo=timezone.utc)
                except Exception:
                    continue
                edad_min = (ahora - end_dt).total_seconds() / 60
                if edad_min > UMBRAL_TRADE_ABIERTO_TRAS_CIERRE_MIN:
                    atascados.append({
                        "market_id": row.get("market_id"), "strategy": row.get("strategy"),
                        "subtype": row.get("subtype"), "minutos_desde_cierre": round(edad_min, 1),
                    })
    except FileNotFoundError:
        salida["trades_csv_error"] = "no existe"

    results_path = DIR_SHADOW / "results.csv"
    n_results = 0
    try:
        with open(results_path, encoding="utf-8") as f:
            n_results = sum(1 for _ in f) - 1
    except FileNotFoundError:
        salida["results_csv_error"] = "no existe"

    salida["trades_abiertos_atascados"] = atascados
    salida["n_trades_total"] = n_trades
    salida["n_results_total"] = n_results
    return salida


def medir_integridad_datos_sports() -> dict:
    """27-Ago noche (petición explícita Javi, auditoría de paridad
    cripto/sports): mismo chequeo (a) que medir_integridad_datos() pero
    para data/sports/trades.csv -- antes de hoy, ESTE ledger era invisible
    para el barrido diario de salud, exactamente el mismo punto ciego que
    motivó crear medir_integridad_datos() para cripto el 04-Ago. Sin
    trades reales todavía (n=0), pero el mecanismo ya vigila desde antes
    del primer trade, mismo criterio que el resto de infraestructura de
    sports construida hoy."""
    salida = {}
    ahora = datetime.now(timezone.utc)

    trades_path = DIR_SPORTS / "trades.csv"
    atascados = []
    n_trades = 0
    try:
        with open(trades_path, encoding="utf-8") as f:
            for row in csv.DictReader(f):
                n_trades += 1
                if row.get("status") != "OPEN":
                    continue
                end_str = (row.get("end_date") or "").replace("Z", "+00:00")
                try:
                    end_dt = datetime.fromisoformat(end_str)
                    if end_dt.tzinfo is None:
                        end_dt = end_dt.replace(tzinfo=timezone.utc)
                except Exception:
                    continue
                edad_min = (ahora - end_dt).total_seconds() / 60
                if edad_min > UMBRAL_TRADE_ABIERTO_TRAS_CIERRE_MIN:
                    atascados.append({
                        "market_id": row.get("market_id"), "categoria": row.get("categoria"),
                        "tipo": row.get("tipo"), "minutos_desde_cierre": round(edad_min, 1),
                    })
    except FileNotFoundError:
        salida["trades_csv_error"] = "no existe (sin trades reales todavía)"

    salida["trades_abiertos_atascados"] = atascados
    salida["n_trades_total"] = n_trades
    return salida


def medir_carga_sistema() -> dict:
    """Load average + nº de cores -- ratio>UMBRAL_LOAD_RATIO sostenido
    revienta operaciones CPU-intensivas (git pack-objects el 05-Ago) sin
    que ningún otro check lo capture (RAM y disco pueden estar sanos con
    el sistema totalmente atascado de CPU)."""
    try:
        with open("/proc/loadavg", encoding="utf-8") as f:
            l1, l5, l15 = (float(x) for x in f.read().split()[:3])
    except Exception as e:
        return {"error": str(e)}
    try:
        nproc = int(_sh(["nproc"]).strip())
    except Exception:
        nproc = 1
    n_procesos = len(_sh(["ps", "-eo", "pid", "--no-headers"]).splitlines())
    return {
        "load1": l1, "load5": l5, "load15": l15, "nproc": nproc,
        "ratio5": round(l5 / nproc, 2) if nproc else None,
        "n_procesos_total": n_procesos,
    }


def medir_oom_kills() -> dict:
    """OOM-kills reales del kernel en las últimas 24h (journalctl -k).

    Origen (02-Sep, hallazgo real en barrido de sesión): 2 outliers de
    vigia_pipeline_latencia.py (08:02 y 13:02 UTC, ciclos de hasta 1234s)
    resultaron coincidir EXACTAMENTE con 2 OOM-kills reales del kernel
    (07:01 y 12:35 UTC, procesos python matados con 1.9GB y 3.6GB de RSS,
    RAM disponible cayendo 71%→46%→18.8% en 3 días). El resto del barrido
    (load5/ratio5, RAM% libre, procesos colgados) daba pistas indirectas
    pero ninguno confirmaba la causa real -- el kernel matando procesos a
    mitad de ciclo explica exactamente por qué un ciclo aparece "colgado"
    ~10-20min (se reinicia y repite trabajo) sin que ningún proceso quede
    vivo más de UMBRAL_PROCESO_COLGADO_S para que medir_procesos_colgados()
    lo cace. Mismo principio que el resto del script: convertir el hallazgo
    en código que se audite solo, en vez de depender de que alguien lo
    busque a mano en dmesg."""
    try:
        out = _sh(["journalctl", "-k", "--since", "-24h", "--no-pager"])
    except Exception as e:
        return {"error": str(e), "n_oom_kills_24h": None}
    eventos = []
    for linea in out.splitlines():
        if "Out of memory: Killed process" not in linea:
            continue
        m = re.match(r"^(\w+ \d+ [\d:]+)", linea)
        ts = m.group(1) if m else None
        m2 = re.search(r"Killed process (\d+) \((\S+)\).*?anon-rss:(\d+)kB", linea)
        eventos.append({
            "ts": ts,
            "pid": m2.group(1) if m2 else None,
            "nombre": m2.group(2) if m2 else None,
            "rss_mb": round(int(m2.group(3)) / 1024, 1) if m2 else None,
        })
    return {"n_oom_kills_24h": len(eventos), "eventos": eventos}


UMBRAL_VIGIA_STALE_H = 48  # log de vigía sin tocar en más de esto: puede
# llevar tiempo muerto sin que nadie note que dejó de correr

_PATRON_FALLO_VIGIA = re.compile(
    r"TimeoutExpired|Traceback \(most recent call last\)|murió:|ERROR \w+Error"
)
_LINEA_TRACEBACK = re.compile(
    r"\s|Traceback \(most recent call last\)|During handling|The above exception|Error in sys\.excepthook"
    r"|Original exception was|[\w.]*(Error|Exception|Exit|Interrupt)\b"
)


def medir_gates_obsoletos() -> dict:
    """21-Sep: JSON de gates que deciden dinero real con mas antiguedad que su maximo (o ausentes).
    Las guardias de gate_frescura.py ya BLOQUEAN el trade (fail-closed); esto lo hace VISIBLE."""
    try:
        from gate_frescura import informe_gates
        malos = informe_gates()
    except Exception as e:  # el informe de salud nunca debe caerse por esto
        return {"n_gates_obsoletos": 0, "gates": [], "error": f"{type(e).__name__}: {e}"}
    return {"n_gates_obsoletos": len(malos), "gates": malos}


def medir_vigias_rotos() -> dict:
    """07-Sep, petición explícita Javi tras encontrar EN EL MISMO DÍA 3
    vigías distintos (vigia_gate_bucket_propio.py, vigia_gate_calibracion.py,
    vigia_gate_bucket_wallet_mirror.py) fallando por timeout durante horas
    o días sin que nadie lo notara -- uno de ellos bloqueaba el gate que
    el ejecutor REAL de WALLET_MIRROR (dinero real) necesita para operar,
    parado desde las 01:28 UTC sin que ninguna alerta lo señalara ("no
    podemos permitirlo, el sistema tiene que vigilar esto", textual).
    Root cause común los 3 casos: subprocess.run(timeout=N) con N fijado
    cuando el análisis era rápido, sin margen para el crecimiento de
    results.csv/CSVs derivados -- mismo patrón que ya causó el incidente
    de shadow_postmortem.py del 04-Ago que motivó este script.

    Barato y sin red: escanea la COLA (últimas ~40 líneas) de cada
    logs/vigia_*.log tocado en las últimas UMBRAL_VIGIA_STALE_H horas,
    busca el patrón de fallo (TimeoutExpired/Traceback/"murió:"/errores
    con nombre de excepción) en esas últimas líneas -- si el fallo está
    ahí, la ÚLTIMA ejecución registrada de ese vigía fracasó. No es
    100% infalible (un vigía que loguea mucho tras el fallo podría
    empujarlo fuera de la cola), pero mismo criterio de "barato, no
    perfecto" que el resto de este script."""
    logs_dir = REPO / "logs"
    ahora = datetime.now(timezone.utc)
    rotos = []
    for path in sorted(logs_dir.glob("vigia_*.log")):
        try:
            mtime = datetime.fromtimestamp(path.stat().st_mtime, timezone.utc)
        except OSError:
            continue
        if (ahora - mtime).total_seconds() > UMBRAL_VIGIA_STALE_H * 3600:
            continue  # no tocado recientemente -- no hay ejecución reciente que auditar
        try:
            lineas = path.read_text(encoding="utf-8", errors="replace").splitlines()
        except Exception:
            continue
        cola = lineas[-40:]
        # 09-Sep (hallazgo real, barrido de salud): "cualquier fallo en las
        # últimas 40 líneas" daba falso positivo en vigías de cron diario
        # (ej. vigia_gate_calibracion.py, cron 06:59 UTC, log de 133 líneas
        # totales) -- un timeout viejo YA ARREGLADO (07-Sep, timeout 120s->
        # 400s) seguía dentro de la ventana de 40 líneas días después,
        # aunque la corrida MÁS RECIENTE hubiera terminado bien. Ahora solo
        # cuenta como "roto" si el ÚLTIMO fallo detectado no tiene ninguna
        # línea de contenido real detrás -- si el vigía siguió escribiendo
        # (señal de que terminó su ciclo, con o sin éxito) después del
        # último fallo, se considera recuperado.
        idx_fallos = [i for i, l in enumerate(cola) if _PATRON_FALLO_VIGIA.search(l)]
        if idx_fallos:
            ultimo_fallo_idx = idx_fallos[-1]
            # 08-Oct: el cuerpo del propio traceback (líneas "File ...", la
            # excepción final, "Original exception was:" de apport) NO es
            # señal de recuperación: vigia_5m_barato_forward.py murió 3 veces
            # por MemoryError sin aparecer aquí. Solo cuentan líneas ajenas.
            hay_lineas_despues = any(l.strip() and not _LINEA_TRACEBACK.match(l)
                                     for l in cola[ultimo_fallo_idx + 1:])
            if not hay_lineas_despues:
                rotos.append({
                    "log": path.name,
                    "mtime_utc": mtime.isoformat(timespec="seconds"),
                    "ultima_linea_fallo": cola[ultimo_fallo_idx][:200],
                })
    return {"n_vigias_rotos": len(rotos), "vigias": rotos}


def medir_git_push_lag() -> dict:
    """Commits en HEAD por delante de la referencia LOCAL origin/main (sin
    fetch -- cero red, cero coste). Si el push lleva fallando, esta ref no
    avanza y el número crece cada ciclo -- exactamente el síntoma del
    05-Ago (push fallando desde 02:35 UTC, 4+ horas sin que nadie lo viera
    hasta que se intentó pushear a mano)."""
    try:
        out = _sh(["git", "-C", str(REPO), "rev-list", "--count", "origin/main..HEAD"])
        lag = int(out.strip())
        return {"commits_sin_pushear": lag}
    except Exception as e:
        return {"error": str(e)}


def main() -> int:
    _log("=== auditoría diaria de salud del sistema ===")
    reporte = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "pipeline": medir_ciclos_pipeline(),
        "procesos_colgados": medir_procesos_colgados(),
        "deploy": medir_deploy_stale(),
        "disco": medir_disco(),
        "ram": medir_ram(),
        "integridad_datos": medir_integridad_datos(),
        "integridad_datos_sports": medir_integridad_datos_sports(),
        "carga_sistema": medir_carga_sistema(),
        "oom_kills": medir_oom_kills(),
        "git_push": medir_git_push_lag(),
        "vigias_rotos": medir_vigias_rotos(),
        "gates_obsoletos": medir_gates_obsoletos(),
    }

    # Comparación contra ayer (histórico persistido) -- ver docstring:
    # importa tanto el umbral absoluto como la tendencia frente a la línea
    # base propia del sistema.
    historico = []
    if HIST_PATH.exists():
        try:
            historico = json.loads(HIST_PATH.read_text(encoding="utf-8"))
        except Exception:
            historico = []
    ayer = historico[-1] if historico else None

    anomalias = []
    p = reporte["pipeline"]
    if p.get("resolve_postmortem_max_s") and p["resolve_postmortem_max_s"] > UMBRAL_CICLO_LENTO_S:
        anomalias.append(f"⏱️ ciclo resolve+postmortem tardó {p['resolve_postmortem_max_s']:.0f}s "
                          f"(umbral {UMBRAL_CICLO_LENTO_S}s)")
    if ayer and p.get("resolve_postmortem_p50_s") and ayer.get("pipeline", {}).get("resolve_postmortem_p50_s"):
        hoy_p50 = p["resolve_postmortem_p50_s"]
        ayer_p50 = ayer["pipeline"]["resolve_postmortem_p50_s"]
        if ayer_p50 > 0 and hoy_p50 > ayer_p50 * 3 and hoy_p50 > 10:
            anomalias.append(f"📈 ciclo resolve+postmortem p50 subió de {ayer_p50:.1f}s a {hoy_p50:.1f}s "
                              f"(>3x) -- posible regresión de rendimiento")

    if reporte["procesos_colgados"]:
        for pc in reporte["procesos_colgados"]:
            anomalias.append(f"🚨 proceso colgado: {pc['cmd']} ({pc['segundos_vivo']}s vivo)")

    if reporte["deploy"].get("stale"):
        anomalias.append(f"⚠️ screens STALE (código en disco != código cargado): "
                          f"{', '.join(reporte['deploy']['stale'])}")

    d = reporte["disco"]
    if d.get("pct_usado") and d["pct_usado"] > (100 - UMBRAL_DISCO_LIBRE_PCT):
        anomalias.append(f"💾 disco al {d['pct_usado']:.0f}% ({d.get('gb_libres')}GB libres)")

    r = reporte["ram"]
    if r.get("ram_pct_libre") is not None and r["ram_pct_libre"] < 10:
        anomalias.append(f"🧠 RAM disponible {r['ram_pct_libre']:.0f}% libre")

    integ = reporte["integridad_datos"]
    if integ.get("trades_abiertos_atascados"):
        for t in integ["trades_abiertos_atascados"]:
            anomalias.append(f"⛔ trade real OPEN sin cerrar {t['minutos_desde_cierre']:.0f}min "
                              f"tras su cierre: {t['strategy']}#{t['subtype']} ({t['market_id']})")

    integ_sp = reporte["integridad_datos_sports"]
    if integ_sp.get("trades_abiertos_atascados"):
        for t in integ_sp["trades_abiertos_atascados"]:
            anomalias.append(f"⛔ trade SPORTS real OPEN sin cerrar {t['minutos_desde_cierre']:.0f}min "
                              f"tras su cierre: {t['categoria']}#{t['tipo']} ({t['market_id']})")
    cs = reporte["carga_sistema"]
    if cs.get("ratio5") is not None and cs["ratio5"] > UMBRAL_LOAD_RATIO:
        anomalias.append(f"🔥 CPU sobresuscrita: load5={cs['load5']} en {cs['nproc']} cores "
                          f"(ratio={cs['ratio5']}x, umbral {UMBRAL_LOAD_RATIO}x) -- "
                          f"{cs.get('n_procesos_total')} procesos vivos")

    oom = reporte["oom_kills"]
    if oom.get("n_oom_kills_24h"):
        procesos = ", ".join(f"{e.get('nombre')}(pid {e.get('pid')}, {e.get('rss_mb')}MB)" for e in oom["eventos"])
        anomalias.append(f"💀 {oom['n_oom_kills_24h']} OOM-kill(s) del kernel en 24h: {procesos}")

    gp = reporte["git_push"]
    if gp.get("commits_sin_pushear", 0) > UMBRAL_PUSH_LAG_COMMITS:
        anomalias.append(f"📡 git push atascado: {gp['commits_sin_pushear']} commits locales "
                          f"sin llegar a GitHub (umbral {UMBRAL_PUSH_LAG_COMMITS}) -- riesgo de "
                          f"pérdida si el VPS cae")

    go = reporte.get("gates_obsoletos", {})
    for g in go.get("gates", []):
        if g.get("nota"):
            anomalias.append(f"⚠️ {g['nota']}")
            continue
        anomalias.append(f"⛔ gate OBSOLETO (el ejecutor real NO opera con él): {g['gate']} "
                         f"{'ausente' if g['antiguedad_h'] is None else str(g['antiguedad_h']) + 'h'} "
                         f"(máx {g['maximo_h']}h)")

    vr = reporte["vigias_rotos"]
    if vr.get("n_vigias_rotos"):
        for v in vr["vigias"]:
            anomalias.append(f"🚨 vigía roto: {v['log']} (última ejecución falló, mtime "
                              f"{v['mtime_utc']}) -- {v['ultima_linea_fallo']}")

    if ayer:
        ayer_integ = ayer.get("integridad_datos", {})
        for campo, etiqueta in (("n_trades_total", "trades.csv"), ("n_results_total", "results.csv")):
            hoy_n = integ.get(campo)
            ayer_n = ayer_integ.get(campo)
            if hoy_n is not None and ayer_n is not None and hoy_n < ayer_n:
                anomalias.append(f"🔴 {etiqueta} tiene MENOS filas que ayer ({hoy_n} < {ayer_n}) "
                                  f"-- posible pérdida de datos")

        ayer_integ_sp = ayer.get("integridad_datos_sports", {})
        hoy_n_sp = integ_sp.get("n_trades_total")
        ayer_n_sp = ayer_integ_sp.get("n_trades_total")
        if hoy_n_sp is not None and ayer_n_sp is not None and hoy_n_sp < ayer_n_sp:
            anomalias.append(f"🔴 sports/trades.csv tiene MENOS filas que ayer "
                              f"({hoy_n_sp} < {ayer_n_sp}) -- posible pérdida de datos")

    reporte["anomalias"] = anomalias
    reporte["estado"] = "ANOMALIA" if anomalias else "OK"

    HOY_PATH.write_text(json.dumps(reporte, indent=2, ensure_ascii=False), encoding="utf-8")
    historico.append(reporte)
    historico = historico[-90:]  # 90 días de histórico, mismo horizonte que la retención de datos
    HIST_PATH.write_text(json.dumps(historico, indent=2, ensure_ascii=False), encoding="utf-8")

    _log(f"pipeline: p50={p.get('resolve_postmortem_p50_s')}s p95={p.get('resolve_postmortem_p95_s')}s "
         f"max={p.get('resolve_postmortem_max_s')}s (n={p.get('n_ciclos_resolve_postmortem')})")
    _log(f"disco: {d.get('pct_usado')}% usado, {d.get('gb_libres')}GB libres, "
         f".git={d.get('git_gb')}GB, data={d.get('data_gb')}GB")
    _log(f"ram: {r.get('ram_pct_libre')}% libre ({r.get('ram_disponible_gb')}GB de {r.get('ram_total_gb')}GB)")
    _log(f"integridad: {integ.get('n_trades_total')} trades, {integ.get('n_results_total')} results, "
         f"{len(integ.get('trades_abiertos_atascados', []))} atascados")
    _log(f"integridad sports: {integ_sp.get('n_trades_total')} trades, "
         f"{len(integ_sp.get('trades_abiertos_atascados', []))} atascados")
    _log(f"carga: load5={cs.get('load5')} nproc={cs.get('nproc')} ratio5={cs.get('ratio5')} "
         f"procesos={cs.get('n_procesos_total')} | git_push_lag={gp.get('commits_sin_pushear')} commits")
    _log(f"estado: {reporte['estado']} ({len(anomalias)} anomalía(s))")

    if anomalias:
        try:
            from shadow_digest import enviar_telegram
            texto = "🔧 *Auditoría diaria de salud del sistema — ANOMALÍAS*\n\n" + "\n".join(anomalias)
            ok = enviar_telegram(texto)
            _log(f"aviso Telegram enviado (ok={ok})")
        except Exception as e:
            _log(f"no se pudo enviar Telegram: {e}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
