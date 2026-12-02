#!/usr/bin/env python3
"""f7_porm_cmp.py REF NUEVA [DIA] [--coin sol] -- compara bit a bit dos celdas del motor (ordenes + status_motor fila a fila + contadores de frec.json), opcionalmente solo las filas de UNA moneda.
Para las pruebas de la variante por moneda (a: v5 con por_moneda vacio == v4; b: v5 mixta aislada en una moneda == v4 de la variante de esa moneda). Solo lectura; ulimit -v 2000000. Salida: JSON con PASS/FAIL por comprobacion."""
import glob
import json
import sys

import pandas as pd

F4 = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/motor/'
CLAVES = ('ordenes', 'rellenos', 'lados', 'lados_doble_relleno', 'motivos', 'por_moneda', 'casados_no_visibles_en_R', 'cancelaciones')


def carga(nombre, dia):
    s = glob.glob(F4 + nombre + '/*_inf/')
    if len(s) != 1:
        raise SystemExit(f'{nombre}: {len(s)} directorios (se exige 1)')
    d = s[0]
    o = glob.glob(d + f'ordenes_*_base_{dia}.pkl')
    if len(o) != 1:
        raise SystemExit(f'{nombre}: {len(o)} ficheros de ordenes')
    return pd.read_pickle(o[0]), pd.read_pickle(d + f'status_motor_{dia}.pkl'), json.load(open(d + f'frec_{dia}.json')), d


def igual(a, b):
    try:
        pd.testing.assert_frame_equal(a.reset_index(drop=True), b.reset_index(drop=True), check_exact=True)
        return True
    except AssertionError:
        return False


def compara(ref, nueva, dia, coin=None):
    Ra, Sa, ja, da = carga(ref, dia)
    Rb, Sb, jb, db = carga(nueva, dia)
    if coin:
        ma, mb = (Ra.coin.astype(str).str.lower() == coin).values, (Rb.coin.astype(str).str.lower() == coin).values
        Ra, Sa, Rb, Sb = Ra[ma], Sa[ma], Rb[mb], Sb[mb]
    out = dict(ref=ref, nueva=nueva, dia=dia, coin=coin, n_ordenes=(len(Ra), len(Rb)), n_rellenos=(int((Ra.q > 1e-3).sum()), int((Rb.q > 1e-3).sum())),
               ordenes_iguales=igual(Ra, Rb), status_iguales=igual(Sa, Sb))
    if coin is None:
        out['contadores_iguales'] = all(ja.get(k) == jb.get(k) for k in CLAVES)
    else:
        out['contadores_iguales'] = ja['por_moneda'].get(coin) == jb['por_moneda'].get(coin)
    ev = []
    for d in (da, db):
        e = pd.read_pickle(glob.glob(d + f'frec_eventos_{dia}.pkl')[0]) if glob.glob(d + f'frec_eventos_{dia}.pkl') else None
        ev.append(e)
    out['frec_eventos_iguales'] = (ev[0] == ev[1]) if (ev[0] is not None and ev[1] is not None and coin is None) else None
    out['veredicto'] = 'PASS' if (out['ordenes_iguales'] and out['status_iguales'] and out['contadores_iguales'] and len(Ra) > 0 and len(Ra) == len(Rb)) else 'FAIL'
    return out


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    coin = sys.argv[sys.argv.index('--coin') + 1] if '--coin' in sys.argv else None
    if coin and coin in a:
        a.remove(coin)
    print(json.dumps(compara(a[0], a[1], a[2] if len(a) > 2 else '2026-11-16', coin), indent=1, default=str))
