#!/bin/bash
# 30-Nov (Javi): a los 10 días reales de B operando (7-Dic → 17-Dic) avisar para revisar/operar la escalera de stakes (q>5).
cd /root/polymarket-research && /usr/bin/python3 -c "from shadow_digest import enviar_telegram as e; e('⏰ B: 10 días reales operando (7→17-Dic). Revisar escalera de stakes (bk_escalera_diaria candidata, e_lo por días, paridad) y cablear q>5 si procede. Pide a Claude: revisar escalera B.')"
