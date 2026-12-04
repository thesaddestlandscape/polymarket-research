#!/bin/bash
# vigia_sdb_20gb.sh (5-Dic, OK Javi: guardar todo multivenue/archivo_permanente con aviso a 20 GB libres). Cron horario; Telegram 1 vez/dia (latch).
V=/mnt/HC_Volume_106538179; LATCH=/root/polymarket-research-datalogs/disco_27nov/vigia_sdb_20gb.latch; U=${UMBRAL_GB:-20}
mountpoint -q $V || exit 0
L=$(df -BG --output=avail $V | tail -1 | tr -dc 0-9); [ "$L" -ge "$U" ] && exit 0
[ "$(cat $LATCH 2>/dev/null)" = "$(date -u +%F)" ] && exit 0
A=$(du -sh $V/archivo_permanente 2>/dev/null | cut -f1)
/usr/bin/python3 -c 'import sys; sys.path.insert(0,"/root/polymarket-research"); from shadow_digest import enviar_telegram as e; e(sys.argv[1])' "💽 sdb con ${L} GB libres (<${U}). archivo_permanente=${A}. Decidir con Javi: disco/retención (regla: no perder nada)." >/dev/null 2>&1 && date -u +%F > $LATCH
