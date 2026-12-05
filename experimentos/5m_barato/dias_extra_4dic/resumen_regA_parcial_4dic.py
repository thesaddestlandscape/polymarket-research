#!/usr/bin/env python3
"""resumen_regA_parcial_4dic.py [DIR=l2v3] -- resumen PARCIAL tras cada dia del build regimen A: lee regA_contrafactual_fee001_DIA.csv (uno por dia hecho) y agrega por (celda, moneda) en los dias hechos: n unidades, coste (q*L), pnl real A, pnl contrafactual fee 0,01, EV ponderado por EUR (sum pnl / sum coste) en cada fee, y n dias. Regimen A real y contrafactual en columnas SEPARADAS (etiqueta CONTRAFACTUAL...). In-sample (DEV): ordenar, no EUR. Escribe regA_parcial_resumen.csv/.md atomico."""
import sys, glob, os, pandas as pd
D = sys.argv[1] if len(sys.argv) > 1 else '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/l2v3'
fs = sorted(glob.glob(D + '/regA_contrafactual_fee001_*.csv'))
if not fs: sys.exit('sin dias hechos')
df = pd.concat([pd.read_csv(f) for f in fs]); dias = sorted(df.dia.unique())
g = df.groupby(['celda', 'coin']).agg(n_unidades=('n_unidades', 'sum'), coste=('coste', 'sum'), pnl_real_A=('pnl_real_A', 'sum'), pnl_cf_fee001=('pnl_cf_fee001', 'sum'), n_dias=('dia', 'nunique')).reset_index()
g['ev_eur_A'] = g.pnl_real_A.where(g.coste > 0) / g.coste.where(g.coste > 0); g['ev_eur_cf_fee001'] = g.pnl_cf_fee001.where(g.coste > 0) / g.coste.where(g.coste > 0)   # coste == 0 -> NaN (missing != 0)
g.to_csv(D + '/regA_parcial_resumen.csv.tmp', index=False); os.replace(D + '/regA_parcial_resumen.csv.tmp', D + '/regA_parcial_resumen.csv')
L = ['# Regimen A 05-15-N: resumen PARCIAL (DEV in-sample: ordenar, no EUR; A real y CONTRAFACTUAL fee 0,01 en columnas separadas)', '', f'Dias hechos ({len(dias)}): {", ".join(dias)}', '', '| celda | moneda | n unid | coste | pnl A | pnl cf 0,01 | EV A | EV cf | dias |', '|---|---|---|---|---|---|---|---|---|']
f_ = lambda x: 'NA' if x != x else f'{x:+.4f}'
for r in g.itertuples(): L.append(f'| {r.celda} | {r.coin} | {r.n_unidades} | {r.coste:.1f} | {r.pnl_real_A:+.2f} | {r.pnl_cf_fee001:+.2f} | {f_(r.ev_eur_A)} | {f_(r.ev_eur_cf_fee001)} | {r.n_dias} |')
open(D + '/regA_parcial_resumen.md.tmp', 'w').write('\n'.join(L) + '\n'); os.replace(D + '/regA_parcial_resumen.md.tmp', D + '/regA_parcial_resumen.md')
t = g.groupby('coin').agg(celdas=('celda', 'nunique'), n_unidades=('n_unidades', 'sum')).to_dict('index')
print(f'dias hechos {len(dias)}: {dias}; celdas-moneda {len(g)}; por moneda {t}')
