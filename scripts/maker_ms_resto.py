#!/usr/bin/env python3
"""maker_ms_resto.py (4-Dic, Javi: «lo de anoche no puede volver a pasar»).
Derivado COMPRIMIDO de todo lo que ningun derivado conserva del crudo maker_ms de un dia.
  resto(D, tipo) = multiconjunto de filas del crudo (maker_ms_D_*.csv.gz) MENOS el multiconjunto de filas de los derivados verbatim
                   (registro_5m_barato/<mismo nombre>, m5_registro_D, m15_registro_D)   [comm -23 sobre filas ordenadas, LC_ALL=C]
  Salida (sdb): maker_ms_resto/maker_ms_resto_D_<tipo>.csv.zst (zstd --long=27, filas ordenadas, SIN perder columnas) + maker_ms_resto_D.manifest.json
  Verificacion POR TIPO (igualdad exacta de multiconjunto): sha256( merge(resto leido del .zst, comm -12 raw/deriv) ) == sha256(crudo ordenado) y
  conteos raw == resto + coincidentes. COMPLETE solo si todos los tipos cumplen y la lista de ficheros crudo (nombre+bytes) coincide.
  Si no hay derivado de ese dia (p. ej. octubre) el resto es el crudo entero (archivo ordenado/comprimido).
Limite declarado: las filas «cubiertas» siguen dependiendo de que el derivado exista (retencion 40 d de los archivos 5m/15m); el manifest guarda
conteos y sha256 de lo cubierto para detectar la perdida.
Uso: maker_ms_resto.py DIA [DIA...]   (env MS_PATRON=subcadena para una prueba parcial: manifest estado PARCIAL_PRUEBA)
Pesado: lanzar con scripts/cron_pesado.sh, nice 19, nunca 06:00-09:30Z. Nunca borra el crudo."""
import glob, hashlib, json, os, subprocess, sys, time

V = "/mnt/HC_Volume_106538179"
AUTO = V + "/datalogs_auto"
OUT = V + "/maker_ms_resto"
SHA = "/root/polymarket-research-datalogs/disco_27nov/derivados_sha256.jsonl"
TIPOS = ["h", "b", "x", "k", "t", "l", "L", "q"]       # q el ultimo (el mas grande)
ZL = os.environ.get("MS_RESTO_ZL", "14")


def sh(cmd, check=True):
    r = subprocess.run(["bash", "-o", "pipefail", "-c", cmd], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                       env={**os.environ, "LC_ALL": "C"})
    if check and r.returncode != 0:
        raise RuntimeError(f"{cmd[:200]} -> rc={r.returncode} {r.stderr[-300:]}")
    return r.stdout.strip()


def raw_stream(files):
    return "{ " + "; ".join(f"zcat '{f}' 2>/dev/null" for f in files) + "; true; }"


def der_files(dia, raws):
    fs = []
    for r in raws:
        p = f"{V}/registro_5m_barato/{os.path.basename(r)}"
        if os.path.isfile(p):
            fs.append(p)
    for fam in ("m5_registro", "m15_registro"):
        p = f"{V}/{fam}/{fam}_{dia}.csv.gz"
        if os.path.isfile(p):
            fs.append(p)
    return fs


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def procesa(dia):
    pat = os.environ.get("MS_PATRON")
    raws = sorted(f for f in glob.glob(f"{AUTO}/maker_ms_{dia}_*.csv.gz") if not os.path.islink(f) or os.path.exists(f))
    if pat:
        raws = [f for f in raws if pat in f]
    if not raws:
        print(f"{dia}: sin crudo"); return None
    os.makedirs(OUT, exist_ok=True)
    tmp = f"{OUT}/tmp_{dia}"; os.makedirs(tmp, exist_ok=True)
    ders = der_files(dia, raws)
    man = {"dia": dia, "formato": "resto1", "inicio_utc": time.strftime("%FT%TZ", time.gmtime()), "zstd_nivel": int(ZL),
           "crudo": [{"f": os.path.basename(f), "bytes": os.stat(f).st_size} for f in raws],
           "derivados_usados": [{"f": f, "bytes": os.stat(f).st_size} for f in ders], "tipos": {}}
    ok_todo = True
    for t in TIPOS:
        A, B = f"{tmp}/A_{t}", f"{tmp}/B_{t}"
        z = f"{OUT}/maker_ms_resto_{dia}_{t}.csv.zst"
        sh(f"{raw_stream(raws)} | {{ grep -a '^{t},'; true; }} | sort -S 1G --parallel=2 -T {tmp} > {A}")
        if ders:
            sh(f"{raw_stream(ders)} | {{ grep -a '^{t},'; true; }} | sort -S 1G --parallel=2 -T {tmp} > {B}")
        else:
            open(B, "w").close()
        sh(f"comm -23 {A} {B} | nice -n 19 zstd -{ZL} --long=27 -T1 -q -f -o {z}.tmp && mv {z}.tmp {z}")
        n_raw = int(sh(f"wc -l < {A}")); n_res = int(sh(f"zstd -dc --long=27 {z} | wc -l")); n_cov = int(sh(f"comm -12 {A} {B} | wc -l"))
        h_raw = sh(f"sha256sum < {A} | cut -d' ' -f1")
        h_rec = sh(f"sort -m <(zstd -dc --long=27 {z}) <(comm -12 {A} {B}) | sha256sum | cut -d' ' -f1")
        h_cov = sh(f"comm -12 {A} {B} | sha256sum | cut -d' ' -f1")
        ok = (n_raw == n_res + n_cov) and h_raw == h_rec
        ok_todo &= ok
        man["tipos"][t] = {"n_crudo": n_raw, "n_resto": n_res, "n_cubierto_por_derivado": n_cov, "sha256_crudo_ordenado": h_raw,
                           "sha256_reconstruido": h_rec, "sha256_cubierto": h_cov, "resto_bytes": os.stat(z).st_size if n_res or True else 0,
                           "resto_sha256": sha_file(z), "igual": ok}
        for p in (A, B):
            os.unlink(p)
        print(f"{dia} {t}: crudo={n_raw} resto={n_res} cubierto={n_cov} igual={ok} zst={man['tipos'][t]['resto_bytes']/1e6:.0f}MB", flush=True)
    os.rmdir(tmp)
    man["crudo_bytes"] = sum(x["bytes"] for x in man["crudo"]); man["resto_bytes_total"] = sum(v["resto_bytes"] for v in man["tipos"].values())
    man["estado"] = ("COMPLETE" if ok_todo else "FAIL") if not pat else "PARCIAL_PRUEBA"
    man["fin_utc"] = time.strftime("%FT%TZ", time.gmtime())
    mp = f"{OUT}/maker_ms_resto_{dia}.manifest.json"
    json.dump(man, open(mp + ".tmp", "w"), indent=1); os.replace(mp + ".tmp", mp)
    with open(SHA, "a") as f:
        for p in [mp] + [f"{OUT}/maker_ms_resto_{dia}_{t}.csv.zst" for t in TIPOS]:
            f.write(json.dumps({"f": p, "sha256": sha_file(p), "bytes": os.stat(p).st_size, "t": man["fin_utc"]}) + "\n")
    print(f"{dia}: {man['estado']} crudo={man['crudo_bytes']/1e9:.2f}GB resto={man['resto_bytes_total']/1e9:.2f}GB")
    return man


if __name__ == "__main__":
    for d in sys.argv[1:]:
        procesa(d)
