#!/bin/bash
# run_btc_pre_f7.sh DIA -- PRE BTC PROPIO (engineer 2-Dic noche; F7-BTC PASO 0). Sustituye a ms2ref/run_btc_dia.sh PRE (que NO se usa: lee ordenes/cinta de ETH/SOL/XRP; ver f7_btc_paso0.py audita-original).
# Fail-closed por etapa (rc 4 = BLOCKED, nada se rellena con datos ajenos): cobertura de cinta BTC propia -> ordenes BTC propias (contrato) -> r5a/r5b (L2 BTC) -> r1 BTC -> r5 BTC -> r6 -> r7 (RPC de LECTURA, 0 ordenes).
# TODO lo pesado por cron_pesado con ulimit; salidas en datalogs (nunca /tmp). Idempotente: una etapa con sello .ok_<etapa>_<DIA>_<sha del script> y salidas no vacias se salta.
set -u
DIA=${1:?DIA}; F7C=$(cd "$(dirname "$0")" && pwd); R=${F7_BTC_ROOT:-/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7btc}
BP=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/btc_pipe; PRE=$R/pre; CODE=$PRE/code; LOGD=$PRE/logs; CP=${F7_CP:-/root/polymarket-research/scripts/cron_pesado.sh}
mkdir -p $LOGD $PRE/ordenes $PRE/sellos; LOG=$LOGD/pre_btc_$DIA.log; ts(){ date -u +%FT%TZ; }
bloq(){ echo "$(ts) BLOCKED: $1" | tee -a $LOG; echo "$1" > $PRE/BLOCKED_$DIA; exit 4; }
# 0. cobertura/anclas de la cinta BTC propia (>=0,995 tx_ws, 0 horas malas, mercados >=0,90)
python3 -I -B $F7C/f7_btc_paso0.py cobertura $DIA --cinta $R/cinta_btc/ --out $PRE/cobertura_cinta_$DIA.json >> $LOG 2>&1 || bloq "cinta BTC $DIA FUERA (ver $PRE/cobertura_cinta_$DIA.json)"
# 1. ordenes BTC propias (contrato del PASO 0-ORDENES): sin ellas NO se sigue
for f in ordenes_K6_base_$DIA.pkl fn5bis_ordenes_$DIA.pkl; do [ -s $PRE/ordenes/$f ] || bloq "falta $PRE/ordenes/$f (PASO 0-ORDENES no ejecutado; NO se usan las de ETH/SOL/XRP)"; done
# 0b. cinta del MOTOR de BTC (el simulador f7_frec_k6r_v6_btc exige $R/motor_cinta/tape_DIA.pkl -> tape_btc_DIA.pkl): enlaces propios, idempotentes
mkdir -p $R/motor_cinta $R/motor_cinta_sinmasc && ln -sfn $R/cinta_btc/tape_btc_$DIA.pkl $R/motor_cinta/tape_$DIA.pkl && ln -sfn $R/cinta_btc/tape_btc_$DIA.pkl $R/motor_cinta_sinmasc/tape_$DIA.pkl || bloq "no se pudo enlazar motor_cinta $DIA"
# ENMIENDA A (Javi 2-Dic): bad del motor = bad de la cinta U mascara de horas malas (fichero real); la sensibilidad "horas incluidas" (F7_BTC_MASCARA=off) usa motor_cinta_sinmasc con el bad original
python3 -I -B -c "
import sys; sys.path.insert(0, '$F7C'); import f7_btc_paso0 as G
G.instala_bad_motor('$DIA', '$R/motor_cinta/bad_$DIA.json'); import shutil, os, json
d = '$R/motor_cinta_sinmasc/bad_$DIA.json'; os.path.lexists(d) and os.remove(d); json.dump(dict(bad=[list(x) for x in json.load(open('$R/cinta_btc/bad_$DIA.json')).get('bad', [])], origen='bad cinta SIN mascara (sensibilidad)'), open(d, 'w'))" >> $LOG 2>&1 || bloq "no se pudo escribir bad del motor $DIA"
[ -s $BP/clases_btc_v34_$DIA.pkl ] || bloq "falta btc_pipe/clases_btc_v34_$DIA.pkl"
# 2. codigo generado (sustitucion exacta, verificable)
python3 -I -B $F7C/f7_btc_pre_gen.py >> $LOG 2>&1 || bloq "generador PRE BTC fallo (btc_pipe cambio)"
SHA(){ sha256sum "$1" | cut -c1-12; }
st(){ local n=$1 sc=$2 out=$3; shift 3; local stamp=$PRE/sellos/.ok_${n}_${DIA}_$(SHA $sc)
  if [ -f $stamp ] && [ -s $out ]; then echo "$(ts) $n ya hecho" >> $LOG; return 0; fi
  local rc i
  for i in $(seq 1 24); do
    echo "$(ts) $n INICIO (intento $i)" >> $LOG
    $CP bash -c "ulimit -v ${F7_BTC_ULIM:-8000000}; cd $BP; exec nice -n 19 ionice -c3 \"\$@\"" _ "$@" >> $LOG 2>&1; rc=$?
    if [ $rc -eq 0 ] && [ -s $out ]; then touch $stamp; echo "$(ts) $n OK" >> $LOG; return 0; fi
    if [ $rc -eq 0 ]; then echo "$(ts) $n rc=0 sin salida (cron_pesado omitido por cola): reintento en 2 min" >> $LOG; sleep 120; continue; fi
    echo "$(ts) $n FALLO rc=$rc" >> $LOG; bloq "etapa $n fallo (rc=$rc); ver $LOG"
  done
  bloq "etapa $n sin salida tras 24 intentos (cola cron_pesado saturada)"; }
st B2_r5b $F7C/r5b_extrae_btc.sh $BP/l2/g_$DIA.csv env DIA=$DIA $F7C/r5b_extrae_btc.sh $DIA      # r5b PROPIO: dedup por pid, incluye keep_libro5_ms_prot_permanente, bloquea si un gz esta truncado
[ -s $BP/l2/g_$DIA.csv ] || [ -f $PRE/sellos/.g_vacio_ok_$DIA ] || echo "$(ts) AVISO l2/g_$DIA.csv vacio (sin huecos G en libro5_ms: confirmar)" >> $LOG
st B3_r1 $CODE/r1_ref_ms2_btc.py $BP/r1_ord_$DIA.pkl python3 -I -B $CODE/r1_ref_ms2_btc.py $DIA
st B4_r5 $CODE/r5_l2_v2_btc.py $BP/r5_l2_$DIA.pkl python3 -I -B $CODE/r5_l2_v2_btc.py $DIA
rm -f $BP/l2/d_$DIA.csv $BP/l2/s_$DIA.csv     # disco (sdb): extractos intermedios de r5 (2,6-3,1 GB + 0,5 GB por dia), reproducibles desde el raw (keep_libro5_ms_prot_permanente); r5_l2/r5_snap/g/tok se conservan. B2 se juzga por g_DIA.csv
st B5_r6 $BP/r6_v2.py $BP/r6_need_v2_$DIA.json python3 -I -B $BP/r6_v2.py $DIA
st B6_r7 $BP/r7_calldata.py $BP/calldata.json python3 -I -B $BP/r7_calldata.py
echo "$(ts) BTC_PRE_PROPIO $DIA OK" | tee -a $LOG; touch $PRE/OK_$DIA; exit 0
