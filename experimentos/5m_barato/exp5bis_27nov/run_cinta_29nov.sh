#!/bin/bash
# run_cinta_29nov.sh -- reconstruye la cinta V2+V3 por dia (cron_pesado, ulimit 5 GB, nice 19). Idempotente: salta dias con cinta_manifest_DIA.json. Fuera de 06:00-09:30Z. 0 red, 0 ordenes.
H=/root/polymarket-research/experimentos/5m_barato/exp5bis_27nov; OUT=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/cierre_29nov/cinta; CP=/root/polymarket-research/scripts/cron_pesado.sh
LOG=$OUT/../logs/run_cinta.log; mkdir -p $OUT; exec 7>$OUT/.lock; flock -n 7 || { echo "otro run_cinta en curso"; exit 0; }
ts() { date -u +%FT%TZ; }
EXTRA="$1"; shift
for D in "$@"; do
  [ -s $OUT/cinta_manifest_$D.json ] && { echo "$(ts) $D ya hecho" >> $LOG; continue; }
  while :; do h=$((10#$(date -u +%H%M))); if [ $h -ge 600 ] && [ $h -lt 930 ]; then sleep 60; else break; fi; done
  echo "$(ts) $D INICIO" >> $LOG
  $CP bash -c "ulimit -v 5000000; cd $H; exec nice -n 19 ionice -c3 python3 -I -B -u cinta_v2v3_29nov.py $D $EXTRA" >> $LOG 2>&1
  [ -s $OUT/cinta_manifest_$D.json ] && echo "$(ts) $D OK" >> $LOG || echo "$(ts) $D FALLO (sin manifest; rc no fiable)" >> $LOG
done
echo "$(ts) fin" >> $LOG
