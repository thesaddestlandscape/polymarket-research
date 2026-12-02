#!/usr/bin/env python3
"""f7_tabla.py RUTA.json [--posthoc] [--regimen] [--tramo diseno|eval|todos] -- tabla compacta (texto) del agregador F7. Solo lectura."""
import json
import sys


def f(x, n=3):
    return '   NA ' if x is None else (f'{x:+.{n}f}' if isinstance(x, (int, float)) else str(x))


NOTAS = ("NOTAS (2-Dic, agente de datos, CONTRATO_DATOS_2dic §Validacion m30 + PREREG_F7_ADENDA2): EV PRINCIPAL = DESENLACE (EUR-ponderado, sin 2 mejores dias, IC90 por dias) + EV incondicional por lado armado. "
         "m30/m120/cierre = DIAGNOSTICO de ranking/varianza (AMBER), NO EV (RED); libro invalido/cruzado imputado con el desenlace. Regimen ETH: INCONCLUSO (gap 26/27/28-N -0,06 mismo signo, t~-1,7). "
         "SOL: m30 subestima lo cobrado (+0,094, t~2,8) => no podar SOL por m30.")


def fila(nom, c, r, emp=None, ms=None):
    d, e, t = r.get('diseno'), r.get('eval'), r.get('todos')
    if t is None:
        return f'{nom:34s} {c} MISSING'
    ic = t.get('ic90_dias') or [None, None]
    pdia = r.get('por_dia') or {}
    pos = sum(1 for v in pdia.values() if v['pnl'] > 0)
    s = (f"{nom:30s} {c} DESENLACE inc DEV {f(d and d['ev_inc_lado'])} EVAL {f(e and e['ev_inc_lado'])} 6d {f(t['ev_inc_lado'])} [{f(ic[0],2)};{f(ic[1],2)}] sin2 {f(t['sin2'])} | rell€ {f(t['ev_rell_eur'])} sin2 {f(t.get('ev_rell_eur_sin2'))} "
         f"PnL {t['pnl']:+7.1f} rell/d {t['rell_dia']:5.1f} d+ {pos}/{len(pdia)} AS1 {f(t['as_mkb1_st'])}")
    m = t.get('m30') or {}
    if m:
        gaps = ' '.join(f"{dd[5:]}:{f(v.get('gap'), 2)}" for dd, v in sorted((m.get('por_dia') or {}).items()))
        s += f" || diag m30 (imp {m.get('n_imp')}) rell€ {f(m.get('ev_rell'))} gap res-m30 {gaps} media {f(m.get('gap_media'))} t {f(m.get('gap_t'), 1)}"
    for key in ('m120', 'mcie'):
        mm = t.get(key) or {}
        if mm:
            s += f" | {key} rell€ {f(mm.get('ev_rell'))} gap {f(mm.get('gap_media'))}"
    if emp:
        s += f" | dEV {f(emp.get('ev_lado'))} dAS {f(emp.get('as_mkb1_sin_tick'))}"
    if ms:
        s += f" p_ms {ms.get('p_max_stat'):.3f}"
    return s


def main():
    j = json.load(open(sys.argv[1])); ops = sys.argv[2:]
    print(NOTAS)
    for c in ('eth', 'sol', 'xrp'):
        print(f'==== {c.upper()} ====')
        for nom, r in j['celdas'].items():
            print(fila(nom, c, r[c], j['emparejado_P0'].get(nom, {}).get(c), j['max_stat'].get(f'{nom}|{c}')))
        if '--posthoc' in ops:
            for nom, v in j.get('posthoc', {}).items():
                for var, rr in v.items():
                    print(fila(f'{nom}:{var}', c, rr[c]))
        if '--meta' in ops and c == 'xrp':
            print('sha_anclas_por_celda:', j.get('sha_anclas_por_celda')); print('faltan:', j.get('faltan')); print('deep:', j.get('deep')); print('max_stat_familia:', j.get('max_stat_familia'))
        if '--regimen' in ops:
            for nom, v in j.get('regimen', {}).items():
                for var, rr in v.items():
                    if var.startswith('umbral'):
                        continue
                    print(fila(f'{nom}:{var}', c, rr[c]))


if __name__ == '__main__':
    main()
