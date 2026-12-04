#!/bin/bash
# retencion_libro5_b40.sh (4-Dic): cadena diaria fail-closed de libro5_b40 (N=7 d, decidido por la autoridad de datos).
# 1) verifica bit a bit (v2) los dias que ya tocaria borrar y no tienen verificacion IGUAL vigente; 2) suelta de red_seguridad
# los IGUAL (soltar_b40_bajos_red.py); 3) borra solo IGUAL + soltados + no protegidos (retencion_libro5_b40.py, manifiesto
# sha256). NO va por cron_pesado (RSS ~30 MB: es IO/CPU, nice 19 + ionice -c3; ~7,5 min/dia grande) para no retener la cola
# pesada horas: lock propio y como mucho MAX_VERIF dias por pasada (primero los mas grandes; regimen normal = 1 dia/noche).
# Un fallo deja sin borrar lo no verificado/no soltado; rc!=0 y Telegram si falla cualquier paso.
set -u -o pipefail; R=/root/polymarket-research; FALLOS=""; MAX_VERIF=${MAX_VERIF:-8}
exec 7>/tmp/retencion_libro5_b40.lock; flock -n 7 || { echo "$(date -u +%FT%TZ) ya corre otra pasada"; exit 0; }
echo "$(date -u +%FT%TZ) INICIO libre=$(df -BG --output=avail /mnt/HC_Volume_106538179 | tail -1)"
P=$(python3 -I $R/scripts/retencion_libro5_b40.py --pendientes) || FALLOS="$FALLOS pendientes"
P=$(printf '%s\n' "$P" | sed '/^$/d' | head -n "$MAX_VERIF")
if [ -n "$P" ]; then
  echo "verificar: $(echo $P | tr '\n' ' ')"
  ( ulimit -v 3000000; nice -n 19 ionice -c3 python3 -I $R/scripts/verifica_b40_bajos_contenido.py $P ) || FALLOS="$FALLOS verificacion"
fi
python3 -I $R/scripts/soltar_b40_bajos_red.py --real | tail -1 || FALLOS="$FALLOS soltar"
python3 -I $R/scripts/retencion_libro5_b40.py --real | tail -1 || FALLOS="$FALLOS retencion"
echo "$(date -u +%FT%TZ) FIN libre=$(df -BG --output=avail /mnt/HC_Volume_106538179 | tail -1) fallos=[${FALLOS# }]"
if [ -n "$FALLOS" ]; then
  python3 -I -c "import sys; sys.path.insert(0,'$R'); from shadow_digest import enviar_telegram as e; e(sys.argv[1], bot='cripto')" \
    "🧱 retencion_libro5_b40 FALLO en:$FALLOS (ver logs/retencion_libro5_b40.log; nada no verificado se borra)" || true
  exit 1
fi
