#!/bin/bash
# f7_b1_espera.sh (engineer 3-Dic) -- B1 PREPARADO, NO LANZADO. Espera (1) FIN_BC/FIN de C, (2) que no haya otra cola F7 viva (lanza_total_v2 y, salvo F7_B1_SIN_ESPERA_BTC=1, lanza_f7_btc), genera la cola (f7_b1_plan.py) y corre la re-sim pareada 18/24-N con f7_b1_orq.py (cola pesada con cron_pesado dentro del runner; nunca 06:00-09:15Z: lo garantiza f7_ventana).
# Por defecto NO espera a F7-BTC (B1 arranca justo tras C, sondeo de 5 s para ganar la carrera al sondeo de 300 s de lanza_f7_btc.sh). NO hay garantia de orden en cron_pesado (flock sin FIFO): un job de F7-BTC puede intercalarse entre dia-sims de B1. Garantia total solo si lanza_f7_btc.sh espera $W/B1/FIN_B1 (marcador que este script escribe SIEMPRE al acabar); no instalado (BTC sellado). Lanzar POR RUTA con PID guardado (setsid nohup bash RUTA >/dev/null 2>&1 < /dev/null &); parar: kill $(cat $W/B1/espera_b1.pid). Caducidad F7_B1_PLAZO (def. 2026-12-04T10:00:00Z, antes del FREEZE).
set -u
W=${F7_B1_W:-/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/tanda2/TOTAL}
F7C=$(cd "$(dirname "$0")" && pwd); B=$W/B1; mkdir -p $B; echo $$ > $B/espera_b1.pid; LOG=$B/espera_b1.log
PLAZO=${F7_B1_PLAZO:-2026-12-04T11:30:00Z}; SL=${F7_B1_SLEEP:-5}; MINGB=${F7_B1_MIN_GB:-12}
ts(){ date -u +%FT%TZ; }; log(){ echo "$(ts) $*" >> $LOG; }
aviso(){ log "AVISO: $1"; [ -n "${F7_B1_SOLO_LOG:-}" ] && return 0; python3 -I -B -c "import sys; sys.path.insert(0,'/root/polymarket-research'); from shadow_digest import enviar_telegram; enviar_telegram(sys.argv[1])" "$1" >> $LOG 2>&1; }
pl(){ echo $PLAZO | tr -d ':TZ-' | cut -c1-12; }
vencido(){ [ "$(date -u +%Y%m%d%H%M)" -ge "$(pl)" ]; }
vivo_pid(){ local p; p=$(cat "$1" 2>/dev/null) || return 1; [ -n "$p" ] && [ -r /proc/$p/cmdline ] && tr '\0' ' ' < /proc/$p/cmdline | grep -q "$2"; }
btc_vivo(){ [ -z "${F7_B1_ESPERA_BTC:-}" ] && return 1; pgrep -f "[l]anza_f7_btc" >/dev/null 2>&1; }   # por defecto NO espera a F7-BTC (decision chief 3-Dic): B1 corre justo tras C; F7_B1_ESPERA_BTC=1 lo restaura
fin_b1(){ touch $B/FIN_B1; rm -f $B/espera_b1.pid; }
log "espera B1 iniciada (W=$W, plazo $PLAZO)"
while :; do
  [ -f $W/FALLO ] && { aviso "F7 B1: C escribio FALLO: no se lanza B1."; fin_b1; exit 0; }
  if { [ -f $W/FIN_BC ] || [ -f $W/FIN ]; } && ! vivo_pid $W/lanza.pid lanza_total_v2 && ! btc_vivo; then break; fi
  vencido && { aviso "F7 B1: caduca la espera (BLOCKED por plazo 4-Dic 11:30Z: C no termino a tiempo)."; fin_b1; exit 0; }
  sleep $SL
done
log "C terminada y cola F7 libre"
disco_gb(){ df -BG --output=avail /root/polymarket-research-datalogs/exp5bis_27nov | tail -1 | tr -dc 0-9; }
[ "$(disco_gb)" -ge "$MINGB" ] 2>/dev/null || { aviso "F7 B1 BLOQUEADO (fail-closed): disco $(disco_gb) GB < $MINGB GB; no se lanza ni una dia-sim (libro5 se pausa <10 GB)."; echo "disco" > $B/BLOCKED; fin_b1; exit 0; }
while :; do hm=$(date -u +%H%M); { [ "$hm" -ge 0600 ] && [ "$hm" -lt 0915 ]; } || break; sleep 300; done
python3 -I -B $F7C/f7_b1_plan.py --w $W >> $LOG 2>&1; rc=$?
[ $rc -eq 0 ] || { aviso "F7 B1: plan rc=$rc (entrada ausente/insumos 18/24 faltantes/inconsistencia): no se lanza. Ver $LOG"; fin_b1; exit 0; }
aviso "F7 B1 arranca: $(python3 -I -B -c "import json;p=json.load(open('$B/PLAN_B1.json'));print(p['dia_sims'],'dia-sims, est',p['estimacion_horas']['min'],'-',p['estimacion_horas']['max'],'h')")"
python3 -I -B $F7C/f7_b1_orq.py --cola $B/cola_B1.txt --estado $B/estado --plazo $PLAZO --rondas 3 --max-intentos 3 --est-min 6 --job-id F7B1 >> $B/orq_b1.log 2>&1; rc=$?
log "orq rc=$rc (0 COMPLETE, 1 PARTIAL, >=2 FAILED/BLOCKED)"
grep -q "DISCO_BAJO" $B/orq_b1.log 2>/dev/null && aviso "F7 B1: dia-sims rechazadas por DISCO_BAJO (<$MINGB GB): quedan FALLIDAS (fail-closed). Liberar disco y relanzar (idempotente)."
if [ $rc -le 1 ]; then
  F7_L123_SIN_TELEGRAM= nice -n 19 ionice -c3 bash -c "ulimit -v 3500000; exec python3 -I -B $F7C/f7_l123.py --w $W --out $B/medida --partes b1" >> $B/medida.log 2>&1; m=$?
  aviso "F7 B1 $( [ $rc -eq 0 ] && echo COMPLETE || echo PARTIAL ): medida pareada 18/24-N rc=$m: $B/medida/l123.md"
else aviso "F7 B1 orquestador FAILED/BLOCKED rc=$rc: ver $B/orq_b1.log"; fi
fin_b1; exit 0
