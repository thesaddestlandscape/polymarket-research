#!/bin/bash
# Escribe LISTO_v26_5dic con paquete, codigo_sha, wrapper_sha16 y config_sha CALCULADOS AHORA (genera_confirmacion_p1b.esperado()), `commit_paquete` (ultimo commit que toco lo cubierto: paquete_l incl. p1b_v26/ + latencias_vigentes.py) y `commit` (HEAD, informativo).
# Ejecutar SOLO tras el commit de v26. Se niega (rc 2) si: el ultimo run P1b tiene `firmador_roto_en_fase_b`; lo cubierto no esta limpio respecto a HEAD (rc 1 de git diff = sucio; rc>1 = git fallo), o esperado()['paquete'] != paquete_l_v26. No lanza nada.
L=/root/polymarket-research-datalogs/paquete_l; HERE=$(cd "$(dirname "$0")" && pwd); REPO=/root/polymarket-research; PQ=experimentos/5m_barato/l2_carrera_10nov/paquete_l
D=/root/polymarket-research-dev-bk/experimentos/5m_barato/b_k_ejecutor; PY=/root/polymarket-research/.venv/bin/python
[ -n "${P1B_TEST_DIR:-}" ] && { D=$P1B_TEST_DIR/D; PY=/usr/bin/python3; L=$P1B_TEST_DIR/L; REPO=${P1B_REPO:-$REPO}; }
OUT=${P1B_LISTO_FILE:-$L/LISTO_v26_5dic}; PAQUETE_ESPERADO=paquete_l_v26
source $HERE/p1b_verifica_listo.sh; C=$(p1b_covered)
p1b_ultimo_run_firmador_roto || { echo "$VERIFICA_MOTIVO" >&2; exit 2; }
git -C $REPO diff --quiet HEAD -- $C; rc=$?
[ $rc -eq 0 ] || { [ $rc -eq 1 ] && echo "lo cubierto ($C) SUCIO respecto a HEAD: commitea antes de crear LISTO" >&2 || echo "git diff FALLO (rc=$rc, p. ej. index.lock): no se puede verificar el arbol" >&2; exit 2; }
S=$(git -C $REPO status --porcelain -- $C 2>&1); rc=$?; [ $rc -eq 0 ] || { echo "git status FALLO (rc=$rc)" >&2; exit 2; }
[ -z "$(echo "$S" | grep -v '__pycache__')" ] || { echo "lo cubierto tiene ficheros nuevos/staged sin commitear" >&2; exit 2; }
ESP=$($PY -I -c '
import sys; sys.path.append("'$D'")
import genera_confirmacion_p1b as G
e = G.esperado()
for k in ("paquete", "codigo_sha", "wrapper_sha16", "config_sha"): print(k + "=" + str(e[k]))') || { echo "no se pudo calcular esperado()" >&2; exit 2; }
[ "$(echo "$ESP" | grep '^paquete=' | cut -d= -f2)" = "$PAQUETE_ESPERADO" ] || { echo "esperado()['paquete'] != $PAQUETE_ESPERADO: no creo LISTO" >&2; exit 2; }
HEAD=$(git -C $REPO rev-parse HEAD) || { echo "git rev-parse fallo" >&2; exit 2; }
CM=$(git -C $REPO log -1 --format=%H -- $C) || { echo "git log fallo" >&2; exit 2; }; [ -n "$CM" ] || { echo "lo cubierto no tiene ningun commit" >&2; exit 2; }
{ echo "# LISTO v26 5-Dic: creado por crea_listo_v26.sh"; echo "creado_utc=$(date -u +%FT%TZ)"; echo "commit=$HEAD"; echo "commit_paquete=$CM"; echo "$ESP"; } > $OUT.tmp && mv $OUT.tmp $OUT && cat $OUT
