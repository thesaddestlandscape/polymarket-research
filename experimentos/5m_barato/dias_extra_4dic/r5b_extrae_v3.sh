#!/bin/bash
# r5b_extrae_v3.sh DIA  (4-Dic, engineer dias extra). FICHERO NUEVO: no edita r5b_extrae.sh (v1, usado por los r5_l2 sellados).
# Arregla el corte: v1 solo miraba libro5_ms/ y libro5_ms_prot/ con glob *.csv.gz|csv.*; los ficheros movidos a keep_libro5_ms_prot_permanente (2.o fichero tras el reinicio de 10:20Z o de 22:20Z) quedaban fuera.
# v3: une las 3 carpetas, dedup por TALLO (sin .csv.gz/.csv.zst), orden = bloque legado (l2/files_DIA.txt, mismos indices f => byte-identico en dias ya completos) + resto por nombre (indices nuevos AL FINAL).
# Salida: ms2ref/l2v3/{d,s,g}_DIA.csv, files_DIA.txt, cob_DIA.tsv (por fichero: n filas, t min/max de eventos d/T) y cobertura_DIA.json (COMPLETE|PARTIAL, huecos y ventanas 5m a excluir). No toca ms2ref/l2/.
# Solo lee. mawk en streaming (RAM ~MB). Lanzar con: ulimit -v 3000000; nice -n 19 ionice -c3 (o dentro de cron_pesado).
set -u
d=${1:?DIA}; H=${H_DIR:-/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref}; V=${V_DIR:-/mnt/HC_Volume_106538179}; AQUI=$(cd "$(dirname "$0")" && pwd)
O=${L2D:-$H/l2v3}; SA=${SA_MS2:-/root/polymarket-research-datalogs/sa_ms2}; export MAX_HUECO_S=${MAX_HUECO_S:-120}   # umbral de hueco: UN solo sitio (mawk y cobertura_dia_v3.py lo leen de aqui; el json lo refleja en umbrales)
mkdir -p "$O"; cd "$H" || exit 1
if [ "${COB_SOLO:-0}" = 1 ]; then TOK_FIJO=1; [ -s "$O/tok_$d.txt" ] || { echo "COB_SOLO: falta $O/tok_$d.txt (no se regenera en re-medicion de cobertura)" >&2; exit 7; }; fi   # COB_SOLO=1 (mecanismo 3): SOLO escribe salidas de cobertura (cob_/cobc_/gaps_/cobertura_*.json y tokcoin_ si falta); nada de d/s/g, tok_, files_ ni dec_rc_ existentes
# ronda 15: en modo normal la cobertura previa se APARTA (no se borra) lo PRIMERO (antes de r5a_tokens, de tokcoin y de truncar d_/s_/g_): si la extraccion muere en cualquier punto no queda una cobertura vieja que la haga pasar por buena.
[ "${COB_SOLO:-0}" = 1 ] || { [ -e "$O/cobertura_$d.json" ] && mv -f "$O/cobertura_$d.json" "$O/cobertura_$d.json.obsoleto_$(date -u +%Y%m%dT%H%M%S)_$$"; }
[ "${TOK_FIJO:-0}" = 1 ] || python3 -I "$AQUI/r5a_tokens_v3.py" "$d" "$O" || exit 1
LIST=$(mktemp); trap 'rm -f "$LIST" "$LIST.todos" "$LIST.u"' EXIT; : > "$LIST"
# 1) bloque legado (mismo orden e indices que v1)
if [ -s "l2/files_$d.txt" ]; then awk '{n=split($2,a,"/"); s=a[n]; sub(/\.csv\..*/,"",s); print s}' "l2/files_$d.txt" >> "$LIST"; fi
# 2) resto: todos los tallos del dia en las 3 carpetas, por nombre, sin repetir
ls $V/libro5_ms/libro5_ms_${d}_*.csv.* $V/libro5_ms_prot/libro5_ms_${d}_*.csv.* $V/keep_libro5_ms_prot_permanente/libro5_ms_${d}_*.csv.* 2>/dev/null \
  | grep -v 'compacta\|\.tmp\|cola_tras' | awk -F/ '{s=$NF; sub(/\.csv\..*/,"",s); print s}' | sort -u > "$LIST.todos"
