#!/bin/bash
# run_btc_cinta_f7.sh DIA... -- cinta BTC PROPIA (engineer 2-Dic noche; F7-BTC PASO 0). Idempotente. DIA ya construido en cierre_29nov (25..28-N): enlace de solo lectura (tape_btc, manifest, bad); resto: cinta_v2v3_29nov.py --out f7btc/cinta_btc/ por cron_pesado
# (ulimit 5 GB, nice/ionice, nunca 06:00-09:30Z), luego f7_btc_paso0.py cobertura. rc 0 siempre que la cinta exista; el veredicto de cobertura va en cobertura_DIA.json (COMPLETE|AMBAR|FUERA). 0 red, 0 ordenes. Salidas en datalogs.
set -u
R=${F7_BTC_ROOT:-/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7btc}; CIN=$R/cinta_btc; P=$R/paso0; F7C=$(cd "$(dirname "$0")" && pwd)
EXP=/root/polymarket-research/experimentos/5m_barato/exp5bis_27nov; CP=${F7_CP:-/root/polymarket-research/scripts/cron_pesado.sh}; AJ=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/cierre_29nov/cinta
mkdir -p $CIN $P; LOG=$P/cinta.log; ts(){ date -u +%FT%TZ; }
noche(){ while :; do h=$((10#$(date -u +%H%M))); if [ $h -ge 600 ] && [ $h -lt 930 ]; then sleep 60; else break; fi; done; }
for D in "$@"; do
  if [ ! -s $CIN/tape_btc_$D.pkl ] && [ -s $AJ/tape_btc_$D.pkl ] && [ -s $AJ/cinta_manifest_$D.json ]; then for f in tape_btc_$D.pkl cinta_manifest_$D.json bad_$D.json; do [ -e $CIN/$f ] || ln -s $AJ/$f $CIN/$f; done; fi
  if [ -s $CIN/tape_btc_$D.pkl ] && [ -s $CIN/cinta_manifest_$D.json ]; then echo "$(ts) cinta $D ya disponible" >> $LOG
  else
    noche; echo "$(ts) cinta BTC $D INICIO" >> $LOG
    $CP bash -c "ulimit -v 5000000; cd $EXP; exec nice -n 19 ionice -c3 python3 -I -B -u cinta_v2v3_29nov.py $D --out $CIN/" >> $LOG 2>&1
    if [ -s $CIN/tape_btc_$D.pkl ] && [ -s $CIN/cinta_manifest_$D.json ]; then echo "$(ts) cinta BTC $D OK" >> $LOG; else echo "$(ts) cinta BTC $D FALLO (sin salida; rc no fiable)" >> $LOG; fi
    rm -f $CIN/tape_$D.pkl      # tape ETH/SOL/XRP generada de paso: no es de BTC y no se lee
  fi
  python3 -I -B $F7C/f7_btc_paso0.py cobertura $D --cinta $CIN/ --out $P/cobertura_$D.json > /dev/null 2>> $LOG; echo "$(ts) cobertura $D rc=$? -> $(python3 -I -B -c "import json;r=json.load(open('$P/cobertura_$D.json'));print(r['veredicto'],r.get('motivo'))" 2>/dev/null)" >> $LOG
done
exit 0
