#!/bin/bash
# suelo_lote.sh DIA... -- mide suelo por ventana (suelo_por_ventana_dia.py) dia a dia; idempotente (salta si existe suelo_ventana_DIA.json). Solo lee; fuera de 06:00-09:30Z.
AQUI=$(cd "$(dirname "$0")" && pwd); O=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/l2v3
for d in "$@"; do
  [ -s "$O/suelo_ventana_$d.json" ] && { echo "$(date -u +%FT%TZ) $d ya hecho"; continue; }
  h=$((10#$(date -u +%H%M))); while [ $h -ge 600 ] && [ $h -lt 930 ]; do sleep 300; h=$((10#$(date -u +%H%M))); done
  echo "$(date -u +%FT%TZ) $d INICIO"; ( ulimit -v 2500000; nice -n 19 ionice -c3 python3 -I -B "$AQUI/suelo_por_ventana_dia.py" "$d" ) && echo "$(date -u +%FT%TZ) $d OK" || echo "$(date -u +%FT%TZ) $d FALLO"
done; echo "$(date -u +%FT%TZ) FIN_LOTE"
