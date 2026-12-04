#!/usr/bin/env python3
"""compactador_sin_perdida.py (3-Dic, Javi: «ir libres de memoria sin perder datos ni perjudicar procesos»).

Libera disco del volumen SIN perder ni un byte de contenido y sin cambiar nada que lea un proceso:
  B1) ficheros que solo viven en la red (red_seguridad, nlink==1) .gz con un GEMELO .zst de mismo nombre en los directorios
      keep (contenido descomprimido identico, sha256 en streaming) -> se suelta la copia .gz de la red (el dato vive en el .zst).
  B2) resto de .gz que solo viven en la red -> .zst nivel NIVEL_RED (-19 --long=27), verificado, sustituye al .gz en la red.
      (nadie lee la red: cero impacto en procesos)
  A)  .zst frios del volumen (mtime > 2 d, no abiertos) -> recomprimidos EN SU SITIO (mismo nombre y formato) a NIVEL_A
      (-19 --long=27): ventana 128 MiB, decodificable por `zstd -dc` y por compression.zstd (verificado 3-Dic). Se sustituyen
      atomicamente TODOS sus enlaces duros (ruta, red_seguridad, keep/dedup: find -samefile si hace falta); si no se
      encuentran todos, se omite.
Verificacion SIEMPRE antes de sustituir: sha256 del contenido descomprimido viejo == nuevo. Conserva mtime y permisos.
Guardas: flock, presupuesto de tiempo por pasada, nice 19 + ionice c3 + oom_score_adj 1000 (muere el primero),
MemAvailable >= 3,5 GB antes de cada fichero, espacio libre para el temporal. Libro: red_seguridad/_compactado.jsonl.
Uso: compactador_sin_perdida.py [--dry-run] [--minutos N]
"""
import fcntl, hashlib, json, os, re, shutil, subprocess, sys, time

V = "/mnt/HC_Volume_106538179"
RED = V + "/red_seguridad"
EXCL = (RED + "/_", V + "/git-", V + "/lost+found")
KEEP = [V + "/keep_libro5_ms_prot_permanente", V + "/libro5_ms_prot", V + "/protegido_forward_11nov", V + "/keep_onchain_re_as_b",
        V + "/mover_09nov/keep_onchain_re_as_b"]
NIVEL_A = os.environ.get("COMPACTA_NIVEL_A", "19")   # 3-Dic: -19 --long ~21 % mejor que -16 en libro5; RSS 0,55 GB con -T2
NIVEL_RED = os.environ.get("COMPACTA_NIVEL_RED", "19")
LIBRO = RED + "/_compactado.jsonl"
DRY = "--dry-run" in sys.argv
MIN = float(sys.argv[sys.argv.index("--minutos") + 1]) if "--minutos" in sys.argv else 50
T_FIN = time.time() + MIN * 60
NICE = ["nice", "-n", "19", "ionice", "-c3"]


ERRORES = []


def log(**k):
    k["ts"] = time.strftime("%FT%TZ", time.gmtime()); print(json.dumps(k), flush=True)
    if "ERROR" in k.get("fase", "") or (k.get("fase") == "A_descartado" and k.get("motivo") == "sha distinto"):
        ERRORES.append(k)
    if not DRY:
        with open(LIBRO, "a") as f:
            f.write(json.dumps(k) + "\n")


def mem_ok():
    for l in open("/proc/meminfo"):
        if l.startswith("MemAvailable"):
            return int(l.split()[1]) * 1024 >= 3.5e9   # deja margen a cron_pesado (exige 3 GB) y a F7
    return False


def es_zst(p):
    with open(p, "rb") as f:
        return f.read(4) == b"\x28\xb5\x2f\xfd"     # formato por cabecera, nunca por extension (los temporales son .tmp)


def sha_contenido(p):
    cmd = ["zstd", "-dcq", "--", p] if es_zst(p) else ["gzip", "-dc", "--", p]
    pr = subprocess.Popen(NICE + cmd, stdout=subprocess.PIPE)
    h = hashlib.sha256(); n = 0
    for b in iter(lambda: pr.stdout.read(1 << 20), b""):
        h.update(b); n += len(b)
    if pr.wait() != 0:
        raise OSError(f"descompresion fallo rc={pr.returncode} {p}")
    return h.hexdigest(), n


