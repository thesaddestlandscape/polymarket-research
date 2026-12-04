#!/bin/bash
# lanza_p2_adelantado_4dic.sh [PLAZO] (engineer F7 4-Dic, OK Javi «dale caña») -- wrapper NO sellado de P2 en paralelo a S1. Un unico wrapper (flock). Ejecuta el lanzador SELLADO lanza_camplio_p2_3dic.sh (verifica SELLO_C_AMPLIO_P2 + SELLO_PW),
# con C_AMPLIO_P2_PARES.json ya congelado por f7_p2_congela_adelantado_4dic.py (no espera a S1/INF). Al terminar escribe P2_FIN_4dic (rc + fecha): la cadena lanza_d3_tras_camplio_4dic.sh lo espera ademas de FIN_C_AMPLIO.
# Idempotencia frente a la llamada de lanza_camplio_3dic.sh (linea 73-74): si este wrapper sigue vivo, esa llamada sale con rc 6 ("otro P2 vivo"); si ya termino, el sellado repite todo con estado hecho (no re-simula). Solo simulacion, 0 ordenes.
set -u
PLAZO=${1:-2026-12-05T05:55:00Z}
F7C=$(cd "$(dirname "$0")" && pwd); P=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/c_amplio_3dic
ts(){ date -u +%FT%TZ; }
exec 7>$P/p2_wrapper.lock; flock -n 7 || { echo "otro wrapper P2 vivo"; exit 6; }
echo $$ > $P/p2_wrapper.pid; rm -f $P/P2_FIN_4dic
echo "$(ts) wrapper P2 inicio plazo $PLAZO pid $$" >> $P/p2_adelantado.log
bash $F7C/lanza_camplio_p2_3dic.sh $PLAZO >> $P/p2_adelantado.log 2>&1; rc=$?
echo "$(ts) lanza_camplio_p2 rc=$rc" >> $P/p2_adelantado.log
if [ $rc -ne 6 ]; then python3 -I -c "import json,sys; json.dump(dict(rc=int(sys.argv[1]), fin=sys.argv[2], complete=__import__('os').path.exists('$P/estado/P2_COMPLETE')), open('$P/P2_FIN_4dic.tmp','w'))" $rc "$(ts)" && mv $P/P2_FIN_4dic.tmp $P/P2_FIN_4dic; fi
rm -f $P/p2_wrapper.pid
exit $rc
