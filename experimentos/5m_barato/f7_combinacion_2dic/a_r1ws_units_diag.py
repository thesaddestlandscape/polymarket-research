#!/usr/bin/env python3
"""a_r1ws_units_diag.py DIA --arm NOM=DIR_CELDA [--arm ...] --out DIR (3-Dic, engineer; peticion del chief 13:15Z) -- guarda el DETALLE POR UNIDAD (1.er relleno mercado-lado) y por LADO armado de cada brazo/dia para el diagnostico de la brecha con la poblacion.
Solo lectura de las salidas ya simuladas + prep (a15_DIA.npz) + m5_registro (Binance, por RECEPCION). 0 simulaciones, 0 red. Idempotente (reescribe el pkl del dia/brazo de forma atomica).
Unidad: slug(mid), lado, moneda, dia, t_dec (de la orden que rellena), t_relleno (tf motor), edad de la orden al relleno (tf - t_arr), nivel L, k y distancia al top (bid_dec - L, ask_dec - L), tamano q/size, re-armes (ordenes previas del lado) y cancelaciones previas por motivo,
t desde la 1.a alta del lado, T al cierre (fin - tf), T_dec, bid15-pc en t_dec y en tf-4 s (A como la poblacion), vol30ws (t_dec y tf-4 s), Binance: retorno bps en los 2 s previos a t_dec y a tf (ultimo tick <= t por recepcion; NaN si rancio >15 s), PnL con fee real (rebate maker, bk_fee) y sin fee, markouts mkb/mkm/mk 1/5/30 s, clase de suelo.
Lado (censurados incluidos): ordenes, orden-min, motivos, relleno si/no, A en la 1.a alta."""
import argparse
import glob
import hashlib
import os
import subprocess
import sys
import time

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, '/root/polymarket-research-dev-bk-f4/experimentos/5m_barato/b_k_ejecutor', '/root/polymarket-research/experimentos/5m_barato/exp5bis_27nov',
                '/root/polymarket-research/misiones/5m_barato/alpha_miner_B_F5_15nov/f5_v4_17nov/b_real_sim/ver_todos_17nov/r1v2_eval']
import a_r1ws_agrega as AG  # noqa: E402
import a_r1ws_filtro as AF  # noqa: E402
import bk_fee as BKFEE  # noqa: E402
import bk_frec_markout as MK  # noqa: E402
import variantes_b as VB  # noqa: E402

M5 = '/mnt/HC_Volume_106538179/m5_registro/m5_registro_%s.csv.gz'


def binance(d):
    """{coin: (recv_ordenado, px)} filas x del m5_registro del dia y 3 h previas del anterior, por recepcion (mismo criterio que fase_b_run.carga_binance)."""
    import calendar
    d0 = calendar.timegm(time.strptime(d, '%Y-%m-%d')) * 1000; prev = time.strftime('%Y-%m-%d', time.gmtime(d0 / 1000 - 86400)); acc = {}
    for dia in (prev, d):
        p = M5 % dia
        if not os.path.exists(p):
            continue
        cmd = f"set -o pipefail; zcat '{p}' | awk -F, -v a={d0 - 3 * 3600_000} -v b={d0 + 86400_000} '$1==\"x\" && $8>=a && $8<b && ($3==\"ETHUSDT\"||$3==\"SOLUSDT\"||$3==\"XRPUSDT\") {{print $3\",\"$4\",\"$8}}'"
        pr = subprocess.Popen(['bash', '-c', cmd], stdout=subprocess.PIPE, text=True, bufsize=1 << 20)
        for ch in pd.read_csv(pr.stdout, header=None, names=['s', 'px', 'r'], dtype={'s': str, 'px': float, 'r': 'int64'}, chunksize=500_000):
            for s_, g in ch.groupby('s'):
                acc.setdefault(s_[:3].lower(), []).append((g.r.values, g.px.values))
        if pr.wait() != 0:
            raise RuntimeError(f'm5_registro ilegible/truncado: {p}')
    return {c: VB.ordena_rx(np.concatenate([a for a, _ in v]), np.concatenate([b for _, b in v])) for c, v in acc.items()}


def ret2(B, coin, t):
    if coin not in B or not np.isfinite(t):
        return np.nan
    return float(VB.ret_bps(B[coin][0], B[coin][1], np.array([int(t)]), 2000)[0])


