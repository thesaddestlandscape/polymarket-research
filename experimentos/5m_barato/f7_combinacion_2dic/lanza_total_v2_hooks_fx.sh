#!/bin/bash
# lanza_total_v2.sh (engineer 2-Dic noche; ENMIENDA 1 de la regla B/C, OK Javi D1-D3) -- sustituye a lanza_total.sh + lanza_total_bc.sh SIN editarlos. Un solo comando idempotente (relanzar retoma):  bash lanza_total_v2.sh [PLAZO_ISO]   (por defecto 2026-12-04T10:00:00Z)
# ORDEN (D1): P0C8 (P0 re-simulado con cupo 8, 6 dias) -> A1 (80 familias x 3 dias DISENO, cupo 8) -> B (re-sim exacta, solo DISENO) -> calibracion informativa -> C (finalistas EVAL + gemela INF + decide por moneda + conjunta) -> A2 (rotaciones K_DEEP; solo AMPLIA la cartera: nunca bloquea B/C).
# D3: cupo UNICO 8 + tope por slug + banda del ejecutor (F7_MAX_VIVAS=8 F7_SLUG_CAP=1 F7_BANDA_EJEC=1) en TODAS las fases; celdas con sufijo _c8 (no pisan las de cupo 5 del A1 historico); P0 = P0C8 (agregador con --p0 P0C8; A6 aborta si las celdas mezclan cupo).
# Una familia/dia-sim que agote sus intentos NO tumba la tanda: se marca (FALLIDAS_<fase>.txt), la celda incompleta se OMITE del agregado (missing != 0) y se sigue. Fail-closed solo en lo que falte, informado. A2 nunca bloquea B/C.
# Sello: f7_bc.py sello exige REGLA_BC_SELLADA_2dic.json + REGLA_BC_ENMIENDA1_2dic.json (+sha256 de f7_bc, f7_cribado, f7_agrega_moneda, f7_cartera, f7_agrega_v2, f7_cobertura, f7_frec_k6r_v6, f7_runner_v6, f7_banda_ejec y de ESTE fichero). Solo simulacion: 0 ordenes, 0 endpoints.
# Nunca 06:00-09:15Z ni P1b (f7_orq_v2/f7_ventana). Agregador: cron_pesado + ulimit -v 3500000 por MONEDA. Escribe TOTAL/FIN al acabar (aunque haya moneda BLOCKED/PARTIAL) o TOTAL/FALLO si aborta.
set -u
PLAZO=${1:-2026-12-04T10:00:00Z}
Z=${F7_Z:-/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7}; W=$Z/tanda2/TOTAL; F7C=${F7_F7C:-/root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic}; CP=${F7_CRON_PESADO:-/root/polymarket-research/scripts/cron_pesado.sh}   # F7_* solo para pruebas en fixture
mkdir -p $W/P0C8 $W/A1c8 $W/A2c8 $W/B/agg $W/B/aggB $W/C $W/COBERTURA; echo $$ > $W/lanza.pid; LOG=$W/lanza_total.log; ts(){ date -u +%FT%TZ; }
export F7_RUNNER=$F7C/f7_runner_v6.py F7_FREC=$F7C/f7_frec_k6r_v6.py
cd $F7C || exit 3
fallo(){ echo "$(ts) FALLO: $1" >> $LOG; echo "$1" > $W/FALLO; exit ${2:-2}; }
parado(){ [ -f $W/STOP ] && { echo "$(ts) PARTIAL por STOP: salgo (relanzar para retomar)" >> $LOG; exit 0; }; }
vencido(){ [ "$(date -u +%Y%m%d%H%M)" -ge "$(echo $PLAZO | tr -d ':TZ-' | cut -c1-12)" ]; }
rm -f $W/FIN $W/FALLO
# Disco (el volumen sdb tenia 15 GB libres el 2-Dic noche; cada dia-sim escribe ~10 MB + cache de unidades; libro5 se PAUSA por debajo de 10 GB): guarda antes de cada fase. ESENCIAL => FALLO informado; OPCIONAL (A2) => se omite y se sigue.
disco_gb(){ [ -n "${F7_DISCO_GB:-}" ] && { echo $F7_DISCO_GB; return; }; df -BG --output=avail "$Z" | tail -1 | tr -dc 0-9; }
exige_disco(){ local a; a=$(disco_gb); [ -n "$a" ] && [ "$a" -ge "$1" ] && return 0; echo "$(ts) DISCO: ${a:-?} GB libres < $1 GB antes de $2" >> $LOG
  if [ "$3" = esencial ]; then fallo "disco insuficiente (${a:-?} GB < $1) antes de $2: no se escribe en un volumen casi lleno (libro5 pausa <10 GB); liberar espacio y relanzar" 5; fi
  echo "$2 omitida por disco (${a:-?} GB < $1) $(ts)" >> $W/OMITIDO_$2.txt; return 1; }
