#!/usr/bin/env python3
"""Vigia de OMITIDO de scripts/cron_pesado.sh (5-Dic). El original sale con rc=0 al omitir (cola >55 min) y el job no corre sin avisar.
Lee logs/cron_pesado.log desde el ultimo offset (estado fuera de data/), agrupa las lineas 'OMITIDO' nuevas y manda UN Telegram por pasada.
Sin latch ni valores recalculados: el offset solo avanza tras enviar con exito (si Telegram falla, reintenta en la pasada siguiente).
Primera ejecucion (sin estado): fija el offset al final del log (no re-avisa el historico) y lo anota en su log.
Cron sugerido:  */20 * * * * /root/polymarket-research/.venv/bin/python /root/polymarket-research/scripts/vigia_cron_pesado_omitidos.py >> /root/polymarket-research/logs/vigia_cron_pesado_omitidos.log 2>&1
Opciones de prueba: --log F --estado F --no-telegram"""
import argparse, hashlib, json, os, re, sys, time
REPO = "/root/polymarket-research"
ap = argparse.ArgumentParser()
ap.add_argument("--log", default=f"{REPO}/logs/cron_pesado.log")
ap.add_argument("--estado", default="/root/polymarket-research-datalogs/vigia_cron_pesado_omitidos.estado.json")
ap.add_argument("--no-telegram", action="store_true")
a = ap.parse_args()
now = lambda: time.strftime("%FT%TZ", time.gmtime())

def cabeza(off):   # huella de los primeros min(off,256) bytes del log: si cambian, el log fue truncado y reescrito aunque haya vuelto a crecer mas alla del offset
    k = min(off, 256)
    try:
        with open(a.log, "rb") as f: return k, hashlib.sha256(f.read(k)).hexdigest()
    except OSError: return k, ""
def guardar(off, ino):
    tmp = a.estado + ".tmp"; k, h = cabeza(off)
    with open(tmp, "w") as f: json.dump({"offset": off, "inode": ino, "cab_n": k, "cab_sha": h, "actualizado": now()}, f)
    os.replace(tmp, a.estado)

try: st = os.stat(a.log)
except OSError as e: print(f"{now()} ERROR no puedo leer {a.log}: {e}"); sys.exit(1)
try: est = json.load(open(a.estado))
except FileNotFoundError: est = None   # solo "no existe" = primera ejecucion
except (OSError, ValueError) as e: print(f"{now()} AVISO estado ilegible ({e}): releo el log desde 0 (puede re-avisar historico)"); est = {}
if est is None:
    guardar(st.st_size, st.st_ino); print(f"{now()} primera ejecucion: offset inicial {st.st_size} (historico no se re-avisa)"); sys.exit(0)
off = est.get("offset", 0)
previas = []   # lineas aun no leidas que quedaron en el log rotado (.1) antes de empezar el nuevo
trunc = False
if "cab_sha" in est:   # estado nuevo: huella del inicio
    k, h = cabeza(min(off, st.st_size)); trunc = (k != est.get("cab_n") or h != est["cab_sha"])
if trunc or st.st_size < off or est.get("inode") != st.st_ino:   # log rotado (copytruncate: mismo inodo, mas pequeno; o por renombrado): lo no leido esta en <log>.1 desde el offset guardado
    try:
        with open(a.log + ".1", "rb") as f1:
            f1.seek(off); t = f1.read()
        previas = t[: t.rfind(b"\n") + 1].decode("utf-8", "replace").splitlines()   # solo lineas completas
    except OSError: pass
    off = 0   # y el log nuevo se lee desde el inicio
with open(a.log, "rb") as f:
    f.seek(off); datos = f.read()
fin = off + datos.rfind(b"\n") + 1 if b"\n" in datos else off   # solo lineas completas
lineas = previas + datos[: fin - off].decode("utf-8", "replace").splitlines()
om = [l for l in lineas if re.search(r"\bOMITIDO\b", l)]

def resumen(l):   # cada linea dice su variante, su rc y su espera: original "OMITIDO (cola >55 min): cmd" (sale rc=0) / estricta "OMITIDO ESTRICTO (cola >N s) rc=75: cmd"
    m = re.match(r"(\S+) OMITIDO( ESTRICTO)? \(cola >([^)]*)\)(?: rc=(\d+))?: (.*)", l)
    if not m: return l[:230]
    ts, est, cola, rc, cmd = m.groups()
    return f"{ts} {'estricto' if est else 'original'} rc={rc or '0'} cola>{cola}: {cmd[:150]}"
if om:
    cab = f"cron_pesado: {len(om)} job(s) OMITIDO(s) sin ejecutar (rc y espera por linea). Revisar y relanzar:"
    cuerpo = "\n".join(resumen(l) for l in om[:8]) + (f"\n... y {len(om)-8} mas (ver logs/cron_pesado.log)" if len(om) > 8 else "")
    ok = True
    if a.no_telegram: print(f"{cab}\n{cuerpo}")
    else:
        sys.path.insert(0, REPO)
        from shadow_digest import enviar_telegram
        try: ok = bool(enviar_telegram(f"{cab}\n{cuerpo}"))
        except Exception as e: ok = False; print(f"{now()} excepcion Telegram: {e}")
    print(f"{now()} {len(om)} OMITIDO nuevos; telegram={'omitido(prueba)' if a.no_telegram else ok}")
    if not ok: sys.exit(2)   # offset sin avanzar -> reintento
guardar(fin, st.st_ino)
