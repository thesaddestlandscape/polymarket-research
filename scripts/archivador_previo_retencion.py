#!/usr/bin/env python3
"""archivador_previo_retencion.py (5-Dic, encargo chief/Javi): copia a ARCHIVO, ANTES de que su escritor lo borre, todo fichero
CERRADO de las familias en RIESGO de AUDITORIA_BORRADOS_5dic.md (multivenue_ms, sonda1, loggers con retencion propia, sa_ms2).

REGLA ABSOLUTA: este script NO borra ni modifica ningun original ni nada del archivo. Unicas escrituras: ARCH/<familia>/..., ARCH/MANIFEST.jsonl,
ARCH/_estado.json y temporales propios en ARCH/.tmp/ (los unicos que se limpian, y solo si la copia falla).
  - fichero comprimido (.gz .zst .xz .bz2 .npz .parquet) en el mismo FS e inmutable (mtime > EDAD, no abierto): ENLACE DURO (0 bytes);
  - comprimido en otro FS: copia + verificacion byte a byte (sha256 + cmp);
  - plano (csv/json/jsonl/k/...): zstd -19 --long=27 -> verificado con `zstd -dc --long=27 | cmp - original`; sha256 del original en el manifest.
Idempotente (destino ya existente + en manifest = no se toca). Un fallo de verificacion no deja copia parcial (se borra solo el .tmp).
Guardas: sdb <15 GB libres -> no copia (los enlaces duros, que no gastan disco, si se crean) y avisa por Telegram con latch;
nice 19 / ionice -c3; fuera de 06:00-09:30Z (salvo --force); MemAvailable >= 3 GB para zstd -19.
Uso: archivador_previo_retencion.py [--dry [--md RUTA]] [--solo FAMILIA] [--dias-mas-antiguos N] [--max-gb G] [--force]
"""
import fcntl, glob, hashlib, json, os, re, resource, subprocess, sys, time, uuid
from datetime import datetime, timezone

VOL = "/mnt/HC_Volume_106538179"
ARCH = VOL + "/archivo_permanente"
DL = "/root/polymarket-research-datalogs"
EXT_INM = (".gz", ".zst", ".xz", ".bz2", ".npz", ".parquet")
EDAD = 3600                      # mtime > 60 min (cerrado)
PISO_LIBRE_GB = 15.0
RAM_MIN_ZSTD_MB = 3000
RE_FECHA = re.compile(r"(\d{4}-\d{2}-\d{2})")
SIN_RETENCION = 10 ** 6


def F(nombre, dirs, pats, ret_dias, base="mtime", solo_pasado=False, nota=""):
    """dirs = [(etiqueta, ruta)]; ret_dias None = presupuesto (multivenue); base = 'mtime' | 'nombre' (fecha del nombre)."""
    return dict(nombre=nombre, dirs=dirs, pats=pats, ret=ret_dias, base=base, solo_pasado=solo_pasado, nota=nota)


def familias_por_defecto():
    return [  # orden = prioridad de desempate; la urgencia real sale de los dias que faltan para el borrado del escritor
        F("multivenue_ms", [("", VOL + "/multivenue_ms")], ["multivenue_ms_*.csv.gz", "multivenue_ms_*.csv.zst"], None,
          nota="multivenue_ms_fase0.py:187-202 presupuesto 15 GB (borra el .csv.gz mas antiguo >24 h); .zst no entra en su glob"),
        F("sonda1", [("pasivo", DL + "/sonda1/pasivo"), ("real", DL + "/sonda1/real")],
          ["sonda1_*", "ctx_sonda1_*"], 14, base="nombre", solo_pasado=True, nota="sonda1.py:594-600 rotar_datalogs 14 d (fecha del nombre)"),
        F("universo_5m", [("", DL + "/universo_5m")], ["new_market_universo_*.csv.gz", "adelanto_*.csv"], 7, nota="universo_5m_io.py:213 7 d"),
        F("perps_trades", [("", DL + "/perps_trades")], ["perps_trades_*.csv"], 30, nota="fetch_polymarket_perps_trades_rec.py:32 30 d"),
        F("h47_mids", [("", DL)], ["h47_mids_*.jsonl.gz"], 14, nota="h47_robustez.py:363 14 d (dev)"),
        F("vigia_suelo_p5_kcache", [("", DL + "/vigia_suelo_p5/kcache")], ["*.k"], 60, nota="vigia_suelo_p5_horario.py:86 60 d"),
        F("vida_puja_virtual", [("", DL + "/vida_puja_virtual")], ["vpv_*.csv.gz"], 30, nota="vida_puja_virtual_5m.py:117 (ultimos 30 ficheros)"),
        F("sondeo_hueco_4h", [("", DL)], ["sondeo_hueco_*.csv.gz"], 5, nota="sondeador_hueco_4h.py:102 5 d"),
        F("sa_ms2", [("sa_ms2", DL + "/precinto_29nov/sa_ms2"), ("sa_ms2_btc", DL + "/precinto_29nov/sa_ms2_btc")], ["ms2_*"], 45,
          nota="sa_ms2_diario.sh:31 45 d (primer borrado ~13-Ene)"),
    ]


