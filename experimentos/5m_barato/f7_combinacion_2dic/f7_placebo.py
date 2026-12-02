#!/usr/bin/env python3
"""f7_placebo.py CELDA --out JSON -- (F7 2-Dic) contraste vs PLACEBO PC (bk_f4_pcp_pl2: desplaza SOLO G250/HOLD; Calma/V5/V6 intactas; misma latencia PCP) de una celda F7.
Placebos: f4/motor/PC<CELDA>_s<i>/*_inf (s0 = identidad, NO entra en p). Por moneda, sobre los DIAS COMUNES (con lados armados) a la celda y a todas las semillas s>=1:
d = celda - P0 (mismos lados) en ev_lado, as_mkb1_sin_tick, as_mkm1_sin_tick y EV_m30 incondicional (ADENDA1); p = (1 + #{semilla con d >= d_real}) / (1 + n) (metodo del engineer; mayor = mejor).
Identidades: s0 == celda (16-N) y F7_K0_P1vW0H == ENG_P1vW0H_sup (16-N). Solo lectura; imprime tabla MD."""
import sys, os, glob, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f7_agrega as FA
AG, AV = FA.AG, FA.AV
MET = ('ev_lado', 'as_mkb1_sin_tick', 'as_mkm1_sin_tick', 'ev_inc_m30')


def main():
    real = sys.argv[1]; out = sys.argv[sys.argv.index('--out') + 1]
    cel = FA.registra()
    pcs = {}
    for d in sorted(glob.glob(FA.F4 + f'motor/PC{real}_s*')):
        s = sorted(glob.glob(d + '/*_inf'))
        if len(s) == 1:
            pcs[os.path.basename(d)] = s[0] + '/'
    allc = {k: cel[k] for k in ('P0', real, 'F7_K0_P1vW0H', 'ENG_P1vW0H_sup') if k in cel}; allc.update(pcs)
    AG.CELDAS.update(allc)
    datos = {}
    for c0 in allc:
        U, O, R, faltan = AG.carga(c0, FA.DIAS)
        datos[c0] = dict(U=U, K=AV.claves(R))
    res = dict(celda=real, semillas=[], por_moneda={}, identidades={})
    if real in datos:
        U0, K0 = datos['P0']['U'], datos['P0']['K']
        sem = [k for k in pcs if not k.endswith('_s0')]; res['semillas'] = sem
        for c in FA.MON:
            dias = {k[0] for k in datos[real]['K'] if k[1] == c}
            for s in sem:
                dias &= {k[0] for k in datos[s]['K'] if k[1] == c}
            dias = sorted(dias)

            def dmet(c0):
                x = datos[c0]
                Sb = {k for k in x['K'] if k[1] == c and k[0] in dias} & {k for k in K0 if k[1] == c and k[0] in dias}
                if not Sb:
                    return None
                rr = AV.metricas(x['U'], Sb, c); bb = AV.metricas(U0, Sb, c)
                r = {k: AV.delta(rr, bb, k) for k in MET[:3]}
                m1 = FA.m30(x['U'], Sb, c, dias); m0 = FA.m30(U0, Sb, c, dias)
                r['ev_inc_m30'] = (m1['ev_inc_m30'] - m0['ev_inc_m30']) if (m1 and m0 and m1.get('ev_inc_m30') is not None and m0.get('ev_inc_m30') is not None) else None
                r['lados'] = len(Sb)
                return r
            dr = dmet(real) if dias else None; dp = {s: dmet(s) for s in sem} if dias else {}
            pm = {}
            for k in MET:
                v = [dp[s][k] for s in sem if dp.get(s) and dp[s].get(k) is not None]
                if dr and dr.get(k) is not None and v:
                    pm[k] = dict(real=dr[k], max_placebo=max(v), media_placebo=float(np.mean(v)), n=len(v), p=(1 + sum(1 for x in v if x >= dr[k])) / (1 + len(v)))
            res['por_moneda'][c] = dict(dias=dias, real=dr, p=pm)
    for a_, b_ in ((real, f'PC{real}_s0'), ('F7_K0_P1vW0H', 'ENG_P1vW0H_sup')):
        if a_ in datos and b_ in datos:
            ua, ub = datos[a_]['U'], datos[b_]['U']
            ua = ua[ua.dia == '2026-11-16'] if len(ua) else ua; ub = ub[ub.dia == '2026-11-16'] if len(ub) else ub
            ka = {k for k in datos[a_]['K'] if k[0] == '2026-11-16'}; kb = {k for k in datos[b_]['K'] if k[0] == '2026-11-16'}
            res['identidades'][f'{a_}=={b_}@16-N'] = dict(lados=[len(ka), len(kb)], rellenos=[int(len(ua)), int(len(ub))], q=[round(float(ua.q.sum()), 3) if len(ua) else 0.0, round(float(ub.q.sum()), 3) if len(ub) else 0.0],
                                                         iguales=bool(len(ka) == len(kb) and len(ua) == len(ub) and (not len(ua) or abs(float(ua.q.sum()) - float(ub.q.sum())) < 1e-6)))
    json.dump(res, open(out, 'w'), indent=1, default=lambda o: None if o != o else str(o))
    print(f"| {real} vs placebo PC ({len(res['semillas'])} semillas) | metrica | d_real vs P0 | max placebo | p |"); print('|---|---|---|---|---|')
    for c, v in res['por_moneda'].items():
        for k, x in v['p'].items():
            print(f"| {c} ({len(v['dias'])} d) | {k} | {x['real']:+.4f} | {x['max_placebo']:+.4f} | {x['p']:.3f} |")
    print(); print('Identidades 16-N:', json.dumps(res['identidades']))
    return 0


if __name__ == '__main__':
    sys.exit(main())
