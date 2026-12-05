#!/bin/bash
# cadena_dias_extra_5dic.sh (5-Dic, ronda 19, version minima por orden de Javi). Flujo unico: esperar FIN de C AMPLIO -> huella de ENTRADAS+CODIGO -> pasos en orden -> huella final -> COMPLETE solo si todo OK y las huellas son iguales -> ULTIMO_COMPLETO.
# Cada corrida escribe SOLO en $RUNS/<ts>/ (f4, r5, ms2ref_alt, p2_labels, zonas, res, logs, huellas, run_manifest.json); sin reanudacion: interrumpida o fallida = PARTIAL/FAILED y la siguiente empieza otro directorio desde cero. Los lectores leen los ORIGINALES.
# Sin FIN de C AMPLIO termina BLOCKED (rc 4) sin escribir nada. Paso = rc 0 y todas sus salidas existen, no vacias y mas nuevas que el marcador; si no, FALLO y sus dependientes no corren (los independientes siguen).
# Huella = sha256 de TODOS los ficheros (find) bajo: estado/ de C AMPLIO; por dia de la corrida l2v3/*_D.* y cinta/*_D.*; manifest sellado; semillas | y de todos los .py/.sh de los directorios de codigo. Si difieren al terminar -> PARTIAL con motivo y lista.
# Cola ESTRICTA en todo trabajo pesado (cron_pesado_estricto.sh: omitido -> rc 75 -> reintento) y nunca dentro de 06:00-09:30Z. La extraccion r5b NO es parte de la cadena (se exige hecha: extr_ok).
# Salida: rc 0 COMPLETE | 1 PARTIAL | 2 FAILED | 4 BLOCKED. Variables CAD_* solo para tests. Parar: kill (queda PARTIAL).
set -u
AQ=$(cd "$(dirname "$0")" && pwd); ZAQ=${CAD_ZAQ:-$(cd "$AQ/../zonas_estables_4dic" && pwd)}
F=${CAD_F:-/root/polymarket-research-datalogs/exp5bis_27nov/paso3}
H=$F/sesgo_motor_29nov/ms2ref; O=$H/l2v3; B7=$F/frecuencia_30nov; P=$B7/f4/f7/c_amplio_3dic; E=$P/estado; AMD=$P/alpha_miner_paso2_4dic; RUNS=${CAD_RUNS:-$B7/dias_extra_runs}
CINTA=${CINTA_DIR:-$F/cierre_29nov/cinta}; SELLADO=${SELLADO_MANIFEST:-$P/combos_exhaustivos_4dic/manifest_tabla.json}
CP=${CAD_CP:-/root/polymarket-research/scripts/cron_pesado_estricto.sh}; CP_WAIT=${CAD_CP_WAIT:-7200}; export F7_CP=$CP
PYM="python3 -I -B $AQ/cadena_manifest_5dic.py"; RUN4=${CAD_RUN_V4:-$AQ/run_f7_dia_v4.sh}
R5_CMD=${CAD_R5_CMD:-python3 -I -B -u $AQ/r5_l2_v3.py}; ENLAZA=${CAD_ENLAZA:-$AQ/enlaza_alt.sh}; UNITS_CMD=${CAD_UNITS_CMD:-python3 -I -B $AQ/f7_units_v4.py}
CMP_S1=${CAD_CMP_S1:-python3 -I -B $AQ/compara_regresion_25n.py}; CMP_F7=${CAD_CMP_F7:-python3 -I -B $AQ/compara_regresion_f7_v2.py}; PARTIAL_CMD=${CAD_PARTIAL_CMD:-python3 -I -B $AQ/partial_de_cobertura_4dic.py}
VISTA_CMD=${CAD_VISTA_CMD:-python3 -I -B $AQ/arma_vista_mixta_4dic.py}; SEM_CMD=${CAD_SEM_CMD:-python3 -I -B $AQ/semillas_a_casillas_4dic.py}
ZON_CMD=${CAD_ZON_CMD:-/usr/bin/python3 -I -B am_zonas_estables_4dic.py}; BUSC_CMD=${CAD_BUSC_CMD:-python3 -I -B f7_carteras_buscador_4dic_v4.py}
COLA118=${CAD_COLA118:-$AQ/cola_f7_118_4dic.txt}; N118=${CAD_N118:-118}; NCA=${CAD_NCA:-45}; POLL=${CAD_POLL:-300}; ESPERA_MAX=${CAD_ESPERA_MAX:-86400}
DIAS4="2026-11-24 2026-11-18 2026-11-16 2026-11-17"; DREG=2026-11-25
CR1=B_W1_K6R30_on_sinG_W0_c8_F1_vigente_dup0; ARGS1="F7_KSEM=K6R30 F4_MODE=pcp F4_UP=vigente_sup K6R_F=F1 F7_MAX_VIVAS=8 F7_SLUG_CAP=1 F7_BANDA_EJEC=1"; CR2=B_W1_K6R_on_G250_W0_c8_ninguno_L030_dup0
X=/root/polymarket-research/experimentos/5m_barato; AM=/root/polymarket-research/misiones/5m_barato/alpha_miner_B_F5_15nov/f5_v4_17nov   # codigo: dir[:profundidad]
CODIGO_DIRS=${CAD_CODIGO_DIRS:-"$AQ $ZAQ $X/exp5bis_27nov $X/capacidad_b_27nov $X/f7_combinacion_2dic $AM /root/polymarket-research-dev-bk-f4/experimentos/5m_barato/b_k_ejecutor /root/polymarket-research-dev-bk/experimentos/5m_barato/b_k_ejecutor /root/polymarket-research-dev/misiones/5m_barato/sonda1/p2/escalera_B /root/polymarket-research-dev-bk:1 /root/polymarket-research-dev-bk-f4:1"}
ts(){ date -u +%FT%TZ; }
extr_ok(){ local d=$1 f; for f in d_$d.csv s_$d.csv g_$d.csv tok_$d.txt files_$d.txt; do [ -s "$O/$f" ] && [ "$O/cobertura_$d.json" -nt "$O/$f" ] || return 1; done   # r5b_extrae escribe la cobertura la ULTIMA
  python3 -I -B -c 'import json,sys; j=json.load(open(sys.argv[1])); assert j["version"]=="v3.1" and j["dia"]==sys.argv[2] and j["estado_por_moneda"]' "$O/cobertura_$d.json" "$d" 2>/dev/null; }
