#!/bin/bash
# libro5_cat.sh FICHERO  -> descomprime a stdout un libro5_ms .gz o .zst (2-Dic, disco_2dic). Sustituye a `zcat` en lectores shell.
# libro5_cat.sh --dia DIA [ORIG] [KEEP] -> lista las rutas legibles del dia (gz si existe, si no zst), una por linea, ordenadas por stem.
V=/mnt/HC_Volume_106538179
if [ "$1" = "--dia" ]; then
  D="$2"; O="${3:-$V/libro5_ms}"; K="${4:-${LIBRO5_KEEP:-$V/keep_libro5_ms_prot_permanente}}"
  { export LC_ALL=C; ls "$K"/libro5_ms_${D}_*.csv.zst 2>/dev/null | while read -r z; do [ -s "$z" ] && echo "$(basename "${z%.csv.zst}") $z"; done
    ls "$O"/libro5_ms_${D}_*.csv.gz 2>/dev/null | while read -r g; do [ -f "$g" ] && echo "$(basename "${g%.csv.gz}") $g"; done; } \
   | LC_ALL=C sort -k1,1 -k2,2r | awk '!v[$1]++ {print $2}'   # por stem: ".gz" gana a ".zst" (orden inverso de ruta: /libro5_ms/ > /keep_)
  exit 0
fi
case "$1" in *.zst) exec zstd -dcq -- "$1" ;; *) exec gzip -dc -- "$1" ;; esac
