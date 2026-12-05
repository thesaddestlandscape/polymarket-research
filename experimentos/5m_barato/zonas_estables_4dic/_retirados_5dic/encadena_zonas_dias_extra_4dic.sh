#!/bin/bash
# encadena_zonas_dias_extra_4dic.sh (alpha-miner, 4-Dic; encargo chief: "todas las combinaciones x dias nuevos", OK Javi a simular mas dias con TODAS las combinaciones).
# NO toca nada sellado ni los lanzadores vivos (lanza_dias_extra_v2, lanza_f7_118, relanza_hasta_completo, pausa_zstd): solo LEE sus logs/units y escribe en c_amplio_3dic/zonas_dias_extra_4dic/.
# Etapa 1: cuando el centinela .okv2_UNITS118_2026-11-24 existe (118 units F7 verificadas, 0 fallos; lo crea lanza_f7_118) y no hay .fallo_*_2026-11-24 -> tabla (16,17 selladas + 24 extra + 25 sellada) y ZONAS ESTABLES (A: 16,17 | B: 24,25).
# Etapa 2: cuando lo mismo vale para 24, 18, 16 y 17 (v3) -> tabla (16v3,17v3,18,24 extra + 25 sellada) y ZONAS; mas sensibilidad al corte de L2 (16/17 selladas en lugar de v3).
# Tabla por cron_pesado (verificada por su manifest, no por el rc: cron_pesado devuelve 0 si OMITE); zonas con ulimit -v 3000000 + nice 19 + 1 hilo (ligero, <1 GB).
# Franja 06:00-09:30Z respetada (espera antes de cada paso; zonas ademas pausa dentro). STOP: touch $OUT/STOP_ZONAS (tambien para si aparece STOP_V2 de los lanzadores).
# PARTIAL por moneda-dia: UNA sola fuente, dias_extra_4dic/partial_de_cobertura_4dic.py (libro5 v3.1 U cinta < 0,995); sin defaults fijos. Override unico: PARTIAL_EXCLUYE (ver esa funcion). Dia listo = SOLO centinelas (.okv2_UNITS118_DIA; .fallo_*_DIA = bloqueado), como carteras.
set -u
AQ=/root/polymarket-research/experimentos/5m_barato/zonas_estables_4dic
DX=/root/polymarket-research/experimentos/5m_barato/dias_extra_4dic
O=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/l2v3
OUT=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/c_amplio_3dic/zonas_dias_extra_4dic
CP=/root/polymarket-research/scripts/cron_pesado.sh
. $DX/pasada_lib.sh   # centinelas encadenados por ID de pasada (mecanismo 2)
mkdir -p $OUT; LOG=$OUT/encadena.log
exec 7>$OUT/encadena.lock; flock -n 7 || { echo "otro encadenador de zonas vivo"; exit 6; }; echo $$ > $OUT/encadena.pid
ts(){ date -u +%FT%TZ; }; log(){ echo "$(ts) $*" >> $LOG; }
TG(){ /usr/bin/python3 -c 'import sys; sys.path.insert(0, "/root/polymarket-research"); from shadow_digest import enviar_telegram as e; e(sys.argv[1])' "$1" >/dev/null 2>&1; }
parar(){ { [ -f $OUT/STOP_ZONAS ] || [ -f $O/STOP_V2 ]; } && { log "STOP"; TG "zonas estables dias extra: STOP (fichero)"; rm -f $OUT/encadena.pid; exit 0; }; }
franja(){ while :; do m=$((10#$(date -u +%H)*60 + 10#$(date -u +%M))); [ $m -ge 360 ] && [ $m -lt 570 ] || break; parar; sleep 300; done; }
dia_listo(){  # $1 = dia. Solo centinelas de la pasada ACTUAL (PASS == PASS_ACTUAL, UP == PASS_ACTUAL y upstream .fin_V2UNITS_DIA tambien): 0 listo, 2 bloqueado, 1 aun no. Bloqueos: SOLO .fallo_V2UNITS_d y .fallo_UNITS118_d (no mira C AMPLIO)
  local d=$1
  sello_vigente $O/.fallo_V2UNITS_$d && return 2
  sello_vigente $O/.fallo_UNITS118_$d && return 2
  sello_encadenado $O/.okv2_UNITS118_$d $O/.fin_V2UNITS_$d
}
resumen(){  # $1 = json zonas -> texto corto para Telegram
  /usr/bin/python3 -I -c '
import json, sys
j = json.load(open(sys.argv[1])); out = []
for r in j["resultados"]:
    l = r["lodo_resumen"]
    out.append(f"{r[\"moneda\"]} {r[\"universo\"]} {r[\"estructura\"]}: N1 {r[\"nivel1_zonas\"]} zonas/{r[\"nivel1_mesetas_par\"]} mesetas; LODO gana+AS {l[\"gana_y_as\"]}/{l[\"pliegues\"]}, mejora base {l[\"mejora_base\"]}, P0C8 {l[\"mejora_p0c8\"]}")
print("\n".join(out))' "$1" 2>&1 | head -c 3500
}
corre(){  # $1 = etiqueta  $2 = dias (d@raiz,...)  $3 = dir salida
  local et=$1 dias=$2 dd=$3 i pd pa0; pa0=$(pasada_actual)
  if [ -f $dd/zonas.json ]; then [ "$(cat $dd/pasada.txt 2>/dev/null)" = "$pa0" ] && { log "$et ya hecho ($dd/zonas.json)"; return 0; }; mv -f $dd/zonas.json $dd/zonas.json.otra_pasada_$(date -u +%s); log "$et: zonas.json de otra pasada: apartado, se rehace"; fi
  pd=$(/usr/bin/python3 -I $DX/partial_de_cobertura_4dic.py $(echo "$dias" | sed 's/@[a-z]*//g; s/,/ /g') 2>>$dd.tabla.log) || { log "$et sin cobertura/cinta validas en algun dia: fail-closed"; TG "zonas estables $et: falta cobertura v3.1 o manifest de cinta en algun dia; no corre (ver $dd.tabla.log)"; return 1; }
  log "$et PARTIAL=$pd"
  rm -f $dd/pasada_tabla.txt
  for i in $(seq 1 20); do
    parar; franja; touch $dd.marca
    $CP bash -c "ulimit -v 3000000; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1; cd $AQ; nice -n 19 ionice -c3 /usr/bin/python3 -I -B am_zonas_estables_4dic.py tabla --dias $dias --out $dd --partial '$pd' --sin-puerta" < /dev/null >> $dd.tabla.log 2>&1
    if [ -f $dd/zonas_tabla_manifest.json ] && [ $dd/zonas_tabla_manifest.json -nt $dd.marca ] && grep -q '"dias"' $dd/zonas_tabla_manifest.json; then break; fi
    log "$et tabla sin manifest (intento $i; cron_pesado pudo OMITIR o fallar: ver $dd.tabla.log)"; sleep 600
  done
  [ -f $dd/zonas_tabla_manifest.json ] || { log "$et TABLA FALLA"; TG "zonas estables $et: la tabla no se pudo construir (ver $dd.tabla.log)"; return 1; }
  echo "$pa0" > $dd/pasada_tabla.txt; log "$et tabla OK"; parar; franja
  ( ulimit -v 3000000; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1; cd $AQ; nice -n 19 ionice -c3 /usr/bin/python3 -I -B am_zonas_estables_4dic.py zonas --tabla-dir $dd --out $dd/zonas.json --nb 2000 --placebo 10 --sin-puerta ) < /dev/null >> $dd.zonas.log 2>&1
  if [ -f $dd/zonas.json ] && [ "$(pasada_actual)" != "$pa0" ]; then mv -f $dd/zonas.json $dd/zonas.json.pasada_vieja_$pa0; log "$et: la pasada cambio durante el calculo ($pa0 -> $(pasada_actual)): zonas.json apartado, se rehara"; TG "zonas estables $et: cambio de pasada durante el calculo; resultado apartado (se rehace con la pasada nueva)"; return 1; fi
  if [ -f $dd/zonas.json ]; then echo "$pa0" > $dd/pasada.txt; log "$et ZONAS OK"; TG "zonas estables $et (DEV in-sample, suelo lo, PEGADO; ordenar, no EUR):
$(resumen $dd/zonas.json)"; return 0; fi
  log "$et ZONAS FALLA"; TG "zonas estables $et: fallo en zonas (ver $dd.zonas.log)"; return 1
}
log "arranque"; TG "zonas estables dias extra: encadenador preparado (espera units 24-N y luego los 4 dias)"
# Etapa 1: 24-N
while :; do parar; dia_listo 2026-11-24; r=$?; [ $r = 0 ] && break; [ $r = 2 ] && { log "24-N con fallidas en units118: no se usa"; TG "zonas estables: 24-N tiene units fallidas, etapa 1 no corre"; break; }; sleep 600; done
[ $r = 0 ] && corre E1_24N "2026-11-16@sellado,2026-11-17@sellado,2026-11-24@extra,2026-11-25@sellado" $OUT/r1_24n
# Etapa 2: los 4 dias (24, 18, 16 v3, 17 v3)
while :; do parar; ok=0; bad=0
  for d in 2026-11-24 2026-11-18 2026-11-16 2026-11-17; do dia_listo $d; r=$?; [ $r = 0 ] && ok=$((ok+1)); [ $r = 2 ] && bad=$((bad+1)); done
  [ $ok = 4 ] && break; [ $bad -gt 0 ] && [ $((ok+bad)) = 4 ] && { log "dias con units fallidas: etapa 2 no corre"; TG "zonas estables: hay dias con units fallidas; etapa 2 no corre (revisar units118_fallidas.txt)"; rm -f $OUT/encadena.pid; exit 1; }
  sleep 900; done
corre E2_4dias "2026-11-16@extra,2026-11-17@extra,2026-11-18@extra,2026-11-24@extra,2026-11-25@sellado" $OUT/r2_4dias
corre E2b_sens_L2 "2026-11-16@sellado,2026-11-17@sellado,2026-11-18@extra,2026-11-24@extra,2026-11-25@sellado" $OUT/r2b_sens_l2_selladas
log FIN; TG "zonas estables dias extra: FIN (r1_24n, r2_4dias, r2b_sens_l2_selladas en $OUT)"; touch $OUT/FIN_ZONAS; rm -f $OUT/encadena.pid
