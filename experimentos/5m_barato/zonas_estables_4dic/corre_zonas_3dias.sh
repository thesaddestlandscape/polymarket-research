#!/bin/bash
# corrida unica ZONAS ESTABLES sobre la tabla sellada de COMBOS_EXHAUSTIVOS (16, 17, 25-N; XRP 17 y 25-N). Alpha-miner 4-Dic. Ligera (<1 GB), 1 hilo.
ulimit -v 3000000; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
cd /root/polymarket-research/experimentos/5m_barato/zonas_estables_4dic
nice -n 19 ionice -c3 /usr/bin/python3 -I -B am_zonas_estables_4dic.py zonas --monedas ${1:-eth,sol,xrp} --out /root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/c_amplio_3dic/alpha_miner_paso2_4dic/zonas_estables_3dias_${1:-todas}.json --nb 2000 --placebo 10
echo "rc=$?" 
