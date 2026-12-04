#!/usr/bin/env python3
"""red_seguridad_datos.py (3-Dic, Javi: «no podemos perder ni un dato, de la forma mas inteligente y optima»).

Red de seguridad CENTRAL contra TODA retencion (comprimir_data_historica.sh, libro5_gz_retencion_v2.sh, escritores con su
propio unlink, huerfanos de mover_datalogs_a_sdb...). En vez de tocar ~30 escritores: cada hora, cada fichero INMUTABLE
(.gz .zst .xz .bz2 .npz .parquet, mtime >30 min, nunca symlinks) queda referenciado desde RED/<ruta original>:
  1) volumen: ENLACE DURO (0 bytes mientras exista el original; si una retencion lo borra, el dato sigue en la red);
  2) raiz (otro FS): si en el volumen ya hay un fichero IDENTICO (mismo tamano + cmp byte a byte: proteger_forward, keep_*,
     archivo_gz_raiz...), enlace duro a ese (0 bytes); si no, COPIA verificada (cp -p + cmp), solo si el volumen queda
     con >= PISO_COPIA GB libres (14 GB: por encima de la pausa de libro5 a 10 GB y del suelo de B1 a 12 GB); lo que no cabe
     queda pendiente para la siguiente hora y se avisa.
Nunca borra nada fuera de RED, y dentro de RED solo sus propios .tmp. Medida: bytes que solo viven en la red (nlink==1)
= lo que las retenciones habrian borrado -> RED/_estado.json + log. Uso: red_seguridad_datos.py [--dry-run]
"""
import filecmp, json, os, re, shutil, subprocess, sys, time

V = "/mnt/HC_Volume_106538179"
RED = V + "/red_seguridad"
RED_RAIZ = "/root/red_seguridad_raiz"   # 3-Dic: enlace duro en la raiz mientras no haya sitio para copiarlo al volumen (0 bytes)
RAICES = ["/root/polymarket-research-datalogs", "/root/polymarket-research/data"]
EXT = (".gz", ".zst", ".xz", ".bz2", ".npz", ".parquet")
PISO_COPIA = float(os.environ.get("RED_PISO_COPIA_GB", "14")) * 1e9
EXCL = (RED, V + "/git-", V + "/lost+found")
EDAD = 1800
DRY = "--dry-run" in sys.argv


# 4-Dic (OK Javi): inodos SOLTADOS a proposito porque su contenido esta verificado bit a bit en otro sitio que la red ya protege
# (libro5_b40/libro5_bajos = extractos de libro5_ms, ver soltar_b40_bajos_red.py). Sin esto la red los re-enlazaria cada hora y
# su retencion nunca liberaria. Clave (ruta original, inodo): si el fichero se reescribe (inodo nuevo) vuelve a protegerse.
SOLTADOS_MAN = "/root/polymarket-research-datalogs/disco_2dic/soltar_b40_bajos_red_manifest.jsonl"


def soltados():
    out = set()
    try:
        for l in open(SOLTADOS_MAN):
            j = json.loads(l)
            if j.get("real"):
                # enlace de version `.v<mtime>` (original reescrito): la clave es la ruta ORIGINAL sin ese sufijo
                out.add((re.sub(r"\.v\d+$", "", j["ruta_red"][len(RED):]), int(j["ino"])))
    except (OSError, ValueError, KeyError):
        pass
    return out


def candidatos(raiz, mismo_fs):
    ahora = time.time()
    for dp, dns, fns in os.walk(raiz):
        dns[:] = [d for d in dns if not os.path.join(dp, d).startswith(EXCL) and not os.path.islink(os.path.join(dp, d))]
        for n in fns:
            if not n.endswith(EXT):
                continue
            p = os.path.join(dp, n)
            try:
                st = os.lstat(p)
            except OSError:
                continue
            if not os.path.isfile(p) or os.path.islink(p) or ahora - st.st_mtime < EDAD:
                continue
            if mismo_fs is not None and st.st_dev != mismo_fs:
                continue
            yield p, st


