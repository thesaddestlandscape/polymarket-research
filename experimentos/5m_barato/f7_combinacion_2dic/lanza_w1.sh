#!/bin/bash
# lanza_w1.sh -- W1 (cobertura total, tarea 2 del engineer, 2-Dic). NO LANZAR sin la aprobacion de Javi. Un solo comando: bash lanza_w1.sh [PLAZO_ISO]   (por defecto 2026-12-04T10:00:00Z; el FREEZE es 2026-12-04T12:00Z)
# Pasos (todo idempotente: el orquestador reanuda; relanzar el mismo comando retoma): A1 (77 familias nuevas x 3 dias de DISENO) -> agregado explora (fail-closed, f7_agrega_v2) -> A2 (top-N2 familias x 2 rotaciones de K_DEEP) -> agregado.
# PARA antes de B (re-sim exacta top-N) y C (finalistas EVAL+INF): requieren revision de la validez del cribado (calibracion contra W1-a/b/c) por el chief/validador. Nunca 06:00-09:15Z ni puertas P1b (f7_orq_v2 espera sin gastar intentos). Solo simulacion: 0 ordenes.
set -u
PLAZO=${1:-2026-12-04T10:00:00Z}
Z=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7; W=$Z/tanda2/W1; F7C=/root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic
mkdir -p $W/A1 $W/A2; echo $$ > $W/lanza_w1.pid; LOG=$W/lanza_w1.log; ts(){ date -u +%FT%TZ; }
export F7_RUNNER=$F7C/f7_runner_v2.py F7_FREC=$F7C/f7_frec_k6r_v2.py
cd $F7C || exit 3
[ -s $W/A1/cola_A1.txt ] || python3 -I -B f7_cobertura.py --n2 16 --escribe-cola $W/A1 --json $W/A1/cobertura_plan.json > /dev/null
echo "$(ts) A1: orquestador (plazo $PLAZO)" >> $LOG
python3 -I -B f7_orq_v2.py --cola $W/A1/cola_A1.txt --estado $W/A1/estado --plazo $PLAZO --rondas 3 --max-intentos 3 --est-min 6 --job-id F7T2-W1-A1 >> $LOG 2>&1; RC=$?
echo "$(ts) A1 rc=$RC" >> $LOG; [ $RC -le 1 ] || exit $RC
NOMBRES=$(python3 -I -B -c "import f7_cobertura as C; print(','.join(C.nombre(f) if f not in C.EXISTENTES else C.EXISTENTES[f] for f in C.familias()))")
agrega(){ /root/polymarket-research/scripts/cron_pesado.sh bash -c "ulimit -v 3500000; cd $F7C; exec nice -n 19 ionice -c3 timeout 3000 python3 -I -B f7_agrega_v2.py --modo explora --celdas $1 --dias 2026-11-16,2026-11-17,2026-11-25 --out $2 --md ${2%.json}.md" >> $LOG 2>&1; }
agrega "$NOMBRES" $W/A1/f7_A1_explora.json; echo "$(ts) agregado A1 rc=$?" >> $LOG
python3 -I -B f7_cribado.py a2 --agrega $W/A1/f7_A1_explora.json --n2 16 --out $W/A2/cola_A2.txt >> $LOG 2>&1 || { echo "$(ts) cribado A2 FALLO (agregado ausente/abortado: revisar $LOG)" >> $LOG; exit 2; }
python3 -I -B f7_orq_v2.py --cola $W/A2/cola_A2.txt --estado $W/A2/estado --plazo $PLAZO --rondas 3 --max-intentos 3 --est-min 6 --job-id F7T2-W1-A2 >> $LOG 2>&1; RC=$?
echo "$(ts) A2 rc=$RC; FIN de lanza_w1 (B/C pendientes de revision)" >> $LOG; exit $RC
