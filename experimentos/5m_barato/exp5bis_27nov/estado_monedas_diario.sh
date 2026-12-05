#!/bin/bash
# estado_monedas_diario.sh [DIA1 [DIA2]]  (5-Dic, OK Javi; requisito del vigia_rf5_v2v3 R11). Productor DIARIO de datalogs/exp5bis_27nov/estado_monedas_<D>.json (estado_monedas_cli.py).
# Sin argumentos: D-1 (UTC). Con DIA1 [DIA2]: rango (relleno de atrasados). Debe lanzarse por scripts/cron_pesado_estricto.sh (cola global, OMITIDO => rc 75) y FUERA de 06:00-09:30Z
# (el cron va a las 11:15Z: sa_ms/ms_D de D-1 lo crea otro cron ~10:45Z y el on-chain de D-1 ya esta). Exit != 0 si falta/esta corrupto el JSON de cualquier dia, si trae `error`, o si ETH/SOL/XRP no tienen estado; el cron avisa por Telegram con `||`.
# Cada dia sobrescribe su JSON dejando antes una copia .pre_<epoch> la primera vez (nada se pierde). Log con marca de tiempo en logs/estado_monedas_diario.log (stdout del cron).
set -u
EXP=/root/polymarket-research/experimentos/5m_barato/exp5bis_27nov; OUT=${EMD_OUT:-/root/polymarket-research-datalogs/exp5bis_27nov}
ts() { date -u +%FT%TZ; }
H=$(date -u +%H%M); if [ -z "${EMD_SIN_VENTANA:-}" ] && [ "$H" -ge 0600 ] && [ "$H" -lt 0930 ]; then echo "$(ts) ABORTA: ventana 06:00-09:30Z (pesado prohibido)"; exit 2; fi
D1=${1:-$(date -u -d yesterday +%F)}; D2=${2:-$D1}; RC=0
d=$D1
while [ "$d" \< "$D2" ] || [ "$d" = "$D2" ]; do
  f=$OUT/estado_monedas_$d.json
  [ -s "$f" ] && [ ! -e "$f.pre_5dic" ] && cp -p "$f" "$f.pre_5dic"
  rm -f "$f.nuevo"
  echo "$(ts) INICIO $d"
  ( ulimit -v 3000000; export ARROW_DEFAULT_MEMORY_POOL=system MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; cd $EXP && nice -n 19 ionice -c3 python3 -I -B $EXP/estado_monedas_cli.py $d $d )
  rc=$?
  python3 -I -B - "$f" "$d" "$rc" <<'PY'
import json, sys, os, time
f, d, rc = sys.argv[1], sys.argv[2], int(sys.argv[3])
try:
    j = json.load(open(f)); assert os.path.getmtime(f) > time.time() - 7200, 'JSON no regenerado ahora'
    assert 'error' not in j, 'error: ' + str(j['error'])[:200]
    assert rc == 0, f'rc={rc}'
    est = {c: (j.get(c) or {}).get('estado') for c in ('eth', 'sol', 'xrp')}; assert all(est.values()), est
    print('OK', d, est)
except Exception as e:
    print('FALLO', d, type(e).__name__, e); sys.exit(1)
PY
  [ $? -eq 0 ] || RC=1
  echo "$(ts) FIN $d"
  d=$(date -u -d "$d + 1 day" +%F)
done
exit $RC