def ahora_utc():
    return datetime.now(timezone.utc)


def es_inmutable_ext(nombre):
    return nombre.endswith(EXT_INM)


def abiertos():
    """Rutas reales abiertas por cualquier proceso (una sola pasada por /proc/*/fd)."""
    s = set()
    for fd in glob.glob("/proc/[0-9]*/fd/*"):
        try:
            s.add(os.path.realpath(os.readlink(fd)))
        except OSError:
            pass
    return s


def fecha_de(nombre, st):
    m = RE_FECHA.search(nombre)
    return m.group(1) if m else datetime.fromtimestamp(st.st_mtime, timezone.utc).strftime("%Y-%m-%d")


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def cargar_manifest(arch):
    vistos = {}
    mp = os.path.join(arch, "MANIFEST.jsonl")
    if os.path.exists(mp):
        for ln in open(mp, encoding="utf-8"):
            try:
                d = json.loads(ln)
                vistos[d["dst"]] = d
            except Exception:
                pass
    return vistos


def escribir_manifest(arch, reg):
    os.makedirs(arch, exist_ok=True)
    with open(os.path.join(arch, "MANIFEST.jsonl"), "a", encoding="utf-8") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        f.write(json.dumps(reg, sort_keys=True) + "\n"); f.flush(); os.fsync(f.fileno())
        fcntl.flock(f, fcntl.LOCK_UN)


def candidatos(fam, ahora, abiertos_set, arch):
    """Ficheros cerrados de la familia (rutas resueltas, sin duplicados), con dias que faltan para el borrado de su escritor."""
    t = ahora.timestamp()
    hoy = ahora.strftime("%Y-%m-%d")
    vistos, out = set(), []
    for etiqueta, d in fam["dirs"]:
        for pat in fam["pats"]:
            for p in sorted(glob.glob(os.path.join(d, pat))):
                real = os.path.realpath(p)
                if real in vistos or not os.path.isfile(real):
                    continue
                vistos.add(real)
                st = os.stat(real)
                nombre = os.path.basename(p)
                if t - st.st_mtime < EDAD or real in abiertos_set or os.path.realpath(p) in abiertos_set:
                    out.append(dict(real=real, etiqueta=etiqueta, nombre=nombre, st=st, estado="abierto_o_reciente")); continue
                fch = fecha_de(nombre, st)
                if fam["solo_pasado"] and fch >= hoy and not es_inmutable_ext(nombre):
                    out.append(dict(real=real, etiqueta=etiqueta, nombre=nombre, st=st, estado="dia_en_curso")); continue
                if not es_inmutable_ext(nombre) and fam["solo_pasado"] and os.path.exists(real + ".gz"):
                    out.append(dict(real=real, etiqueta=etiqueta, nombre=nombre, st=st, estado="gemelo_gz")); continue
                out.append(dict(real=real, etiqueta=etiqueta, nombre=nombre, st=st, estado="cerrado", fecha=fch))
    cer = [c for c in out if c["estado"] == "cerrado"]
    # dias hasta el borrado del escritor
    if fam["ret"] is None:                                  # presupuesto: se borra el gz mas antiguo cuando el total supera 15 GB
        gz = sorted((c for c in cer if c["nombre"].endswith(".csv.gz")), key=lambda c: c["st"].st_mtime)
        tot_gz = sum(c["st"].st_size for c in gz) + sum(c["st"].st_size for c in out if c["estado"] != "cerrado" and c["nombre"].endswith(".csv.gz"))
        g = max(crecimiento_bytes_dia(cer + [c for c in out if c["estado"] != "cerrado"], t), 1)
        acum = 0
        for c in gz:
            c["dias"] = max(0.0, (15e9 - tot_gz + acum) / g); acum += c["st"].st_size
        for c in cer:
            c.setdefault("dias", SIN_RETENCION)
    else:
        for c in cer:
            if fam["base"] == "nombre":
                dt = datetime.strptime(c["fecha"], "%Y-%m-%d").replace(tzinfo=timezone.utc).timestamp()
            else:
                dt = c["st"].st_mtime
            c["dias"] = max(0.0, (dt + fam["ret"] * 86400 - t) / 86400)
    return out


