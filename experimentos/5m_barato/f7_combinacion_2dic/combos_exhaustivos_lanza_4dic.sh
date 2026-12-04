#!/bin/bash
# combos_exhaustivos_lanza_4dic.sh (alpha-miner, 4-Dic) -- cadena LIGERA de COMBOS_EXHAUSTIVOS_4dic: extrae -> valida -> etiquetas -> busca -> informe.
# Solo lectura de f4/f7/units (+ data/prices); escribe solo en $Z/c_amplio_3dic/ (COMBOS_EXHAUSTIVOS_4dic.json/.md, combos_exhaustivos_4dic/). 0 sims, 0 ordenes, 0 red.
# Puerta LITERAL del brief en cada paso (la comprueban los .py): nunca 06:00-09:30Z, nunca con load5 > 4, nunca con MemAvailable < 2,5 GB.
#   Si la puerta se cierra a mitad (rc=4) se espera y se reintenta el paso (extrae es idempotente: cache por celda-dia) hasta el DEADLINE (epoch, arg 1).
# Recursos: ulimit -v 3000000, nice -n 19, ionice -c3, BLAS a 1 hilo. Medido en sintetico: <300 MB; estimado real: ~1 nucleo 20-30 min.
# Uso:  bash combos_exhaustivos_lanza_4dic.sh <deadline_epoch>      (p. ej. $(date -d '2026-12-04 18:00Z' +%s))
# Saltarse la puerta de carga (load5 > 4 casi permanente en esta maquina) es decision del chief/Javi, no de este lanzador.
set -u
D=/root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic
OUT=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/c_amplio_3dic/combos_exhaustivos_4dic
LOG=$OUT/lanza.log
DEADLINE=${1:?uso: $0 <deadline_epoch>}
mkdir -p "$OUT"
ulimit -v 3000000
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
cd "$D" || exit 2
corre() {   # $1 = paso; reintenta mientras el paso devuelva 4 (puerta cerrada) y no venza el plazo
  local rc
  while :; do
    echo "$(date -u +%FT%TZ) INICIO $1" >> "$LOG"
    if [ "$1" = informe ]; then nice -n 19 ionice -c3 python3 -I -B combos_exhaustivos_informe_4dic.py >> "$LOG" 2>&1; rc=$?
    else nice -n 19 ionice -c3 python3 -I -B combos_exhaustivos_4dic.py "$1" >> "$LOG" 2>&1; rc=$?; fi
    echo "$(date -u +%FT%TZ) FIN $1 rc=$rc" >> "$LOG"
    [ $rc -ne 4 ] && return $rc
    [ "$(date +%s)" -ge "$DEADLINE" ] && { echo "$(date -u +%FT%TZ) DEADLINE con la puerta cerrada en $1" >> "$LOG"; return 3; }
    sleep 120
  done
}
for p in extrae valida etiquetas busca informe; do
  corre "$p" || { echo "$(date -u +%FT%TZ) CADENA PARADA en $p" >> "$LOG"; exit 1; }
done
echo "$(date -u +%FT%TZ) CADENA COMPLETE" >> "$LOG"
