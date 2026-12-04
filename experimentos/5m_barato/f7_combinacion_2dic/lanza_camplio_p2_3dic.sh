#!/bin/bash
# lanza_camplio_p2_3dic.sh PLAZO (engineer 3-Dic) -- P2 aditivas de C AMPLIO; lo llama lanza_camplio_3dic.sh tras INF (o a mano, mismo argumento). Idempotente. Solo simulacion.
# sellos (P2 + PW) -> agregado P0 (DISENO, --posthoc, celdas exactas) -> pares congelados -> canario PW == CONJUNTA -> ranuras x 6 dias (solo pares SIMULABLE con el mecanismo sellado).
set -u
PLAZO=${1:-2026-12-04T11:30:00Z}
if [ "${F7_CAMPLIO_TEST:-}" = 1 ]; then echo "P2 no admite modo prueba (sin aislamiento de F4): BLOCKED"; exit 3; fi
unset F7_RUNNER F7_FREC F7_CP F7_F4_ROOT F7_EST_MIN ULIM F7_LOCK F7_HHMM_FAKE
F7C=$(cd "$(dirname "$0")" && pwd); Z=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7; P=$Z/c_amplio_3dic; RUN=$P/estado
CP=/root/polymarket-research/scripts/cron_pesado.sh; ts(){ date -u +%FT%TZ; }; cd $F7C || exit 3
exec 8>$RUN/lanza_p2.lock; flock -n 8 || { echo "otro P2 vivo"; exit 6; }
P2(){ python3 -I -B $F7C/f7_camplio_p2.py "$@"; }
vencido(){ [ "$(date -u +%Y%m%d%H%M)" -ge "$(echo $PLAZO | tr -d ':TZ-' | cut -c1-12)" ]; }
sal(){ echo "$(ts) P2: $1"; exit $2; }
puerta(){ [ -f $RUN/STOP ] && sal STOP 1; vencido && sal "plazo $PLAZO" 1; local a; a=$(df -BG --output=avail "$Z" | tail -1 | tr -dc 0-9); [ -n "$a" ] && [ "$a" -ge 13 ] || sal "disco ${a:-?} GB < 13" 1; }
P2 verifica || sal "sello P2 no verifica" 3
python3 -I -B f7_pw_sello.py verifica || sal "SELLO_PW no verifica" 3
puerta; mkdir -p $RUN/agg_P0
if [ ! -s $P/C_AMPLIO_P2_PARES.json ]; then
  for c in eth sol xrp; do for d in 2026-11-16 2026-11-17 2026-11-25; do
    [ $c = xrp ] && [ $d = 2026-11-16 ] && continue
    OUT=$RUN/agg_P0/${c}_$d.json; python3 -I -c "import json; json.load(open('$OUT'))" 2>/dev/null && continue
    CEL=$(P2 celdas-p0 $c $d) || sal "celdas P0 $c $d" 3
    while ! python3 -I -B f7_ventana.py --dur 15; do puerta; sleep 120; done
    $CP bash -c "ulimit -v 3500000; cd $F7C; exec nice -n 19 ionice -c3 timeout 3000 python3 -I -B f7_agrega_moneda.py $c --modo explora --posthoc --celdas $CEL --dias $d --p0 P0C8 --out $OUT --md ${OUT%.json}.md" >> $RUN/agg_P0/agrega.log 2>&1
    rc=$?; echo "$(ts) agrega P0 $c $d rc=$rc"; [ $rc -eq 0 ] && [ -s $OUT ] || { rm -f $OUT; sal "agregado P0 $c $d rc=$rc" 3; }
  done; done
fi
P2 pares $RUN/agg_P0 || sal "seleccion de pares" 3
export F7_RUNNER=$F7C/f7_runner_v7_pw.py F7_FREC=$F7C/f7_frec_k6r_v7_pw.py
orq(){ python3 -I -B f7_orq_v2.py --cola $RUN/cola_$1.txt --estado $RUN/$1 --runner $F7C/run_f7_dia_v3.sh --plazo $PLAZO --rondas 2 --max-intentos 2 --est-min 6 --job-id F7CAMPLIO-$1; }
if ! grep -q '"ok": true' $RUN/canario_p2.json 2>/dev/null; then
  puerta; P2 canario-linea >/dev/null || sal "canario P2 linea" 3
  orq P2CAN || sal "canario P2 sin simular" 1
  P2 canario-compara || sal "canario P2 distinto: aditivas NO se lanzan" 3
fi
puerta; n=$(P2 lineas) || sal "lineas P2" 3
[ "$n" -gt 0 ] || sal "sin ranuras simulables" 1
orq P2; rc=$?
[ $rc -eq 0 ] || sal "ranuras PARTIAL rc=$rc" 1
python3 -I -B -c "import json,sys; d=json.load(open('$P/C_AMPLIO_P2_PARES.json')); sys.exit(any(p['estado']!='SIMULABLE' for v in d['por_moneda'].values() for p in v['pares']))" && touch $RUN/P2_COMPLETE
sal "ranuras simulables COMPLETE" 0