def crecimiento_bytes_dia(cs, t, dias=7):
    """Bytes/dia por dia de mtime de los ultimos `dias` dias completos."""
    por = {}
    for c in cs:
        edad = (t - c["st"].st_mtime) / 86400
        if 1 <= edad < dias + 1 or (0 <= edad < 1 and False):
            k = int(edad)
            por[k] = por.get(k, 0) + c["st"].st_size
    return sum(por.values()) / dias if por else 0


def destino(arch, fam, c):
    nm = c["nombre"] if es_inmutable_ext(c["nombre"]) else c["nombre"] + ".zst"
    return os.path.join(arch, fam["nombre"], c["etiqueta"], nm)


def modo_de(c, arch):
    if es_inmutable_ext(c["nombre"]):
        os.makedirs(arch, exist_ok=True)
        return "hardlink" if c["st"].st_dev == os.stat(arch).st_dev else "copia"
    return "zstd"


def mem_disponible_mb():
    for ln in open("/proc/meminfo"):
        if ln.startswith("MemAvailable:"):
            return int(ln.split()[1]) // 1024
    return 0


def _limite_zstd():
    os.nice(19)
    resource.setrlimit(resource.RLIMIT_AS, (4 << 30, 4 << 30))


def _limpiar_tmp(arch, tmp):
    """Unico unlink del script: SOLO temporales dentro de ARCH/.tmp/."""
    if os.path.dirname(os.path.abspath(tmp)) == os.path.abspath(os.path.join(arch, ".tmp")) and os.path.exists(tmp):
        os.unlink(tmp)


