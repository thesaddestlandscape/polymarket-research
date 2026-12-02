#!/bin/bash
# run_btc_validacion_f7.sh [DIA=2026-11-25] -- validacion de UN dia BTC extremo a extremo (engineer 2-Dic noche; F7-BTC PASO 0): ordenes -> PRE propio -> 1 dia-sim (P0B_BTC) -> resumen. Todo por cron_pesado (cada paso).
# No espera FIN_BC (autorizado por el chief: <=1 dia-sim; la cola de cron_pesado es serial). rc 4 = BLOCKED en algun paso (el motivo queda en $R/validacion/). 0 ordenes de trading, 0 endpoints (r7 = RPC de lectura).
set -u
DIA=${1:-2026-11-25}; F7C=$(cd "$(dirname "$0")" && pwd); R=${F7_BTC_ROOT:-/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7btc}; V=$R/validacion; mkdir -p $V; LOG=$V/validacion_$DIA.log; ts(){ date -u +%FT%TZ; }
echo $$ > $V/validacion_$DIA.pid; rm -f $V/FIN_$DIA $V/BLOCKED_$DIA
b(){ echo "$(ts) BLOCKED: $1" | tee -a $LOG; echo "$1" > $V/BLOCKED_$DIA; exit 4; }
python3 -I -B $F7C/f7_btc_sello.py >> $LOG 2>&1 || b "sello BTC no coincide"
bash $F7C/run_btc_cinta_f7.sh $DIA >> $LOG 2>&1
python3 -I -B $F7C/f7_btc_paso0.py cobertura $DIA --cinta $R/cinta_btc/ --out $V/cobertura_$DIA.json >> $LOG 2>&1 || b "cinta BTC $DIA FUERA"
bash $F7C/run_btc_ordenes_f7.sh $DIA >> $LOG 2>&1 || b "ordenes BTC $DIA (ver $R/seed/logs/seed_$DIA.log)"
bash $F7C/run_btc_pre_f7.sh $DIA >> $LOG 2>&1 || b "PRE BTC $DIA (ver $R/pre/logs/pre_btc_$DIA.log)"
python3 -I -B $F7C/f7_btc_prereq.py --dias $DIA --out $V/prereq_$DIA.json >> $LOG 2>&1 || b "prereq BTC $DIA incompleto tras el PRE (ver $V/prereq_$DIA.json)"
echo "$(ts) PRE+prereq OK; lanzando 1 dia-sim P0B_BTC $DIA" >> $LOG
bash $F7C/run_f7_btc_dia.sh P0B_BTC $DIA 25 F7_KSEM=K6R F7_CALMA=off F7_BTC_V6=off F7_MAX_VIVAS=8 F7_SLUG_CAP=1 F7_BANDA_EJEC=1 >> $LOG 2>&1; rc=$?
echo "$(ts) sim rc=$rc" >> $LOG; [ $rc -eq 0 ] || b "sim P0B_BTC $DIA rc=$rc"
touch $V/FIN_$DIA; echo "$(ts) VALIDACION $DIA OK (sim hecho; falta comparar con FIRMA_LAT_BTC / f4_btc_carreras / paridad)" | tee -a $LOG; exit 0
