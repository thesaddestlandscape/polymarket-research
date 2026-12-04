#!/bin/bash
# 4-Dic (Javi): regenera sa_ms2 (ETH/SOL/XRP + BTC, ms_extract_v2, mismo extractor que los dias antiguos) de los dias de maker_ms crudo SIN derivado ms2.
# Lanzar SIEMPRE como: scripts/cron_pesado.sh bash scripts/extrae_ms2_faltantes_4dic.sh   (sin anidar). Idempotente (ms_extract_v2 omite si existe).
# Escribe sha256 por fichero en disco_27nov/derivados_sha256.jsonl. Telegram al final (OK/FALLO). Nunca borra nada.
MS=/root/polymarket-research/experimentos/5m_barato/l2_carrera_10nov/ms_extract_v2.py
DL=/root/polymarket-research-datalogs; LOG=$DL/disco_27nov/extrae_ms2_faltantes.log; SHA=$DL/disco_27nov/derivados_sha256.jsonl
DIAS=${*:-"2026-10-19 2026-10-20 2026-10-21 2026-10-22 2026-10-23 2026-10-24 2026-10-25 2026-11-19 2026-11-20 2026-11-21 2026-11-22 2026-11-23"}
ts(){ date -u +%FT%TZ; }; fallos=0
tg(){ /usr/bin/python3 -c "import sys; sys.path.insert(0,'/root/polymarket-research'); from shadow_digest import enviar_telegram as e; e(sys.argv[1], bot='cripto')" "$1" >/dev/null 2>&1; }
for d in $DIAS; do
  h=$(date -u +%H%M); if [ "$h" -ge 0600 ] && [ "$h" -lt 0930 ]; then echo "$(ts) ventana 06-09:30Z: paro, se reanuda en el siguiente cron" >> $LOG; tg "extrae_ms2_faltantes pausado por ventana 06-09:30Z (reanuda en cron)"; exit 0; fi
  for S in "ETH,SOL,XRP sa_ms2" "BTC sa_ms2_btc"; do
    C=${S% *}; O=$DL/${S#* }/
    if [ -s $O/ms2_$d.npz ] && [ -s $O/ms2_$d.manifest.json ]; then continue; fi
    ( ulimit -v 7000000; SA2_COINS=$C SA2_OUT=$O nice -n 19 ionice -c3 python3 -I -B -u $MS $d ) >> $DL/disco_27nov/extrae_ms2_faltantes_ms.log 2>&1
    if [ -s $O/ms2_$d.npz ] && [ -s $O/ms2_$d.manifest.json ]; then
      echo "$(ts) $d $C OK" >> $LOG
      for f in $O/ms2_$d.npz $O/ms2_$d.manifest.json; do echo "{\"f\":\"$f\",\"sha256\":\"$(sha256sum $f | cut -d' ' -f1)\",\"bytes\":$(stat -c %s $f),\"t\":\"$(ts)\"}" >> $SHA; done
    else echo "$(ts) $d $C FALLO" >> $LOG; fallos=$((fallos+1)); fi
  done
done
echo "$(ts) FIN fallos=$fallos" >> $LOG
if [ $fallos -gt 0 ]; then tg "🚨 extrae_ms2_faltantes_4dic: $fallos extracciones FALLARON (ver disco_27nov/extrae_ms2_faltantes.log)"; exit 1; else tg "✅ sa_ms2 regenerado para maker_ms 19-25 Oct y 19-23 Nov (crudo conservado, sin borrar)"; fi
