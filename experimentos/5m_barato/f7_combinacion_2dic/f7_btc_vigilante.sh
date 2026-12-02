#!/bin/bash
# f7_btc_vigilante.sh (engineer 2-Dic noche; F7-BTC ENMIENDA A4) -- cron */15: si el lanzador BTC cayo (sin FIN/FALLO terminal) lo relanza (idempotente, retoma por ledger). Al FIN o vencido el plazo se QUITA a si mismo y al latido de cron. 0 ordenes.
R=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7btc; T=$R/tanda; F7C=/root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic; Z=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7
tg(){ cd /root/polymarket-research && .venv/bin/python -c "import sys; from shadow_digest import enviar_telegram as e; e(sys.argv[1])" "$1" >/dev/null 2>&1; }
quita(){ crontab -l 2>/dev/null | grep -v "f7_btc_vigilante.sh" | grep -v "f7_latido_btc.py" | crontab -; }
PLAZO=$(cat $T/plazo.txt 2>/dev/null || echo 2026-12-09T00:00:00Z)
if [ -f $T/FIN ]; then echo "$(date -u +%FT%TZ) FIN: quito vigilante y latido de cron" >> $T/vigilante.log; quita; exit 0; fi
[ "$(date -u +%Y%m%d%H%M)" -ge "$(echo $PLAZO | tr -d ':TZ-' | cut -c1-12)" ] && { echo "$(date -u +%FT%TZ) plazo vencido: quito vigilante y latido" >> $T/vigilante.log; tg "F7-BTC: plazo vencido ($PLAZO); lo no hecho queda PARTIAL. Vigilante y latido retirados de cron."; quita; exit 0; }
[ -f $T/STOP ] && exit 0
if [ -f $T/FALLO ]; then
  case "$(cat $T/FALLO)" in
    disco*) a=$(df -BG --output=avail "$Z" | tail -1 | tr -dc 0-9); [ -n "$a" ] && [ "$a" -ge 12 ] && rm -f $T/FALLO || exit 0;;      # fallo por disco: autocura cuando vuelve a haber >= 12 GB
    *) exit 0;;                                                                                                                           # fallo de logica: requiere persona (el latido lo grita cada hora)
  esac
fi
if [ -f $T/lanza.pid ] && kill -0 $(cat $T/lanza.pid) 2>/dev/null; then exit 0; fi
pgrep -f "[f]7_orq_v2.py --cola $T" >/dev/null && exit 0
pgrep -f "[l]anza_f7_btc.sh" >/dev/null && exit 0
echo "$(date -u +%FT%TZ) vigilante BTC: lanzador caido, relanzo lanza_f7_btc.sh $PLAZO" >> $T/vigilante.log
mkdir -p $T; cd $F7C && setsid nohup bash lanza_f7_btc.sh $PLAZO >> $T/lanza_f7_btc.out 2>&1 < /dev/null &
tg "F7-BTC: lanzador caido, RELANZADO por el vigilante (retoma donde quedo)"
