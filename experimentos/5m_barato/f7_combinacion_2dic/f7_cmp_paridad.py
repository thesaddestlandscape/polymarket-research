#!/usr/bin/env python3
"""f7_cmp_paridad.py REF NUEVA [DIA] -- compara bit a bit (ordenes + status_motor + contadores de frec.json) dos celdas del motor (identidad v4==v1/v2; efecto de F7_SLUG_CAP / F7_MAX_VIVAS). Solo lectura."""
import glob, json, sys
import pandas as pd
F4 = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/motor/'
D = sys.argv[3] if len(sys.argv) > 3 else '2026-11-16'
def ld(n):
    d = glob.glob(F4 + n + '/*_inf/')[0]
    return pd.read_pickle(glob.glob(d + f'ordenes_*_base_{D}.pkl')[0]), pd.read_pickle(d + f'status_motor_{D}.pkl'), json.load(open(d + f'frec_{D}.json'))
def eq(a, b):
    try: pd.testing.assert_frame_equal(a.reset_index(drop=True), b.reset_index(drop=True), check_exact=True); return True
    except AssertionError: return False
Ra, Sa, ja = ld(sys.argv[1]); Rb, Sb, jb = ld(sys.argv[2])
print(json.dumps(dict(ref=sys.argv[1], nueva=sys.argv[2], ordenes=(len(Ra), len(Rb)), ordenes_iguales=eq(Ra, Rb), status_iguales=eq(Sa, Sb), rellenos=(ja['rellenos'], jb['rellenos']),
      por_moneda={c: (ja['por_moneda'][c]['ordenes'], jb['por_moneda'][c]['ordenes']) for c in ja['por_moneda']}, contadores_iguales=all(ja[k] == jb[k] for k in ('ordenes', 'rellenos', 'lados', 'lados_doble_relleno', 'motivos', 'por_moneda', 'cancelaciones')))))
