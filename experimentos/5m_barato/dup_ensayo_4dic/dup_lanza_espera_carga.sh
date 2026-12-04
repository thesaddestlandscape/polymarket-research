#!/bin/bash
# dup_lanza_espera_carga.sh SESION OUT_DIR   (4-Dic; lanzador EXTERNO MINIMO de la sesion DUP: la espera NO va dentro del proceso)
# realpath -m OUT -> flock (un lanzador por OUT) -> echo $$ > OUT/lanza.pid -> espera con sondeo hasta: load5 LEIDA Y VALIDADA como numero y load5/nproc <= DUP_CARGA_MAX (1,5), minuto UTC 10-40 y [ahora, ahora+DUP_DURACION_MIN (90)] fuera de 06:00-09:15Z
# (hoy y manana); tope DUP_ESPERA_MAX_MIN (360) => exit 3 sin arrancar. Luego cd y `exec choom -n -500 -- python -I dup_ensayo_real.py ...`: el PID es el de Python, las senales le llegan directas,
# el rc es el suyo y hereda el fd 9 del flock. SIN nice (ejecutor con envio real), sin &, subshell, trap ni hijo. lanza.pid NO se borra (es del ultimo arranque; la verdad de "vivo" es el flock).
# Parar: dup_para.sh OUT (comprueba flock + cmdline antes de kill; nunca kill a ciegas sobre lanza.pid) (SIGTERM => el proceso hace el barrido). DINERO REAL: exige DUP_CONFIRMO_DINERO_REAL=1 (decision de Javi), si no exit 2.
# Pruebas: DUP_SECO=1 hace exec de un echo en vez de Python; DUP_LOADAVG, DUP_NOW_EPOCH, DUP_NPROC, DUP_ESPERA_MAX_S, DUP_SONDEO_S.
set -u
SES=${1:?sesion 1|2|3}; OUT=${2:?out dir}
[ "${DUP_CONFIRMO_DINERO_REAL:-0}" = 1 ] || { echo "falta DUP_CONFIRMO_DINERO_REAL=1 (dinero real: decision de Javi)"; exit 2; }
CARGA_MAX=${DUP_CARGA_MAX:-1.5}; DUR=${DUP_DURACION_MIN:-90}; SONDEO=${DUP_SONDEO_S:-30}; MAXS=${DUP_ESPERA_MAX_S:-$(( ${DUP_ESPERA_MAX_MIN:-360} * 60 ))}
AQUI=$(cd "$(dirname "$0")" && pwd) || exit 4
OUT=$(realpath -m "$OUT") || exit 4                                  # ruta absoluta ANTES de mkdir/flock (el cd posterior no la rompe)
mkdir -p "$OUT" && exec 9>"$OUT/lanza.lock" || exit 4
flock -n 9 || { echo "otro lanzador usa este OUT"; exit 6; }
echo $$ > "$OUT/lanza.pid" || exit 4                                  # YA en la espera (parar = kill del pid); tras el exec el PID es el mismo (Python)
condiciones(){   # imprime el motivo si NO se cumplen; vacio = ok
  local n h m s e l5 nc
  n=${DUP_NOW_EPOCH:-$(date -u +%s)}; h=$(date -u -d "@$n" +%-H); m=$(date -u -d "@$n" +%-M); s=$((h*60+m)); e=$((s+DUR))
  l5=$(awk '{print $2}' "${DUP_LOADAVG:-/proc/loadavg}" 2>/dev/null); nc=${DUP_NPROC:-$(nproc)}
  [[ "$l5" =~ ^[0-9]+(\.[0-9]+)?$ ]] || { echo "load5 ilegible ('$l5')"; return; }
  [[ "$nc" =~ ^[1-9][0-9]*$ ]] || { echo "nproc ilegible ('$nc')"; return; }
  awk -v a="$l5" -v n="$nc" -v u="$CARGA_MAX" 'BEGIN{exit !(a/n<=u)}' || { echo "carga $l5/$nc > $CARGA_MAX"; return; }
  [ "$m" -ge 10 ] && [ "$m" -le 40 ] || { echo "minuto $m fuera de 10-40"; return; }
  if { [ "$s" -lt 555 ] && [ "$e" -gt 360 ]; } || [ "$e" -gt 1800 ]; then echo "[ahora, ahora+${DUR}min] toca 06:00-09:15Z"; return; fi
}
T0=$(date -u +%s)
while mot=$(condiciones); [ -n "$mot" ]; do
  [ $(( $(date -u +%s) - T0 )) -ge "$MAXS" ] && { echo "tope de espera: $mot"; exit 3; }
  sleep "$SONDEO"
done
cd "$AQUI" || exit 4
CMD=(choom -n -500 -- /root/polymarket-research/.venv/bin/python -I dup_ensayo_real.py --sesion "$SES" --confirmo-dinero-real --out "$OUT")
[ "${DUP_SECO:-0}" = 1 ] && CMD=(echo "ARRANCARIA pid=$$:" "${CMD[@]}")
exec "${CMD[@]}" >> "$OUT/run.out" 2>&1
