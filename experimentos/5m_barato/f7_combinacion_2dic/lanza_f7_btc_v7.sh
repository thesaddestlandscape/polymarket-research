#!/bin/bash
# [G-1 v7, 3-Dic: COPIA PREPARADA de lanza_f7_btc.sh (NO lanzada) con run_f7_btc_dia_v7.sh y verificacion del sello G-1; el original sigue corriendo y no se toca] lanza_f7_btc.sh [PLAZO_ISO] -- (engineer 2-Dic noche; F7-BTC) tanda BTC DETRAS de B/C, idempotente (relanzar retoma por el ledger de f7_orq_v2). 0 ordenes, 0 endpoints. NO toca lanza_total_v2.sh, f7_orq_v2.py, f7_bc.py ni ningun fichero sellado de B.
# Orden: espera TOTAL/FIN_BC de B (salvo F7_BTC_SIN_ESPERA=1) -> sello BTC -> disco -> datos -> artefactos aguas arriba (BLOCKED informado si faltan) -> T0 (barato, 6 dia-sims) -> T1 (nucleo, 48) -> [PARADA: stop rule de T0/T1 la evalua una persona] ->
# T2/T3/T4 solo si el chief crea tanda/GO_T2 | GO_T3 | GO_T4 (ampliaciones; con confirmacion ciega >=29-N despues del FREEZE). Nunca 06:00-09:15Z ni puertas P1b (f7_ventana via f7_orq_v2 / run_f7_dia_v2). A2 de B sigue compitiendo por la cola serial (cron_pesado).
set -u
PLAZO=${1:-2026-12-09T00:00:00Z}     # ENMIENDA A4: plazo ampliado (todas las combinaciones, barato primero); lo no hecho = PARTIAL declarado
Z=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7; R=${F7_BTC_ROOT:-/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7btc}; W=$Z/tanda2/TOTAL; T=$R/tanda
F7C=$(cd "$(dirname "$0")" && pwd); LOG=$T/lanza_f7_btc.log; CP=${F7_CP:-/root/polymarket-research/scripts/cron_pesado.sh}   # F7_CP solo para pruebas
mkdir -p $T; echo $$ > $T/lanza.pid; echo $PLAZO > $T/plazo.txt; ts(){ date -u +%FT%TZ; }; rm -f $T/FIN $T/FALLO
cd $F7C || exit 3
fallo(){ echo "$(ts) FALLO: $1" >> $LOG; echo "$1" > $T/FALLO; exit ${2:-2}; }
vencido(){ [ "$(date -u +%Y%m%d%H%M)" -ge "$(echo $PLAZO | tr -d ':TZ-' | cut -c1-12)" ]; }
parado(){ [ -f $T/STOP ] && { echo "$(ts) PARTIAL por STOP" >> $LOG; exit 0; }; }
echo "$(ts) lanza_f7_btc: plazo $PLAZO" >> $LOG
python3 -I -B f7_btc_sello.py >> $LOG 2>&1 || fallo "sello F7-BTC (prereg/codigo BTC) no coincide" 3
python3 -I -B f7_g1_sello.py verifica >> $LOG 2>&1 || fallo "sello G-1 v7 (codigo v7/v7_btc) no coincide" 3        # G-1 v7
# 1. detras de B/C (nunca delante)
if [ "${F7_BTC_SIN_ESPERA:-0}" != 1 ]; then
  while [ ! -f $W/FIN_BC ]; do parado; vencido && { echo "$(ts) plazo vencido esperando FIN_BC de B: BTC no arranca (PARTIAL)" >> $LOG; exit 0; }; sleep 300; done
  echo "$(ts) FIN_BC de B detectado: arranca BTC" >> $LOG
