#!/bin/bash
# run_f7_dia.sh CELDA DIA W [ENV=VAL ...] -- F7 (2-Dic, alpha-miner): UN dia-simulacion de f7_runner.py (= runner v4 del engineer + F7_KSEM/F7_CALMA + anclas congeladas b5d666a0).
# Igual que f4/run_f4v_dia_pl2.sh salvo: admite DISENO 16/17/25-N y EVALUACION 26/27/28-N (nunca >= 29-N). Por cron_pesado (nice 19, ionice -c3, ulimit -v 8 GB). Verifica el JSON recien escrito, no el rc.
# Robustez (v2): antes de cada intento espera a que el semaforo de pesados este LIBRE y a estar fuera de 06:00-09:15Z y 21:50-02:30Z (un OMITIDO de cron_pesado por cola larga no gasta intento).
set -u
C=$1; D=$2; W=$3; shift 3
F4=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4
CP=/root/polymarket-research/scripts/cron_pesado.sh
F7C=/root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic
ULIM=${ULIM:-8000000}
case "$D" in 2026-11-16|2026-11-17|2026-11-25|2026-11-26|2026-11-27|2026-11-28) ;; *) echo "dia $D fuera de DEV/EVAL: rechazado"; exit 4;; esac
mkdir -p $F4/motor/$C $F4/f7/logs
S=$F4/f7/logs/.sello_${C}_$D
hecho(){ for f in $F4/motor/$C/*_inf/frec_$D.json; do [ -s "$f" ] && [ "$f" -nt "$1" ] && return 0; done; return 1; }
hecho $F7C/f7_runner.py && hecho $F7C/f7_frec_k6r.py && { echo "$(date -u +%FT%TZ) ya hecho $C $D"; exit 0; }
espera(){ while :; do h=$((10#$(date -u +%H%M))); if { [ $h -ge 600 ] && [ $h -lt 915 ]; } || { [ $h -ge 1058 ] && [ $h -lt 1131 ]; } || { [ $h -ge 1458 ] && [ $h -lt 1531 ]; } || [ $h -ge 2150 ] || [ $h -lt 230 ]; then sleep 120; continue; fi; break; done; }
ok=0
for i in 1 2 3 4 5 6; do
  espera; touch $S
  $CP bash -c "ulimit -v $ULIM; exec flock -s -w 1800 /tmp/siml_vivo.lock env REARM_MODE=ack FREC_TVIS=0 FREC_W=$W HYST_UP=2 HYST_DOWN=1 FREC_OUT_ROOT=$F4/motor/$C/ F4_SEED=F4-v1 $* nice -n 19 ionice -c3 python3 -I -B -u $F7C/f7_runner.py $D inf" >> $F4/f7/logs/${C}_$D.log 2>&1
  hecho $S && { echo "$(date -u +%FT%TZ) OK $C $D"; exit 0; }
  if tail -2 /root/polymarket-research/logs/cron_pesado.log | grep -q "OMITIDO.*$C"; then echo "$(date -u +%FT%TZ) omitido por cola (no cuenta) $C $D"; ok=$((ok+1)); [ $ok -lt 20 ] && continue; fi
  echo "$(date -u +%FT%TZ) sin salida fresca (intento $i) $C $D"; tail -3 $F4/f7/logs/${C}_$D.log; sleep 60
done
echo "$(date -u +%FT%TZ) FALLO $C $D"; exit 1
