#!/bin/bash
# lanza_f7_btc_paso0.sh [PLAZO_ISO] -- PASO 0 BTC (engineer 2-Dic noche): DETRAS de B/C, encadenado ANTES de lanza_f7_btc.sh. 0 ordenes, 0 endpoints de trading (r7 = RPC de lectura).
# 1) espera TOTAL/FIN_BC (F7_BTC_SIN_ESPERA=1 solo para pruebas); 2) disco >=8 GB; 3) cinta BTC propia: reconstruye 16/17-N (cinta_v2v3_29nov con --out propio) y enlaza (symlink, solo lectura) 25..28-N ya construidas;
# 4) cobertura/anclas por dia (>=0,995 tx_ws, 0 horas malas): los dias FUERA quedan fuera, se declara; 5) ordenes BTC propias (se generan: adaptador v1<-ms2_btc + motor K6 redirigido; si fallan => BLOCKED_ORDENES, NO se usan las de ETH/SOL/XRP);
# 6) PRE propio por dia valido (run_btc_pre_f7.sh); 7) paso0/COMPLETE (o PARTIAL/BLOCKED) con dias y cobertura. Nunca 06:00-09:30Z. Todo pesado por cron_pesado + ulimit; salidas en datalogs.
set -u
PLAZO=${1:-2026-12-04T10:00:00Z}; DIAS_DEV="2026-11-16 2026-11-17 2026-11-25"; DIAS_EVAL="2026-11-28"      # ENMIENDA A: EVAL 26/27-N INTACTO (ni cinta ni PRE se preparan); 28-N solo como sensibilidad S2
Z=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7; R=${F7_BTC_ROOT:-/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7btc}; W=$Z/tanda2/TOTAL; P=$R/paso0; CIN=$R/cinta_btc
F7C=$(cd "$(dirname "$0")" && pwd); EXP=/root/polymarket-research/experimentos/5m_barato/exp5bis_27nov; CP=${F7_CP:-/root/polymarket-research/scripts/cron_pesado.sh}; AJ=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/cierre_29nov/cinta
mkdir -p $P $CIN; LOG=$P/lanza_paso0.log; echo $$ > $P/lanza.pid; ts(){ date -u +%FT%TZ; }; rm -f $P/COMPLETE $P/PARTIAL $P/BLOCKED $P/FALLO
fallo(){ echo "$(ts) FALLO: $1" >> $LOG; echo "$1" > $P/FALLO; exit ${2:-2}; }
vencido(){ [ "$(date -u +%Y%m%d%H%M)" -ge "$(echo $PLAZO | tr -d ':TZ-' | cut -c1-12)" ]; }
noche(){ while :; do h=$((10#$(date -u +%H%M))); if [ $h -ge 600 ] && [ $h -lt 930 ]; then sleep 60; else break; fi; done; }
echo "$(ts) lanza_f7_btc_paso0: plazo $PLAZO" >> $LOG
python3 -I -B $F7C/f7_btc_sello.py >> $LOG 2>&1 || fallo "sello F7-BTC no coincide" 3
if [ "${F7_BTC_SIN_ESPERA:-0}" != 1 ]; then
  while [ ! -f $W/FIN_BC ]; do vencido && { echo "$(ts) plazo vencido esperando FIN_BC: PASO 0 no arranca (PARTIAL)" >> $LOG; touch $P/PARTIAL; exit 0; }; sleep 300; done
  echo "$(ts) FIN_BC detectado: arranca PASO 0" >> $LOG
fi
a=$(df -BG --output=avail "$Z" | tail -1 | tr -dc 0-9); [ -n "$a" ] && [ "$a" -ge 8 ] || fallo "disco ${a:-?} GB < 8 GB" 5
# 3. cinta BTC propia (run_btc_cinta_f7.sh: enlaza 25..28-N de cierre_29nov y reconstruye 16/17-N por cron_pesado)
bash $F7C/run_btc_cinta_f7.sh $DIAS_DEV $DIAS_EVAL >> $LOG 2>&1
# 4. cobertura por dia
VALIDOS=""; FUERA=""
for D in $DIAS_DEV $DIAS_EVAL; do
  python3 -I -B $F7C/f7_btc_paso0.py cobertura $D --cinta $CIN/ --out $P/cobertura_$D.json >> $LOG 2>&1 && VALIDOS="$VALIDOS $D" || FUERA="$FUERA $D"
done
echo "$(ts) cobertura: validos[$VALIDOS ] fuera[$FUERA ]" >> $LOG
# 5. ordenes BTC propias (run_btc_ordenes_f7.sh: adaptador v1<-ms2_btc + motor K6 redirigido, por cron_pesado). Si fallan => BLOCKED_ORDENES (NO se usan las de ETH/SOL/XRP)
for D in $VALIDOS; do
  [ -s $R/pre/ordenes/ordenes_K6_base_$D.pkl ] && [ -s $R/pre/ordenes/fn5bis_ordenes_$D.pkl ] && continue
  bash $F7C/run_btc_ordenes_f7.sh $D >> $LOG 2>&1 || { echo "BLOCKED_ORDENES: fallo generando ordenes BTC de $D (ver $R/seed/logs/seed_$D.log). Cinta lista: $VALIDOS. Fuera: $FUERA" > $P/BLOCKED; fallo "BLOCKED_ORDENES $D" 4; }
done
# 6. PRE propio
OK=""; MAL=""
for D in $VALIDOS; do noche; bash $F7C/run_btc_pre_f7.sh $D >> $LOG 2>&1 && OK="$OK $D" || MAL="$MAL $D"; vencido && break; done
echo "$(ts) PRE ok[$OK ] mal[$MAL ]" >> $LOG
printf '{"validos_cinta":"%s","fuera_cinta":"%s","pre_ok":"%s","pre_mal":"%s"}\n' "$VALIDOS" "$FUERA" "$OK" "$MAL" > $P/resumen.json
DEVOK=0; for D in $DIAS_DEV; do case " $OK " in *" $D "*) DEVOK=$((DEVOK+1));; esac; done
MAL=$(echo $MAL | sed 's/2026-11-28//'); MAL=${MAL# }; FUERA=$(echo $FUERA | sed 's/2026-11-28//'); FUERA=${FUERA# }     # ENMIENDA A: 28-N es solo sensibilidad S2: su fallo/ausencia NO tumba el PASO 0 (queda declarado en resumen.json)
if [ -z "$MAL" ] && [ -z "$FUERA" ]; then touch $P/COMPLETE; echo "$(ts) PASO 0 COMPLETE (6 dias)" >> $LOG
elif [ $DEVOK -ge 1 ] && [ -z "$MAL" ]; then touch $P/COMPLETE; echo "$(ts) PASO 0 COMPLETE con dias FUERA declarados:$FUERA (DEV validos=$DEVOK)" >> $LOG   # f7_btc_verifica_datos exige >=3 DEV: si no, lanza_f7_btc.sh para por falta de potencia
else touch $P/PARTIAL; echo "$(ts) PASO 0 PARTIAL" >> $LOG; fi
exit 0
