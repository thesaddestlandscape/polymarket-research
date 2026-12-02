#!/usr/bin/env python3
"""libro5_recomprime_truncado.py (2-Dic, engineer disco_2dic; OK Javi 20:20Z)

Recomprime a .zst (zstd -9, como keep_libro5_ms_prot.sh) el CONTENIDO LEGIBLE de un libro5_ms_*.csv.gz de la copia permanente
(keep_libro5_ms_prot_permanente), tipicamente TRUNCADO (el escritor murio con el miembro gzip abierto: reinicios 03:20/10:20/22:20, SIGKILL, OOM).
  recomprime NOMBRE.csv.gz|RUTA [--keep K] [--dirs D1,D2] [--manifest M] [--min-libre-gb 10.5] [--dry]
  --verifica GZ ZST      rc 0 si el .zst == lo legible del gz (zst es prefijo de `gzip -dc gz` y el resto del gz es una linea cortada, sin \\n)
Verificacion por fichero (fail-closed; si algo no cuadra NO se crea el .zst definitivo ni se toca el gz):
  1. contenido = salida de `gzip -dc gz` hasta el corte, descartando SOLO la ultima linea si esta incompleta (sin \\n final) -> nº lineas y sha256
  2. `zstd -t` del .zst y re-lectura completa `zstd -dc`: mismas lineas y mismo sha256 que (1)
  3. segunda opinion independiente (zlib, l2_gzcat.leer_tolerante): mismo nº de lineas; si difiere -> REVISAR, no se sustituye
Solo despues de verificar: os.replace(tmp -> .zst) y se retira el enlace duro del gz EN KEEP (nunca libro5_ms/ ni libro5_ms_prot/: eso lo hace la
retencion v2, que respeta MIN_AGE y la exclusion F7). Manifiesto JSONL: fichero, bytes, lineas, sha contenido, bytes de la linea cortada, rc gzip.
No toca ficheros abiertos (fuser), ni de hoy UTC, ni symlinks. Guarda de disco: no escribe si quedaria < --min-libre-gb libres (libro5 pausa <10 GB).
"""
import argparse, datetime as dt, fcntl, hashlib, io, json, os, subprocess, sys, zlib

V = "/mnt/HC_Volume_106538179"
KEEP = os.environ.get("LIBRO5_KEEP", f"{V}/keep_libro5_ms_prot_permanente")
DIRS = os.environ.get("LIBRO5_DIRS", f"{V}/libro5_ms,{V}/libro5_ms_prot").split(",")
MAN = os.environ.get("LIBRO5_RECOMP_MAN", "/root/polymarket-research-datalogs/disco_2dic/libro5_recomprime_manifest.jsonl")
CH = 1 << 20
EXCL = os.environ.get("LIBRO5_EXCL", "/root/polymarket-research-datalogs/disco_2dic/libro5_gz_excluidos.txt")   # dias F7: el zst se crea pero NO se retira ningun gz
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "experimentos/5m_barato/l2_b5m"))


