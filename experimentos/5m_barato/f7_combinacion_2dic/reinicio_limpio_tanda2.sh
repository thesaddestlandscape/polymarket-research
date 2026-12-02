#!/bin/bash
# reinicio LIMPIO del lanzador F7 tanda2 (sin perder ningún día-sim): STOP vigilante + matar lanzador por PID + STOP orq -> esperar fin del job en curso -> quitar STOPs -> relanzar (idempotente).
T=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/tanda2/TOTAL; F7C=/root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic
touch $T/STOP; L=$(cat $T/lanza.pid); kill $L 2>/dev/null
FASE=A1; [ -f $T/A2/estado/run_manifest.json ] && FASE=A2
O=$(pgrep -f "[f]7_orq_v2.py --cola $T/$FASE"); touch $T/$FASE/estado/STOP
while [ -n "$O" ] && kill -0 $O 2>/dev/null; do sleep 5; done
rm -f $T/$FASE/estado/STOP $T/STOP
cd $F7C && setsid nohup bash lanza_total.sh >> $T/lanza_total.out 2>&1 < /dev/null &
sleep 10; echo "relanzado lanzador $(cat $T/lanza.pid) fase $FASE (orq viejo $O)"; tail -3 $T/$FASE/estado/orq.log
