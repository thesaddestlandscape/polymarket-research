#!/bin/bash
# run_btc_ordenes_f7.sh DIA -- PASO 0-ORDENES BTC (engineer 2-Dic noche): ordenes 'K6 base' de BTC (adaptador v1<-ms2_btc + motor K6 redirigido) -> f7btc/pre/ordenes/. Ver f7_btc_ordenes_seed.py.
# TODO por cron_pesado + ulimit; reintenta (hasta ~6 h) si piloto_m1_m4.puerta dice BLOCKED por hora prohibida (06-09:15, 11:00-11:30, 15:00-15:30Z, noche) o por RAM; cualquier otro fallo => rc 4. Sellos por fase y sha del codigo. Salidas en datalogs.
set -u
DIA=${1:?DIA}; F7C=$(cd "$(dirname "$0")" && pwd); R=${F7_BTC_ROOT:-/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7btc}; CP=${F7_CP:-/root/polymarket-research/scripts/cron_pesado.sh}
mkdir -p $R/seed/logs $R/seed/sellos; LOG=$R/seed/logs/seed_$DIA.log; ts(){ date -u +%FT%TZ; }; SH=$(sha256sum $F7C/f7_btc_ordenes_seed.py | cut -c1-12)
for fase in prepara etapa1 etapa2 promueve; do
  st=$R/seed/sellos/.ok_${fase}_${DIA}_$SH
  [ -f $st ] && { echo "$(ts) $fase ya hecho" >> $LOG; continue; }
  for intento in $(seq 1 72); do
    echo "$(ts) $fase INICIO (intento $intento)" >> $LOG
    $CP bash -c "ulimit -v ${F7_BTC_ULIM:-10000000}; cd $F7C; exec nice -n 19 ionice -c3 python3 -B f7_btc_ordenes_seed.py $DIA $fase" >> $LOG 2>&1; rc=$?
    case $fase in prepara) OUTF=$R/motor_cinta/tape_$DIA.pkl;; etapa1) OUTF=$R/seed/ordenes_K6_base_$DIA.pkl;; etapa2) OUTF=$R/seed/fn5bis_ordenes_$DIA.pkl;; promueve) OUTF=$R/pre/ordenes/fn5bis_ordenes_$DIA.pkl;; esac
    if [ $rc -eq 0 ] && [ ! -s $OUTF ]; then echo "$(ts) $fase rc=0 pero sin salida $OUTF (cron_pesado OMITIDO por cola >55 min): reintento en 2 min" >> $LOG; sleep 120; continue; fi   # cron_pesado devuelve 0 si se omite
    if [ $rc -eq 0 ]; then touch $st; echo "$(ts) $fase OK" >> $LOG; break; fi
    if tail -5 $LOG | grep -q "BLOCKED: hora\|BLOCKED: MemAvailable\|PARADA: MemAvailable"; then echo "$(ts) $fase espera (ventana/RAM), reintento en 5 min" >> $LOG; sleep 300; continue; fi
    echo "$(ts) $fase FALLO rc=$rc" >> $LOG; echo "BLOCKED: ordenes BTC $DIA fase $fase rc=$rc (ver $LOG)"; exit 4
  done
  [ -f $st ] || { echo "BLOCKED: ordenes BTC $DIA fase $fase sin completar tras reintentos"; exit 4; }
done
echo "$(ts) ORDENES_BTC $DIA OK" | tee -a $LOG; exit 0
