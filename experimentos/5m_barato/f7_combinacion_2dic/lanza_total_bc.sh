#!/bin/bash
# lanza_total_bc.sh (engineer 2-Dic) -- B (re-sim exacta top-N, SOLO DISENO 16/17/25-N) -> calibracion (puerta automatica sellada) -> C (finalistas: EVAL 26/27/28-N sup + gemela INF 6 dias + f7_agrega_v2 --modo decide POR MONEDA).
# Lo ejecuta lanza_total.sh con `exec` tras A2; tambien se puede lanzar a mano:  bash lanza_total_bc.sh [PLAZO_ISO]   (idempotente: f7_orq_v2 reanuda; agregados ya escritos y validos se saltan)
# Regla SELLADA: tanda2/TOTAL/REGLA_BC_SELLADA_2dic.json (+ .sha256); f7_bc.py se niega a operar si no coincide (fail-closed). Solo simulacion: 0 ordenes, 0 endpoints. Escribe TOTAL/FIN al acabar (aunque sea PARTIAL/BLOCKED por moneda: ver informe) o TOTAL/FALLO si aborta.
# Nunca 06:00-09:15Z ni P1b 11:00-11:30/15:00-15:30Z (f7_orq_v2 espera sin gastar intentos). Agregador: cron_pesado + ulimit -v 3500000, por MONEDA (f7_agrega_moneda) y por DIA (n=1) en el cribado.
set -u
PLAZO=${1:-2026-12-04T10:00:00Z}
Z=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7; W=$Z/tanda2/TOTAL; F7C=/root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic
mkdir -p $W/B/agg $W/B/aggB $W/C; LOG=$W/lanza_total.log; ts(){ date -u +%FT%TZ; }
# A1/A2 usan runner/frec v2; B y C usan v4 (bit a bit v2 salvo F7_MAX_VIVAS/F7_COINS, que NO se activan aqui: cambiar el cupo solo en B/C rompe la comparabilidad con A1 y con P0 (cupo 5 del simulador); si el chief decide cupo 8, hay que re-simular P0 y A1/A2 con F7_MAX_VIVAS=8).
export F7_RUNNER=$F7C/f7_runner_v4.py F7_FREC=$F7C/f7_frec_k6r_v4.py
cd $F7C || exit 3
fallo(){ echo "$(ts) FALLO: $1" >> $LOG; echo "$1" > $W/FALLO; exit ${2:-2}; }
rm -f $W/FIN $W/FALLO
python3 -I -B f7_bc.py sello >> $LOG 2>&1 || fallo "regla B/C no coincide con su sello" 3
DEV="2026-11-16 2026-11-17 2026-11-25"; EVAL="2026-11-26 2026-11-27 2026-11-28"
NOMBRES=$(python3 -I -B f7_bc.py nombres) || fallo "nombres" 3
# agrega MODO DIR CELDAS DIAS_CSV EXTRA : un json por moneda y dia; si ya existe y es JSON valido se salta (idempotencia); fallo de un dia-moneda se registra (missing != 0) y NO aborta el resto
agrega1(){ local dir=$1 c=$2 d=$3 cel=$4 modo=$5 extra=$6 out=$1/${2}_${3}.json
  python3 -c "import json,sys; json.load(open('$out'))" 2>/dev/null && return 0
  /root/polymarket-research/scripts/cron_pesado.sh bash -c "ulimit -v 3500000; cd $F7C; exec nice -n 19 ionice -c3 timeout 3000 python3 -I -B f7_agrega_moneda.py $c --modo $modo --celdas $cel --dias $d --out $out --md ${out%.json}.md $extra" >> $LOG 2>&1
  local rc=$?; echo "$(ts) agrega $modo $c $d rc=$rc" >> $LOG; [ $rc -eq 0 ] || rm -f $out; return $rc; }
