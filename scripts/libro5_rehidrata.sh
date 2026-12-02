#!/bin/bash
# libro5_rehidrata.sh DEST DIA [DIA...]  (2-Dic, disco_2dic)
# Para lectores CONGELADOS (codigo con hash de prereg, p.ej. L1b retirada_liquidez.py, que hace glob de libro5_ms_DIA_*.csv.gz y no se puede editar):
# deja en DEST un "libro5_ms" con nombres .csv.gz por cada fichero del dia: symlink al .gz si aun existe, o .gz regenerado desde el .zst
# permanente (zstd -dc | gzip -1; mismo contenido descomprimido, verificado con cmp). Despues el lector congelado se lanza con su variable de entorno
# (L1B_LIBRO5=DEST). Borrar DEST al terminar (rm -rf). Exige >= 8 GB libres en el volumen por dia regenerado; si no, sale con 3 sin escribir nada.
V=/mnt/HC_Volume_106538179; DEST="$1"; shift; L5C=/root/polymarket-research/scripts/libro5_cat.sh
mkdir -p "$DEST" || exit 2
for D in "$@"; do
  LISTA=$("$L5C" --dia "$D" ${LIBRO5_ORIG:-}); [ -n "$LISTA" ] || { echo "libro5_rehidrata: $D sin ficheros (MISSING)" >&2; exit 5; }
  while read -r f; do
    b=$(basename "$f"); b="${b%.csv.zst}"; b="${b%.csv.gz}"; out="$DEST/$b.csv.gz"
    [ -e "$out" ] && continue
    case "$f" in
      *.gz) ln -s "$f" "$out" ;;
      *.zst)
        libre=$(df -BG --output=avail "$DEST" | tail -1 | tr -d 'G '); [ "${libre:-0}" -ge "${LIBRO5_MIN_LIBRE_GB:-8}" ] || { echo "libro5_rehidrata: libre ${libre} GB < minimo, no se escribe" >&2; exit 3; }
        zstd -dcq -- "$f" | gzip -1 > "$out.tmp" && cmp -s <(gzip -dc "$out.tmp") <(zstd -dcq -- "$f") && mv "$out.tmp" "$out" || { rm -f "$out.tmp"; echo "libro5_rehidrata: FALLO $f" >&2; exit 4; } ;;
    esac
  done <<< "$LISTA"
done
