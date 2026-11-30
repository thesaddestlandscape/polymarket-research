#!/usr/bin/env python3
"""une_desenlace.py (30-Nov, engineer; prereg B-DEC-K6V2-30NOV-v3 §5) -- une el DESENLACE OFICIAL a las simulaciones CIEGAS de los dias >=29-N (gana = NaN en el precinto) para la mirada UNICA.
CONTRATO:
  1. `abre_y_une` llama PRIMERO a `eval_prereg_b_k6v2.verifica_precinto` (sha de TODAS las raices del precinto contra sus manifests + FREEZE commiteado en git y ANTERIOR a la primera apertura registrada) y NO lee ningun gmap si aborta (PrecintoRoto, rc 3).
  2. Las sims de entrada DEBEN ser ciegas: si alguna fila trae `gana` != NaN => ABORT (la sim ya conocia el desenlace; no es la del precinto).
  3. gana = float(des == lado) con des de `sa_r1/gmap_DIA.json` (misma fuente y regla que capt.outcome del motor firmado: GM[mid] == lado). Mercado sin desenlace => NaN y contado (missing != 0); NUNCA se imputa.
  4. m5: la sim ciega deja NaN tanto 'sin dato L2' como 'la ventana acaba antes de t+5 s'; aqui se repone SOLO el segundo caso (cierre*1000 <= t_ex+5000 => m5 := gana), exactamente la regla de k6r_v2.extras().
Salida: (fills con gana/m5, cobertura por dia {n_unidades, n_con_desenlace, n_sin_desenlace}). No calcula EV ni imprime resultados."""
import json, os, sys
import numpy as np
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
GMAP_DIR = '/root/polymarket-research-datalogs/sa_r1'


def carga_gmap(dia, gmap_dir=GMAP_DIR):
    """{mid(str): 'YES'|'NO'} del dia; solo des in (YES, NO) (como capt.py). Falta el fichero => SystemExit (no se une nada a ciegas)."""
    p = os.path.join(gmap_dir, f'gmap_{dia}.json')
    if not os.path.exists(p): raise SystemExit(f'ABORT une_desenlace: falta {p} (missing != 0)')
    return {str(v['id']): v['des'] for v in json.load(open(p)).values() if v.get('des') in ('YES', 'NO')}


def une(fills, gmaps):
    """Pura. fills: DataFrame (dia, mid, lado, cierre, t_ex, m5, gana=NaN...). gmaps: {dia: {mid: des}}. -> (fills_con_desenlace, cobertura)."""
    if len(fills) and fills['gana'].notna().any(): raise SystemExit('ABORT une_desenlace: la sim de entrada YA trae desenlace (no es ciega)')
    F = fills.copy(); cob = {}
    g = np.full(len(F), np.nan)
    for i, (d, m, l) in enumerate(zip(F['dia'], F['mid'], F['lado'])):
        des = gmaps.get(d, {}).get(str(m))
        if des is not None: g[i] = float(des == l)
    F['gana'] = g
    fin_antes = (F['cierre'].astype(float) * 1000 <= F['t_ex'].astype(float) + 5000) & F['m5'].isna()
    F.loc[fin_antes, 'm5'] = F.loc[fin_antes, 'gana']                  # NaN si ademas no hay desenlace: nunca 0
    for d, x in F.groupby('dia'):
        cob[d] = dict(n_unidades=int(len(x)), n_con_desenlace=int(x['gana'].notna().sum()), n_sin_desenlace=int(x['gana'].isna().sum()))
    return F, cob


def abre_y_une(sims, dias, freeze_path, aperturas_log, manifests_dir, raices, gmap_dir=GMAP_DIR):
    """sims: {variante: DataFrame fills ciego}. Verifica el precinto (y registra la apertura) ANTES de leer ningun desenlace. -> ({variante: fills}, cobertura)."""
    import eval_prereg_b_k6v2 as E
    E.verifica_precinto(dias, None, manifests_dir, freeze_path, aperturas_log, raices=raices)       # aborta (PrecintoRoto) antes de tocar los gmaps
    gmaps = {d: carga_gmap(d, gmap_dir) for d in dias}
    out, cob = {}, {}
    for v, f in sims.items(): out[v], cob[v] = une(f, gmaps)
    return out, cob