# ---------------------------------------------------------------- 1) esperar el FIN de C AMPLIO (por CONTENIDO); sin FIN -> BLOCKED sin escribir nada
while :; do r=$($PYM camplio "$P" 2>&1); rc=$?; [ $rc = 0 ] && break
  { [ $rc = 3 ] || [ $SECONDS -ge $ESPERA_MAX ]; } && { echo "BLOCKED: C AMPLIO sin FIN ($r): no se escribe nada"; exit 4; }; sleep "$POLL"; done
# ---------------------------------------------------------------- directorio PROPIO y NUEVO
mkdir -p "$RUNS" || exit 1; R=$RUNS/$(date -u +%Y%m%dT%H%M%SZ); mkdir "$R" 2>/dev/null || { R=${R}_$$; mkdir "$R" || exit 1; }
LOGD=$R/logs; RES=$R/res; HUE=$R/huellas; TMPD=$R/tmp; F4X=$R/f4; UX=$F4X/f7/units; MOT=$F4X/motor; ZO=$R/zonas; R5D=$R/r5; ALT=$R/ms2ref_alt
mkdir -p "$LOGD" "$RES" "$HUE" "$TMPD" "$F4X" "$ZO" "$R5D" "$ALT" "$R/p2_labels" || exit 1
echo $$ > "$R/cadena.pid"; exec >> "$R/stdout.log" 2>&1
export F7_F4_ROOT=$F4X F7_ALT=$ALT F7_P2_LABELS=$R/p2_labels R5_OUT=$R5D ENL_R5=$R5D ENL_ALT=$ALT F4X_RUN=$F4X   # los runners escriben SOLO aqui
declare -A EST; PASOS=$TMPD/pasos.tsv; : > $PASOS; INICIO=$(ts); FINAL=""; MOTIVO=""; MSG=""; PART=""
log(){ echo "$(ts) $*" >> "$R/cadena.log"; }
cierre_run(){ local fin="" reg=(); [ -n "$FINAL" ] && { fin=$(ts); reg=(--registro --calldata "$H/calldata.json"); }   # run_manifest.json; el sello de latencias es solo registro
  $PYM run-manifest "$R/run_manifest.json" --job cadena_dias_extra_5dic --estado "${FINAL:-RUNNING}" --motivo "$MOTIVO" --inicio "$INICIO" --fin "$fin" --pid $$ --paso-tsv "$PASOS" --huellas "$HUE" --dias "$DIAS4 $DREG" \
    --params "NCA=$NCA N118=$N118 run=$R" --repro "bash $AQ/cadena_dias_extra_5dic.sh" "${reg[@]}" > /dev/null 2>&1; }
