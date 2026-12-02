#!/bin/bash
# f7_vigilante_tanda2_v2.sh (engineer 2-Dic noche): igual que f7_vigilante_tanda2.sh pero relanza lanza_total_v2.sh (enmienda 1). Sustituye la entrada de cron del vigilante v1 (lo hace el chief; el v1 relanzaria lanza_total.sh con cupo 5).
T=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/tanda2/TOTAL; F7C=/root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic
[ -f $T/lanza.pid ] || exit 0; [ -f $T/FIN ] && exit 0; [ -f $T/STOP ] && exit 0; [ -f $T/FALLO ] && exit 0
[ "$(date -u +%Y%m%d%H%M)" -ge 202612041000 ] && exit 0
kill -0 $(cat $T/lanza.pid) 2>/dev/null && exit 0; pgrep -f "[f]7_orq_v2.py --cola $T" >/dev/null && exit 0
echo "$(date -u +%FT%TZ) vigilante v2: lanzador caido, relanzo lanza_total_v2" >> $T/vigilante.log
cd $F7C && setsid nohup bash lanza_total_v2.sh >> $T/lanza_total.out 2>&1 < /dev/null &
cd /root/polymarket-research && .venv/bin/python -c "from shadow_digest import enviar_telegram as e; e('F7 tanda2 v2: lanzador caido, RELANZADO por el vigilante v2 (retoma donde quedo)')"
