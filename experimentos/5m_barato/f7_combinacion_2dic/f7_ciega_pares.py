#!/usr/bin/env python3
"""f7_ciega_pares.py (engineer 3-Dic) -- salida PAREADA por mercado-lado de la ciega (lista para el delta pareado y f7_k_sin_signo.py). 0 desenlace: las sims ciegas llevan gana=NaN (K6R_SIN_DESENLACE); el desenlace se une SOLO en la mirada unica (une_desenlace(..., mirada_unica=True)).
construye(dia, celdas{nombre: ruta ordenes_*_base_DIA.pkl}, validas{moneda: bool}) -> DataFrame una fila por (mid, coin, lado) = union de las celdas; por celda: n_ord, size, q, cost, pres_<celda> (la celda tiene alguna orden en esa clave). Ausencia de orden = 0 ordenes (la celda corrio el dia entero); moneda-dia INVALIDA (cobertura) se excluye, no se rellena.
Unidad de cada orden: pnl = q*gana - cost (sin fee; comprobado 16-N, |err| 1e-15). Fee: aplicar aguas abajo con bk_fee por mercado/fecha igual que f7_agrega_v2 (no se hace aqui)."""
import sys, json, numpy as np, pandas as pd
NEED = ['mid', 'coin', 'lado', 'size', 'q', 'cost', 'n_ord', 'k', 'fin']
def _carga(p):
    R = pd.read_pickle(p); falt = [c for c in NEED if c not in R.columns]
    if falt: raise ValueError(f'{p}: columnas ausentes {falt}')
    if R.duplicated(['mid', 'k', 'n_ord']).any(): raise ValueError(f'{p}: duplicados (mid,k,n_ord)')
    return R
def construye(dia, celdas, validas):
    partes = []
    for nom, p in celdas.items():
        R = _carga(p); R = R[R.coin.str.lower().map(lambda c: bool(validas.get(c, False)))]
        g = R.groupby(['mid', 'coin', 'lado']).agg(n_ord=('n_ord', 'size'), size=('size', 'sum'), q=('q', 'sum'), cost=('cost', 'sum'), fin=('fin', 'first')).reset_index()
        g.columns = ['mid', 'coin', 'lado'] + [f'{c}__{nom}' for c in ('n_ord', 'size', 'q', 'cost', 'fin')]; partes.append(g)
    T = partes[0]
    for g in partes[1:]: T = T.merge(g, on=['mid', 'coin', 'lado'], how='outer')
    T['fin'] = T[[f'fin__{n}' for n in celdas]].bfill(axis=1).iloc[:, 0]; T = T.drop(columns=[f'fin__{n}' for n in celdas])
    for nom in celdas:
        T[f'pres__{nom}'] = T[f'n_ord__{nom}'].notna()
        for c in ('n_ord', 'size', 'q', 'cost'): T[f'{c}__{nom}'] = T[f'{c}__{nom}'].fillna(0.0)
    T.insert(0, 'dia', dia); return T
def une_desenlace(T, gana_por_mid_lado, celdas, mirada_unica=False):
    """gana_por_mid_lado: {(mid, lado): 0/1} OFICIAL. Solo con mirada_unica=True (precinto). Falta de desenlace => pnl NaN (missing != 0)."""
    if not mirada_unica: raise PermissionError('el desenlace de los dias ciegos solo se une en la mirada unica')
    T = T.copy(); g = pd.Series([gana_por_mid_lado.get((m, l), np.nan) for m, l in zip(T.mid, T.lado)], index=T.index); T['gana'] = g
    for nom in celdas: T[f'pnl__{nom}'] = T[f'q__{nom}'] * g - T[f'cost__{nom}']
    return T
def dia_completo(dia, cola, hechas, motor, celdas, sha_cartera, codigo=None):
    """(4) pares SOLO si las 3 lineas de cola del dia estan en hechas.txt Y, por celda, EXACTAMENTE UNA carpeta *_inf es valida para la corrida ACTUAL: frec_DIA.json con bloque `ciega` (cartera == la actual y sha del codigo actual; ver
    f7_ciega_guardas.frec_cartera_ok) + f7_modulos_DIA.json, ambos no mas viejos que el pickle de ordenes. Las carpetas viejas/de otra corrida se RECHAZAN (no cuentan). -> (ok, motivos, {celda: pickle})."""
    import glob, os
    import f7_ciega_guardas as G
    norm = lambda l: ' '.join(l.split())
    L = [norm(l) for l in open(cola) if l.strip() and not l.startswith('#') and norm(l).split()[1] == dia]; H = {norm(l) for l in open(hechas)} if os.path.exists(hechas) else set(); mot = []; cmap = {}
    if sorted(l.split()[0] for l in L) != sorted(celdas): mot.append(f'cola del dia {dia} no tiene exactamente las celdas {sorted(celdas)}')
    mot += [f'sin HECHA en hechas.txt: {l.split()[0]}' for l in L if l not in H]
    jobsha = {l.split()[0]: G.sha_job(l) for l in L}
    for c in celdas:
        val = []
        for pk in sorted(glob.glob(f'{motor}/{c}/*_inf/ordenes_*_base_{dia}.pkl')):
            d = os.path.dirname(pk); fr, mo = os.path.join(d, f'frec_{dia}.json'), os.path.join(d, f'f7_modulos_{dia}.json')
            if os.path.isfile(fr) and os.path.isfile(mo) and os.path.getmtime(fr) >= os.path.getmtime(pk) and os.path.getmtime(mo) >= os.path.getmtime(pk) and G.frec_cartera_ok(fr, sha_cartera, codigo, jobsha.get(c, '')): val.append(pk)
        if len(val) != 1: mot.append(f'{c}: {len(val)} carpetas validas para la corrida actual (se exige 1; las viejas/otra cartera/otro codigo se rechazan)')
        else: cmap[c] = val[0]
    return (not mot), mot, cmap
if __name__ == '__main__':      # f7_ciega_pares.py DIA PREFLIGHT.json MOTOR_DIR OUT.pkl COLA HECHAS CARTERA CELDA...
    dia, pf, motor, out, cola, hechas, cartera, *cel = sys.argv[1:]; inf = json.load(open(pf))
    import f7_ciega_guardas as G; okc, mc, shc = G.cartera_ok(cartera)
    if not okc: raise SystemExit(f'cartera no valida: {mc}')
    ok, mot, cmap = dia_completo(dia, cola, hechas, motor, cel, shc)
    if not ok: raise SystemExit(f'{dia}: dia NO completo, pares no generados: {mot}')
    val = {m: v['ok'] for m, v in inf['dias'][dia].items()}
    T = construye(dia, cmap, val); T['no_bit_a_bit'] = dia in inf.get('no_bit_a_bit', []); T.to_pickle(out + '.tmp'); import os; os.replace(out + '.tmp', out); print(dia, len(T), 'mercado-lado-moneda', {m: int((T.coin.str.lower() == m).sum()) for m in val})
