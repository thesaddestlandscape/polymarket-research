#!/bin/bash
# cola_f7.sh -- F7 (2-Dic, alpha-miner): cola idempotente de dias-simulacion. Lee f4/f7/cola.txt (una linea = CELDA DIA W [ENV=VAL ...]); hechas en f4/f7/hechas.txt (clave = linea completa).
# Nunca 06:00-09:15Z ni 22:00-02:30Z (motor). Un job a la vez (cron_pesado). Para con f4/f7/STOP o al llegar a 2026-12-04T10:00Z. Se pueden anadir lineas a cola.txt en caliente.
set -u
F4=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4; Z=$F4/f7; F7C=/root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic
LOG=$Z/cola_f7.log; echo $$ > $Z/cola_f7.pid; touch $Z/cola.txt $Z/hechas.txt $Z/fallidas.txt
ts(){ date -u +%FT%TZ; }
ventana_ok(){ h=$((10#$(date -u +%H%M))); if { [ $h -ge 600 ] && [ $h -lt 915 ]; } || [ $h -ge 2200 ] || [ $h -lt 230 ]; then return 1; fi; return 0; }
while :; do
  [ -f $Z/STOP ] && { echo "$(ts) STOP" >> $LOG; exit 0; }
  [ "$(date -u +%Y%m%d%H%M)" -ge 202612041000 ] && { echo "$(ts) FIN plazo" >> $LOG; exit 0; }
  linea=""; while IFS= read -r l; do [ -z "$l" ] && continue; case "$l" in \#*) continue;; esac; grep -qxF "$l" $Z/hechas.txt && continue; grep -qxF "$l" $Z/fallidas.txt && continue; linea="$l"; break; done < $Z/cola.txt
  if [ -z "$linea" ]; then sleep 60; continue; fi
  while ! ventana_ok; do echo "$(ts) espera ventana" >> $LOG; sleep 300; done
  echo "$(ts) INICIO $linea" >> $LOG
  if $F7C/run_f7_dia.sh $linea >> $LOG 2>&1; then echo "$linea" >> $Z/hechas.txt; echo "$(ts) HECHA $linea" >> $LOG; else echo "$linea" >> $Z/fallidas.txt; echo "$(ts) FALLIDA $linea" >> $LOG; fi
done
