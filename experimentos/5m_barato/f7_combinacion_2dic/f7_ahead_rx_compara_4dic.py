#!/usr/bin/env python3
"""f7_ahead_rx_compara_4dic.py (engineer, 4-Dic; gate C2) -- compara J0 (ahead por sello EXCHANGE, base) con TSJ0_PWPC_T60_RXL2 (ahead por RECEPCION, D=F7_AHEAD_RX_MS) el 2026-11-16: rellenos, PnL por regimen de fee y diferencias fila a fila (q, tf) de las ordenes. SOLO LECTURA.
Uso: python3 -I -B f7_ahead_rx_compara_4dic.py [--out X.json]. Etiqueta: DEV in-sample, suelo lo, UN dia (sensibilidad de reloj, no evidencia)."""
import glob
import json
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import f7_desglose_fee_4dic as DF  # noqa: E402
import f7_tstop_ola1 as O  # noqa: E402

CA = O.CA
DIA, BASE, RX = O.DIAS[0], O.J0, O.J0 + '_RXL2'


def ordenes(celda):
    f = CA.salidas(celda, DIA, 'ordenes_*_base_{d}.pkl')
    if len(f) != 1:
        raise SystemExit(f'{celda}: {len(f)} ficheros ordenes (se exige 1): sim sin terminar')
    R = pd.read_pickle(f[0]).reset_index(drop=True)
    S = pd.read_pickle(CA.salidas(celda, DIA, 'status_motor_{d}.pkl')[0]).reset_index(drop=True)
    R['coin'] = R.coin.astype(str).str.lower()
    return pd.concat([R, S[['tf_motor']]], axis=1)


def main():
    A, B = ordenes(BASE), ordenes(RX)
    k = ['coin', 'mid', 'lado', 'n_ord']
    M = A.merge(B, on=k, how='outer', suffixes=('_ex', '_rx'), indicator=True)
    ambos = M[M._merge == 'both']
    rA, rB = int((A.q > 1e-3).sum()), int((B.q > 1e-3).sum())
    d = dict(dia=DIA, base=BASE, variante=RX, ordenes_base=len(A), ordenes_rx=len(B), solo_base=int((M._merge == 'left_only').sum()), solo_rx=int((M._merge == 'right_only').sum()), en_ambas=len(ambos),
             rellenas_base=rA, rellenas_rx=rB, q_distinta=int((~np.isclose(ambos.q_ex, ambos.q_rx, atol=1e-6)).sum()), q_sum_base=float(A.q.sum()), q_sum_rx=float(B.q.sum()),
             fill_pasa_de_no_a_si=int(((ambos.q_ex <= 1e-3) & (ambos.q_rx > 1e-3)).sum()), fill_pasa_de_si_a_no=int(((ambos.q_ex > 1e-3) & (ambos.q_rx <= 1e-3)).sum()),
             desglose_fee={BASE: DF.desglosa(BASE, [DIA]), RX: DF.desglosa(RX, [DIA])}, etiqueta='DEV in-sample, suelo lo, 1 dia (16-N), D=%s ms' % os.environ.get('F7_AHEAD_RX_MS', '20'))
    for c in (BASE, RX):
        for x in d['desglose_fee'][c]['regimenes']:
            print(f"{c:18s} {x['coin']} rate {x['rate']:.2f} n {x['rellenos']} PnL {x['pnl_principal']:+.2f} cost {x['cost_eur']:.2f}")
    print({k_: v for k_, v in d.items() if k_ != 'desglose_fee'})
    if len(sys.argv) > 2 and sys.argv[1] == '--out':
        CA.atomico(sys.argv[2], json.dumps(d, indent=1, default=str))


if __name__ == '__main__':
    main()
