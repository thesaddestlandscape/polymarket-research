#!/bin/bash
# lanza_dias_extra_4dic.sh (4-Dic, engineer; PREPARADO, NO LANZADO). Cola de dias extra: 24-N -> 18-N -> 16-N -> 17-N (re-extraer ultimo fichero 22:20-24:00) -> 15-N -> 05..14-N (solo con ventanas lo medidas).
# Etapas por dia (cada una = UN cron_pesado, nunca anidado; el lanzador NO va dentro de cron_pesado): E = r5b_extrae_v3.sh (libro5_ms, 3 carpetas) ; R5 = r5_l2_v3.py DIA _v3 (salida r5_*_DIA_v3.pkl, NO pisa los sellados) ; U = units F7 + C AMPLIO + P2: BLOCKED (ver nota).
# Requisitos de entrada por dia: R5 necesita r1_ev_DIA.pkl (existe para 16,17,18,24,25,26..; NO para 15-N ni 05..14-N: exigen S1 cinta, S2 motor, S3 r1 de run_confirma_dia.sh antes -> el lanzador lo marca BLOCKED_ENTRADAS y sigue).
# Franja 06:00-09:30Z prohibida (espera). Salidas en el volumen HC (ms2ref/l2v3). Telegram en cada hito. Idempotente: salta etapas con sello .ok_DIA_ETAPA. Para: touch $O/STOP.
# U (units/C AMPLIO/P2) BLOCKED: run_f7_dia_v3.sh rechaza dias fuera de DEV/EVAL (rc 4) y el buscador/CE tienen DEV cableado; ampliar exige decision del chief (ver ENGINEER_DIAS_EXTRA_4dic.md). El buscador v3 de esta carpeta ya admite BUSC_DEV/BUSC_PARTIAL.
set -u
AQUI=$(cd "$(dirname "$0")" && pwd); H=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref; O=$H/l2v3; CP=/root/polymarket-research/scripts/cron_pesado.sh
mkdir -p $O; exec 9>$O/lanza_dias_extra.lock; flock -n 9 || { echo "otro lanzador vivo"; exit 6; }; echo $$ > $O/lanza_dias_extra.pid; LOG=$O/lanza_dias_extra.log
ts(){ date -u +%FT%TZ; }; log(){ echo "$(ts) $*" >> $LOG; }
TG(){ /usr/bin/python3 -c 'import sys; sys.path.insert(0, "/root/polymarket-research"); from shadow_digest import enviar_telegram as e; e(sys.argv[1])' "$1" >/dev/null 2>&1; }
espera(){ while :; do h=$((10#$(date -u +%H%M))); { [ $h -ge 600 ] && [ $h -lt 930 ]; } || break; sleep 300; done; }
DIAS=${DIAS:-"2026-11-24 2026-11-18 2026-11-16 2026-11-17 2026-11-15 2026-11-14 2026-11-13 2026-11-12 2026-11-11 2026-11-10 2026-11-09 2026-11-08 2026-11-07 2026-11-06 2026-11-05"}
etapa(){ local d=$1 e=$2; shift 2; [ -f $O/.ok_${d}_$e ] && { log "$d $e ya hecho"; return 0; }; [ -f $O/STOP ] && { log STOP; exit 0; }; espera; log "$d $e INICIO"
  if $CP bash -c "$*" >> $O/etapa_${d}_$e.log 2>&1; then touch $O/.ok_${d}_$e; log "$d $e OK"; TG "dias_extra $d $e OK"; return 0; else log "$d $e FALLO"; TG "dias_extra $d $e FALLO (ver $O/etapa_${d}_$e.log)"; return 1; fi; }
TG "dias_extra_4dic arrancado ($DIAS)"
for d in $DIAS; do
  if [ "$d" \< "2026-11-16" ]; then   # 15-N y 05..14-N: solo si el suelo medido tiene ventanas lo y existen las entradas del motor
    [ -s $O/suelo_ventana_$d.json ] || { log "$d BLOCKED: sin suelo_ventana (correr suelo_lote.sh)"; continue; }
    [ -s $H/r1_ev_$d.pkl ] || { log "$d BLOCKED_ENTRADAS: falta r1_ev ($d necesita S1 cinta, S2 motor, S3 r1: run_confirma_dia.sh)"; TG "dias_extra $d BLOCKED_ENTRADAS (r1/motor/cinta)"; continue; }
  fi
  etapa $d E "ulimit -v 3000000; export L2D=$O; DIA=$d nice -n 19 ionice -c3 bash $AQUI/r5b_extrae_v3.sh $d" || continue
  grep -q '"estado": "COMPLETE"' $O/cobertura_$d.json || { log "$d cobertura PARTIAL: ver $O/cobertura_$d.json (se continua con las ventanas excluidas informadas)"; TG "dias_extra $d cobertura PARTIAL"; }
  etapa $d R5 "ulimit -v 8000000; cd $H; R5_L2D=$O/ nice -n 19 ionice -c3 python3 -I -B -u $AQUI/r5_l2_v3.py $d _v3" || continue
  log "$d U BLOCKED (units/C AMPLIO/P2: guardas DEV/EVAL cableadas; decision chief)"
done
log FIN_LOTE; TG "dias_extra_4dic FIN (ver $LOG)"; rm -f $O/lanza_dias_extra.pid
