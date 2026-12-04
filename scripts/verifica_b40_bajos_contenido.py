#!/usr/bin/env python3
"""verifica_b40_bajos_contenido.py [DIA ...] (4-Dic, disco: ¿libro5_b40 y libro5_bajos ya estan contenidos en libro5_ms?)
SOLO LEE. No borra nada. Escribe un informe JSONL por dia en datalogs/disco_2dic/verif_b40_bajos_4dic.jsonl.
  b40 (pmax 0,40): regenera el extracto desde las fuentes de keep_libro5_ms_prot_permanente (.zst; mismo AWK y misma lectura
       tolerante que l2_extraer_dia.py) y compara sha256 del texto contra `zstd/gzip -dc` del b40 guardado.
  bajos (pmax 0,20): el filtro es monotono (bajos = filtro 0,20 aplicado al b40 del mismo dia, sin cabecera), asi que se compara
       contra el b40 refiltrado; si difiere se anota el primer numero de linea distinto (sospecha: linea parcial de un gz truncado).
Veredicto por dia: IGUAL / DISTINTO / SIN_FUENTE / ERROR. Solo un IGUAL permite proponer soltar el fichero de la red.
v2 (4-Dic, /code-review): FAIL-CLOSED. IGUAL exige rc==0 de toda descompresion/awk, bytes>0 y lineas leidas >0 (dos lecturas
fallidas/vacias dan el mismo sha vacio y NO son IGUAL); guarda la huella (ruta, ino, size, mtime) de cada fuente keep para que
soltar/retencion comprueben que siguen intactas antes de quitar nada. Registros sin "verif_v": 2 no valen para soltar/borrar."""
import glob, hashlib, json, os, re, subprocess, sys, tempfile, threading, time
sys.path.insert(0, "/root/polymarket-research")
sys.path.insert(0, "/root/polymarket-research/experimentos/5m_barato/l2_b5m")
import libro5_fuentes, l2_gzcat
from l2_extraer_dia import AWK

V = "/mnt/HC_Volume_106538179"
KEEP = f"{V}/keep_libro5_ms_prot_permanente"
OUT = "/root/polymarket-research-datalogs/disco_2dic/verif_b40_bajos_4dic.jsonl"
AWK_BAJOS = r'''
$1=="T" || $1=="G" {print; next}
$1=="d" { if ($4=="B" && $5+0 <= pmax) print; next }
$1=="B" { n=split($4,a,";"); s=""; for(i=1;i<=n;i++){ split(a[i],kv,":"); if (kv[1]+0<=pmax) s=(s==""?a[i]:s";"a[i]) }
          print $1,$2,$3,s,"","",$7,$8; next }'''


def cat(path):
    return ["zstd", "-dcq", "--long=27", path] if path.endswith(".zst") else ["gzip", "-dc", path]


def sha_proc(cmd, stdin=None):
    p = subprocess.Popen(cmd, stdin=stdin, stdout=subprocess.PIPE)
    h = hashlib.sha256(); n = 0
    for b in iter(lambda: p.stdout.read(1 << 20), b""):
        h.update(b); n += len(b)
    p.wait()
    return h.hexdigest(), n, p.returncode


def huella(path):
    st = os.stat(path)
    return {"ruta": path, "ino": st.st_ino, "size": st.st_size, "mtime": st.st_mtime}


def fuentes_keep(dia):
    return libro5_fuentes.ficheros_dia(dia, orig="/nonexistent_fuerza_keep", keep=KEEP)


def keep_intactas(j):
    """Guarda compartida (soltar_b40_bajos_red / retencion_libro5_b40): las fuentes keep del dia son EXACTAMENTE las de la
    verificacion (mismo conjunto de rutas, con ino/size/mtime iguales). Sin huellas, fuente nueva o cambiada -> False."""
    fs = j.get("keep_fuentes") or []
    if not fs or not j.get("dia"):
        return False
    try:
        if sorted(fuentes_keep(j["dia"])) != sorted(d["ruta"] for d in fs):
            return False
        for d in fs:
            st = os.stat(d["ruta"])
            if (st.st_ino, st.st_size, st.st_mtime) != (d.get("ino"), d.get("size"), d.get("mtime")):
                return False
    except (OSError, KeyError, TypeError):
        return False
    return True


def abierto(p):
    """Fail-closed: abierto salvo que fuser diga limpiamente que no (rc 1 sin nada en stderr)."""
    try:
        r = subprocess.run(["fuser", p], capture_output=True, text=True)
    except OSError:
        return True
    return not (r.returncode == 1 and not r.stderr.strip())


