#!/usr/bin/env python3
"""vigia_chainlink_fuente_real.py -- cron */5 (02-Dic, incidente RTDS -> PolyBolt).

¿Siguen llegando ticks Chainlink REALES (source=chainlink) a data/prices/chainlink_HOY.csv?
Desde el 02-Dic los escribe fetch_polybolt_prices.py (PolyBolt price.crypto provider=chainlink;
RTDS responde 400 "moved to PolyBolt"). PRECIERRE/NAIVE live y ~20 lectores dependen de ese CSV.

Regla: un activo está CAÍDO si no hay ninguna fila source=chainlink suya con timestamp_utc
(recepción) en los últimos VENTANA_S. Lee solo la cola de los ficheros (hoy y ayer).
Telegram con latch por ESTADO ("caido" / "ok"), sin valores recalculados en la clave: avisa al
entrar en caído y al recuperarse; el detalle (activos, segundos) va en el texto, no en la clave.
Segundo chequeo (SEMÁNTICA, el riesgo del 02-Oct: PolyBolt llegó a servir con provider=chainlink
una MEDIA de ~35 s en vez del tick): en los cierres de 5 min recientes, la media de los ticks
source=chainlink con ws_timestamp en [e-62, e-3] debe reproducir el twap60 oficial de PolyBolt
(medido 29-Nov: mediana ~1e-4 bps, máx 0,55). Si la mediana supera UMBRAL_SEM_BPS con >= N_SEM_MIN
cierres -> estado "rara" (latch propio, misma regla de transiciones).
Salida: data/live/vigia_chainlink_fuente_real_latch.json + log en stdout.
--test-alerta: fuerza el estado caído en memoria (sin tocar latch ni enviar) para probar la lógica.
"""
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent
DIR_PRICES = REPO / "data" / "prices"
LATCH = REPO / "data" / "live" / "vigia_chainlink_fuente_real_latch.json"
ACTIVOS = ("BTC", "ETH", "SOL", "XRP", "DOGE", "BNB")
VENTANA_S = 300
COLA_BYTES = 1_048_576  # ~45 min de las 6 monedas a 1/s
COLA_POLYBOLT_BYTES = 3_145_728  # ~45 min de polybolt (pyth+chainlink+twap60)
UMBRAL_SEM_BPS = 0.5     # 3-Dic: 0,05 calibrado con RTDS (~1e-4); con PolyBolt-tick la mediana oscila 0,001-0,064 bps con 60/60 ticks y ventana
                         # exacta (falsos avisos). 0,5 bps = 8x el ruido maximo visto y 4x por debajo del margen minimo de decision (2 bps).
UMBRAL_AC1 = 0.7         # 3-Dic: discriminador directo del fallo del 02-Oct: autocorrelacion lag-1 de los retornos 1 s. Ticks reales 0,13-0,31 (1.200 ticks, 3-Dic);
                         # una media movil de ~35 s da ~0,97. "rara" si la mediana entre monedas supera UMBRAL_AC1.
N_SEM_MIN = 6


def _cola(f: Path, n: int) -> list:
    try:
        with open(f, "rb") as fh:
            fh.seek(0, 2)
            fh.seek(max(0, fh.tell() - n))
            return fh.read().decode("utf-8", "replace").splitlines()[1:]
    except OSError:
        return []


def ultima_recepcion(ahora: datetime, ticks: dict | None = None) -> dict:
    """último timestamp_utc (recepción) de filas source=chainlink por activo.
    Si se pasa `ticks`, lo rellena con {activo: {ws_ts_ms: precio}}."""
    ult: dict = {}
    for d in (ahora - timedelta(days=1), ahora):
        for linea in _cola(DIR_PRICES / f"chainlink_{d:%Y-%m-%d}.csv", COLA_BYTES):
            c = linea.split(",")
            if len(c) != 5 or c[4].strip() != "chainlink" or c[1] not in ACTIVOS:
                continue
            try:
                t = datetime.fromisoformat(c[0])
            except ValueError:
                continue
            if c[1] not in ult or t > ult[c[1]]:
                ult[c[1]] = t
            if ticks is not None:
                try:
                    ticks.setdefault(c[1], {})[int(float(c[3]))] = float(c[2])
                except ValueError:
                    pass
    return ult


