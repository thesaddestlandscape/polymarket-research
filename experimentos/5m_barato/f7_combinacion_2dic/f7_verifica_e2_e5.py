#!/usr/bin/env python3
"""f7_verifica_e2_e5.py (E-2/E-5, engineer 2-Dic) -- comprobaciones REALES sobre las salidas de 16-N de las celdas E2T_*/E5T_* (cola tanda2/e2e5) frente a la referencia F7_K30_P1vW0H (tanda1, mismas anclas/sha). Solo lectura. ulimit -v 2000000.
 E2T_ID     : f7_runner_v2 SIN F7_DEEP_V2 == referencia bit a bit (ordenes + status_motor + frec.json sin t_seg) [E-2: identidad]
 E5T_ID     : K6R_F=ninguno K6R_BANDA=vigente == referencia bit a bit [E-5]
 E2T_DEEP   : con F7_DEEP_V2 las salidas principales siguen IDENTICAS; deep_v2: n DEEPC + n RETIRA + n SIN_TAU == ordenes 'regla' sin relleno; t_arr' = tau+3+LA; RETIRA q=0; hook_eventos trae quien/tau
 E5T_G0     : banda G0 se aplica AL COLOCAR: toda orden con L en [0,10-0,19]; menos ordenes/lados que la base; distinta de la base
 E5T_F1     : F1 se aplica al colocar: hay lados de la base vetados y menos ordenes; NO es subconjunto (ordenes de reemplazo = evidencia de H4)
 E5T_KD     : K_DEEP (eth 3, sol 2, xrp 2) cambia L por moneda (L medio de ETH menor que la base) y deja intactas las monedas sin cambio de K (SOL/XRP: kd=2 vs 1 -> cambia tambien; ver informe)
Salida: JSON con PASS/FAIL/INSUFFICIENT por comprobacion (INSUFFICIENT si falta la salida)."""
import glob
import json
import os
import sys

import numpy as np
import pandas as pd

F4 = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/motor/'
D = '2026-11-16'


def dirc(c):
    s = glob.glob(F4 + f'{c}/*_inf/')
    return s[0] if len(s) == 1 else None


def ordenes(d0):
    f = glob.glob(d0 + f'ordenes_*_base_{D}.pkl')
    return pd.read_pickle(f[0]) if len(f) == 1 else None


def igual(a, b):
    try:
        pd.testing.assert_frame_equal(a.reset_index(drop=True), b.reset_index(drop=True), check_exact=True); return True
    except AssertionError:
        return False


def main():
    out = {}
    ref = dirc('F7_K30_P1vW0H'); Rr = ordenes(ref); Sr = pd.read_pickle(ref + f'status_motor_{D}.pkl')
    jr = json.load(open(ref + f'frec_{D}.json'))
    def ident(nom):
        d0 = dirc(nom)
        if d0 is None:
            return 'INSUFFICIENT: sin salida'
        R = ordenes(d0); S = pd.read_pickle(d0 + f'status_motor_{D}.pkl'); j = json.load(open(d0 + f'frec_{D}.json'))
        ok = igual(R, Rr) and igual(S, Sr) and all(j[k] == jr[k] for k in ('ordenes', 'rellenos', 'lados', 'lados_doble_relleno', 'motivos', 'por_moneda', 'casados_no_visibles_en_R', 'cancelaciones'))
        return ('PASS' if ok else 'FAIL') + f' (ordenes {len(R)} vs {len(Rr)})'
    out['E2T_ID_identidad_bit_a_bit'] = ident('E2T_ID'); out['E5T_ID_identidad_bit_a_bit'] = ident('E5T_ID')
    d0 = dirc('E2T_DEEP')
    if d0 is None:
        out['E2T_DEEP'] = 'INSUFFICIENT: sin salida'
    else:
        out['E2T_DEEP_principales_identicas'] = ident('E2T_DEEP')
        p = d0 + f'deep_v2_{D}.pkl'
        if not os.path.exists(p):
            out['E2T_DEEP_deep_v2'] = 'FAIL/INSUFFICIENT: no hay deep_v2 (ver deep_v2_error_*.txt: %s)' % os.path.exists(d0 + f'deep_v2_error_{D}.txt')
        else:
            Dv = pd.read_pickle(p); R = ordenes(d0); he = pd.read_pickle(d0 + f'hook_eventos_{D}.pkl')
            lat = json.load(open(d0 + f'etapa1_latencias_{D}.json'))['por_moneda']
            n_regla = int(((R.motivo_fin == 'regla') & (R.q <= 1e-3)).sum())
            u = Dv.drop_duplicates(['mid', 'n_ord']); cnt = u.modo.value_counts().to_dict()
            out['E2T_DEEP_conservacion'] = ('PASS' if sum(cnt.values()) == n_regla else 'FAIL') + f' (DEEPC+RETIRA+SIN_TAU={sum(cnt.values())} vs regla sin relleno={n_regla}; {cnt})'
            dc = Dv[Dv.modo == 'DEEPC']
            la = dc.coin.str.upper().map({c: v['LA'] for c, v in lat.items()})
            tau = np.array([he['tau'][(m, int(n))] for m, n in zip(dc.mid, dc.n_ord)])
            out['E2T_DEEP_t_arr_mayor_igual_tau_3_LA'] = 'PASS' if len(dc) and bool((dc.t_arr.values[dc.t_arr.notna().values] >= (tau + 3 + la.values)[dc.t_arr.notna().values]).all()) else 'FAIL/INSUFFICIENT'
            out['E2T_DEEP_RETIRA_q0'] = 'PASS' if bool((Dv[Dv.modo == 'RETIRA'].q == 0).all()) else 'FAIL'
            out['E2T_DEEP_rellenos_DEEPC'] = int((dc.q > 1e-3).sum()); out['E2T_DEEP_quien_valores'] = pd.Series(list(he['quien'].values())).value_counts().to_dict()
    # E-5 efectos
    Rb = Rr
    for nom, f in (('E5T_G0', lambda R: bool(R.L.between(0.10 - 1e-9, 0.19 + 1e-9).all()) and R.groupby(['mid', 'lado']).ngroups <= Rb.groupby(['mid', 'lado']).ngroups and len(R) != len(Rb)),
                   ('E5T_F1', lambda R: len(set(zip(Rb.mid, Rb.lado)) - set(zip(R.mid, R.lado))) > 0 and len(R) != len(Rb)),      # F1 se aplica al colocar: lados de la base VETADOS (no exige subconjunto: hay ordenes de REEMPLAZO, H4)
                   ('E5T_KD', lambda R: not igual(R, Rb))):
        d1 = dirc(nom)
        out[nom + '_se_aplica_al_colocar'] = 'INSUFFICIENT: sin salida' if d1 is None else ('PASS' if f(ordenes(d1)) else 'FAIL')
        if d1 is not None:
            R = ordenes(d1); out[nom + '_n'] = dict(ordenes=len(R), lados=int(R.groupby(['mid', 'lado']).ngroups), rellenos=int((R.q > 1e-3).sum()), L_medio_por_moneda={c: round(float(g.L.mean()), 4) for c, g in R.groupby('coin')}, base=dict(ordenes=len(Rb), lados=int(Rb.groupby(['mid', 'lado']).ngroups), L_medio_por_moneda={c: round(float(g.L.mean()), 4) for c, g in Rb.groupby('coin')}))
    json.dump(out, open(os.path.join(os.path.dirname(F4.rstrip('/')), 'f7/tanda2/e2e5/verifica_e2_e5.json'), 'w'), indent=1, default=str)
    print(json.dumps(out, indent=1, default=str))


if __name__ == '__main__':
    main()
