#!/bin/bash
# lanza_paso4.sh (chief 3-Dic, OK Javi): paso 4 autonomo. Espera a que termine f7_espera_informe.sh (informe + L123), espera B1 (FIN_B1) como mucho 2,5 h mas,
# y lanza UNO TRAS OTRO validator -> red-team con claude -p (solo lectura), avisando por Telegram. Lanzar por ruta; PID en $A/lanza_paso4.pid.
A=${F7_A:-/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/auto_paso4_3dic}
W=${F7_W:-/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/tanda2/TOTAL}
echo $$ > $A/lanza_paso4.pid; LOG=$A/lanza_paso4.log; ts(){ date -u +%FT%TZ; }; log(){ echo "$(ts) $*" >> $LOG; }
TG(){ [ -n "${F7_NO_TG:-}" ] && return 0; /usr/bin/python3 -c 'import sys; sys.path.insert(0, "/root/polymarket-research"); from shadow_digest import enviar_telegram as e; e(sys.argv[1])' "$1" >/dev/null 2>&1; }
(cd ${F7_F7C:-/root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic} && python3 -I -B f7_enmienda2_sello.py verifica) >> $LOG 2>&1 || { TG "Paso 4 r2: ENMIENDA2 no coincide; NO arranca"; log "sello ENMIENDA2 no coincide"; rm -f $A/lanza_paso4.pid; exit 3; }
LIMITE=${F7_LIMITE:-202612041900}   # 4-Dic 19:00Z: tras el plazo de C (11:55Z) caben decide (3x3000 s), informe y L123 (2x3000 s) en cola pesada; el paso 4 (<=6 h) acaba <=01:00Z del 5-Dic, antes del plazo 12Z de lanza_post_f7_b4
log "inicio; espero fin del esperador del informe"
while true; do
  P=$(cat $W/espera_informe.pid 2>/dev/null)
  # R2 ronda 4: SOLO se avanza si el esperador ya no corre (pid ausente o muerto) Y existe un informe no vacio + FIN_BC/FIN; si no, se espera hasta LIMITE y se sale sin lanzar agentes
  alive=0; [ -n "$P" ] && kill -0 "$P" 2>/dev/null && alive=1
  [ $alive -eq 0 ] && [ -s $W/INFORME_COND/informe_condiciones.json ] && { [ -f $W/FIN_BC ] || [ -f $W/FIN ]; } && break
  [ "$(date -u +%Y%m%d%H%M)" -ge "$LIMITE" ] && { TG "⏰ Paso 4 autónomo NO lanzado: sin informe_condiciones.json al LIMITE (4-Dic 19:00Z). Revisar $W/espera_informe.log y lanza_total.log"; log "caducado"; rm -f $A/lanza_paso4.pid; exit 0; }
  sleep 120
done
log "esperador terminado; espero B1 (max 2,5 h)"; T0=$(date +%s)
while [ ! -f $W/B1/FIN_B1 ] && [ $(( $(date +%s) - T0 )) -lt 9000 ]; do sleep 120; done
[ -f $W/B1/FIN_B1 ] && log "B1 terminado" || log "B1 sin terminar tras 2,5 h: sigo sin el"
corre(){ # $1 agente  $2 brief  $3 etiqueta  $4 informe esperado
  local L=$A/$3_$(date -u +%Y%m%dT%H%M).log
  TG "🤖 Paso 4 autónomo: $3 arrancado ($(ts)). Log: $L"; log "$3 arrancado"
  cd /root/polymarket-research
  timeout 3h /root/.local/bin/claude -p --agent $1 --permission-mode acceptEdits --allowedTools "Bash Read Grep Glob" \
    --add-dir /root/polymarket-research-datalogs --add-dir /mnt/HC_Volume_106538179/datalogs_auto \
    -- "$(cat $A/$2)" > $L 2>&1; local rc=$?
  log "$3 rc=$rc"
  if [ -s $A/$4 ]; then TG "🤖 Paso 4: $3 terminado rc=$rc. Informe: $A/$4
$(tail -c 1500 $L)"; else TG "🚨 Paso 4: $3 rc=$rc SIN informe $4. Ver $L
$(tail -c 800 $L)"; fi
}
corre cheap5m-statistical-validator brief_validator.md validator VALIDACION_PASO4_3dic.md
corre cheap5m-red-team-auditor brief_redteam.md redteam REDTEAM_PASO4_3dic.md
TG "✅ Paso 4 autónomo completo ($(ts)). Para el paso 5 con Javi: $A/VALIDACION_PASO4_3dic.md + REDTEAM_PASO4_3dic.md"
log "FIN"; touch $A/FIN_PASO4; rm -f $A/lanza_paso4.pid