python3 -I -B f7_bc.py sello >> $LOG 2>&1 || fallo "regla B/C o enmienda 1 no coinciden con su sello (codigo o JSON cambiado)" 3
echo "$(ts) lanza_total_v2 (enmienda 1): sello OK; plazo $PLAZO" >> $LOG
# orq COLA ESTADO JOBID : rc 0 COMPLETE, 1 PARTIAL (fallidas/plazo/STOP: se sigue), >=2 FAILED/BLOCKED (aborta la tanda con FALLO informado)
orq(){ python3 -I -B f7_orq_v2.py --cola $1 --estado $2 --plazo $PLAZO --rondas 3 --max-intentos 3 --est-min 6 --job-id $3 >> $LOG 2>&1; local rc=$?; echo "$(ts) $3 rc=$rc" >> $LOG
  [ -s $2/fallidas.txt ] && cp $2/fallidas.txt $W/FALLIDAS_$3.txt
  [ $rc -le 1 ] || fallo "$3 rc=$rc (FAILED/BLOCKED del orquestador)" $rc
  parado; return $rc; }
agrega1(){ local dir=$1 c=$2 d=$3 cel=$4 modo=$5 extra=$6 out=$1/${2}_${3}.json     # un json por moneda y dia; valido => se salta (idempotencia); un fallo se registra y NO aborta el resto
  python3 -c "import json,sys; json.load(open('$out'))" 2>/dev/null && return 0
  $CP bash -c "ulimit -v 3500000; cd $F7C; exec nice -n 19 ionice -c3 timeout 3000 python3 -I -B f7_agrega_moneda.py $c --modo $modo --celdas $cel --dias $d --p0 P0C8 --out $out --md ${out%.json}.md $extra" >> $LOG 2>&1
  local rc=$?; echo "$(ts) agrega $modo $c $d rc=$rc" >> $LOG; [ $rc -eq 0 ] || rm -f $out; return $rc; }
