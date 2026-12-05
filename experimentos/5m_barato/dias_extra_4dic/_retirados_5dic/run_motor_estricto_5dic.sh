#!/bin/bash
# run_motor_estricto_5dic.sh MODO DIA... (5-Dic, ronda 14). COPIA de exp5bis_27nov/run_motor_29nov.sh (que NO se edita) con tres cambios:
#  (1) cola ESTRICTA (cron_pesado_estricto.sh: omitido -> rc 75, nunca rc 0 con el trabajo sin hacer);
#  (2) rc != 0 si falta la salida del modo/dia o si otro run_motor esta en curso (el original sale 0 en ambos casos);
#  (3) sin «ya hecho»: si ya existe la salida, la APARTA el orquestador antes de llamar (principio P: todo lo que se ejecuta parte de cero); aqui, si existiera, se rehace igualmente.
H=/root/polymarket-research/experimentos/5m_barato/exp5bis_27nov; B=${MOTOR_B:-/root/polymarket-research-datalogs/exp5bis_27nov/paso3/cierre_29nov}; CP=${MOTOR_CP:-/root/polymarket-research/scripts/cron_pesado_estricto.sh}; LOG=$B/logs/run_motor.log
mkdir -p $B/logs; exec 8>$B/.lock_motor; flock -n 8 || { echo "otro run_motor en curso"; exit 75; }
ts() { date -u +%FT%TZ; }; MODO=$1; shift; RC=0
for D in "$@"; do
  case $MODO in etapa1) S=$B/motor/etapa1_$D.json;; etapa2) S=$B/motor/fn5bis_celdas_$D.pkl;; adaptador) S=$B/motor/paso3/f2_adaptador5a_C_$D.json;; *) echo "modo desconocido $MODO"; exit 2;; esac
  while :; do h=$((10#${MOTOR_HHMM_FAKE:-$(date -u +%H%M)})); if { [ $h -ge 600 ] && [ $h -lt 930 ]; } || { [ $h -ge 1100 ] && [ $h -lt 1135 ]; } || { [ $h -ge 1500 ] && [ $h -lt 1535 ]; } || [ $h -ge 2200 ] || [ $h -lt 235 ]; then sleep 30; else break; fi; done   # = HORAS_PROHIBIDAS + PUERTAS_P1B del original
  echo "$(ts) $MODO $D INICIO (estricto)" >> $LOG; mk=$(mktemp "$B/.mk_motor.XXXXXX")
  $CP bash -c "ulimit -v ${ULIM:-8000000}; cd $H; exec nice -n 19 ionice -c3 python3 -I -B -u cierre_motor_29nov.py $MODO $D" >> $LOG 2>&1
  if [ -s $S ] && [ $S -nt $mk ]; then echo "$(ts) $MODO $D OK" >> $LOG; else echo "$(ts) $MODO $D FALLO (sin salida fresca $S)" >> $LOG; RC=1; fi; rm -f $mk
done
echo "$(ts) $MODO fin rc=$RC" >> $LOG; exit $RC