# ---- B0: cribado por dia (celdas A1+A2, posthoc a posteriori F/banda)
for c in eth sol xrp; do for d in $DEV; do agrega1 $W/B/agg $c $d "$NOMBRES" explora --posthoc; done; done
[ $(ls $W/B/agg/*.json 2>/dev/null | wc -l) -ge 3 ] || fallo "cribado B0 sin agregados suficientes (<3 dia-moneda): no se declara COMPLETE en vacio" 4
python3 -I -B f7_bc.py b --out $W/B >> $LOG 2>&1 || fallo "f7_bc b (candidatas B)"
echo "$(ts) B: $(wc -l < $W/B/cola_B.txt) dia-sims (solo DISENO)" >> $LOG
if [ -s $W/B/cola_B.txt ] && [ $(grep -vc '^$' $W/B/cola_B.txt) -gt 0 ]; then
  python3 -I -B f7_orq_v2.py --cola $W/B/cola_B.txt --estado $W/B/estado --plazo $PLAZO --rondas 3 --max-intentos 3 --est-min 6 --job-id F7T2-TOT-B >> $LOG 2>&1; RC=$?
  echo "$(ts) B rc=$RC" >> $LOG; [ $RC -le 1 ] || fallo "B rc=$RC" $RC
fi
# ---- B1: agregado EXACTO de las celdas B + todas las demas (sin posthoc) -> calibracion y finalistas
ETB=$(python3 -I -B -c "import json; print(','.join(sorted({c['etiqueta'] for c in json.load(open('$W/B/candidatas_B.json'))['cfgs']})))")
for c in eth sol xrp; do for d in $DEV; do agrega1 $W/B/aggB $c $d "$NOMBRES${ETB:+,$ETB}" explora ""; done; done
python3 -I -B f7_bc.py c --out $W/C --agg $W/B/agg --aggb $W/B/aggB >> $LOG 2>&1 || fallo "f7_bc c (calibracion/finalistas)"
echo "$(ts) C: $(cat $W/C/cola_C.txt | grep -vc '^$') dia-sims" >> $LOG
[ $(grep -vc '^$' $W/C/cola_C.txt) -eq 0 ] && { echo "$(ts) C: sin finalistas (no se rellena)" >> $LOG; touch $W/FIN; exit 0; }
python3 -I -B f7_orq_v2.py --cola $W/C/cola_C.txt --estado $W/C/estado --plazo $PLAZO --rondas 3 --max-intentos 3 --est-min 6 --job-id F7T2-TOT-C >> $LOG 2>&1; RC=$?
echo "$(ts) C rc=$RC" >> $LOG; [ $RC -le 1 ] || fallo "C rc=$RC" $RC
# ---- C: --modo decide por moneda finalista, 6 dias, celda sup + gemela INF + P0 (aborto fail-closed => BLOCKED de esa moneda, sin relajar nada)
for c in eth sol xrp; do
  CEL=$(python3 -I -B -c "import json; f=json.load(open('$W/C/finalistas_C.json'))['finalistas']['$c']; print(f['celda']+','+f['celda']+'_INF' if f else '')")
  [ -n "$CEL" ] || { echo "$(ts) C $c: sin finalista" >> $LOG; continue; }
  OUT=$W/C/decide_$c.json; rm -f $OUT
  /root/polymarket-research/scripts/cron_pesado.sh bash -c "ulimit -v 3500000; cd $F7C; exec nice -n 19 ionice -c3 timeout 3000 python3 -I -B f7_agrega_moneda.py $c --modo decide --celdas $CEL --dias ${DEV// /,},${EVAL// /,} --out $OUT --md ${OUT%.json}.md" >> $LOG 2>&1; RC=$?
  if [ $RC -eq 0 ]; then echo "$(ts) C $c decide COMPLETE (PROVISIONAL: EVAL consumida)" >> $LOG; else echo "$(ts) C $c decide BLOCKED rc=$RC (fail-closed A1-A5)" >> $LOG; echo "BLOCKED rc=$RC" > $W/C/BLOCKED_$c; fi
done
# ---- C-conjunta: UNA corrida del motor con SOLO las monedas con finalista (F7_COINS), K_DEEP por moneda, familia comun: mide el ACOPLAMIENTO entre monedas (hilo unico/cupo compartidos). Familias distintas por moneda: runner v5 (variante POR MONEDA); NO_SIMULABLE solo con DUP mixto o gatillo PA/G3 mixto.
python3 -I -B f7_bc.py conj --out $W/C >> $LOG 2>&1 || echo "$(ts) conj: fallo de planificacion (informativo)" >> $LOG
if [ -s $W/C/cola_CONJ.txt ]; then
  RUTA=$(python3 -I -B -c "import json; print(json.load(open('$W/C/conjunta_plan.json')).get('ruta',''))")
  # ruta v5_por_moneda: runner v5 (variante POR MONEDA, f7_porm.py; config esquema bk_f7_config en $W/C/conjunta_config.json); ruta v4_uniforme: runner v4 de siempre
  if [ "$RUTA" = v5_por_moneda ]; then export F7_RUNNER=$F7C/f7_runner_v5.py F7_FREC=$F7C/f7_frec_k6r_v5.py; fi
  python3 -I -B f7_orq_v2.py --cola $W/C/cola_CONJ.txt --estado $W/C/conj_estado --plazo $PLAZO --rondas 3 --max-intentos 3 --est-min 6 --job-id F7T2-TOT-CONJ >> $LOG 2>&1; RC=$?; echo "$(ts) CONJ rc=$RC" >> $LOG
  if [ $RC -eq 0 ]; then
    ETQ=$(python3 -I -B -c "import json; print(json.load(open('$W/C/conjunta_plan.json'))['etiqueta'])")
    for c in $(python3 -I -B -c "import json; print(' '.join(json.load(open('$W/C/conjunta_plan.json'))['coins']))"); do
      SOLO=$(python3 -I -B -c "import json; print(json.load(open('$W/C/finalistas_C.json'))['finalistas']['$c']['celda'])")
      /root/polymarket-research/scripts/cron_pesado.sh bash -c "ulimit -v 3500000; cd $F7C; exec nice -n 19 ionice -c3 timeout 3000 python3 -I -B f7_agrega_moneda.py $c --modo explora --celdas $ETQ,$SOLO --dias ${DEV// /,},${EVAL// /,} --out $W/C/conj_$c.json --md $W/C/conj_$c.md" >> $LOG 2>&1; echo "$(ts) conj agregado $c rc=$?" >> $LOG
    done
    python3 -I -B f7_bc.py conj-informe --out $W/C >> $LOG 2>&1
  fi
fi
echo "$(ts) FIN B/C (informe: $W/C/finalistas_C.json, decide_*.json/md; cartera_aditiva_no_validada segun finalistas_C.json: False solo con el sello PARIDAD_POR_MONEDA_OK.json vigente)" >> $LOG; touch $W/FIN; exit 0
