#!/bin/bash
# f7_tanda1.sh -- F7 TANDA 1 (2-Dic, alpha-miner): ORQUESTADOR UNICO. Corre por orden de valor los dias-simulacion (cada uno con run_f7_dia.sh -> cron_pesado.sh; espera semaforo LIBRE y ventana: nunca 06:00-09:15Z ni 21:50-02:30Z),
# agrega al acabar el NUCLEO (10 jobs) y al final (f7_agrega + f7_placebo + f7_tabla) -> f4/f7/F7_TANDA1_{NUCLEO,}_RESUMEN.md + JSON. Idempotente (f4/f7/hechas.txt). Parada: touch f4/f7/STOP o kill -- -PGID (f4/f7/tanda1.pid). Plazo 2026-12-05T06:00Z.
set -u
F4=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4; Z=$F4/f7; F7C=/root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic
LOG=$Z/tanda1.log; echo $$ > $Z/tanda1.pid; touch $Z/hechas.txt $Z/fallidas.txt
ts(){ date -u +%FT%TZ; }
W0H="F4_MODE=pcp F4_G250=1 F4_HOLD=1000 F4_UP=vigente_sup"; DEEP="F7_DEEP=250,1000"
DIAS6="2026-11-17 2026-11-25 2026-11-16 2026-11-26 2026-11-27 2026-11-28"
sh_(){ python3 -c "print(int((-1)**$1*(60+($1*67)%540)))"; }
NUC=(); RESTO=()
NUC+=("F7_K0_P1vW0H 2026-11-16 0 F7_KSEM=K6R $W0H $DEEP")
for d in $DIAS6; do NUC+=("F7_K30_P1vW0H $d 0 F7_KSEM=K6R30 $W0H $DEEP"); done
for d in 2026-11-26 2026-11-27 2026-11-28; do NUC+=("F7_K0_P1vW0H $d 0 F7_KSEM=K6R $W0H $DEEP"); done
for d in 2026-11-17 2026-11-25; do RESTO+=("F7_K0_P1vW0H $d 0 F7_KSEM=K6R $W0H $DEEP"); done
RESTO+=("PCF7_K30_P1vW0H_s0 2026-11-16 0 F7_KSEM=K6R30 $W0H F4_PL2_SHIFT_S=0")
for i in 1 2 3 4 5 6 7 8; do s=$(sh_ $i); for d in $DIAS6; do RESTO+=("PCF7_K30_P1vW0H_s$i $d 0 F7_KSEM=K6R30 $W0H F4_PL2_SHIFT_S=$s"); done; done
for d in $DIAS6; do RESTO+=("F7_K30_P1vW0 $d 0 F7_KSEM=K6R30 F4_MODE=pcp F4_UP=vigente_sup"); done
corre(){ local l="$1"
  [ -f $Z/STOP ] && { echo "$(ts) STOP" >> $LOG; return 9; }
  [ "$(date -u +%Y%m%d%H%M)" -ge 202612050600 ] && { echo "$(ts) FIN plazo" >> $LOG; return 9; }
  grep -qxF "$l" $Z/hechas.txt && return 0
  echo "$(ts) INICIO $l" >> $LOG
  if $F7C/run_f7_dia.sh $l >> $LOG 2>&1; then echo "$l" >> $Z/hechas.txt; echo "$(ts) HECHA $l" >> $LOG; else echo "$l" >> $Z/fallidas.txt; echo "$(ts) FALLIDA $l" >> $LOG; fi; return 0; }
agrega(){ local tag=$1
  ( ulimit -v 3500000; cd $F7C
    nice -n 19 ionice -c3 timeout 3600 python3 -I -B f7_agrega.py --out $Z/f7_$tag.json >> $LOG 2>&1
    nice -n 19 ionice -c3 timeout 3600 python3 -I -B f7_placebo.py F7_K30_P1vW0H --out $Z/f7_placebo_$tag.json > $Z/.placebo_$tag.md 2>> $LOG
    { echo "# F7 $tag - resumen automatico $(ts) (EXPLORATORIO hasta revision del validador; prereg f4/f7/PREREG_F7_2dic.md + ADENDA1)"; echo; echo '```'; python3 -I -B f7_tabla.py $Z/f7_$tag.json --meta; echo '```'; echo; cat $Z/.placebo_$tag.md; } > $Z/F7_${tag^^}_RESUMEN.md 2>> $LOG )
  echo "$(ts) AGREGADO $tag -> $Z/F7_${tag^^}_RESUMEN.md" >> $LOG; }
echo "$(ts) TANDA1 inicio: nucleo ${#NUC[@]} + resto ${#RESTO[@]} jobs" >> $LOG
for l in "${NUC[@]}"; do corre "$l" || { agrega tanda1_parcial; exit 0; }; done
agrega tanda1_nucleo
for l in "${RESTO[@]}"; do corre "$l" || { agrega tanda1_parcial; exit 0; }; done
agrega tanda1
echo "$(ts) TANDA1 fin" >> $LOG
