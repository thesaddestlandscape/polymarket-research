#!/usr/bin/env python3
"""f7_k_sin_signo.py (engineer 3-Dic) -- ENMIENDA2 F2: k^ = var(delta diario SIN parear) / var(delta diario PAREADO) por moneda, imprime SOLO k^ (sin signo ni suma de delta). Bootstrap de bloques (hora de cierre del mercado) dentro de cada dia, semilla fija 7.
Entrada: lista de tablas pares_DIA.pkl YA con pnl__<celda> y cost__<celda> (post-mirada) -> k^ por moneda. Pareado: se remuestrean los MISMOS bloques para ambas celdas; sin parear: bloques independientes por celda. delta = Sum pnl / Sum cost (EV ponderado por EUR) de la celda A menos la de B.
Varianzas por dia sumadas (dias independientes). Falta de desenlace (pnl NaN) => ese mercado-lado fuera de AMBAS (missing != 0)."""
import sys, numpy as np, pandas as pd
def k_hat(tablas, A, B, B_BOOT=1000, seed=7):
    rng = np.random.default_rng(seed); out = {}
    for coin in sorted({c.lower() for T in tablas for c in T.coin}):
        vp = vu = 0.0; n = 0
        for T in tablas:
            D = T[(T.coin.str.lower() == coin) & T[f'pnl__{A}'].notna() & T[f'pnl__{B}'].notna()]
            if len(D) < 20: continue
            bl = pd.factorize(D.fin.astype('int64') // 3600)[0]        # bloque = hora de cierre del mercado
            nb = bl.max() + 1; idx = [np.where(bl == b)[0] for b in range(nb)]
            pa, ca, pb, cb = (D[f'pnl__{A}'].values, D[f'cost__{A}'].values, D[f'pnl__{B}'].values, D[f'cost__{B}'].values)
            sa = np.array([[pa[i].sum(), ca[i].sum(), pb[i].sum(), cb[i].sum()] for i in idx])
            P, U = [], []
            for _ in range(B_BOOT):
                s = rng.integers(0, nb, nb); t = rng.integers(0, nb, nb); x, y = sa[s].sum(0), sa[t].sum(0)
                if x[1] > 0 and x[3] > 0 and y[1] > 0 and y[3] > 0:
                    P.append(x[0] / x[1] - x[2] / x[3]); U.append(x[0] / x[1] - y[2] / y[3])
            # pareado correcto: mismos bloques s en ambas celdas (x ya lo es); sin parear: A con s, B con t (y toma B de t)
            if len(P) > 10: vp += np.var(P); vu += np.var(U); n += 1
        out[coin] = (vu / vp) if (n and vp > 0) else float('nan')
    return out
if __name__ == '__main__':      # f7_k_sin_signo.py CELDA_A CELDA_B pares1.pkl pares2.pkl ...
    A, B, *fs = sys.argv[1:]; K = k_hat([pd.read_pickle(f) for f in fs], A, B)
    for c, k in K.items(): print(f'k^ {c}: {k:.2f}')
