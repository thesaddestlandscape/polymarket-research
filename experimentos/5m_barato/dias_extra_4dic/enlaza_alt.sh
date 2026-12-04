#!/bin/bash
# enlaza_alt.sh DIA -- arma ms2ref_alt/ (symlinks) con las salidas v3 del dia, con los nombres que espera engine_v5_ms2.L2Day: l2/tok_D.txt, l2/g_D.csv, r5_l2_D.pkl, r5_snap_D.pkl (-> *_v3.pkl).
d=${1:?}; M=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref; O=$M/l2v3; A=$O/ms2ref_alt; mkdir -p $A/l2
ln -sfn $O/tok_$d.txt $A/l2/tok_$d.txt; ln -sfn $O/g_$d.csv $A/l2/g_$d.csv; ln -sfn $M/r5_l2_${d}_v3.pkl $A/r5_l2_$d.pkl; ln -sfn $M/r5_snap_${d}_v3.pkl $A/r5_snap_$d.pkl
