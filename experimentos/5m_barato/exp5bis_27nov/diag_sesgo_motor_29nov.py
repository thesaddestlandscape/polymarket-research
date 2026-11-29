#!/usr/bin/env python3
"""diag_sesgo_motor_29nov.py [--celdas-dir D] [--coin eth] -- diagnostico CAUSAL del sesgo motor vs evento duro (no se tapa con mas n). Tabla cruzada motor x obs_nivel x obs_duro, por nivel L y por dia, y bootstrap por dias (IC90) del sesgo.
Lectura: duro = cota INFERIOR (makers ajenos con identidad en la ventana nominal), nivel = cota SUPERIOR; un motor dentro de [duro, nivel] es consistente por construccion. El sesgo vs duro positivo se descompone en celdas (motor=1, nivel=1, duro=0) = relleno en el nivel observado pero no 'duro', y (motor=1, nivel=0) = motor rellena sin ningun evento observado (el exceso real). Solo lee."""
import sys, glob, json, argparse, numpy as np, pandas as pd
ap = argparse.ArgumentParser(); ap.add_argument('--celdas-dir', default='/root/polymarket-research-datalogs/exp5bis_27nov/'); ap.add_argument('--coin', default='eth'); ap.add_argument('--out'); a = ap.parse_args()
G = pd.concat([pd.read_pickle(f) for f in sorted(glob.glob(a.celdas_dir + 'fn5bis_celdas_*.pkl'))], ignore_index=True); g = G[G.coin == a.coin].copy()
g['m'] = g.motor.astype(int); g['n'] = g.obs_nivel.astype(int); g['d'] = g.obs_duro.astype(int)
out = dict(coin=a.coin, dias=sorted(g.dia.unique().tolist()), celdas=int(len(g)))
out['cruce_motor_nivel_duro'] = {f'm{m}_n{n}_d{d}': int(((g.m == m) & (g.n == n) & (g.d == d)).sum()) for m in (0, 1) for n in (0, 1) for d in (0, 1) if ((g.m == m) & (g.n == n) & (g.d == d)).sum()}
out['por_L'] = {str(L): dict(celdas=int(len(x)), motor1=int(x.m.sum()), nivel1=int(x.n.sum()), duro1=int(x.d.sum()), sesgo_duro=float(x.m.mean() - x.d.mean())) for L, x in g.groupby('L')}
pd_ = g.groupby('dia').apply(lambda x: x.m.mean() - x.d.mean(), include_groups=False)
out['sesgo_vs_duro_por_dia'] = {k: float(v) for k, v in pd_.items()}
rng = np.random.default_rng(20261129); v = pd_.values; bs = [rng.choice(v, len(v)).mean() for _ in range(2000)] if len(v) else []
out['bootstrap_dias_ic90'] = [float(np.percentile(bs, 5)), float(np.percentile(bs, 95))] if bs else None
ex = int(((g.m == 1) & (g.n == 0)).sum()); out['exceso_motor_sin_evento_nivel'] = ex; out['exceso_motor_con_nivel_sin_duro'] = int(((g.m == 1) & (g.n == 1) & (g.d == 0)).sum())
out['motor_dentro_cota'] = bool(g.d.mean() <= g.m.mean() <= g.n.mean())
print(json.dumps(out, indent=1))
if a.out: json.dump(out, open(a.out, 'w'), indent=1)
