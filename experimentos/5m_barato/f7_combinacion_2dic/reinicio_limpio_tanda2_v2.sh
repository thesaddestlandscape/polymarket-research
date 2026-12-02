#!/bin/bash
# reinicio_limpio_tanda2_v2.sh (engineer 2-Dic noche): pasa de lanza_total.sh (v1, cupo 5, runner v2) a lanza_total_v2.sh (ENMIENDA 1: P0C8 -> A1 cupo 8 -> B/C -> A2) SIN perder ningun dia-sim ya hecho (las celdas v1 quedan intactas; las v2 llevan sufijo _c8).
# Pasos: 1) verifica el sello (fail-closed) ANTES de parar nada; 2) STOP del vigilante + mata el lanzador v1 por PID; 3) STOP del orquestador y espera a que termine su dia-sim en curso; 4) quita STOP; 5) lanza v2.
# El chief debe ademas cambiar la entrada de cron del vigilante: f7_vigilante_tanda2.sh -> f7_vigilante_tanda2_v2.sh (el v1 relanzaria lanza_total.sh con cupo 5).
T=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/tanda2/TOTAL; F7C=/root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic
cd $F7C && python3 -I -B f7_bc.py sello || { echo "SELLO NO COINCIDE: no se reinicia nada"; exit 3; }
touch $T/STOP; L=$(cat $T/lanza.pid); kill $L 2>/dev/null
FASE=A1; [ -f $T/A2/estado/run_manifest.json ] && FASE=A2
O=$(pgrep -f "[f]7_orq_v2.py --cola $T/$FASE"); touch $T/$FASE/estado/STOP
while [ -n "$O" ] && kill -0 $O 2>/dev/null; do sleep 5; done
rm -f $T/$FASE/estado/STOP $T/STOP
cd $F7C && setsid nohup bash lanza_total_v2.sh >> $T/lanza_total.out 2>&1 < /dev/null &
sleep 10; echo "lanzador v2 pid $(cat $T/lanza.pid) (orq v1 parado: $O)"; tail -3 $T/lanza_total.log
