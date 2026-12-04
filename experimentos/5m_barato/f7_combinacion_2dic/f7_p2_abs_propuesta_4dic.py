#!/usr/bin/env python3
"""f7_p2_abs_propuesta_4dic.py (engineer 4-Dic) -- SOLO LECTURA, SIN LANZAR, no toca ningun fichero sellado. Propuesta de seleccion de pares P2 con criterio de cartera ABSOLUTO (Javi 4-Dic: AS absoluta de la combinacion >= 0, as_mkb1_st, no solo dAS vs P0).
Datos: TOTAL/B/agg posthoc R2_us / R2_resto (franja US 13-21Z | resto) de las celdas DISENO (3 dias; XRP 2: falta el 16-N). Por franja: pnl medio/dia y AS absoluta ponderada por lados_U. Par = (mitad US, mitad resto): pnl_dia = suma; as_abs = media de las dos AS
ponderada por lados_U. Es una aproximacion por franja con la MISMA ponderacion que `par()` de f7_camplio_p2 usa para d_as: la AS exacta de la cartera la da la simulacion pegada (f7_porventana). Uso: python3 f7_p2_abs_propuesta_4dic.py [OUT.json]"""
import json, os, sys, glob
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import f7_camplio as CA
import f7_camplio_p2 as P2
MON, DEV = P2.MON, P2.DEV

def franjas_abs(coin):
    dias = [d for d in DEV if os.path.exists(f'{CA.Z}/tanda2/TOTAL/B/agg/{coin}_{d}.json')]
    tmp = {'us': {}, 'resto': {}}
    for d in dias:
        ph = json.load(open(f'{CA.Z}/tanda2/TOTAL/B/agg/{coin}_{d}.json'))['posthoc']
        for nom, v in ph.items():
            if nom == 'P0': continue
            k3 = P2.partes(nom)
            if not k3: continue
            for k, fr in (('R2_us', 'us'), ('R2_resto', 'resto')):
                t = v['combos'][k][coin]['todos']
                if not t or not t.get('n_dias') or not t.get('lados_U'): continue
                tmp[fr].setdefault(k3, {})[d] = (t['pnl'], t.get('as_mkb1_st'), t['lados_U'])
    H = {'us': {}, 'resto': {}}
    for fr in H:
        for k3, pd_ in tmp[fr].items():
            if len(pd_) < len(dias): continue
            L = sum(x[2] for x in pd_.values()); a = [x for x in pd_.values() if x[1] is not None]
            H[fr][k3] = dict(pnl=sum(x[0] for x in pd_.values()) / len(pd_), as_abs=(sum(x[1] * x[2] for x in a) / sum(x[2] for x in a) if a else None), lados=L / len(pd_))
    return dias, H

def par(H, a, b):
    x, y = H['us'][a], H['resto'][b]
    ab = None if x['as_abs'] is None or y['as_abs'] is None else (x['as_abs'] * x['lados'] + y['as_abs'] * y['lados']) / (x['lados'] + y['lados'])
    return dict(us=list(a), resto=list(b), pnl_dia=round(x['pnl'] + y['pnl'], 3), as_abs_par=ab, as_abs_us=x['as_abs'], as_abs_resto=y['as_abs'], ruta='SIMULABLE_sellado' if a[2] == b[2] else 'NECESITA_CODIGO_BANDA(pwb)')

def main():
    out = {}
    for c in MON:
        dias, H = franjas_abs(c)
        us, rs = H['us'], H['resto']
        pares = [par(H, a, b) for a in us for b in rs if a != b and us[a]['pnl'] > 0 and rs[b]['pnl'] > 0]
        ok = sorted((p for p in pares if p['as_abs_par'] is not None and p['as_abs_par'] >= 0), key=lambda p: -p['pnl_dia'])
        nuc_us = max(us, key=lambda k: us[k]['pnl']); nuc_rs = max(rs, key=lambda k: rs[k]['pnl'])
        pie_us = [k for k in us if us[k]['as_abs'] is not None and us[k]['as_abs'] > 0 and us[k]['pnl'] > 0]; pie_rs = [k for k in rs if rs[k]['as_abs'] is not None and rs[k]['as_abs'] > 0 and rs[k]['pnl'] > 0]
        nuc_pie = []
        if pie_rs: nuc_pie.append(par(H, nuc_us, max(pie_rs, key=lambda k: rs[k]['pnl'])))
        if pie_us: nuc_pie.append(par(H, max(pie_us, key=lambda k: us[k]['pnl']), nuc_rs))
        out[c] = dict(dias=dias, celdas_us=len(us), celdas_resto=len(rs), nucleo_us=list(nuc_us), nucleo_resto=list(nuc_rs), nucleo_us_as_abs=us[nuc_us]['as_abs'], nucleo_resto_as_abs=rs[nuc_rs]['as_abs'],
                      n_mitades_us_as_pos=len(pie_us), n_mitades_resto_as_pos=len(pie_rs), n_pares_ev_pos=len(pares), n_pares_as_abs_ge0=len(ok), nucleo_mas_pieza=nuc_pie, top_pares_as_abs_ge0=ok[:10])
    return out

if __name__ == '__main__':
    o = main()
    for c, v in o.items():
        print(f"== {c} dias={v['dias']} mitades US {v['celdas_us']} resto {v['celdas_resto']} | nucleo US {v['nucleo_us']} AS_abs {v['nucleo_us_as_abs']:+.4f} | nucleo resto {v['nucleo_resto']} AS_abs {v['nucleo_resto_as_abs']:+.4f}")
        print(f"   mitades con AS_abs>0 y EV>0: US {v['n_mitades_us_as_pos']}, resto {v['n_mitades_resto_as_pos']}; pares EV>0: {v['n_pares_ev_pos']}; con AS_abs de par >=0: {v['n_pares_as_abs_ge0']}")
        for p in v['nucleo_mas_pieza'] + v['top_pares_as_abs_ge0'][:5]:
            print(f"   par US {p['us']} | resto {p['resto']} pnl/dia {p['pnl_dia']:+.1f} AS_abs par {p['as_abs_par']:+.4f} (us {p['as_abs_us']:+.4f}, resto {p['as_abs_resto']:+.4f}) {p['ruta']}")
    if len(sys.argv) > 1: json.dump(o, open(sys.argv[1], 'w'), indent=1)
