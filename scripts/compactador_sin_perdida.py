#!/usr/bin/env python3
"""compactador_sin_perdida.py (3-Dic, Javi: «ir libres de memoria sin perder datos ni perjudicar procesos»).

Libera disco del volumen SIN perder ni un byte de contenido y sin cambiar nada que lea un proceso:
  B1) ficheros que solo viven en la red (red_seguridad; todos sus enlaces dentro de la red) .gz con un GEMELO .zst de mismo nombre en los directorios
      keep (contenido descomprimido identico, sha256 en streaming) -> se suelta la copia .gz de la red (el dato vive en el .zst).
  B2) resto de .gz que solo viven en la red -> .zst nivel NIVEL_RED (-19 --long=27), verificado, sustituye al .gz en la red.
      (nadie lee la red: cero impacto en procesos)
      B2 truncado (4-Dic): .gz TRUNCADO (escritor muerto a media escritura, un solo enlace) -> .zst con TODO lo que zlib
      decodifica, INCLUIDA la linea parcial final (cero bytes legibles perdidos; `gzip -dc` a veces se deja el ultimo byte, el
      .zst lo guarda). Antes de sustituir: zstd estricto del .zst == sha/bytes de zlib y la salida de `gzip -dc` es PREFIJO
      bit a bit del .zst. Fallo determinista (zlib corrupto, 0 bytes) o B2_INTENTOS fallos no deterministas -> el .gz se
      conserva en red_seguridad/_gz_no_recuperables.jsonl: no se reintenta mientras no cambie, un aviso de Telegram unico.
      B1 con .gz truncado: solo si TODO lo que zlib lee del .gz es prefijo del gemelo (el gemelo lo contiene entero).
  A)  .zst frios del volumen (mtime > 2 d, no abiertos) -> recomprimidos EN SU SITIO (mismo nombre y formato) a NIVEL_A
      (-19 --long=27): ventana 128 MiB, decodificable por `zstd -dc` y por compression.zstd (verificado 3-Dic). Se sustituyen
      atomicamente TODOS sus enlaces duros (ruta, red_seguridad, keep/dedup: find -samefile si hace falta); si no se
      encuentran todos, se omite.
Verificacion SIEMPRE antes de sustituir: sha256 del contenido descomprimido viejo == nuevo. Conserva mtime y permisos.
Guardas: dos flock (4-Dic): /tmp/compactador_red.lock para soltar familias + B1/B2 (cada hora) y
/tmp/compactador_sin_perdida.lock para A (puede seguir viva de una pasada anterior; son disjuntas), presupuesto de tiempo por pasada, nice 19 + ionice c3 + oom_score_adj 1000 (muere el primero),
MemAvailable >= 3,5 GB antes de cada fichero, espacio libre para el temporal. Libro: red_seguridad/_compactado.jsonl.
Uso: compactador_sin_perdida.py [--dry-run] [--minutos N]
     COMPACTA_SOLO=<ruta> (pruebas): solo ese fichero (fase red si es un .gz de la red; fase A si es un .zst). Con --dry-run y
     COMPACTA_SOLO sobre un .gz de la red se hace el analisis completo SOLO LECTURA (sin escribir nada).
"""
import fcntl, hashlib, json, os, re, shutil, subprocess, sys, time, zlib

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
SOLO = os.path.abspath(os.environ["COMPACTA_SOLO"]) if os.environ.get("COMPACTA_SOLO") else None
NO_REC = RED + "/_gz_no_recuperables.jsonl"       # 4-Dic: .gz truncados/corruptos que no se pueden sustituir sin perdida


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


def _clave_nr(p, st):
    return f"{p}|{st.st_ino}|{st.st_size}|{int(st.st_mtime)}"   # si el fichero cambia, se vuelve a intentar


B2_INTENTOS = 3     # fallos NO deterministas (sha/prefijo/IO) antes de darlo por no recuperable


def no_recuperables():
    """Claves que no se reintentan: un fallo determinista (contenido del .gz) o B2_INTENTOS fallos no deterministas."""
    defin, cuenta = set(), {}
    try:
        for l in open(NO_REC):
            try:
                r = json.loads(l)
                if r.get("definitivo", True):
                    defin.add(r["clave"])
                else:
                    cuenta[r["clave"]] = cuenta.get(r["clave"], 0) + 1
            except (ValueError, KeyError, AttributeError):
                pass
    except OSError:
        pass
    return defin | {k for k, c in cuenta.items() if c >= B2_INTENTOS}


