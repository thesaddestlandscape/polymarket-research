#!/bin/bash
# lanza_regA_05_15n_4dic.sh (4-Dic, engineer; PREPARADO, NO LANZADO). Regimen A, 05..15-N (11 dias; fee 0,07 real). Objetivo: medir AS con mas dias (solo ventanas clase causal `lo`; suelo hi=0 medido en 05-15: suelo_ventana_DIA.json) y, APARTE, re-valorar a fee 0,01 (contrafactual etiquetado, recotiza_regB_contrafactual_4dic.py). Autoriza ENMIENDA_DEV_2_4dic.md (+.sha256).
# Modos: DRY=1 (por defecto) = comprueba entradas por dia y escribe el plan, NO ejecuta nada pesado. Para ejecutar: DRY=0 y existir $O/GO_REGA (lo crea el chief tras tests verdes). Prioridad: DETRAS de 24/18/16v3/17v3: espera $O/FIN_V2, el FIN de lanza_f7_118 y lanza_units_camplio; STOP: $O/STOP_V2 o $O/STOP_REGA. cron_pesado sin anidar, ulimit, franja 06:00-09:30Z (run_f7 rc 75 / lib_cadena espera).
# Por dia D (sellos $O/.okv2_PREP_D = pipeline hecho): S2 motor etapa1+etapa2 (run_motor_29nov.sh; idempotente por salida) -> S3 r1_ref_ms2 -> S4 r5b_extrae_v3 (COMPLETE|PARTIAL por moneda; XRP entra todo dia con cinta: si PARTIAL queda en BUSC_PARTIAL, nunca como 0) -> S5 r5_l2_v3 + enlaza_alt -> sims S1+P2 (45 celdas/dia, run_f7_dia_v5 con excluir_ventanas_5m) -> units (f7_units_v4) -> contrafactual fee 0,01 por dia. 118 F7 por dia: OPCIONAL (F7_118=1; ~9 h/dia segun medida 24-N; no incluido por defecto).
# Cinta (S1) y gmap (sa_r1) ya existen para 05-15 (comprobado en DRY); si faltan, el dia se marca FALTA_ENTRADA y se salta (missing != 0). Hasta 12:25-15:50Z/10-12Z lib_cadena.espera pausa las etapas pesadas del pipeline (misma regla que la cadena diaria).
set -u
export F7_RUNNER=$(cd "$(dirname "$0")" && pwd)/f7_runner_v9.py F7_FREC=$(cd "$(dirname "$0")" && pwd)/f7_frec_k6r_v9_rapido.py F7_CB_CACHE=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/l2v3/rapido/cbcache   # RAPIDA: runner v9 (carga_binance memoizada por dia; regresion byte a byte en rapido/)
DRY=${DRY:-1}; AQ=$(cd "$(dirname "$0")" && pwd); F=/root/polymarket-research-datalogs/exp5bis_27nov/paso3; H=$F/sesgo_motor_29nov/ms2ref; O=$H/l2v3; CI=$F/cierre_29nov; E=$F/frecuencia_30nov/f4/f7/c_amplio_3dic/estado; Z=$F/frecuencia_30nov/f4/f7/c_amplio_3dic
EXP=/root/polymarket-research/experimentos/5m_barato/exp5bis_27nov; CP=/root/polymarket-research/scripts/cron_pesado.sh; LOG=$O/lanza_regA.log; PLAN=$O/regA_plan.tsv; DIAS=${DIAS:-"2026-11-15 2026-11-12 2026-11-11 2026-11-09 2026-11-10 2026-11-05 2026-11-13 2026-11-14 2026-11-06 2026-11-07 2026-11-08"}   # RAPIDA (d): orden por cobertura esperada (proxy: MB de libro5_ms del dia, completo=1,97-2,00 GB; 05-15: 84,66,50,50,86,85,92,116,80,74,100 %); la cobertura REAL la da cobertura_D.json tras extraer
ts(){ date -u +%FT%TZ; }; log(){ echo "$(ts) $*" >> $LOG; }; TG(){ /usr/bin/python3 -c 'import sys; sys.path.insert(0, "/root/polymarket-research"); from shadow_digest import enviar_telegram as e; e(sys.argv[1])' "$1" >/dev/null 2>&1; }
parar(){ { [ -f $O/STOP_V2 ] || [ -f $O/STOP_REGA ]; } && { log STOP; TG "regimen A 05-15N: STOP"; exit 0; }; }
franja(){ local h=$((10#$(date -u +%H%M))); [ $h -ge 600 ] && [ $h -lt 930 ]; }   # ronda 7: rc 75 en franja no gasta intentos
UX=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4_dias_extra/f7/units; MOT=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4_dias_extra/motor
unit_ok(){ local f; f=$(ls $MOT/$1/*_inf/frec_$2.json 2>/dev/null | head -1); [ -n "$f" ] && [ -s $UX/$1_$2.pkl ] && [ $UX/$1_$2.pkl -nt "$f" ]; }   # cron_pesado da rc 0 aunque OMITA: se verifica el fichero (existe, no vacio, mas nuevo que frec_DIA.json)
genera_unit(){ local c=$1 d=$2 lg=$3 i; for i in 1 2 3; do unit_ok $c $d && return 0; parar; $CP bash -c "ulimit -v 3500000; cd $AQ; nice -n 19 ionice -c3 python3 -I -B f7_units_v4.py $c $d" < /dev/null >> $lg 2>&1; unit_ok $c $d && return 0; sleep 120; done; return 1; }
entradas(){ local d=$1 f=""; [ -s $CI/cinta/cinta_manifest_$d.json ] || f="$f cinta"; [ -s /root/polymarket-research-datalogs/sa_r1/gmap_$d.json ] || f="$f gmap"; [ -s /root/polymarket-research-datalogs/sa_ms2/ms2_$d.npz ] || f="$f sa_ms2"; [ -s $O/suelo_ventana_$d.json ] || f="$f suelo"
  compgen -G "/mnt/HC_Volume_106538179/libro5_ms*/libro5_ms_${d}_*" >/dev/null || compgen -G "/mnt/HC_Volume_106538179/keep_libro5_ms_prot_permanente/libro5_ms_${d}_*" >/dev/null || f="$f libro5_ms"; echo "${f:-OK}"; }
nhi(){ python3 -I -c "
import json;j=json.load(open('$O/suelo_ventana_$1.json'));print(sum(v for k,v in j.get('por_clase',j).items() if isinstance(v,(int,float)) and 'hi' in k) if isinstance(j,dict) else '?')" 2>/dev/null || echo '?'; }
if [ $DRY = 1 ]; then : > $PLAN; for d in $DIAS; do echo -e "$d\t$(entradas $d)\tmotor_et1=$([ -s $CI/motor/etapa1_$d.json ] && echo hecho || echo pend)\tmotor_et2=$([ -s $CI/motor/fn5bis_celdas_$d.pkl ] && echo hecho || echo pend)\tr1=$([ -s $H/r1_ord_$d.pkl ] && echo hecho || echo pend)\tr5v3=$([ -s $H/r5_l2_${d}_v3.pkl ] && echo hecho || echo pend)\tsello_prep=$([ -f $O/.okv2_PREP_$d ] && echo si || echo no)" >> $PLAN; done; cat $PLAN; echo "DRY=1: nada ejecutado. Plan en $PLAN"; exit 0; fi
[ -f $O/GO_REGA ] || { echo "falta $O/GO_REGA (lo crea el chief tras tests verdes)"; exit 5; }
(cd $Z && sha256sum -c --quiet ENMIENDA_DEV_2_4dic.md.sha256) || { echo "ENMIENDA_DEV_2 sin sha256 valido"; exit 4; }
exec 7>$O/lanza_regA.lock; flock -n 7 || { echo "otro vivo"; exit 6; }
log "arranque regimen A (espera FIN_V2 + 118 + units C AMPLIO)"; TG "regimen A 05-15N: preparado, espera a los 4 dias extra"
while :; do parar; [ -f $O/FIN_V2 ] && grep -q "FIN" $O/lanza_f7_118.log 2>/dev/null && grep -q "FIN" $O/lanza_units_camplio.log 2>/dev/null && break; sleep 600; done
source $H/lib_cadena.sh; cd $H; NOCHE=1; ULIM=8000000; FALLO=""
CEL=$(mktemp); awk '$2=="2026-11-17"' $E/cola_S1.txt $E/cola_P2.txt > $CEL.all; if [ -s $O/regA_tier1.txt ] && [ "${TIER:-1}" = 1 ]; then grep -wFf $O/regA_tier1.txt $CEL.all > $CEL; else cp $CEL.all $CEL; fi; log "celdas por dia: $(wc -l < $CEL) (TIER=${TIER:-1}; regA_tier1.txt: $([ -s $O/regA_tier1.txt ] && wc -l < $O/regA_tier1.txt || echo ausente))"
for d in $DIAS; do parar; [ -f $O/.okv2_REGA_$d ] && continue
  en=$(entradas $d); [ "$en" = OK ] || { log "$d FALTA_ENTRADA: $en"; echo "$d FALTA_ENTRADA $en" >> $O/regA_faltantes.txt; continue; }
  if [ ! -f $O/.okv2_PREP_$d ]; then
    $EXP/run_motor_29nov.sh etapa1 $d && $EXP/run_motor_29nov.sh etapa2 $d; [ -s $CI/motor/etapa1_$d.json ] && [ -s $CI/motor/fn5bis_celdas_$d.pkl ] || { log "$d motor FALLO"; echo "$d motor" >> $O/regA_fallidas.txt; continue; }
    corre .sello_cf_r1_$d "r1_ord_$d.pkl r1_dia_$d.json" r1_ref_ms2.py $d || { log "$d r1 FALLO"; echo "$d r1" >> $O/regA_fallidas.txt; continue; }
    while [ "$(df -BG --output=avail /mnt/HC_Volume_106538179 | tail -1 | tr -dc 0-9)" -lt 9 ]; do parar; [ -f $O/.aviso_disco ] || { touch $O/.aviso_disco; TG "regimen A: disco /mnt < 9 GB libres; espero antes de extraer $d (d_DIA ~1,7 GB)"; }; sleep 600; done; rm -f $O/.aviso_disco
    espera; $CP bash -c "ulimit -v 3000000; export H_DIR=$H; nice -n 19 ionice -c3 bash $AQ/r5b_extrae_v3.sh $d" >> $O/ext_$d.log 2>&1; [ -s $O/cobertura_$d.json ] || { log "$d extraccion FALLO"; echo "$d extrae" >> $O/regA_fallidas.txt; continue; }
    $CP bash -c "ulimit -v 8000000; cd $H; R5_L2D=$O/ nice -n 19 ionice -c3 python3 -I -B -u $AQ/r5_l2_v3.py $d _v3" >> $O/etapa_v2_R5_$d.log 2>&1; [ -s $H/r5_l2_${d}_v3.pkl ] || { log "$d r5 FALLO"; echo "$d r5" >> $O/regA_fallidas.txt; continue; }
    bash $AQ/enlaza_alt.sh $d; rm -f $O/d_$d.csv; touch $O/.okv2_PREP_$d; log "$d PREP OK (cobertura: $(python3 -I -c "import json;print(json.load(open('$O/cobertura_$d.json')).get('estado_por_moneda',json.load(open('$O/cobertura_$d.json')).get('estado')))" 2>/dev/null))"
  fi
  n=0; f=0
  while read -r c _ w envs; do
    i=0; while :; do parar; bash $AQ/run_f7_dia_v5.sh $c $d $w $envs < /dev/null >> $O/units_regA_$d.log 2>&1; rc=$?; [ $rc = 75 ] || break; franja || { i=$((i+1)); [ $i -ge 40 ] && break; }; sleep 300; done
    [ $rc = 0 ] && n=$((n+1)) || { f=$((f+1)); echo "$c $d rc=$rc" >> $O/regA_sims_fallidas.txt; }
  done < $CEL
  m=0; while read -r c _; do genera_unit $c $d $O/units_regA_$d.log && m=$((m+1)) || echo "$c $d units" >> $O/regA_fallidas.txt; done < $CEL
  if [ $f = 0 ] && [ $m = $(wc -l < $CEL) ] && python3 -I $AQ/recotiza_regB_contrafactual_4dic.py $d --units-root /root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4_dias_extra/f7/units --out $O/regA_contrafactual_fee001_$d.csv >> $O/units_regA_$d.log 2>&1 && [ -s $O/regA_contrafactual_fee001_$d.csv ]; then touch $O/.okv2_REGA_$d; else log "$d SIN sello REGA (sims fallidas $f, units $m, o contrafactual ausente/vacio)"; TG "regimen A $d: sin sello (sims fallidas $f, units $m); no se da por hecho"; fi
  rm -f $O/rapido/cbcache/carga_binance_${d}_*.pkl; python3 -I $AQ/resumen_regA_parcial_4dic.py >> $LOG 2>&1
  log "$d sims $n/$(wc -l < $CEL) fallidas $f units $m/$(wc -l < $CEL)"; TG "regimen A $d: sims $n/$(wc -l < $CEL), units $m/$(wc -l < $CEL) (fallidas $f)"
done
log FIN; touch $O/FIN_REGA; TG "regimen A 05-15N: FIN (ver $LOG, faltantes en regA_faltantes.txt)"; rm -f $CEL
