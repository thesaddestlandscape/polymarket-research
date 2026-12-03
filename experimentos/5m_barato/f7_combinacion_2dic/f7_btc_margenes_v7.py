#!/usr/bin/env python3
"""[G-1 v7, 3-Dic: calma_gate de main en vez de dev-bk; importa f7_btc_ordenes_seed_v7; resto IDENTICO a f7_btc_margenes.py] f7_btc_margenes.py DIA ORDENES.pkl [--out CSV] -- (engineer 2-Dic noche; F7-BTC, §6d) margenes de carrera BTC = tf - tau por relleno (q>1e-3) con salto adverso previo de Binance BTCUSDT (calma_gate.jumps, 1 bps / 100 ms / refractario 1 s, reloj = RECEPCION;
mismo criterio que f4_audit_latencia_v2 para ETH/SOL/XRP). tau = primer salto adverso para el lado en (t_arr, tf]. Solo BTC (otra moneda en las ordenes => CoinError). Solo lectura, 0 red, 0 ordenes. Salida: CSV dia,coin,margen_ms,tau,tf,motivo_fin
(entrada de f4_btc_carreras.py --margenes). Heavy (lee m5_registro con zcat): lanzar por cron_pesado."""
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.dont_write_bytecode = True
VB_DIR = '/root/polymarket-research/misiones/5m_barato/alpha_miner_B_F5_15nov/f5_v4_17nov/b_real_sim/ver_todos_17nov/r1v2_eval'
CALMA_DIR = '/root/polymarket-research/misiones/5m_barato/alpha_miner_B_F5_15nov/f5_v4_17nov/b_real_sim/ver_todos_17nov/re_f5_23nov'   # G-1: calma_gate.py de main (IDENTICO byte a byte al de dev-bk/misiones/5m_barato/calma_exec; verificado con cmp)
sys.path[:0] = [VB_DIR, CALMA_DIR]
import f7_btc_paso0 as G0  # noqa: E402
import f7_btc_ordenes_seed_v7 as S  # noqa: E402
import calma_gate as CG  # noqa: E402


def margenes(dia, ordenes_pkl):
    R = pd.read_pickle(ordenes_pkl)
    if len(R) and set(R.coin.str.lower()) != {'btc'}:
        raise G0.CoinError(f'ordenes con monedas {sorted(set(R.coin))}: solo btc')
    BN = S._carga_binance_btc(dia); t, p = BN['btc']
    jt, js = CG.jumps(t, p); jt = np.asarray(jt, np.int64); js = np.asarray(js)
    rows = []
    for r in R[R.q > 1e-3].itertuples():
        adv = CG.adverse_times(jt, js, r.lado); i = np.searchsorted(adv, r.t_arr, 'left')
        if i < len(adv) and adv[i] <= r.tf:
            tau = int(adv[i]); rows.append((dia, 'btc', r.tf - tau, tau, int(r.tf), r.motivo_fin))
    return pd.DataFrame(rows, columns=['dia', 'coin', 'margen_ms', 'tau', 'tf', 'motivo_fin']), int((R.q > 1e-3).sum())


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument('dia'); ap.add_argument('ordenes'); ap.add_argument('--out', required=True)
    a = ap.parse_args()
    D, nf = margenes(a.dia, a.ordenes)
    os.makedirs(os.path.dirname(a.out), exist_ok=True); D.to_csv(a.out + '.tmp', index=False); os.replace(a.out + '.tmp', a.out)
    print(f'{a.dia}: rellenos {nf}, con salto adverso previo (tau<=tf) {len(D)}; margen p50 {D.margen_ms.median() if len(D) else None}')
