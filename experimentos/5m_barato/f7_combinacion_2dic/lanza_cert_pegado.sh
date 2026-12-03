#!/bin/bash
# lanza_cert_pegado.sh (engineer 3-Dic, cola 5.7; v2 con hook cableado) -- certificacion pegado-por-ventana == sim exacta conmutada. NO LANZAR hasta que el chief lo ordene (la cola F7 B/C tiene prioridad absoluta) y exista SELLO_PW_3dic.json (tras /code-review).
# Uso (por ruta): setsid nohup bash $F/lanza_cert_pegado.sh DIA REGLA [PLAZO_UTC=2026-12-05T00:00:00Z] >/dev/null 2>&1 < /dev/null &    DIA = uno de los 6 de F7 (run_f7_dia_v3.sh rechaza otros con rc 4); REGLA = R-T1 | R-T3.
# Brazos (esquema bk_f7_config, por moneda JUNTA como el ejecutor): X = BASE del ejecutor (b_k_f7_config_BASE.json); F = BASE con K6R, Calma off, sin G250 (variante distinta en k_sem/calma/PCP; misma banda y K_DEEP: exigido por PMUnion). Se simulan 3 dia-sims (X sola, F sola, conmutada) via run_f7_dia_v3.sh + cron_pesado.
# Nota: P0C8 NO es expresable en bk_f7_config (PCP es global en el ejecutor): se certifica el MECANISMO con X/F expresables; el pegado de P0C8/BASE ya simulados sigue valido si certifica.
# Pasos: espera FIN_BC -> SELLO_PW verifica (BLOCKED si no) -> etiquetas -> 3 sims -> f7_cert_pegado.py. Idempotente (cert COMPLETE => sale; run_f7_dia_v3 reutiliza dia-sims hechas).
set -u
# Overrides de PRUEBA: rechazados salvo F7_CERT_TEST=1; con el flag es OBLIGATORIO fijar F7_CP, F7_F4_ROOT, F7_PW_Z, F7_CERT_OUT y F7_CIEGA_OUT (un test jamas puede llegar al cron_pesado, al motor ni al sello reales)
TESTV=""; for v in F7_CERT_OUT F7_FINBC F7_BC_PID F7_CIEGA_OUT F7_BC_PGREP F7_CP F7_F4_ROOT F7_PW_Z F7_LOCK F7_RUNNER F7_FREC F7_EST_MIN ULIM F7_HHMM_FAKE F7_CP_LOG; do [ -n "${!v:-}" ] && TESTV="$TESTV $v"; done
[ -n "$TESTV" ] && [ "${F7_CERT_TEST:-}" != 1 ] && { echo "overrides de prueba sin F7_CERT_TEST=1:$TESTV: BLOCKED" >&2; exit 3; }
if [ "${F7_CERT_TEST:-}" = 1 ]; then for v in F7_CP F7_F4_ROOT F7_PW_Z F7_CERT_OUT F7_CIEGA_OUT; do [ -n "${!v:-}" ] || { echo "F7_CERT_TEST=1 exige $v (aislamiento total): BLOCKED" >&2; exit 3; }; done; fi
F7C=$(cd "$(dirname "$0")" && pwd); DIA=$1; REGLA=$2; PLAZO=${3:-2026-12-05T00:00:00Z}
Z=/mnt/HC_Volume_106538179/datalogs_auto/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7; F4=${F7_F4_ROOT:-/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4}; export F7_F4_ROOT=$F4
BASEJ=/root/polymarket-research-dev-bk-f4/experimentos/5m_barato/b_k_ejecutor/b_k_f7_config_BASE.json
OUT=${F7_CERT_OUT:-$Z/a_r1ws_3dic/cert_pegado_3dic}; FINBC=${F7_FINBC:-$Z/tanda2/TOTAL/FIN_BC}; mkdir -p $OUT; TAG=${REGLA}_${DIA}; LOG=$OUT/lanza_$TAG.log; echo $$ > $OUT/lanza_$TAG.pid
log(){ echo "$(date -u +%FT%TZ) $*" >> $LOG; }
fin(){ log "FIN $1"; python3 -I -c "import json;json.dump(dict(job='cert_pegado',tag='$TAG',estado='$1',dia='$DIA',regla='$REGLA',fin='$(date -u +%FT%TZ)'),open('$OUT/run_manifest_$TAG.json','w'),indent=1)"; rm -f $OUT/lanza_$TAG.pid; exit ${2:-0}; }
[ -s $OUT/cert_$TAG.json ] && grep -q '"estado": "COMPLETE"' $OUT/cert_$TAG.json && { log "ya COMPLETE: no se re-simula"; rm -f $OUT/lanza_$TAG.pid; exit 0; }
case "$REGLA" in R-T1|R-T3) ;; *) log "regla invalida"; fin FAILED 2;; esac
case "$DIA" in 2026-11-16|2026-11-17|2026-11-25|2026-11-26|2026-11-27|2026-11-28) ;; *) log "dia $DIA no admitido (rc 4)"; fin BLOCKED 4;; esac
BCPID=${F7_BC_PID:-$Z/tanda2/TOTAL/lanza.pid}; CO=${F7_CIEGA_OUT:-/root/polymarket-research-datalogs/precinto_29nov/f7_ciega}; . "$F7C/f7_bc_vivo.sh"
# la ciega tiene prioridad: no arranca mientras corra (flock de su lanzador, abierto SOLO LECTURA: no crea nada en el precinto)
ciega_viva(){ [ -e "$CO/lanza.lock" ] && ! { flock -n 8 || false; } 8<"$CO/lanza.lock"; }
log "espero FIN_BC, B/C parado y ciega no corriendo"; while [ ! -f $FINBC ] || bc_vivo || ciega_viva; do [ "$(date -u +%Y%m%d%H%M)" -ge "$(echo $PLAZO | tr -d '\-:TZ' | cut -c1-12)" ] && { log "plazo vencido sin FIN_BC / con B/C o la ciega vivos"; fin PARTIAL 5; }; sleep 120; done
python3 -I -B $F7C/f7_pw_sello.py verifica >> $LOG 2>&1 || { log "BLOCKED: SELLO_PW ausente o roto (lo sella el chief tras /code-review)"; fin BLOCKED 3; }
python3 -I -B $F7C/f7_pw_labels.py $DIA $REGLA $OUT/labels_$TAG.json >> $LOG 2>&1 || fin FAILED 1
python3 -I -c "
import json;d=json.load(open('$BASEJ')); d.setdefault('variante',{}).update(k_sem='K6R',calma='off'); d.setdefault('pcp',{}).update(g250=False,hold_ms=0); json.dump(d,open('$OUT/F_cfg.json','w'),indent=1)" || fin FAILED 1
C8="F7_MAX_VIVAS=8 F7_SLUG_CAP=1 F7_BANDA_EJEC=1 F4_MODE=pcp F4_UP=vigente_sup"
bash $F7C/run_f7_dia_v3.sh CERT_X $DIA 0 F7_CFG_POR_MONEDA=$BASEJ $C8 >> $LOG 2>&1; RX=$?
bash $F7C/run_f7_dia_v3.sh CERT_F $DIA 0 F7_CFG_POR_MONEDA=$OUT/F_cfg.json $C8 >> $LOG 2>&1; RF=$?
F7_RUNNER=$F7C/f7_runner_v7_pw.py F7_FREC=$F7C/f7_frec_k6r_v7_pw.py bash $F7C/run_f7_dia_v3.sh CERT_PW_$TAG $DIA 0 F7_PW_X_CFG=$BASEJ F7_PW_F_CFG=$OUT/F_cfg.json F7_PW_LABELS=$OUT/labels_$TAG.json $C8 >> $LOG 2>&1; RP=$?
log "sims rc X=$RX F=$RF PW=$RP"; [ $RX = 0 ] && [ $RF = 0 ] && [ $RP = 0 ] || fin FAILED 1
ORD(){ ls $F4/motor/$1/*_inf/ordenes_*_base_$DIA.pkl 2>/dev/null | head -1; }
python3 -I -B $F7C/f7_cert_pegado.py --x "$(ORD CERT_X)" --f "$(ORD CERT_F)" --exacta "$(ORD CERT_PW_$TAG)" --labels $OUT/labels_$TAG.json --out $OUT/cert_$TAG.json >> $LOG 2>&1; RC=$?
[ $RC = 0 ] && fin COMPLETE 0 || fin COMPLETE_NO_CERTIFICA $RC
