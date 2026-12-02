#!/bin/bash
# r5b_extrae_btc.sh DIA -- (engineer 2-Dic noche; F7-BTC PASO 0) extrae de libro5_ms (L2 por WS, EXCHANGE t_ms) las filas d del lado B y los snapshots B de los tokens 5m BTC (l2/tok_DIA.txt de r5a_tokens.py, BTC-only).
# DERIVADO de btc_pipe/r5b_extrae.sh (mismo awk) con 3 diferencias declaradas: (1) busca TAMBIEN en keep_libro5_ms_prot_permanente (16/17/26-N ya no estan en libro5_ms/libro5_ms_prot); (2) DEDUP POR PID (nombre sin extension):
# el original deduplicaba por nombre completo, asi que un .csv.gz y su .csv.zst del mismo pid contaban DOS veces; (3) registra el rc del descompresor por fichero (RC en files_DIA.txt): un gz truncado => rc!=0 => el wrapper bloquea (no se acepta un dia con L2 parcial en silencio).
# Preferencia por pid: .zst antes que .gz (hallazgo 2-Dic 25-N: el .gz del pid 2744946 esta TRUNCADO (zcat rc=1) y su .zst, recomprimido, se lee entero; el pid 322546 solo existe como .zst); a igualdad, directorio keep antes que prot antes que libro5_ms (orden alfabetico de ls). Solo lee las fuentes; escribe en btc_pipe/l2/.
d=$1; BP=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/btc_pipe; cd $BP || exit 3
python3 -I -B r5a_tokens.py $d || exit 1
[ -s l2/tok_$d.txt ] || { echo "tok_$d.txt vacio: sin tokens BTC 5m"; exit 2; }
: > l2/d_$d.csv; : > l2/s_$d.csv; : > l2/g_$d.csv; : > l2/files_$d.txt; i=0; MAL=0
LISTA=$(ls /mnt/HC_Volume_106538179/keep_libro5_ms_prot_permanente/libro5_ms_${d}_*.csv.* /mnt/HC_Volume_106538179/libro5_ms_prot/libro5_ms_${d}_*.csv.* /mnt/HC_Volume_106538179/libro5_ms/libro5_ms_${d}_*.csv.* 2>/dev/null | awk -F/ '{n=$NF; sub(/\.csv\.(gz|zst)$/,"",n); e=($NF ~ /\.zst$/)?0:1; print n"\t"e"\t"NR"\t"$0}' | sort -t$'\t' -k1,1 -k2,2n -k3,3n | awk -F'\t' '!s[$1]++{print $4}')
for f in $LISTA; do
  i=$((i+1))
  case $f in *.zst) dec="zstd -dc";; *) dec="zcat";; esac
  $dec $f 2>/dev/null | mawk -F, -v fi=$i -v D=l2/d_$d.csv -v S=l2/s_$d.csv -v Gf=l2/g_$d.csv 'BEGIN{while((getline l < ("l2/tok_" ENVIRON["DIA"] ".txt"))>0){split(l,a," ");m[a[1]]=a[2]}}
    { t_=$2+0; if (t_ > mx) mx = t_ }
    END{ print mx > ("l2/last_" fi "_" ENVIRON["DIA"] ".txt") }
    $1=="d" && $4=="B" && ($3 in m){print fi","m[$3]","$2","$NF","$5","$6 >> D; next}
    $1=="B" && ($3 in m){print fi","m[$3]","$2","$NF","$4 >> S; next}
    $1=="G"{print fi","$2","$3","$4 >> Gf}'
  rc=${PIPESTATUS[0]}
  if [ "$rc" -ne 0 ] && [ "$rc" -eq 1 ] && [ "${f##*.}" = gz ]; then      # ENMIENDA A (2-Dic): .gz sin trailer al rotar (el escritor murio al final): se acepta SOLO si lo decodificado llega al final de la escritura (ultimo t_ms >= mtime-120 s); cualquier otra descompresion mala => bloqueo
    last=$(cat l2/last_${i}_$d.txt 2>/dev/null || echo 0); mt=$(( $(stat -c %Y $f) * 1000 ))
    if [ "${last:-0}" -ge $((mt - 120000)) ]; then echo "$i $f RC=$rc ACEPTADO_GZ_SIN_TRAILER last_ms=$last mtime_ms=$mt" >> l2/files_$d.txt; continue; fi
    echo "$i $f RC=$rc last_ms=$last mtime_ms=$mt (tramo final perdido > 120 s)" >> l2/files_$d.txt; MAL=$((MAL+1)); continue
  fi
  echo "$i $f RC=$rc" >> l2/files_$d.txt; [ "$rc" -eq 0 ] || MAL=$((MAL+1))
done
echo "FIN $d ficheros=$i descompresion_mal=$MAL d=$(wc -l < l2/d_$d.csv) s=$(wc -l < l2/s_$d.csv)"
[ "$MAL" -eq 0 ] || exit 5
