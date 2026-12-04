#!/bin/bash
# 2-Dic chief: el cron nulo_inc 09:20Z queda pausado mientras corre F7 tanda1 (+ su reintento). Al no quedar ni orquestador ni reintento, lo restaura.
Z=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7
while kill -0 $(cat $Z/reintento.pid) 2>/dev/null || pgrep -f "[f]7_tanda1.sh" >/dev/null; do sleep 600; done
crontab -l | sed 's|^#PAUSA_F7_0920_2dic ||' | crontab - && echo "$(date -u +%FT%TZ) nulo_inc 09:20 RESTAURADO (F7 tanda1 acabada)" >> $Z/tanda1.log
