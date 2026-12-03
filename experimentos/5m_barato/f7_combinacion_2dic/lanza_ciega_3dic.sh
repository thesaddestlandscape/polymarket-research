#!/bin/bash
# lanza_ciega_3dic.sh (engineer 3-Dic, cola 7-Dic critica; v2 tras /code-review) -- CONFIRMACION CIEGA ENMIENDA2: P0C8 + BASE + X sobre 29-N/30-N/1-Dic x ETH/SOL/XRP, sin desenlace (precinto).
# NO LANZAR hasta que el chief lo ordene. Reproduccion / uso (por ruta, nunca bash -c con este nombre):
#   F=/root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic; setsid nohup bash $F/lanza_ciega_3dic.sh [CARTERA_JSON] [PLAZO_UTC=2026-12-05T06:00:00Z] >/dev/null 2>&1 < /dev/null &
# Orden: flock exclusivo en $O (otro lanzador => sale sin tocar nada, rc 6) -> manifiesto AL LANZAR (sha de todo el codigo, del sello y de la cartera) -> espera FIN_BC y que el lanza.pid de B/C este MUERTO (hasta PLAZO; si no, BLOCKED)
#   -> preflight (hora >= 4-Dic 12Z, ENMIENDA2, cartera == sha esperado fijado aparte, sellos G-1 y CIEGA, cobertura tape >= 0,995 por moneda-dia) -> cola -> f7_orq_ciega.py (idempotente, reanudable; cada job re-verifica sello + cartera)
#   -> pares por dia SOLO con los 3 jobs HECHA. Dias con moneda invalida: se simulan solo con las validas (F7_COINS) y quedan marcados NO BIT A BIT. Estado final COMPLETE/PARTIAL/FAILED/BLOCKED + run_manifest.json.
set -u
# Overrides de PRUEBA: rechazadas salvo F7_CIEGA_TEST=1 (y entonces quedan registradas en el manifiesto)
TESTV=""; for v in F7_CIEGA_Z F7_FINBC F7_BC_PID F7_CIEGA_OUT F7_PRECINTO_ROOT F7_FREEZE_T F7_F4_ROOT F7_RUNNER F7_CP F7_CP_LOG F7_LOCK F7_ESPERA_S F7_HHMM_FAKE F7_FREC F7_EST_MIN ULIM F7_BC_PGREP; do [ -n "${!v:-}" ] && TESTV="$TESTV $v=${!v}"; done
[ -n "$TESTV" ] && [ "${F7_CIEGA_TEST:-}" != 1 ] && { echo "overrides de prueba sin F7_CIEGA_TEST=1:$TESTV: BLOCKED" >&2; exit 3; }
if [ "${F7_CIEGA_TEST:-}" = 1 ]; then for v in F7_CP F7_CIEGA_Z F7_CIEGA_OUT F7_PRECINTO_ROOT; do [ -n "${!v:-}" ] || { echo "F7_CIEGA_TEST=1 exige $v (aislamiento total: jamas cron_pesado/sello/precinto reales): BLOCKED" >&2; exit 3; }; done; fi
F7C=$(cd "$(dirname "$0")" && pwd); Z=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7
CART=${1:-$Z/CARTERA_FREEZE_4dic.json}; PLAZO=${2:-2026-12-05T06:00:00Z}
PREC=$(realpath -m "${F7_PRECINTO_ROOT:-/root/polymarket-research-datalogs/precinto_29nov}"); O=$(realpath -m "${F7_CIEGA_OUT:-$PREC/f7_ciega}")
FINBC=${F7_FINBC:-$Z/tanda2/TOTAL/FIN_BC}; BCPID=${F7_BC_PID:-$Z/tanda2/TOTAL/lanza.pid}
case "$O" in "$PREC"/*) ;; *) echo "O=$O no cuelga de $PREC: BLOCKED" >&2; exit 3;; esac
mkdir -p $O/estado; exec 9>$O/lanza.lock; flock -n 9 || { echo "otro lanzador de la ciega vivo (flock $O/lanza.lock): salgo sin tocar nada" >&2; exit 6; }
echo $$ > $O/lanza_ciega.pid; LOG=$O/lanza_ciega.log; INICIO=$(date -u +%FT%TZ)
log(){ echo "$(date -u +%FT%TZ) $*" >> $LOG; }
manif(){ F7_M_EST=$1 F7_M_O=$O F7_M_PLAZO=$PLAZO F7_M_CART=$CART F7_M_INI=$INICIO F7_M_TESTV="$TESTV" F7_M_F7C=$F7C python3 -I -B -c "
import os,sys,json,hashlib;sys.path.insert(0,os.environ['F7_M_F7C']);import f7_ciega_sello as S
sh=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest() if os.path.isfile(p) else None
d=dict(job='ciega_enmienda2',estado=os.environ['F7_M_EST'],plazo=os.environ['F7_M_PLAZO'],inicio=os.environ['F7_M_INI'],ts=__import__('time').strftime('%FT%TZ',__import__('time').gmtime()),cartera=os.environ['F7_M_CART'],cartera_sha256=sh(os.environ['F7_M_CART']),sello_ciega_sha256=sh(S.SELLO),codigo=S.hashes(),overrides_prueba=os.environ['F7_M_TESTV'].split())
p=os.environ['F7_M_O']+'/run_manifest.json';json.dump(d,open(p+'.tmp','w'),indent=1);os.replace(p+'.tmp',p)"; }
fin(){ log "FIN $1"; manif $1 || { log "manifiesto final no escrito"; rm -f $O/lanza_ciega.pid; exit 3; }; rm -f $O/lanza_ciega.pid; exit ${2:-0}; }
manif RUNNING || { log "BLOCKED: no se pudo escribir el manifiesto al lanzar"; rm -f $O/lanza_ciega.pid; exit 3; }; log "arranque pid $$ plazo $PLAZO cartera $CART"
export F7_FREEZE_FILE=$CART F7_F4_ROOT=$O F7_PRECINTO_ROOT=$PREC
LIM=$(echo $PLAZO | tr -d '\-:TZ' | cut -c1-12); FRZ=${F7_FREEZE_T:-202612041200}
. "$F7C/f7_bc_vivo.sh"      # bc_vivo: por cmdline (como f7_vigilante_r2) o algun orq de tanda2 vivo
log "espero hora >= $FRZ, FIN_BC ($FINBC), B/C parado ($BCPID) y cartera+sha_esperado validos (de solo lectura)"
while [ ! -f "$FINBC" ] || bc_vivo || [ "$(date -u +%Y%m%d%H%M)" -lt "$FRZ" ] || ! python3 -I -B $F7C/f7_ciega_guardas.py cartera "$CART" >/dev/null 2>&1; do [ "$(date -u +%Y%m%d%H%M)" -ge "$LIM" ] && { log "BLOCKED: FIN_BC ausente, lanzador B/C vivo, hora < FREEZE o cartera no valida al llegar el plazo"; fin BLOCKED 3; }; sleep ${F7_ESPERA_S:-120}; done
log "hora >= FREEZE, FIN_BC presente, B/C parado y cartera valida"
python3 -I -B $F7C/f7_ciega_guardas.py $CART $O/preflight.json >> $LOG 2>&1 || { log "BLOCKED preflight (ver preflight.json)"; fin BLOCKED 3; }
python3 -I -B $F7C/f7_ciega_cola.py $O/preflight.json $O/cola_ciega.txt >> $LOG 2>&1 || fin FAILED 2
python3 -I -B $F7C/f7_orq_ciega.py --cola $O/cola_ciega.txt --estado $O/estado --plazo $PLAZO --runner $F7C/run_f7_dia_ciega.sh --job-id ciega_enmienda2 >> $LOG 2>&1; RC=$?; log "orq rc=$RC"
NDIAS=0; NOK=0
for D in $(python3 -I -c "import json;print(' '.join(json.load(open('$O/preflight.json'))['dias_simulables']))"); do
  NDIAS=$((NDIAS+1))
  if python3 -I -B $F7C/f7_ciega_pares.py $D $O/preflight.json $O/motor $O/pares_$D.pkl $O/cola_ciega.txt $O/estado/hechas.txt $CART CIEGA_P0C8 CIEGA_BASE CIEGA_X >> $LOG 2>&1; then NOK=$((NOK+1)); else log "pares $D no generados (dia incompleto, sin HECHA o corrida no vigente)"; fi
done
read EST RCF < <(python3 -I -B $F7C/f7_ciega_guardas.py estado $RC $NOK $NDIAS); EST=${EST:-FAILED}; RCF=${RCF:-2}; log "pares $NOK/$NDIAS; estado $EST"
fin $EST $RCF
