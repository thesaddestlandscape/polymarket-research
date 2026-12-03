#!/usr/bin/env python3
"""a_r1ws_pobl_c1.py (3-Dic, engineer; contrato C1, version 'sello rx + sensibilidad de reloj') -- recalcula A de la POBLACION (units2, 6 dias DEV/EVAL) con el bid 15m por RECEPCION (sa_ms2, q_t_rx; el forward original usaba sa_ms v1 = hora EXCHANGE) y sensibilidad
del instante de observacion tobs = ts_bloque - {0,2; 1; 2,4 (casado estimado); 4 (original)} s. Salida: EV (Σp/Σc) por A y dif A-no A, por moneda y dia, para cada tobs, + concordancia de la etiqueta A con la original.
LIMITE declarado: NO re-estampa cada fill con passT_v4 (hash log_index de su tx): eso exige el pipeline de la cinta (cierre_29nov/cinta) y se deja como PENDIENTE; aqui solo se acota la sensibilidad al reloj/instante. Solo lectura.
Uso: python3 -I -B a_r1ws_pobl_c1.py --out RUTA.json"""
import argparse
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import a_r1ws_filtro as AF  # noqa: E402

DIAS = ['2026-11-16', '2026-11-17', '2026-11-25', '2026-11-26', '2026-11-27', '2026-11-28']
OFFS = (0.2, 1.0, 2.4, 4.0)


def ev(x):
    c = x.c.sum()
    return float(x.p.sum() / c) if c > 0 else None


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); ap.add_argument('--units-out', default=None); a = ap.parse_args()
    res = dict(job='a_r1ws_pobl_c1', offs_s=OFFS, por_dia={}, por_moneda_tramo={})
    todo = []
    for d in DIAS:
        U = pd.read_csv(f'/root/polymarket-research-datalogs/sa_r1/units2_{d}.csv.gz'); U['act'] = U.act.str.lower(); P = AF.Prep.desde_dia(d)
        for off in OFFS:
            A = []
            for r in U.itertuples():
                b, _ = P.bid15(r.act, int(r.fin), r.lado_c, int((r.ts - off) * 1000))
                A.append(np.nan if b is None else float(round(b - r.pc, 6) <= 0.03 + 1e-9))
            U[f'A_rx_{off}'] = A
        todo.append(U)
    U = pd.concat(todo, ignore_index=True)
    orig = U.A.map({True: 1.0, False: 0.0})
    for off in OFFS:
        c = f'A_rx_{off}'; ok = U[c].notna() & orig.notna()
        res[f'concordancia_con_A_original_tobs{off}'] = float((U[c][ok] == orig[ok]).mean()); res[f'cobertura_tobs{off}'] = float(U[c].notna().mean())
    for off in ('orig',) + OFFS:
        col = orig if off == 'orig' else U[f'A_rx_{off}']
        for d, G in U.groupby('dia'):
            for c in ('eth', 'sol', 'xrp', 'todas'):
                X = G if c == 'todas' else G[G.act == c]
                m = col.loc[X.index]; a_ = X[m == 1.0]; n_ = X[m == 0.0]
                res['por_dia'].setdefault(f'{off}|{c}|{d}', dict(n_A=int(len(a_)), n_noA=int(len(n_)), ev_A=ev(a_), ev_noA=ev(n_), dif=(None if ev(a_) is None or ev(n_) is None else ev(a_) - ev(n_))))
        for tr, ds in (('DEV', DIAS[:3]), ('EVAL', DIAS[3:]), ('TODOS', DIAS)):
            for c in ('eth', 'sol', 'xrp', 'todas'):
                X = U[U.dia.isin(ds)] if c == 'todas' else U[U.dia.isin(ds) & (U.act == c)]
                m = col.loc[X.index]; a_ = X[m == 1.0]; n_ = X[m == 0.0]
                res['por_moneda_tramo'][f'{off}|{c}|{tr}'] = dict(n_A=int(len(a_)), n_noA=int(len(n_)), ev_A=ev(a_), ev_noA=ev(n_), dif=(None if ev(a_) is None or ev(n_) is None else ev(a_) - ev(n_)), pc_medio_A=float(a_.pc.mean()) if len(a_) else None, T_medio_A=float(a_['T'].mean()) if len(a_) else None)
    if a.units_out:
        U.to_pickle(a.units_out + '.tmp'); os.replace(a.units_out + '.tmp', a.units_out)     # unidades de la poblacion con A original y A_rx_<tobs> (perfil para el diagnostico)
    tmp = a.out + '.tmp'; json.dump(res, open(tmp, 'w'), indent=1); os.replace(tmp, a.out); print('OK', a.out)


if __name__ == '__main__':
    main()
