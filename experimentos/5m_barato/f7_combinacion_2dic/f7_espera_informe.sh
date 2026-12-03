#!/bin/bash
# f7_espera_informe.sh (engineer 3-Dic) -- espera el marcador de fin de C del lanzador (TOTAL/FIN_BC, o FIN), corre f7_informe_condiciones.py (solo lectura de salidas de C) y avisa por Telegram.
# Lanzar POR RUTA (el nombre de otro proceso NO aparece en su linea de comandos) y con PID guardado:
#   setsid nohup bash /root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic/f7_espera_informe.sh >/dev/null 2>&1 < /dev/null &
# Parar: kill $(cat $W/espera_informe.pid)   (por PID guardado, nunca pkill -f)
# No edita ni mata nada del lanzador. Informe pesado: cron_pesado + ulimit -v + nice; nunca 06:00-09:15Z. Caducidad 2026-12-05T00:00Z (aviso y salida).
set -u
W=${F7_ESPERA_W:-/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/tanda2/TOTAL}
F7C=/root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic
OUT=$W/INFORME_COND; LOG=$W/espera_informe.log; PLAZO=${F7_ESPERA_PLAZO:-202612050000}; SLEEP=${F7_ESPERA_SLEEP:-120}
EXTRA=${F7_ESPERA_INFORME_EXTRA:-}
echo $$ > $W/espera_informe.pid
ts(){ date -u +%FT%TZ; }
log(){ echo "$(ts) $*" >> $LOG; }
aviso(){ log "AVISO: $1"; [ -n "${F7_ESPERA_SOLO_LOG:-}" ] && return 0
  python3 -I -B -c "import sys; sys.path.insert(0,'/root/polymarket-research'); from shadow_digest import enviar_telegram; enviar_telegram(sys.argv[1])" "$1" >> $LOG 2>&1; }
viva(){ local p; p=$(cat $W/lanza.pid 2>/dev/null) || return 1; [ -n "$p" ] && [ -r /proc/$p/cmdline ] && tr '\0' ' ' < /proc/$p/cmdline | grep -q lanza_total_v2; }
log "espera iniciada (W=$W, plazo $PLAZO)"
while :; do
  if [ -f $W/FALLO ]; then aviso "F7 B/C: el lanzador escribio FALLO: $(head -c 300 $W/FALLO). Informe de condiciones NO ejecutado (estado FAILED)."; exit 0; fi
  if [ -f $W/FIN_BC ] || [ -f $W/FIN ]; then break; fi
  if ! viva; then
    sleep 60   # el lanzador puede estar escribiendo el marcador justo al salir
    if [ ! -f $W/FIN_BC ] && [ ! -f $W/FIN ] && [ ! -f $W/FALLO ] && ! viva; then
      aviso "F7 B/C: el lanzador (lanza.pid) no esta vivo y no hay FIN_BC/FIN/FALLO: PARTIAL/FAILED sin informe. Revisar $W/lanza_total.log"; exit 0; fi
    continue
  fi
  [ "$(date -u +%Y%m%d%H%M)" -ge "$PLAZO" ] && { aviso "F7 B/C: caduca la espera del informe de condiciones sin FIN_BC (BLOCKED por plazo)."; exit 0; }
  sleep $SLEEP
done
log "marcador de fin de C detectado"
# fuera de 06:00-09:15Z (carga pesada)
while [ -z "${F7_ESPERA_SIN_VENTANA:-}" ]; do hm=$(date -u +%H%M); { [ "$hm" -ge 0600 ] && [ "$hm" -lt 0915 ]; } || break; sleep 300; done
mkdir -p $OUT
RUN=/root/polymarket-research/scripts/cron_pesado.sh; [ -n "${F7_ESPERA_SIN_COLA:-}" ] && RUN=env   # (solo pruebas) sin cola global
cd $F7C || exit 3
$RUN bash -c "ulimit -v 3500000; cd $F7C; exec nice -n 19 ionice -c3 timeout 3000 python3 -I -B f7_informe_condiciones.py --w $W --out $OUT $EXTRA" >> $OUT/informe.stdout.log 2>&1
rc=$?
log "informe rc=$rc"
if [ $rc -eq 0 ] || [ $rc -eq 2 ]; then
  python3 -I -B -c "
import json,sys
r=json.load(open('$OUT/informe_condiciones.json'))
L=['F7 B/C informe de condiciones: '+r['estado']+' (PROVISIONAL; wallet NO MEDIDA)']
for c,m in r['monedas'].items():
    e=m.get('escenarios') or {}; g=lambda k:(lambda s:'SIN POT' if s['cifras']=='SIN POTENCIA' else ('NA' if s['cifras']['sup']['ev_inc'] is None else '%+.3f'%s['cifras']['sup']['ev_inc']))(e[k]) if k in e else 'NA'
    L.append(c.upper()+' '+str(m.get('estado'))+' '+str(m.get('celda',''))+((': ev_inc con28 '+g('con_todos_los_dias')+' / sin28 '+g('sin_excluidos')) if e else ''))
cc=r['cartera'].get('sin_excluidos') or {}
if cc.get('estado')=='MEDIDA': L.append('Cartera sin28: %+.2f/dia, monedas %s'%(cc['pnl_dia'],','.join(cc['monedas'])))
L.append('Detalle: '+r['salida']+'/informe_condiciones.md')
print('\n'.join(L))" > $OUT/telegram.txt 2>> $LOG && aviso "$(cat $OUT/telegram.txt)" || aviso "F7 B/C informe terminado rc=$rc pero sin resumen legible: ver $OUT/informe_condiciones.md"
else aviso "F7 B/C informe de condiciones FALLO rc=$rc (OOM/timeout/entrada ausente). Ver $OUT/informe.stdout.log. Estado FAILED."; fi
# ---- paso propio L1a/L2/L3 (f7_l123.py): DESPUES del rc y del aviso del informe, su propio job en la cola pesada y su propio timeout; try global: nunca cambia el rc ni el aviso del informe.
l123(){
  [ -n "${F7_ESPERA_SIN_L123:-}" ] && return 0
  { [ $rc -eq 0 ] || [ $rc -eq 2 ]; } || { log "l123 omitido: informe rc=$rc"; return 0; }
  L=$OUT/L123; mkdir -p $L || { aviso "F7 L1a/L2/L3 no ejecutado: no pude crear $L (disco?)"; return 0; }
  while [ -z "${F7_ESPERA_SIN_VENTANA:-}" ]; do hm=$(date -u +%H%M); { [ "$hm" -ge 0600 ] && [ "$hm" -lt 0915 ]; } || break; sleep 300; done
  $RUN bash -c "ulimit -v 3500000; cd $F7C; exec nice -n 19 ionice -c3 timeout ${F7_ESPERA_L123_TIMEOUT:-3000} python3 -I -B f7_l123.py --w $W --out $L ${F7_ESPERA_L123_EXTRA:-}" >> $L/l123.stdout.log 2>&1
  r=$?; log "l123 rc=$r"
  if { [ $r -eq 0 ] || [ $r -eq 2 ]; } && [ -s $L/l123_resumen.txt ]; then aviso "$(cat $L/l123_resumen.txt)"
  else aviso "F7 L1a/L2/L3 FALLO rc=$r (124 = timeout): ver $L/l123.stdout.log. El informe de condiciones no se ve afectado."; fi
}
( l123 ) >> $LOG 2>&1 || log "paso l123 fallo (ignorado, no afecta al informe)"
rm -f $W/espera_informe.pid; exit 0
