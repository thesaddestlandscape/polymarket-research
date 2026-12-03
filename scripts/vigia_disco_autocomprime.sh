#!/bin/bash
# vigia_disco_autocomprime.sh (3-Dic, Javi: "vigia constante que comprima lo que haga falta sin perder ni un dato").
# Cron */15. Si el volumen sdb baja de UMBRAL_SDB GB libres o la raiz de UMBRAL_RAIZ GB, adelanta SOLO la fase de COMPRESION
# del nocturno (scripts/comprimir_data_historica.sh): mismas familias y mismas ventanas (cutoffs), cuyos lectores ya son gz-aware.
# NUNCA borra datos: no ejecuta ninguna retencion; el unico rm es el del original tras verificar byte a byte (zcat | cmp).
# Symlinks (mover_datalogs_a_sdb / data/wallets): comprime el DESTINO en su propio volumen y deja un symlink X.gz -> destino.gz
# (el nocturno escribia el .gz en la raiz y dejaba el crudo huerfano en sdb hasta 10 dias).
# Guardas: flock compartido con el nocturno (/tmp/comprimir_data.lock), fichero no abierto (fuser), mtime >60 min, espacio
# para el .gz en el FS destino, nice 19 + ionice c3. Si tras la pasada sigue por debajo de UMBRAL_AVISO: Telegram (latch 3 h)
# con las familias grandes sin comprimir para decidir a mano (no se tocan solas: sus lectores no estan verificados).
set -u
UMBRAL_SDB=${UMBRAL_SDB:-18}; UMBRAL_RAIZ=${UMBRAL_RAIZ:-4}; UMBRAL_AVISO=${UMBRAL_AVISO:-13}
VOL=/mnt/HC_Volume_106538179; R=/root/polymarket-research; DL=/root/polymarket-research-datalogs
EST=$DL/disco_27nov/autocomprime_latch; LOG=$R/logs/vigia_disco_autocomprime.log
ts(){ date -u +%FT%TZ; }
gb(){ df -B1G --output=avail "$1" | tail -1 | tr -d ' '; }
S0=$(gb $VOL); R0=$(gb /)
if [ "${FORZAR:-0}" != 1 ] && [ "$S0" -ge "$UMBRAL_SDB" ] && [ "$R0" -ge "$UMBRAL_RAIZ" ]; then exit 0; fi
exec 9>/tmp/comprimir_data.lock; flock -n 9 || { echo "$(ts) nocturno en curso, salto" >> $LOG; exit 0; }
mountpoint -q $VOL || { echo "$(ts) volumen no montado, no hago nada" >> $LOG; exit 1; }
echo "$(ts) INICIO sdb=${S0}G raiz=${R0}G" >> $LOG
c(){ date -u -d "-$1 days" +%Y-%m-%d; }
OK=0; ERR=0; LIBERADO=0
comprime(){  # $1=dir $2=patron $3=cutoff $4=mtime(opcional)
  local f fecha real gz sz
  for f in "$1"/$2; do
    [ -e "$f" ] || continue
    case "$f" in *.gz|*.tmp) continue;; esac
    fecha=$(basename "$f" | grep -oE '[0-9]{4}-[0-9]{2}-[0-9]{2}' | head -1); [ -n "$fecha" ] || continue
    [[ "$fecha" < "$3" ]] || continue
    [ -e "$f.gz" ] || [ -L "$f.gz" ] && { echo "$(ts) SKIP ya existe $f.gz" >> $LOG; continue; }
    real=$(readlink -f "$f"); [ -f "$real" ] || continue
    [ -e "$real.gz" ] && { echo "$(ts) SKIP ya existe $real.gz" >> $LOG; continue; }
    [ -n "$(find "$real" -mmin -60)" ] && continue
    fuser -s "$real" 2>/dev/null && { echo "$(ts) SKIP abierto $real" >> $LOG; continue; }
    sz=$(stat -c %s "$real")
    [ $(df -B1 --output=avail "$(dirname "$real")" | tail -1) -gt $((sz/2 + 1000000000)) ] || { echo "$(ts) SKIP sin espacio para $real" >> $LOG; continue; }
    gz="$real.gz"
    if nice -n 19 ionice -c3 gzip -6 -c "$real" > "$gz.tmp" && nice -n 19 ionice -c3 cmp -s <(zcat "$gz.tmp") "$real"; then
      touch -r "$real" "$gz.tmp"   # conserva mtime (stat_logico de predictions y firmas de cache)
      mv "$gz.tmp" "$gz"
      if [ -L "$f" ]; then ln -s "$gz" "$f.gz.lnk" && touch -h -r "$real" "$f.gz.lnk" && mv -T "$f.gz.lnk" "$f.gz" && rm -f "$f" "$real"
      else rm -f "$f"; fi
      OK=$((OK+1)); LIBERADO=$((LIBERADO + sz - $(stat -c %s "$gz")))
      echo "$(ts) OK $f ($sz -> $(stat -c %s "$gz") bytes, cmp verificado)" >> $LOG
    else rm -f "$gz.tmp"; ERR=$((ERR+1)); echo "$(ts) ERROR verificacion, original conservado: $real" >> $LOG; fi
  done
}
cd $R
comprime data/markets "*.csv" "$(c 2)"
comprime data/wallets "leaderboard_*.csv" "$(c 2)"
comprime data/wallets "positions_*.csv" "$(c 2)"
comprime data/trades "*.csv" "$(c 3)"
comprime data/prices "chainlink_*.csv" "$(c 3)"
comprime data/prices "polybolt_*.csv" "$(c 3)"
comprime data/shadow "sports_spread_fase0_*.csv" "$(c 3)"
comprime data/shadow "predictions_*.csv" "$(c 3)" mtime
comprime data/sports "activity_ws_*.csv" "$(c 3)"
cd $DL
for p in "polymarket_activity_*.csv" "libro_ambos_lados_*.csv" "libro_book_ws_*.csv" "requote_mejora_sombra_*.csv"; do comprime . "$p" "$(c 3)"; done
[ -d $VOL/libro5_tx ] && comprime $VOL/libro5_tx "libro5_tx_*.csv" "$(c 0)"
S1=$(gb $VOL); R1=$(gb /)
echo "$(ts) FIN ok=$OK err=$ERR liberado=$((LIBERADO/1048576)) MB sdb ${S0}->${S1}G raiz ${R0}->${R1}G" >> $LOG
if [ "$S1" -lt "$UMBRAL_AVISO" ] || [ "$R1" -lt 3 ] || [ "$ERR" -gt 0 ]; then
  ult=$(cat $EST 2>/dev/null || echo 0)
  if [ $(( $(date +%s) - ult )) -ge 10800 ]; then
    top=$(cd $VOL && timeout 120 find datalogs_auto agentes_datos -xdev -type f -mmin +1440 ! -name "*.gz" ! -name "*.zst" ! -name "*.npz" ! -name "*.parquet" -size +20M -printf "%s %p\n" 2>/dev/null \
      | awk '{n=$2; sub(/[0-9]{4}-[0-9]{2}-[0-9]{2}.*/,"*",n); s[n]+=$1} END{for(k in s) printf "%.1f GB %s\n",s[k]/1e9,k}' | sort -rn | head -6)
    msg="💽 autocomprime: tras la pasada sdb ${S1} GB / raíz ${R1} GB libres (comprimido ok=$OK, err=$ERR, $((LIBERADO/1048576)) MB). Nada borrado. Candidatas sin comprimir (lectores sin verificar, decidir a mano):
$top"
    if python3 -c "import sys; sys.path.insert(0,'$R'); from shadow_digest import enviar_telegram; enviar_telegram(sys.argv[1], bot='cripto')" "$msg" >> $LOG 2>&1; then
      date +%s > $EST
    fi
  fi
fi
exit 0
