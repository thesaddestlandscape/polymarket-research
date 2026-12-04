#!/usr/bin/env python3
"""Anexo T_STOP x ASENTAR de COMBOS_EXHAUSTIVOS_4dic (4-Dic, solo analisis, 0 ordenes).

Para cada moneda y cada variante (T_STOP 60/120/150/180 x ASENTAR 0/1, emuladas por filtro de unidades: ver
combos_exhaustivos_4dic.py) sobre las celdas DESPLEGABLE + P0C8 (universo PIEZAS, estaticas):
  - cuantas celdas tienen PnL > 0 y AS abs >= 0 (AS = sum A / sum C, ponderada por EUR) y cuantas ademas PnL > 0 todos los dias;
  - la mejor (max PnL s.a. AS >= 0) con PnL, AS, EV/EUR, rellenos, PnL y AS por dia;
  - LODO por dias con la variante FIJA (elige la celda en los dias de entrenamiento con AS >= 0, mide el dia de prueba) frente a P0C8 (T60) del mismo dia;
  - LODO con celda x variante libres (debe reproducir PIEZAS F1_estatica del JSON principal: control de coherencia).
Lee solo tabla_{c}.npz (pequenas). Salida: OUT/tvar_4dic.json. Uso: ulimit -v 3000000; nice -n 19 python3 -I -B este.py
"""
import hashlib
import json
import os
import sys
from datetime import datetime, timezone

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import combos_exhaustivos_4dic as CE  # noqa: E402

MON = ('xrp', 'eth', 'sol')


def tot(T, sel, v):
    return {m: T[m][sel, v].sum(-1) for m in ('P', 'A', 'C', 'R', 'COSTE')}          # (nSel, nD)


def elige(Pd, Ad, Cd, dm):
    P, A, C = Pd[:, dm].sum(1), Ad[:, dm].sum(1), Cd[:, dm].sum(1)
    ok = (C > 0) & (A >= -1e-9)
    if not ok.any():
        return None
    return int(np.argmax(np.where(ok, P, -np.inf)))


