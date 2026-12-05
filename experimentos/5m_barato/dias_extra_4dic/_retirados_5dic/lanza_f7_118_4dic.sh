#!/bin/bash
# lanza_f7_118_4dic.sh (4-Dic, engineer; OK Javi): las 118 celdas F7 (manifest_tabla.json del buscador) en 24-N, 18-N, 16-N v3, 17-N v3 con run_f7_dia_v4.sh (excluir_ventanas_5m, raiz f4_dias_extra). Cola = cola_f7_118_4dic.txt (CELDA W ENV, reconstruida de tanda2/TOTAL/*/cola*.txt; (W,env) unico por celda).
# NO toca el lanzador vivo lanza_dias_extra_v2_4dic.sh: espera a que ESE lanzador cierre las units de cada dia (linea "DIA units:" en lanza_v2.log) y entonces corre las 118 de ese dia (24-N primero). Gate: .okv2_REGRESION (sim 25-N identica). cron_pesado lo llama run_f7_dia_v4 (1 por sim, sin anidar). Franja 06:00-09:30Z: rc 75 -> reintenta. STOP: touch $O/STOP_V2 (el mismo). Telegram por dia. Idempotente (hecho() + lock).
set -u
CP=/root/polymarket-research/scripts/cron_pesado.sh
AQ=$(cd "$(dirname "$0")" && pwd); O=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/l2v3; L1=$O/lanza_v2.log; LOG=$O/lanza_f7_118.log
exec 8>$O/lanza_f7_118.lock; flock -n 8 || { echo "otro lanzador f7_118 vivo"; exit 6; }; echo $$ > $O/lanza_f7_118.pid
. "$AQ/pasada_lib.sh"
ts(){ date -u +%FT%TZ; }; log(){ echo "$(ts) $*" >> $LOG; }; TG(){ /usr/bin/python3 -c 'import sys; sys.path.insert(0, "/root/polymarket-research"); from shadow_digest import enviar_telegram as e; e(sys.argv[1])' "$1" >/dev/null 2>&1; }
parar(){ [ -f $O/STOP_V2 ] && { log STOP_V2; TG "f7_118: STOP por fichero"; exit 0; }; }
franja(){ local h=$((10#$(date -u +%H%M))); [ $h -ge 600 ] && [ $h -lt 930 ]; }   # ronda 7: rc 75 en franja 06:00-09:30Z NO gasta intentos
UX=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4_dias_extra/f7/units; MOT=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4_dias_extra/motor
unit_ok(){ local f; f=$(ls $MOT/$1/*_inf/frec_$2.json 2>/dev/null | head -1); [ -n "$f" ] && [ -s $UX/$1_$2.pkl ] && [ $UX/$1_$2.pkl -nt "$f" ]; }   # cron_pesado da rc 0 aunque OMITA el trabajo: se verifica el fichero (existe, no vacio, mas nuevo que frec_DIA.json)
genera_unit(){ local c=$1 d=$2 lg=$3 i; for i in 1 2 3; do unit_ok $c $d && return 0; parar; $CP bash -c "ulimit -v 3500000; cd $AQ; nice -n 19 ionice -c3 python3 -I -B f7_units_v4.py $c $d" < /dev/null >> $lg 2>&1; unit_ok $c $d && return 0; sleep 120; done; return 1; }
n=$(wc -l < $AQ/cola_f7_118_4dic.txt); [ "$n" = 118 ] || { log "cola != 118 ($n)"; exit 1; }
CR=B_W1_K6R_on_G250_W0_c8_ninguno_L030_dup0   # celda deep (F7_DEEP_V2=250,1000), K6R on G250 W0 L030; peso igual en el ranking (9 celdas deep)
CRW=$(grep "^$CR " $AQ/cola_f7_118_4dic.txt | awk '{print $2}'); CRE=$(grep "^$CR " $AQ/cola_f7_118_4dic.txt | cut -d' ' -f3-)
B7=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov
rm -f $O/FIN_F7_118; log "arranque f7_118"; TG "f7_118 dias extra: preparado (espera units C AMPLIO/P2 de cada dia)"   # centinelas con PASS_ID (pasada_lib.sh): .okv2 solo con 0 sims y 0 units fallidas, si no .fallo; solo valen con PASS == PASS_ACTUAL y UP == PASS_ACTUAL
# REGRESION F7 (una vez, idempotente .okv2_F7REG): celda deep de 25-N con run_f7_dia_v4 (F7_SIN_EXCLUIR=1) + f7_units_v4 vs sellada de tanda2. Difiere -> STOP_V2 (para ambos lanzadores) + Telegram.
while [ ! -f $O/.okv2_REGRESION ]; do parar; sleep 120; done
if [ ! -f $O/.okv2_F7REG ]; then
  i=0; while :; do parar; F7_SIN_EXCLUIR=1 bash $AQ/run_f7_dia_v4.sh $CR 2026-11-25 $CRW $CRE < /dev/null >> $O/regresion_f7_sim.log 2>&1; rc=$?; [ $rc = 75 ] || { break; }; franja || { i=$((i+1)); [ $i -ge 40 ] && break; }; sleep 300; done
  [ $rc = 0 ] && { genera_unit $CR 2026-11-25 $O/regresion_f7_sim.log; rc=$?; }
  if [ $rc = 0 ] && python3 -I $AQ/compara_regresion_f7_v2.py $CR > $O/regresion_f7_25n.json 2>&1; then touch $O/.okv2_F7REG; log "REGRESION F7 25-N IDENTICA ($CR)"; TG "f7_118: regresion F7 deep 25-N byte a byte OK"
  else touch $O/STOP_V2; log "REGRESION F7 DIFIERE/FALLA rc=$rc: STOP_V2"; TG "f7_118: REGRESION F7 25-N DIFIERE o falla (rc=$rc, ver $O/regresion_f7_25n.json). STOP de los lanzadores de dias extra"; exit 1; fi
fi
for d in 2026-11-24 2026-11-18 2026-11-16 2026-11-17; do
  while ! sello_vigente $O/.fin_V2UNITS_$d; do sello_vigente $O/.fallo_V2UNITS_$d && continue 2; parar; sleep 300; done; PA=$(sello_campo $O/.fin_V2UNITS_$d PASS)   # upstream de la pasada ACTUAL (sims S1/P2 fallidas: este dia no corre); PA = pasada con la que se construye este dia
  rm -f $O/.okv2_UNITS118_$d $O/.fallo_UNITS118_$d
  [ -f $O/.okv2_REGRESION ] || { log "sin REGRESION OK: no se simula"; TG "f7_118: sin regresion OK, paro"; exit 1; }
  sed -i "/ $d /d" $O/units118_fallidas.txt 2>/dev/null   # ronda 8: las fallidas de ESTE dia se limpian al empezar su pasada (no quedan "para siempre"); si siguen fallando se reescriben
  hechas=0; fall=0
  while read -r c w envs; do
    i=0; while :; do parar; bash $AQ/run_f7_dia_v4.sh $c $d $w $envs < /dev/null >> $O/units118_$d.log 2>&1; rc=$?; [ $rc = 75 ] || { break; }; franja || { i=$((i+1)); [ $i -ge 40 ] && break; }; sleep 300; done
    if [ $rc = 0 ]; then hechas=$((hechas+1)); else fall=$((fall+1)); echo "$c $d rc=$rc" >> $O/units118_fallidas.txt; fi
    [ $(( (hechas+fall) % 20 )) = 0 ] && TG "f7_118 $d: $hechas hechas, $fall fallidas de 118"
  done < $AQ/cola_f7_118_4dic.txt
  # agregador de units (copia versionada f7_units_v4.py): tras las 118 del dia, una unit por celda (idempotente: la cache de AG.carga se salta si es mas nueva que frec_DIA.json)
  nu=0; nf=0
  while read -r c w envs; do parar
    if genera_unit $c $d $O/units_agrega_$d.log; then nu=$((nu+1)); else nf=$((nf+1)); echo "$c $d units" >> $O/units118_fallidas.txt; fi
  done < $AQ/cola_f7_118_4dic.txt
  if [ $fall = 0 ] && [ $nf = 0 ] && [ $nu = 118 ]; then sello_escribe $O/.okv2_UNITS118_$d $PA $PA; else sello_escribe $O/.fallo_UNITS118_$d $PA $PA; TG "f7_118 $d: $fall sims y $nf units FALLIDAS (ver $O/units118_fallidas.txt): zonas/carteras NO correran este dia"; fi
  log "$d units pkl: $nu hechas $nf fallidas (f4_dias_extra/f7/units)"; TG "f7_118 $d units pkl: $nu/118 (fallidas $nf)"
  log "$d f7_118: $hechas hechas $fall fallidas"; TG "f7_118 $d fin: $hechas/118 (fallidas $fall)"
done
log FIN_F7_118; TG "f7_118 FIN"; touch $O/FIN_F7_118; rm -f $O/lanza_f7_118.pid
