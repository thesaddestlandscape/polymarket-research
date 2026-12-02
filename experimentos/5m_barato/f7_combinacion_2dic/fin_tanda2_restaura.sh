#!/bin/bash
# 2-Dic chief (OK Javi): al terminar F7 tanda2 COMPLETA (TOTAL/FIN o TOTAL/FALLO, o vencido el plazo 4-Dic 10:00Z) -> cierra la franja de noche (borra NOCHE_ABIERTA),
# reactiva los 2 crons de nulo_inc (09:20 y 22:35), quita vigilante y latido, y avisa por Telegram con el ultimo latido.
Z=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/tanda2; T=$Z/TOTAL
until [ -f $T/FIN ] || [ -f $T/FALLO ] || [ "$(date -u +%Y%m%d%H%M)" -ge 202612041000 ]; do sleep 300; done
rm -f $Z/NOCHE_ABIERTA
crontab -l | sed -e 's|^#PAUSA_F7_0920_2dic ||' -e 's|^#PAUSA_F7_2dic ||' | grep -v "f7_vigilante_tanda2.sh\|f7_latido_tanda2.py" | crontab -
/root/polymarket-research/.venv/bin/python /root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic/f7_latido_tanda2.py >> /root/polymarket-research/logs/f7_latido_tanda2.log 2>&1
cd /root/polymarket-research && .venv/bin/python -c "from shadow_digest import enviar_telegram as e; e('🏁 F7 tanda2: cierre automático — franja de noche cerrada, nulo_inc 09:20/22:35 reactivados, vigilante y latido retirados')"
echo "$(date -u +%FT%TZ) fin_tanda2_restaura hecho" >> $T/lanza_total.log
