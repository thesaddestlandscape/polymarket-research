#!/bin/bash
# 2-Dic chief: al acabar el orquestador de F7 tanda1 (PID guardado), lo relanza una vez: idempotente (hechas.txt), solo rehace las FALLIDAS (puertas P1b 11:00/15:00Z ya esperadas en run_f7_dia.sh) y re-agrega.
Z=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7; P=$(cat $Z/tanda1.pid)
while kill -0 $P 2>/dev/null; do sleep 300; done
[ -f $Z/STOP ] && exit 0
echo "$(date -u +%FT%TZ) REINTENTO fallidas" >> $Z/tanda1.log; : > $Z/fallidas.txt
cd /root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic && exec ./f7_tanda1.sh
