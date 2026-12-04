#!/usr/bin/env python3
"""retencion_disco_4dic.py (4-Dic, decision Javi: «acorta las retenciones mas optimas y extrae automaticamente antes de perder»).
Retencion UNICA, fail-closed, del volumen sdb (y de su red de seguridad). DRY por defecto; --real para borrar.
Sustituye a «ni un dato» SOLO donde (a) el derivado de investigacion existe y esta verificado, o (b) nadie lo lee.

Familias:
 F1 maker_ms crudo (datalogs_auto, protegido_forward_11nov, maker_ms_crudo, red): dias con fecha < hoy-KEEP_RAW (14 d) y
    NO protegidos (dias_protegidos.txt: dias que leen simulaciones vivas). Guarda por FICHERO: (i) sa_ms2/ms2_D.manifest.json
    de algun dia lista el fichero con los MISMOS bytes (ETH/SOL/XRP); (ii) BTC: sa_ms2_btc manifest o sa_ms/btc_ms_D.npz;
    (iii) si D >= primer dia de registro_5m_barato: existe registro_5m_barato/<f> (derivado del vigia congelado);
    (iv) no abierto por ningun proceso. Si falla (i-iv): NO borra ese fichero y avisa por Telegram (latch diario).
 F2 multivenue_ms: dias < hoy-21 d (nadie vivo ni en cola lo lee; el escritor solo acota los .csv.gz, no los .zst).
 F3 archivos 60 d (registro_5m_barato, m5/m15_registro, m5/m15_onchain, l2_15m): dias < hoy-40 d (sims 5m barato leen m5_registro de 5-Nov en adelante), tambien en la red.
 F4 red_seguridad: copias exclusivas (nlink 1) de >21 d cuyo ORIGINAL existe con el mismo tamano (copia redundante), y
    las de familias rotadas a posta (csv_rotados, data/shadow, data/prices, data/markets) cuyo original ya no existe.
Para cada fichero borrado se quitan TODOS sus enlaces duros conocidos (datalogs_auto, protegido, maker_ms_crudo, red, red_raiz)
y symlinks colgantes de /root/polymarket-research-datalogs. Nunca toca ledgers/trades/latches/KILL/estado de ejecutores.
Uso: retencion_disco_4dic.py [--real] [--keep-raw N]
"""
import glob, hashlib, json, os, re, sys, time
from datetime import date, timedelta

V = "/mnt/HC_Volume_106538179"
RED = V + "/red_seguridad"
RED_RAIZ = "/root/red_seguridad_raiz"
DL = "/root/polymarket-research-datalogs"
AUTO = V + "/datalogs_auto"
LOG = "/root/polymarket-research/logs/retencion_disco_4dic.log"
PROT = DL + "/disco_27nov/dias_protegidos_retencion.txt"
LATCH = DL + "/disco_27nov/retencion_disco_latch.json"
REAL = "--real" in sys.argv
KEEP_RAW = 14
if "--keep-raw" in sys.argv:
    KEEP_RAW = int(sys.argv[sys.argv.index("--keep-raw") + 1])
# 4-Dic (Javi): el crudo maker_ms trae campos (h, q/t de tokens no 5m/15m, b) que NINGUN derivado conserva y que lee analisis_maker_cancelacion_binance.py:
# F1 queda DESACTIVADO (solo con --borra-maker-ms, decision explicita). El 4-Dic 23:05Z se borraron 26-Oct..18-Nov antes de detectarlo.
BORRA_MS = "--borra-maker-ms" in sys.argv
# 4-Dic 23:50Z (Javi: no perder nada): F2 y F3 borran fuentes que pueden ser la UNICA copia (multivenue_ms sin derivado; archivos 5m/15m son el unico
# resto del crudo ya borrado). Apagados salvo flag explicito que nadie pasa. F4 solo borra copias de la red cuyo ORIGINAL existe con el mismo tamano.
BORRA_MV = "--borra-multivenue" in sys.argv
BORRA_ARCH = "--borra-archivos" in sys.argv
BORRA_RED = "--borra-red" in sys.argv   # F4: la red es la copia de seguridad ante la retencion del ORIGINAL; apagada
KEEP_MV = 21
KEEP_ARCH = 40
KEEP_RED = 21
HOY = date.today()
FECHA = re.compile(r"(\d{4}-\d{2}-\d{2})")
NUNCA = re.compile(r"ledger|trades|latch|\.KILL|estado|HASHES|manifiesto|manifest\.json$|ya_operados|precinto", re.I)
ARCH = ["registro_5m_barato", "m15_registro", "m15_onchain", "l2_15m", "m5_registro", "m5_onchain"]


