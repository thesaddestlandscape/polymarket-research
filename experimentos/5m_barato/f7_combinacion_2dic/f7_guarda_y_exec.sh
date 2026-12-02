#!/bin/bash
# f7_guarda_y_exec.sh DUR_MIN CMD... -- (E-6) se ejecuta DENTRO del cerrojo (tras la cola de cron_pesado + flock): si la ventana ya no es valida (puerta P1b / racimo / seco) sale con 75 SIN correr nada (no es fallo, no gasta intento).
D=$1; shift
python3 -I -B "$(dirname "$0")/f7_ventana.py" --dur "$D" || { echo "$(date -u +%FT%TZ) GUARDA-DENTRO: ventana prohibida tras la espera de cola -> rc 75 (no gasta intento)"; exit 75; }
exec "$@"