def main():
    if not os.path.ismount(V):
        print("volumen no montado"); return 1
    dev = os.stat(V).st_dev
    nl = nd = nc = pend = err = bc = nr = 0
    por_tam = {}
    sol = soltados()
    for p, st in candidatos(V, dev):
        por_tam.setdefault(st.st_size, []).append(p)
        if (p, st.st_ino) in sol:
            continue
        d = RED + p
        if os.path.lexists(d):
            try:
                if os.lstat(d).st_ino == st.st_ino:
                    continue
            except OSError:
                continue
            # el original se REESCRIBIO (inodo nuevo): la version vieja ya solo vive en la red; se protege tambien la nueva
            d = f"{d}.v{int(st.st_mtime)}"
            if os.path.lexists(d):
                continue
        if not DRY:
            os.makedirs(os.path.dirname(d), exist_ok=True)
            try:
                os.link(p, d); nl += 1
            except OSError as e:
                err += 1; print(f"ERROR enlace {p}: {e}")
        else:
            nl += 1
    for raiz in RAICES + [RED_RAIZ]:
        if not os.path.isdir(raiz):
            continue
        for p, st in sorted(candidatos(raiz, None), key=lambda x: x[1].st_mtime):   # mas viejos primero: los mas cerca de una retencion
            if st.st_dev == dev:
                continue
            orig = p[len(RED_RAIZ):] if raiz == RED_RAIZ else p
            if raiz == RED_RAIZ and st.st_nlink > 1:
                continue          # el original sigue vivo: se trata desde su ruta original
            d = RED + orig; dr = RED_RAIZ + orig
            if orig.endswith(".gz") and os.path.lexists(d[:-3] + ".zst"):
                continue          # ya protegido y compactado a .zst por compactador_sin_perdida (sha256 verificado en su libro)
            if os.path.lexists(d):
                if os.stat(d).st_size == st.st_size:
                    if not DRY and os.path.lexists(dr) and filecmp.cmp(d, dr, shallow=False):
                        os.unlink(dr)   # ya hay copia verificada en el volumen: se libera el provisional de la raiz
                    continue
                d = f"{d}.v{int(st.st_mtime)}"
                if os.path.lexists(d):
                    continue
            gemelo = next((q for q in por_tam.get(st.st_size, []) if filecmp.cmp(p, q, shallow=False)), None)
            if DRY:
                nd += gemelo is not None; nc += gemelo is None; bc += 0 if gemelo else st.st_size; continue
            os.makedirs(os.path.dirname(d), exist_ok=True)
            if gemelo:
                try:
                    os.link(gemelo, d); nd += 1
                    if os.path.lexists(dr) and filecmp.cmp(gemelo, dr, shallow=False):
                        os.unlink(dr)
                except OSError as e:
                    err += 1; print(f"ERROR enlace gemelo {p}: {e}")
                continue
            if shutil.disk_usage(V).free - st.st_size < PISO_COPIA:
                # sin sitio en el volumen: enlace duro en la raiz (mismo FS, 0 bytes); una retencion ya no destruye el dato
                if raiz != RED_RAIZ and not os.path.lexists(dr):
                    try:
                        os.makedirs(os.path.dirname(dr), exist_ok=True); os.link(p, dr); nr += 1
                    except OSError as e:
                        pend += 1; print(f"ERROR enlace raiz {p}: {e}")
                continue
            tmp = d + ".tmp"
            try:
                shutil.copy2(p, tmp)
                if not filecmp.cmp(p, tmp, shallow=False):
                    raise OSError("cmp distinto")
                os.replace(tmp, d); nc += 1; bc += st.st_size
                if os.path.lexists(dr) and os.stat(dr).st_ino == st.st_ino:
                    os.unlink(dr)   # ya hay copia verificada en el volumen (si p era el provisional, era el ultimo enlace: el dato vive en d)
            except OSError as e:
                err += 1; print(f"ERROR copia {p}: {e}")
                try: os.unlink(tmp)
                except OSError: pass
    resc = 0
    for dp, _, fns in os.walk(RED):
        for n in fns:
            try:
                st = os.lstat(os.path.join(dp, n))
            except OSError:
                continue
            if st.st_nlink == 1:
                resc += st.st_size
    est = {"ts": time.strftime("%FT%TZ", time.gmtime()), "enlaces_volumen": nl, "enlaces_gemelo_raiz": nd, "copias_raiz": nc, "copias_raiz_gb": round(bc / 1e9, 2),
           "enlaces_raiz_provisionales": nr, "pendientes_sin_espacio": pend, "errores": err, "rescatados_gb": round(resc / 1e9, 2),
           "libre_sdb_gb": round(shutil.disk_usage(V).free / 1e9, 1), "dry_run": DRY}
    if not DRY:
        os.makedirs(RED, exist_ok=True)
        with open(RED + "/_estado.json.tmp", "w") as f:
            json.dump(est, f)
        os.replace(RED + "/_estado.json.tmp", RED + "/_estado.json")
    print(json.dumps(est))
    if pend or err:
        ult = RED + "/_aviso_ts"
        try:
            t = float(open(ult).read())
        except (OSError, ValueError):
            t = 0
        if not DRY and time.time() - t > 6 * 3600:
            try:
                sys.path.insert(0, "/root/polymarket-research")
                from shadow_digest import enviar_telegram
                enviar_telegram(f"🛟 red_seguridad_datos: {pend} ficheros de la raíz SIN copia de respaldo por falta de espacio "
                                f"(piso {PISO_COPIA/1e9:.0f} GB; sdb {est['libre_sdb_gb']} GB libres), errores={err}. Riesgo de perderlos "
                                f"si una retención los borra antes de que haya sitio.", bot="cripto")
                open(ult, "w").write(str(time.time()))
            except Exception as e:
                print(f"telegram fallo: {e}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
