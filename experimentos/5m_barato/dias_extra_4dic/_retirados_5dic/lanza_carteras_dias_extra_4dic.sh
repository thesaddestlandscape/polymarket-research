#!/bin/bash
# lanza_carteras_dias_extra_4dic.sh (4-Dic, engineer; OK Javi): hermano idempotente del encadenador de zonas (NO lo toca; lo LEE). Corre el buscador de carteras v4 (zonas estables del alpha-miner como SEMILLAS de franjas + C AMPLIO S1/P2 + aditivas + 118 F7) con la vista mixta sellado+extra.
# Etapa 1 (24-N): 118 units F7 de 24-N (mismo criterio que encadena_zonas: "24 units pkl: 118 hechas 0 fallidas") + units C AMPLIO 24-N (.okv2_UNITS_CAMPLIO) + tabla CE del encadenador r1_24n (zonas_tabla_manifest.json) -> DEV = 16,17 sellados + 24 extra + 25 sellado.
# Etapa 2: lo mismo para 24, 18, 16, 17 (v3) -> DEV = 16v3,17v3,18,24 extra + 25 sellado (tabla r2_4dias). Semillas: zonas.json del encadenador de la etapa (si aun no existe, corre SIN semillas y lo registra: re-lanzar con SEMILLAS_ESPERA=1 para esperarlas).
# cron_pesado sin anidar, timeout 3 h, ulimit 3 GB, franja 06:00-09:30Z (el buscador devuelve rc 75 y se reintenta), STOP: $O/STOP_V2 o $OUT/STOP_CARTERAS. Etiqueta: DEV in-sample, ordenar, no EUR; A/B nunca sumados.
set -u
AQ=$(cd "$(dirname "$0")" && pwd); O=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/l2v3; CP=/root/polymarket-research/scripts/cron_pesado.sh; UX=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4_dias_extra/f7/units
ZO=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/c_amplio_3dic/zonas_dias_extra_4dic; OUT=$ZO/carteras_v4; mkdir -p $OUT; LOG=$OUT/lanza.log
exec 5>$OUT/lanza.lock; flock -n 5 || { echo "otro vivo"; exit 6; }
. "$AQ/pasada_lib.sh"
ts(){ date -u +%FT%TZ; }; log(){ echo "$(ts) $*" >> $LOG; }; TG(){ /usr/bin/python3 -c 'import sys; sys.path.insert(0, "/root/polymarket-research"); from shadow_digest import enviar_telegram as e; e(sys.argv[1])' "$1" >/dev/null 2>&1; }
AM=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/c_amplio_3dic/alpha_miner_paso2_4dic
sol_json(){ [ -s $AM/zonas_estables_3dias_sol.json ]; }
sol_vigila(){ # SOL sin json y su proceso muerto (pid del alpha-miner) -> aviso UNA vez
  sol_json && return 0; local pid; pid=$(cat $AM/zonas_estables_3dias_sol.pid 2>/dev/null); [ -n "$pid" ] && kill -0 $pid 2>/dev/null && return 0
  [ -f $OUT/.aviso_sol_muerto ] || { touch $OUT/.aviso_sol_muerto; log "SOL: sin json y sin proceso vivo"; TG "carteras v4: el calculo de zonas de SOL NO tiene json y su proceso no esta vivo ($AM/zonas_estables_3dias_sol.log). Las carteras corren sin zonas SOL hasta que aparezca."; }; }