grep -vxFf "$LIST" "$LIST.todos" >> "$LIST"; awk '!s[$0]++' "$LIST" > "$LIST.u"
DD="$O/d_$d.csv"; SS="$O/s_$d.csv"; GG="$O/g_$d.csv"; [ "${COB_SOLO:-0}" = 1 ] && { DD=/dev/null; SS=/dev/null; GG=/dev/null; }   # COB_SOLO=1 (re-medicion de cobertura): no escribe d/s/g
G_MS=${MAX_HUECO_S}000; TC="$O/tokcoin_$d.txt"
{ [ "${COB_SOLO:-0}" = 1 ] && [ -s "$TC" ]; } || python3 -I -c "import sys, os; sys.path.insert(0, '$AQUI'); import suelo_por_ventana_dia as S; S.tokmap(sys.argv[1], sys.argv[3], sys.argv[2] + '.tmp'); os.replace(sys.argv[2] + '.tmp', sys.argv[2])" "$d" "$TC" "$SA" || exit 6   # token->moneda (mismo mapa que el suelo) para la cobertura por moneda
FL="$O/files_$d.txt"; DR="$O/dec_rc_$d.tsv"
if [ "${COB_SOLO:-0}" = 1 ]; then   # lista de ficheros resuelta ANTES de escribir nada; debe ser la de files_DIA.txt existente (de $O y, si $O no es l2v3, tambien la sellada de l2v3), comparando indice+tallo (la extension gz/zst puede cambiar por la retencion)
  PRE=$(mktemp); FL=$(mktemp "$O/.files_cobsolo.XXXXXX"); DR=$(mktemp "$O/.decrc_cobsolo.XXXXXX"); trap 'rm -f "$LIST" "$LIST.todos" "$LIST.u" "$PRE" "$FL" "$DR"' EXIT; n=0
  while read -r stem; do f=$(ls $V/libro5_ms/$stem.csv.* $V/libro5_ms_prot/$stem.csv.* $V/keep_libro5_ms_prot_permanente/$stem.csv.* 2>/dev/null | grep -v 'compacta\|\.tmp\|cola_tras' | head -1)
    [ -n "$f" ] || { echo "FALTA fichero para $stem (listado legado)" >&2; exit 3; }; n=$((n+1)); echo "$n $f" >> "$PRE"; done < "$LIST.u"
  norm(){ awk '{n=split($2,a,"/"); s=a[n]; sub(/\.csv\..*/,"",s); print $1, s}' "$1"; }
  for REF in "$O/files_$d.txt" "$H/l2v3/files_$d.txt"; do
    [ -s "$REF" ] || continue
    cmp -s <(norm "$PRE") <(norm "$REF") || { echo "COB_SOLO: la lista de ficheros de $d difiere de $REF (no se sobrescribe nada). Nuevos/faltantes (< ahora, > existente):" >&2; diff <(norm "$PRE") <(norm "$REF") | head -10 >&2; exit 8; }
  done
