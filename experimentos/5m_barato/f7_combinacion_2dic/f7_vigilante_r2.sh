#!/bin/bash
# f7_vigilante_r2.sh (engineer 3-Dic, ronda 4) -- UNICO vigilante cron */15 que sustituye a f7_vigilante_tanda2_v2.sh Y a f7_btc_vigilante.sh. Relanza:
#  (a) tanda2 B/C: lanza_total_v2_r2.sh (nunca el v2) hasta el corte 4-Dic 11:55Z, SOLO si no hay FIN/FIN_BC/FALLO/STOP y ni lanza.pid ni ningun orq de TOTAL estan vivos. Tras FIN_BC todo lo que queda (CONJ, DUP, A2) es
#      informativo: NO se relanza, solo se avisa una vez por Telegram. Si reinicia_r2 tiene el cerrojo, el bloque (a) se salta (el bloque (b) NO).
#  (b) F7-BTC: lanza_f7_btc_v7.sh (nunca el v6) si cayo sin FIN/FALLO terminal (lanza.pid lo escribe cualquier lanza_f7_btc*); al FIN o plazo vencido solo AVISA una vez (retirar el latido BTC de cron lo hace el chief a mano; el vigilante no escribe crontab).
# Antes de relanzar (a) verifica el sello ENMIENDA2; (b) verifica el sello G-1 v7. 0 ordenes. Hooks F7_* solo para pruebas.
Z=${F7_Z:-/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7}; T=$Z/tanda2/TOTAL; F7C=${F7_F7C:-/root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic}
R=${F7_BTC_ROOT:-/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7btc}; B=$R/tanda; CORTE=${F7_CORTE:-202612041155}; ahora(){ date -u +%Y%m%d%H%M; }
tg(){ [ -n "${F7_NO_TG:-}" ] && return 0; cd /root/polymarket-research && .venv/bin/python -c "import sys; from shadow_digest import enviar_telegram as e; e(sys.argv[1])" "$1" >/dev/null 2>&1; }
sello_ok(){ (cd $F7C && python3 -I -B f7_enmienda2_sello.py verifica) >/dev/null 2>&1; }
exec 7>$Z/vigilante_r2.lock || exit 0; flock -n 7 || exit 0      # una sola instancia a la vez (cron + manual)
# ---- (a) tanda2 B/C  (subshell: el cerrojo de reinicia SOLO afecta a este bloque)
(
  exec 8>$T/reinicia.lock || exit 0; flock -n 8 || exit 0
  [ -f $T/lanza.pid ] && [ ! -f $T/FIN ] && [ ! -f $T/STOP ] && [ ! -f $T/FALLO ] && [ "$(ahora)" -lt "$CORTE" ] || exit 0
  # (R6-nit) esperador del informe: comprobado SIEMPRE pre-FIN_BC (no solo al relanzar) y por cmdline (no kill -0: reutilizacion de PID)
  EP=$(cat $T/espera_informe.pid 2>/dev/null)
  if [ ! -f $T/FIN_BC ] && [ ! -s $T/INFORME_COND/informe_condiciones.json ] && ! { [ -n "$EP" ] && tr '\0' ' ' < /proc/$EP/cmdline 2>/dev/null | grep -q f7_espera_informe; }; then
    echo "$(date -u +%FT%TZ) vigilante r2: relanzo f7_espera_informe.sh" >> $T/vigilante.log
    { setsid nohup bash $F7C/f7_espera_informe.sh >/dev/null 2>&1 < /dev/null; } 7>&- 8>&- &
  fi
  kill -0 $(cat $T/lanza.pid) 2>/dev/null && exit 0; pgrep -f "[f]7_orq_v2.py --cola $T" >/dev/null && exit 0
  if [ -f $T/FIN_BC ]; then
    [ -f $T/vigilante_postfinbc.flag ] || { touch $T/vigilante_postfinbc.flag; echo "$(date -u +%FT%TZ) vigilante r2: lanzador caido tras FIN_BC: NO relanzo (CONJ/DUP/A2 informativos)" >> $T/vigilante.log
      tg "F7 tanda2: lanzador caido TRAS FIN_BC (C/decide e informe intactos). CONJ/DUP/A2 informativos: NO relanzado; relanzar a mano si interesa."; }
    exit 0
  fi
  if sello_ok; then
    echo "$(date -u +%FT%TZ) vigilante r2: lanzador tanda2 caido, relanzo lanza_total_v2_r2.sh" >> $T/vigilante.log
    { cd $F7C && setsid nohup bash lanza_total_v2_r2.sh >> $T/lanza_total.out 2>&1 < /dev/null; } 7>&- 8>&- &
    tg "F7 tanda2: lanzador caido, RELANZADO (r2) por el vigilante (retoma donde quedo)"
  else echo "$(date -u +%FT%TZ) vigilante r2: ENMIENDA2 NO coincide; no relanzo tanda2" >> $T/vigilante.log; tg "F7 vigilante r2: sello ENMIENDA2 NO coincide; tanda2 NO relanzada"; fi
)
# ---- (b) F7-BTC v7
PLAZO=$(cat $B/plazo.txt 2>/dev/null || echo 2026-12-09T00:00:00Z); [ -f $B/lanza.pid ] || exit 0
if [ -f $B/FIN ] || [ "$(ahora)" -ge "$(echo $PLAZO | tr -d ':TZ-' | cut -c1-12)" ]; then
  [ -f $B/vigilante_fin.flag ] || { touch $B/vigilante_fin.flag; echo "$(date -u +%FT%TZ) BTC: FIN o plazo vencido: aviso (el vigilante NO toca crontab)" >> $B/vigilante.log
    tg "F7-BTC: $([ -f $B/FIN ] && echo FIN || echo "plazo vencido ($PLAZO); lo no hecho queda PARTIAL"). RETIRAR A MANO el latido BTC de cron (f7_latido_btc.py)."; }
  exit 0
fi
[ -f $B/STOP ] && exit 0
if [ -f $B/FALLO ]; then
  case "$(cat $B/FALLO)" in
    disco*) a=$(df -BG --output=avail "$Z" | tail -1 | tr -dc 0-9); { [ -n "$a" ] && [ "$a" -ge 12 ] && rm -f $B/FALLO; } || exit 0;;
    *) exit 0;;
  esac
fi
kill -0 $(cat $B/lanza.pid) 2>/dev/null && exit 0; pgrep -f "[f]7_orq_v2.py --cola $B" >/dev/null && exit 0
if (cd $F7C && python3 -I -B f7_g1_sello.py verifica) >/dev/null 2>&1; then    # BTC solo depende del sello G-1 v7 (no de ENMIENDA2)
  echo "$(date -u +%FT%TZ) vigilante r2: lanzador BTC caido, relanzo lanza_f7_btc_v7.sh $PLAZO" >> $B/vigilante.log
  mkdir -p $B; { cd $F7C && setsid nohup bash lanza_f7_btc_v7.sh $PLAZO >> $B/lanza_f7_btc.out 2>&1 < /dev/null; } 7>&- 8>&- &
  tg "F7-BTC: lanzador caido, RELANZADO (v7) por el vigilante (retoma donde quedo)"
else echo "$(date -u +%FT%TZ) vigilante r2: sello G-1 NO coincide; no relanzo BTC" >> $B/vigilante.log; fi