def _stream_gz(gz):
    """Generador (chunk) de `gzip -dc gz`; al final deja .rc/.err en el objeto devuelto."""
    class S:
        rc = None; err = b""
        def __iter__(s):
            p = subprocess.Popen(["gzip", "-dc", "--", gz], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            import threading
            eb = []
            t = threading.Thread(target=lambda: eb.append(p.stderr.read())); t.start()
            while True:
                c = p.stdout.read(CH)
                if not c: break
                yield c
            s.rc = p.wait(); t.join(); s.err = eb[0] if eb else b""
    return S()


def _lineas_completas(chunks):
    """Convierte chunks en trozos que terminan en \\n; al final devuelve (cola_parcial) via StopIteration.value."""
    resto = b""
    for c in chunks:
        b = resto + c
        i = b.rfind(b"\n")
        if i < 0:
            resto = b; continue
        yield b[: i + 1]; resto = b[i + 1:]
    return resto


def stats_zst(zst):
    h = hashlib.sha256(); n = 0; nb = 0
    p = subprocess.Popen(["zstd", "-dcq", "--", zst], stdout=subprocess.PIPE)
    while True:
        c = p.stdout.read(CH)
        if not c: break
        h.update(c); n += c.count(b"\n"); nb += len(c)
    rc = p.wait()
    return rc, n, h.hexdigest(), nb


def verifica(gz, zst):
    """True si el zst contiene exactamente lo legible del gz: es prefijo de `gzip -dc gz` y el resto del gz no contiene \\n (linea cortada)."""
    if not (os.path.isfile(zst) and os.path.getsize(zst) > 0): return False
    pz = subprocess.Popen(["zstd", "-dcq", "--", zst], stdout=subprocess.PIPE)
    pg = subprocess.Popen(["gzip", "-dc", "--", gz], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    ok = True
    while ok:
        c = pz.stdout.read(CH)
        if not c: break
        g = b""
        while len(g) < len(c):
            x = pg.stdout.read(len(c) - len(g))
            if not x: break
            g += x
        if g != c: ok = False
    if ok:
        while True:
            x = pg.stdout.read(CH)
            if not x: break
            if b"\n" in x: ok = False; break
    for p in (pz, pg): p.stdout.close()
    if not ok: pz.kill(); pg.kill()
    pz.wait(); pg.wait()
    return ok and pz.returncode == 0


def libre_gb(path):
    s = os.statvfs(path); return s.f_bavail * s.f_frsize / 1e9


def abierto(p):
    return subprocess.run(["fuser", "-s", p], stderr=subprocess.DEVNULL).returncode == 0


def recomprime(nombre, keep=KEEP, dirs=DIRS, man=MAN, min_libre=10.5, dry=False, hoy=None):
    b = os.path.basename(nombre)
    if not b.endswith(".csv.gz"): return dict(estado="OMITIDO", motivo="no es .csv.gz", fichero=b)
    zst = os.path.join(keep, b[:-3] + ".zst")
    cand = [os.path.join(keep, b)] + [os.path.join(d, b) for d in dirs]
    gz = next((c for c in cand if os.path.isfile(c) and not os.path.islink(c)), None)
    if gz is None: return dict(estado="OMITIDO", motivo="gz no existe", fichero=b)
    fe = b.split("_")[2]
    if fe >= (hoy or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")):
        return dict(estado="OMITIDO", motivo="dia de hoy (en escritura)", fichero=b)
    if os.path.exists(zst): return dict(estado="OMITIDO", motivo="ya existe zst", fichero=b)
    if any(abierto(c) for c in cand if os.path.isfile(c)): return dict(estado="OMITIDO", motivo="abierto (fuser)", fichero=b)
    gzsz = os.path.getsize(gz)
    if libre_gb(keep) - 0.65 * gzsz / 1e9 < min_libre:
        return dict(estado="OMITIDO", motivo=f"disco: libre {libre_gb(keep):.1f} GB, quedaria < {min_libre}", fichero=b)
    if dry: return dict(estado="DRY", fichero=b, bytes_gz=gzsz)
    tmp = zst + f".tmp.{os.getpid()}"
    res = dict(fichero=b, gz=gz, bytes_gz=gzsz, ts=dt.datetime.now(dt.timezone.utc).strftime("%FT%TZ"))
    try:
        # gzip -t: ¿valido o truncado?
        res["gz_valido"] = subprocess.run(["gzip", "-t", gz], stderr=subprocess.DEVNULL).returncode == 0
        h = hashlib.sha256(); n = 0; nb = 0
        S = _stream_gz(gz)
        fo = open(tmp, "wb")
        zp = subprocess.Popen(["zstd", "-9", "-T1", "-q", "-c"], stdin=subprocess.PIPE, stdout=fo)
        gen = _lineas_completas(S)
        try:
            while True:
                blk = next(gen); h.update(blk); n += blk.count(b"\n"); nb += len(blk); zp.stdin.write(blk)
        except StopIteration as e:
            cola = e.value or b""
        zp.stdin.close(); zrc = zp.wait(); fo.close()
        res.update(lineas=n, bytes_contenido=nb, sha256_contenido=h.hexdigest(), cola_cortada_bytes=len(cola),
                   gzip_rc=S.rc, gzip_err=(S.err or b"").decode("utf8", "replace").strip()[:160], zstd_rc=zrc)
        if zrc != 0 or n == 0: raise RuntimeError(f"zstd rc={zrc} lineas={n}")
        if res["gz_valido"] and S.rc != 0: raise RuntimeError("gzip -t dice valido pero gzip -dc rc!=0")
        if S.rc == 0 and cola: raise RuntimeError("gz valido con linea final sin \\n: no esperado")
        if subprocess.run(["zstd", "-t", "-q", tmp]).returncode != 0: raise RuntimeError("zstd -t falla")
        rc2, n2, sha2, nb2 = stats_zst(tmp)
        if not (rc2 == 0 and n2 == n and sha2 == res["sha256_contenido"] and nb2 == nb): raise RuntimeError(f"zst releido distinto: {n2}/{n} lineas, sha {'=' if sha2 == res['sha256_contenido'] else '!='}")
        # segunda opinion independiente (zlib)
        import l2_gzcat
        class W:
            n = 0
            def write(s, d): s.n += d.count(b"\n")
        w = W(); st = l2_gzcat.leer_tolerante(gz, w)
        res.update(l2_lineas=w.n, l2_comp_consumidos=st.get("bytes_comp_consumidos"), l2_filas_perdidas_est=st.get("filas_perdidas_est"),
                   gz_bytes_no_decodificados=max(0, gzsz - (st.get("bytes_comp_consumidos") or gzsz)))
        if w.n != n: raise RuntimeError(f"REVISAR: l2_gzcat lee {w.n} lineas y gzip -dc {n}")
        with open(tmp, "rb") as f: os.fsync(f.fileno())
        os.utime(tmp, (os.path.getmtime(gz), os.path.getmtime(gz)))
        os.replace(tmp, zst); res["bytes_zst"] = os.path.getsize(zst)
        kg = os.path.join(keep, b)
        try: ex = {l.strip() for l in open(EXCL)}
        except OSError: ex = set()
        if fe in ex or b in ex or b[:-7] in ex: res["excluido_F7"] = True                               # F7: zst creado, gz intacto
        elif os.path.isfile(kg) and not os.path.islink(kg): os.unlink(kg); res["keep_gz_retirado"] = True   # solo en keep; los otros enlaces: retencion v2
        res["estado"] = "OK"
    except Exception as e:
        res["estado"] = "FALLO"; res["error"] = str(e)[:300]
        try: os.unlink(tmp)
        except OSError: pass
    os.makedirs(os.path.dirname(man), exist_ok=True)
    with open(man, "a") as f: f.write(json.dumps(res) + "\n")
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("nombres", nargs="*"); ap.add_argument("--keep", default=KEEP); ap.add_argument("--dirs", default=",".join(DIRS))
    ap.add_argument("--manifest", default=MAN); ap.add_argument("--min-libre-gb", type=float, default=float(os.environ.get("LIBRO5_MIN_LIBRE_GB", "10.5"))); ap.add_argument("--dry", action="store_true")
    ap.add_argument("--verifica", nargs=2, metavar=("GZ", "ZST")); ap.add_argument("--hoy")
    a = ap.parse_args()
    if a.verifica: return 0 if verifica(*a.verifica) else 1
    os.makedirs(os.path.dirname(a.manifest), exist_ok=True)
    lk = open(os.environ.get("LIBRO5_RECOMP_LOCK", "/tmp/libro5_recomprime.lock"), "w")
    try: fcntl.flock(lk, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError: print("otro recomprime en marcha (se reintenta)"); return 75
    mal = 0
    for nm in a.nombres:
        r = recomprime(nm, a.keep, a.dirs.split(","), a.manifest, a.min_libre_gb, a.dry, a.hoy)
        print(json.dumps({k: r.get(k) for k in ("estado", "fichero", "motivo", "lineas", "cola_cortada_bytes", "bytes_gz", "bytes_zst", "error")}), flush=True)
        mal += r["estado"] == "FALLO"
    return 1 if mal else 0


if __name__ == "__main__":
    sys.exit(main())
