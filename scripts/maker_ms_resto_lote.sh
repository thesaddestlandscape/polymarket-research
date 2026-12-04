#!/bin/bash
# 4-Dic: lote del derivado maker_ms_resto (ver scripts/maker_ms_resto.py). Dias con crudo en datalogs_auto SIN manifest COMPLETE, del mas viejo al mas nuevo,
# solo dias <= hoy-2 (cierre del dia + extractores de registro 03:45-04:10 ya corridos; desde 1-Nov exige registro_5m_barato/m5_registro del dia).
# Lanzar: scripts/cron_pesado.sh flock -n /tmp/maker_ms_resto.lock bash scripts/maker_ms_resto_lote.sh   (sin anidar cron_pesado). nice 19. Para a las 05:30Z / no arranca en 06:00-09:30Z.
# Nunca borra el crudo. Telegram al terminar el lote.
V=/mnt/HC_Volume_106538179; DL=/root/polymarket-research-datalogs; LOG=/root/polymarket-research/logs/maker_ms_resto.log
tg(){ /usr/bin/python3 -c "import sys; sys.path.insert(0,'/root/polymarket-research'); from shadow_digest import enviar_telegram as e; e(sys.argv[1], bot='cripto')" "$1" >/dev/null 2>&1; }
lim=$(date -u -d "-2 days" +%F); hecho=""; fallo=""
for d in $(ls $V/datalogs_auto/ | grep -oE '^maker_ms_2026-[0-9]{2}-[0-9]{2}' | cut -c10- | sort -u); do
  [ "$d" \> "$lim" ] && continue
  h=$(date -u +%H%M); { [ "$h" -ge 0530 ] && [ "$h" -lt 0930 ]; } && { echo "$(date -u +%FT%TZ) ventana: paro" >> $LOG; break; }
  m=$V/maker_ms_resto/maker_ms_resto_$d.manifest.json
  [ -s $m ] && grep -q '"estado": "COMPLETE"' $m && continue
  if [ "$d" \> "2026-10-31" ] && ! { ls $V/m5_registro/m5_registro_$d.csv.gz >/dev/null 2>&1 && ls $V/registro_5m_barato/maker_ms_${d}_* >/dev/null 2>&1; }; then echo "$(date -u +%FT%TZ) $d sin derivados registro: espera" >> $LOG; continue; fi
  ( ulimit -v 8000000; nice -n 19 ionice -c3 python3 -I -B -u /root/polymarket-research/scripts/maker_ms_resto.py $d ) >> $LOG 2>&1
  if grep -q '"estado": "COMPLETE"' $m 2>/dev/null; then hecho="$hecho $d"; else fallo="$fallo $d"; fi
done
[ -n "$fallo" ] && tg "🚨 maker_ms_resto: FALLO/NO COMPLETE en:$fallo (ver logs/maker_ms_resto.log); el crudo NO se borra"
[ -n "$hecho" ] && tg "✅ maker_ms_resto COMPLETE:$hecho (crudo conservado; borrado exige --borra-maker-ms)"
exit 0
