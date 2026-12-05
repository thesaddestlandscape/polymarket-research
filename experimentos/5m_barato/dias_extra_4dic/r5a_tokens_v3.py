#!/usr/bin/env python3
"""r5a_tokens_v3.py DIA OUTDIR -- igual que r5a_tokens.py pero escribe en OUTDIR (v3 no toca ms2ref/l2/). Mapa token->k de tokens 5m ETH/SOL/XRP de sa_ms2."""
import sys, os, numpy as np, pandas as pd
d, out = sys.argv[1], sys.argv[2]; z = np.load(f'/root/polymarket-research-datalogs/sa_ms2/ms2_{d}.npz', allow_pickle=True)
tm = pd.DataFrame(z['tmap'], columns=['act', 'marco', 'mid', 'fin', 'lado']); toks = [str(t) for t in z['tokens']]
with open(f'{out}/tok_{d}.txt.tmp{os.getpid()}', 'w') as f:   # ronda 15: escritura atomica (tmp + replace)
    for k in np.where((tm.marco == '5min') & tm.act.isin(['ETH', 'SOL', 'XRP']))[0]: f.write(f'{toks[k]} {k}\n')
os.replace(f'{out}/tok_{d}.txt.tmp{os.getpid()}', f'{out}/tok_{d}.txt')
