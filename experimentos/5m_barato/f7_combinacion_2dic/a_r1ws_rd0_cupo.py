#!/usr/bin/env python3
"""a_r1ws_rd0_cupo.py (3-Dic, engineer) -- PASO 0 de R-D: ¿cuantas altas puede bloquear el cupo? Solo MECANICA (0 EV, 0 sims, 0 PnL; no abre desenlaces). Lee SOLO la tabla de ordenes de cada celda/dia de F7 (6 dias DEV/EVAL 16,17,25,26,27,28-N).
El simulador (b_policy_sim.py:99, + tope por slug de f7_frec_k6r_v6.py) bloquea un alta SOLO si ocupados(t) >= MAXV (o n_ord >= MAXP, o, en la 1.a alta, mercados distintos activos >= MAXV) y NO deja traza de ello (return silencioso; hook_eventos solo
registra no_armar DESPUES del cupo). Por tanto el nº exacto de altas bloqueadas no esta en los datos; pero SI se acota con la ocupacion reconstruida de la tabla (rel > t, orden de creacion = indice):
  - max_ocupados < MAXV  => altas bloqueadas por cupo = 0 EXACTO (el test `ocupados>=MAXV` nunca fue cierto);
  - si no, cota superior = fraccion de altas colocadas con cupo_pre >= MAXV-1 y tiempo en cupo lleno (proxy; sin reintentos no logueados).
MAXV por celda: 8 si el nombre contiene 'c8' o '_c8' (F7_MAX_VIVAS=8), si no 5 (MAX_VIVAS del simulador); MAXP = 400. Criterio de la regla: bloqueo < 5 % => R-D no aplica.
Uso: python3 -I -B a_r1ws_rd0_cupo.py --glob 'RAIZ/*' [--dir DIR ...] --out salida.json"""
import argparse
import glob
import json
import os
import re
import sys

import numpy as np
import pandas as pd

sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
import a_r1ws_pura_tag as PT  # noqa: E402  (solo cupo_reconstruido; no importa bk_*)

DIAS = PT.DIAS_F7
MAXP = 400
UMBRAL = 0.05


def maxv_de(nombre):
    return 8 if re.search(r'(^|_)c8(_|$)', nombre) else 5


def tiempo_en_cupo_lleno(t, rel, maxv):
    """(ms con ocupados >= maxv, ms con ocupados >= 1) por barrido de eventos (+1 en t_dec, -1 en rel)."""
    ev = np.concatenate([np.stack([t, np.ones(len(t), np.int64)], 1), np.stack([rel, -np.ones(len(rel), np.int64)], 1)])
    ev = ev[np.lexsort((ev[:, 1], ev[:, 0]))]                       # misma marca: primero los -1
    c = np.cumsum(ev[:, 1]); dt = np.diff(ev[:, 0]); cc = c[:-1]
    return float(dt[cc >= maxv].sum()), float(dt[cc >= 1].sum())


def mide(R, maxv):
    R = R.reset_index(drop=True)
    cp, sp = PT.cupo_reconstruido(R)
    t = R.t_dec.values.astype(np.int64); rel = R.rel.values.astype(np.int64)
    lleno, activo = tiempo_en_cupo_lleno(t, rel, maxv)
    n_por_mercado = R.groupby('mid').n_ord.max() + 1
    alta0 = R.n_ord.values == 0
    return dict(ordenes=int(len(R)), max_ocupados=int(cp.max()) + 1, maxv=maxv, bloqueos_cupo_exactos_cero=bool(int(cp.max()) + 1 < maxv),
                altas_al_borde=int((cp >= maxv - 1).sum()), frac_altas_al_borde=float((cp >= maxv - 1).mean()),
                frac_tiempo_cupo_lleno=(lleno / activo if activo > 0 else None), max_ordenes_por_mercado=int(n_por_mercado.max()), maxp=MAXP, mercados_en_tope_maxp=int((n_por_mercado >= MAXP).sum()),
                slug_pre_max_1a_alta=int(sp.values[alta0].max()) if alta0.any() else 0, altas_slug_al_borde=int((sp.values[alta0] >= maxv).sum()))


def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument('--glob', default=None); ap.add_argument('--dir', action='append', default=[]); ap.add_argument('--out', required=True)
    ap.add_argument('--dia', action='append', default=None)
    a = ap.parse_args(argv)
    dias = a.dia or list(DIAS)
    PT.guarda_dias(dias)
    if any(d not in DIAS for d in dias):
        raise SystemExit('solo los 6 dias DEV/EVAL de F7 (fail-closed)')
    dirs = list(a.dir) + (sorted(glob.glob(a.glob)) if a.glob else [])
    res = {}; invalidas = []; sin = 0
    for dd in dirs:
        for d in dias:
            f = glob.glob(os.path.join(dd, '**', f'ordenes_*_base_{d}.pkl'), recursive=True)
            if len(f) != 1:
                sin += 1; continue
            try:
                R = pd.read_pickle(f[0]); res[f'{os.path.relpath(dd, os.path.dirname(dd.rstrip("/")))}|{d}'] = mide(R, maxv_de(os.path.basename(dd.rstrip('/'))))
            except Exception as e:  # noqa: BLE001 -- se cuenta como invalida, nunca como 0
                invalidas.append((dd, d, repr(e)[:120]))
    por_maxv = {}
    for k, v in res.items():
        por_maxv.setdefault(v['maxv'], []).append(v)
    agg = {}
    for mv, L in sorted(por_maxv.items()):
        agg[f'MAXV={mv}'] = dict(celdas_dia=len(L), con_bloqueo_exacto_cero=int(sum(x['bloqueos_cupo_exactos_cero'] for x in L)), max_ocupados_max=int(max(x['max_ocupados'] for x in L)),
                                 frac_altas_al_borde_max=float(max(x['frac_altas_al_borde'] for x in L)), frac_tiempo_cupo_lleno_max=float(max((x['frac_tiempo_cupo_lleno'] or 0) for x in L)),
                                 celdas_con_mercados_en_tope_maxp=int(sum(x['mercados_en_tope_maxp'] > 0 for x in L)), ordenes_total=int(sum(x['ordenes'] for x in L)))
    out = dict(job='a_r1ws_rd0_cupo_v1', regla='R-D paso 0: bloqueo <5 % => no aplica', umbral=UMBRAL, celdas_dia=len(res), sin_tabla=sin, invalidas=invalidas, agregado=agg, detalle=res,
               veredicto_mecanico=('NO_APLICA' if res and all(v['bloqueos_cupo_exactos_cero'] or v['frac_altas_al_borde'] < UMBRAL for v in res.values()) else 'REVISAR'))
    json.dump(out, open(a.out + '.tmp', 'w'), indent=1); os.replace(a.out + '.tmp', a.out)
    print(json.dumps(dict(agregado=agg, veredicto=out['veredicto_mecanico'], celdas_dia=len(res), sin_tabla=sin, invalidas=len(invalidas))))
    return 0


if __name__ == '__main__':
    sys.exit(main())
