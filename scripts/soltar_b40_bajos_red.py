#!/usr/bin/env python3
"""soltar_b40_bajos_red.py [--real] (4-Dic, OK Javi: soltar de red_seguridad los libro5_b40/libro5_bajos cuyo contenido YA esta en libro5_ms)
Lee verif_b40_bajos_4dic.jsonl (verifica_b40_bajos_contenido.py) y, por dia:
  b40   -> se suelta si b40_veredicto == IGUAL (regenerado bit a bit desde keep_libro5_ms_prot_permanente).
  bajos -> se suelta si bajos_veredicto == IGUAL Y b40_veredicto == IGUAL (bajos = b40 refiltrado a 0,20; cadena hasta libro5_ms).
Soltar = quitar SOLO los enlaces de ese inodo que viven DENTRO de red_seguridad. Guardas por fichero: mismo inodo, tamano y mtime que
en la verificacion (si cambio, no se toca), fichero regular, no abierto (fuser). Si el unico enlace vive en la red, quitarlo borra el
dato: permitido solo porque el contenido esta verificado dentro de libro5_ms. Manifiesto JSONL de todo lo soltado. Por defecto DRY-RUN."""
import json, os, subprocess, sys, time
V = "/mnt/HC_Volume_106538179"; RED = V + "/red_seguridad"
D2 = "/root/polymarket-research-datalogs/disco_2dic"
VERIF = D2 + "/verif_b40_bajos_4dic.jsonl"; MAN = D2 + "/soltar_b40_bajos_red_manifest.jsonl"
REAL = "--real" in sys.argv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # python -I no pone el directorio del script en sys.path
from verifica_b40_bajos_contenido import keep_intactas, abierto   # guardas compartidas con retencion_libro5_b40.py


def enlaces_red(inos):
    """ino -> rutas dentro de la red (un solo recorrido de los dos espejos donde viven b40/bajos)."""
    out = {}
    for sub in ("libro5_b40", "libro5_bajos"):
        base = f"{RED}{V}/{sub}"
        if not os.path.isdir(base):
            continue
        for n in os.listdir(base):
            p = os.path.join(base, n)
            try:
                st = os.lstat(p)
            except OSError:
                continue
            if st.st_ino in inos and os.path.isfile(p) and not os.path.islink(p):
                out.setdefault(st.st_ino, []).append(p)
    return out


def main():
    R = {}
    for l in open(VERIF):
        try:
            j = json.loads(l)
            if j.get("verif_v", 1) >= 2:
                R[j["dia"]] = j                     # la ultima verificacion v2 de cada dia manda (v1 se ignora: no tapa a una v2)
        except (ValueError, KeyError, TypeError):
            continue                                # linea parcial/corrupta (append cortado): se ignora
    objetivo = []                                    # (dia, familia, ruta_verificada, ino, size, mtime)
    for dia, j in sorted(R.items()):
        if j.get("b40_veredicto") != "IGUAL" or j.get("verif_v", 1) < 2:   # v2 = verificacion fail-closed (rc/bytes/truncado)
            continue
        if not keep_intactas(j):
            print(f"{dia}: fuentes keep cambiadas o ausentes desde la verificacion, no se suelta"); continue
        if j.get("b40_ino") is not None:
            objetivo.append((dia, "b40", j["b40"], j["b40_ino"], j["b40_size"], j["b40_mtime"]))
        if j.get("bajos_veredicto") == "IGUAL" and j.get("bajos_ino") is not None:
            objetivo.append((dia, "bajos", j["bajos"], j["bajos_ino"], j["bajos_size"], j["bajos_mtime"]))
    red = enlaces_red({o[3] for o in objetivo})
    n = lib = omit = 0
    for dia, fam, ruta, ino, size, mtime in objetivo:
        rutas = red.get(ino, [])
        if not rutas:
            continue                                 # ya soltado o nunca estuvo en la red
        for q in rutas:
            try:
                st = os.lstat(q)
            except OSError:
                continue
            if st.st_ino != ino or st.st_size != size or st.st_mtime != mtime:
                omit += 1; print(f"cambio desde la verificacion, no se toca: {q}"); continue
            if abierto(q):
                omit += 1; print(f"abierto, no se toca: {q}"); continue
            libera = st.st_nlink == 1
            rec = {"ts": time.strftime("%FT%TZ", time.gmtime()), "dia": dia, "familia": fam, "ruta_red": q, "ruta_verificada": ruta,
                   "ino": ino, "bytes": size, "enlaces_antes": st.st_nlink, "libera_ahora": libera, "real": REAL}
            if REAL:
                # manifiesto durable ANTES de soltar: red_seguridad lo lee para no re-enlazar, y si el proceso muere tras el
                # unlink queda constancia. Si el unlink falla, segunda linea real=False (la red vuelve a protegerlo).
                with open(MAN, "a") as f:
                    f.write(json.dumps(rec) + "\n"); f.flush(); os.fsync(f.fileno())
                try:
                    os.unlink(q)
                except OSError as e:
                    with open(MAN, "a") as f:
                        f.write(json.dumps(dict(rec, real=False, unlink_fallido=str(e))) + "\n"); f.flush(); os.fsync(f.fileno())
                    omit += 1; print(f"unlink fallido {q}: {e}"); continue
            print(json.dumps(rec)); n += 1; lib += size if libera else 0
    print(json.dumps({"modo": "REAL" if REAL else "DRY-RUN", "enlaces_soltados": n, "omitidos": omit, "GB_liberados_ya": round(lib / 1e9, 2)}))


if __name__ == "__main__":
    main()