def sha_contenido_legible(p):
    """04-Dic: .gz TRUNCADO (escritor muerto a media escritura): sha256 de lo que se puede descomprimir. Solo para B1: si
    coincide con el gemelo .zst, el .gz no guarda ningun contenido legible que no este ya en el .zst."""
    pr = subprocess.Popen(NICE + ["gzip", "-dc", "--", p], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    h = hashlib.sha256(); n = 0
    for b in iter(lambda: pr.stdout.read(1 << 20), b""):
        h.update(b); n += len(b)
    return h.hexdigest(), n, pr.wait()


def comprimir(src, dst_tmp, nivel):
    dec = ["zstd", "-dcq", "--", src] if es_zst(src) else ["gzip", "-dc", "--", src]
    p1 = subprocess.Popen(NICE + dec, stdout=subprocess.PIPE)
    p2 = subprocess.run(NICE + ["zstd", "-q", "-f", f"-{nivel}", "--long=27", "-T2", "-o", dst_tmp], stdin=p1.stdout)
    p1.stdout.close()
    if p1.wait() != 0 or p2.returncode != 0:
        raise OSError(f"compresion fallo {src}")


def abierto(p):
    return subprocess.run(["fuser", "-s", p], stderr=subprocess.DEVNULL).returncode == 0


def enlaces(p, st):
    """Todas las rutas del inodo de p (o None si no se encuentran todas)."""
    rutas = {p}
    otro = p[len(RED):] if p.startswith(RED + "/") else RED + p
    for q in (otro,):
        try:
            if os.lstat(q).st_ino == st.st_ino:
                rutas.add(q)
        except OSError:
            pass
    if len(rutas) < st.st_nlink:
        r = subprocess.run(NICE + ["find", V, "-xdev", "(", "-path", V + "/git-*", "-o", "-path", V + "/lost+found", ")", "-prune",
                                   "-o", "-samefile", p, "-print"], capture_output=True, text=True)
        rutas |= set(x for x in r.stdout.splitlines() if x)
    return rutas if len(rutas) == st.st_nlink else None


def fase_red():
    """B1 + B2 sobre ficheros que solo viven en la red."""
    liberado = 0
    # 04-Dic (OK Javi): un .gz puede vivir en la red con VARIOS enlaces, todos dentro de la red (libro5_ms y libro5_ms_prot
    # son el mismo inodo -> 2 rutas en la red, nlink 2). Antes solo se miraba nlink==1 y esos nunca se soltaban (2,8 GB/dia).
    rutas_red = {}
    for dp, _, fns in os.walk(RED):
        for n in fns:
            if n.endswith(".gz") and not n.startswith("_"):
                q = os.path.join(dp, n)
                try:
                    rutas_red.setdefault(os.lstat(q).st_ino, []).append(q)
                except OSError:
                    pass
    for dp, _, fns in os.walk(RED):
        for n in fns:
            if time.time() > T_FIN:
                return liberado
            p = os.path.join(dp, n)
            if not n.endswith(".gz") or n.startswith("_"):
                continue
            try:
                st = os.lstat(p)
            except OSError:
                continue
            todas = rutas_red.get(st.st_ino, [p])
            if len(todas) != st.st_nlink or not mem_ok():
                continue          # algun enlace vive fuera de la red: no es «solo red»
            if p != min(todas):
                continue          # el inodo se procesa una vez, desde su primera ruta
            if any(os.path.lexists(q[len(RED):]) for q in todas):
                continue          # copia de un fichero de la raiz que sigue vivo: se compacta cuando su retencion lo borre
            base = n[:-3]
            gemelo = next((k + "/" + base + ".zst" for k in KEEP if os.path.exists(k + "/" + base + ".zst")), None)
            if DRY:
                log(fase="B_dry", ruta=p, bytes=st.st_size, gemelo=gemelo); liberado += st.st_size; continue
            try:
                if gemelo:
                    h_old, n_old, rc = sha_contenido_legible(p)
                else:
                    h_old, n_old = sha_contenido(p)
                if gemelo:
                    h_g, _ = sha_contenido(gemelo)
                    if h_g == h_old:
                        if not DRY:
                            for q in todas:
                                os.unlink(q)
                        liberado += st.st_size
                        log(fase="B1_gemelo", ruta=p, rutas=todas, gemelo=gemelo, bytes=st.st_size, sha256=h_old, gz_truncado=bool(rc))
                        continue
                    if rc:
                        continue      # truncado y distinto del gemelo: no se toca (B2 tampoco puede recomprimirlo entero)
                    h_old, n_old = sha_contenido(p)
                if len(todas) > 1:
                    continue          # B2 solo con un enlace: con varios, sustituir uno dejaria el .gz vivo y duplicaria
                dst = p[:-3] + ".zst"
                if os.path.lexists(dst):
                    continue
                if shutil.disk_usage(V).free < st.st_size + 2e9:
                    return liberado
                if DRY:
                    log(fase="B2_dry", ruta=p, bytes=st.st_size); continue
                comprimir(p, dst + ".tmp", NIVEL_RED)
                h_new, _ = sha_contenido(dst + ".tmp")
                if h_new != h_old:
                    os.unlink(dst + ".tmp"); log(fase="B2_ERROR_sha", ruta=p); continue
                os.utime(dst + ".tmp", (st.st_atime, st.st_mtime)); os.chmod(dst + ".tmp", st.st_mode & 0o7777)
                os.replace(dst + ".tmp", dst); os.unlink(p)
                ns = os.stat(dst).st_size; liberado += st.st_size - ns
                log(fase="B2_red_zst", ruta=p, antes=st.st_size, despues=ns, sha256=h_old, bytes_contenido=n_old)
            except OSError as e:
                log(fase="ERROR", ruta=p, error=str(e))
                for t in (p[:-3] + ".zst.tmp",):
                    if os.path.exists(t):
                        os.unlink(t)
    return liberado


# 04-Dic (OK Javi): familias CRUDAS que salen de la red pasados SOLTAR_DIAS dias (fecha del NOMBRE). Solo inodos cuyos
# enlaces viven TODOS en la red (lo que una retencion ya borro); nunca rutas protegidas/keep ni el archivo 60 d.
#   maker_ms: su extracto vive 60 d en registro_5m_barato/m5_registro/m15_registro; multivenue_ms: grabacion Binance cruda.
SOLTAR = [(re.compile(r"^maker_ms_(\d{4}-\d{2}-\d{2})_\d+"), 7), (re.compile(r"^multivenue_ms_(\d{4}-\d{2}-\d{2})_"), 7)]
SOLTAR_NUNCA = ("protegido", "keep", "registro_5m_barato", "m5_registro", "m15_registro", "maker_ms_crudo", "proteger")
MANIFIESTO_SOLTADOS = RED + "/_soltados_familias.jsonl"


def sha_bytes(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def fase_soltar_familias():
    hoy = time.strftime("%Y-%m-%d", time.gmtime())
    rutas = {}
    for dp, _, fns in os.walk(RED):
        if any(x in dp for x in SOLTAR_NUNCA):
            continue
        for n in fns:
            for rx, dias in SOLTAR:
                m = rx.match(n)
                if m:
                    lim = time.strftime("%Y-%m-%d", time.gmtime(time.time() - dias * 86400))
                    if m.group(1) < lim:
                        q = os.path.join(dp, n)
                        try:
                            rutas.setdefault(os.lstat(q).st_ino, []).append(q)
                        except OSError:
                            pass
                    break
    liberado = 0
    for ino, todas in rutas.items():
        if time.time() > T_FIN:
            break
        try:
            st = os.lstat(todas[0])
            if not os.path.isfile(todas[0]) or len(todas) != st.st_nlink:
                continue      # algun enlace fuera de la red (o en una ruta protegida): el dato sigue en uso, no se toca
            if any(os.path.lexists(q[len(RED):]) for q in todas):
                continue
            if DRY:
                log(fase="S_dry", rutas=todas, bytes=st.st_size); liberado += st.st_size; continue
            h = sha_bytes(todas[0])
            with open(MANIFIESTO_SOLTADOS, "a") as f:
                f.write(json.dumps({"ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "rutas": todas,
                                    "bytes": st.st_size, "sha256": h, "mtime": int(st.st_mtime), "hoy": hoy}) + "\n")
            for q in todas:
                os.unlink(q)
            liberado += st.st_size
        except OSError as e:
            log(fase="S_ERROR", ruta=todas[0], error=str(e))
    if liberado:
        log(fase="S_soltados", gb=round(liberado / 1e9, 2))
    return liberado


def hechos():
    s = set()
    try:
        for l in open(LIBRO):
            r = json.loads(l)
            if r.get("fase") in ("A_recomprimido", "A_omitido_ya_largo"):
                s.add((r["ino"], r["despues"] if r.get("despues") else r.get("bytes")))
    except (OSError, ValueError):
        pass
    return s


def ventana_larga(p):
    r = subprocess.run(["zstd", "-lv", p], capture_output=True, text=True)
    return "Window Size: 128 MiB" in r.stdout


def fase_a():
    liberado = 0; ya = hechos(); ahora = time.time(); cand = []
    for dp, dns, fns in os.walk(V):
        dns[:] = [d for d in dns if not os.path.join(dp, d).startswith(EXCL)]
        if dp.startswith(RED):
            continue          # la red se trata via la ruta original (mismo inodo)
        for n in fns:
            if n.endswith(".zst"):
                p = os.path.join(dp, n)
                try:
                    st = os.lstat(p)
                except OSError:
                    continue
                if os.path.isfile(p) and not os.path.islink(p) and ahora - st.st_mtime > 2 * 86400 and st.st_size > 20e6 \
                        and (st.st_ino, st.st_size) not in ya:
                    cand.append((st.st_size, p))
    vistos = set()
    if os.environ.get("COMPACTA_SOLO"):
        cand = [c for c in cand if c[1] == os.environ["COMPACTA_SOLO"]]   # solo pruebas
    for _, p in sorted(cand, reverse=True):
        if time.time() > T_FIN:
            break
        try:
            st = os.lstat(p)
        except OSError:
            continue
        if st.st_ino in vistos:
            continue
        vistos.add(st.st_ino)
        if not mem_ok() or abierto(p):
            continue
        if ventana_larga(p):
            log(fase="A_omitido_ya_largo", ruta=p, ino=st.st_ino, bytes=st.st_size); continue
        rutas = enlaces(p, st)
        if rutas is None:
            log(fase="A_omitido_enlaces_desconocidos", ruta=p, nlink=st.st_nlink); continue
        if shutil.disk_usage(V).free < st.st_size + 2e9:
            break
        if DRY:
            log(fase="A_dry", ruta=p, bytes=st.st_size, rutas=sorted(rutas)); continue
        tmp = p + ".compacta.tmp"
        try:
            h_old, n_old = sha_contenido(p)
            comprimir(p, tmp, NIVEL_A)
            h_new, _ = sha_contenido(tmp)
            ns = os.stat(tmp).st_size
            if h_new != h_old or ns >= st.st_size:
                os.unlink(tmp); log(fase="A_descartado", ruta=p, motivo="sha distinto" if h_new != h_old else "no mejora", antes=st.st_size, despues=ns); continue
            os.utime(tmp, (st.st_atime, st.st_mtime)); os.chmod(tmp, st.st_mode & 0o7777)
            if os.lstat(p).st_ino != st.st_ino or os.lstat(p).st_mtime != st.st_mtime:
                os.unlink(tmp); continue      # cambio mientras tanto: no tocar
            for q in rutas:
                if q == p:
                    continue
                os.link(tmp, q + ".compacta.tmp"); os.replace(q + ".compacta.tmp", q)
            os.replace(tmp, p)
            liberado += st.st_size - ns
            log(fase="A_recomprimido", ruta=p, rutas=len(rutas), antes=st.st_size, despues=ns, ino=os.lstat(p).st_ino, sha256=h_old,
                bytes_contenido=n_old, nivel=NIVEL_A)
        except OSError as e:
            log(fase="ERROR", ruta=p, error=str(e))
            for q in [tmp] + [r + ".compacta.tmp" for r in rutas]:
                if os.path.lexists(q):
                    os.unlink(q)
    return liberado


def avisar_errores():
    """3-Dic (Javi): Telegram si hubo errores (latch 6 h). Un error nunca pierde datos (el original se conserva), pero hay que verlo."""
    if not ERRORES or DRY:
        return
    lt = RED + "/_compactado_aviso_ts"
    try:
        if time.time() - float(open(lt).read()) < 6 * 3600:
            return
    except (OSError, ValueError):
        pass
    det = "; ".join(f"{e.get('fase')} {os.path.basename(e.get('ruta', ''))}: {e.get('error') or e.get('motivo', '')}"[:160] for e in ERRORES[:4])
    try:
        sys.path.insert(0, "/root/polymarket-research")
        from shadow_digest import enviar_telegram
        enviar_telegram(f"🧱 compactador_sin_perdida: {len(ERRORES)} errores en la pasada (originales CONSERVADOS, nada perdido). {det}. "
                        f"Libro: {LIBRO}", bot="cripto")
        open(lt, "w").write(str(time.time()))
    except Exception as e:
        print(f"telegram fallo: {e}", file=sys.stderr)


def main():
    if not os.path.ismount(V):
        return 1
    lk = open("/tmp/compactador_sin_perdida.lock", "w")
    try:
        fcntl.flock(lk, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        return 0
    try:
        with open(f"/proc/{os.getpid()}/oom_score_adj", "w") as f:
            f.write("1000")
    except OSError:
        pass
    os.nice(19)
    l0 = shutil.disk_usage(V).free
    ls_ = 0 if os.environ.get("COMPACTA_SOLO") else fase_soltar_familias()
    lb = 0 if os.environ.get("COMPACTA_SOLO") else fase_red()
    la = fase_a()
    avisar_errores()
    print(json.dumps({"fin": time.strftime("%FT%TZ", time.gmtime()), "liberado_red_gb": round(lb / 1e9, 2), "liberado_zst_gb": round(la / 1e9, 2),
                      "libre_antes_gb": round(l0 / 1e9, 1), "libre_ahora_gb": round(shutil.disk_usage(V).free / 1e9, 1), "dry_run": DRY}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
