#!/bin/bash
# lanza_ahead_rx_4dic.sh [PLAZO_ISO] (engineer, 4-Dic; gate C2) -- sensibilidad ex vs rx del ahead en 1 dia (J0 16-N, T_STOP=60, 3 monedas): celda TSJ0_PWPC_T60_RXL2 con F7_AHEAD_RX_MS=20. 1 dia-sim por la cola global
# (run_f7_dia_v3.sh -> cron_pesado UNA vez, sin anidar; nunca 06:00-09:15Z). Idempotente (orq). Estado: t_stop_4dic/estado/RXL2. Compara con J0: python3 -I -B f7_ahead_rx_compara_4dic.py
set -u
PLAZO=${1:-2026-12-05T05:55:00Z}
unset F7_RUNNER F7_FREC F7_CP F7_F4_ROOT F7_EST_MIN ULIM F7_LOCK F7_HHMM_FAKE
F7C=$(cd "$(dirname "$0")" && pwd); Z=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7; T=$Z/t_stop_4dic; RUN=$T/estado; mkdir -p $RUN
exec 7>$RUN/lanza_rxl2.lock; flock -n 7 || { echo "otro lanza_ahead_rx vivo"; exit 6; }
python3 -I -B $F7C/f7_tstop_ola1.py verifica >> $T/lanza_rxl2.log 2>&1 || { echo "SELLO_TSTOP_OLA1 no verifica"; exit 3; }
export F7_RUNNER=$F7C/f7_runner_v8_ts_rxl2.py F7_FREC=$F7C/f7_frec_k6r_v8_ts.py
sed 's/^TSJ0_PWPC_T60 /TSJ0_PWPC_T60_RXL2 /; s/$/ F7_AHEAD_RX_MS=20/' $RUN/cola_J0.txt > $RUN/cola_RXL2.txt
python3 -I -B $F7C/f7_orq_v2.py --cola $RUN/cola_RXL2.txt --estado $RUN/RXL2 --runner $F7C/run_f7_dia_v3.sh --plazo $PLAZO --rondas 2 --max-intentos 2 --est-min 6 --job-id F7TSTOP-RXL2 >> $T/lanza_rxl2.log 2>&1
echo "rc=$?" >> $T/lanza_rxl2.log
