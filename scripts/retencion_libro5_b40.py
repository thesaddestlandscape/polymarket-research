#!/usr/bin/env python3
"""retencion_libro5_b40.py [--real] [--pendientes] (4-Dic, Javi delega N en la autoridad de datos)

Retencion FAIL-CLOSED de /mnt/HC_Volume_106538179/libro5_b40 (extracto diario pmax 0,40 de libro5_ms, cron 00:50).
Conserva los ultimos N_DIAS dias (por fecha del nombre, respecto a hoy UTC). Un dia mas viejo SOLO se borra si TODO se cumple:
  1. no esta en DIAS_PROTEGIDOS (fichero obligatorio; si falta o no se lee -> no se borra nada);
  2. ultima verificacion del dia en verif_b40_bajos_4dic.jsonl con verif_v>=2 y b40_veredicto == IGUAL (regenerado bit a bit
     desde keep_libro5_ms_prot_permanente == guardado);
  3. el fichero sigue siendo el verificado (ino, size, mtime) y las fuentes keep de la verificacion siguen intactas;
  4. nlink == 1 (su enlace de red_seguridad ya se solto con soltar_b40_bajos_red.py: si no, borrar no libera y se espera);
  5. fichero regular, no abierto (fuser).
Antes de cada unlink: registro en MANIFIESTO (JSONL, fsync) con sha256 del fichero comprimido, sha256/bytes del contenido
(de la verificacion), huellas keep y la orden de regeneracion. El .stats.json del dia se conserva (procedencia).
--pendientes: imprime (uno por linea) los dias que ya tocaria borrar pero no tienen verificacion v2 valida -> el .sh se los
pasa a verifica_b40_bajos_contenido.py. Por defecto DRY-RUN.

Regenerar un dia borrado (contenido identico; el .gz no sera identico byte a byte, el texto si):
  D=/mnt/HC_Volume_106538179/regen_b40_tmp; mkdir -p $D; rm -f $D/libro5_b40_DIA.csv.gz   # en disco, no /tmp (tmpfs)
  nice -n 19 ionice -c3 experimentos/5m_barato/l2_b5m/extraer_l2_b5m.sh DIA /nonexistent_fuerza_keep $D
  gzip -dc $D/libro5_b40_DIA.csv.gz | sha256sum   # == sha256_contenido del manifiesto -> mv a libro5_b40/
"""
import datetime as dt, hashlib, json, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # python -I no pone el directorio del script en sys.path
from verifica_b40_bajos_contenido import keep_intactas, abierto   # guardas compartidas con soltar_b40_bajos_red.py

V = "/mnt/HC_Volume_106538179"
DIR = f"{V}/libro5_b40"
N_DIAS = int(os.environ.get("B40_N_DIAS", "7"))
BASE = "/root/polymarket-research-datalogs/retencion_b40"
DIAS_PROTEGIDOS = f"{BASE}/dias_protegidos.txt"
MANIFIESTO = f"{BASE}/borrados_manifest.jsonl"
VERIF = "/root/polymarket-research-datalogs/disco_2dic/verif_b40_bajos_4dic.jsonl"
REGEN = ("D=/mnt/HC_Volume_106538179/regen_b40_tmp; mkdir -p $D; rm -f $D/libro5_b40_{dia}.csv.gz; nice -n 19 ionice -c3 "
         "/root/polymarket-research/experimentos/5m_barato/l2_b5m/extraer_l2_b5m.sh {dia} /nonexistent_fuerza_keep $D && "
         "gzip -dc $D/libro5_b40_{dia}.csv.gz | sha256sum")
REAL = "--real" in sys.argv
RX = re.compile(r"^libro5_b40_(\d{4}-\d{2}-\d{2})\.csv\.(gz|zst)$")


def protegidos():
    """Dias protegidos (YYYY-MM-DD por linea, # comentarios). None = fichero ausente/ilegible -> fail-closed."""
    try:
        out = set()
        for l in open(DIAS_PROTEGIDOS):
            l = l.split("#", 1)[0].strip()
            if not l:
                continue
            dt.date.fromisoformat(l)          # linea invalida -> ValueError -> fail-closed
            out.add(l)
        return out
    except (OSError, ValueError):
        return None


def verificaciones():
    R = {}
    try:
        for l in open(VERIF):
            try:
                j = json.loads(l)
            except ValueError:
                continue
            if j.get("verif_v", 1) >= 2:
                R[j.get("dia")] = j            # la ultima v2 de cada dia manda (v1 se ignora: no tapa a una v2)
    except OSError:
        pass
    return R


