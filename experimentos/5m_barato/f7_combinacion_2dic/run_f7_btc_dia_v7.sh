#!/bin/bash
# [G-1 v7, 3-Dic: copia de run_f7_btc_dia.sh con runner/frec BTC v7 y run_f7_dia_v3.sh; el original NO se toca] run_f7_btc_dia.sh CELDA DIA W [ENV=VAL ...] -- (engineer 2-Dic noche; F7-BTC) UN dia-simulacion BTC. Envoltorio de run_f7_dia_v3.sh (NO se edita) con runner/frec BTC generados y raiz de salidas propia (f4/f7btc). rc de run_f7_dia_v2: 0 hecho | 75 no gasta intento | 1 fallo | 4 fuera de DEV/EVAL.
# Fail-closed ANTES de encolar: (a) artefactos aguas arriba BTC del dia (f7_btc_prereq.py) y (b) el dia debe ser VALIDO_DEV segun datos_verificacion.json. rc 4 (no gasta intento ni reintenta): hay que resolver la causa, no esperar.
set -u
F7C=$(cd "$(dirname "$0")" && pwd); R=${F7_BTC_ROOT:-/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7btc}
C=${1:?celda}; D=${2:?dia}
F7_BTC_ACEPTA_AMBAR_CELDA=0; for a in "$@"; do [ "$a" = "F7_BTC_ACEPTA_AMBAR=1" ] && F7_BTC_ACEPTA_AMBAR_CELDA=1; done     # ENMIENDA A S2: SOLO la celda de sensibilidad de 28-N (AMBAR_VOLUMEN) la declara en su linea de cola
mkdir -p $R
python3 -I -B $F7C/f7_btc_prereq.py --dias $D --out $R/prereq_$D.json > $R/prereq_$D.out 2>&1 || { echo "$(date -u +%FT%TZ) BLOCKED_PREREQ $C $D: faltan artefactos aguas arriba BTC (ver $R/prereq_$D.json)"; exit 4; }
python3 -I -B -c "
import json,sys
d=json.load(open('$R/datos_verificacion.json')); v=d['dias'].get('$D',{}).get('veredicto')
sys.exit(0 if (v=='VALIDO_DEV' or (v=='AMBAR_VOLUMEN' and '${F7_BTC_ACEPTA_AMBAR_CELDA:-0}'=='1')) else 1)" || { echo "$(date -u +%FT%TZ) BLOCKED_DATOS $C $D: el dia no es VALIDO_DEV en datos_verificacion.json"; exit 4; }
export F7_RUNNER=$F7C/f7_runner_v7_btc.py F7_FREC=$F7C/f7_frec_k6r_v7_btc.py F7_F4_ROOT=$R
exec bash $F7C/run_f7_dia_v3.sh "$@"
