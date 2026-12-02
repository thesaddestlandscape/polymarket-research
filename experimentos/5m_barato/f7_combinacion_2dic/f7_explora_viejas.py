#!/usr/bin/env python3
"""f7_explora_viejas.py -- F7 EXPLORATORIO (2-Dic): celdas YA corridas en 6 dias (F3 E0/E2/E3/E6 y F4 P1/P2/P2h250/P2h1000/P3/INV/P0L con latencia 13-Nov 'lo' = NO vigente) con las metricas F7 (desenlace + EV_m30 de la ADENDA1).
Solo lectura; NO decide (latencia no vigente): orienta en que gastar el motor. Salida f4/f7/f7_explora_viejas.json."""
import os, sys, shutil, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f7_agrega as FA
AG, AV = FA.AG, FA.AV
F3, F4 = AG.F3, FA.F4
cel = {'P0': F3 + 'motor/ack_f0_w25_h21_inf/', 'E0_asentar': F3 + 'motor/asentar_h00_inf/', 'E2_ack_h00': F3 + 'motor/ack_f0_w25_h00_inf/', 'E6_b1619': F3 + 'motor/ack_f0_w25_h21_b1619_inf/'}
for c in ('P1', 'P2', 'P2h250', 'P2h1000', 'P3', 'INV', 'P0L'):
    cel['OLD_' + c] = F4 + f'motor/{c}/ack_f0_w25_h21_inf/'
    for d in FA.DIAS:
        s = F4 + f'units/{c}_{d}.pkl'; t = FA.Z + f'units/OLD_{c}_{d}.pkl'
        if os.path.exists(s) and not os.path.exists(t):
            shutil.copy2(s, t)
AG.CELDAS.update(cel)
datos = {}
for c0, d0 in cel.items():
    U, O, R, faltan = AG.carga(c0, FA.DIAS)
    datos[c0] = dict(U=U, R=R, K=AV.claves(R), faltan=faltan)
U0, K0 = datos['P0']['U'], datos['P0']['K']
res = dict(nota='EXPLORATORIO: latencia 13-Nov (no vigente) en OLD_*; F3 E* con su latencia BASE; no decide', celdas={}, emparejado_P0={}, faltan={k: v['faltan'] for k, v in datos.items()})
for c0, x in datos.items():
    res['celdas'][c0] = {c: dict(diseno=FA.resumen(FA.tramo(x['U'], {k for k in x['K'] if k[1] == c}, c, FA.DISENO)), eval=FA.resumen(FA.tramo(x['U'], {k for k in x['K'] if k[1] == c}, c, FA.EVAL)),
                               todos=FA.resumen(FA.tramo(x['U'], {k for k in x['K'] if k[1] == c}, c, FA.DIAS)), por_dia=FA.por_dia(x['U'], {k for k in x['K'] if k[1] == c}, c)) for c in FA.MON}
    if c0 != 'P0':
        e = {}
        for c in FA.MON:
            Sb = {k for k in x['K'] if k[1] == c} & {k for k in K0 if k[1] == c}
            if Sb:
                rr = AV.metricas(x['U'], Sb, c); bb = AV.metricas(U0, Sb, c)
                e[c] = {k: AV.delta(rr, bb, k) for k in ('ev_lado', 'as_mkb1_sin_tick', 'as_mkm1_sin_tick')}
                m1 = FA.m30(x['U'], Sb, c, FA.DIAS); m0 = FA.m30(U0, Sb, c, FA.DIAS)
                e[c]['d_ev_inc_m30'] = (m1['ev_inc_m30'] - m0['ev_inc_m30']) if (m1 and m0 and m1['ev_inc_m30'] is not None and m0['ev_inc_m30'] is not None) else None
        res['emparejado_P0'][c0] = e
res['max_stat'] = {}
json.dump(res, open(FA.Z + 'f7_explora_viejas.json', 'w'), indent=1, default=lambda o: None if o != o else str(o)); print('OK')
