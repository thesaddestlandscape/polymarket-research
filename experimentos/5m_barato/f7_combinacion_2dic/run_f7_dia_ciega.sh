#!/bin/bash
# [CIEGA 3-Dic: derivado por sustitucion exacta de run_f7_dia_v3.sh (dias 29-N/30-N/1-Dic, precinto, sin desenlace, re-verificacion de sello y cartera por job)] [G-1 v3, 3-Dic: copia de run_f7_dia_v2.sh con runner/frec v7 por defecto y criterio de hecho que exige f7_modulos_DIA.json; v2 no se toca] run_f7_dia_v2.sh CELDA DIA W [ENV=VAL ...] -- (E-6, F7 tanda2, engineer 2-Dic) UN dia-simulacion, UN intento. Sustituye a run_f7_dia.sh (que no se edita: lo usa tanda1). Mismo nucleo (cron_pesado, ulimit 8 GB, flock -s siml_vivo, entorno del motor).
# Diferencias: (1) NO reintenta ni espera horas: devuelve rc y el ORQUESTADOR (f7_orq_v2.py) decide; (2) ventana comprobada ANTES de encolar y OTRA VEZ DENTRO del cerrojo (f7_guarda_y_exec.sh): la cola puede arrastrar el arranque a una puerta P1b;
# (3) codigos de salida: 0 hecho/ya hecho | 75 NO gasta intento (ventana prohibida, BLOCKED del motor por hora/RAM, cola >55 min OMITIDO, flock expirado) | 1 fallo real (sin salida fresca) | 4 dia fuera de DEV/EVAL.
# Verifica el JSON recien escrito (frec_DIA.json mas nuevo que el sello y que el codigo), nunca el rc del lanzador. Sustitutos para pruebas: F7_CP, F7_RUNNER, F7_FREC, F7_F4_ROOT, F7_EST_MIN, F7_HHMM_FAKE.
set -u
for v in F7_CP F7_RUNNER F7_FREC F7_EST_MIN ULIM F7_LOCK F7_CP_LOG F7_HHMM_FAKE; do [ -n "${!v:-}" ] && [ "${F7_CIEGA_TEST:-}" != 1 ] && { echo "override de prueba $v sin F7_CIEGA_TEST=1: fail-closed"; exit 3; }; done
C=$1; D=$2; W=$3; JOBSHA=$(set -f; printf '%s' "$(echo $*)" | sha256sum | cut -d' ' -f1); shift 3   # sha de la linea de job normalizada (celda dia W env..., tokens con 1 espacio) = f7_ciega_guardas.sha_job(linea de cola)
F7C=$(cd "$(dirname "$0")" && pwd)
PREC=$(realpath -m "${F7_PRECINTO_ROOT:-/root/polymarket-research-datalogs/precinto_29nov}"); F4=$(realpath -m "${F7_F4_ROOT:-$PREC/f7_ciega}")   # CIEGA: TODA salida dentro del precinto
case "$F4" in "$PREC"/*) ;; *) echo "F7_F4_ROOT $F4 no cuelga de $PREC: fail-closed"; exit 3;; esac
CP=${F7_CP:-/root/polymarket-research/scripts/cron_pesado.sh}
RUNNER=${F7_RUNNER:-$F7C/f7_runner_v7_ciega.py}; FREC=${F7_FREC:-$F7C/f7_frec_k6r_v7.py}      # G-1 v3: por defecto v7 (modulos del ejecutor SOLO de dev-bk-f4)
EST=${F7_EST_MIN:-6}; ULIM=${ULIM:-8000000}
case "$D" in 2026-11-29|2026-11-30|2026-12-01) ;; *) echo "dia $D fuera de los 3 dias CIEGOS de ENMIENDA2: rechazado"; exit 4;; esac
[ -n "${F7_FREEZE_FILE:-}" ] && [ -s "$F7_FREEZE_FILE" ] || { echo "F7_FREEZE_FILE ausente/vacio: fail-closed"; exit 3; }
# re-verificacion ANTES DE CADA JOB (tambien del 'ya hecho'): sello de todo el codigo de la ciega + cartera == sha esperado fijado aparte
python3 -I -B "$F7C/f7_ciega_sello.py" verifica >/dev/null || { echo "SELLO_CIEGA no verifica: fail-closed"; exit 3; }
CSHA=$(python3 -I -B "$F7C/f7_ciega_guardas.py" cartera "$F7_FREEZE_FILE") || { echo "cartera FREEZE no cuadra con su sha esperado: fail-closed"; exit 3; }
mkdir -p "$F4/motor/$C" "$F4/f7/logs"
LOG=$F4/f7/logs/${C}_$D.log; S=$F4/f7/logs/.sello_${C}_$D
hecho(){ for f in "$F4"/motor/$C/*_inf/frec_$D.json; do m="$(dirname "$f")/f7_modulos_$D.json"; [ -s "$f" ] && [ -s "$m" ] && [ "$f" -nt "$1" ] && [ "$m" -nt "$1" ] && python3 -I -B "$F7C/f7_ciega_guardas.py" hecho "$f" "$CSHA" "$JOBSHA" && return 0; done; return 1; }   # G-1 v3: un dia solo es HECHO si existe f7_modulos_DIA.json (proveniencia dev-bk-f4) ademas de frec_DIA.json
hecho "$RUNNER" && hecho "$FREC" && hecho "$F7C/f7_frec_k6r_v7_ciega.py" && { echo "$(date -u +%FT%TZ) ya hecho $C $D"; exit 0; }
python3 -I -B "$F7C/f7_ventana.py" --dur "$EST" || { echo "$(date -u +%FT%TZ) ventana prohibida antes de encolar $C $D -> rc 75 (no gasta intento)"; exit 75; }
touch "$S" "$LOG"; L0=$(wc -l < "$LOG"); T0=$(date -u +%FT%TZ)      # T0 antes de llamar a $CP: solo cuentan las lineas OMITIDO posteriores
$CP bash -c "ulimit -v $ULIM; exec flock -s -w 1800 -E 75 ${F7_LOCK:-/tmp/siml_vivo.lock} bash $F7C/f7_guarda_y_exec.sh $EST env FREC_PRECINTO=1 K6R_SIN_DESENLACE=1 FREC_FREEZE_V4_FILE=$F7_FREEZE_FILE F7_CARTERA_SHA=$CSHA F7_JOB_SHA=$JOBSHA REARM_MODE=ack FREC_TVIS=0 FREC_W=$W HYST_UP=2 HYST_DOWN=1 FREC_OUT_ROOT=$F4/motor/$C/ F4_SEED=F4-v1 $* nice -n 19 ionice -c3 python3 -I -B -u $RUNNER $D inf" >> "$LOG" 2>&1
RC=$?
hecho "$S" && { echo "$(date -u +%FT%TZ) OK $C $D"; exit 0; }
NUEVO=$(tail -n +$((L0+1)) "$LOG" 2>/dev/null)
[ "$RC" = 75 ] && { echo "$(date -u +%FT%TZ) rc 75 (guarda/flock) $C $D: no gasta intento"; exit 75; }
# OMITIDO: match por la LINEA completa (celda + runner + dia), no por subcadena de la celda
if awk -v t="$T0" '$1 >= t' ${F7_CP_LOG:-/root/polymarket-research/logs/cron_pesado.log} 2>/dev/null | grep -F "OMITIDO" | grep -F "FREC_OUT_ROOT=$F4/motor/$C/" | grep -qF "$RUNNER $D inf"; then  echo "$(date -u +%FT%TZ) omitido por cola >55 min $C $D: no gasta intento"; exit 75; fi
if printf '%s\n' "$NUEVO" | grep -q "^BLOCKED:"; then echo "$(date -u +%FT%TZ) BLOCKED del motor ($(printf '%s\n' "$NUEVO" | grep '^BLOCKED:' | tail -1)) $C $D: no gasta intento"; exit 75; fi
echo "$(date -u +%FT%TZ) sin salida fresca (rc=$RC) $C $D"; printf '%s\n' "$NUEVO" | tail -3; exit 1
