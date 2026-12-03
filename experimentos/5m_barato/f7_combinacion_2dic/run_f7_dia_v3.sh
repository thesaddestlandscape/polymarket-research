#!/bin/bash
# [G-1 v3, 3-Dic: copia de run_f7_dia_v2.sh con runner/frec v7 por defecto y criterio de hecho que exige f7_modulos_DIA.json; v2 no se toca] run_f7_dia_v2.sh CELDA DIA W [ENV=VAL ...] -- (E-6, F7 tanda2, engineer 2-Dic) UN dia-simulacion, UN intento. Sustituye a run_f7_dia.sh (que no se edita: lo usa tanda1). Mismo nucleo (cron_pesado, ulimit 8 GB, flock -s siml_vivo, entorno del motor).
# Diferencias: (1) NO reintenta ni espera horas: devuelve rc y el ORQUESTADOR (f7_orq_v2.py) decide; (2) ventana comprobada ANTES de encolar y OTRA VEZ DENTRO del cerrojo (f7_guarda_y_exec.sh): la cola puede arrastrar el arranque a una puerta P1b;
# (3) codigos de salida: 0 hecho/ya hecho | 75 NO gasta intento (ventana prohibida, BLOCKED del motor por hora/RAM, cola >55 min OMITIDO, flock expirado) | 1 fallo real (sin salida fresca) | 4 dia fuera de DEV/EVAL.
# Verifica el JSON recien escrito (frec_DIA.json mas nuevo que el sello y que el codigo), nunca el rc del lanzador. Sustitutos para pruebas: F7_CP, F7_RUNNER, F7_FREC, F7_F4_ROOT, F7_EST_MIN, F7_HHMM_FAKE.
set -u
C=$1; D=$2; W=$3; shift 3
F7C=$(cd "$(dirname "$0")" && pwd)
F4=${F7_F4_ROOT:-/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4}
CP=${F7_CP:-/root/polymarket-research/scripts/cron_pesado.sh}
RUNNER=${F7_RUNNER:-$F7C/f7_runner_v7.py}; FREC=${F7_FREC:-$F7C/f7_frec_k6r_v7.py}      # G-1 v3: por defecto v7 (modulos del ejecutor SOLO de dev-bk-f4)
EST=${F7_EST_MIN:-6}; ULIM=${ULIM:-8000000}
case "$D" in 2026-11-16|2026-11-17|2026-11-25|2026-11-26|2026-11-27|2026-11-28) ;; *) echo "dia $D fuera de DEV/EVAL: rechazado"; exit 4;; esac
mkdir -p "$F4/motor/$C" "$F4/f7/logs"
LOG=$F4/f7/logs/${C}_$D.log; S=$F4/f7/logs/.sello_${C}_$D
hecho(){ for f in "$F4"/motor/$C/*_inf/frec_$D.json; do m="$(dirname "$f")/f7_modulos_$D.json"; [ -s "$f" ] && [ -s "$m" ] && [ "$f" -nt "$1" ] && [ "$m" -nt "$1" ] && return 0; done; return 1; }   # G-1 v3: un dia solo es HECHO si existe f7_modulos_DIA.json (proveniencia dev-bk-f4) ademas de frec_DIA.json
hecho "$RUNNER" && hecho "$FREC" && { echo "$(date -u +%FT%TZ) ya hecho $C $D"; exit 0; }
python3 -I -B "$F7C/f7_ventana.py" --dur "$EST" || { echo "$(date -u +%FT%TZ) ventana prohibida antes de encolar $C $D -> rc 75 (no gasta intento)"; exit 75; }
touch "$S" "$LOG"; L0=$(wc -l < "$LOG")
$CP bash -c "ulimit -v $ULIM; exec flock -s -w 1800 -E 75 ${F7_LOCK:-/tmp/siml_vivo.lock} bash $F7C/f7_guarda_y_exec.sh $EST env REARM_MODE=ack FREC_TVIS=0 FREC_W=$W HYST_UP=2 HYST_DOWN=1 FREC_OUT_ROOT=$F4/motor/$C/ F4_SEED=F4-v1 $* nice -n 19 ionice -c3 python3 -I -B -u $RUNNER $D inf" >> "$LOG" 2>&1
RC=$?
hecho "$S" && { echo "$(date -u +%FT%TZ) OK $C $D"; exit 0; }
NUEVO=$(tail -n +$((L0+1)) "$LOG" 2>/dev/null)
[ "$RC" = 75 ] && { echo "$(date -u +%FT%TZ) rc 75 (guarda/flock) $C $D: no gasta intento"; exit 75; }
if tail -2 /root/polymarket-research/logs/cron_pesado.log 2>/dev/null | grep -q "OMITIDO.*$C"; then echo "$(date -u +%FT%TZ) omitido por cola >55 min $C $D: no gasta intento"; exit 75; fi
if printf '%s\n' "$NUEVO" | grep -q "^BLOCKED:"; then echo "$(date -u +%FT%TZ) BLOCKED del motor ($(printf '%s\n' "$NUEVO" | grep '^BLOCKED:' | tail -1)) $C $D: no gasta intento"; exit 75; fi
echo "$(date -u +%FT%TZ) sin salida fresca (rc=$RC) $C $D"; printf '%s\n' "$NUEVO" | tail -3; exit 1
