#!/bin/bash
# run_motor_29nov.sh MODO DIA... -- etapa1|etapa2|adaptador del motor sobre la cinta V2+V3 (cierre_motor_29nov.py), un dia por job en cron_pesado (ulimit 5 GB). Idempotente por salida: etapa1 salta si motor/etapa1_DIA.json, etapa2 si motor/fn5bis_celdas_DIA.pkl. Fuera de 06:00-09:30Z. Verifica la SALIDA, no el rc.
H=/root/polymarket-research/experimentos/5m_barato/exp5bis_27nov; B=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/cierre_29nov; CP=/root/polymarket-research/scripts/cron_pesado.sh; LOG=$B/logs/run_motor.log
mkdir -p $B/logs; exec 8>$B/.lock_motor; flock -n 8 || { echo "otro run_motor en curso"; exit 0; }
ts() { date -u +%FT%TZ; }; MODO=$1; shift
for D in "$@"; do
  case $MODO in etapa1) S=$B/motor/etapa1_$D.json;; etapa2) S=$B/motor/fn5bis_celdas_$D.pkl;; adaptador) S=$B/motor/paso3/f2_adaptador5a_C_$D.json;; esac
  [ -s $S ] && { echo "$(ts) $MODO $D ya hecho" >> $LOG; continue; }
  while :; do h=$((10#$(date -u +%H%M))); if { [ $h -ge 600 ] && [ $h -lt 930 ]; } || { [ $h -ge 1100 ] && [ $h -lt 1135 ]; } || { [ $h -ge 1500 ] && [ $h -lt 1535 ]; } || [ $h -ge 2200 ] || [ $h -lt 235 ]; then sleep 30; else break; fi; done      # = HORAS_PROHIBIDAS + PUERTAS_P1B del motor (piloto_m1_m4.puerta)
  echo "$(ts) $MODO $D INICIO" >> $LOG
  $CP bash -c "ulimit -v ${ULIM:-8000000}; cd $H; exec nice -n 19 ionice -c3 python3 -I -B -u cierre_motor_29nov.py $MODO $D" >> $LOG 2>&1
  [ -s $S ] && echo "$(ts) $MODO $D OK" >> $LOG || echo "$(ts) $MODO $D FALLO (sin salida $S)" >> $LOG
done
echo "$(ts) $MODO fin" >> $LOG