fi
# 1b. PASO 0 encadenado (cinta BTC propia + PRE propio, ver lanza_f7_btc_paso0.sh): si no esta COMPLETE se ejecuta aqui (sincrono) y, si no queda COMPLETE, BTC NO sigue
while kill -0 $(cat $R/paso0/lanza.pid 2>/dev/null) 2>/dev/null; do vencido && break; sleep 120; done      # PASO 0 ya en marcha (lanzado aparte): se espera, nunca dos a la vez
[ -f $R/paso0/COMPLETE ] || F7_BTC_SIN_ESPERA=1 bash $F7C/lanza_f7_btc_paso0.sh $PLAZO >> $LOG 2>&1
[ -f $R/paso0/COMPLETE ] || { echo "BLOCKED: PASO 0 BTC no COMPLETE (ver $R/paso0/{BLOCKED,PARTIAL,FALLO,lanza_paso0.log})" > $T/BLOCKED; fallo "PASO 0 no COMPLETE" 4; }
python3 -I -B -c "import json,sys; d=json.load(open('$R/paso0/resumen.json')); dev={'2026-11-16','2026-11-17','2026-11-25'}; sys.exit(0 if len(dev & set(d['pre_ok'].split()))>=3 else 1)" || fallo "PASO 0: <3 dias DEV con PRE propio OK (ver $R/paso0/resumen.json): potencia insuficiente, decide el chief" 4
# 2. disco (esencial)
a=$(df -BG --output=avail "$Z" | tail -1 | tr -dc 0-9); [ -n "$a" ] && [ "$a" -ge 12 ] || fallo "disco ${a:-?} GB < 12 GB: no se escribe en un volumen casi lleno (libro5 pausa <10 GB)" 5
# 3. datos BTC por dia (huecos a resolucion completa, clases, volumen)
$CP bash -c "ulimit -v 3500000; cd $F7C; exec nice -n 19 ionice -c3 python3 -I -B f7_btc_verifica_datos.py --out $R/datos_verificacion.json" >> $LOG 2>&1
python3 -I -B -c "import json,sys; d=json.load(open('$R/datos_verificacion.json')); sys.exit(0 if len(d['validos_dev'])>=3 else 1)" || fallo "datos BTC: <3 dias DEV validos (ver $R/datos_verificacion.json)" 4
# 4. artefactos aguas arriba BTC (r1/r5/r6/r7, cinta BTC): sin ellos NO se simula (BLOCKED informado, no se rellena ni se sustituye por ETH)
python3 -I -B f7_btc_prereq.py --dias 2026-11-16,2026-11-17,2026-11-25 --out $R/prereq_btc.json >> $LOG 2>&1 || { echo "BLOCKED: faltan artefactos aguas arriba BTC (PASO 0 BTC-PRE, ver $R/prereq_btc.json y ENGINEER_F7_BTC_2dic.md)" > $T/BLOCKED; fallo "BLOCKED aguas arriba BTC: $(python3 -I -B -c "import json; print(json.load(open('$R/prereq_btc.json'))['faltan'])" | cut -c1-300)" 4; }
orq(){ python3 -I -B f7_orq_v2.py --cola $1 --estado $2 --plazo $PLAZO --rondas 3 --max-intentos 3 --est-min 4 --runner $F7C/run_f7_btc_dia_v7.sh --job-id $3 >> $LOG 2>&1; local rc=$?; echo "$(ts) $3 rc=$rc" >> $LOG
  [ -s $2/fallidas.txt ] && cp $2/fallidas.txt $T/FALLIDAS_$3.txt
  [ $rc -le 1 ] || fallo "$3 rc=$rc (FAILED/BLOCKED del orquestador)" $rc
  parado; return $rc; }
for TI in T0 TS T1; do                                   # ENMIENDA A4: barato primero; TS = sensibilidad (horas malas incluidas en 16/17-N; 28-N)
  python3 -I -B f7_btc_cfg.py cola $TI > $T/cola_$TI.txt || fallo "cola $TI" 3
  orq $T/cola_$TI.txt $T/estado_$TI F7BTC-$TI
  vencido && { echo "$(ts) plazo vencido tras $TI" >> $LOG; touch $T/FIN; exit 0; }
  touch $T/FIN_$TI
done
# ENMIENDA A5 (Javi/chief): SR1 SOLO INFORMATIVA (STOPRULE.json + latido); NUNCA filtra colas: T2..T4 corren las 4.800 efectivas completas (sin successive halving)
$CP bash -c "ulimit -v 3500000; cd $F7C; exec nice -n 19 ionice -c3 python3 -I -B f7_btc_stoprule.py" >> $LOG 2>&1
echo "$(ts) SR1 INFORMATIVA (no poda): $(python3 -I -B -c "import json;d=json.load(open('$T/STOPRULE.json'));print(d['decision'],d.get('motivos'))" 2>/dev/null || echo sin_salida)" >> $LOG
for TI in T2 T3 T4; do
  python3 -I -B f7_btc_cfg.py cola $TI > $T/cola_$TI.txt || fallo "cola $TI" 3
  [ -s $T/cola_$TI.txt ] || fallo "cola $TI vacia" 3
  a=$(df -BG --output=avail "$Z" | tail -1 | tr -dc 0-9); [ -n "$a" ] && [ "$a" -ge 12 ] || { echo "$(ts) $TI omitido por disco" >> $T/OMITIDO_$TI.txt; continue; }
  orq $T/cola_$TI.txt $T/estado_$TI F7BTC-$TI; vencido && break
  touch $T/FIN_$TI
done
echo "$(ts) FIN tanda BTC (T0, TS, T1, T2..T4 segun SR1/plazo)" >> $LOG; touch $T/FIN; exit 0
