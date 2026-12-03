#!/usr/bin/env python3
"""a_r1ws_identidad.py DIR_A DIR_B DIA -- compara bit a bit las ORDENES de dos celdas (ordenes_*_base_DIA.pkl + status_motor_DIA.pkl): prueba de que el runner con A_R1WS_MODE=off == f7_runner_v6 (control reproducible). rc 0 identicas / 1 distintas / 2 falta fichero.
Columnas comparadas: todas las de ordenes y status (NaN==NaN)."""
import glob
import os
import sys

import pandas as pd


def carga(d, dia):
    f = glob.glob(os.path.join(d, f'ordenes_*_base_{dia}.pkl')); s = os.path.join(d, f'status_motor_{dia}.pkl')
    if len(f) != 1 or not os.path.exists(s):
        return None
    return pd.read_pickle(f[0]).reset_index(drop=True), pd.read_pickle(s).reset_index(drop=True)


if __name__ == '__main__':
    A = carga(sys.argv[1], sys.argv[3]); B = carga(sys.argv[2], sys.argv[3])
    if A is None or B is None:
        print('FALTA fichero'); sys.exit(2)
    ok = True
    for i, nom in enumerate(('ordenes', 'status')):
        a, b = A[i], B[i]
        if a.shape != b.shape or list(a.columns) != list(b.columns):
            print(nom, 'forma/columnas distintas', a.shape, b.shape); ok = False; continue
        try:
            pd.testing.assert_frame_equal(a, b, check_exact=True)
        except AssertionError as e:
            print(nom, 'DISTINTAS:', str(e)[:300]); ok = False
    print('IDENTICAS' if ok else 'DISTINTAS', len(A[0]), 'ordenes'); sys.exit(0 if ok else 1)