fi
W="$O"   # directorio donde se escriben cob_/cobc_/gaps_ y se calcula cobertura_DIA.json. COB_SOLO (ronda 12): un TEMPORAL; solo si cobertura_dia_v3.py acaba bien se MUEVEN a $O (si falla, $O queda como estaba: ni cob_/gaps_ a medias ni cobertura vieja mezclada con tsv nuevos)
if [ "${COB_SOLO:-0}" = 1 ]; then W=$(mktemp -d "$O/.cobsolo_w.XXXXXX"); trap 'rm -f "$LIST" "$LIST.todos" "$LIST.u" "$PRE" "$FL" "$DR"; rm -rf "$W"' EXIT; cp "$TC" "$W/tokcoin_$d.txt"; fi
: > "$DD"; : > "$SS"; : > "$GG"; : > "$FL"; : > "$W/cob_$d.tsv"; : > "$W/cobc_$d.tsv"; : > "$W/gaps_$d.tsv"; : > "$DR"; i=0
while read -r stem; do
  f=$(ls $V/libro5_ms/$stem.csv.* $V/libro5_ms_prot/$stem.csv.* $V/keep_libro5_ms_prot_permanente/$stem.csv.* 2>/dev/null | grep -v 'compacta\|\.tmp\|cola_tras' | head -1)
  [ -n "$f" ] || { echo "FALTA fichero para $stem (listado legado)" >&2; exit 3; }
  i=$((i+1)); echo "$i $f" >> "$FL"
  case $f in *.zst) dec="zstd -dc";; *) dec="zcat";; esac
  $dec "$f" 2>/dev/null | mawk -F, -v fi=$i -v D="$DD" -v S="$SS" -v Gf="$GG" -v C="$W/cob_$d.tsv" -v CC="$W/cobc_$d.tsv" -v GP="$W/gaps_$d.tsv" -v G="$G_MS" -v TC="$TC" -v F="$stem" -v TK="$O/tok_$d.txt" 'BEGIN{while((getline l < TK)>0){split(l,a," ");m[a[1]]=a[2]} while((getline l < TC)>0){split(l,b," ");cn[b[1]]=b[2]}}
    NR>1 && ($1=="d"||$1=="T"){ if(mx!="" && $2-mx>G) print fi"\tALL\t"mx"\t"$2 >> GP; if(mx==""||$2>mx)mx=$2
      if($3 in cn){ c=cn[$3]; if(cmx[c]!="" && $2-cmx[c]>G) print fi"\t"c"\t"cmx[c]"\t"$2 >> GP; if(cmx[c]==""||$2>cmx[c])cmx[c]=$2; if(cmn[c]==""||$2<cmn[c])cmn[c]=$2; cnn[c]++}
      if(tmin==""||$2<tmin)tmin=$2; if($2>tmax)tmax=$2 } NR>1{n++}
    $1=="d" && $4=="B" && ($3 in m){print fi","m[$3]","$2","$NF","$5","$6 >> D; next}
    $1=="B" && ($3 in m){print fi","m[$3]","$2","$NF","$4 >> S; next}
    $1=="G"{print fi","$2","$3","$4 >> Gf}
    END{print fi"\t"F"\t"n"\t"tmin"\t"tmax >> C; for(c in cnn) print fi"\t"c"\t"cnn[c]"\t"cmn[c]"\t"cmx[c] >> CC}'
  ps=("${PIPESTATUS[@]}"); drc=${ps[0]}; [ "${ps[1]}" = 0 ] || { echo "FALLO mawk en $f" >&2; exit 4; }   # un gz/zst de un proceso reiniciado puede acabar sin cierre (rc!=0 del decodificador): se registra, no se aborta; la cobertura (tmax) dice si faltan datos
  printf '%s\t%s\n' "$stem" "$drc" >> "$DR"
done < "$LIST.u"
python3 -I "$AQUI/cobertura_dia_v3.py" "$d" "$W" || exit 5
if [ "$W" != "$O" ]; then for k in "cob_$d.tsv" "cobc_$d.tsv" "gaps_$d.tsv" "cobertura_$d.json"; do mv -f "$W/$k" "$O/$k" || exit 5; done; fi   # COB_SOLO: cobertura_dia_v3.py termino bien -> recien ahora se publican (cobertura_*.json el ultimo)
if [ "${COB_SOLO:-0}" = 1 ]; then for k in "files_$d.txt:$FL" "dec_rc_$d.tsv:$DR"; do [ -e "$O/${k%%:*}" ] || cp "${k#*:}" "$O/${k%%:*}"; done; fi   # solo crea el baseline si no existia; nunca sobrescribe
echo "FIN $d ficheros=$i d=$([ -f "$O/d_$d.csv" ] && wc -l < "$O/d_$d.csv" || echo -) s=$([ -f "$O/s_$d.csv" ] && wc -l < "$O/s_$d.csv" || echo -)"
