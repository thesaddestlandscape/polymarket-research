#!/bin/bash
# r5b_extrae_v3.sh DIA  (4-Dic, engineer dias extra). FICHERO NUEVO: no edita r5b_extrae.sh (v1, usado por los r5_l2 sellados).
# Arregla el corte: v1 solo miraba libro5_ms/ y libro5_ms_prot/ con glob *.csv.gz|csv.*; los ficheros movidos a keep_libro5_ms_prot_permanente (2.o fichero tras el reinicio de 10:20Z o de 22:20Z) quedaban fuera.
# v3: une las 3 carpetas, dedup por TALLO (sin .csv.gz/.csv.zst), orden = bloque legado (l2/files_DIA.txt, mismos indices f => byte-identico en dias ya completos) + resto por nombre (indices nuevos AL FINAL).
# Salida: ms2ref/l2v3/{d,s,g}_DIA.csv, files_DIA.txt, cob_DIA.tsv (por fichero: n filas, t min/max de eventos d/T) y cobertura_DIA.json (COMPLETE|PARTIAL, huecos y ventanas 5m a excluir). No toca ms2ref/l2/.
# Solo lee. mawk en streaming (RAM ~MB). Lanzar con: ulimit -v 3000000; nice -n 19 ionice -c3 (o dentro de cron_pesado).
set -u
d=${1:?DIA}; H=${H_DIR:-/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref}; V=${V_DIR:-/mnt/HC_Volume_106538179}; AQUI=$(cd "$(dirname "$0")" && pwd)
O=${L2D:-$H/l2v3}; mkdir -p "$O"; cd "$H" || exit 1
[ "${TOK_FIJO:-0}" = 1 ] || python3 -I "$AQUI/r5a_tokens_v3.py" "$d" "$O" || exit 1
LIST=$(mktemp); : > "$LIST"
# 1) bloque legado (mismo orden e indices que v1)
if [ -s "l2/files_$d.txt" ]; then awk '{n=split($2,a,"/"); s=a[n]; sub(/\.csv\..*/,"",s); print s}' "l2/files_$d.txt" >> "$LIST"; fi
# 2) resto: todos los tallos del dia en las 3 carpetas, por nombre, sin repetir
ls $V/libro5_ms/libro5_ms_${d}_*.csv.* $V/libro5_ms_prot/libro5_ms_${d}_*.csv.* $V/keep_libro5_ms_prot_permanente/libro5_ms_${d}_*.csv.* 2>/dev/null \
  | grep -v 'compacta\|\.tmp\|cola_tras' | awk -F/ '{s=$NF; sub(/\.csv\..*/,"",s); print s}' | sort -u > "$LIST.todos"
grep -vxFf "$LIST" "$LIST.todos" >> "$LIST"; awk '!s[$0]++' "$LIST" > "$LIST.u"
: > "$O/d_$d.csv"; : > "$O/s_$d.csv"; : > "$O/g_$d.csv"; : > "$O/files_$d.txt"; : > "$O/cob_$d.tsv"; : > "$O/dec_rc_$d.tsv"; i=0
while read -r stem; do
  f=$(ls $V/libro5_ms/$stem.csv.* $V/libro5_ms_prot/$stem.csv.* $V/keep_libro5_ms_prot_permanente/$stem.csv.* 2>/dev/null | grep -v 'compacta\|\.tmp\|cola_tras' | head -1)
  [ -n "$f" ] || { echo "FALTA fichero para $stem (listado legado)" >&2; exit 3; }
  i=$((i+1)); echo "$i $f" >> "$O/files_$d.txt"
  case $f in *.zst) dec="zstd -dc";; *) dec="zcat";; esac
  $dec "$f" 2>/dev/null | mawk -F, -v fi=$i -v D="$O/d_$d.csv" -v S="$O/s_$d.csv" -v Gf="$O/g_$d.csv" -v C="$O/cob_$d.tsv" -v F="$stem" -v TK="$O/tok_$d.txt" 'BEGIN{while((getline l < TK)>0){split(l,a," ");m[a[1]]=a[2]}}
    NR>1 && ($1=="d"||$1=="T"){ if(tmin==""||$2<tmin)tmin=$2; if($2>tmax)tmax=$2 } NR>1{n++}
    $1=="d" && $4=="B" && ($3 in m){print fi","m[$3]","$2","$NF","$5","$6 >> D; next}
    $1=="B" && ($3 in m){print fi","m[$3]","$2","$NF","$4 >> S; next}
    $1=="G"{print fi","$2","$3","$4 >> Gf}
    END{print fi"\t"F"\t"n"\t"tmin"\t"tmax >> C}'
  ps=("${PIPESTATUS[@]}"); drc=${ps[0]}; [ "${ps[1]}" = 0 ] || { echo "FALLO mawk en $f" >&2; exit 4; }   # un gz/zst de un proceso reiniciado puede acabar sin cierre (rc!=0 del decodificador): se registra, no se aborta; la cobertura (tmax) dice si faltan datos
  printf '%s\t%s\n' "$stem" "$drc" >> "$O/dec_rc_$d.tsv"
done < "$LIST.u"
rm -f "$LIST" "$LIST.todos" "$LIST.u"
python3 -I "$AQUI/cobertura_dia_v3.py" "$d" "$O" || exit 5
echo "FIN $d ficheros=$i d=$(wc -l < "$O/d_$d.csv") s=$(wc -l < "$O/s_$d.csv")"
