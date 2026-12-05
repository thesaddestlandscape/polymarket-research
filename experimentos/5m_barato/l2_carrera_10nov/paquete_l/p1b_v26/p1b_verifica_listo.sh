#!/bin/bash
# p1b_verifica_listo.sh -- funcion `verifica_listo_v26` (se hace `source`): comprueba que LISTO_v26_5dic sigue siendo valido AHORA. La usan la puerta (p1b_v26_5dic_gate.sh) y el wrapper (p1b_programado_v26.sh, JUSTO antes de genera_confirmacion) y crea_listo_v26.sh (P1B_COVERED).
# Requiere: LISTO (ruta), REPO, PQ (ruta de paquete_l relativa a REPO), D (dir b_k_ejecutor con genera_confirmacion_p1b.py), PY. Devuelve 0 si todo cuadra; si no, motivo en $VERIFICA_MOTIVO y devuelve 1.
# Ronda 8: main recibe auto-commits de DATOS cada ~3 min, asi que `commit==HEAD` fallaria siempre. Lo que se verifica es lo COVERED por commit:
#   P1B_COVERED = paquete_l (incluye estos scripts: p1b_v26/) + exp5bis_27nov/latencias_vigentes.py.
#   (a) LISTO con paquete=, codigo_sha=, wrapper_sha16=, config_sha= y commit_paquete= (= ultimo commit que toco lo cubierto cuando se creo LISTO).
#   (b) paquete/codigo_sha/wrapper_sha16/config_sha IGUALES a genera_confirmacion_p1b.esperado() calculado ahora.
#   (c) git: commit_paquete es ANCESTRO de HEAD; `git diff commit_paquete HEAD -- lo cubierto` vacio; y lo cubierto limpio en el arbol (diff vs HEAD y status). rc 1 = distinto/sucio; rc>1 = git FALLO (p. ej. index.lock): ambos abortan.
# Solo para pruebas: P1B_TEST_DIR (definido) + P1B_SKIP_GIT=1 salta (c).
P1B_COVERED_EXTRA="experimentos/5m_barato/exp5bis_27nov/latencias_vigentes.py"
p1b_covered() { echo "$PQ $P1B_COVERED_EXTRA"; }
# Ronda 10-11: se mira SIEMPRE el ULTIMO run P1b (dir $L/p1b_real_* de marca de tiempo mas reciente EN EL NOMBRE). Si su informe_final.json tiene `firmador_roto_en_fase_b=true` (el firmador fallo en fase B, que no pisa el COMPLETE de la A), no se lanza otro hasta revision humana.
# Ronda 13: roto = flag del informe O alerta del ledger (SIEMPRE las dos); informe ilegible o ledger ilegible/ausente => falla cerrado. (Antes, sin informe_final.json: se busca `alerta_firmador_fase_b` en su ledger.jsonl; si el ledger tampoco se puede leer => FALLA CERRADO. informe ilegible => falla cerrado. Sin ningun p1b_real_* => nada que comprobar.
p1b_ultimo_run_firmador_roto() {
  local d f r; d=$(ls -1d $L/p1b_real_*_[0-9]*T[0-9]*Z 2>/dev/null | awk -F_ '{print $NF" "$0}' | sort | tail -1 | cut -d' ' -f2-)      # ronda 12: el ULTIMO = marca de tiempo del NOMBRE (p1b_real_<A|B>_<YYYYMMDDTHHMMSSZ>), no mtime (tocar un run viejo no lo cambia)
  [ -n "$d" ] || return 0
  r=NO                                                                                                                                       # ronda 13: roto = flag del informe O alerta del ledger, SIEMPRE las dos fuentes; cualquier fuente ilegible => falla cerrado
  if [ -f "$d/informe_final.json" ]; then
    r=$(/usr/bin/python3 -I -c 'import json,sys; print("SI" if json.load(open(sys.argv[1])).get("firmador_roto_en_fase_b") is True else "NO")' "$d/informe_final.json" 2>/dev/null) || { VERIFICA_MOTIVO="informe_final.json del ultimo run ilegible ($d): no se puede descartar firmador roto en fase B"; return 1; }
  fi
  [ -r "$d/ledger.jsonl" ] || { VERIFICA_MOTIVO="el ultimo run ($(basename $d)) no tiene ledger.jsonl legible: no se puede descartar firmador roto en fase B (falla cerrado)"; return 1; }
  if grep -q "alerta_firmador_fase_b" "$d/ledger.jsonl" 2>/dev/null; then r=SI; else [ $? -eq 1 ] || { VERIFICA_MOTIVO="ledger.jsonl del ultimo run ilegible (grep fallo): falla cerrado"; return 1; }; fi
  [ "$r" = "NO" ] || { VERIFICA_MOTIVO="el ultimo run P1b ($(basename $d)) tiene firmador_roto_en_fase_b / alerta_firmador_fase_b: revision humana antes de lanzar otro"; return 1; }
  return 0
}
verifica_listo_v26() {
  VERIFICA_MOTIVO=""
  [ -f "$LISTO" ] || { VERIFICA_MOTIVO="falta $(basename $LISTO)"; return 1; }
  local ESP; ESP=$($PY -I -c '
import sys; sys.path.append("'$D'")
import genera_confirmacion_p1b as G
e = G.esperado()
for k in ("paquete", "codigo_sha", "wrapper_sha16", "config_sha"): print(k + "=" + str(e[k]))' 2>/dev/null) || { VERIFICA_MOTIVO="no se pudo calcular esperado() (genera_confirmacion_p1b)"; return 1; }
  local k e v
  for k in paquete codigo_sha wrapper_sha16 config_sha; do
    e=$(echo "$ESP" | grep "^$k=" | cut -d= -f2); v=$(grep -E "^$k=" "$LISTO" | head -1 | cut -d= -f2 | tr -d '[:space:]')
    [ -n "$e" ] || { VERIFICA_MOTIVO="esperado() sin $k"; return 1; }
    [ -n "$v" ] || { VERIFICA_MOTIVO="LISTO sin linea $k="; return 1; }
    [ "$v" = "$e" ] || { VERIFICA_MOTIVO="$k de LISTO ($v) != esperado ahora ($e): el codigo cambio tras el LISTO"; return 1; }
  done
  p1b_ultimo_run_firmador_roto || return 1
  if [ -n "${P1B_TEST_DIR:-}" ] && [ "${P1B_SKIP_GIT:-0}" = 1 ]; then return 0; fi
  local rc out head cm C; C=$(p1b_covered)
  head=$(git -C $REPO rev-parse HEAD 2>/dev/null) || { VERIFICA_MOTIVO="git FALLO (rev-parse HEAD; repo ilegible / index.lock): no se puede verificar el arbol"; return 1; }
  cm=$(grep -E "^commit_paquete=" "$LISTO" | head -1 | cut -d= -f2 | tr -d '[:space:]')
  [ -n "$cm" ] || { VERIFICA_MOTIVO="LISTO sin linea commit_paquete="; return 1; }
  git -C $REPO merge-base --is-ancestor "$cm" HEAD 2>/dev/null; rc=$?
  [ $rc -eq 0 ] || { [ $rc -eq 1 ] && VERIFICA_MOTIVO="commit_paquete de LISTO ($cm) NO es ancestro de HEAD ($head)" || VERIFICA_MOTIVO="git merge-base FALLO (rc=$rc): commit_paquete ($cm) desconocido o git roto"; return 1; }
  git -C $REPO diff --quiet "$cm" HEAD -- $C; rc=$?
  [ $rc -eq 0 ] || { [ $rc -eq 1 ] && VERIFICA_MOTIVO="lo cubierto ($C) CAMBIO en un commit posterior a LISTO ($cm..HEAD)" || VERIFICA_MOTIVO="git diff commit_paquete..HEAD FALLO (rc=$rc, p. ej. index.lock)"; return 1; }
  git -C $REPO diff --quiet HEAD -- $C; rc=$?
  [ $rc -eq 0 ] || { [ $rc -eq 1 ] && VERIFICA_MOTIVO="lo cubierto SUCIO: cambios sin commitear respecto a HEAD" || VERIFICA_MOTIVO="git diff FALLO (rc=$rc, p. ej. index.lock): no se puede verificar el arbol"; return 1; }
  out=$(git -C $REPO status --porcelain -- $C 2>&1); rc=$?
  [ $rc -eq 0 ] || { VERIFICA_MOTIVO="git status FALLO (rc=$rc): no se puede verificar el arbol"; return 1; }
  [ -z "$(echo "$out" | grep -v '__pycache__')" ] || { VERIFICA_MOTIVO="lo cubierto SUCIO: ficheros nuevos/staged sin commitear"; return 1; }
  return 0
}
