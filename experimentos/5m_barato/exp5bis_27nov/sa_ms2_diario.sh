#!/bin/bash
# sa_ms2_diario.sh [DIA ...] (30-Nov, engineer; prereg B-DEC-K6V2-30NOV-v3 §5/§7.5, RT 5c) -- extraccion DIARIA de sa_ms2 (ETH/SOL/XRP y BTC) de los dias >=29-N al PRECINTO + manifest sha256 por fichero/dia commiteado en git (SOLO el manifest).
# Sin argumentos: todos los dias 2026-11-29 .. ayer(UTC) sin manifest (recupera dias perdidos). Idempotente (ms_extract_v2 omite si existe; manifest inmutable).
# Salidas (fuera de git): precinto_29nov/sa_ms2/ms2_D.{npz,manifest.json} y precinto_29nov/sa_ms2_btc/... (chmod 700/600). NADIE lee su contenido hasta FREEZE; el evaluador de confirmacion aborta si manifiesto_precinto.py verifica falla.
# Disco: ~80 MB/dia (3 monedas) + BTC ~30-60 MB (npz ya comprimidos); retencion 45 d solo de dias con manifest y >45 d (nunca antes de FREEZE); sdb tiene 33 GB libres (30-Nov). Cron (lo instala el chief): ver linea al final.
# Falla (exit != 0) si cualquier dia/juego falla o el manifest no verifica; el cron avisa por Telegram con `||`. Log: logs/sa_ms2_diario.log (con marca de tiempo).
set -u
EXP=/root/polymarket-research/experimentos/5m_barato/exp5bis_27nov; PRE=${SA2D_PRE:-/root/polymarket-research-datalogs/precinto_29nov}; MS=${SA2D_MS:-/root/polymarket-research/experimentos/5m_barato/l2_carrera_10nov/ms_extract_v2.py}   # SA2D_*: solo para tests
MAN=${SA2D_MAN:-$EXP/precinto_manifests}; LOGD=${SA2D_LOGD:-/root/polymarket-research/logs}; mkdir -p $LOGD $PRE/sa_ms2 $PRE/sa_ms2_btc; chmod 700 $PRE $PRE/sa_ms2 $PRE/sa_ms2_btc; LOG=$LOGD/sa_ms2_diario.log; ts(){ date -u +%FT%TZ; }
if [ $# -gt 0 ]; then DIAS="$*"; else DIAS=""; d=2026-11-29; AY=$(date -u -d yesterday +%F); while [ "$d" \< "$AY" ] || [ "$d" = "$AY" ]; do [ -s $MAN/MANIFEST_$d.json ] || DIAS="$DIAS $d"; d=$(date -u -d "$d + 1 day" +%F); done; fi
RC=0; echo "$(ts) INICIO dias:${DIAS:- (ninguno)}" >> $LOG
for d in $DIAS; do
  [ "$d" \< "2026-11-29" ] && { echo "$(ts) $d anterior al precinto: omitido" >> $LOG; continue; }
  OKD=1
  for S in "ETH,SOL,XRP sa_ms2" "BTC sa_ms2_btc"; do
    C=${S% *}; O=$PRE/${S#* }/
    if [ -s $O/ms2_$d.npz ] && [ -s $O/ms2_$d.manifest.json ]; then echo "$(ts) $d $C ya extraido" >> $LOG; continue; fi
    ( ulimit -v 7000000; SA2_COINS=$C SA2_OUT=$O nice -n 19 ionice -c3 python3 -I -B -u $MS $d ) >> $LOGD/sa_ms2_diario_ms.log 2>&1
    if [ -s $O/ms2_$d.npz ] && [ -s $O/ms2_$d.manifest.json ]; then echo "$(ts) $d $C OK $(python3 -I -B -c "import json;m=json.load(open('$O/ms2_$d.manifest.json'));print(m['estado'],'tokens',m['tokens'],'q',m['q'],'t',m['t'])")" >> $LOG; else echo "$(ts) $d $C FALLO (sin salida)" >> $LOG; OKD=0; RC=1; fi
  done
  chmod -R go-rwx $PRE
  if [ $OKD = 1 ]; then
    python3 -I -B $EXP/manifiesto_precinto.py escribe $d --precinto $PRE --out $MAN >> $LOG 2>&1 && python3 -I -B $EXP/manifiesto_precinto.py verifica $d --precinto $PRE --out $MAN >> $LOG 2>&1 || { echo "$(ts) $d manifest FALLO" >> $LOG; RC=1; continue; }
    # commit SOLO del manifest (reintenta si index.lock: lo toma el commit automatico del loop; no se borra nunca)
    [ -n "${SA2D_NOGIT:-}" ] && continue
    cd /root/polymarket-research; git add -- experimentos/5m_barato/exp5bis_27nov/precinto_manifests/MANIFEST_$d.json
    for i in 1 2 3 4 5 6 7 8 9 10; do git commit -q -m "precinto 29-N: manifest sha256 del dia $d (solo manifest, sin datos)" -- experimentos/5m_barato/exp5bis_27nov/precinto_manifests/MANIFEST_$d.json >> $LOG 2>&1 && { echo "$(ts) $d manifest commiteado $(git rev-parse --short HEAD)" >> $LOG; break; }; sleep 30; [ $i = 10 ] && { echo "$(ts) $d COMMIT FALLO tras 10 intentos" >> $LOG; RC=1; }; done
  fi
done
# retencion: dias con manifest y >45 d (nunca se borra un dia sin manifest)
for f in $(find $PRE -type f -name 'ms2_*' -mtime +45 2>/dev/null); do d=$(echo $f | grep -oE '20[0-9]{2}-[0-9]{2}-[0-9]{2}' | head -1); [ -s $MAN/MANIFEST_$d.json ] && rm -f "$f" && echo "$(ts) retencion: $f" >> $LOG; done
echo "$(ts) FIN rc=$RC" >> $LOG; exit $RC
# CRON propuesto (instalar por la sesion principal; 01:40Z, tras cerrar maker_ms del dia anterior; fuera de 06-09Z):
# 40 1 * * * /root/polymarket-research/scripts/cron_pesado.sh flock -n /tmp/sa_ms2_diario.lock bash /root/polymarket-research/experimentos/5m_barato/exp5bis_27nov/sa_ms2_diario.sh >> /root/polymarket-research/logs/sa_ms2_diario.cron.log 2>&1 || /usr/bin/python3 -c "import sys; sys.path.insert(0,'/root/polymarket-research'); from shadow_digest import enviar_telegram as e; e('🚨 sa_ms2 diario (precinto 29-N) FALLÓ: logs/sa_ms2_diario.log')"
