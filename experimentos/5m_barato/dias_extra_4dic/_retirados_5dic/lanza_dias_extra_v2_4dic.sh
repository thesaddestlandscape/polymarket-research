#!/bin/bash
# lanza_dias_extra_v2_4dic.sh (4-Dic, engineer; OK Javi). Fase 0 (hecha, ligera): extraccion v3 24-N,18-N,16-N,17-N,25-N (r5b_extrae_v3.sh; cobertura COMPLETE). Fase 1 (ahora): r5_l2_v3 de 25,24,18,16,17 en cron_pesado + enlaza_alt + REGRESION 25-N (r5 sha + 1 sim S1 con F7_SIN_EXCLUIR=1 vs sellada): si difiere -> STOP, no se simula nada mas.
# Fase 2: espera Z/FIN_CADENA (sin fecha tope) y encola units (S1/C AMPLIO 35 celdas + P2 10 celdas por dia; plantilla = dia 2026-11-17 de cola_S1/cola_P2) para 24-N, 18-N, 16-N(v3), 17-N(v3) con run_f7_dia_v4.sh (raiz f4_dias_extra, excluir_ventanas_5m). cron_pesado NO anidado (el lanzador va fuera; run_f7_dia_v4 llama a cron_pesado una vez por sim).
# Franja 06:00-09:30Z: espera (r5) / rc 75 de f7_ventana (sims) -> reintenta. STOP: touch $O/STOP_V2. Telegram por hito. Idempotente (sellos .okv2_*, hecho() de run_f7_dia_v4). PENDIENTE (no encolado): F7 118 celdas (unidades de tanda1/2 con runners propios): ver ENGINEER_DIAS_EXTRA_4dic.md.
set -u
AQ=$(cd "$(dirname "$0")" && pwd); F=/root/polymarket-research-datalogs/exp5bis_27nov/paso3; H=$F/sesgo_motor_29nov/ms2ref; O=$H/l2v3; P=$F/frecuencia_30nov/f4/f7/c_amplio_3dic; E=$P/estado; CP=/root/polymarket-research/scripts/cron_pesado.sh
exec 9>$O/lanza_v2.lock; flock -n 9 || { echo "otro lanzador v2 vivo"; exit 6; }; echo $$ > $O/lanza_v2.pid; LOG=$O/lanza_v2.log
. "$AQ/pasada_lib.sh"
ts(){ date -u +%FT%TZ; }; log(){ echo "$(ts) $*" >> $LOG; }; TG(){ /usr/bin/python3 -c 'import sys; sys.path.insert(0, "/root/polymarket-research"); from shadow_digest import enviar_telegram as e; e(sys.argv[1])' "$1" >/dev/null 2>&1; }
parar(){ [ -f $O/STOP_V2 ] && { log STOP_V2; TG "dias_extra v2: STOP por fichero"; exit 0; }; }
franja(){ local h=$((10#$(date -u +%H%M))); [ $h -ge 600 ] && [ $h -lt 930 ]; }   # ronda 7: rc 75 en franja no gasta intentos
espera(){ while :; do h=$((10#$(date -u +%H%M))); { [ $h -ge 600 ] && [ $h -lt 930 ]; } || break; parar; sleep 300; done; }
rm -f $O/FIN_V2; PASS_ID=$(pasada_nueva) || { echo "no puedo escribir PASS_ACTUAL"; exit 1; }   # mecanismo 2: ID de pasada; los centinelas de pasadas viejas no se borran: simplemente no valen (sello PASS != PASS_ACTUAL)
log "arranque v2 PASS=$PASS_ID"; TG "dias_extra v2 arrancado (fase 1: r5_l2_v3 + regresion 25-N; fase 2 tras FIN_CADENA)"
for d in 2026-11-25 2026-11-24 2026-11-18 2026-11-16 2026-11-17; do
  parar; [ -f $O/.okv2_R5_$d ] || { espera; log "$d R5 INICIO"
    $CP bash -c "ulimit -v 8000000; cd $H; R5_L2D=$O/ nice -n 19 ionice -c3 python3 -I -B -u $AQ/r5_l2_v3.py $d _v3" >> $O/etapa_v2_R5_$d.log 2>&1 && [ -s $H/r5_l2_${d}_v3.pkl ] && [ $H/r5_l2_${d}_v3.pkl -nt $O/cobertura_$d.json ] && { touch $O/.okv2_R5_$d; log "$d R5 OK"; TG "dias_extra $d r5_l2_v3 OK"; } || { log "$d R5 FALLO"; TG "dias_extra $d r5_l2_v3 FALLO"; exit 1; }; }
  bash $AQ/enlaza_alt.sh $d
done
CR="B_W1_K6R30_on_sinG_W0_c8_F1_vigente_dup0"; ARGS="F7_KSEM=K6R30 F4_MODE=pcp F4_UP=vigente_sup K6R_F=F1 F7_MAX_VIVAS=8 F7_SLUG_CAP=1 F7_BANDA_EJEC=1"
if [ ! -f $O/.okv2_REGRESION ]; then
  i=0; while :; do parar; F7_SIN_EXCLUIR=1 bash $AQ/run_f7_dia_v4.sh $CR 2026-11-25 0 $ARGS >> $O/regresion_sim.log 2>&1; rc=$?; [ $rc = 0 ] && break; [ $rc = 75 ] || { log "regresion sim rc=$rc"; TG "dias_extra REGRESION sim rc=$rc"; exit 1; }; franja || { i=$((i+1)); [ $i -ge 40 ] && break; }; sleep 300; done
  if python3 -I $AQ/compara_regresion_25n.py $CR > $O/regresion_25n.json 2>&1; then touch $O/.okv2_REGRESION; log "REGRESION 25-N IDENTICA"; TG "dias_extra: REGRESION 25-N byte a byte OK"; else log "REGRESION DIFIERE"; TG "dias_extra: REGRESION 25-N DIFIERE (ver $O/regresion_25n.json). STOP"; exit 1; fi
fi
log "espero $P/FIN_CADENA"; while [ ! -f $P/FIN_CADENA ]; do parar; sleep 300; done; log "FIN_CADENA visto"; TG "dias_extra: FIN_CADENA visto, arrancan units de dias extra"
CELDAS=$(mktemp); trap 'rm -f $CELDAS' EXIT; awk '$2=="2026-11-17"' $E/cola_S1.txt $E/cola_P2.txt > $CELDAS; n=$(wc -l < $CELDAS); log "plantilla $n celdas/dia"
for d in 2026-11-24 2026-11-18 2026-11-16 2026-11-17; do
  hechas=0; fall=0; rm -f $O/.fin_V2UNITS_$d $O/.fallo_V2UNITS_$d   # centinelas del dia (.fin_/.fallo_V2UNITS_DIA) con PASS_ID dentro; se rehacen aqui; .fin solo con 0 sims fallidas, si no .fallo; los consumidores solo miran centinelas de la pasada actual
  while read -r c _ w envs; do
    i=0; while :; do parar; bash $AQ/run_f7_dia_v4.sh $c $d $w $envs < /dev/null >> $O/units_$d.log 2>&1; rc=$?; [ $rc = 75 ] || { break; }; franja || { i=$((i+1)); [ $i -ge 40 ] && break; }; sleep 300; done
    if [ $rc = 0 ]; then hechas=$((hechas+1)); else fall=$((fall+1)); echo "$c $d rc=$rc" >> $O/units_fallidas.txt; fi
    [ $(( (hechas+fall) % 15 )) = 0 ] && TG "dias_extra $d: $hechas hechas, $fall fallidas de $n"
  done < $CELDAS
  if [ $fall = 0 ]; then sello_escribe $O/.fin_V2UNITS_$d $PASS_ID; else sello_escribe $O/.fallo_V2UNITS_$d $PASS_ID; fi; log "$d units: $hechas hechas $fall fallidas de $n"; TG "dias_extra $d units fin: $hechas/$n (fallidas $fall)$([ $fall = 0 ] || echo ' -> .fallo_V2UNITS: los consumidores NO correran este dia')"
done
log FIN_V2; TG "dias_extra v2 FIN (ver $LOG)"; touch $O/FIN_V2; rm -f $O/lanza_v2.pid
