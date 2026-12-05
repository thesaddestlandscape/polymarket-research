#!/bin/bash
# (Vive en el REPO, cubierto por commit/diff; lo lanza la puerta p1b_v26_5dic_gate.sh.) p1b_programado_v26.sh (5-Dic, ronda 7-8): COPIA LITERAL de p1b_programado.sh (que NO se edita) + UNA verificacion (verifica_listo_v26) JUSTO antes de genera_confirmacion_p1b.py (entre la puerta y ese punto pasan hasta ~25 min).
# Test: P1B_TEST_DIR=<dir> sustituye L/D/P por stubs y desactiva Telegram. Todo lo demas es identico al original.
# P1b real programado (OK Javi 26-Nov "dejalo todo programado"). Uso: p1b_programado.sh A|B
# Las puertas (<=2 runs/dia, 0 gasto previo, franja, hashes) las aplica p1b_lanza/p1b_paquete: este script no se salta nada.
# 27-Nov (tras BLOCKED 11:05Z por ack lento con host presionado): (1) PREFLIGHT de carga ANTES de generar la confirmacion y lanzar (p1b_preflight.py: MemAvailable, PSI, swap-in; espera hasta P1B_ESPERA_MIN=15);
# si no se cumple => BLOCKED_PREFLIGHT, 0 ordenes, NO se crea p1b_real_* ni se consume confirmacion/cupo; (2) prioridad del proceso P1b (nice -10, ionice -c2 -n0, choom -500) solo para SU cadena;
# (3) muestreo 1 Hz de PSI/swap/fallos de pagina durante el run (evidencia local-vs-remoto que faltaba). No cambia kills, presupuesto ni reglas de medicion.
F=$1; D=/root/polymarket-research-dev-bk/experimentos/5m_barato/b_k_ejecutor; P=/root/polymarket-research/.venv/bin/python
L=/root/polymarket-research-datalogs/paquete_l; HERE=$(cd "$(dirname "$0")" && pwd)
[ -n "${P1B_TEST_DIR:-}" ] && { D=$P1B_TEST_DIR/D; P=/usr/bin/python3; L=$P1B_TEST_DIR/L; }
REPO=${P1B_REPO:-/root/polymarket-research}; PQ=experimentos/5m_barato/l2_carrera_10nov/paquete_l; PY=$P; [ -z "${P1B_TEST_DIR:-}" ] && PY=/root/polymarket-research/.venv/bin/python; LISTO=${P1B_LISTO_FILE:-$L/LISTO_v26_5dic}
source $HERE/p1b_verifica_listo.sh
LOG=$L/p1b_programado_$(date -u +%Y%m%d)_$F.log
EST=$L/p1b_preflight_$(date -u +%Y%m%dT%H%M%SZ)_$F.json
cd $D || exit 1
# 27-Nov (OK Javi): SEMAFORO GLOBAL de crons pesados durante preflight+lanzamiento (p1b_lock.sh: mismo flock que scripts/cron_pesado.sh; espera <=P1B_LOCK_WAIT_S=600 s,
# retencion <=P1B_LOCK_HOLD_S=3000 s, se libera siempre: trap EXIT + muerte del padre). Fail-open con aviso en el log si no se consigue.
source $L/p1b_lock.sh
trap p1b_lock_release EXIT
{ date -u +%FT%TZ; uptime
  p1b_lock_acquire
  /usr/bin/python3 -I $L/p1b_preflight.py --franja $F --espera-min ${P1B_ESPERA_MIN:-15} --estado $EST; rcpf=$?
  if [ $rcpf -ne 0 ]; then
    echo "FIN_PROGRAMADO BLOCKED_PREFLIGHT rc=$rcpf (0 ordenes; estado $EST)"
  else
    SAMP=$L/p1b_sistema_$(date -u +%Y%m%dT%H%M%SZ)_$F.log
    setsid timeout 2700 bash -c 'while :; do echo "$(date -u +%T.%N) $(head -1 /proc/pressure/cpu)|$(head -1 /proc/pressure/memory)|$(grep -E "^(pswpin|pswpout|pgmajfault) " /proc/vmstat | tr "\n" " ")|$(cut -d" " -f1-3 /proc/loadavg)"; sleep 1; done' > $SAMP 2>&1 &
    SPID=$!
    if verifica_listo_v26; then                                                                  # v26 ronda 7: el codigo no pudo cambiar durante el lock + preflight (hasta ~25 min)
      $P -I genera_confirmacion_p1b.py --force && \
      nice -n -10 ionice -c2 -n0 choom -n -500 -- $P -I p1b_lanza.py --franja $F --real --confirmacion confirmacion_p1b.txt --ok-javi-p1b; rc=$?
    else
      rc=97; echo "ABORTO_LISTO: $VERIFICA_MOTIVO (0 ordenes; ni genera_confirmacion ni p1b_lanza)"
      [ -z "${P1B_TEST_DIR:-}" ] && { /usr/bin/python3 -c "import sys; sys.path.insert(0,'/root/polymarket-research'); from shadow_digest import enviar_telegram as e; e(sys.argv[1])" "⛔ P1b v26: el codigo cambio tras la puerta ($VERIFICA_MOTIVO). 0 ordenes." >/dev/null 2>&1 || true; }
    fi
    kill -- -$SPID 2>/dev/null
    echo "FIN_PROGRAMADO rc=$rc (muestreo sistema: $SAMP)"
  fi
  p1b_lock_release; } >> $LOG 2>&1
R=$(tail -40 $LOG | grep -E "FIN status|FIN rc|FIN_PROGRAMADO" | tail -3 | tr '\n' ' ')
if [ -z "${P1B_TEST_DIR:-}" ]; then /usr/bin/python3 -c "import sys; sys.path.insert(0,'/root/polymarket-research'); from shadow_digest import enviar_telegram as e; e(sys.argv[1])" "P1b real franja $F: $R" >/dev/null 2>&1 || true; fi
