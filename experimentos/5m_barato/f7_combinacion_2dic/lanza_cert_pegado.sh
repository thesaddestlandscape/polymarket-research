#!/bin/bash
# lanza_cert_pegado.sh (engineer 3-Dic, cola 5.7) -- certificacion pegado-por-ventana == sim exacta. NO LANZAR hasta que el chief lo ordene (la cola F7 B/C tiene prioridad absoluta).
# Uso (por ruta, nunca bash -c con este nombre): setsid nohup bash $F/lanza_cert_pegado.sh DIA CELDA_X CELDA_F REGLA [PLAZO_UTC=2026-12-05T00:00:00Z] >/dev/null 2>&1 < /dev/null &
#   DIA: uno de los 6 de F7 (run_f7_dia_v3.sh rechaza otros con rc 4); para un dia de S1/S2 hace falta un runner que los acepte (no existe: BLOCKED). CELDA_X/CELDA_F = nombres de celda con corrida YA hecha de ese dia en f4/motor/ (p.ej. P0C8 y la BASE A1c8).
# Pasos: (0) espera FIN_BC (el lanzador NO simula nada antes) -> (1) etiquetas causales (data/prices) -> (2) comprueba que existen f7_runner_v7_pw.py (BLOCKED si no: el cableado de f7_porventana en el runner NO esta hecho) -> (3) sim exacta conmutada via run_f7_dia_v3.sh (cron_pesado, 1 dia x 3 monedas juntas)
#        -> (4) f7_cert_pegado.py (pega X/F con las etiquetas y compara). Salida: $OUT/cert_*.json + manifest + log. Idempotente: si el JSON de certificacion existe con estado COMPLETE, sale sin simular.
set -u
F7C=$(cd "$(dirname "$0")" && pwd); DIA=$1; CX=$2; CF=$3; REGLA=$4; PLAZO=${5:-2026-12-05T00:00:00Z}
Z=/mnt/HC_Volume_106538179/datalogs_auto/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7; F4=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4
OUT=$Z/a_r1ws_3dic/cert_pegado_3dic; mkdir -p $OUT; TAG=${REGLA}_${DIA}_$(echo "$CX|$CF" | sha256sum | cut -c1-8); LOG=$OUT/lanza_$TAG.log; echo $$ > $OUT/lanza_$TAG.pid
log(){ echo "$(date -u +%FT%TZ) $*" >> $LOG; }; fin(){ log "FIN $1"; python3 -I -c "import json,sys;json.dump(dict(job='cert_pegado',tag='$TAG',estado='$1',dia='$DIA',x='$CX',f='$CF',regla='$REGLA',fin='$(date -u +%FT%TZ)'),open('$OUT/run_manifest_$TAG.json','w'),indent=1)"; rm -f $OUT/lanza_$TAG.pid; exit ${2:-0}; }
[ -s $OUT/cert_$TAG.json ] && grep -q '"estado": "COMPLETE"' $OUT/cert_$TAG.json && { log "ya COMPLETE: no se re-simula"; exit 0; }
case "$DIA" in 2026-11-16|2026-11-17|2026-11-25|2026-11-26|2026-11-27|2026-11-28) ;; *) log "dia $DIA no admitido por el runner v3 (rc 4)"; fin BLOCKED 4;; esac
log "espero FIN_BC ($Z/tanda2/TOTAL/FIN_BC)"; 
while [ ! -f $Z/tanda2/TOTAL/FIN_BC ]; do [ "$(date -u +%Y%m%d%H%M)" -ge "$(echo $PLAZO | tr -d -:TZ | cut -c1-12)" ] && { log "plazo vencido sin FIN_BC"; fin PARTIAL 5; }; sleep 120; done
log "FIN_BC detectado"
python3 -I -B $F7C/f7_pw_labels.py $DIA $REGLA $OUT/labels_$TAG.json >> $LOG 2>&1 || fin FAILED 1
[ -f $F7C/f7_runner_v7_pw.py ] || { log "BLOCKED: falta f7_runner_v7_pw.py (cableado de f7_porventana en el runner; pendiente de /code-review + sello G-1)"; fin BLOCKED 3; }
ORD(){ ls $F4/motor/$1/*_inf/ordenes_*_base_$DIA.pkl 2>/dev/null | head -1; }
[ -n "$(ORD $CX)" ] && [ -n "$(ORD $CF)" ] || { log "BLOCKED: falta corrida de $CX o $CF en $DIA"; fin BLOCKED 3; }
F7_RUNNER=$F7C/f7_runner_v7_pw.py F7_PW_LABELS=$OUT/labels_$TAG.json F7_PW_X=$CX F7_PW_F=$CF bash $F7C/run_f7_dia_v3.sh CERT_PW_$TAG $DIA 0 >> $LOG 2>&1; RC=$?; log "sim exacta rc=$RC"; [ $RC = 0 ] || fin FAILED $RC
python3 -I -B $F7C/f7_cert_pegado.py --x "$(ORD $CX)" --f "$(ORD $CF)" --exacta "$(ORD CERT_PW_$TAG)" --labels $OUT/labels_$TAG.json --out $OUT/cert_$TAG.json >> $LOG 2>&1; RC=$?
[ $RC = 0 ] && fin COMPLETE 0 || fin COMPLETE_NO_CERTIFICA $RC