DEV="2026-11-16 2026-11-17 2026-11-25"; EVAL="2026-11-26 2026-11-27 2026-11-28"; DEVC=${DEV// /,}; EVALC=${EVAL// /,}
# ---- P0C8: sin P0 homogeneo no hay agregado valido (A6): si falta, BLOCKED informado
exige_disco 13 P0C8_A1c8 esencial
python3 -I -B f7_bc.py cola-p0 > $W/P0C8/cola_P0C8.txt || fallo "cola P0C8" 3
orq $W/P0C8/cola_P0C8.txt $W/P0C8/estado F7T2V2-P0C8
for d in $DEV; do python3 -I -B -c "import sys; sys.path.insert(0,'$F7C'); import f7_bc as B; sys.exit(0 if B.completa('P0C8',['$d']) else 1)" || fallo "P0C8 incompleto el $d: sin P0 homogeneo (cupo 8) no hay agregado valido" 4; done
vencido && { echo "$(ts) plazo vencido tras P0C8: FIN" >> $LOG; touch $W/FIN; exit 0; }
# ---- A1 (cupo 8): 80 familias x 3 dias DISENO
python3 -I -B f7_bc.py cola-a1 > $W/A1c8/cola_A1c8.txt || fallo "cola A1c8" 3
orq $W/A1c8/cola_A1c8.txt $W/A1c8/estado F7T2V2-A1c8
vencido && { echo "$(ts) plazo vencido tras A1: FIN" >> $LOG; touch $W/FIN; exit 0; }
exige_disco 11 B esencial
# ---- B0: cribado por dia (celdas A1c8 COMPLETAS, posthoc a posteriori F/banda/R1/R2) -- A2 no entra aun (D1)
NOMBRES=$(python3 -I -B f7_bc.py completas --cola $W/A1c8/cola_A1c8.txt 2>$W/A1c8/incompletas.txt) || fallo "celdas completas A1" 3
[ -n "$NOMBRES" ] || fallo "A1c8 sin ninguna celda completa" 4
echo "$(ts) B0: $(echo $NOMBRES | tr ',' '\n' | wc -l) celdas A1c8 completas; $(cat $W/A1c8/incompletas.txt | cut -c1-200)" >> $LOG
for c in eth sol xrp; do for d in $DEV; do agrega1 $W/B/agg $c $d "$NOMBRES" explora --posthoc; done; done
[ $(ls $W/B/agg/*.json 2>/dev/null | wc -l) -ge 3 ] || fallo "cribado B0 sin agregados suficientes (<3 dia-moneda): no se declara COMPLETE en vacio" 4
python3 -I -B f7_bc.py b --out $W/B >> $LOG 2>&1 || fallo "f7_bc b (candidatas B)"
echo "$(ts) B: $(grep -vc '^$' $W/B/cola_B.txt) dia-sims (solo DISENO)" >> $LOG
if [ -s $W/B/cola_B.txt ] && [ $(grep -vc '^$' $W/B/cola_B.txt) -gt 0 ]; then orq $W/B/cola_B.txt $W/B/estado F7T2V2-B; fi
# ---- B1: agregado EXACTO de las celdas B completas (+ pseudo-celdas DEEPC) y de las A1c8 -> calibracion informativa y finalistas
ETB=$(python3 -I -B -c "
import sys; sys.path.insert(0,'$F7C')
import json,f7_bc as B
cf=json.load(open('$W/B/candidatas_B.json')); ok=[c['etiqueta'] for c in cf['cfgs'] if B.completa(c['etiqueta'],B.DEV)]
ps=[p for p in cf.get('pseudos_deepc',[]) if p.split('+')[0] in ok]
print(','.join(sorted(set(ok))+ps))")
for c in eth sol xrp; do for d in $DEV; do agrega1 $W/B/aggB $c $d "$NOMBRES${ETB:+,$ETB}" explora ""; done; done
python3 -I -B f7_bc.py c --out $W/C --agg $W/B/agg --aggb $W/B/aggB >> $LOG 2>&1 || fallo "f7_bc c (calibracion/finalistas)"
python3 -I -B f7_bc.py cobertura --out $W/COBERTURA >> $LOG 2>&1
echo "$(ts) C: $(grep -vc '^$' $W/C/cola_C.txt) dia-sims" >> $LOG
exige_disco 10 C esencial
if [ $(grep -vc '^$' $W/C/cola_C.txt) -gt 0 ]; then
  orq $W/C/cola_C.txt $W/C/estado F7T2V2-C
  for c in eth sol xrp; do   # C: --modo decide por moneda finalista, 6 dias, celda sup + gemela INF + P0C8; un aborto fail-closed => BLOCKED de esa moneda, sin relajar nada
    CEL=$(python3 -I -B -c "import json; f=json.load(open('$W/C/finalistas_C.json'))['finalistas']['$c']; print(f['celda']+','+f['celda']+'_INF' if f else '')")
    [ -n "$CEL" ] || { echo "$(ts) C $c: sin finalista" >> $LOG; continue; }
    OUT=$W/C/decide_$c.json; rm -f $OUT
    $CP bash -c "ulimit -v 3500000; cd $F7C; exec nice -n 19 ionice -c3 timeout 3000 python3 -I -B f7_agrega_moneda.py $c --modo decide --celdas $CEL --dias $DEVC,$EVALC --p0 P0C8 --out $OUT --md ${OUT%.json}.md" >> $LOG 2>&1; RC=$?
    if [ $RC -eq 0 ]; then echo "$(ts) C $c decide COMPLETE (PROVISIONAL: EVAL consumida)" >> $LOG; else echo "$(ts) C $c decide BLOCKED rc=$RC (fail-closed A1-A6)" >> $LOG; echo "BLOCKED rc=$RC" > $W/C/BLOCKED_$c; fi
  done
  # C-conjunta (runner v6 cubre la ruta por moneda): ACOPLAMIENTO entre monedas con cupo 8
  python3 -I -B f7_bc.py conj --out $W/C >> $LOG 2>&1 || echo "$(ts) conj: fallo de planificacion (informativo)" >> $LOG
  if [ -s $W/C/cola_CONJ.txt ]; then
    orq $W/C/cola_CONJ.txt $W/C/conj_estado F7T2V2-CONJ; RC=$?
    if [ $RC -eq 0 ]; then
      ETQ=$(python3 -I -B -c "import json; print(json.load(open('$W/C/conjunta_plan.json'))['etiqueta'])")
      for c in $(python3 -I -B -c "import json; print(' '.join(json.load(open('$W/C/conjunta_plan.json'))['coins']))"); do
        SOLO=$(python3 -I -B -c "import json; print(json.load(open('$W/C/finalistas_C.json'))['finalistas']['$c']['celda'])")
        $CP bash -c "ulimit -v 3500000; cd $F7C; exec nice -n 19 ionice -c3 timeout 3000 python3 -I -B f7_agrega_moneda.py $c --modo explora --celdas $ETQ,$SOLO --dias $DEVC,$EVALC --p0 P0C8 --out $W/C/conj_$c.json --md $W/C/conj_$c.md" >> $LOG 2>&1; echo "$(ts) conj agregado $c rc=$?" >> $LOG
      done
      python3 -I -B f7_bc.py conj-informe --out $W/C >> $LOG 2>&1
    fi
  fi
else echo "$(ts) C: sin finalistas (no se rellena)" >> $LOG; fi
echo "$(ts) FIN B/C (informe: $W/C/finalistas_C.json, decide_*.json/md, COBERTURA/cobertura_real.md)" >> $LOG
touch $W/FIN_BC
# ---- A2 (D1): AMPLIA la cartera (rotaciones de K_DEEP de las 80 familias, cupo 8); nunca bloquea B/C (ya terminados). Lo que gane = ampliaciones post-FREEZE.
vencido && { echo "$(ts) plazo vencido tras B/C: A2 no se lanza" >> $LOG; touch $W/FIN; exit 0; }
python3 -I -B -c "
import sys; sys.path.insert(0,'$F7C')
import f7_cribado as CR, f7_cobertura as CO
print('\n'.join(CR.cola_a2(CO.familias(), c8=True)))" > $W/A2c8/cola_A2c8.txt || fallo "cola A2c8" 3
# A2 en dos mitades (rotacion de K_DEEP A y B, ~2,4 GB cada una): cada una exige 14 GB libres (OPCIONAL: se omite sin bloquear nada)
for R in A B; do
  grep -E "^# |_kd${R}_c8 " $W/A2c8/cola_A2c8.txt > $W/A2c8/cola_A2c8_$R.txt
  exige_disco 14 A2$R opcional && orq $W/A2c8/cola_A2c8_$R.txt $W/A2c8/estado_$R F7T2V2-A2c8-$R
done
python3 -I -B f7_bc.py cobertura --out $W/COBERTURA >> $LOG 2>&1
echo "$(ts) FIN tanda2 v2 (A2 incluido o PARTIAL por plazo; ampliaciones post-FREEZE: ver COBERTURA)" >> $LOG; touch $W/FIN; exit 0
