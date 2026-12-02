#!/usr/bin/env python3
"""f7_m30_recalcula.py (engineer 2-Dic; contrato de datos 2(a)) -- (i) recomputo INDEPENDIENTE del precio de venta de M30-X: carga el top sa_ms2 crudo con OTRO cargador (pandas merge_asof, no bk_frec_markout.carga_top/bid_en) y compara con el de f7_salida_m30.m30x al tick;
(ii) % de salidas imposibles por causa (sin_bid, q<5, sin_mid, fuera_mercado: se MANTIENEN, no se imputan); (iii) sensibilidad de la latencia FOK (213 ms = medicion 07-Oct, NO vigente segun CLAUDE.md -> 213 y 400 ms) con la horquilla bid/bid-1tick.
Solo lectura, 0 simulaciones. PESADO (carga unidades + top): por cron_pesado + ulimit. Uso: python3 -I -B f7_m30_recalcula.py --celda F7_K30_P1vW0H --out X.json [--muestra 40] [--dias d1,..]"""
import argparse
import json
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import f7_salida_m30 as M  # noqa: E402


def top_indep(MK, dia, ks):
    """DataFrame (k, t_rx, bid, ask) de sa_ms2 leido directamente (sin carga_top), ordenado por (t_rx, k) para merge_asof."""
    z = np.load(MK.SA2 % dia, allow_pickle=True)
    t0 = int(z['t0']); k = np.asarray(z['q_k']); sel = np.isin(k, list(ks))
    df = pd.DataFrame(dict(k=k[sel].astype(np.int64), t=np.asarray(z['q_t_rx'])[sel].astype(np.int64) + t0, bid=np.asarray(z['q_v0'])[sel].astype(float), ask=np.asarray(z['q_v1'])[sel].astype(float)))
    return df.sort_values(['t', 'k'], kind='stable').reset_index(drop=True)


def bid_indep(top, ks, ts):
    q = pd.DataFrame(dict(k=np.asarray(ks, np.int64), t=np.asarray(ts, np.int64), i=np.arange(len(ks)))).sort_values('t', kind='stable')
    m = pd.merge_asof(q, top, on='t', by='k', direction='backward').sort_values('i')
    b, a = m.bid.values, m.ask.values
    ok = np.isfinite(b) & (b > 0) & ~((a == a) & (a > 0) & (a <= b))
    return np.where(ok, b, np.nan)


def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument('--celda', required=True); ap.add_argument('--out', required=True); ap.add_argument('--muestra', type=int, default=40)
    ap.add_argument('--dias', default='2026-11-16,2026-11-17,2026-11-25,2026-11-26,2026-11-27,2026-11-28'); a = ap.parse_args(argv)
    import f7_agrega_v2 as V
    MK = V.MK
    import bk_fee as BKFEE
    dias = a.dias.split(','); B = V.carga_real(a.celda, V.dir_celda(a.celda, {}), dias); U = B['U']
    rate_fn = lambda c, t: BKFEE.fee(c, '5m', t)
    res = dict(celda=a.celda, dias=dias, comparacion={}, causas={}, sensibilidad={}, nota='u=0 (la fijacion de u con DISENO la hace f7_salida_m30 CLI); sensibilidad FOK 213/400 ms')
    comp, difs = [], []
    cache, topi = {}, {}
    for d in dias:
        Ud = U[U.dia == d]
        if not len(Ud):
            continue
        cache[d] = MK.carga_top(d, set(Ud.k.astype(int)))
        topi[d] = top_indep(MK, d, set(Ud.k.astype(int)))
    def bid_fn(dia):
        return lambda k, t: MK.bid_en(cache[dia].get(k), t)
    def mid_fn(dia):
        return lambda k, t: MK.mid_en(cache[dia].get(k), t)
    for fok in (213, 400):
        M.FOK_MS = fok; tot = dict(n=0, vende=0, hi=0.0, lo=0.0); causas = {}
        for d in dias:
            Ud = U[U.dia == d]
            if not len(Ud):
                continue
            r = M.m30x(Ud, bid_fn(d), mid_fn(d), rate_fn, 0.0)
            tot['n'] += len(r); tot['vende'] += int(r.vende.sum()); tot['hi'] += float(r.delta_hi.sum()); tot['lo'] += float(r.delta_lo.sum())
            for c_, n_ in r.causa.value_counts().items():
                causas[c_] = causas.get(c_, 0) + int(n_)
            if fok == 213:                                                                      # recomputo independiente de las ventas
                v = r[r.vende]
                if len(v):
                    UU = Ud.set_index(['mid', 'lado', 'k']) if False else Ud
                    kk = Ud.merge(v[['mid', 'lado']].assign(_v=1), on=['mid', 'lado'], how='inner')
                    ts = (kk.tf.astype(float) + M.RX_EX_MS + M.HOLD_MS + M.D_DEC + 213).astype(np.int64).values
                    bi = bid_indep(topi[d], kk.k.astype(int).values, ts)
                    for (_, x), b in zip(kk.iterrows(), bi):
                        rate = rate_fn(x.coin, float(ts[0]))
                        comp.append(dict(dia=d, mid=str(x.mid), lado=x.lado, bid_indep=(None if b != b else float(b))))
        res['sensibilidad'][str(fok)] = dict(dpnl_hi=tot['hi'], dpnl_lo=tot['lo'], n_unidades=tot['n'], n_vende=tot['vende'], signo_hi_lo=('IGUAL' if (tot['hi'] > 0) == (tot['lo'] > 0) else 'CAMBIA'))
        res['causas'][str(fok)] = causas
    # comparacion al tick contra el bid del cargador original (mismas ventas a 213 ms)
    M.FOK_MS = 213; n_ok = n_dif = n_nan = 0; ej = []
    for c_ in comp[:max(a.muestra * 5, a.muestra)]:
        d = c_['dia']; Ud = U[(U.dia == d) & (U.mid.astype(str) == c_['mid']) & (U.lado == c_['lado'])]
        if not len(Ud):
            continue
        x = Ud.iloc[0]; t = int(float(x.tf) + M.RX_EX_MS + M.HOLD_MS + M.D_DEC + 213); b0, _ = MK.bid_en(cache[d].get(int(x.k)), t)
        if c_['bid_indep'] is None or b0 != b0:
            n_nan += 1; continue
        if abs(b0 - c_['bid_indep']) < 1e-9:
            n_ok += 1
        else:
            n_dif += 1; ej.append(dict(c_, bid_original=float(b0)))
    res['comparacion'] = dict(n_comparadas=n_ok + n_dif, coinciden=n_ok, difieren=n_dif, sin_valor=n_nan, ejemplos_difieren=ej[:5], cumple_muestra_min30=bool(n_ok + n_dif >= 30), veredicto=('PASA' if (n_dif == 0 and n_ok >= 30) else ('INSUFFICIENT: muestra<30' if n_dif == 0 else 'FALLA')))
    json.dump(res, open(a.out, 'w'), indent=1, default=str); print(json.dumps(res['comparacion']), json.dumps(res['sensibilidad']))


if __name__ == '__main__':
    main()
