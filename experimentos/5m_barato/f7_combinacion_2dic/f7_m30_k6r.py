#!/usr/bin/env python3
"""f7_m30_k6r.py -- F7 (2-Dic, alpha-miner) EXPLORATORIO: las 39 variantes del ranking K6R (dev_in_k6r: 5 bases motor v2 x F x banda, a posteriori como eval_prereg_b_k6v2_fee2)
con el estimador EV_m30 de PREREG_F7_ADENDA1 (mid del top sa_ms2 por RECEPCION a t_ex+20 ms+30 s; mercado cerrado antes => desenlace; + rebate maker real de bk_fee) junto al EV de desenlace.
Latencia de esas sims = la del ranking (no b5d666a0) => NO decide; sirve para (i) ver si la brecha DISENO/EVAL (ETH) y el +0,46 SOL/XRP son ruido de desenlace posterior a 30 s y (ii) podar.
Solo lectura. Salida: f4/f7/f7_m30_k6r.json (+ unidades con m30 en f4/f7/units_k6r_m30.pkl)."""
import os, sys, json
import numpy as np, pandas as pd
BK = '/root/polymarket-research-dev-bk-f4/experimentos/5m_barato/b_k_ejecutor'; sys.path.insert(0, BK)
import eval_prereg_b_k6v2_fee2 as EP
import bk_frec_markout as MK
S = '/mnt/HC_Volume_106538179/datalogs_auto/exp5bis_27nov/paso3/sesgo_motor_29nov/dev_in_k6r/'
Z = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/'
DIS, EVA = ['2026-11-16', '2026-11-17', '2026-11-25'], ['2026-11-26', '2026-11-27', '2026-11-28']
BASES = ['K6R_CALMA', 'K6R_SINCALMA', 'K6R30_CALMA', 'K6R30_SINCALMA', 'K6V2_F3_CALMA']
cortes = json.load(open(json.load(open(S + 'meta.json'))['cortes']))
H = 30000

def anade_m30(F):
    out = []
    for d, g in F.groupby('dia'):
        z = np.load(MK.SA2 % d, allow_pickle=True); tm = z['tmap']; del z
        kmap = {(str(r[2]), str(r[4])): i for i, r in enumerate(tm) if str(r[1]) == '5min'}
        ks = [kmap.get((str(m), str(l))) for m, l in zip(g.mid, g.lado)]
        g = g.assign(k=ks)
        top = MK.carga_top(d, {int(k) for k in ks if k is not None})
        v = []; cz = []
        for r in g.itertuples():
            th = float(r.t_ex) + MK.RX_EX_MS + H
            if th >= float(r.cierre) * 1000.0:
                v.append(float(r.gana) - float(r.L)); cz.append('desenlace'); continue
            if r.k is None or not np.isfinite(r.t_ex):
                v.append(np.nan); cz.append('sin_k'); continue
            mh, c = MK.mid_en(top.get(int(r.k)), th)
            v.append(mh - float(r.L) if mh == mh else np.nan); cz.append(c or 'ok')
        out.append(g.assign(m30=v, causa_m30=cz)); del top
    return pd.concat(out, ignore_index=True)

def ev_dias(df, dias, col):
    """EV €-ponderado por dias + ee (delta, como EP.ev_y_ee). col = 'res' (pnl desenlace principal) o 'm30' (q*m30 + rebate)."""
    P = np.zeros(len(dias)); C = np.zeros(len(dias))
    for i, d in enumerate(dias):
        x = df[df.dia == d]
        if col == 'm30':
            x = x[np.isfinite(x.m30.values)]
            P[i] = float((x.q * x.m30).sum() + x.reb.sum()); C[i] = float((x.q * x.L).sum())
        else:
            P[i] = float(x.p_res.sum()); C[i] = float((x.q * x.L).sum())
    ev, ee = EP.ev_y_ee(P, C)
    return dict(ev=ev, ee=ee, pnl=float(P.sum()), coste=float(C.sum()), n=int(len(df[df.dia.isin(dias)])), dias_pos=int((P > 0).sum()), pnl_dia=[round(float(p), 2) for p in P])

def main():
    res = dict(nota='EXPLORATORIO (latencia del ranking K6R, no b5d666a0); EV|relleno EUR-ponderado; m30 = ADENDA1', variantes={}, calibracion={})
    allU = []
    for b in BASES:
        F = pd.read_pickle(S + f'{b}/fills.pkl'); F = F[F.gana.notna()].copy()
        F = anade_m30(F)
        F['p_res'] = EP.pnl_unidad(F, 'principal').values
        F['reb'] = (EP.pnl_unidad(F, 'principal') - EP.pnl_unidad(F, 'fee0')).values
        F['base'] = b; allU.append(F)
    U = pd.concat(allU, ignore_index=True); U.to_pickle(Z + 'units_k6r_m30.pkl')
    for v in EP.variantes_w1():
        x = EP.aplica_f_banda(U[U.base == v['base']], v['f'], v['banda'], cortes)
        r = {}
        for c in ('eth', 'sol', 'xrp', 'todas'):
            xc = x if c == 'todas' else x[x.coin == c]
            r[c] = {t: dict(res=ev_dias(xc, ds, 'res'), m30=ev_dias(xc, ds, 'm30')) for t, ds in (('dis', DIS), ('eva', EVA), ('6d', DIS + EVA))}
        res['variantes'][v['id']] = r
    ok = np.isfinite(U.m30.values) & (U.causa_m30.values == 'ok')
    u = U[ok & (U.base == 'K6R30_CALMA')]; m30abs = u.L + u.m30
    b = pd.cut(m30abs, [0, 0.05, 0.1, 0.15, 0.2, 0.3, 0.5, 1.0])
    res['calibracion']['K6R30_CALMA'] = {str(k): dict(n=int(len(g)), mid30=float((g.L + g.m30).mean()), gana=float(g.gana.mean())) for k, g in u.groupby(b, observed=True)}
    res['cobertura_m30'] = {b0: {c: dict(U[U.base == b0].causa_m30.value_counts().to_dict())} for b0 in BASES for c in ['todas']}
    json.dump(res, open(Z + 'f7_m30_k6r.json', 'w'), indent=1, default=lambda o: None if o != o else str(o)); print('OK')

if __name__ == '__main__':
    main()