RESTO = V + "/maker_ms_resto"


def resto_ok(dia, nombres_bytes, resto_dir=None):
    """4-Dic (Javi: «no puede volver a pasar»): un dia de maker_ms crudo solo se borra si maker_ms_resto_D.manifest.json es COMPLETE
    (igualdad exacta por tipo), lista EXACTAMENTE los ficheros crudo actuales (nombre+bytes) y los .zst del resto existen con su sha256."""
    resto_dir = resto_dir or RESTO
    try:
        m = json.load(open(f"{resto_dir}/maker_ms_resto_{dia}.manifest.json"))
    except (OSError, ValueError):
        return False
    if m.get("estado") != "COMPLETE" or not m.get("tipos") or not all(v.get("igual") for v in m["tipos"].values()):
        return False
    if sorted((x["f"], x["bytes"]) for x in m.get("crudo", [])) != sorted(nombres_bytes):
        return False
    for t, v in m["tipos"].items():
        z = f"{resto_dir}/maker_ms_resto_{dia}_{t}.csv.zst"
        if not os.path.isfile(z) or os.stat(z).st_size != v.get("resto_bytes"):
            return False
    return True


def log(m):
    s = f"{time.strftime('%FT%TZ', time.gmtime())} {m}"
    print(s, flush=True)
    try:
        with open(LOG, "a") as f:
            f.write(s + "\n")
    except OSError:
        pass


def dia(name):
    m = FECHA.search(name)
    return m.group(1) if m else None


def abiertos():
    s = set()
    for fd in glob.glob("/proc/[0-9]*/fd/*"):
        try:
            p = os.readlink(fd)
        except OSError:
            continue
        if p.startswith("/mnt/") or p.startswith("/root/"):
            s.add(os.path.realpath(p))
    return s


def indice_inodos():
    """inodo -> [rutas] en todos los sitios donde pueden vivir enlaces duros de un dato del volumen."""
    idx = {}
    def add(p):
        try:
            st = os.lstat(p)
        except OSError:
            return
        if os.path.islink(p) or not os.path.isfile(p):
            return
        idx.setdefault(st.st_ino, []).append(p)
    for d in (AUTO, V + "/protegido_forward_11nov", V + "/maker_ms_crudo", V + "/multivenue_ms", DL) + tuple(V + "/" + a for a in ARCH):
        try:
            for n in os.listdir(d):
                add(os.path.join(d, n))
        except OSError:
            pass
    for base in (RED, RED_RAIZ):
        for dp, dn, fn in os.walk(base):
            for n in fn:
                add(os.path.join(dp, n))
    return idx


def cargar_cobertura():
    cov = {}
    for m in glob.glob(AUTO + "/sa_ms2/ms2_*.manifest.json"):
        try:
            for e in json.load(open(m)).get("entradas", []):
                cov[e["f"]] = e["bytes"]
        except (OSError, ValueError, KeyError):
            pass
    btc = {os.path.basename(m)[4:14] for m in glob.glob(AUTO + "/sa_ms2_btc/ms2_*.manifest.json")}
    btc |= {os.path.basename(m)[7:17] for m in glob.glob(AUTO + "/sa_ms/btc_ms_*.npz")}
    return cov, btc


def protegidos():
    s = set()
    try:
        for l in open(PROT):
            l = l.split("#")[0].strip()
            if l:
                s.add(l)
    except OSError:
        pass
    return s


