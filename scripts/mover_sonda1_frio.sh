#!/bin/bash
# 4-Dic (Javi: raiz>=8 GB; elige sonda1): mueve a sdb los ficheros FRIOS (mtime > 2 d) de sonda1/pasivo y deja symlink en la misma ruta
# (Sonda1 y sus vigias leen por la ruta de siempre). No toca codigo ni reinicia Sonda1. Fail-safe: copia, compara tamano y solo entonces enlaza.
# Huerfanos: el destino cuyo symlink ya no existe (rotar_datalogs de Sonda1 retira a 14 d) se borra a los 3 d. Uso: DRY=1 para solo informar.
SRC=/root/polymarket-research-datalogs/sonda1/pasivo; DST=/mnt/HC_Volume_106538179/sonda1_frio/pasivo; DRY=${DRY:-0}
LOG=/root/polymarket-research/logs/mover_sonda1_frio.log; say(){ echo "$(date -u +%FT%TZ) $*" | tee -a $LOG; }
exec 9>/tmp/mover_sonda1.lock; flock -n 9 || exit 0
mountpoint -q /mnt/HC_Volume_106538179 || { say "sdb no montado"; exit 1; }
libre=$(df -B1 --output=avail /mnt/HC_Volume_106538179 | tail -1 | tr -dc 0-9); [ "$libre" -lt $((15*1073741824)) ] && { say "SKIP sdb <15 GB"; exit 0; }
mkdir -p $DST; n=0; b=0
while IFS= read -r -d '' f; do
  case "$(basename "$f")" in sonda1_*|ctx_sonda1_*) ;; *) continue;; esac
  lsof "$f" >/dev/null 2>&1 && { say "SKIP abierto $f"; continue; }
  sz=$(stat -c %s "$f")
  [ "$DRY" = 1 ] && { say "DRY moveria $f $((sz/1048576)) MB"; continue; }
  nice -n 19 ionice -c3 cp -p "$f" "$DST/$(basename "$f").tmp" && [ "$(stat -c %s "$DST/$(basename "$f").tmp")" = "$sz" ] && cmp -s "$f" "$DST/$(basename "$f").tmp" || { say "FALLO copia $f"; rm -f "$DST/$(basename "$f").tmp"; continue; }
  [ -n "$(find "$f" -mmin -5 -print -quit)" ] && { rm -f "$DST/$(basename "$f").tmp"; say "SKIP cambio durante copia $f"; continue; }
  mv "$DST/$(basename "$f").tmp" "$DST/$(basename "$f")" && mv "$f" "$f.moviendo" && ln -s "$DST/$(basename "$f")" "$f" && rm -f "$f.moviendo" && { n=$((n+1)); b=$((b+sz)); say "OK $f"; }
done < <(find "$SRC" -maxdepth 1 -type f -mtime +2 -print0)
for t in "$DST"/*; do [ -e "$t" ] || continue; [ -L "$SRC/$(basename "$t")" ] && continue; [ -n "$(find "$t" -mtime -3 -print -quit)" ] && continue; [ "$DRY" = 1 ] && { say "DRY huerfano $t"; continue; }; rm -f "$t" && say "huerfano borrado $t"; done
say "FIN movidos=$n MB=$((b/1048576))"
