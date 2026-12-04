#!/bin/bash
# lanza_camplio_3dic.sh [PLAZO_ISO=2026-12-04T11:30:00Z] (engineer 3-Dic; cola C AMPLIO, OK Javi) -- idempotente y reanudable (relanzar retoma). Solo simulacion: 0 ordenes, 0 endpoints.
# Orden: sellos (C_AMPLIO + G-1 v7) -> FIN_BC -> CANARIO v7 -> S1 (re-sim exacta DISENO: SOL, ETH, XRP) -> agregado S1 (DISENO) -> generador --s1 (LISTA_FINAL + F_c) -> E1 (EVAL de F_c) -> E2 -> INF -> P2 aditivas (script aparte, si existe).
# Estado en c_amplio_3dic/estado/ (FUERA de tanda2/TOTAL a proposito: no hace que bc_vivo frene la ciega/certificacion). Parar limpio: touch c_amplio_3dic/estado/STOP y touch .../estado/<bloque>/STOP.
# Nunca 06:00-09:15Z ni puertas P1b (f7_orq_v2/f7_ventana); cron_pesado; EVAL NO se agrega ni se lee aqui.
set -u
PLAZO=${1:-2026-12-04T11:30:00Z}
if [ "${F7_CAMPLIO_TEST:-}" = 1 ]; then for v in CA_P CA_Z CA_MOTOR CA_SELLO CA_CP CA_RUNNER CA_GEN CA_G1 CA_P2; do [ -n "${!v:-}" ] || { echo "F7_CAMPLIO_TEST=1 exige $v: BLOCKED"; exit 3; }; done
else for v in CA_P CA_Z CA_MOTOR CA_SELLO CA_CP CA_RUNNER CA_GEN CA_G1 CA_P2 CA_DISCO CA_VENTANA CA_NO_TG; do [ -z "${!v:-}" ] || { echo "override $v sin F7_CAMPLIO_TEST=1: BLOCKED"; exit 3; }; done; fi
unset F7_RUNNER F7_FREC F7_CP F7_F4_ROOT F7_EST_MIN ULIM F7_LOCK F7_HHMM_FAKE
F7C=$(cd "$(dirname "$0")" && pwd)
Z=${CA_Z:-/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7}; P=${CA_P:-$Z/c_amplio_3dic}; RUN=$P/estado; W=$Z/tanda2/TOTAL
CP=${CA_CP:-/root/polymarket-research/scripts/cron_pesado.sh}; RUNNER=${CA_RUNNER:-$F7C/run_f7_dia_v3.sh}; GEN=${CA_GEN:-$P/c_amplio_genera_3dic.py}
mkdir -p $RUN; LOG=$P/camplio.log; ts(){ date -u +%FT%TZ; }; log(){ echo "$(ts) $*" >> $LOG; }
exec 9>$RUN/lanza.lock; flock -n 9 || { echo "otro lanza_camplio vivo"; exit 6; }
echo $$ > $RUN/lanza.pid; cd $F7C || exit 3
TG(){ [ -n "${CA_NO_TG:-}" ] && return 0; /usr/bin/python3 -c 'import sys; sys.path.insert(0, "/root/polymarket-research"); from shadow_digest import enviar_telegram as e; e(sys.argv[1])' "$1" >/dev/null 2>&1; }
CA(){ python3 -I -B $F7C/f7_camplio.py "$@"; }
vencido(){ [ "$(date -u +%Y%m%d%H%M)" -ge "$(echo $PLAZO | tr -d ':TZ-' | cut -c1-12)" ]; }
rm -f $P/FIN_C_AMPLIO $P/FALLO
fin(){ CA estado FIN "$1" >> $LOG 2>&1; log "FIN: $1"; TG "C AMPLIO cola: $(cat $P/FIN_C_AMPLIO 2>/dev/null) -- $P/run_manifest.json"; rm -f $RUN/lanza.pid; exit ${2:-0}; }
fallo(){ log "FALLO: $1"; echo "$1" > $P/FALLO; TG "🚨 C AMPLIO FALLO: $1"; fin "FALLO $1" ${2:-2}; }
parado(){ [ -f $RUN/STOP ] && { CA estado PARCIAL "STOP" >> $LOG 2>&1; log "STOP: salgo sin FIN (relanzar retoma)"; rm -f $RUN/lanza.pid; exit 0; }; return 0; }
sellos(){ CA verifica >> $LOG 2>&1 || fallo "SELLO_C_AMPLIO no verifica" 3; if [ -n "${CA_G1:-}" ]; then $CA_G1 >> $LOG 2>&1; else python3 -I -B $F7C/f7_g1_sello.py verifica >> $LOG 2>&1; fi || fallo "SELLO_G1_v7 no verifica" 3; }
disco_gb(){ [ -n "${CA_DISCO:-}" ] && { cat $CA_DISCO; return; }; df -BG --output=avail "$Z" | tail -1 | tr -dc 0-9; }
exige_disco(){ local a avisado=0; while true; do a=$(disco_gb); [ -n "$a" ] && [ "$a" -ge 13 ] && return 0
    [ $avisado = 0 ] && { log "DISCO ${a:-?} GB < 13 antes de $1: espero"; TG "⚠️ C AMPLIO: disco ${a:-?} GB < 13 antes de $1; la cola espera"; avisado=1; }
    parado; vencido && fin "plazo $PLAZO esperando disco antes de $1" 0; sleep ${CA_PAUSA:-300}; done; }