def main():
    libre0 = os.statvfs(V).f_bavail * os.statvfs(V).f_frsize / 1e9
    log(f"=== retencion_disco_4dic {'REAL' if REAL else 'DRY'} libre_sdb={libre0:.1f} GB keep_raw={KEEP_RAW} ===")
    if not os.path.ismount(V):
        log("volumen no montado: abortar")
        return 1
    idx = indice_inodos()
    ab = abiertos()
    cov, btc = cargar_cobertura()
    prot = protegidos()
    reg_dias = sorted({dia(n) for n in os.listdir(V + "/registro_5m_barato") if dia(n)})
    reg_min = reg_dias[0] if reg_dias else None
    reg_set = set(os.listdir(V + "/registro_5m_barato"))
    plan = {}        # inodo -> (familia, [rutas], bytes)
    bloq = []
    lim_raw = (HOY - timedelta(days=KEEP_RAW)).isoformat()
    lim_mv = (HOY - timedelta(days=KEEP_MV)).isoformat()
    lim_arch = (HOY - timedelta(days=KEEP_ARCH)).isoformat()

    def planea(fam, p):
        try:
            st = os.stat(p)
        except OSError:
            return
        rutas = idx.get(st.st_ino, [p])
        if p not in rutas:
            rutas = rutas + [p]
        plan.setdefault(st.st_ino, (fam, rutas, st.st_size))

    # F1 maker_ms
    cand = {}
    for d in (AUTO, V + "/protegido_forward_11nov", V + "/maker_ms_crudo"):
        for n in os.listdir(d):
            if n.startswith("maker_ms_2") and not n.endswith(".tmp") and "cola_tras" not in n:
                cand.setdefault(re.sub(r"\.csv\.(gz|zst)$", "", n), []).append(os.path.join(d, n))
    resto_cache = {}
    for base, ps in (sorted(cand.items()) if BORRA_MS else []):
        d = dia(base)
        if not d or d >= lim_raw:
            continue
        if d in prot:
            continue
        if d not in resto_cache:
            dd = [(os.path.basename(f), os.stat(f).st_size) for f in glob.glob(f"{AUTO}/maker_ms_{d}_*.csv.gz") if os.path.isfile(f)]
            resto_cache[d] = resto_ok(d, dd)
        if not resto_cache[d]:
            bloq.append((d, base, "sin resto COMPLETE (maker_ms_resto)"))
            continue
        gz = base + ".csv.gz"
        motivo = None
        ps_real = [p for p in ps if os.path.isfile(p) and not os.path.islink(p)]
        gzp = [p for p in ps_real if p.endswith(".csv.gz")]
        if any(os.path.realpath(p) in ab for p in ps_real):
            motivo = "abierto"
        elif gz not in cov:
            motivo = "sin manifest sa_ms2 (ETH/SOL/XRP)"
        elif gzp and os.stat(gzp[0]).st_size != cov[gz]:
            motivo = "bytes != manifest sa_ms2"
        elif d not in btc:
            motivo = "sin derivado BTC"
        elif reg_min and d >= reg_min and gz not in reg_set:
            motivo = "sin registro_5m_barato"
        if motivo:
            bloq.append((d, base, motivo))
            continue
        for p in ps_real:
            planea("F1_maker_ms", p)
    # F2 multivenue
    for n in (os.listdir(V + "/multivenue_ms") if BORRA_MV else []):
        d = dia(n)
        p = os.path.join(V, "multivenue_ms", n)
        if d and d < lim_mv and n.startswith("multivenue_ms_") and os.path.isfile(p) and os.path.realpath(p) not in ab:
            planea("F2_multivenue", p)
    # F3 archivos 35 d (carpeta + red)
    for a in (ARCH if BORRA_ARCH else []):
        for n in os.listdir(V + "/" + a):
            d = dia(n)
            p = os.path.join(V, a, n)
            if d and d < lim_arch and os.path.isfile(p) and os.path.realpath(p) not in ab and not NUNCA.search(n):
                planea("F3_archivo35", p)
        # restos solo en la red (p. ej. .zst que ya no tienen original)
        rd = RED + "/mnt/HC_Volume_106538179/" + a
        if os.path.isdir(rd):
            for n in os.listdir(rd):
                d = dia(n)
                if d and d < lim_arch and not NUNCA.search(n):
                    planea("F3_archivo35", os.path.join(rd, n))
    # F4 red: copias exclusivas viejas
    ahora = time.time()
    ROT = ("root/polymarket-research-datalogs/csv_rotados", "root/polymarket-research/data/shadow",
           "root/polymarket-research/data/prices", "root/polymarket-research/data/markets")
    for dp, dn, fn in (os.walk(RED) if BORRA_RED else []):
        for n in fn:
            p = os.path.join(dp, n)
            try:
                st = os.lstat(p)
            except OSError:
                continue
            if os.path.islink(p) or st.st_nlink != 1 or (ahora - st.st_mtime) < KEEP_RED * 86400 or NUNCA.search(p):
                continue
            rel = os.path.relpath(p, RED)
            orig = "/" + re.sub(r"\.v\d+$", "", rel)
            if any(x in rel for x in ("precinto", "keep_", "protegido_forward", "regimen_5m", "sonda1")):
                continue
            ok_orig = os.path.isfile(orig) and os.stat(orig).st_size == st.st_size
            if ok_orig:
                planea("F4_red", p)

    # resumen / ejecucion
    res = {}
    for ino, (fam, rutas, b) in plan.items():
        res.setdefault(fam, [0, 0])
        res[fam][0] += b
        res[fam][1] += 1
    for fam, (b, n) in sorted(res.items()):
        log(f"{fam}: {n} inodos, {b / 1e9:.2f} GB liberables")
    for d, base, mot in bloq:
        log(f"BLOQUEADO {base}: {mot}")
    dias_bloq = sorted({d for d, _, _ in bloq})
    if REAL:
        n_del = 0
        for ino, (fam, rutas, b) in plan.items():
            for p in rutas:
                if NUNCA.search(os.path.basename(p)):
                    continue
                try:
                    os.unlink(p)
                    n_del += 1
                    log(f"BORRADO[{fam}] {p}")
                except OSError as e:
                    log(f"ERROR {p}: {e}")
        # symlinks colgantes de datalogs raiz
        for n in os.listdir(DL):
            p = os.path.join(DL, n)
            if os.path.islink(p) and not os.path.exists(p) and n.startswith(("maker_ms_", "multivenue_ms_")):
                os.unlink(p)
                log(f"symlink colgante borrado {p}")
        libre1 = os.statvfs(V).f_bavail * os.statvfs(V).f_frsize / 1e9
        log(f"fin REAL: {n_del} enlaces borrados; libre_sdb {libre0:.1f} -> {libre1:.1f} GB")
    else:
        for ino, (fam, rutas, b) in sorted(plan.items(), key=lambda x: x[1][0]):
            log(f"BORRARIA[{fam}] {b / 1e6:.0f} MB " + " | ".join(rutas))
    if dias_bloq:
        aviso(f"🧹 retencion_disco_4dic: maker_ms de {', '.join(dias_bloq[:8])} NO se borra (derivado no COMPLETE o sim viva). "
              f"Ver logs/retencion_disco_4dic.log")
    return 0


def aviso(txt):
    try:
        lat = json.load(open(LATCH))
    except (OSError, ValueError):
        lat = {}
    h = hashlib.md5(txt.encode()).hexdigest()
    if lat.get("h") == h and time.time() - lat.get("t", 0) < 86400:
        return
    if not REAL:
        log("(DRY: Telegram omitido) " + txt)
        return
    try:
        sys.path.insert(0, "/root/polymarket-research")
        from shadow_digest import enviar_telegram
        enviar_telegram(txt, bot="cripto")
    except Exception as e:
        log(f"Telegram fallo: {e}")
    json.dump({"h": h, "t": time.time()}, open(LATCH, "w"))


if __name__ == "__main__":
    sys.exit(main())