def iter_zlib(p, est):
    """Todo lo que zlib decodifica del .gz (multi-miembro), INCLUIDA la linea parcial final, en trozos acotados (max 16 MiB por
    llamada: nada entero en RAM, tambien binario). est: eof (fin limpio de miembro al final del fichero), error, consumidos,
    relleno (bytes CERO tras el ultimo miembro completo: relleno de un crash, gzip lo ignora con rc=2; no es contenido).
    Basura NO nula tras un miembro = error (corrupto)."""
    d = zlib.decompressobj(31); alimentado = False; relleno = False; resto = b""
    est.update(eof=False, error=None, consumidos=0, relleno=0)
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            est["consumidos"] += len(chunk)
            if relleno:
                if chunk.count(0) != len(chunk):
                    est["error"] = "basura no nula tras el ultimo miembro"; return
                est["relleno"] += len(chunk); continue
            data = resto + chunk; resto = b""
            while True:
                if not alimentado and data:       # inicio de un miembro: cabecera gzip o relleno de ceros
                    if data == b"\x1f":
                        resto = data; break       # cabecera partida entre dos lecturas
                    if data[:2] != b"\x1f\x8b":
                        if data.count(0) != len(data):
                            est["error"] = "basura no nula tras el ultimo miembro"; return
                        relleno = True; est["relleno"] += len(data); break
                alimentado = alimentado or bool(data)
                try:
                    out = d.decompress(data, 1 << 24)
                except zlib.error as e:
                    est["error"] = str(e)[:120]; return
                if out:
                    yield out
                if d.eof:
                    data = d.unused_data; d = zlib.decompressobj(31); alimentado = False
                    if not data:
                        break
                elif d.unconsumed_tail:
                    data = d.unconsumed_tail
                elif len(out) == 1 << 24:
                    data = b""            # salida pendiente dentro de zlib: seguir drenando
                else:
                    break
    if alimentado:
        try:
            out = d.flush()               # truncado: lo que zlib aun tenga decodificado
        except zlib.error:
            out = b""
        if out:
            yield out
    est["eof"] = not alimentado and not resto


def _trozos(pr):
    for b in iter(lambda: pr.stdout.read(1 << 20), b""):
        yield b