espera_ventana(){ while true; do if [ -n "${CA_VENTANA:-}" ]; then return 0; fi; python3 -I -B $F7C/f7_ventana.py --dur 10 && return 0; parado; vencido && return 1; sleep 120; done; }
# bloque NOMBRE : escribe la cola, orquesta; rc 0 COMPLETE | 1 PARTIAL con fallidas (se sigue) ; plazo/STOP => FIN/salida
bloque(){ local b=$1 n rc
  parado; vencido && fin "plazo $PLAZO antes de $b" 0; sellos; exige_disco $b
  n=$(CA cola $b 2>>$LOG) || fallo "cola $b" 3
  [ "$n" -gt 0 ] || { log "$b: 0 dia-sims por hacer"; return 0; }
  mkdir -p $RUN/$b; rm -f $RUN/$b/fallidas.txt; log "$b: $n dia-sims"
  python3 -I -B $F7C/f7_orq_v2.py --cola $RUN/cola_$b.txt --estado $RUN/$b --runner $RUNNER --plazo $PLAZO --rondas 3 --max-intentos 3 --est-min 6 --job-id F7CAMPLIO-$b >> $LOG 2>&1; rc=$?
  log "$b rc=$rc"; CA estado PARCIAL "tras $b" >> $LOG 2>&1
  [ $rc -le 1 ] || fallo "$b rc=$rc (FAILED/BLOCKED del orquestador)" $rc
  parado; [ -f $RUN/$b/STOP ] && { log "$b/STOP: salgo sin FIN"; rm -f $RUN/lanza.pid; exit 0; }
  [ $rc -eq 0 ] || { vencido && fin "plazo $PLAZO durante $b" 0; TG "⚠️ C AMPLIO: $b PARTIAL (ver $RUN/$b/informe_final.md)"; }
  return $rc; }
log "inicio, plazo $PLAZO"
sellos
[ -f $W/FIN_BC ] || { log "sin FIN_BC: no arranco"; rm -f $RUN/lanza.pid; exit 4; }
# canario: un dia-sim ya hecho (finalista SOL 16-N) re-simulado con v7 debe dar los mismos bytes
if ! grep -q '"ok": true' $RUN/canario.json 2>/dev/null; then
  bloque CANARIO || fallo "canario sin simular" 3
  CA canario-compara >> $LOG 2>&1 || fallo "canario distinto en bytes (ver $RUN/canario.json)" 3
  TG "✅ C AMPLIO: canario v7 identico en bytes; arranca S1"
fi
bloque S1;
np=$(CA s1-pendientes) || fallo "estado S1" 3
[ "$np" = 0 ] || fin "S1 con $np dia-sims pendientes: no se genera LISTA_FINAL" 0
if [ ! -s $P/C_AMPLIO_LISTA_FINAL_3dic.json ]; then
  mkdir -p $RUN/agg_S1
  for c in eth sol xrp; do for d in 2026-11-16 2026-11-17 2026-11-25; do
    [ $c = xrp ] && [ $d = 2026-11-16 ] && continue
    OUT=$RUN/agg_S1/${c}_$d.json; python3 -I -c "import json; json.load(open('$OUT'))" 2>/dev/null && continue
    CEL=$(CA s1-celdas $c $d) || fallo "celdas S1 $c $d" 3
    [ -n "$CEL" ] || fallo "S1 sin ninguna celda hecha $c $d" 3
    espera_ventana || fin "plazo $PLAZO esperando ventana para agregar S1" 0
    $CP bash -c "ulimit -v 3500000; cd $F7C; exec nice -n 19 ionice -c3 timeout 3000 python3 -I -B f7_agrega_moneda.py $c --modo explora --posthoc --celdas $CEL --dias $d --p0 P0C8 --out $OUT --md ${OUT%.json}.md" >> $RUN/agg_S1/agrega.log 2>&1; rc=$?
    log "agrega S1 $c $d rc=$rc"; [ $rc -eq 0 ] && [ -s $OUT ] || { rm -f $OUT; fallo "agregado S1 $c $d rc=$rc (LISTA_FINAL no se genera sobre S1 incompleto)" 3; }
  done; done
  (cd $P && ulimit -v 3000000 && nice -n 19 python3 -I -B $GEN --s1 $RUN/agg_S1) >> $LOG 2>&1 || fallo "generador --s1" 3
fi
CA lista-ok >> $LOG 2>&1 || fallo "LISTA_FINAL no verifica" 3
TG "📌 C AMPLIO: S1 hecho y LISTA_FINAL + F_c selladas: $P/C_AMPLIO_LISTA_FINAL_3dic.json"
bloque E1
bloque E2
bloque INF
CA estado PARCIAL "sims C AMPLIO hechas; faltan aditivas" >> $LOG 2>&1
P2=${CA_P2:-$F7C/lanza_camplio_p2_3dic.sh}
if [ -s $P2 ]; then bash $P2 $PLAZO >> $LOG 2>&1; rc=$?; log "P2 aditivas rc=$rc"; parado; fi
fin "cola recorrida" 0