def verificar_zstd(tmp, src):
    p1 = subprocess.Popen(["zstd", "-dc", "--long=27", "-q", tmp], stdout=subprocess.PIPE, preexec_fn=_limite_zstd)
    p2 = subprocess.Popen(["cmp", "-", src], stdin=p1.stdout, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    p1.stdout.close()
    rc2 = p2.wait(); rc1 = p1.wait()
    return rc1 == 0 and rc2 == 0


def archivar(fam, c, arch, ahora_ts=None):
    """Archiva UN fichero. Devuelve registro del manifest o None (fallo, sin dejar copia parcial). Nunca toca el original."""
    src, st0 = c["real"], c["st"]
    dst = destino(arch, fam, c)
    modo = modo_de(c, arch)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    tmpdir = os.path.join(arch, ".tmp"); os.makedirs(tmpdir, exist_ok=True)
    h = sha256(src)
    reg = dict(ts=(ahora_utc().strftime("%Y-%m-%dT%H:%M:%SZ")), familia=fam["nombre"], src=src, nombre=c["nombre"], src_size=st0.st_size,
               src_mtime=st0.st_mtime, sha256=h, dst=dst, modo=modo)

    def sin_cambios():
        s = os.stat(src)
        return (s.st_size, s.st_mtime_ns) == (st0.st_size, st0.st_mtime_ns)

    if modo == "hardlink":
        if not sin_cambios():
            return None
        os.link(src, dst)                                   # falla si ya existe (EEXIST): nunca pisa
        if os.stat(dst).st_ino != os.stat(src).st_ino:
            return None
        reg["dst_size"] = os.stat(dst).st_size
        return reg
    tmp = os.path.join(tmpdir, uuid.uuid4().hex)
    try:
        if modo == "copia":
            with open(src, "rb") as a, open(tmp, "wb") as b:
                for blk in iter(lambda: a.read(1 << 22), b""):
                    b.write(blk)
                b.flush(); os.fsync(b.fileno())
            ok = subprocess.run(["cmp", "-s", tmp, src]).returncode == 0
        else:
            r = subprocess.run(["zstd", "-19", "--long=27", "-T1", "-q", "-f", "-o", tmp, src], preexec_fn=_limite_zstd)
            ok = r.returncode == 0 and verificar_zstd(tmp, src)
        if not ok or not sin_cambios() or os.path.exists(dst):
            _limpiar_tmp(arch, tmp); return None
        reg["dst_size"] = os.stat(tmp).st_size
        os.rename(tmp, dst)                                 # atomico; dst no existia
        return reg
    except Exception:
        _limpiar_tmp(arch, tmp)
        return None


def telegram(msg):
    try:
        sys.path.insert(0, "/root/polymarket-research")
        from shadow_digest import enviar_telegram
        enviar_telegram(msg, bot="cripto")
    except Exception as e:
        print("TELEGRAM FALLO:", repr(e)[:200])


def estimar_ratio(cs):
    """Ratio zstd-19 medido sobre la cabecera (8 MB) de hasta 3 planos."""
    ent = sal = 0
    for c in cs[:3]:
        try:
            with open(c["real"], "rb") as f:
                b = f.read(8 << 20)
            r = subprocess.run(["zstd", "-19", "--long=27", "-q", "-c"], input=b, stdout=subprocess.PIPE, preexec_fn=_limite_zstd)
            ent += len(b); sal += len(r.stdout)
        except Exception:
            pass
    return (sal / ent) if ent else 0.2


def plan(fams, arch, solo=None, ahora=None):
    ahora = ahora or ahora_utc()
    ab = abiertos()
    man = cargar_manifest(arch)
    res = []
    for fam in fams:
        if solo and fam["nombre"] != solo:
            continue
        out = candidatos(fam, ahora, ab, arch)
        pend, hechos = [], 0
        for c in out:
            if c["estado"] != "cerrado":
                continue
            dst = destino(arch, fam, c)
            if os.path.exists(dst) and dst in man:
                hechos += 1
            else:
                pend.append(c)
        res.append(dict(fam=fam, todos=out, pend=sorted(pend, key=lambda c: (c["dias"], c["st"].st_mtime)), hechos=hechos))
    return res


def ejecutar(fams, arch, solo=None, dias_mas_antiguos=None, max_gb=None, ahora=None, telegram_fn=telegram, forzar_ventana=True):
    """Archiva en orden de urgencia. Devuelve (ok, fallos, bytes_destino)."""
    os.makedirs(arch, exist_ok=True)
    lock = open(os.path.join(arch, ".lock"), "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        print("otro archivador en curso"); return 0, 0, 0
    st = os.statvfs(arch); libre = st.f_bavail * st.f_frsize / 1e9
    pl = plan(fams, arch, solo, ahora)
    cola = [(r["fam"], c) for r in pl for c in r["pend"]]
    cola.sort(key=lambda x: (x[1]["dias"], x[1]["st"].st_mtime))
    if dias_mas_antiguos:
        fechas = sorted({c["fecha"] for _, c in cola if c["dias"] < SIN_RETENCION})[:dias_mas_antiguos]
        cola = [(f, c) for f, c in cola if c["dias"] < SIN_RETENCION and c["fecha"] in fechas]
    man = cargar_manifest(arch)
    ok = fallos = nbytes = 0
    sin_sitio = []
    mem_avisada = False
    for fam, c in cola:
        if max_gb is not None and nbytes >= max_gb * 1e9:
            break
        modo = modo_de(c, arch)
        if modo != "hardlink":
            libre = os.statvfs(arch).f_bavail * os.statvfs(arch).f_frsize / 1e9
            if libre < PISO_LIBRE_GB:
                sin_sitio.append((fam, c)); continue
            if modo == "zstd" and mem_disponible_mb() < RAM_MIN_ZSTD_MB:
                if not mem_avisada:
                    print("RAM < %d MB: se omiten los planos (zstd -19); reintento en el proximo ciclo" % RAM_MIN_ZSTD_MB); mem_avisada = True
                continue
        dst = destino(arch, fam, c)
        if os.path.exists(dst):                             # destino existe sin manifest (corte entre rename y manifest): verificar y registrar
            if dst not in man and os.path.exists(dst):
                h = sha256(c["real"])
                if modo == "hardlink" and os.stat(dst).st_ino == os.stat(c["real"]).st_ino or (modo != "hardlink" and (verificar_zstd(dst, c["real"]) if modo == "zstd" else subprocess.run(["cmp", "-s", dst, c["real"]]).returncode == 0)):
                    escribir_manifest(arch, dict(ts=ahora_utc().strftime("%Y-%m-%dT%H:%M:%SZ"), familia=fam["nombre"], src=c["real"], nombre=c["nombre"],
                                                  src_size=c["st"].st_size, src_mtime=c["st"].st_mtime, sha256=h, dst=dst, modo=modo + "+recuperado",
                                                  dst_size=os.stat(dst).st_size)); ok += 1
                else:
                    print("DESTINO EXISTENTE NO VERIFICA (no se toca):", dst); fallos += 1
            continue
        reg = archivar(fam, c, arch)
        if reg is None:
            fallos += 1; print("FALLO archivando", c["real"]); continue
        escribir_manifest(arch, reg); ok += 1
        nbytes += reg["dst_size"] if reg["modo"] != "hardlink" else 0
    if sin_sitio:
        _avisar_sin_sitio(arch, sin_sitio, libre, telegram_fn)
    return ok, fallos, nbytes


def _avisar_sin_sitio(arch, sin_sitio, libre, telegram_fn):
    ep = os.path.join(arch, "_estado.json")
    est = json.load(open(ep)) if os.path.exists(ep) else {}
    riesgo = [(f["nombre"], c["nombre"], c["dias"]) for f, c in sin_sitio if c["dias"] < 7]
    firma = sorted({r[0] for r in riesgo}) + [time.strftime("%Y-%m-%d")]         # sin valores recalculados cada ciclo
    if riesgo and est.get("firma") != firma:
        por = {}
        for fam, nm, d in riesgo:
            por.setdefault(fam, []).append(d)
        txt = "; ".join("%s: %d ficheros (el primero cae en %.1f d)" % (k, len(v), min(v)) for k, v in sorted(por.items()))
        telegram_fn("🧱 archivador_previo_retencion: sdb con %.1f GB libres (<%d): NO copia. En riesgo de borrado <7 d: %s" % (libre, PISO_LIBRE_GB, txt))
        est["firma"] = firma
        json.dump(est, open(ep + ".tmp", "w")); os.replace(ep + ".tmp", ep)


def dry_md(fams, arch, ruta_md):
    ahora = ahora_utc(); t = ahora.timestamp()
    pl = plan(fams, arch, None, ahora)
    st = os.statvfs(VOL if os.path.exists(VOL) else arch); libre = st.f_bavail * st.f_frsize / 1e9
    filas, tot_pend_disco, tot_crec_disco = [], 0.0, 0.0
    for r in pl:
        fam, todos, pend = r["fam"], r["todos"], r["pend"]
        cer = [c for c in todos if c["estado"] == "cerrado"]
        planos = [c for c in pend if not es_inmutable_ext(c["nombre"])]
        ratio = estimar_ratio(planos) if planos else 0.2
        def coste(c):
            m = modo_de(c, arch)
            return 0 if m == "hardlink" else (c["st"].st_size if m == "copia" else c["st"].st_size * ratio)
        pend_origen = sum(c["st"].st_size for c in pend); pend_disco = sum(coste(c) for c in pend)
        crec = crecimiento_bytes_dia(todos, t)
        # coste en disco por dia: igual que la politica de cada fichero (aprox. con la proporcion pendiente)
        # REGIMEN: el enlace duro es 0 GB solo mientras el escritor no borre; en cuanto borra (que es el motivo del archivador) el inodo
        # sigue vivo en ARCH y ocupa su tamano completo -> en regimen cuenta entero (el mismo dato que el escritor ya no cuenta).
        if cer:
            fr = sum({"hardlink": 1, "copia": 1, "zstd": ratio}[modo_de(c, arch)] * c["st"].st_size for c in cer) / max(1, sum(c["st"].st_size for c in cer))
        else:
            fr = 0
        crec_disco = crec * fr
        pend_latente = sum(c["st"].st_size * {"hardlink": 1, "copia": 1, "zstd": ratio}[modo_de(c, arch)] for c in pend)
        tot_pend_disco += pend_disco; tot_crec_disco += crec_disco; tot_lat = globals().get('_tl', 0) + pend_latente; globals()['_tl'] = tot_lat
        prox = min((c["dias"] for c in cer if c["dias"] < SIN_RETENCION), default=None)
        filas.append((fam["nombre"], len(cer), r["hechos"], len(pend), pend_origen / 1e9, pend_disco / 1e9, crec / 1e9, crec_disco / 1e9, prox,
                      sum(1 for c in todos if c["estado"] != "cerrado"), fam["nota"], ratio if planos else None))
    tot_lat = globals().get('_tl', 0)
    margen = (libre - PISO_LIBRE_GB - tot_pend_disco / 1e9) / (tot_crec_disco / 1e9) if tot_crec_disco > 0 else float("inf")
    L = ["# ARCHIVADOR_DRY_5dic -- ensayo en seco de archivador_previo_retencion.py (%s UTC)" % ahora.strftime("%Y-%m-%d %H:%M"), "",
         "Solo lectura: no se ha copiado nada en este ensayo. 'coste disco' = lo que ocuparia en sdb (enlace duro = 0; plano = zstd -19 --long=27 medido sobre la cabecera).", "",
         "| familia | cerrados | ya archivados | pendientes | GB origen pend. | GB disco pend. (ahora) | GB/dia origen | GB/dia disco (regimen) | proximo borrado del escritor | abiertos/omitidos |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for f in filas:
        pr = ("%.1f d" % f[8]) if f[8] is not None else "n/a (sin retencion propia)"
        L.append("| %s | %d | %d | %d | %.2f | %.2f | %.2f | %.3f | %s | %d |" % (f[0], f[1], f[2], f[3], f[4], f[5], f[6], f[7], pr, f[9]))
    L += ["", "Coste en disco pendiente AHORA: **%.2f GB** (enlaces duros = 0); LATENTE (cuando los escritores borren su copia, el archivo conserva el inodo): **%.2f GB**; crecimiento en regimen: **%.3f GB/dia**; sdb libre ahora: **%.1f GB**; piso del archivador %d GB." % (
        tot_pend_disco / 1e9, tot_lat / 1e9, tot_crec_disco / 1e9, libre, PISO_LIBRE_GB),
          "Dias de margen del sdb (libre - piso - pendiente ahora) / crecimiento en regimen (el latente se materializa al ritmo del crecimiento, ya contado): **%s**." % ("sin crecimiento medible" if margen == float("inf") else "%.0f d" % margen), "", "## Notas por familia"]
    for f in filas:
        L.append("- %s: %s%s" % (f[0], f[10], ("; ratio zstd medido %.2f" % f[11]) if f[11] else ""))
    open(ruta_md, "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L))


def main():
    a = sys.argv[1:]
    dry = "--dry" in a
    forzar = "--force" in a
    solo = a[a.index("--solo") + 1] if "--solo" in a else None
    dma = int(a[a.index("--dias-mas-antiguos") + 1]) if "--dias-mas-antiguos" in a else None
    mg = float(a[a.index("--max-gb") + 1]) if "--max-gb" in a else None
    md = a[a.index("--md") + 1] if "--md" in a else DL + "/disco_27nov/ARCHIVADOR_DRY_5dic.md"
    try:
        os.nice(19); subprocess.run(["ionice", "-c3", "-p", str(os.getpid())], check=False)
    except Exception:
        pass
    fams = familias_por_defecto()
    if dry:
        dry_md(fams, ARCH, md); return 0
    h = ahora_utc().hour * 60 + ahora_utc().minute
    if not forzar and 6 * 60 <= h < 9 * 60 + 30:
        print("ventana 06:00-09:30Z: no se ejecuta (usa --force)"); return 0
    ok, fallos, nb = ejecutar(fams, ARCH, solo, dma, mg)
    print("archivados %d, fallos %d, bytes nuevos en sdb %.3f GB" % (ok, fallos, nb / 1e9))
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
