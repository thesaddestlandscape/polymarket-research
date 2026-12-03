# f7_bc_vivo.sh -- funcion `bc_vivo` compartida por lanza_ciega_3dic.sh y lanza_cert_pegado.sh (se carga con `.`). Requiere BCPID. B/C esta vivo si el PID de lanza.pid es un lanza_total_v2* (por /proc/PID/cmdline,
# no kill -0: reutilizacion de PID) O si existe algun orquestador de la tanda2 (mismo criterio que f7_vigilante_r2). F7_BC_PGREP = patron sustituible solo en pruebas.
bc_vivo(){ local p; p=$(cat "$BCPID" 2>/dev/null)
  { [ -n "$p" ] && cat /proc/$p/cmdline 2>/dev/null | tr '\0' ' ' | grep -q lanza_total_v2; } && return 0
  pgrep -f "${F7_BC_PGREP:-[f]7_orq_v2.py --cola .*tanda2/TOTAL}" >/dev/null 2>&1; }
