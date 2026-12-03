#!/usr/bin/env python3
"""extraer_onchain_15m.py -- MISIÓN 15M v2 (07-Oct): conserva 60 días (09-Oct, antes 30; en el VOLUMEN /dev/sdb) de los rellenos ON-CHAIN de los mercados 15m.
onchain_fills_YYYY-MM-DD.csv.gz (fetch_polymarket_fills_onchain.py, ~3,9 M filas/día, retención 4 d) trae cada relleno con
MAKER y TOMADOR explícitos, lado, token, importes y comisión: la única fuente sin contaminar para flujo tomador, identidad
de quien captura y comisión realmente cobrada. Aquí se guardan solo las filas de tokens 15m (mapa k de
datalogs/m15_registro/m15_registro_D.csv.gz y de los días vecinos). Salida datalogs/m15_onchain/m15_onchain_D.csv.gz.
Cron 03:55 UTC (tras extraer_registro_15m 03:45). Uso: python3 extraer_onchain_15m.py [--dia D] [--forzar]
09-Oct (MISIÓN 5M, Javi): --marco 5min -> rellenos de tokens 5m en m5_onchain/m5_onchain_D.csv.gz (el mapa k sale
del mismo m15_registro, que guarda las filas k de TODOS los marcos). Cron 04:10.
"""
import argparse
import gzip
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from archivo_volumen import VOL, guarda, retencion

DL = Path("/root/polymarket-research-datalogs")
REG = VOL / "m15_registro"
OUT = VOL / "m15_onchain"       # datalogs/m15_onchain es un enlace simbólico aquí
MARCO, PREF = "15min", "m15"
V3_OBLIGATORIA_DESDE = "2026-11-23"   # SOL/XRP/... a ExchangeV3 el 23-Nov 13:20Z; BTC/ETH 5m el 1-Dic 19:00Z (cadena_v2v3.V3_DESDE)
_DIRS = (Path("/root/polymarket-research-datalogs"), Path("/mnt/HC_Volume_106538179/datalogs_auto"),
         Path("/mnt/HC_Volume_106538179/protegido_forward_11nov"), Path("/root/polymarket-research-datalogs/keep_onchain_v3"))


def _buscar(nombre):
    """Primera ruta existente de un onchain_fills* (los días viejos se mueven al volumen o a carpetas keep)."""
    for d in _DIRS:
        if (d / nombre).exists():
            return d / nombre
    return None


def tokens_15m(dia):
    d = date.fromisoformat(dia)
    toks = set()
    for k in (-1, 0, 1):
        f = REG / f"m15_registro_{(d + timedelta(days=k)).isoformat()}.csv.gz"
        if not f.exists():
            continue
        with gzip.open(f, "rt", errors="replace") as fh:
            try:
                for ln in fh:
                    if ln.startswith("k,"):
                        c = ln.split(",")
                        if len(c) > 4 and c[4] == MARCO:
                            toks.add(c[2])
            except (EOFError, OSError):
                pass
    return toks


def extraer(dia, forzar=False):
    OUT.mkdir(exist_ok=True)
    dst = OUT / f"{PREF}_onchain_{dia}.csv.gz"
    if dst.exists() and not forzar:
        print(f"{dia}: ya existe")
        return
    # 3-Dic: desde 1-Dic 19:00Z BTC/ETH 5m (y SOL/XRP/... desde 23-Nov) operan en Protocol V2 (ExchangeV3 0xe3333700...):
    # sus rellenos están en onchain_fills_v3_<dia> (fetch_polymarket_fills_onchain_v3.py, mismo esquema y token_id del CLOB).
    # Se leen AMBAS cadenas; desde V3_OBLIGATORIA_DESDE sin fichero V3 no se extrae (fail-closed: saldría vacío/parcial).
    srcs = [f for f in (_buscar(f"onchain_fills_{dia}.csv.gz"), _buscar(f"onchain_fills_v3_{dia}.csv.gz")) if f]
    if dia >= V3_OBLIGATORIA_DESDE and not _buscar(f"onchain_fills_v3_{dia}.csv.gz"):
        print(f"{dia}: falta onchain_fills_v3_{dia}.csv.gz (Protocol V2): NO se extrae (fail-closed)")
        return
    if not srcs:
        print(f"{dia}: sin onchain_fills (¿rotado?)")
        return
    toks = tokens_15m(dia)
    if not toks:
        print(f"{dia}: sin mapa de tokens {MARCO} (falta m15_registro): NO se extrae (fail-closed)")
        return
    t0, n_in, n_out = time.time(), 0, 0
    tmp = dst.with_suffix(".tmp")
    cab0 = None
    with gzip.open(tmp, "wt", compresslevel=6) as fo:
        for src in srcs:
            with gzip.open(src, "rt", errors="replace") as fi:
                cab = fi.readline()
                if cab0 is None:
                    cab0 = cab
                    fo.write(cab)
                elif cab != cab0:
                    raise SystemExit(f"{dia}: cabecera distinta en {src.name}: aborto (no mezclo esquemas)")
                i_tok = cab.rstrip("\n").split(",").index("token_id")
                try:
                    for ln in fi:
                        n_in += 1
                        c = ln.split(",", i_tok + 2)
                        if len(c) > i_tok and c[i_tok] in toks:
                            fo.write(ln)
                            n_out += 1
                except (EOFError, OSError):
                    pass
    if n_out == 0:
        tmp.unlink()
        print(f"{dia}: {len(toks)} tokens {MARCO}, {n_in:,} filas -> 0: NO se escribe (fail loud; revisar cadena V2/V3)")
        return
    tmp.rename(dst)
    print(f"{dia}: {len(toks)} tokens {MARCO}, {"+".join("v3" if "_v3_" in f.name else "v1" for f in srcs)}, {n_in:,} filas -> {n_out:,} ({dst.stat().st_size / 1e6:.0f} MB) en {time.time() - t0:.0f} s")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dia", default=None)
    ap.add_argument("--forzar", action="store_true")
    ap.add_argument("--marco", choices=("15min", "5min"), default="15min")
    a = ap.parse_args()
    global MARCO, PREF, OUT
    MARCO, PREF = a.marco, {"15min": "m15", "5min": "m5"}[a.marco]
    OUT = VOL / f"{PREF}_onchain"
    extraer(a.dia or (datetime.now(timezone.utc) - timedelta(days=1)).strftime("%Y-%m-%d"), a.forzar)
    retencion(f"{PREF}_onchain")
    guarda()


if __name__ == "__main__":
    main()
