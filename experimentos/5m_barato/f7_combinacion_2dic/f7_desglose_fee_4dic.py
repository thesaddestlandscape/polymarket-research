#!/usr/bin/env python3
"""f7_desglose_fee_4dic.py (engineer, 4-Dic; gate de integridad C3) -- desglose por REGIMEN DE FEE del PnL de celdas F7 (C AMPLIO S1/P2, ola T_STOP). SOLO LECTURA de las unidades de cada celda (motor/<celda>/*_inf).
El rate sale por moneda/marco/fecha del relleno de bk_fee.rate_serie (fuente: bk_fee.fuente_fecha(); 0,07 hasta 21-N 06:42Z, despues 0,05 BTC / 0,01 ETH,SOL,XRP; rebate maker 0,2): nunca un fee fijo.
PnL por regimen = suma sobre rellenos de (moneda, rate): principal (base+0,2*fee), D-1 (base-fee) y sin_fee. Los dias del mismo regimen se suman; regimenes distintos NUNCA se agregan en una cifra unica.
Uso: python3 -I -B f7_desglose_fee_4dic.py --celdas A,B --dias 2026-11-16,2026-11-17,2026-11-25 [--out X.json]   (no escribe en HASHES/sellos; PARTIAL de MK excluidos como el agregador)
"""
import argparse
import json
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import f7_agrega_v2 as V2  # noqa: E402

AG, MK = V2.AG, V2.MK
BKFEE = AG.BKFEE


def desglosa(celda, dias):
    d0 = V2.dir_celda(celda, {})
    D = V2.carga_real(celda, d0, dias)
    U = D['U']
    if not len(U):
        return dict(celda=celda, estado='MISSING', regimenes=[])
    U = U[U.gana.notna()].copy()
    col = 'tf' if 'tf' in U.columns else None
    ts = [float(x) if x == x else d for x, d in zip(U[col].values.astype(float), U.dia)] if col else list(U.dia)
    U['rate'] = BKFEE.rate_serie(U.coin.values, ts, '5m')
    U['pr'] = AG.pnl_u(U, 'principal').values
    U['p1'] = AG.pnl_u(U, 'd1').values
    U['p0'] = AG.pnl_u(U, 'sin_fee').values
    U['cost'] = U.q * U.L
    rows = []
    for (c, r), g in U.groupby(['coin', 'rate']):
        rows.append(dict(coin=str(c), rate=float(r), dias=sorted(set(g.dia)), rellenos=int(len(g)), cost_eur=float(g.cost.sum()), pnl_principal=float(g.pr.sum()), pnl_d1=float(g.p1.sum()), pnl_sin_fee=float(g.p0.sum()),
                         ev_pond_eur_principal=(float(g.pr.sum() / g.cost.sum()) if g.cost.sum() > 0 else None)))
    return dict(celda=celda, estado='OK', dir=d0, regimenes=rows, fuente_fee=str(BKFEE.fuente_fecha()), nota='regimenes (rate) NO se suman entre si; DEV in-sample, suelo lo')


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--celdas', required=True)
    ap.add_argument('--dias', default='2026-11-16,2026-11-17,2026-11-25')
    ap.add_argument('--out')
    a = ap.parse_args(argv)
    res = [desglosa(c, a.dias.split(',')) for c in a.celdas.split(',')]
    for r in res:
        print(r['celda'], r['estado'])
        for x in r['regimenes']:
            print(f"  {x['coin']:4s} rate {x['rate']:.2f} dias {','.join(d[5:] for d in x['dias'])} n {x['rellenos']:5d} PnL {x['pnl_principal']:+9.2f} (D-1 {x['pnl_d1']:+9.2f}) EV/EUR {x['ev_pond_eur_principal']}")
    if a.out:
        tmp = a.out + '.tmp'
        json.dump(res, open(tmp, 'w'), indent=1)
        os.replace(tmp, a.out)


if __name__ == '__main__':
    main()