def desvio_twap_bps(ticks: dict, ahora: datetime) -> list:
    """|twap60 oficial / media ticks [e-62, e-3] - 1| en bps, por (activo, cierre 5 min)."""
    tw: dict = {}
    for d in (ahora - timedelta(days=1), ahora):
        for linea in _cola(DIR_PRICES / f"polybolt_{d:%Y-%m-%d}.csv", COLA_POLYBOLT_BYTES):
            c = linea.split(",")
            if len(c) != 7 or c[2] != "twap60" or c[5] != "0":
                continue
            try:
                e = int(float(c[4]))
                if e % 300000 == 0:
                    tw[(c[1], e)] = float(c[3])
            except ValueError:
                continue
    out = []
    for (a, e), v in tw.items():
        vals = [p for t, p in ticks.get(a, {}).items() if e - 62000 <= t <= e - 3000]
        if len(vals) >= 50:
            out.append(abs(v / (sum(vals) / len(vals)) - 1) * 1e4)
    return out


def evaluar(ult: dict, ahora: datetime) -> list:
    caidos = []
    for a in ACTIVOS:
        t = ult.get(a)
        if t is None or (ahora - t).total_seconds() > VENTANA_S:
            caidos.append((a, None if t is None else int((ahora - t).total_seconds())))
    return caidos


def main() -> int:
    ahora = datetime.now(timezone.utc)
    ticks: dict = {}
    caidos = evaluar(ultima_recepcion(ahora, ticks), ahora)
    desv = sorted(desvio_twap_bps(ticks, ahora))
    med = desv[len(desv) // 2] if desv else None
    acs = []
    for d in ticks.values():
        ts_ = sorted(d)[-1200:]
        r = [d[ts_[i + 1]] / d[ts_[i]] - 1 for i in range(len(ts_) - 1)]
        if len(r) >= 300:
            m = sum(r) / len(r); v = sum((x - m) ** 2 for x in r)
            if v > 0:
                acs.append(sum((r[i] - m) * (r[i + 1] - m) for i in range(len(r) - 1)) / v)
    ac1 = sorted(acs)[len(acs) // 2] if acs else None
    sem = "rara" if ((len(desv) >= N_SEM_MIN and med > UMBRAL_SEM_BPS) or (ac1 is not None and ac1 > UMBRAL_AC1)) else "ok"
    if "--test-alerta" in sys.argv:
        caidos = [(a, None) for a in ACTIVOS]
    estado = "caido" if caidos else "ok"
    detalle = ", ".join(f"{a} ({'sin filas' if s is None else f'{s}s'})" for a, s in caidos)
    print(f"[{ahora:%Y-%m-%dT%H:%M:%SZ}] estado={estado} {detalle} | semantica={sem} "
          f"(twap60 vs media ticks [e-62,e-3]: n={len(desv)} mediana={med if med is None else round(med, 5)} bps "
          f"max={round(desv[-1], 3) if desv else None}; autocorr1 ticks={ac1 if ac1 is None else round(ac1, 3)})", flush=True)
    if "--test-alerta" in sys.argv:
        print("(test: no se toca el latch ni se envía Telegram)")
        return 0
    try:
        latch = json.loads(LATCH.read_text())
    except (OSError, ValueError):
        latch = {}
    textos = {
        ("estado", "caido"): (f"🚨 Chainlink REAL caído: sin filas source=chainlink en chainlink_*.csv en {VENTANA_S}s: "
                              f"{detalle}. PRECIERRE/NAIVE no opera esos activos. Revisar logs/polybolt.log y screen fetchers."),
        ("estado", "ok"): "✅ Chainlink real recuperado: las 6 monedas vuelven a tener filas source=chainlink.",
        ("semantica", "rara"): (f"🚨 chainlink_*.csv: la media de los ticks [e-62,e-3] NO reproduce el twap60 oficial "
                                f"(mediana {med} bps en {len(desv)} cierres, umbral {UMBRAL_SEM_BPS}; autocorr1 de los ticks {ac1}, ticks reales ~0, media movil ~0,97). ¿PolyBolt sirve medias en vez "
                                f"de ticks (como el 02-Oct)? Revisar antes de fiarse de TWAP/ref."),
        ("semantica", "ok"): "✅ chainlink_*.csv: los ticks vuelven a reproducir el twap60 oficial.",
    }
    cambio = False
    for clave, valor in (("estado", estado), ("semantica", sem)):
        previo = latch.get(clave)
        if valor == previo:
            continue
        if previo is None and valor == "ok":
            latch[clave] = valor
            cambio = True
            continue
        from shadow_digest import enviar_telegram
        if enviar_telegram(textos[(clave, valor)]) is not False:  # si el aviso no sale, reintenta en 5 min
            latch[clave] = valor
            latch[f"{clave}_desde"] = ahora.isoformat()
            cambio = True
    if cambio:
        LATCH.write_text(json.dumps(latch))
    return 0


if __name__ == "__main__":
    sys.exit(main())
