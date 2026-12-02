"""Lector comun de libro5_ms que tolera .gz y .zst (2-Dic, engineer disco_2dic).

Contexto: cada dia de libro5_ms vive como .gz (volumen sdb, ~2,4 GB/dia) y como copia permanente .zst verificada en
keep_libro5_ms_prot_permanente. La retencion nueva (scripts/libro5_gz_retencion_v2.sh) borra el .gz a +1 dia SOLO con el
.zst verificado bit a bit; este modulo hace que un lector no se entere: ficheros_dia() devuelve, por cada (dia, pid), el .gz
si existe (identico al .zst por construccion) y, si no, el .zst. Fail-closed: si no hay ni uno ni otro, el fichero no aparece
(el lector ve MISSING, nunca 0 filas). Apertura de ficheros: abrir_comprimido.abrir (gz/zst/plano). Para shell: scripts/libro5_cat.sh.
Un gz truncado (restos de reinicios) NO tiene .zst (keep solo comprime gz validos) y por tanto nunca se borra: sigue como .gz.
"""
import glob
import os
import re

VOL = "/mnt/HC_Volume_106538179"
ORIG = os.path.join(VOL, "libro5_ms")
KEEP = os.environ.get("LIBRO5_KEEP", os.path.join(VOL, "keep_libro5_ms_prot_permanente"))
_STEM = re.compile(r"\.(csv\.gz|csv\.zst)$")


def _stem(p):
    return _STEM.sub("", os.path.basename(p))


def ficheros_dia(dia, orig=ORIG, keep=KEEP, prefijo="libro5_ms"):
    """Lista ordenada (por stem, igual que el sorted() previo sobre .gz) de rutas legibles del dia: .gz si existe, si no .zst de keep."""
    por_stem = {}
    for p in glob.glob(os.path.join(keep, f"{prefijo}_{dia}_*.csv.zst")):
        if os.path.isfile(p) and os.path.getsize(p) > 0:
            por_stem[_stem(p)] = p
    for p in glob.glob(os.path.join(orig, f"{prefijo}_{dia}_*.csv.gz")):   # el gz manda (si existe es el original)
        if os.path.isfile(p):
            por_stem[_stem(p)] = p
    return [por_stem[k] for k in sorted(por_stem)]


def abrir(path, mode="rt", **kw):
    from abrir_comprimido import abrir as _a
    return _a(path, mode, **kw)


def cat_cmd(path):
    """Comando de shell que vuelca el fichero descomprimido a stdout (para `zcat`-style en subprocess shell=True)."""
    q = "'" + str(path).replace("'", "'\\''") + "'"
    return f"zstd -dcq {q}" if str(path).endswith(".zst") else f"gzip -dc {q}"
