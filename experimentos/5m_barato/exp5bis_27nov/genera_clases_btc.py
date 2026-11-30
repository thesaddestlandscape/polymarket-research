#!/usr/bin/env python3
"""genera_clases_btc.py DIA -- tabla de clase causal v3.4 (lo/hi/mixta) de las ventanas de 5 min de BTC (prereg §7.8 «clase lo BTC»), con la MISMA funcion firmada que ETH/SOL/XRP (siml.tabla_clases_dia, version v3.4, histogramas suelo_p5/hist_coin_DIA.npz con cola del dia anterior), solo cambia monedas=('BTC',).
Salida: ms2ref/btc_pipe/clases_btc_v34_DIA.pkl ({(coin, w0_ms): clase}). Solo causal (<= t); no mira desenlaces ni EV. Falta el npz del dia => aborta (missing != 0)."""
import os, pickle, sys
BK = '/root/polymarket-research-dev-bk'; BKE = BK + '/experimentos/5m_barato/b_k_ejecutor'; OUT = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/btc_pipe/'
def main(dia, out=OUT, npz_dir=BKE + '/suelo_p5'):
    if not os.path.exists(f'{npz_dir}/hist_coin_{dia}.npz'): raise SystemExit(f'ABORT: falta {npz_dir}/hist_coin_{dia}.npz (suelo_p5 del dia no generado)')
    sys.path[:0] = [BK, BKE]; import siml as SL
    t = SL.tabla_clases_dia(dia, 'v3.4', npz_dir, monedas=('BTC',)); assert t and all(k[0] == 'btc' for k in t), 'tabla sin ventanas BTC'
    os.makedirs(out, exist_ok=True); p = out + f'clases_btc_v34_{dia}.pkl'; pickle.dump(t, open(p + '.tmp', 'wb')); os.replace(p + '.tmp', p); print('OK', p, len(t)); return t
if __name__ == '__main__': main(sys.argv[1])
