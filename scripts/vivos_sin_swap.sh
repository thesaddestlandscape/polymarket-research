#!/bin/bash
# 2-Dic (OK Javi): ejecutores con dinero real (PRECIERRE, ejeclive) en cgroup propio con swap PROHIBIDO (memory.swap.max=0),
# sin límite de RAM (memory.max=max: no añade riesgo de OOM). Idempotente: cron */5 re-mete el PID actual si el watchdog los reinicia.
# Deshacer: echo PID > /sys/fs/cgroup/cgroup.procs (o borrar este cron y dejar que mueran/reinicien fuera).
G=/sys/fs/cgroup/vivos_sin_swap
[ -d $G ] || mkdir $G
[ "$(cat $G/memory.swap.max)" = "0" ] || echo 0 > $G/memory.swap.max
for pat in "[r]esolution_sniper_precierre_executor.py" "[e]xecutores_live_consolidado.py"; do
  for P in $(pgrep -f "python.*$pat"); do
    grep -qx "$P" $G/cgroup.procs || { echo $P > $G/cgroup.procs && echo "$(date -u +%FT%TZ) movido $P ($pat)"; }
  done
done