trap 'FINAL=PARTIAL; MOTIVO=${MOTIVO:-interrumpido}; cierre_run; exit 1' TERM INT HUP
# ---------------------------------------------------------------- 2) huellas de ENTRADAS y CODIGO (find -type f sobre las raices enteras)
hashea(){ [ -s "$1" ] && nice -n 19 ionice -c3 xargs -d '\n' sha256sum < "$1" > "$2" 2>> "$HUE/huella.err"; }
huella_entradas(){ local lst=$TMPD/lista_entradas.txt d c; { find -L "$E" -type f; for d in $DREG $DIAS4; do find -L "$O" -maxdepth 1 -type f -name "*_$d.*"; find -L "$CINTA" -maxdepth 1 -type f -name "*_$d.*"; done
    printf '%s\n' "$SELLADO"; for c in eth xrp sol; do [ -e "$AMD/zonas_estables_3dias_$c.json" ] && echo "$AMD/zonas_estables_3dias_$c.json"; done; } 2>> "$HUE/huella.err" | sort -u > "$lst"
  grep -q "^$E/" "$lst" || return 1; for d in $DREG $DIAS4; do grep -q "^$O/.*_$d\." "$lst" && grep -q "^$CINTA/.*_$d\." "$lst" || return 1; done; hashea "$lst" "$1"; }
