#!/usr/bin/env python3
"""ev_motor_29nov.py [--dias D...] -- EV de la politica K6 base simulada por el motor sobre la cinta V2+V3 (cierre_29nov/motor/ordenes_K6_base_DIA.pkl), por moneda: condicional (rellenos, q>0) por unidad y ponderado por EUROS (Sum pnl / Sum cost), incondicional por orden armada, y SIN LOS 2 MEJORES DIAS (por pnl). Dias = los de m4 (COMPLETE por moneda). IC90 por dias (t). Solo lee; DIAGNOSTICO: el motor no es exacto (0 filas propias de B)."""
import glob, json, math, os, sys, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tdist import t95
B = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/cierre_29nov/'; 


def ic(v):
    v = np.asarray(v, float); n = len(v)
    if n < 2: return None
    m = v.mean(); se = v.std(ddof=1) / math.sqrt(n); t = t95(n - 1)                # t exacta compartida (tdist.t95)
    return [float(m - t * se), float(m + t * se)]


def main():
    m4 = json.load(open(B + 'm4_por_moneda_v2v3.json')); out = {}
    for c in ('eth', 'sol', 'xrp'):
        dias = m4[c]['dias_elegibles']; R = pd.concat([pd.read_pickle(B + f'motor/ordenes_K6_base_{d}.pkl') for d in dias if os.path.exists(B + f'motor/ordenes_K6_base_{d}.pkl')], ignore_index=True)
        R = R[R.coin.astype(str).str.lower() == c]; f = R[R.q > 0]
        por = {}
        for d, x in R.groupby('dia'):
            xf = x[x.q > 0]; por[d] = dict(ordenes=int(len(x)), rellenos=int(len(xf)), cost=float(xf.cost.sum()), pnl=float(xf.pnl.sum()))
        mejores = sorted(por, key=lambda d: -por[d]['pnl'])[:2]; rest = {d: v for d, v in por.items() if d not in mejores}
        def ev(p): C = sum(v['cost'] for v in p.values()); P = sum(v['pnl'] for v in p.values()); return dict(pnl=P, cost=C, ev_por_eur=(P / C if C else None), rellenos=sum(v['rellenos'] for v in p.values()), ordenes=sum(v['ordenes'] for v in p.values()))
        dia_ev = [v['pnl'] / v['cost'] for v in por.values() if v['cost'] > 0]
        out[c] = dict(dias=sorted(por), todos=ev(por), sin_2_mejores_dias=ev(rest), mejores_dias=mejores, ev_por_unidad_media=(float((f.pnl / f.cost).mean()) if len(f) else None), incondicional_pnl_por_orden=(float(R.pnl.sum() / len(R)) if len(R) else None), ic90_dias_ev_eur=ic(dia_ev), por_dia=por)
    json.dump(out, open(B + 'ev_motor_v2v3.json', 'w'), indent=1, default=float)
    for c, r in out.items():
        t = r['todos']; s = r['sin_2_mejores_dias']; print(c, 'dias', len(r['dias']), 'rellenos', t['rellenos'], 'ordenes', t['ordenes'], 'PnL %.2f cost %.2f EV/EUR %s | sin2mejores %s rellenos %d | EV/unidad %s | incond/orden %s | IC90 dias %s' % (t['pnl'], t['cost'], None if t['ev_por_eur'] is None else round(t['ev_por_eur'], 4), None if s['ev_por_eur'] is None else round(s['ev_por_eur'], 4), s['rellenos'], r['ev_por_unidad_media'] and round(r['ev_por_unidad_media'], 4), r['incondicional_pnl_por_orden'] and round(r['incondicional_pnl_por_orden'], 5), r['ic90_dias_ev_eur']))


if __name__ == '__main__':
    main()
