#!/usr/bin/env python3
"""f7_merge_agrega.py OUT.json IN_eth.json IN_sol.json IN_xrp.json -- une salidas de f7_agrega_moneda (una moneda cada una, mismas celdas/dias/modo) en UNA salida con la forma de f7_agrega_v2 (que f7_cribado lee). Fusion recursiva de diccionarios (las monedas
cuelgan de claves disjuntas); un conflicto de escalares NO identicos en una clave no-moneda => aborta (fail-closed). Motivo: f7_agrega_v2 con 80 celdas x 3 monedas puede superar ulimit -v 3.5 GB (extrapolacion lineal de RSS 253 MB con 4 celdas); por moneda cabe. Verificado: la fusion de moneda unica == corrida completa (ETH identico, 4 celdas, 3 dias)."""
import json
import sys

MON = ('eth', 'sol', 'xrp')


def fusiona(a, b, ruta=''):
    if isinstance(a, dict) and isinstance(b, dict):
        out = dict(a)
        for k, v in b.items():
            out[k] = fusiona(a[k], v, f'{ruta}/{k}') if k in a else v
        return out
    if a == b:
        return a
    if ruta.rsplit('/', 1)[-1] in ('job', 'dias_por_moneda', 'U_star', 'celdas_por_moneda'):
        return a
    raise SystemExit(f'CONFLICTO en {ruta}: {str(a)[:80]} != {str(b)[:80]}')


def main(argv):
    out = argv[0]; res = None
    for p in argv[1:]:
        j = json.load(open(p)); res = j if res is None else fusiona(res, j)
    if 'U_star' in res:                                   # U_star y dias_por_moneda: union por moneda
        us = {}
        for p in argv[1:]:
            us.update(json.load(open(p)).get('U_star', {}))
        res['U_star'] = us
        dm = {}
        for p in argv[1:]:
            dm.update(json.load(open(p)).get('dias_por_moneda', {}))
        res['dias_por_moneda'] = dm
    json.dump(res, open(out, 'w'), indent=1, default=str); print('fusion ->', out)


if __name__ == '__main__':
    main(sys.argv[1:])