huella_codigo(){ local lst=$TMPD/lista_codigo.txt e dir dep; : > "$lst"
  for e in $CODIGO_DIRS; do dir=${e%%:*}; dep=${e#*:}; [ "$dep" = "$e" ] && dep=""; [ -d "$dir" ] || return 1; find "$dir" ${dep:+-maxdepth $dep} -type f \( -name '*.py' -o -name '*.sh' \) >> "$lst" 2>> "$HUE/huella.err" || return 1; done
  sort -u "$lst" -o "$lst"; hashea "$lst" "$1"; }
log "arranque (run $R pid $$)"; cierre_run
huella_entradas "$HUE/entradas_inicio.sha256" && huella_codigo "$HUE/codigo_inicio.sha256" || { FINAL=FAILED; MOTIVO=huella_inicial_fallida; cierre_run; exit 2; }
# ---------------------------------------------------------------- utilidades de pasos
franja(){ local h=${CAD_HHMM_FAKE:-$(date -u +%H%M)}; h=$((10#$h)); [ $h -ge 600 ] && [ $h -lt 930 ]; }
cola_max(){ local h=${CAD_HHMM_FAKE:-$(date -u +%H%M)} s w; h=$((10#$h)); s=$((21600 - (h / 100 * 3600 + h % 100 * 60))); [ $s -le 0 ] && s=$((s + 86400)); w=$((s - 120)); [ $w -gt $CP_WAIT ] && w=$CP_WAIT; [ $w -lt 60 ] && w=60; echo $w; }   # la espera en cola no cruza las 06:00Z
cp_retry(){ local i=0 rc; while :; do while franja; do sleep "$POLL"; done; export CRON_PESADO_WAIT=$(cola_max); "$@"; rc=$?; [ $rc = 75 ] || return $rc; i=$((i+1)); [ $i -ge 40 ] && return 75; sleep "$POLL"; done; }
nota(){ printf '%s\t%s\t%s\n' "$1" "$2" "${3:-}" >> "$PASOS"; cierre_run; }
fallo(){ EST[$1]=fallo; log "FALLO $1: $2"; nota "$1" fallo "$2"; return 1; }
okp(){ EST[$1]=ok; nota "$1" ok "${2:-}"; }
req(){ local n=$1 d; shift; for d in "$@"; do [ "${EST[$d]:-pend}" = ok ] || { EST[$n]=bloq; nota "$n" bloqueado "depende de $d (${EST[$d]:-pend})"; return 1; }; done; return 0; }
paso(){ local n=$1 sal=$2 mk=$TMPD/mk_$1 x rc; shift 2; : > $mk; MSG=""; "$@"; rc=$?
  [ $rc = 0 ] || { fallo "$n" "rc=$rc $MSG"; return 1; }
  for x in $sal; do [ -s "$x" ] && [ "$x" -nt "$mk" ] || { fallo "$n" "salida ausente, vacia o no mas nueva que el marcador: $x"; return 1; }; done; okp "$n"; }
grupo_fin(){ if [ $2 = 0 ]; then okp "$1" "$3 celdas"; else fallo "$1" "$2 celdas fallidas de $3"; fi; }
sim_cmd(){ local run=$1 c=$2 d=$3 w=$4 envs=$5; bash $run $c $d $w $envs < /dev/null >> "$LOGD/sims_$d.log" 2>&1; }
unit_cmd(){ $CP bash -c "ulimit -v 3500000; cd $AQ; nice -n 19 ionice -c3 $UNITS_CMD $1 $2 --motor-root $F4X/ --units-root $F4X/f7/" < /dev/null >> "$3" 2>&1; }
c_simunit(){ cp_retry sim_cmd "$@" || return $?; cp_retry unit_cmd $2 $3 "$6"; }
pat_sim(){ echo "$MOT/$1/*_inf/frec_$2.json $MOT/$1/*_inf/f7_modulos_$2.json"; }
r5_cmd(){ $CP bash -c "ulimit -v 8000000; cd $H; R5_L2D=$O/ nice -n 19 ionice -c3 $R5_CMD $1 _v3" >> "$LOGD/r5_$1.log" 2>&1; }
# ---------------------------------------------------------------- 3) pasos (plantilla C AMPLIO = S1+P2 del 17-N; n distinto de lo esperado = FALLO)
PL_CA=$TMPD/plantilla_ca.txt
plantillas(){ { awk '$2=="2026-11-17"' $E/cola_S1.txt; awk '$2=="2026-11-17"' $E/cola_P2.txt; } > $PL_CA 2>/dev/null; local n u n1; n=$(wc -l < $PL_CA); u=$(cut -d' ' -f1 $PL_CA | sort -u | wc -l); n1=$(grep -c . $COLA118 2>/dev/null)
  [ "$n" -gt 0 ] && [ "$n" = "$NCA" ] && [ "$u" = "$n" ] && [ "${n1:-0}" = "$N118" ] && [ "$N118" -gt 0 ] || { fallo PLANTILLA "plantilla C AMPLIO n=$n unicos=$u (esperadas $NCA) o cola F7 n=${n1:-0} (esperadas $N118)"; return 1; }; okp PLANTILLA; }
paso_r5(){ local d=$1 n=R5_$1; extr_ok $d || { fallo $n "extraccion v3 de $d ausente o cobertura no v3.1 (precondicion)"; return 1; }
  paso $n "$R5D/r5_l2_${d}_v3.pkl $R5D/r5_snap_${d}_v3.pkl $ALT/r5_l2_$d.pkl $ALT/r5_snap_$d.pkl" c_r5 $d; }
c_r5(){ cp_retry r5_cmd $1 || return $?; bash $ENLAZA $1 >> "$LOGD/r5_$1.log" 2>&1 || { MSG="enlaza_alt fallo"; return 1; }; }
paso_reg_s1(){ req REG_S1 R5_$DREG || return 1; paso REG_S1 "$(pat_sim $CR1 $DREG) $RES/regresion_25n.json" c_reg_s1; }
c_reg_s1(){ F7_SIN_EXCLUIR=1 cp_retry sim_cmd "$RUN4" $CR1 $DREG 0 "$ARGS1" || return $?; $CMP_S1 $CR1 > $RES/regresion_25n.json 2>&1 || { MSG="la regresion 25-N DIFIERE de la sellada"; return 1; }; }
paso_reg_f7(){ local w e; req REG_F7 REG_S1 PLANTILLA || return 1; w=$(grep "^$CR2 " $COLA118 | awk '{print $2}'); e=$(grep "^$CR2 " $COLA118 | cut -d' ' -f3-); [ -n "$w" ] || { fallo REG_F7 "celda deep $CR2 no esta en la cola F7"; return 1; }
  paso REG_F7 "$(pat_sim $CR2 $DREG) $UX/${CR2}_$DREG.pkl $RES/regresion_f7_25n.json" c_reg_f7 "$w" "$e"; }
c_reg_f7(){ F7_SIN_EXCLUIR=1 cp_retry sim_cmd "$RUN4" $CR2 $DREG "$1" "$2" || return $?; cp_retry unit_cmd $CR2 $DREG "$LOGD/units_reg.log" || return $?; $CMP_F7 $CR2 > $RES/regresion_f7_25n.json 2>&1 || { MSG="la regresion F7 25-N DIFIERE de la sellada"; return 1; }; }
paso_sims(){ local d=$1 n=SIMS_$1 c w envs fall=0; req $n R5_$d REG_F7 PLANTILLA || return 1
  while read -r c _ w envs; do paso SIM_${c}_$d "$(pat_sim $c $d)" cp_retry sim_cmd "$RUN4" $c $d "$w" "$envs" || fall=$((fall+1)); done < $PL_CA; grupo_fin $n $fall "$(wc -l < $PL_CA)"; }
paso_u118(){ local d=$1 n=U118_$1 c w envs fall=0; req $n R5_$d REG_F7 PLANTILLA || return 1
  while read -r c w envs; do paso U_${c}_$d "$(pat_sim $c $d) $UX/${c}_$d.pkl" c_simunit "$RUN4" $c $d "$w" "$envs" "$LOGD/units_$d.log" || fall=$((fall+1)); done < $COLA118; grupo_fin $n $fall "$(wc -l < $COLA118)"; }
paso_uca(){ local d=$1 n=UCA_$1 c fall=0; req $n SIMS_$d PLANTILLA || return 1
  for c in $(cut -d' ' -f1 $PL_CA); do paso UCA_${c}_$d "$UX/${c}_$d.pkl" cp_retry unit_cmd $c $d "$LOGD/units_ca_$d.log" || fall=$((fall+1)); done; grupo_fin $n $fall "$(wc -l < $PL_CA)"; }
cfg_etapa(){ case $1 in
  E1_24N)  ET_TAGS="2026-11-16@sellado,2026-11-17@sellado,2026-11-24@extra,2026-11-25@sellado"; ET_DIR=$ZO/r1_24n; ET_REQ="2026-11-24"; ET_CART=E1_24N;;
  E2_4DIAS) ET_TAGS="2026-11-16@extra,2026-11-17@extra,2026-11-18@extra,2026-11-24@extra,2026-11-25@sellado"; ET_DIR=$ZO/r2_4dias; ET_REQ="2026-11-24 2026-11-18 2026-11-16 2026-11-17"; ET_CART=E2_4DIAS;;
  E2b_sens_L2) ET_TAGS="2026-11-16@sellado,2026-11-17@sellado,2026-11-18@extra,2026-11-24@extra,2026-11-25@sellado"; ET_DIR=$ZO/r2b_sens_l2_selladas; ET_REQ="2026-11-18 2026-11-24"; ET_CART="";;
  esac; ET_DIAS=$(echo "$ET_TAGS" | sed 's/@[a-z]*//g'); }
partial_etapa(){ PART=$($PARTIAL_CMD ${ET_TAGS//,/ } 2>$TMPD/partial.err) || { fallo "$1" "sin cobertura/cinta/sello validos (fail-closed): $(head -c 300 $TMPD/partial.err)"; return 1; }; }
paso_tabla(){ local et=$1 n=TABLA_$1 d rq=""; cfg_etapa $et; for d in $ET_REQ; do rq="$rq U118_$d"; done; req $n $rq || return 1; partial_etapa $n || return 1
  paso $n "$ET_DIR/zonas_tabla_manifest.json $ET_DIR/manifest_tabla.json $ET_DIR/etiquetas.npz $ET_DIR/tabla_eth.npz $ET_DIR/tabla_sol.npz $ET_DIR/tabla_xrp.npz" c_tabla "$ET_TAGS" "$ET_DIR" "$PART" "$et"; }
tabla_cmd(){ $CP bash -c "ulimit -v 3000000; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1; cd $ZAQ; nice -n 19 ionice -c3 $ZON_CMD tabla --dias $1 --out $2 --partial '$3' --sin-puerta" < /dev/null >> "$LOGD/TABLA_$4.log" 2>&1; }
c_tabla(){ mkdir -p "$2"; cp_retry tabla_cmd "$@"; }
paso_zonas(){ local n=ZONAS_$1; cfg_etapa $1; req $n TABLA_$1 || return 1; paso $n "$ET_DIR/zonas.json" c_zonas "$ET_DIR" "$1"; }
zonas_cmd(){ $CP bash -c "ulimit -v 3000000; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1; cd $ZAQ; nice -n 19 ionice -c3 $ZON_CMD zonas --tabla-dir $1 --out $1/zonas.json --nb 2000 --placebo 10 --sin-puerta" < /dev/null >> "$LOGD/ZONAS_$2.log" 2>&1; }
c_zonas(){ cp_retry zonas_cmd "$@"; }
paso_carteras(){ local et=$1 n=CARTERAS_$1 out sm="" c d rq=""; cfg_etapa $et; out=$ZO/carteras_v4/$ET_CART; for d in $ET_REQ; do rq="$rq U118_$d UCA_$d"; done; req $n TABLA_$et ZONAS_$et $rq || return 1; partial_etapa $n || return 1
  for c in eth xrp sol; do [ -s $AMD/zonas_estables_3dias_$c.json ] && sm="$sm $AMD/zonas_estables_3dias_$c.json"; done; sm="$sm $ET_DIR/zonas.json"
  paso $n "$out/salida/CARTERAS_DONE $out/salida/CARTERAS_RESUMEN.md" c_carteras "$out" "$ET_TAGS" "$ET_DIAS" "$PART" "$sm" "$ET_DIR"; }
busc_cmd(){ $CP bash -c "ulimit -v 3000000; export BUSC_F4M=$1/vista/motor BUSC_EST=$1/vista/estado BUSC_UNITS=$1/vista/units BUSC_DEV=$2 BUSC_PARTIAL=$3 BUSC_CE_OUT=$4; cd $AQ; nice -n 19 ionice -c3 timeout 3h $BUSC_CMD --monedas ETH,SOL,XRP --salida $1/salida --sin-puerta --nb 100 --top 100 $5" < /dev/null >> $1/buscador.log 2>&1; }
c_carteras(){ local out=$1 tags=$2 dias=$3 part=$4 sm=$5 etd=$6; mkdir -p $out
  $VISTA_CMD $out/vista --dias $tags >> $out/vista.log 2>&1 || { MSG="vista mixta con faltantes"; return 1; }
  $SEM_CMD $out/casillas_semillas.json $sm >> $out/vista.log 2>&1 || { MSG="semillas a casillas FALLO"; return 1; }
  cp_retry busc_cmd "$out" "${dias// /,}" "$part" "$etd" "--casillas $out/casillas_semillas.json"; }
principal(){ local d; plantillas; for d in $DREG $DIAS4; do paso_r5 $d; done; paso_reg_s1; paso_reg_f7
  for d in $DIAS4; do paso_sims $d; paso_u118 $d; paso_uca $d; [ $d = 2026-11-24 ] && { paso_tabla E1_24N; paso_zonas E1_24N; paso_carteras E1_24N; }; done
  paso_tabla E2_4DIAS; paso_zonas E2_4DIAS; paso_carteras E2_4DIAS; paso_tabla E2b_sens_L2; paso_zonas E2b_sens_L2; }
principal
# ---------------------------------------------------------------- 4) estado, huella final, manifest y enlace
ok=0; mal=0; for k in "${!EST[@]}"; do case ${EST[$k]} in ok) ok=$((ok+1));; *) mal=$((mal+1));; esac; done
if [ $mal = 0 ] && [ $ok -gt 0 ]; then FINAL=COMPLETE; elif [ $ok = 0 ]; then FINAL=FAILED; else FINAL=PARTIAL; fi
for k in entradas codigo; do
  if ! huella_$k "$HUE/${k}_fin.sha256"; then MOTIVO="${MOTIVO:+$MOTIVO,}huella_${k}_final_fallida"; continue; fi
  $PYM compara-huellas "$HUE/${k}_inicio.sha256" "$HUE/${k}_fin.sha256" > "$HUE/${k}_cambiados.txt"; case $? in 0) ;; 1) MOTIVO="${MOTIVO:+$MOTIVO,}$([ $k = entradas ] && echo entradas_cambiadas || echo codigo_cambiado)";; *) MOTIVO="${MOTIVO:+$MOTIVO,}huella_${k}_ilegible";; esac
done
[ -n "$MOTIVO" ] && [ $FINAL = COMPLETE ] && FINAL=PARTIAL
cierre_run; rc=$?; log "FIN estado=$FINAL${MOTIVO:+ motivo=$MOTIVO}"; rm -f "$R/cadena.pid"
if [ $FINAL = COMPLETE ]; then   # ULTIMO_COMPLETO solo si el manifest releido dice COMPLETE con fin
  if [ $rc = 0 ] && python3 -I -B -c 'import json,sys; j=json.load(open(sys.argv[1])); sys.exit(0 if j["estado"]=="COMPLETE" and j.get("fin") else 1)' "$R/run_manifest.json"; then ln -sfn "$R" "$RUNS/.UC.tmp$$" && mv -T "$RUNS/.UC.tmp$$" "$RUNS/ULTIMO_COMPLETO"
  else FINAL=PARTIAL; MOTIVO=manifest_invalido; cierre_run; fi; fi
case $FINAL in COMPLETE) exit 0;; PARTIAL) exit 1;; *) exit 2;; esac
