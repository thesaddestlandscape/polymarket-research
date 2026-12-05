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
import zlib
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent / 'experimentos/5m_barato/exp5bis_27nov'))   # helper UNICO V1+V3 (5-Dic): resolvedor de ficheros on-chain
import cadena_norm as CN
from archivo_volumen import VOL, guarda, retencion

DL = Path("/root/polymarket-research-datalogs")
REG = VOL / "m15_registro"
OUT = VOL / "m15_onchain"       # datalogs/m15_onchain es un enlace simbólico aquí
MARCO, PREF = "15min", "m15"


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


class _FuenteIlegible(Exception):
    pass


def extraer(dia, forzar=False, srcs=None):
    OUT.mkdir(exist_ok=True)
    dst = OUT / f"{PREF}_onchain_{dia}.csv.gz"
    if dst.exists() and not forzar:
        print(f"{dia}: ya existe")
        return True
    # 3-Dic: desde 1-Dic 19:00Z BTC/ETH 5m (y SOL/XRP/... desde 23-Nov) operan en Protocol V2 (ExchangeV3 0xe3333700...):
    # sus rellenos están en onchain_fills_v3_<dia> (fetch_polymarket_fills_onchain_v3.py, mismo esquema y token_id del CLOB).
    # Se leen AMBAS cadenas; desde V3_OBLIGATORIA_DESDE sin fichero V3 no se extrae (fail-closed: saldría vacío/parcial).
    # 5-Dic: resolvedor UNICO CN.rutas (srcs explicito: lo inyecta mapa_infra/extrae_onchain_ext, que resuelve en su ROOT). Copia cruda: el taker NO se normaliza aqui (los lectores usan CN.normaliza_taker).
    if srcs is None:
        try: srcs = [Path(p) for _, p in CN.rutas(dia)]      # estricto: falta V3 (desde 23-Nov) o V1 (siempre obligatoria; detecta fallos del indexador) o ninguna -> no se extrae (mismo criterio que fuentes_onchain)
        except FileNotFoundError as e:
            print(f"{dia}: NO se extrae (fail-closed): {e}")
            return False
    if not srcs:
        print(f"{dia}: sin onchain_fills (¿rotado?)")
        return False
    toks = tokens_15m(dia)
    if not toks:
        print(f"{dia}: sin mapa de tokens {MARCO} (falta m15_registro): NO se extrae (fail-closed)")
        return False
    t0, n_in, n_out = time.time(), 0, 0
    tmp = dst.with_suffix(".tmp")
    cab0 = None
    try:      # ronda 6: el .tmp se borra SIEMPRE que no se publique (RuntimeError de cabecera, fuente ilegible, 0 filas)
        with gzip.open(tmp, "wt", compresslevel=6) as fo:
            for src in srcs:
                with gzip.open(src, "rt", errors="replace") as fi:
                    try:      # ronda 7: la lectura de la CABECERA va en el mismo try que el resto de la fuente (gz truncado desde el principio = _FuenteIlegible, no excepcion suelta)
                        cab = fi.readline()
                        if cab0 is not None and cab != cab0: raise RuntimeError(f"{dia}: cabecera distinta en {src.name}: aborto (no mezclo esquemas)")   # 5-Dic: RuntimeError (no SystemExit): lo captura el llamador (mapa_infra) y marca ese dia FAILED
                        i_tok = cab.rstrip("\n").split(",").index("token_id")
                        if cab0 is None:
                            cab0 = cab
                            fo.write(cab)
                        for ln in fi:
                            n_in += 1
                            c = ln.split(",", i_tok + 2)
                            if len(c) > i_tok and c[i_tok] in toks:
                                fo.write(ln)
                                n_out += 1
                    except (EOFError, OSError, zlib.error, ValueError) as e:      # fuente truncada/corrupta o sin columna token_id = FALLO, no se traga (antes `pass`: extraccion parcial marcada COMPLETE)
                        print(f"{dia}: fuente ilegible {src.name} tras {n_in:,} filas ({type(e).__name__}: {e}): NO se escribe (fail loud)")
                        raise _FuenteIlegible(src.name)
        if n_out == 0:
            print(f"{dia}: {len(toks)} tokens {MARCO}, {n_in:,} filas -> 0: NO se escribe (fail loud; revisar cadena V2/V3)")
            return False
        CN.borra_evidencia(dst)      # SOLO borrar (nunca escribe): justo antes de reescribir el fichero, su evidencia V1+V3 caduca; la unica que escribe evidencia es mapa_infra/extrae_onchain_ext con el marco COMPLETE
        tmp.rename(dst)
    except _FuenteIlegible:
        return False
    finally:
        tmp.unlink(missing_ok=True)
    print(f"{dia}: {len(toks)} tokens {MARCO}, {"+".join("v3" if "_v3_" in f.name else "v1" for f in srcs)}, {n_in:,} filas -> {n_out:,} ({dst.stat().st_size / 1e6:.0f} MB) en {time.time() - t0:.0f} s")
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dia", default=None)
    ap.add_argument("--forzar", action="store_true")
    ap.add_argument("--marco", choices=("15min", "5min"), default="15min")
    a = ap.parse_args()
    global MARCO, PREF, OUT
    MARCO, PREF = a.marco, {"15min": "m15", "5min": "m5"}[a.marco]
    OUT = VOL / f"{PREF}_onchain"
    ok = extraer(a.dia or (datetime.now(timezone.utc) - timedelta(days=1)).strftime("%Y-%m-%d"), a.forzar)
    retencion(f"{PREF}_onchain")
    guarda()
    if not ok: sys.exit(1)      # 5-Dic ronda 5: no escribir nada es un FALLO (rc!=0: la alerta del cron 5m ya cuelga de `||`)


if __name__ == "__main__":
    main()
