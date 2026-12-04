#!/usr/bin/env python3
"""recotiza_regB_contrafactual_4dic.py DIA [DIA...] --units-root RAIZ --out CSV -- CONTRAFACTUAL, ETIQUETADO Y SEPARADO: re-valora a fee 0,01 (ETH/SOL/XRP 5m, bk_fee._POST) las unidades de dias de regimen A (fee real 0,07) con EL MISMO relleno. Cambia SOLO la comision (pnl_B = q*(gana-L) + REBATE*0,01*L*(1-L)*q); NO cambia comportamiento de competidores/cola/fills de un mercado a 0,01: es una cota de sensibilidad al fee, no una prediccion del regimen B (los ejecutados reales de B se miden en dias >=22-N).
Por (dia, celda, moneda): n unidades, coste (q*L), pnl_A real, pnl_cf; EV ponderado por EUR (sum pnl / sum coste) ademas del medio por unidad. Nunca suma A con B ni mezcla: columnas `regimen_real=A`, `etiqueta=CONTRAFACTUAL_FEE_0.01_NO_ES_REGIMEN_B`. Solo lee units/*.pkl. --valida: aplica la formula a dias reales B (>=22-N) y exige igualdad con bk_fee.pnl_unidad (fee real = fee cf)."""
import sys, os, glob, argparse, csv
sys.path.insert(0, '/root/polymarket-research-dev-bk-f4/experimentos/5m_barato/b_k_ejecutor'); import bk_fee as BF
import numpy as np, pandas as pd
ap = argparse.ArgumentParser(); ap.add_argument('dias', nargs='+'); ap.add_argument('--units-root', required=True); ap.add_argument('--out'); ap.add_argument('--valida', action='store_true'); a = ap.parse_args()
def pnl(U, rate): return (U.q * (U.gana - U.L) + BF.REBATE * rate * U.L * (1 - U.L) * U.q).values
filas = []
for d in a.dias:
    if d >= '2026-11-26': sys.exit('EVAL/ciegos precintados: ' + d)
    if d == '2026-11-21': sys.exit('21-N es dia MIXTO (cambio de fee 06:42Z): rechazado')   # regimen por fecha como el buscador: A < 21-N, B > 21-N
    if not a.valida and d > '2026-11-21': sys.exit(f'{d} no es regimen A (< 21-N): el contrafactual solo se calcula en A (use --valida en B)')
    if a.valida and d < '2026-11-21': sys.exit(f'--valida exige dias de regimen B (> 21-N): {d}')
    for p in sorted(glob.glob(f'{a.units_root}/*_{d}.pkl')):
        U, meta, R = pd.read_pickle(p)
        if len(U) == 0: continue
        celda = os.path.basename(p)[:-len(d) - 5]
        if U['gana'].isna().any(): sys.exit(f'{p}: gana NaN (desenlace ausente): missing != 0')
        rA = BF.rate_serie(U.coin.values, U.dia.values); rC = np.array([BF._POST[(c, '5m')] for c in U.coin.values])
        pa, pc = pnl(U, rA), pnl(U, rC)
        if a.valida:
            ref = BF.pnl_unidad(U, 'principal')
            if not np.allclose(pa, ref.values, atol=1e-9): sys.exit(f'VALIDA FALLA {p}: formula != bk_fee.pnl_unidad')
        for c, g in U.assign(pa=pa, pc=pc, cs=U.q * U.L).groupby('coin'):
            filas.append(dict(dia=d, celda=celda, coin=c, n_unidades=len(g), coste=g.cs.sum(), pnl_real_A=g.pa.sum(), pnl_cf_fee001=g.pc.sum(),
                              ev_eur_A=g.pa.sum() / g.cs.sum() if g.cs.sum() else None, ev_eur_cf=g.pc.sum() / g.cs.sum() if g.cs.sum() else None,
                              regimen_real='A' if d < '2026-11-21' else 'B', etiqueta='CONTRAFACTUAL_FEE_0.01_NO_ES_REGIMEN_B' if not a.valida else 'VALIDACION'))
df = pd.DataFrame(filas); print(len(df), 'filas; dias', sorted(df.dia.unique()) if len(df) else [], '; celdas', df.celda.nunique() if len(df) else 0)
if a.valida: print('VALIDA OK: formula == bk_fee.pnl_unidad en', len(df), 'filas (dias B reales)')
if a.out: os.makedirs(os.path.dirname(a.out), exist_ok=True); df.to_csv(a.out + '.tmp', index=False); os.replace(a.out + '.tmp', a.out)
