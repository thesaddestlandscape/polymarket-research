#!/bin/bash
# lanza_units_camplio_4dic.sh (4-Dic, engineer; OK Javi): hermano idempotente de lanza_dias_extra_v2 (NO lo toca). Por cada dia (24,18,16v3,17v3), cuando lanza_v2.log dice "DIA units:" (las 45 sims S1/P2 hechas), genera con f7_units_v4 la unit de cada celda S1/P2 (35+10) en f4_dias_extra/f7/units y escribe .okv2_UNITS_CAMPLIO_DIA. cron_pesado sin anidar, STOP_V2, franja via cron_pesado/ulimit (carga ligera <3 min/unit). Telegram por dia.
set -u
AQ=$(cd "$(dirname "$0")" && pwd); O=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/l2v3; E=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/c_amplio_3dic/estado; CP=/root/polymarket-research/scripts/cron_pesado.sh; LOG=$O/lanza_units_camplio.log
exec 6>$O/lanza_units_camplio.lock; flock -n 6 || { echo "otro vivo"; exit 6; }
ts(){ date -u +%FT%TZ; }; log(){ echo "$(ts) $*" >> $LOG; }; TG(){ /usr/bin/python3 -c 'import sys; sys.path.insert(0, "/root/polymarket-research"); from shadow_digest import enviar_telegram as e; e(sys.argv[1])' "$1" >/dev/null 2>&1; }
parar(){ [ -f $O/STOP_V2 ] && { log STOP_V2; exit 0; }; }
franja(){ local h=$((10#$(date -u +%H%M))); [ $h -ge 600 ] && [ $h -lt 930 ]; }   # ronda 7: rc 75 en franja 06:00-09:30Z NO gasta intentos
UX=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4_dias_extra/f7/units; MOT=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4_dias_extra/motor
unit_ok(){ local f; f=$(ls $MOT/$1/*_inf/frec_$2.json 2>/dev/null | head -1); [ -n "$f" ] && [ -s $UX/$1_$2.pkl ] && [ $UX/$1_$2.pkl -nt "$f" ]; }   # cron_pesado da rc 0 aunque OMITA el trabajo: se verifica el fichero (existe, no vacio, mas nuevo que frec_DIA.json)
genera_unit(){ local c=$1 d=$2 lg=$3 i; for i in 1 2 3; do unit_ok $c $d && return 0; parar; $CP bash -c "ulimit -v 3500000; cd $AQ; nice -n 19 ionice -c3 python3 -I -B f7_units_v4.py $c $d" < /dev/null >> $lg 2>&1; unit_ok $c $d && return 0; sleep 120; done; return 1; }
CEL=$(mktemp); awk '$2=="2026-11-17"{print $1}' $E/cola_S1.txt $E/cola_P2.txt > $CEL; [ "$(wc -l < $CEL)" = 45 ] || { log "plantilla != 45"; exit 1; }
log arranque
for d in 2026-11-24 2026-11-18 2026-11-16 2026-11-17; do
  [ -f $O/.okv2_UNITS_CAMPLIO_$d ] && continue
  while ! grep -q "$d units:" $O/lanza_v2.log 2>/dev/null; do parar; sleep 300; done
  n=0; f=0
  while read -r c; do parar
    if genera_unit $c $d $O/units_camplio_$d.log; then n=$((n+1)); else f=$((f+1)); echo "$c $d camplio-units" >> $O/units_camplio_fallidas.txt; fi
  done < $CEL
  log "$d units C AMPLIO: $n hechas $f fallidas de 45"; [ $f = 0 ] && touch $O/.okv2_UNITS_CAMPLIO_$d; TG "dias_extra $d units C AMPLIO (S1/P2): $n/45 (fallidas $f)$([ $f = 0 ] || echo ' -> carteras NO correran; ver units_camplio_fallidas.txt')"
done
log FIN; rm -f $CEL
