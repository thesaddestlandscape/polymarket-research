#!/bin/bash
# r5b_extrae.sh DIA -- extrae de libro5_ms (L2 por WS, EXCHANGE t_ms) las filas d del lado B y los snapshots B de los tokens 5m ETH/SOL/XRP. Solo lee las fuentes; escribe en ms2ref/l2/.
d=$1; cd /root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref
python3 r5a_tokens.py $d || exit 1
: > l2/d_$d.csv; : > l2/s_$d.csv; : > l2/g_$d.csv; : > l2/files_$d.txt; i=0
for f in $(ls /mnt/HC_Volume_106538179/libro5_ms/libro5_ms_${d}_*.csv.gz /mnt/HC_Volume_106538179/libro5_ms_prot/libro5_ms_${d}_*.csv.* 2>/dev/null | awk -F/ '!s[$NF]++'); do
  i=$((i+1)); echo "$i $f" >> l2/files_$d.txt
  case $f in *.zst) dec="zstd -dc";; *) dec="zcat";; esac
  $dec $f 2>/dev/null | mawk -F, -v fi=$i -v D=l2/d_$d.csv -v S=l2/s_$d.csv -v Gf=l2/g_$d.csv 'BEGIN{while((getline l < ("l2/tok_" ENVIRON["DIA"] ".txt"))>0){split(l,a," ");m[a[1]]=a[2]}}
    $1=="d" && $4=="B" && ($3 in m){print fi","m[$3]","$2","$NF","$5","$6 >> D; next}
    $1=="B" && ($3 in m){print fi","m[$3]","$2","$NF","$4 >> S; next}
    $1=="G"{print fi","$2","$3","$4 >> Gf}'
done
echo "FIN $d $(wc -l < l2/d_$d.csv) $(wc -l < l2/s_$d.csv)"
