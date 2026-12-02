#!/bin/bash
# regenera_tanda1_v2.sh (2-Dic, alpha-miner) -- correccion 1 del CONTRATO_DATOS_F7_TANDA2: regenera el resumen de tanda1 con f7_agrega_v2 (fail-closed, U* fijo,
# dias comunes, max-stat por fecha) en modo EXPLORA (sin ganadora). Ligero (~1-3 min, <3 GB) pero respeta las reglas: espera load5<=4, MemAvailable>=2,5 GB y ventana
# (nunca 06:00-09:30Z, puertas P1b 10:58-11:31 / 14:58-15:31, ni 21:50-02:30Z). Plazo: 2026-12-03T12:00Z. No toca nada de tanda1 (salidas con nombre propio).
set -u
Z=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7; F7C=/root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic
LOG=$Z/regenera_v2.log; echo $$ > $Z/regenera_v2.pid
ts(){ date -u +%FT%TZ; }
ok_ahora(){ h=$((10#$(date -u +%H%M))); { [ $h -ge 600 ] && [ $h -lt 930 ]; } && return 1; { [ $h -ge 1058 ] && [ $h -lt 1131 ]; } && return 1; { [ $h -ge 1458 ] && [ $h -lt 1531 ]; } && return 1
  { [ $h -ge 2150 ] || [ $h -lt 230 ]; } && return 1
  awk '{exit !($2 <= 4.0)}' /proc/loadavg || return 1
  awk '/MemAvailable/{exit !($2 >= 2500000)}' /proc/meminfo || return 1; return 0; }
corre(){ local tag=$1; shift
  ( ulimit -v 3000000; cd $F7C && nice -n 19 ionice -c3 timeout 1800 python3 -I -B f7_agrega_v2.py "$@" --out $Z/f7_tanda1_v2_$tag.json --md $Z/F7_TANDA1_V2_${tag^^}.md ) >> $LOG 2>&1
  local rc=$?; if [ -s $Z/f7_tanda1_v2_$tag.json ] && [ $Z/f7_tanda1_v2_$tag.json -nt $Z/regenera_v2.pid ]; then echo "$(ts) OK $tag rc=$rc" >> $LOG; else echo "$(ts) SIN_SALIDA_FRESCA $tag rc=$rc (ver arriba: ABORTA = fail-closed)" >> $LOG; fi; }
echo "$(ts) espera condiciones (load5<=4, Mem>=2,5 GB, ventana)" >> $LOG
until ok_ahora; do [ "$(date -u +%Y%m%d%H%M)" -ge 202612031200 ] && { echo "$(ts) PLAZO sin condiciones: NO corrido" >> $LOG; exit 2; }; sleep 120; done
echo "$(ts) INICIO" >> $LOG
corre explora_6d --modo explora --posthoc --celdas F7_K0_P1vW0H,F7_K30_P1vW0H
corre explora_6d_repeg --modo explora --celdas F7_K0_P1vW0H,F7_K30_P1vW0H,F7_K0_P1vW0H+REPEG250,F7_K0_P1vW0H+REPEG1000,F7_K30_P1vW0H+REPEG250,F7_K30_P1vW0H+REPEG1000
corre explora_dev_eng --modo explora --dias 2026-11-16,2026-11-17,2026-11-25 --celdas ENG_P1vW0H_sup,ENG_P1vW0H250_sup,F7_K0_P1vW0H,F7_K30_P1vW0H
corre aborta_esperado --modo decide --celdas F7_K0_P1vW0H,F7_K30_P1vW0H
echo "$(ts) FIN (el ultimo debe ABORTAR por A4: no existe gemela vigente_inf = prueba en real del fail-closed)" >> $LOG
