#!/bin/bash
# libro5_gz_retencion_v2.sh [--real] (2-Dic, engineer disco_2dic; Javi: "sin fallos y de forma completamente limpia", ningun dato se pierde)
# Sucesor de libro5_gz_retencion_4d.sh: borra los .gz de libro5_ms/ y libro5_ms_prot/ (enlaces duros del mismo inodo) a los MIN_AGE_DIAS dias
# (por defecto 3; con todos los lectores migrados o rehidratados, 1) SOLO si, por fichero:
#   1. existe el twin .zst en keep_libro5_ms_prot_permanente, no vacio                       (si no: omitido)
#   2. `zstd -t` OK                                                                          (si no: FALLO, no se borra)
#   3. cmp(gzip -dc gz, zstd -dc zst) identico (bit a bit); en gz TRUNCADOS: zst = prefijo legible exacto de `gzip -dc gz` y el resto del gz es una linea sin \\n   (si no: FALLO, no se borra)
#   4. dia <= hoy - MIN_AGE_DIAS y NO esta en la lista de exclusion (fecha o basename)       (si no: omitido)
#   5. fichero regular (-f, no symlink: trampa de `find` sin -type f), no abierto (fuser)
# Un gz truncado (sin twin .zst: keep solo comprime gz validos) NO se borra nunca. Manifiesto sha256 de TODO lo borrado (JSONL).
# MODO: por defecto DRY-RUN (verifica de verdad, cuenta GB liberables, NO borra). Borrado real solo con --real (lo activa el chief).
# Exclusion F7 (tanda en marcha): /root/polymarket-research-datalogs/disco_2dic/libro5_gz_excluidos.txt (una fecha YYYY-MM-DD o basename por linea).
# Uso con cron (sustituye a libro5_gz_retencion_4d.sh, misma hora/lock):
#   10 4 * * * nice -n 19 ionice -c3 flock -n /tmp/libro5_gz_retencion.lock /root/polymarket-research/scripts/libro5_gz_retencion_v2.sh --real >> /root/polymarket-research/logs/libro5_gz_retencion_v2.log 2>&1
set -u
V=/mnt/HC_Volume_106538179; KEEP=${LIBRO5_KEEP:-$V/keep_libro5_ms_prot_permanente}
DIRS=${LIBRO5_DIRS:-"$V/libro5_ms $V/libro5_ms_prot $KEEP"}   # keep: gz que convivan con su zst (dias F7 al cerrar la exclusion)
D2=${LIBRO5_D2:-/root/polymarket-research-datalogs/disco_2dic}
EXCL=${LIBRO5_EXCL:-$D2/libro5_gz_excluidos.txt}; MAN=${LIBRO5_MAN:-$D2/libro5_gz_borrados_manifest.jsonl}
LOG=${LIBRO5_LOG:-$D2/libro5_gz_retencion_v2.log}; MIN_AGE=${MIN_AGE_DIAS:-3}
REAL=0; [ "${1:-}" = "--real" ] && REAL=1
mkdir -p "$D2"; touch "$EXCL"
HOY=${LIBRO5_HOY:-$(date -u +%F)}; LIMITE=$(date -u -d "$HOY -$MIN_AGE days" +%F)
ts() { date -u +%FT%TZ; }
declare -A VERIF VISTO LINKS_INO SIZE_INO NLINK_INO   # VISTO: basename -> ok|no
bor=0; omi=0; fal=0; lib=0; excl=0; nolibera=0
bytes_lib=0
for d in $DIRS; do
  [ -d "$d" ] || continue
  for f in "$d"/libro5_ms_*.csv.gz; do
    [ -e "$f" ] || [ -L "$f" ] || continue
    b=$(basename "$f"); fe=$(echo "$b" | grep -oE '[0-9]{4}-[0-9]{2}-[0-9]{2}' | head -1)
    if [ -L "$f" ] || [ ! -f "$f" ]; then omi=$((omi+1)); echo "$(ts) no regular/symlink, se omite $f" >> "$LOG"; continue; fi
    [ -n "$fe" ] && [[ "$fe" < "$LIMITE" || "$fe" == "$LIMITE" ]] || { omi=$((omi+1)); continue; }
    if grep -qxF -e "$fe" -e "$b" -e "${b%.csv.gz}" "$EXCL" 2>/dev/null; then excl=$((excl+1)); continue; fi
    z="$KEEP/${b%.gz}.zst"
    [ -s "$z" ] || { omi=$((omi+1)); continue; }
    ino=$(stat -c %i "$f"); clave="$b"
    if [ -z "${VISTO[$clave]:-}" ]; then
      if fuser -s "$f" 2>/dev/null; then VISTO[$clave]=no; echo "$(ts) abierto, se omite $f" >> "$LOG"
      elif ! nice -n 19 ionice -c3 zstd -t -q "$z" 2>/dev/null; then VISTO[$clave]=no; fal=$((fal+1)); echo "$(ts) zstd -t FALLA, NO se borra: $f" >> "$LOG"
      elif nice -n 19 ionice -c3 cmp -s <(gzip -dc "$f" 2>/dev/null) <(zstd -dcq "$z"); then VISTO[$clave]=ok; VERIF[$clave]=cmp
      # gz TRUNCADO recomprimido (libro5_recomprime_truncado.py): el zst es EXACTAMENTE lo legible del gz (prefijo de `gzip -dc`, el resto = linea cortada sin \n)
      elif nice -n 19 ionice -c3 python3 -I "$(dirname "$0")/libro5_recomprime_truncado.py" --verifica "$f" "$z"; then VISTO[$clave]=ok; VERIF[$clave]=prefijo_legible
      else VISTO[$clave]=no; fal=$((fal+1)); echo "$(ts) CMP DISTINTO o error, NO se borra: $f" >> "$LOG"; fi
    fi
    [ "${VISTO[$clave]}" = ok ] || { omi=$((omi+1)); continue; }
    sz=$(stat -c %s "$f"); nl=$(stat -c %h "$f")
    echo "$(ts) [$([ "$REAL" = 1 ] && echo borra || echo borraria)] $f bytes=$sz inodo=$ino enlaces=$nl dia=$fe" >> "$LOG"
    if [ "$REAL" = 1 ]; then
      sha=$(nice -n 19 ionice -c3 sha256sum "$f" | cut -d' ' -f1)
      printf '{"ts":"%s","gz":"%s","inodo":%s,"bytes_gz":%s,"sha256_gz":"%s","zst":"%s","bytes_zst":%s,"enlaces_antes":%s,"min_age_dias":%s,"verificacion":"%s"}\n' \
        "$(ts)" "$f" "$ino" "$sz" "$sha" "$z" "$(stat -c %s "$z")" "$nl" "$MIN_AGE" "${VERIF[$clave]:-}" >> "$MAN"
      rm -f -- "$f" && bor=$((bor+1))
    else
      bor=$((bor+1))   # en dry-run: "se borraria"
    fi
    # GB liberables: solo cuenta al ULTIMO enlace del inodo (hardlinks libro5_ms + libro5_ms_prot cuentan 1 vez)
    LINKS_INO[$ino]=$(( ${LINKS_INO[$ino]:-0} + 1 )); SIZE_INO[$ino]=$sz; NLINK_INO[$ino]=$nl
  done
done
for i in "${!LINKS_INO[@]}"; do
  if [ "${LINKS_INO[$i]}" -ge "${NLINK_INO[$i]}" ]; then bytes_lib=$((bytes_lib + SIZE_INO[$i])); else nolibera=$((nolibera+1)); fi
done
modo=DRY-RUN; [ "$REAL" = 1 ] && modo=REAL
echo "$(ts) libro5_gz_retencion_v2 modo=$modo hoy=$HOY limite<=$LIMITE min_age=$MIN_AGE ficheros_verificados_ok_y_borrables=$bor excluidos_F7=$excl omitidos=$omi fallos=$fal GB_liberables=$(awk "BEGIN{printf \"%.2f\", $bytes_lib/1e9}") inodos_con_enlaces_externos=$nolibera libre=$(df -BG --output=avail $V | tail -1 | tr -d ' ')" | tee -a "$LOG"
[ "$fal" -eq 0 ]
