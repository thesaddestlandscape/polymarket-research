#!/bin/bash
# 4-Dic: COPIA del arreglo del deadlock anidado (a36e36d7dbb). scripts/cron_pesado.sh vuelve a e452ecbd porque su sha está en HASHES_rf5.txt y entra en el SELLO de RF5/C AMPLIO/F7. Usar este fichero (y F7_CP=...cron_pesado_anidado.sh) para jobs que se anidan (F7-BTC stoprule→margenes). Fuera y dentro deben ir por ESTE script.
# Semaforo global de crons pesados (02-Nov, anti-OOM): UNO a la vez + espera a MemAvailable >= 3 GB (max 10 min; luego corre y lo anota).
# Uso en crontab: scripts/cron_pesado.sh <comando...>   (el comando conserva su propio flock -n / ulimit / nice)
LOG=/root/polymarket-research/logs/cron_pesado.log
# 4-Dic (deadlock): un job YA dentro de cron_pesado que lanza otro cron_pesado (f7_btc_stoprule -> f7_btc_margenes) se esperaba a
# si mismo (el padre tiene el flock; el hijo espera 55 min, OMITIDO, reintenta x12) y bloqueaba TODA la cola 04:22-06:50Z.
# Anidado SOLO si el marcador apunta a un ANCESTRO vivo (cadena de ppid; el pid sobrevive a choom/systemd-run --scope, que hacen exec)
# y el lock global sigue cogido. Lanzados fuera del arbol (at/cron/screen) no tienen ese ancestro -> cola normal; un `setsid cmd &`
# del propio job SI es descendiente mientras el padre viva -> anidado (serializado con sus hermanos, dentro del tope del padre).
# El propio pid cuenta: `bash -c "cron_pesado.sh X"` hace exec y el hijo ES el pid marcado (reabrir fd 9 soltaria el lock global).
# Hermanos anidados del mismo padre se serializan entre si (lock propio) y conservan la espera de RAM/postmortem. (/code-review 4-Dic)
esperar_ram() { for i in $(seq 1 30); do
    a=$(awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo)
    [ "${a:-0}" -ge 3000 ] && ! pgrep -f "python.* /root/polymarket-research/shadow_postmortem.py" >/dev/null && break; sleep 20; done; }
es_ancestro() { case "$1" in ''|*[!0-9]*|0|1) return 1;; esac; [ "$$" = "$1" ] && return 0; local p=$$ n=0; while [ "$p" -gt 1 ] && [ $n -lt 64 ]; do p=$(awk '/^PPid:/{print $2}' /proc/$p/status 2>/dev/null)
    case "$p" in ''|*[!0-9]*) return 1;; esac; [ "$p" = "$1" ] && return 0; n=$((n+1)); done; return 1; }   # PPid de status: comm con espacios/')' no rompe
if [ -n "${CRON_PESADO_DENTRO:-}" ] && es_ancestro "$CRON_PESADO_DENTRO" && ! flock -n /tmp/cron_pesado.lock true 2>/dev/null; then
  [ $# -gt 0 ] || { echo "$(date -u +%FT%TZ) ANIDADO sin comando, aborta" >> "$LOG"; exit 2; }
  # locks de padres muertos hace >1 dia y que nadie tiene cogidos (flock -n): limpieza sin quitarle el fichero a un hermano vivo
  find /tmp -maxdepth 1 -name 'cron_pesado_anidado.*.lock' -mmin +1440 2>/dev/null | while read -r f; do q=${f#/tmp/cron_pesado_anidado.}
    q=${q%.lock}; [ -d "/proc/$q" ] || flock -n "$f" rm -f -- "$f"; done
  exec 8>/tmp/cron_pesado_anidado.$CRON_PESADO_DENTRO.lock
  if ! flock -w 3300 8; then echo "$(date -u +%FT%TZ) OMITIDO ANIDADO (hermano >55 min, padre $CRON_PESADO_DENTRO): $*" >> "$LOG"; exit 0; fi
  esperar_ram; padre=$CRON_PESADO_DENTRO; export CRON_PESADO_DENTRO=$$   # un nieto anidado espera en el lock de ESTE nivel, no en el suyo
  c=$(grep -o 'pesados.slice[^ ]*' /proc/self/cgroup | head -1)
  echo "$(date -u +%FT%TZ) ANIDADO (padre ${padre}, cgroup ${c:-SIN_CGROUP->scope propio}, RAM ${a}MB): $*" >> "$LOG"
  if [ -z "$c" ]; then   # el padre cayo al camino sin cgroup: el hijo no hereda tope de RAM -> se le da su propio scope
    cap=$(( ${a:-0} - 1200 )); [ $cap -lt 2500 ] && cap=2500; [ $cap -gt 5500 ] && cap=5500
    systemd-run --scope --quiet --slice=pesados.slice -p MemoryMax=1G true 2>/dev/null && \
      exec choom -n 500 -- systemd-run --scope --quiet --slice=pesados.slice -p MemoryMax=${cap}M -p MemoryHigh=$((cap*9/10))M -p MemorySwapMax=0 -- "$@"
  fi
  exec "$@"
fi
unset CRON_PESADO_DENTRO
exec 9>/tmp/cron_pesado.lock
if ! flock -w 3300 9; then echo "$(date -u +%FT%TZ) OMITIDO (cola >55 min): $*" >> "$LOG"; exit 0; fi
for i in $(seq 1 30); do
  a=$(awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo)
  # 10-Nov: shadow_postmortem.py pica a ~3,2 GB (OOM-kills): no arrancar un cron pesado mientras corre (fail-open tras el max de 10 min)
  [ "${a:-0}" -ge 3000 ] && ! pgrep -f "python.* /root/polymarket-research/shadow_postmortem.py" >/dev/null && break; sleep 20
done
[ "${a:-0}" -lt 3000 ] && echo "$(date -u +%FT%TZ) RAM baja (${a} MB) tras 10 min; se ejecuta igualmente: $*" >> "$LOG"
# 13-Nov (OOM): los crons pesados son reintentables -> victima PREFERIDA del OOM-killer (adj +500, lo heredan sus hijos), para que no caigan observadores/vigiasfreq.
# 17-Nov (45 OOM-kills/24 h, swap 8 GB lleno): cada job pesado corre en su propio cgroup dentro de pesados.slice con
# MemoryMax dinamico = MemAvailable al arrancar - 1200 MB de reserva (rango 2500..5500 MB). Si se pasa, el OOM del CGROUP mata
# solo a ese job (reintentable) en vez de agotar la RAM global, tirar de swap (ciclo postmortem 629 s) o matar sesiones/systemd.
# MemorySwapMax=0: el swap ya esta lleno con procesos de larga vida. Fallback sin cgroup si systemd-run falla.
a=$(awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo); cap=$(( ${a:-0} - 1200 )); [ $cap -lt 2500 ] && cap=2500; [ $cap -gt 5500 ] && cap=5500
echo "$(date -u +%FT%TZ) INICIO cap=${cap}MB disp=${a}MB: $*" >> "$LOG"
if command -v systemd-run >/dev/null && systemd-run --scope --quiet --slice=pesados.slice -p MemoryMax=1G true 2>/dev/null; then
  export CRON_PESADO_DENTRO=$$; exec choom -n 500 -- systemd-run --scope --quiet --slice=pesados.slice -p MemoryMax=${cap}M -p MemoryHigh=$((cap*9/10))M -p MemorySwapMax=0 -- "$@"
fi
export CRON_PESADO_DENTRO=$$; exec choom -n 500 -- "$@"
