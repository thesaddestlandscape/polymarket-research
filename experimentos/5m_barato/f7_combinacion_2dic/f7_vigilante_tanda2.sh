#!/bin/bash
# f7_vigilante_tanda2.sh (cron */15, 2-Dic chief): si el lanzador de tanda2 COMPLETA no está vivo, no hay FIN ni STOP y no venció el plazo -> lo relanza (idempotente, retoma) y avisa por Telegram.
T=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/tanda2/TOTAL; F7C=/root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic
[ -f $T/lanza.pid ] || exit 0; [ -f $T/FIN ] && exit 0; [ -f $T/STOP ] && exit 0; [ -f $T/FALLO ] && exit 0
[ "$(date -u +%Y%m%d%H%M)" -ge 202612041000 ] && exit 0
kill -0 $(cat $T/lanza.pid) 2>/dev/null && exit 0; pgrep -f "[f]7_orq_v2.py --cola $T" >/dev/null && exit 0
echo "$(date -u +%FT%TZ) vigilante: lanzador caído, relanzo" >> $T/vigilante.log
cd $F7C && setsid nohup bash lanza_total.sh >> $T/lanza_total.out 2>&1 < /dev/null &
cd /root/polymarket-research && .venv/bin/python -c "from shadow_digest import enviar_telegram as e; e('⚠️ F7 tanda2: lanzador caído, RELANZADO por el vigilante (retoma donde quedó)')"
