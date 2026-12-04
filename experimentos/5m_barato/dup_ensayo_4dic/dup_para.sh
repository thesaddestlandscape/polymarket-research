#!/bin/bash
# Para una sesion DUP de forma segura: solo manda SIGTERM si el lock del OUT esta cogido y el PID es de verdad DUP (evita PIDs reutilizados).
# Uso: dup_para.sh OUT
set -u; OUT=$(realpath -m "${1:?uso: dup_para.sh OUT}"); P=$(cat "$OUT/lanza.pid" 2>/dev/null) || { echo "sin lanza.pid"; exit 1; }
flock -n "$OUT/lanza.lock" true 2>/dev/null && { echo "lock libre: no hay sesion viva en $OUT"; exit 0; }
tr '\0' ' ' < /proc/$P/cmdline 2>/dev/null | grep -qE 'dup_ensayo_real\.py|dup_lanza_espera_carga\.sh' || { echo "PID $P no es DUP: NO se manda nada"; exit 2; }
kill -TERM "$P" && echo "SIGTERM a $P (barrido y cierre limpio en curso)"
