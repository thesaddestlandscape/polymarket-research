#!/usr/bin/env python3
"""a_r1ws_informe.py (3-Dic, engineer) -- renderiza el INFORME de capturabilidad A_R1ws a Markdown desde las salidas JSON de a_r1ws_agrega (brazos), a_r1ws_pobl_c1 (poblacion), a_r1ws_criba y el presupuesto. Solo formato: no calcula nada nuevo.
Uso: python3 -I -B a_r1ws_informe.py --agrega A.json --pobl P.json [--estatico S.json] --out INFORME.md --cabecera CAB.md --pie PIE.md"""
import argparse
import json


def f(v, nd=3, signo=True):
    if v is None:
        return 'n/d'
    return (f'{v:+.{nd}f}' if signo else f'{v:.{nd}f}')


def tabla_brazos(res, pobl, tr, coin_list=('eth', 'sol', 'xrp')):
    L = [f'| moneda | brazo | n U* | P(armar) | n rell | P(rell|arm) | EV|rell /EUR (rebate) | EV inc /lado | PnL EUR/dia | IC90 dias EV inc | sin2 | dif vs control (IC90 dias) |', '|---|---|---|---|---|---|---|---|---|---|---|---|']
    for c in coin_list:
        for n in res['resultado']:
            if n.startswith('_'):
                continue
            x = res['resultado'][n][c].get(tr)
            if not x or x.get('estado') == 'MISSING':
                L.append(f'| {c} | {n} | MISSING | | | | | | | | | |'); continue
            d = x.get('delta_ev_inc_vs_control')
            ds = '' if not d else f"{f(d['media'])} [{f(d['ic90'][0])};{f(d['ic90'][1])}] n={d['n_dias']}"
            L.append(f"| {c} | {n} | {x['n_ustar']} | {f(x['p_armar'],2,False)} | {x['n_rell']} | {f(x['p_rell_armado'],3,False)} | {f(x['ev_rell_eur'])} | {f(x['ev_inc_lado'])} | {f(x['pnl_dia'],2)} | [{f(x['ic90'][0])};{f(x['ic90'][1])}] | {f(x['sin2_ev_inc'])} | {ds} |")
        if pobl:
            for g in ('A', 'noA'):
                k = pobl['por_moneda_tramo'].get(f'orig|{c}|{tr}')
                if k:
                    L.append(f"| {c} | POBLACION {g} (sin fee) | | | {k['n_'+g]} | | {f(k['ev_'+g])} | | | | | dif A-noA {f(k['dif'])} |")
    return '\n'.join(L)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--agrega', nargs='+', required=True); ap.add_argument('--pobl'); ap.add_argument('--out', required=True); ap.add_argument('--cabecera'); ap.add_argument('--pie')
    a = ap.parse_args()
    pobl = json.load(open(a.pobl)) if a.pobl else None
    out = [open(a.cabecera).read()] if a.cabecera else []
    for p in a.agrega:
        res = json.load(open(p))
        out.append(f"## Brazos: {p.split('/')[-1]} (dias {','.join(res['dias'])}; faltan {res['resultado']['_faltan']}; PARTIAL excluido {res['resultado']['_partial_excluido']})")
        for tr in ('DEV', 'EVAL', 'TODOS'):
            if any(d in (['2026-11-16', '2026-11-17', '2026-11-25'] if tr == 'DEV' else ['2026-11-26', '2026-11-27', '2026-11-28'] if tr == 'EVAL' else res['dias']) for d in res['dias']):
                out.append(f'### Tramo {tr}\n' + tabla_brazos(res, pobl, tr))
    if a.pie:
        out.append(open(a.pie).read())
    open(a.out, 'w').write('\n\n'.join(out) + '\n'); print('OK', a.out)


if __name__ == '__main__':
    main()
