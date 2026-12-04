#!/bin/bash
# [G-1 v3, 3-Dic: copia de run_f7_dia_v2.sh con runner/frec v7 por defecto y criterio de hecho que exige f7_modulos_DIA.json; v2 no se toca] run_f7_dia_v2.sh CELDA DIA W [ENV=VAL ...] -- (E-6, F7 tanda2, engineer 2-Dic) UN dia-simulacion, UN intento. Sustituye a run_f7_dia.sh (que no se edita: lo usa tanda1). Mismo nucleo (cron_pesado, ulimit 8 GB, flock -s siml_vivo, entorno del motor).
# Diferencias: (1) NO reintenta ni espera horas: devuelve rc y el ORQUESTADOR (f7_orq_v2.py) decide; (2) ventana comprobada ANTES de encolar y OTRA VEZ DENTRO del cerrojo (f7_guarda_y_exec.sh): la cola puede arrastrar el arranque a una puerta P1b;
# (3) codigos de salida: 0 hecho/ya hecho | 75 NO gasta intento (ventana prohibida, BLOCKED del motor por hora/RAM, cola >55 min OMITIDO, flock expirado) | 1 fallo real (sin salida fresca) | 4 dia fuera de DEV/EVAL.
# Verifica el JSON recien escrito (frec_DIA.json mas nuevo que el sello y que el codigo), nunca el rc del lanzador. Sustitutos para pruebas: F7_CP, F7_RUNNER, F7_FREC, F7_F4_ROOT, F7_EST_MIN, F7_HHMM_FAKE.
set -u
C=$1; D=$2; W=$3; shift 3
# 4-Dic: las celdas P2 de la plantilla (17-N) llevan F7_PW_LABELS=labels_franja_2026-11-17.json; en otro dia hay que usar las etiquetas de ESE dia (misma formula que f7_camplio_p2.labels_dia; identicas a las selladas de 16/17/25-N: probado)
NA=(); for a in "$@"; do case $a in F7_PW_LABELS=*) a="F7_PW_LABELS=$(python3 -I -B $(dirname "$0")/labels_franja_dia_4dic.py $D /root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/l2v3/p2_labels)" || exit 4;; esac; NA+=("$a"); done; set -- "${NA[@]}"
F7C=/root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic; AQ8=$(cd "$(dirname "$0")" && pwd)   # v4: guardas/ventana del original, runner+frec v8 de esta carpeta
F4=${F7_F4_ROOT:-/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4_dias_extra}   # v4: raiz APARTE (version aparte; no pisa motor/ sellado)
CP=${F7_CP:-/root/polymarket-research/scripts/cron_pesado.sh}
RUNNER=${F7_RUNNER:-$AQ8/f7_runner_v8.py}; FREC=${F7_FREC:-$AQ8/f7_frec_k6r_v8_dias.py}      # G-1 v3: por defecto v7 (modulos del ejecutor SOLO de dev-bk-f4)
EST=${F7_EST_MIN:-6}; ULIM=${ULIM:-8000000}
DEV_ENM="2026-11-16 2026-11-17 2026-11-18 2026-11-24 2026-11-25"; DEV_ENM2="2026-11-05 2026-11-06 2026-11-07 2026-11-08 2026-11-09 2026-11-10 2026-11-11 2026-11-12 2026-11-13 2026-11-14 2026-11-15"   # v5 (4-Dic): + DEV de ENMIENDA_DEV_2 (regimen A 05-15-N, solo con su sha256 vigente y el sello .okv2_PREP_DIA del pipeline)
ENM2=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/c_amplio_3dic/ENMIENDA_DEV_2_4dic.md
case " $DEV_ENM2 " in *" $D "*) (cd $(dirname $ENM2) && sha256sum -c --quiet ENMIENDA_DEV_2_4dic.md.sha256) >/dev/null 2>&1 || { echo "ENMIENDA_DEV_2 sin sha256 valido: rechazado"; exit 4; }; [ -f /root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/l2v3/.okv2_PREP_$D ] || { echo "pipeline previo de $D sin sello .okv2_PREP: rechazado"; exit 4; }; DEV_ENM="$DEV_ENM $D";; esac
case " $DEV_ENM " in *" $D "*) ;; *) echo "dia $D fuera del DEV de la enmienda: rechazado"; exit 4;; esac
L2V3=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/l2v3; ALT=$L2V3/ms2ref_alt
XENV="F7_MS2REF_ALT=$ALT/"; [ -n "${F7_CB_CACHE:-}" ] && XENV="$XENV F7_CB_CACHE=$F7_CB_CACHE"; [ "${F7_SIN_EXCLUIR:-0}" = 1 ] || XENV="$XENV F7_EXCLUIR_JSON=$L2V3/cobertura_$D.json"
# ronda 7 (code-review): el modo de exclusion entra en el criterio de hecho (marcador excl_modo_DIA.txt junto a frec_DIA.json): una salida hecha SIN exclusion no se reutiliza con exclusion (ni al reves)
if [ "${F7_SIN_EXCLUIR:-0}" = 1 ]; then EXMODE=sin_excluir; else EXMODE="excluir:$(sha256sum $L2V3/cobertura_$D.json 2>/dev/null | cut -c1-16)"; fi
[ -s "$ALT/r5_l2_$D.pkl" ] && [ -s "$ALT/l2/tok_$D.txt" ] || { echo "falta $ALT/r5_l2_$D.pkl (correr r5_l2_v3 + enlaza_alt.sh $D)"; exit 4; }
mkdir -p "$F4/motor/$C" "$F4/f7/logs"
LOG=$F4/f7/logs/${C}_$D.log; S=$F4/f7/logs/.sello_${C}_$D
hecho(){ for f in "$F4"/motor/$C/*_inf/frec_$D.json; do m="$(dirname "$f")/f7_modulos_$D.json"; [ -s "$f" ] && [ -s "$m" ] && [ "$(cat "$(dirname "$f")/excl_modo_$D.txt" 2>/dev/null)" = "$EXMODE" ] && [ "$f" -nt "$1" ] && [ "$m" -nt "$1" ] && return 0; done; return 1; }   # G-1 v3: un dia solo es HECHO si existe f7_modulos_DIA.json (proveniencia dev-bk-f4) ademas de frec_DIA.json
hecho "$RUNNER" && hecho "$FREC" && { echo "$(date -u +%FT%TZ) ya hecho $C $D"; exit 0; }
python3 -I -B "$F7C/f7_ventana.py" --dur "$EST" || { echo "$(date -u +%FT%TZ) ventana prohibida antes de encolar $C $D -> rc 75 (no gasta intento)"; exit 75; }
touch "$S" "$LOG"; L0=$(wc -l < "$LOG")
$CP bash -c "ulimit -v $ULIM; exec flock -s -w 1800 -E 75 ${F7_LOCK:-/tmp/siml_vivo.lock} bash $F7C/f7_guarda_y_exec.sh $EST env REARM_MODE=ack FREC_TVIS=0 FREC_W=$W HYST_UP=2 HYST_DOWN=1 FREC_OUT_ROOT=$F4/motor/$C/ F4_SEED=F4-v1 $XENV $* nice -n 19 ionice -c3 python3 -I -B -u $RUNNER $D inf" >> "$LOG" 2>&1
RC=$?
for f in "$F4"/motor/$C/*_inf/frec_$D.json; do [ -s "$f" ] && [ "$f" -nt "$S" ] && echo "$EXMODE" > "$(dirname "$f")/excl_modo_$D.txt"; done
hecho "$S" && { echo "$(date -u +%FT%TZ) OK $C $D"; exit 0; }
NUEVO=$(tail -n +$((L0+1)) "$LOG" 2>/dev/null)
[ "$RC" = 75 ] && { echo "$(date -u +%FT%TZ) rc 75 (guarda/flock) $C $D: no gasta intento"; exit 75; }
if tail -2 /root/polymarket-research/logs/cron_pesado.log 2>/dev/null | grep -q "OMITIDO.*$C"; then echo "$(date -u +%FT%TZ) omitido por cola >55 min $C $D: no gasta intento"; exit 75; fi
if printf '%s\n' "$NUEVO" | grep -q "^BLOCKED:"; then echo "$(date -u +%FT%TZ) BLOCKED del motor ($(printf '%s\n' "$NUEVO" | grep '^BLOCKED:' | tail -1)) $C $D: no gasta intento"; exit 75; fi
echo "$(date -u +%FT%TZ) sin salida fresca (rc=$RC) $C $D"; printf '%s\n' "$NUEVO" | tail -3; exit 1