def prefijo_de(corto, largo_path):
    """Compara en streaming: ¿el iterable `corto` es prefijo del contenido descomprimido de largo_path (.zst o .gz)?
    Lee el largo ENTERO (zstd/gzip estricto, rc==0) y devuelve (es_prefijo, sha256_largo, bytes_largo, bytes_corto)."""
    cmd = ["zstd", "-dcq", "--", largo_path] if es_zst(largo_path) else ["gzip", "-dc", "--", largo_path]
    pl = subprocess.Popen(NICE + cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    h = hashlib.sha256(); nl = nc = 0; ok = True; pend = b""
    try:
        for c in corto:
            nc += len(c)
            while ok and len(pend) < len(c):
                x = pl.stdout.read(max(1 << 20, len(c) - len(pend)))
                if not x:
                    break
                h.update(x); nl += len(x); pend += x
            if pend[:len(c)] != c:
                ok = False; break
            pend = pend[len(c):]
        if ok:
            for x in iter(lambda: pl.stdout.read(1 << 20), b""):
                h.update(x); nl += len(x)
    finally:
        pl.stdout.close()
        if not ok:
            pl.kill()
        rc = pl.wait()
    return ok and rc == 0, h.hexdigest(), nl, nc


MAX_COLA = 1 << 20   # cola del .gz mas alla del gemelo que se guarda aparte (en libro5 es la linea parcial: cientos de bytes)


def apuntar_nr(p, st, motivo, definitivo=True, fase="B1", **extra):
    """Apunta p en NO_REC. definitivo: no se reintenta mientras no cambie. No definitivo (rc de zstd, IO): se reintenta hasta
    B2_INTENTOS pasadas. Al quedar fuera para siempre: log <fase>_ERROR_no_recuperable (aviso de Telegram unico)."""
    if DRY:
        log(fase=f"{fase}_no_recuperable_dry", ruta=p, motivo=motivo, definitivo=definitivo, bytes_gz=st.st_size, **extra); return
    clave = _clave_nr(p, st); previos = 0
    if not definitivo:
        try:
            previos = sum(1 for l in open(NO_REC) if f'"clave": {json.dumps(clave)}' in l)
        except OSError:
            pass
    final = definitivo or previos + 1 >= B2_INTENTOS
    with open(NO_REC, "a") as f:
        f.write(json.dumps({"ts": time.strftime("%FT%TZ", time.gmtime()), "clave": clave, "ruta": p, "definitivo": definitivo,
                            "intento": previos + 1, "bytes_gz": st.st_size, "motivo": motivo, **extra}) + "\n")
    log(fase=f"{fase}_ERROR_no_recuperable" if final else f"{fase}_reintento", ruta=p, bytes_gz=st.st_size, error=motivo,
        intento=previos + 1, **extra)


def contraste_gemelo(p, gemelo, n_gzip, h_gzip):
    """.gz truncado frente a su gemelo .zst, en streaming: B = TODO lo que zlib lee del .gz; A = contenido del gemelo (zstd
    estricto). ok si uno es prefijo del otro, zstd rc 0, zlib sin error y la salida de `gzip -dc` (n_gzip, h_gzip) es prefijo
    de B. cola = bytes de B mas alla del final de A (b"" si el gemelo lo contiene entero; None si supera MAX_COLA)."""
    est = {}
    pa = subprocess.Popen(NICE + ["zstd", "-dcq", "--", gemelo], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    hb = hashlib.sha256(); hg = hashlib.sha256(); nb = na = 0; cola = bytearray(); ok = True; grande = False
    pend = b""; a_fin = False
    try:
        for c in iter_zlib(p, est):
            if nb < n_gzip:
                hg.update(c[:n_gzip - nb])
            hb.update(c); nb += len(c)
            i = 0
            while i < len(c) and not a_fin:
                if not pend:
                    pend = pa.stdout.read(1 << 20); na += len(pend)
                    if not pend:
                        a_fin = True; break
                k = min(len(pend), len(c) - i)
                if pend[:k] != c[i:i + k]:
                    ok = False; break
                pend = pend[k:]; i += k
            if not ok:
                break
            if a_fin and i < len(c):
                cola += c[i:]
                if len(cola) > MAX_COLA:
                    ok = False; grande = True; break
        if ok and not a_fin:              # el .gz acaba antes: el gemelo lo contiene; leerlo entero (rc estricto)
            for x in iter(lambda: pa.stdout.read(1 << 20), b""):
                na += len(x)
    finally:
        pa.stdout.close()
        if not ok:
            pa.kill()
        rc_a = pa.wait()
    if est.get("error"):
        motivo, det = f"zlib: gz corrupto ({est['error']})", True
    elif grande:
        motivo, det = f"cola tras el gemelo > {MAX_COLA} B", True
    elif not ok:                          # discrepancia de bytes (zstd se mata a proposito: su rc no cuenta)
        motivo, det = "el contenido del gemelo difiere de lo legible del .gz", True
    elif rc_a != 0:
        motivo, det = f"zstd del gemelo rc={rc_a}", False          # no determinista (OOM/kill/IO): se reintenta
    elif nb < n_gzip or hg.hexdigest() != h_gzip:
        motivo, det = "gzip -dc no es prefijo de lo que lee zlib", True
    else:
        motivo, det = None, None
    return dict(ok=motivo is None, motivo=motivo, determinista=det, cola=None if grande else bytes(cola), sha_legible=hb.hexdigest(),
                bytes_legibles=nb, bytes_gemelo=na, zlib_error=est.get("error"), cola_grande=grande)


def b2_truncado(p, st, dst, h_leg, n_leg, rc):
    """4-Dic: .gz truncado que solo vive en la red -> .zst con TODO lo legible. Devuelve bytes liberados.
    Fuente = zlib en proceso (iter_zlib), que da >= bytes que `gzip -dc` (medido: gzip se deja a veces el ultimo byte
    decodificado) e INCLUYE la linea parcial final: no se pierde ni un byte legible y quien lea el .zst ve lo de `gzip -dc`
    mas, como mucho, esos bytes finales. Verificacion antes de sustituir: zstd estricto del .zst == sha/bytes de zlib, y
    la salida de `gzip -dc` (la de sha_contenido_legible) es PREFIJO bit a bit del .zst.
    Fail-closed: ante cualquier duda el .gz se queda. Fallo determinista (zlib corrupto, 0 bytes) -> NO_REC al momento;
    no determinista (sha/prefijo/IO) -> se reintenta hasta B2_INTENTOS pasadas y luego NO_REC. Aviso de Telegram unico."""
    tmp = dst + ".tmp"

    def fallo(motivo, definitivo, **extra):
        if os.path.exists(tmp) and not DRY:
            os.unlink(tmp)                              # nunca dejar temporales: el .gz original queda intacto
        if DRY:
            log(fase="B2_truncado_dry", ruta=p, veredicto="no_recuperable" if definitivo else "fallo_reintentable",
                motivo=motivo, bytes_gz=st.st_size, **extra); return 0
        clave = _clave_nr(p, st)
        previos = 0
        if not definitivo:
            try:
                previos = sum(1 for l in open(NO_REC) if f'"clave": {json.dumps(clave)}' in l)
            except OSError:
                pass
        final = definitivo or previos + 1 >= B2_INTENTOS
        with open(NO_REC, "a") as f:
            f.write(json.dumps({"ts": time.strftime("%FT%TZ", time.gmtime()), "clave": clave, "ruta": p, "definitivo": definitivo,
                                "intento": previos + 1, "bytes_gz": st.st_size, "gzip_rc": rc, "bytes_legibles_gzip": n_leg,
                                "motivo": motivo, **extra}) + "\n")
        log(fase="B2_ERROR_no_recuperable" if final else "B2_truncado_reintento", ruta=p, error=motivo, bytes_gz=st.st_size,
            bytes_legibles_gzip=n_leg, intento=previos + 1, **extra)
        return 0

    if abierto(p):
        return 0                                        # un escritor aun lo tiene abierto: no esta «muerto», se reintenta
    try:
        est = {}
        hz = hashlib.sha256(); nz = 0
        if DRY:
            for b in iter_zlib(p, est):
                hz.update(b); nz += len(b)
        else:
            pz = subprocess.Popen(NICE + ["zstd", "-q", "-f", f"-{NIVEL_RED}", "--long=27", "-T2", "-o", tmp], stdin=subprocess.PIPE)
            try:
                for b in iter_zlib(p, est):
                    hz.update(b); nz += len(b); pz.stdin.write(b)
            finally:
                try:
                    pz.stdin.close()
                except BrokenPipeError:
                    pass                  # zstd murio: el rc de wait() lo dice
                if pz.wait() != 0:
                    raise OSError("zstd fallo al escribir el temporal")
        info = dict(bytes_zlib=nz, zlib_error=est.get("error"), zlib_eof=est.get("eof"), comp_consumidos=est.get("consumidos"),
                    relleno_ceros=est.get("relleno"), extra_zlib_vs_gzip=nz - n_leg)
        if est.get("error"):
            return fallo("zlib: gz corrupto (no solo truncado)", True, **info)
        if nz == 0:
            return fallo("0 bytes legibles", True, **info)
        if est.get("eof") and not est.get("relleno"):
            return fallo("zlib lo lee completo pero gzip dio rc!=0 (gzip interrumpido?)", False, **info)
        if nz < n_leg:
            return fallo("zlib da menos bytes que gzip -dc", False, **info)
        if DRY:
            log(fase="B2_truncado_dry", ruta=p, veredicto="recuperable", bytes_gz=st.st_size, bytes_legibles=nz, sha256=hz.hexdigest(),
                bytes_legibles_gzip=n_leg, sha256_gzip=h_leg, **info)
            return 0
        pg = subprocess.Popen(NICE + ["gzip", "-dc", "--", p], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        try:
            ok, h_t, n_t, n_g = prefijo_de(_trozos(pg), tmp)
        finally:
            pg.stdout.close(); pg.kill(); pg.wait()
        if not ok or n_g != n_leg or h_t != hz.hexdigest() or n_t != nz:
            os.unlink(tmp)
            return fallo("verificacion del .zst fallo (prefijo gzip -dc / sha zlib)", False, prefijo=ok, bytes_gzip_releidos=n_g,
                         sha_zst=h_t, bytes_zst_contenido=n_t, **info)
        st2 = os.lstat(p)
        if (st2.st_ino, st2.st_size, st2.st_mtime, st2.st_nlink) != (st.st_ino, st.st_size, st.st_mtime, 1):
            os.unlink(tmp); return 0                    # cambio mientras tanto: no tocar (se reintenta)
        sha_gz = sha_bytes(p)                           # procedencia del original que se suelta
        os.utime(tmp, (st.st_atime, st.st_mtime)); os.chmod(tmp, st.st_mode & 0o7777)
        os.replace(tmp, dst)
    except Exception as e:                              # IO/zstd/etc.: el .gz se conserva; cuenta como intento no determinista
        if os.path.exists(tmp):
            os.unlink(tmp)
        return fallo(f"excepcion {type(e).__name__}: {e}"[:200], False)
    try:
        os.unlink(p)                                    # el .zst ya esta verificado y en su sitio: el dato no corre peligro
    except OSError as e:
        log(fase="B2_ERROR_truncado_gz_sin_borrar", ruta=p, error=f".zst creado y verificado; falta borrar el .gz: {e}", sha256=hz.hexdigest())
        return 0
    ns = os.stat(dst).st_size
    log(fase="B2_truncado_zst", ruta=p, antes=st.st_size, despues=ns, sha256=hz.hexdigest(), bytes_legibles=nz, bytes_gz=st.st_size,
        sha256_gz=sha_gz, gzip_rc=rc, bytes_legibles_gzip=n_leg, sha256_gzip=h_leg, **info)
    return st.st_size - ns


def fase_red():
    """B1 + B2 sobre ficheros que solo viven en la red."""
    liberado = 0
    nr = no_recuperables()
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
            if SOLO and p != SOLO:
                continue          # pruebas: solo ese fichero
            if _clave_nr(p, st) in nr:
                continue          # 4-Dic: ya apuntado como no recuperable (se conserva, sin reintento ni aviso repetido)
            todas = rutas_red.get(st.st_ino, [p])
            if len(todas) != st.st_nlink or not mem_ok():
                continue          # algun enlace vive fuera de la red: no es «solo red»
            if p != min(todas):
                continue          # el inodo se procesa una vez, desde su primera ruta
            if any(os.path.lexists(q[len(RED):]) for q in todas):
                continue          # copia de un fichero de la raiz que sigue vivo: se compacta cuando su retencion lo borre
            base = n[:-3]
            gemelos = [k + "/" + base + ".zst" for k in KEEP if os.path.exists(k + "/" + base + ".zst")]
            gemelo = gemelos[0] if gemelos else None
            if len(todas) > 1 and not gemelo:
                continue          # 4-Dic: ni B1 (sin gemelo) ni B2 (varios enlaces) pueden actuar: no re-descomprimirlo cada hora
            if DRY and not SOLO:
                log(fase="B_dry", ruta=p, bytes=st.st_size, gemelo=gemelo); liberado += st.st_size; continue
            try:
                # una sola pasada tolerante: rc!=0 = gz truncado/corrupto (antes, sin gemelo, sha_contenido lanzaba ERROR cada hora)
                h_old, n_old, rc = sha_contenido_legible(p)
                if rc and abierto(p):
                    continue      # truncado porque un escritor sigue con el fd abierto: ni B1 ni B2 (se reintenta)
                cg = None
                if gemelo:
                    if rc:      # truncado: algun gemelo debe contener TODO lo que zlib lee del .gz, salvo una cola pequena que se guarda aparte
                        for gm in gemelos:
                            sg0 = os.stat(gm)
                            cg = contraste_gemelo(p, gm, n_old, h_old)
                            if cg["ok"]:
                                gemelo = gm; break
                        igual = cg["ok"] and cg["cola"] == b""
                    else:
                        sg0 = os.stat(gemelo); h_g, _ = sha_contenido(gemelo); igual = h_g == h_old
                    if (igual or (cg and cg["ok"])) and not DRY:   # /code-review 4-Dic: tambien el camino no truncado se re-comprueba
                        # el gemelo comparado sigue siendo el mismo (fase A puede recomprimirlo en paralelo, una retencion borrarlo) y
                        # todos los enlaces del .gz siguen en la red; si no, nada se borra (se reintenta en otra pasada)
                        try:
                            sg = os.stat(gemelo); st2 = os.lstat(p)
                        except OSError:
                            continue
                        if ((sg.st_ino, sg.st_size, sg.st_mtime) != (sg0.st_ino, sg0.st_size, sg0.st_mtime) or st2.st_nlink != len(todas)
                                or (st2.st_ino, st2.st_size, st2.st_mtime) != (st.st_ino, st.st_size, st.st_mtime) or abierto(p)):
                            continue
                    if cg and cg["ok"] and cg["cola"]:
                        # 4-Dic: gemelo = legible del .gz MENOS la linea parcial final (libro5_recomprime_truncado la descarta). Se
                        # suelta el .gz guardando SOLO la cola en <base>.cola_tras_gemelo junto al .gz: gemelo ‖ cola == todo lo legible.
                        side = p[:-3] + ".cola_tras_gemelo"
                        sha_cola = hashlib.sha256(cg["cola"]).hexdigest()
                        info = dict(gemelo=gemelo, rutas=todas, bytes=st.st_size, sha256=cg["sha_legible"], bytes_legibles=cg["bytes_legibles"],
                                    bytes_gemelo=cg["bytes_gemelo"], bytes_legibles_gzip=n_old, cola=side, bytes_cola=len(cg["cola"]),
                                    sha256_cola=sha_cola, gzip_rc=rc, gemelo_ino=sg0.st_ino, gemelo_bytes_zst=sg0.st_size)
                        if DRY:
                            log(fase="B1_gemelo_cola_dry", ruta=p, **info); liberado += st.st_size; continue
                        if os.path.lexists(side):
                            if not os.path.isfile(side) or os.path.islink(side):
                                apuntar_nr(p, st, "ya existe un .cola_tras_gemelo que no es un fichero normal", **info); continue
                            with open(side, "rb") as f:
                                previa = f.read(MAX_COLA + 1)
                            if previa != cg["cola"]:
                                apuntar_nr(p, st, "ya existe un .cola_tras_gemelo distinto: se conserva todo", **info); continue
                        else:
                            with open(side + ".tmp", "wb") as f:
                                f.write(cg["cola"]); f.flush(); os.fsync(f.fileno())
                            with open(side + ".tmp", "rb") as f:
                                if f.read() != cg["cola"]:
                                    raise OSError("relectura de la cola distinta")
                            os.replace(side + ".tmp", side)
                        fd = os.open(os.path.dirname(side), os.O_RDONLY)
                        try:
                            os.fsync(fd)          # el nombre de la cola es durable ANTES de borrar el .gz
                        finally:
                            os.close(fd)
                        sha_gz = sha_bytes(p)
                        for q in todas:
                            os.unlink(q)
                        liberado += st.st_size
                        log(fase="B1_gemelo_cola", ruta=p, sha256_gz=sha_gz, **info)
                        continue
                    if igual:
                        if not DRY:
                            for q in todas:
                                os.unlink(q)
                        liberado += st.st_size
                        log(fase="B1_gemelo_dry" if DRY else "B1_gemelo", ruta=p, rutas=todas, gemelo=gemelo, bytes=st.st_size,
                            sha256=h_old, gz_truncado=bool(rc), bytes_legibles=n_old)
                        continue
                motivo_g = cg["motivo"] if cg else None
                det_g = cg["determinista"] if cg else True
                if len(todas) > 1:
                    if rc:      # truncado, varios enlaces y sin gemelo valido: nadie puede actuar -> no re-leerlo cada hora
                        apuntar_nr(p, st, f"truncado con varios enlaces en la red: {motivo_g}", det_g, rutas=todas, gzip_rc=rc,
                                   bytes_legibles_gzip=n_old, gemelos=gemelos)
                    continue          # B2 solo con un enlace: con varios, sustituir uno dejaria el .gz vivo y duplicaria
                dst = p[:-3] + ".zst"
                if os.path.lexists(dst):
                    if rc:      # truncado y ya hay un .zst con su nombre (p. ej. enlace del gemelo): B2 no puede escribir
                        apuntar_nr(p, st, f"truncado y ya existe {os.path.basename(dst)} en la red: {motivo_g or 'sin gemelo'}",
                                   det_g, gzip_rc=rc, bytes_legibles_gzip=n_old, gemelos=gemelos)
                    continue
                if shutil.disk_usage(V).free < st.st_size + 2e9:
                    return liberado
                if rc:
                    try:
                        liberado += b2_truncado(p, st, dst, h_old, n_old, rc)
                    except OSError:
                        raise
                    except Exception as e:      # import/clave inesperada: el .gz se conserva, se avisa (latch 6 h)
                        raise OSError(f"b2_truncado: {type(e).__name__}: {e}")
                    continue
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
                for t in (p[:-3] + ".zst.tmp", p[:-3] + ".cola_tras_gemelo.tmp"):
                    if os.path.exists(t):
                        os.unlink(t)
    return liberado


# 04-Dic (OK Javi): familias CRUDAS que salen de la red pasados SOLTAR_DIAS dias (fecha del NOMBRE). Solo inodos cuyos
# enlaces viven TODOS en la red (lo que una retencion ya borro); nunca rutas protegidas/keep ni el archivo 60 d.
#   maker_ms: su extracto vive 60 d en registro_5m_barato/m5_registro/m15_registro; multivenue_ms: grabacion Binance cruda.
# 5-Dic (chief, OK Javi «no perder nada»): DESACTIVADO. Una copia que solo vive en la red ES la unica copia (perdida 4-Dic:
# maker_ms h/b y multivenue 01-13 Nov). Antes: maker_ms y multivenue_ms a 7 d. Reactivar solo con mapa campo->derivado verificado.
SOLTAR = []
#SOLTAR_ANTES_5DIC = [(re.compile(r"^maker_ms_(\d{4}-\d{2}-\d{2})_\d+"), 7), (re.compile(r"^multivenue_ms_(\d{4}-\d{2}-\d{2})_"), 7)]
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
                try:      # /code-review 4-Dic: ruta soltada/borrada durante la recompresion -> no re-crearla; otro inodo -> no pisarlo
                    if os.lstat(q).st_ino != st.st_ino:
                        continue
                except FileNotFoundError:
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
    nuevo_nr = any(e.get("fase", "").endswith("_ERROR_no_recuperable") for e in ERRORES)   # 4-Dic: aviso unico, nunca tapado por el latch
    try:
        if time.time() - float(open(lt).read()) < 6 * 3600 and not nuevo_nr:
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
    # 4-Dic (Javi: que arranque mas rapido): las fases que LIBERAN (soltar familias + red) tienen su propio lock y corren cada hora
    # aunque una fase A (recompresion -19 de ficheros de 1,5-2 GB, ~40-110 min con carga alta) siga viva de una pasada anterior.
    # Son disjuntas: A trata .zst con algun enlace FUERA de la red; soltar/B2 solo inodos con TODOS sus enlaces dentro.
    lr = open("/tmp/compactador_red.lock", "w")
    try:
        fcntl.flock(lr, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        return 0
    try:
        with open(f"/proc/{os.getpid()}/oom_score_adj", "w") as f:
            f.write("1000")
    except OSError:
        pass
    os.nice(19)
    subprocess.run(["ionice", "-c3", "-p", str(os.getpid())], stderr=subprocess.DEVNULL)   # la lectura zlib de b2_truncado es en proceso
    l0 = shutil.disk_usage(V).free
    ls_ = 0 if os.environ.get("COMPACTA_SOLO") else fase_soltar_familias()
    lb = fase_red()       # 4-Dic: con COMPACTA_SOLO trata solo ese fichero (filtro dentro)
    fcntl.flock(lr, fcntl.LOCK_UN); lr.close()
    lk = open("/tmp/compactador_sin_perdida.lock", "w")   # lock de la fase A (el mismo de antes: excluye pasadas viejas en A)
    try:
        fcntl.flock(lk, fcntl.LOCK_EX | fcntl.LOCK_NB); a_ok = True
    except OSError:
        a_ok = False; print(json.dumps({"fase": "A_omitida", "motivo": "otra pasada sigue en fase A"}), flush=True)
    la = fase_a() if a_ok else 0
    avisar_errores()
    print(json.dumps({"fin": time.strftime("%FT%TZ", time.gmtime()), "liberado_red_gb": round(lb / 1e9, 2), "liberado_zst_gb": round(la / 1e9, 2),
                      "libre_antes_gb": round(l0 / 1e9, 1), "libre_ahora_gb": round(shutil.disk_usage(V).free / 1e9, 1), "dry_run": DRY}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