def unidades_diag(nom, celda, d, P, B):
    c = AG.carga_celda(celda, d)
    if c is None:
        return None, None
    U, R, S = c
    R = R[~np.array([(x, d) in MK.PARTIAL for x in R.coin])].copy(); U = U[~np.array([(x, d) in MK.PARTIAL for x in U.coin])].copy()
    R = R.sort_values(['mid', 'lado', 'n_ord'], kind='stable')
    # lados (censurados incluidos)
    filas = []
    for (mid, lado), g in R.groupby(['mid', 'lado'], sort=False):
        r0 = g.iloc[0]; b0, _ = P.bid15(r0.coin, r0.fin, lado, int(r0.t_dec))
        filas.append(dict(arm=nom, dia=d, coin=r0.coin, mid=mid, lado=lado, n_ordenes=int(len(g)), orden_min=float(((g.t_end - g.t_arr).clip(lower=0)).sum()) / 60000.0, rellena=bool((g.q > 1e-3).any()), t_dec_primera=int(r0.t_dec), T_dec_primera=float(r0.fin - r0.t_dec / 1000.0),
                          L_primera=float(r0.L), lvl15_primera=(np.nan if b0 is None else round(b0 - float(r0.L), 6)), A_primera=(None if b0 is None else bool(round(b0 - float(r0.L), 6) <= 0.03 + 1e-9)),
                          motivos=g.motivo_fin.value_counts().to_dict(), clase=r0.get('clase')))
    SD = pd.DataFrame(filas)
    rows = []
    for u in U.itertuples():
        g = R[(R.mid == u.mid) & (R.lado == u.lado)]; fo = g[g.n_ord == u.n_ord].iloc[0]; prev = g[g.n_ord < u.n_ord]
        t_dec = int(fo.t_dec); tf = float(u.tf)
        bd, _ = P.bid15(u.coin, u.fin, u.lado, t_dec); bf, _ = P.bid15(u.coin, u.fin, u.lado, int(tf) - 4000)
        mid_s = str(u.mid)
        pn = float(BKFEE.pnl_unidad(pd.DataFrame([dict(coin=u.coin, dia=d, L=u.L, q=u.q, gana=u.gana, tf=u.tf)]), 'principal', '5m', 'tf').iloc[0])
        row = dict(arm=nom, dia=d, coin=u.coin, slug_mid=mid_s, lado=u.lado, k=int(u.k), L=float(u.L), size=float(fo['size']), q=float(u.q), t_dec=t_dec, t_arr=int(fo.t_arr), t_relleno=tf, edad_orden_ms=float(tf - fo.t_arr), n_ord=int(u.n_ord), re_armes_previos=int(len(prev)),
                   cancel_previas=prev.motivo_fin.value_counts().to_dict(), t_desde_primera_alta_ms=float(tf - g.iloc[0].t_dec), T_dec=float(u.fin - t_dec / 1000.0), T_relleno=float(u.fin - tf / 1000.0),
                   bid_dec=float(fo.bid_dec), ask_dec=float(fo.ask_dec), dist_top_bid=float(fo.bid_dec - u.L), dist_top_ask=float(fo.ask_dec - u.L), lvl15_dec=(np.nan if bd is None else round(bd - u.L, 6)), lvl15_relleno_m4s=(np.nan if bf is None else round(bf - u.L, 6)),
                   A_dec=(None if bd is None else bool(round(bd - u.L, 6) <= 0.03 + 1e-9)), A_relleno_m4s=(None if bf is None else bool(round(bf - u.L, 6) <= 0.03 + 1e-9)),
                   vol30ws_dec=P.vol30(mid_s, t_dec), vol30ws_relleno_m4s=P.vol30(mid_s, int(tf) - 4000), bn_ret2s_dec_bps=ret2(B, u.coin, t_dec), bn_ret2s_relleno_bps=ret2(B, u.coin, tf),
                   gana=float(u.gana), pnl=pn, pnl_sin_fee=float(u.q * (u.gana - u.L)), cost=float(u.q * u.L), cat_id=u.cat_id, n_ord_rellenas=int(u.n_ord_rellenas), clase=fo.get('clase'))
        for kk in ('mk1', 'mk5', 'mk30', 'mkb1', 'mkb5', 'mkb30', 'mkm1', 'mkm5', 'mkm30', 'mkT', 'res', 'mid_ref'):
            row[kk] = getattr(u, kk, np.nan)
        rows.append(row)
    return pd.DataFrame(rows), SD


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('dia'); ap.add_argument('--arm', action='append', required=True); ap.add_argument('--out', required=True); a = ap.parse_args()
    d = a.dia
    if d >= '2026-11-29':
        raise SystemExit('dia >= 29-N prohibido')
    os.makedirs(a.out, exist_ok=True); P = AF.Prep.desde_dia(d); B = binance(d)
    for kv in a.arm:
        nom, cel = kv.split('=', 1)
        U, S = unidades_diag(nom, cel, d, P, B)
        if U is None:
            print('FALTA', nom, d); continue
        for df, pre in ((U, 'units'), (S, 'lados')):
            f = os.path.join(a.out, f'{pre}_{nom}_{d}.pkl'); df.to_pickle(f + '.tmp'); os.replace(f + '.tmp', f)
        print('OK', nom, d, 'unidades', len(U), 'lados', len(S))


if __name__ == '__main__':
    main()