semillas(){ local zj=$1 out=""; for c in eth xrp sol; do [ -s $AM/zonas_estables_3dias_$c.json ] && out="$out $AM/zonas_estables_3dias_$c.json"; done; [ -f $zj ] && out="$out $zj"; echo $out; }
parar(){ { [ -f $OUT/STOP_CARTERAS ] || [ -f $O/STOP_V2 ]; } && { log STOP; TG "carteras v4 dias extra: STOP"; exit 0; }; }
franja(){ local h=$((10#$(date -u +%H%M))); [ $h -ge 600 ] && [ $h -lt 930 ]; }   # ronda 7
bloq(){ sello_vigente $O/.fallo_V2UNITS_$1 || sello_vigente $O/.fallo_UNITS118_$1 || sello_vigente $O/.fallo_UNITS_CAMPLIO_$1; }   # .fallo_* del dia DE LA PASADA ACTUAL (sims, 118 o C AMPLIO; los 3 lanzadores) => fail-closed (no espera para siempre); solo centinelas, nunca logs
listo(){ sello_encadenado $O/.okv2_UNITS118_$1 $O/.fin_V2UNITS_$1 && sello_encadenado $O/.okv2_UNITS_CAMPLIO_$1 $O/.fin_V2UNITS_$1; }   # solo centinelas de la pasada ACTUAL con upstream de la misma (los crean lanza_f7_118 y lanza_units_camplio al acabar verificado), nunca lineas de logs
etapa(){  # $1 etiqueta $2 dias requeridos (espacio) $3 vista dias d@raiz $4 DEV csv $5 dir tabla CE $6 zonas.json semillas
  local et0=$1 req=$2 vd=$3 dev=$4 tab=$5 zj=$6 d i et sufijo="" pa0; sol_json && sufijo=_consol; et=$et0$sufijo; [ -f $OUT/$et/CARTERAS_DONE ] && [ "$(cat $OUT/$et/CARTERAS_DONE)" = "$(pasada_actual)" ] && { log "$et ya hecho"; return 0; }
  while :; do parar; sol_vigila; for d in $req; do bloq $d && { log "$et BLOQUEADA: .fallo_* de $d"; TG "carteras v4 $et: BLOQUEADA, hay sims/units fallidas de $d ($O/.fallo_*_$d; detalle en *_fallidas.txt). No espero mas: revisar y relanzar"; return 1; }; done; ok=1; for d in $req; do listo $d || ok=0; done; [ -f $tab/zonas_tabla_manifest.json ] && [ "$(cat $tab/pasada_tabla.txt 2>/dev/null)" = "$(pasada_actual)" ] || ok=0;   # tabla CE del encadenador: solo la de la pasada actual
  [ $ok = 1 ] && break; sleep 600; done
  pa0=$(pasada_actual)
  [ "${SEMILLAS_ESPERA:-0}" = 1 ] && while [ ! -f $zj ]; do parar; sleep 600; done
  mkdir -p $OUT/$et; python3 -I $AQ/arma_vista_mixta_4dic.py $OUT/$et/vista --dias $vd >> $OUT/$et/vista.log 2>&1 || { log "$et vista FALLA (ver vista.log)"; TG "carteras v4 $et: vista mixta con faltantes (ver $OUT/$et/vista.log)"; return 1; }
  PARTD=$(python3 -I $AQ/partial_de_cobertura_4dic.py ${dev//,/ } 2>>$OUT/$et/vista.log) || { log "$et sin cobertura/cinta validas en algun dia DEV (ver vista.log): fail-closed"; TG "carteras v4 $et: falta cobertura v3.1 o manifest de cinta en algun dia DEV; no corre"; return 1; }
  PART=$PARTD; log "$et BUSC_PARTIAL=$PART (partial_de_cobertura_4dic.py: libro5 v3.1 U cinta; override PARTIAL_EXCLUYE)"
  CAS=""; SM=$(semillas $zj); if [ -n "$SM" ]; then python3 -I $AQ/semillas_a_casillas_4dic.py $OUT/$et/casillas_semillas.json $SM >> $OUT/$et/vista.log 2>&1 && CAS="--casillas $OUT/$et/casillas_semillas.json"; log "$et semillas: $SM"; else log "$et SIN semillas"; fi
  rm -f $OUT/$et/CARTERAS_DONE $OUT/$et/salida/CARTERAS_DONE   # resultado de otra pasada (o ninguno): no se acepta, se rehace
  i=0; while :; do parar; V=$OUT/$et/vista
    $CP bash -c "ulimit -v 3000000; export BUSC_F4M=$V/motor BUSC_EST=$V/estado BUSC_UNITS=$V/units BUSC_DEV=$dev BUSC_PARTIAL=$PART BUSC_CE_OUT=$tab; cd $AQ; nice -n 19 ionice -c3 timeout 3h python3 -I -B f7_carteras_buscador_4dic_v4.py --monedas ETH,SOL,XRP --salida $OUT/$et/salida --sin-puerta --nb 100 --top 100 $CAS" < /dev/null >> $OUT/$et/buscador.log 2>&1
    [ -f $OUT/$et/salida/CARTERAS_DONE ] && break; if franja; then sleep 600; continue; fi; i=$((i+1)); [ $i -ge 6 ] && break; log "$et buscador sin CARTERAS_DONE (intento $i; cron_pesado pudo omitir)"; sleep 900; done
  [ -f $OUT/$et/salida/CARTERAS_DONE ] && [ "$(pasada_actual)" != "$pa0" ] && { rm -f $OUT/$et/salida/CARTERAS_DONE; log "$et: la pasada cambio durante el calculo ($pa0 -> $(pasada_actual)): resultado NO aceptado"; TG "carteras v4 $et: cambio de pasada durante el calculo; resultado NO aceptado (relanzar con la pasada nueva)"; return 1; }
  [ -f $OUT/$et/salida/CARTERAS_DONE ] && { echo "$pa0" > $OUT/$et/CARTERAS_DONE; if [ -z "$sufijo" ] && sol_json; then log "$et hecho SIN SOL y SOL ya existe: re-corro como ${et0}_consol"; TG "carteras v4 $et0: aparecio el json de SOL; re-corro como ${et0}_consol (la version anterior no se pisa)"; etapa "$@"; return $?; fi; log "$et CARTERAS OK"; TG "carteras v4 $et listas ($([ -n "$sufijo" ] && echo "ETH+XRP+SOL" || echo "SIN zonas de SOL")); zonas estables como semillas + C AMPLIO + aditivas; DEV in-sample, ordenar, no EUR): $OUT/$et/salida/CARTERAS_RESUMEN.md"; return 0; }
  log "$et FALLA"; TG "carteras v4 $et: fallo (ver $OUT/$et/buscador.log)"; return 1
}
log arranque; TG "carteras v4 dias extra: preparado (espera units 24-N + C AMPLIO + tabla de zonas)"
etapa E1_24N "2026-11-24" "2026-11-16@sellado,2026-11-17@sellado,2026-11-24@extra,2026-11-25@sellado" "2026-11-16,2026-11-17,2026-11-24,2026-11-25" $ZO/r1_24n $ZO/r1_24n/zonas.json
etapa E2_4DIAS "2026-11-24 2026-11-18 2026-11-16 2026-11-17" "2026-11-16@extra,2026-11-17@extra,2026-11-18@extra,2026-11-24@extra,2026-11-25@sellado" "2026-11-16,2026-11-17,2026-11-18,2026-11-24,2026-11-25" $ZO/r2_4dias $ZO/r2_4dias/zonas.json
log FIN; TG "carteras v4 dias extra: FIN"