def analiza(c):
    T = CE.carga_tabla(c)
    cel = [str(x) for x in T['celdas']]
    var = [tuple(int(y) for y in v) for v in T['variantes']]
    dias = [str(x) for x in T['dias']]
    sel = np.array([i for i, n in enumerate(cel) if CE.familia(n)['clase'] in ('DESPLEGABLE', 'P0C8')])
    nom = [cel[i] for i in sel]
    i0 = nom.index('P0C8')
    nD = len(dias)
    base = tot(T, sel, 0)
    p0d = base['P'][i0]
    out = dict(moneda=c, dias=dias, n_celdas=len(sel), p0c8=dict(pnl=round(float(p0d.sum()), 2),
               as_abs=round(float(base['A'][i0].sum() / base['C'][i0].sum()), 4), pnl_por_dia=[round(float(x), 2) for x in p0d]), variantes={})
    pool = {m: [] for m in ('P', 'A', 'C')}
    pool_nom = []
    for v, (ts, asn) in enumerate(var):
        S = tot(T, sel, v)
        P, A, C, R, CO = (S[m].sum(1) for m in ('P', 'A', 'C', 'R', 'COSTE'))
        ok = (C > 0) & (A >= -1e-9) & (P > 0)
        tod = (S['P'] > 0).all(1)
        hs = [hashlib.sha1(b''.join(np.ascontiguousarray(T[m][sel[i], v]).tobytes() for m in ('P', 'A', 'C', 'R'))).hexdigest() for i in range(len(sel))]
        r = dict(t_stop=ts, asentar=asn, n_pnl_pos_as_ge0=int(ok.sum()), n_ademas_todos_dias_pos=int((ok & tod).sum()),
                 n_unicas_pnl_pos_as_ge0=len({hs[i] for i in np.nonzero(ok)[0]}), n_unicas_ademas_todos_dias_pos=len({hs[i] for i in np.nonzero(ok & tod)[0]}))
        okb = (C > 0) & (A >= -1e-9)
        if okb.any():
            b = int(np.argmax(np.where(okb, P, -np.inf)))
            r['mejor_as_ge0'] = dict(celda=nom[b], pnl=round(float(P[b]), 2), as_abs=round(float(A[b] / C[b]), 4),
                                     ev_eur=round(float(P[b] / CO[b]), 3) if CO[b] > 0 else None, rell=int(R[b]),
                                     pnl_por_dia=[round(float(x), 2) for x in S['P'][b]],
                                     as_por_dia=[(round(float(S['A'][b, d] / S['C'][b, d]), 4) if S['C'][b, d] > 0 else None) for d in range(nD)])
        fol, oa, oc, op, p0 = [], 0.0, 0.0, 0.0, 0.0
        for d in range(nD):
            dm = np.ones(nD, bool)
            dm[d] = False
            k = elige(S['P'], S['A'], S['C'], dm)
            p0 += float(p0d[d])
            if k is None:
                fol.append(dict(test=dias[d], eleccion=None))
                continue
            op += float(S['P'][k, d])
            oa += float(S['A'][k, d])
            oc += float(S['C'][k, d])
            fol.append(dict(test=dias[d], eleccion=nom[k], test_pnl=round(float(S['P'][k, d]), 2),
                            test_as=(round(float(S['A'][k, d] / S['C'][k, d]), 4) if S['C'][k, d] > 0 else None), p0c8_test_pnl=round(float(p0d[d]), 2)))
        r['lodo'] = dict(pliegues=fol, oos_pnl=round(op, 2), oos_as=(round(oa / oc, 4) if oc > 0 else None), p0c8_pnl=round(p0, 2))
        out['variantes'][f'T{ts}' + ('+ASENTAR' if asn else '')] = r
        for m in ('P', 'A', 'C'):
            pool[m].append(S[m])
        pool_nom += [n + (f'+T{ts}' if ts != 60 else '') + ('+ASENTAR' if asn else '') for n in nom]
    PP, AA, CC = (np.concatenate(pool[m], 0) for m in ('P', 'A', 'C'))
    fol, oa, oc, op = [], 0.0, 0.0, 0.0
    for d in range(nD):
        dm = np.ones(nD, bool)
        dm[d] = False
        k = elige(PP, AA, CC, dm)
        if k is None:
            fol.append(dict(test=dias[d], eleccion=None))
            continue
        op += float(PP[k, d])
        oa += float(AA[k, d])
        oc += float(CC[k, d])
        fol.append(dict(test=dias[d], eleccion=pool_nom[k], test_pnl=round(float(PP[k, d]), 2)))
    out['lodo_celda_x_variante_libres'] = dict(pliegues=fol, oos_pnl=round(op, 2), oos_as=(round(oa / oc, 4) if oc > 0 else None))
    # mecanismo: rellenos por tramo final (sin ASENTAR): [T-120,T-60) = T60-T120, [T-150,T-120) = T120-T150, [T-180,T-150) = T150-T180, por dia
    vi = {var[v]: v for v in range(len(var))}
    cands = ['P0C8', 'W1_K6R_on_G250h250_W0_c8']
    b120 = (out['variantes'].get('T120') or {}).get('mejor_as_ge0')
    if b120 and b120['celda'] not in cands:
        cands.append(b120['celda'])
    tram = []
    for n in cands:
        if n not in cel:
            continue
        i = cel.index(n)
        Pd = T['P'][i].sum(-1)
        Rd = T['R'][i].sum(-1)
        Ad = T['A'][i].sum(-1)
        Cd = T['C'][i].sum(-1)
        row = dict(celda=n)
        for lab, (a, b) in (('T60_T120', ((60, 0), (120, 0))), ('T120_T150', ((120, 0), (150, 0))), ('T150_T180', ((150, 0), (180, 0)))):
            va, vb = vi[a], vi[b]
            dC = float(Cd[va].sum() - Cd[vb].sum())
            row[lab] = dict(pnl_por_dia=[round(float(Pd[va, d] - Pd[vb, d]), 2) for d in range(nD)], rell_por_dia=[int(Rd[va, d] - Rd[vb, d]) for d in range(nD)],
                            as_abs=(round(float(Ad[va].sum() - Ad[vb].sum()) / dC, 4) if dC > 0 else None))
        tram.append(row)
    out['tramos_tardios'] = tram
    return out


def main():
    res = dict(tipo='COMBOS_EXHAUSTIVOS_TVAR_4dic', creado=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
               script_sha256=CE.sha256_fichero(os.path.abspath(__file__)) if hasattr(CE, 'sha256_fichero') else None,
               nota='emulacion por filtro de unidades (T_STOP: Tf > ts; ASENTAR: cota); NO es sim exacta; cupo/hilo compartidos no modelados',
               por_moneda={c: analiza(c) for c in MON})
    dst = os.path.join(CE.OUT, 'tvar_4dic.json')
    with open(dst + '.parcial', 'w') as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    os.replace(dst + '.parcial', dst)
    for c, r in res['por_moneda'].items():
        print(f"== {c} dias {r['dias']} P0C8 {r['p0c8']}")
        for k, x in r['variantes'].items():
            b = x.get('mejor_as_ge0') or {}
            lo = x['lodo']
            print(f"  {k:16s} n(P>0,AS>=0) {x['n_pnl_pos_as_ge0']:3d} ({x['n_ademas_todos_dias_pos']:3d}) unicas {x['n_unicas_pnl_pos_as_ge0']:3d} ({x['n_unicas_ademas_todos_dias_pos']:3d}) | mejor {b.get('celda', '-')[:48]:48s} "
                  f"pnl {b.get('pnl', float('nan')):+7.2f} as {b.get('as_abs', float('nan')):+.4f} ev {b.get('ev_eur')} rell {b.get('rell')} d {b.get('pnl_por_dia')} "
                  f"| LODO {lo['oos_pnl']:+7.2f} (p0 {lo['p0c8_pnl']:+.2f}) as {lo['oos_as']}")
        lo = r['lodo_celda_x_variante_libres']
        print(f"  LODO libre: {lo['oos_pnl']:+.2f} as {lo['oos_as']} :: " + ' | '.join(str(p.get('eleccion')) for p in lo['pliegues']))
    print('OK', dst)


if __name__ == '__main__':
    main()
