#!/bin/bash
# lanza_total.sh (chief 2-Dic, OK Javi «a por todas»: N2=80) -- derivado de lanza_w1.sh. W1 (cobertura total, tarea 2 del engineer, 2-Dic). NO LANZAR sin la aprobacion de Javi. Un solo comando: bash lanza_w1.sh [PLAZO_ISO]   (por defecto 2026-12-04T10:00:00Z; el FREEZE es 2026-12-04T12:00Z)
# Pasos (todo idempotente: el orquestador reanuda; relanzar el mismo comando retoma): A1 (77 familias nuevas x 3 dias de DISENO) -> agregado explora (fail-closed, f7_agrega_v2) -> A2 (top-N2 familias x 2 rotaciones de K_DEEP) -> agregado.
# PARA antes de B (re-sim exacta top-N) y C (finalistas EVAL+INF): requieren revision de la validez del cribado (calibracion contra W1-a/b/c) por el chief/validador. Nunca 06:00-09:15Z ni puertas P1b (f7_orq_v2 espera sin gastar intentos). Solo simulacion: 0 ordenes.
set -u
PLAZO=${1:-2026-12-04T10:00:00Z}
Z=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7; W=$Z/tanda2/TOTAL; F7C=/root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic
mkdir -p $W/A1 $W/A2; echo $$ > $W/lanza.pid; LOG=$W/lanza_total.log; ts(){ date -u +%FT%TZ; }
export F7_RUNNER=$F7C/f7_runner_v2.py F7_FREC=$F7C/f7_frec_k6r_v2.py
cd $F7C || exit 3
[ -s $W/A1/cola_A1.txt ] || python3 -I -B f7_cobertura.py --n2 80 --escribe-cola $W/A1 --json $W/A1/cobertura_plan.json > /dev/null
echo "$(ts) A1: orquestador (plazo $PLAZO)" >> $LOG
python3 -I -B f7_orq_v2.py --cola $W/A1/cola_A1.txt --estado $W/A1/estado --plazo $PLAZO --rondas 3 --max-intentos 3 --est-min 6 --job-id F7T2-TOT-A1 >> $LOG 2>&1; RC=$?
echo "$(ts) A1 rc=$RC" >> $LOG; [ $RC -eq 0 ] || { [ -f $W/STOP ] && { echo "$(ts) A1 PARTIAL por STOP: salgo sin agregar (relanzar para retomar)" >> $LOG; exit 0; }; echo "A1 rc=$RC (no COMPLETE)" > $W/FALLO; exit $RC; }
NOMBRES=$(python3 -I -B -c "import f7_cobertura as C; print(','.join(C.nombre(f) if f not in C.EXISTENTES else C.EXISTENTES[f] for f in C.familias()))")
agrega(){ # 2-Dic (OK Javi): agregado POR MONEDA (f7_agrega_moneda: RSS ~1/3; la corrida de 80 celdas x 3 monedas se extrapolaba a 4-5,6 GB > ulimit 3,5 GB) + fusion f7_merge_agrega. Idempotente por moneda.
  local OUTJ=$2 DIR=$(dirname $2) c rc=0; mkdir -p $DIR/porm
  for c in eth sol xrp; do
    [ -s $DIR/porm/$c.json ] && python3 -c "import json; json.load(open('$DIR/porm/$c.json'))" 2>/dev/null && continue
    /root/polymarket-research/scripts/cron_pesado.sh bash -c "ulimit -v 3500000; cd $F7C; exec nice -n 19 ionice -c3 timeout 3000 python3 -I -B f7_agrega_moneda.py $c --modo explora --celdas $1 --dias 2026-11-16,2026-11-17,2026-11-25 --out $DIR/porm/$c.json --md $DIR/porm/$c.md" >> $LOG 2>&1; rc=$?
    echo "$(ts) agregado $c rc=$rc" >> $LOG; [ $rc -eq 0 ] || { rm -f $DIR/porm/$c.json; return $rc; }
  done
  python3 -I -B f7_merge_agrega.py $OUTJ $DIR/porm/eth.json $DIR/porm/sol.json $DIR/porm/xrp.json >> $LOG 2>&1; }
agrega "$NOMBRES" $W/A1/f7_A1_explora.json; echo "$(ts) agregado A1 (por moneda+fusion) rc=$?" >> $LOG
python3 -I -B f7_cribado.py a2 --agrega $W/A1/f7_A1_explora.json --n2 80 --out $W/A2/cola_A2.txt >> $LOG 2>&1 || { echo "$(ts) cribado A2 FALLO (agregado ausente/abortado: revisar $LOG)" >> $LOG; echo "cribado A2" > $W/FALLO; exit 2; }
python3 -I -B f7_orq_v2.py --cola $W/A2/cola_A2.txt --estado $W/A2/estado --plazo $PLAZO --rondas 3 --max-intentos 3 --est-min 6 --job-id F7T2-TOT-A2 >> $LOG 2>&1; RC=$?
echo "$(ts) A2 rc=$RC; B/C: ver fase siguiente (engineer)" >> $LOG; [ $RC -eq 0 ] || { [ -f $W/STOP ] && exit 0; echo "A2 rc=$RC (no COMPLETE)" > $W/FALLO; exit $RC; }; [ -x $F7C/lanza_total_bc.sh ] && exec bash $F7C/lanza_total_bc.sh; touch $W/FIN; exit $RC
