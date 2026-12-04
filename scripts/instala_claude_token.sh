#!/bin/bash
# instala_claude_token.sh (4-Dic, pedido por Javi) -- guarda el token de larga duracion de `claude setup-token`
# para que las cadenas desatendidas (`claude -p` en lanza_*.sh, at, setsid) no dependan del login que caduca 9-12 Dic.
# Uso (en una terminal SSH propia, NO pegar el token en el chat):
#   1) claude setup-token            -> abre/da URL, devuelve un token sk-ant-oat...
#   2) bash /root/polymarket-research/scripts/instala_claude_token.sh   (pega el token cuando lo pida; no se muestra)
# Efecto: /root/.config/claude/oauth_token (600) + export CLAUDE_CODE_OAUTH_TOKEN en ~/.profile y ~/.bashrc (antes del corte
# de shells no interactivos), asi lo heredan las sesiones de Claude Code, at y los lanzadores setsid. Fuera de git.
set -eu
F=/root/.config/claude/oauth_token; mkdir -p "$(dirname $F)"; chmod 700 "$(dirname $F)"
read -rsp "Pega el token de 'claude setup-token' y pulsa Enter: " TOK; echo
case "$TOK" in sk-ant-*) ;; *) echo "No parece un token de Claude (sk-ant-...). Nada cambiado." >&2; exit 1;; esac
umask 077; printf '%s\n' "$TOK" > $F; chmod 600 $F
L='[ -r /root/.config/claude/oauth_token ] && export CLAUDE_CODE_OAUTH_TOKEN="$(cat /root/.config/claude/oauth_token)"  # instala_claude_token.sh'
grep -qF 'instala_claude_token.sh' /root/.profile 2>/dev/null || printf '%s\n' "$L" >> /root/.profile
grep -qF 'instala_claude_token.sh' /root/.bashrc 2>/dev/null || { printf '%s\n' "$L" | cat - /root/.bashrc > /root/.bashrc.tmp_tok && mv /root/.bashrc.tmp_tok /root/.bashrc; }
export CLAUDE_CODE_OAUTH_TOKEN="$TOK"
if timeout 120 claude -p "responde solo: OK" 2>&1 | grep -q OK; then echo "Token instalado y verificado (claude -p responde)."; else echo "Token guardado pero la prueba 'claude -p' NO respondio OK: revisar." >&2; exit 2; fi