def b40_desde_keep(dia):
    fuentes = fuentes_keep(dia)
    if not fuentes:
        return None, 0, [], False
    h = hashlib.sha256(); n = 0; st_all = []; ok = True
    for f in fuentes:
        with tempfile.NamedTemporaryFile("r", suffix=".cnt") as cn:
            aw = subprocess.Popen(["awk", "-F,", "-v", "pmax=0.40", "-v", "OFS=,", "-v", f"cnt={cn.name}", AWK],
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE)
            def lector():
                nonlocal n
                for b in iter(lambda: aw.stdout.read(1 << 20), b""):
                    h.update(b); n += len(b)
            t = threading.Thread(target=lector); t.start()
            try:
                st = l2_gzcat.leer_tolerante(f, aw.stdin)
            except BrokenPipeError:          # awk murio (p.ej. ulimit): fuente con error -> ERROR, sigue con el resto
                st = {"fichero": os.path.basename(f), "error": "tuberia rota"}
            try:
                aw.stdin.close()
            except BrokenPipeError:
                pass
            t.join(); aw.wait()
            d = {k: st.get(k) for k in ("fichero", "truncado", "corrupto", "lineas_ok", "error")}
            d.update(huella(f)); d["awk_rc"] = aw.returncode; st_all.append(d)
            # fuentes keep = .zst permanentes: cualquier error/truncado/corrupto o awk rc!=0 -> ERROR (no se prueba nada)
            ok = ok and aw.returncode == 0 and not (st.get("error") or st.get("truncado") or st.get("corrupto"))
    ok = ok and n > 0 and sum(d.get("lineas_ok") or 0 for d in st_all) > 0
    return h.hexdigest(), n, st_all, ok


def guardado(fam, dia):
    """Copia guardada del dia: la del directorio de trabajo; si la retencion ya la quito de alli, la que solo vive en la red."""
    for base in (f"{V}/{fam}", f"{V}/red_seguridad{V}/{fam}"):
        c = sorted(glob.glob(f"{base}/{fam}_{dia}.csv.zst") + glob.glob(f"{base}/{fam}_{dia}.csv.gz"))
        if c:
            return c[0]
    return None


def main():
    dias = sys.argv[1:] or sorted({m.group(0) for p in glob.glob(f"{V}/libro5_b40/*.csv.*") + glob.glob(f"{V}/libro5_bajos/*.csv.*")
                                   + glob.glob(f"{V}/red_seguridad{V}/libro5_b40/*.csv.*") + glob.glob(f"{V}/red_seguridad{V}/libro5_bajos/*.csv.*")
                                   for m in [re.search(r"\d{4}-\d{2}-\d{2}", os.path.basename(p))] if m})
    for dia in dias:
        t0 = time.time(); r = {"dia": dia, "ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
        g40 = guardado("libro5_b40", dia)
        if g40:
            r["b40"] = g40; st40 = os.stat(g40); r["b40_ino"], r["b40_size"], r["b40_mtime"] = st40.st_ino, st40.st_size, st40.st_mtime
            hs, ns, rcs = sha_proc(cat(g40))
            hk, nk, st, okk = b40_desde_keep(dia)
            r["b40_sha_guardado"], r["b40_bytes_guardado"], r["b40_rc_guardado"] = hs, ns, rcs
            r["b40_sha_keep"], r["b40_bytes_keep"], r["fuentes_keep"], r["keep_fuentes"] = hk, nk, len(st), st
            if hk is None:
                r["b40_veredicto"] = "SIN_FUENTE"
            elif rcs != 0 or ns == 0 or not okk:
                r["b40_veredicto"] = "ERROR"
            else:
                r["b40_veredicto"] = "IGUAL" if hk == hs and nk == ns else "DISTINTO"
        gb = guardado("libro5_bajos", dia)
        if gb and g40:
            r["bajos"] = gb; stb = os.stat(gb); r["bajos_ino"], r["bajos_size"], r["bajos_mtime"] = stb.st_ino, stb.st_size, stb.st_mtime
            hb, nb, rcb = sha_proc(cat(gb))
            c40 = subprocess.Popen(cat(g40), stdout=subprocess.PIPE)
            hr, nr, rca = sha_proc(["awk", "-F,", "-v", "pmax=0.20", "-v", "OFS=,", AWK_BAJOS], stdin=c40.stdout)
            c40.stdout.close(); c40.wait()
            r["bajos_sha"], r["bajos_bytes"], r["bajos_desde_b40_sha"], r["bajos_desde_b40_bytes"] = hb, nb, hr, nr
            r["bajos_rc"] = [rcb, c40.returncode, rca]
            if rcb != 0 or c40.returncode != 0 or rca != 0 or nb == 0:
                r["bajos_veredicto"] = "ERROR"
            else:
                r["bajos_veredicto"] = "IGUAL" if hb == hr and nb == nr else "DISTINTO"
            if r["bajos_veredicto"] == "DISTINTO":
                awk_cmd = f"{' '.join(map(repr, cat(g40)))} | awk -F, -v pmax=0.20 -v OFS=, {AWK_BAJOS!r}"
                r["bajos_primera_dif"] = subprocess.run(
                    ["bash", "-c", f"cmp <({' '.join(map(repr, cat(gb)))}) <({awk_cmd}) 2>&1 | head -1"],
                    capture_output=True, text=True).stdout.strip()
        elif gb:
            r["bajos"] = gb; r["bajos_veredicto"] = "SIN_B40"
        r["verif_v"] = 2
        r["seg"] = round(time.time() - t0, 1)
        with open(OUT, "a") as fh:
            fh.write(json.dumps(r) + "\n")
        print(json.dumps({k: r.get(k) for k in ("dia", "b40_veredicto", "bajos_veredicto", "seg")}), flush=True)


if __name__ == "__main__":
    main()
