#!/bin/bash
# 16-Nov (Javi): copia PERMANENTE de libro5_ms_prot (que se suelta a los 12 d) en keep_libro5_ms_prot_permanente/ como zstd-9
# (~56 % del gzip). Cada fichero se verifica con cmp (descomprimido gz == descomprimido zst) antes de quitar el enlace duro
# antiguo de keep_; el original sigue en libro5_ms/prot hasta que rote. gz truncado (no verificable) -> enlace duro tal cual.
# Lectura: abrir_comprimido.abrir(path) o `zstd -dc`. Sin retencion: decidir con Javi (punto 3).
V=${LIBRO5_V:-/mnt/HC_Volume_106538179}; P=$V/libro5_ms_prot; K=$V/keep_libro5_ms_prot_permanente; mkdir -p "$K"; n=0; t=0; mal=0; r=0; RECOMP=$(dirname "$0")/libro5_recomprime_truncado.py; RLOG=${LIBRO5_RLOG:-/root/polymarket-research-datalogs/disco_2dic/libro5_recomprime.log}
export LIBRO5_KEEP="$K" LIBRO5_DIRS="$V/libro5_ms,$V/libro5_ms_prot"
for f in "$P"/libro5_*; do
  [ -e "$f" ] || continue; b=$(basename "$f"); z="$K/${b%.gz}.zst"
  [ -e "$z" ] && { rm -f "$K/$b"; continue; }
  if gzip -t "$f" 2>/dev/null; then
    nice -n 19 ionice -c3 sh -c "gzip -dc '$f' | zstd -9 -T1 -q -c > '$z.tmp'" || { rm -f "$z.tmp"; mal=$((mal+1)); continue; }
    if cmp -s <(gzip -dc "$f") <(zstd -dc "$z.tmp"); then touch -r "$f" "$z.tmp"; mv "$z.tmp" "$z"; rm -f "$K/$b"; n=$((n+1))
    else rm -f "$z.tmp"; echo "CMP NO COINCIDE: $b"; mal=$((mal+1)); fi
  else
    # 2-Dic (OK Javi): gz truncado (escritor muerto con el miembro abierto) -> zst del contenido LEGIBLE verificado (lineas+sha, libro5_recomprime_truncado.py).
    # Si no se puede (disco justo, fichero abierto, verificacion falla) se conserva como antes: enlace duro al gz, y se reintenta cada noche (barrido de abajo).
    [ -e "$K/$b" ] || ln "$f" "$K/$b"; t=$((t+1))
    nice -n 19 ionice -c3 python3 -I "$RECOMP" "$b" >> "$RLOG" 2>&1 && r=$((r+1)) || mal=$((mal+1))
  fi
done
# barrido: gz que sigan solos en keep (truncados antiguos o reintentos por disco)
for g in "$K"/libro5_ms_*.csv.gz; do
  [ -f "$g" ] && [ ! -L "$g" ] || continue
  nice -n 19 ionice -c3 python3 -I "$RECOMP" "$(basename "$g")" >> "$RLOG" 2>&1 && r=$((r+1)) || mal=$((mal+1))
done
echo "$(date -u +%FT%TZ) keep: zstd_nuevos=$n truncados_enlazados=$t recomp_invocaciones=$r fallos=$mal total=$(ls $K | wc -l) $(du -sh $K | cut -f1)"
