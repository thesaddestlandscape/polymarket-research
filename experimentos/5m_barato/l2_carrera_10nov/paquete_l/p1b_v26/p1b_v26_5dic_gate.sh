#!/bin/bash
# OK Javi 5-Dic ~00:30Z: run real P1b v26 (config P1b de los 4 runs previos), franja B, 5-Dic 22:40Z. Esta copia vive en el REPO (commit/diff la cubren); en datalogs solo queda un lanzador de 1 linea que hace exec de este fichero (el `at` 134 sigue valiendo).
# Puerta (red-team ALTO-1, rondas 6-8): lanza SOLO si `verifica_listo_v26` (p1b_verifica_listo.sh) pasa: LISTO con paquete/codigo_sha/wrapper_sha16/config_sha iguales a lo calculado AHORA (genera_confirmacion_p1b.esperado()),
# commit_paquete ancestro de HEAD sin cambios en lo cubierto (paquete_l + latencias_vigentes.py) y arbol de lo cubierto limpio (los auto-commits de data/ NO cuentan). No hace `exec p1b_programado.sh`: lanza `p1b_programado_v26.sh B`
# (copia literal de p1b_programado.sh, dev-bk pineado, mas una 2.a verificacion justo antes de genera_confirmacion: entre ambos pasan hasta ~25 min). Si algo falla: aborta con Telegram y rc 3, 0 ordenes.
# Pruebas: P1B_GATE_DRY=1 (no lanza ni Telegram); P1B_LISTO_FILE=<ruta>; P1B_TEST_DIR=<dir con stubs L/ y D/> (sin Telegram; LISTO por defecto = $P1B_TEST_DIR/L/LISTO_v26_5dic) + P1B_SKIP_GIT=1 o P1B_REPO=<repo de prueba>.
L=/root/polymarket-research-datalogs/paquete_l; HERE=$(cd "$(dirname "$0")" && pwd)
REPO=/root/polymarket-research; PQ=experimentos/5m_barato/l2_carrera_10nov/paquete_l
D=/root/polymarket-research-dev-bk/experimentos/5m_barato/b_k_ejecutor; PY=/root/polymarket-research/.venv/bin/python
[ -n "${P1B_TEST_DIR:-}" ] && { D=$P1B_TEST_DIR/D; PY=/usr/bin/python3; L=$P1B_TEST_DIR/L; REPO=${P1B_REPO:-$REPO}; }
LISTO=${P1B_LISTO_FILE:-$L/LISTO_v26_5dic}; DRY=${P1B_GATE_DRY:-0}; LOG=$L/p1b_v26_5dic_gate.log; [ "$DRY" = 1 ] && LOG=/dev/stdout; [ -n "${P1B_TEST_DIR:-}" ] && LOG=$P1B_TEST_DIR/gate.log
TG(){ { [ "$DRY" = 1 ] || [ -n "${P1B_TEST_DIR:-}" ]; } && { echo "[sin Telegram] $1" >> $LOG; return; }; /usr/bin/python3 -c 'import sys; sys.path.insert(0,"/root/polymarket-research"); from shadow_digest import enviar_telegram as e; e(sys.argv[1])' "$1" >/dev/null 2>&1; }
abort(){ echo "$(date -u +%FT%TZ) ABORTO: $1" >> $LOG; TG "⛔ P1b v26 22:40Z NO lanzado: $1. 0 ordenes."; exit 3; }
source $HERE/p1b_verifica_listo.sh
verifica_listo_v26 || abort "$VERIFICA_MOTIVO"
echo "$(date -u +%FT%TZ) puerta OK: $(cat $LISTO | tr '\n' ' ') | cubierto: $(p1b_covered)" >> $LOG
[ "$DRY" = 1 ] && { echo "[DRY] puerta OK: NO se lanza p1b_programado_v26"; exit 0; }
exec bash $HERE/p1b_programado_v26.sh B