def sha_fichero(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main():
    corte = (dt.datetime.now(dt.timezone.utc).date() - dt.timedelta(days=N_DIAS)).isoformat()
    prot = protegidos()
    if prot is None:
        print(json.dumps({"error": f"sin lista de dias protegidos legible ({DIAS_PROTEGIDOS}): no se borra nada"}))
        return 2
    R = verificaciones()
    por_dia = {}
    for n in sorted(os.listdir(DIR)):
        m = RX.match(n)
        if m and m.group(1) < corte:
            por_dia.setdefault(m.group(1), []).append(os.path.join(DIR, n))
    dobles = sorted(d for d, ps in por_dia.items() if len(ps) > 1)     # .gz y .zst del mismo dia: decision manual, no se toca
    viejos = [(d, ps[0]) for d, ps in sorted(por_dia.items()) if len(ps) == 1]

    def valida(dia, p, j):
        try:
            st = os.lstat(p)
        except OSError:
            return False
        return (j.get("verif_v", 1) >= 2 and j.get("b40") == p and j.get("b40_veredicto") == "IGUAL"
                and (j.get("b40_ino"), j.get("b40_size"), j.get("b40_mtime")) == (st.st_ino, st.st_size, st.st_mtime)
                and keep_intactas(j))

    if "--pendientes" in sys.argv:
        # todo dia viejo sin verificacion v2 IGUAL vigente (incluye ERROR/DISTINTO/keep cambiada) se re-verifica cada noche
        pend = [(dia, p) for dia, p in viejos if dia not in prot and not valida(dia, p, R.get(dia) or {})]
        for dia, p in sorted(pend, key=lambda x: -os.path.getsize(x[1])):   # primero los que mas liberan
            print(dia)
        return 0
    os.makedirs(BASE, exist_ok=True)
    res = {"modo": "REAL" if REAL else "DRY-RUN", "n_dias": N_DIAS, "corte": corte, "borrados": 0, "GB": 0.0, "motivos": {}}

    def salta(dia, motivo):
        res["motivos"].setdefault(motivo, []).append(dia)

    for dia in dobles:
        salta(dia, "dos_copias_gz_y_zst")

    for dia, p in viejos:
        if dia in prot:
            salta(dia, "protegido"); continue
        j = R.get(dia)
        if not j or j.get("verif_v", 1) < 2:
            salta(dia, "sin_verificacion_v2"); continue
        if j.get("b40_veredicto") != "IGUAL" or j.get("b40") != p:
            salta(dia, f"veredicto_{j.get('b40_veredicto')}" if j.get("b40") == p else "verificado_otro_fichero"); continue
        try:
            st = os.lstat(p)
        except OSError:
            salta(dia, "desaparecido"); continue
        if not os.path.isfile(p) or os.path.islink(p):
            salta(dia, "no_regular"); continue
        if (st.st_ino, st.st_size, st.st_mtime) != (j.get("b40_ino"), j.get("b40_size"), j.get("b40_mtime")):
            salta(dia, "cambio_desde_verificacion"); continue
        if not keep_intactas(j):
            salta(dia, "fuentes_keep_cambiadas"); continue
        if st.st_nlink != 1:
            salta(dia, "enlace_red_sin_soltar"); continue
        if abierto(p):
            salta(dia, "abierto"); continue
        rec = {"ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "dia": dia, "ruta": p, "ino": st.st_ino,
               "bytes": st.st_size, "mtime": st.st_mtime, "sha256_comprimido": None,
               "sha256_contenido": j.get("b40_sha_guardado"), "bytes_contenido": j.get("b40_bytes_guardado"),
               "verif_ts": j.get("ts"), "keep_fuentes": j.get("keep_fuentes"), "n_dias": N_DIAS,
               "regenerar": REGEN.format(dia=dia), "real": REAL}
        if REAL:
            rec["sha256_comprimido"] = sha_fichero(p)
            st2 = os.lstat(p)              # re-stat tras el sha (puede tardar): nada cambio y sigue sin otros enlaces
            if (st2.st_ino, st2.st_size, st2.st_mtime, st2.st_nlink) != (st.st_ino, st.st_size, st.st_mtime, 1):
                salta(dia, "cambio_durante_sha"); continue
            with open(MANIFIESTO, "a") as f:
                f.write(json.dumps(rec) + "\n"); f.flush(); os.fsync(f.fileno())
            try:
                os.unlink(p)
            except OSError as e:
                with open(MANIFIESTO, "a") as f:
                    f.write(json.dumps(dict(rec, real=False, unlink_fallido=str(e))) + "\n"); f.flush(); os.fsync(f.fileno())
                salta(dia, "unlink_fallido"); continue
        print(json.dumps({k: rec[k] for k in ("dia", "ruta", "bytes", "real")}))
        res["borrados"] += 1; res["GB"] = round(res["GB"] + st.st_size / 1e9, 2)
    print(json.dumps(res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
