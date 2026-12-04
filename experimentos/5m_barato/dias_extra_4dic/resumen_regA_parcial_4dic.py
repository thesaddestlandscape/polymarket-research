#!/usr/bin/env python3
"""resumen_regA_parcial_4dic.py [DIR=l2v3] -- resumen PARCIAL tras cada dia del build regimen A: lee regA_contrafactual_fee001_DIA.csv (uno por dia hecho) y agrega por (celda, moneda) en los dias hechos: n unidades, coste (q*L), pnl real A, pnl contrafactual fee 0,01, EV ponderado por EUR (sum pnl / sum coste) en cada fee, y n dias. Regimen A real y contrafactual en columnas SEPARADAS (etiqueta CONTRAFACTUAL...). In-sample (DEV): ordenar, no EUR. Escribe regA_parcial_resumen.csv/.md atomico."""
import sys, glob, os, pandas as pd
D = sys.argv[1] if len(sys.argv) > 1 else '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/l2v3'
fs = sorted(glob.glob(D + '/regA_contrafactual_fee001_*.csv'))
if not fs: sys.exit('sin dias hechos')
df = pd.concat([pd.read_csv(f) for f in fs]); dias = sorted(df.dia.unique())
g = df.groupby(['celda', 'coin']).agg(n_unidades=('n_unidades', 'sum'), coste=('coste', 'sum'), pnl_real_A=('pnl_real_A', 'sum'), pnl_cf_fee001=('pnl_cf_fee001', 'sum'), n_dias=('dia', 'nunique')).reset_index()
g['ev_eur_A'] = g.pnl_real_A / g.coste; g['ev_eur_cf_fee001'] = g.pnl_cf_fee001 / g.coste
g.to_csv(D + '/regA_parcial_resumen.csv.tmp', index=False); os.replace(D + '/regA_parcial_resumen.csv.tmp', D + '/regA_parcial_resumen.csv')
t = g.groupby('coin').agg(celdas=('celda', 'nunique'), n_unidades=('n_unidades', 'sum')).to_dict('index')
print(f'dias hechos {len(dias)}: {dias}; celdas-moneda {len(g)}; por moneda {t}')
