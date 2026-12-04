#!/bin/bash
# lanza_tstop_ola1_4dic.sh [PLAZO_ISO=2026-12-05T05:55:00Z] (engineer T_STOP, 4-Dic) -- 1.a ola T_STOP por moneda: J0 (identidad) -> compara con la CONJUNTA -> J1_HOY + J2b_SOL_T120 (7 dia-sims). Idempotente y reanudable. Solo simulacion: 0 ordenes, 0 red.
# NO anida cron_pesado: cada dia-sim entra UNA vez en la cola global via run_f7_dia_v3.sh (comparte cola con C AMPLIO y P2; no les quita prioridad: mismo FIFO/flock, una sim cada vez). Nunca 06:00-09:15Z ni puertas P1b (f7_ventana en f7_orq_v2/run_f7_dia_v3).
# Parar limpio: touch t_stop_4dic/estado/STOP. Estado: t_stop_4dic/run_manifest.json (estado COMPLETE|PARTIAL). Si J0 NO es identico a la conjunta: J1/J2b NO se lanzan (BLOCKED).
set -u
PLAZO=${1:-2026-12-05T05:55:00Z}
unset F7_RUNNER F7_FREC F7_CP F7_F4_ROOT F7_EST_MIN ULIM F7_LOCK F7_HHMM_FAKE
F7C=$(cd "$(dirname "$0")" && pwd); Z=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7; T=$Z/t_stop_4dic; RUN=$T/estado
mkdir -p $RUN; LOG=$T/lanza.log; ts(){ date -u +%FT%TZ; }; log(){ echo "$(ts) $*" >> $LOG; }
exec 8>$RUN/lanza.lock; flock -n 8 || { echo "otro lanza_tstop vivo"; exit 6; }
cd $F7C || exit 3
TS(){ python3 -I -B $F7C/f7_tstop_ola1.py "$@"; }
vencido(){ [ "$(date -u +%Y%m%d%H%M)" -ge "$(echo $PLAZO | tr -d ':TZ-' | cut -c1-12)" ]; }
fin(){ TS estado "$1" >> $LOG 2>&1; log "FIN: $1"; exit ${2:-0}; }
puerta(){ [ -f $RUN/STOP ] && fin "STOP" 1; vencido && fin "plazo $PLAZO" 1; local a; a=$(df -BG --output=avail "$Z" | tail -1 | tr -dc 0-9); [ -n "$a" ] && [ "$a" -ge 13 ] || fin "disco ${a:-?} GB < 13" 1; }
TS verifica >> $LOG 2>&1 || fin "SELLO_TSTOP_OLA1 no verifica" 3
python3 -I -B $F7C/f7_g1_sello.py verifica >> $LOG 2>&1 || fin "SELLO_G1_v7 no verifica" 3
export F7_RUNNER=$F7C/f7_runner_v8_ts.py F7_FREC=$F7C/f7_frec_k6r_v8_ts.py
orq(){ python3 -I -B $F7C/f7_orq_v2.py --cola $RUN/cola_$1.txt --estado $RUN/$1 --runner $F7C/run_f7_dia_v3.sh --plazo $PLAZO --rondas 2 --max-intentos 2 --est-min 6 --job-id F7TSTOP-$1 >> $LOG 2>&1; }
log "inicio, plazo $PLAZO"
puerta
if ! grep -q '"ok": true' $RUN/j0.json 2>/dev/null; then
  orq J0; log "J0 orq rc=$?"
  TS compara-j0 >> $LOG 2>&1 || fin "BLOCKED: J0 no identico a la CONJUNTA (ver $RUN/j0.json); J1/J2b NO se lanzan" 3
  log "J0 identico"
fi
puerta
orq OLA1; rc=$?; log "OLA1 orq rc=$rc"
[ $rc -eq 0 ] && fin "ola 1 recorrida" 0 || fin "ola 1 PARTIAL rc=$rc" 1
