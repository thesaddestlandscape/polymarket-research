#!/usr/bin/env python3
"""f7_informe_condiciones.py (engineer, 3-Dic) -- INFORME APARTE que resuelve las 3 condiciones AMBER de CONTRATO_DATOS_BC_3dic.md sobre las salidas de C.
SOLO LECTURA de: TOTAL/C/finalistas_C.json, TOTAL/C/decide_<coin>.json (+BLOCKED_<coin>), units/<celda>_<dia>.pkl (cache de unidades ya simuladas) y sa_ms2 (top del libro, solo para markouts).
NO re-simula, NO edita nada sellado, NO escribe fuera de --out. Importa (sin modificar) f7_agrega_v2 para usar EXACTAMENTE la misma metrica que decide (V.metrica, V.dias_req, AG.pnl_u).

Que produce, por moneda (finalista sup + gemela INF + P0C8) y cartera:
 a) cifras CON todos los dias, SIN los dias de --excluir (def. 2026-11-28, EVAL con captura ~0,5) y SOLO esos dias (marcado, informativo); sensibilidad RX_EX = 20/28/38 ms y por epoca medida (r1_dia::c_epoca) .
    RX_EX solo entra en los markouts post-simulacion (mkb/mkm de bk_frec_markout.unidades: t_rx = tf + RX_EX + h); el relleno, el PnL (resolucion) y el EV NO dependen de RX_EX
    (f7_runner_v6/f7_frec_k6r_v6 no lo referencian) => se recalcula SOLO el AS sobre las unidades ya simuladas (sin re-simular). Se valida que a RX=20 el recalculo reproduce los mk de la cache.
 b) concentracion de wallet = "NO MEDIDA"; INVERSION por lado (reglas de seleccion de la celda frente a su inversa y a placebo, misma unidad 1.er relleno mercado-lado);
    EV por lado de U* (incondicional), EV por unidad rellena y ponderado por EUR (condicional), tasa de no-relleno, IC90 por dias, sin los 2 mejores dias.
 c) moneda sin finalista / con <3 dias DISENO validos o <3 dias validos = "SIN POTENCIA": sin cifras de EV (nunca 0) y fuera de la cartera.
Exit: 0 COMPLETE, 2 PARTIAL/FAILED (alguna moneda con FALLO/BLOCKED o inconsistencia con decide), 3 entrada global ausente.
Uso: python3 -I -B f7_informe_condiciones.py --w <.../tanda2/TOTAL> --out <dir> [--excluir 2026-11-28] [--telegram]
L1a/L2/L3 (f7_l123.py) NO corren aqui: son un paso propio de f7_espera_informe.sh tras el rc del informe (su propio cron_pesado/timeout; nunca cambia el aviso del informe).
Smoke (solo celdas ya existentes, sin decide): --smoke --p0 P0 --sin-gemela (exige W/C/finalistas_C.json sintetico)."""
import argparse
import glob
import hashlib
import json
import math
import os
import sys
import time

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import f7_agrega_v2 as V  # noqa: E402

AG, AV, MK, FA = V.AG, V.AV, V.MK, V.FA
R1DIR = '/mnt/HC_Volume_106538179/datalogs_auto/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/'
RX_SENS = (20, 28, 38)
SEED = 20261203
NPERM = 2000
MIN_DIAS_DEV = 3
MIN_DIAS_TOT = 3
MIN_N_INV = 20
NO_MEDIDA = 'NO MEDIDA'
SIN_POT = 'SIN POTENCIA'


class Falta(Exception):
    pass


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]


def limpia(o):
    if isinstance(o, dict):
        return {str(k): limpia(v) for k, v in o.items()}
    if isinstance(o, (list, tuple, set)):
        return [limpia(v) for v in o]
    if isinstance(o, (np.floating, float)):
        return None if (o != o or math.isinf(o)) else float(o)
    if isinstance(o, np.integer):
        return int(o)
    if isinstance(o, np.bool_):
        return bool(o)
    return o


# ------------------------------------------------------------------ entradas
def carga_celda(celda, dias, c):
    """Cache de unidades YA simuladas (solo lectura). Falta algun dia => Falta (fail-loud). -> dict(U, K)."""
    Us, Rs = [], []
    for d in dias:
        p = f'{FA.Z}units/{celda}_{d}.pkl'
        if not os.path.exists(p):
            raise Falta(f'sin cache de unidades {celda} {d} ({p})')
        U, _meta, R = pd.read_pickle(p)
        Us.append(U); Rs.append(R.assign(dia=d))
    U = pd.concat(Us, ignore_index=True); R = pd.concat(Rs, ignore_index=True)
    U['coin'] = U.coin.astype(str).str.lower(); R['coin'] = R.coin.astype(str).str.lower()
    U = U[(U.coin == c) & np.array([(c, d) not in MK.PARTIAL for d in U.dia], bool)].reset_index(drop=True)
    K = {k for k in AV.claves(R) if k[1] == c and (c, k[0]) not in MK.PARTIAL}
    return dict(U=U, K=K)


def cobertura_dias(dias):
    """filas_q y c_epoca por dia de ms2ref/r1_dia; dia marcado parcial si filas_q < 0,75 x mediana del resto (dato, no fecha fija). Ausente => NO MEDIDA."""
    out = {}
    for d in dias:
        p = f'{R1DIR}r1_dia_{d}.json'
        try:
            j = json.load(open(p)); out[d] = dict(filas_q=j.get('filas_q'), c_epoca=j.get('c_epoca'))
        except Exception as e:
            out[d] = dict(filas_q=None, c_epoca=None, error=f'{type(e).__name__}: {e}')
    for d in dias:
        otros = [out[x]['filas_q'] for x in dias if x != d and out[x]['filas_q']]
        fq = out[d]['filas_q']
        out[d]['ratio_vs_mediana'] = (fq / float(np.median(otros)) if (fq and len(otros) >= 3) else None)
        out[d]['captura_parcial'] = (out[d]['ratio_vs_mediana'] < 0.75) if out[d]['ratio_vs_mediana'] is not None else NO_MEDIDA
    return out


# ------------------------------------------------------------------ metricas
def stats(cell, Ustar, c, dias):
    m = V.metrica(cell['U'], cell['K'], Ustar, c, dias)
    ds = m['dias']
    Sd = {k for k in cell['K'] if k[0] in ds and k[1] == c}
    Uc = AV.sub_u(cell['U'][cell['U'].dia.isin(ds)], Sd, c) if len(cell['U']) else cell['U']
    Ug = Uc[Uc.gana.notna()] if len(Uc) else Uc
    cost = float((Ug.q * Ug.L).sum()) if len(Ug) else 0.0
    nres = int(len(Ug))
    m = dict(m)
    m['n_rell_resueltos'] = nres
    m['n_rell_sin_desenlace'] = int(len(Uc) - nres)
    m['coste_eur'] = cost
    m['ev_cond_unidad'] = (m['pnl'] / nres) if nres else None
    m['ev_cond_eur'] = (m['pnl'] / cost) if cost > 0 else None
    m['tasa_no_relleno_armado'] = (1.0 - m['p_rell_armado']) if m['p_rell_armado'] is not None else None
    m['tasa_no_armado_U'] = (1.0 - m['p_armar']) if m['p_armar'] is not None else None
    m['sin2'] = m['sin2'] if m['sin2'] is not None else 'NO_CALCULABLE (<4 dias)'
    return m


def escenario(cells, Ustar, c, dias):
    """cells = dict(sup, inf|None, P0). Todas las cifras de un subconjunto de dias."""
    out = {nm: stats(x, Ustar, c, dias) for nm, x in cells.items() if x is not None}
    s, p0 = out['sup'], out['P0']
    dd = {d: s['ev_por_dia'][d] - p0['ev_por_dia'][d] for d in s['ev_por_dia'] if d in p0['ev_por_dia']}
    ic = AG.ic_dias(list(dd.values()))
    ap = V.as_emparejado(cells['sup']['U'], cells['P0']['U'], c, dias)
    out['delta_sup_vs_P0'] = dict(d_ev_inc=(None if s['ev_inc'] is None or p0['ev_inc'] is None else s['ev_inc'] - p0['ev_inc']), d_pnl=s['pnl'] - p0['pnl'], d_ev_por_fecha=dd,
                                  dias_pos=sum(1 for v in dd.values() if v > 0), ic90_d_ev_dias=[ic[1], ic[2]], as_emparejado=ap,
                                  d_as_mkb1_st=(None if ap['celda'] is None or ap['p0'] is None else ap['celda'] - ap['p0']))
    return out


# ------------------------------------------------------------------ RX_EX: solo markouts
def recalcula_mk(cells, c, dias, rxs):
    """Recalcula mkb/mkm {1,5,30} s de las unidades YA simuladas con t_rx = tf + RX por dia (rxs: {clave: {dia: rx_ms|None}}). -> {clave: {celda: DataFrame U con mk recalculados}}.
    Mismo calculo que bk_frec_markout.unidades (bid_en/mid_en sobre el top sa_ms2 por recepcion). Dia sin RX (None) => mk NaN (missing, no 0)."""
    cols = [f'mk{t}{h}' for t in ('b', 'm') for h in (1, 5, 30)]
    acc = {rk: {nm: {col: np.full(len(x['U']), np.nan) for col in cols} for nm, x in cells.items() if x is not None} for rk in rxs}
    for d in dias:
        ks = set()
        for x in cells.values():
            if x is not None and len(x['U']):
                ks |= {int(k) for k in x['U'].loc[x['U'].dia == d, 'k'].dropna()}
        if not ks:
            continue
        top = MK.carga_top(d, ks)
        for nm, x in cells.items():
            if x is None:
                continue
            U = x['U']; idx = np.flatnonzero(U.dia.values == d)
            tf, kk, L, fin = U.tf.values.astype(float), U.k.values, U.L.values.astype(float), U.fin.values.astype(float)
            for i in idx:
                if not (tf[i] == tf[i]):
                    continue
                tp = top.get(int(kk[i]))
                for rk, rxd in rxs.items():
                    rx = rxd.get(d)
                    if rx is None:
                        continue
                    for h in (1, 5, 30):
                        th = tf[i] + rx + h * 1000.0
                        if th >= fin[i] * 1000.0:
                            continue
                        bh, _ = MK.bid_en(tp, th); mh, _ = MK.mid_en(tp, th)
                        if bh == bh:
                            acc[rk][nm][f'mkb{h}'][i] = bh - L[i]
                        if mh == mh:
                            acc[rk][nm][f'mkm{h}'][i] = mh - L[i]
        del top
    return {rk: {nm: cells[nm]['U'].assign(**acc[rk][nm]) for nm in acc[rk]} for rk in rxs}, acc


def valida_rx20(cells, acc20):
    """A RX=20 uniforme el recalculo debe reproducir los mk de la cache (para los dias con RX=20 la cache se hizo con RX_EX_MS=20): comprobacion de integridad del recalculo."""
    bad = {}
    for nm, cols in acc20.items():
        U = cells[nm]['U']
        for col, v in cols.items():
            ref = U[col].values.astype(float)
            ok = np.all((np.isnan(ref) == np.isnan(v)) & np.where(np.isnan(ref), True, np.abs(np.nan_to_num(ref) - np.nan_to_num(v)) < 1e-9))
            if not ok:
                bad[f'{nm}.{col}'] = int(np.sum(~((np.isnan(ref) == np.isnan(v)) & np.where(np.isnan(ref), True, np.abs(np.nan_to_num(ref) - np.nan_to_num(v)) < 1e-9))))
    return bad


def sens_rx(cells, Ustar, c, dias, subsets, rxs, Urx):
    """AS (EUR-pond., con tick) de la celda y P0 + d_as emparejado, por subconjunto de dias y clave RX. El EV NO cambia con RX (se publica el EV de control para demostrarlo)."""
    out = {}
    for sk, ds in subsets.items():
        o = {}
        for rk in rxs:
            cs = {nm: dict(U=Urx[rk][nm], K=cells[nm]['K']) for nm in Urx[rk]}
            ms = V.metrica(cs['sup']['U'], cs['sup']['K'], Ustar, c, ds); m0 = V.metrica(cs['P0']['U'], cs['P0']['K'], Ustar, c, ds)
            ap = V.as_emparejado(cs['sup']['U'], cs['P0']['U'], c, ds)
            o[rk] = dict(as_mkb1_sup=ms['as_mkb1_st'], as_mkm1_sup=ms['as_mkm1_st'], as_mkb1_P0=m0['as_mkb1_st'], as_mkm1_P0=m0['as_mkm1_st'], d_as_emparejado=(None if ap['celda'] is None or ap['p0'] is None else ap['celda'] - ap['p0']),
                         n_lados_comunes=ap['n'], ev_inc_control=ms['ev_inc'])
        out[sk] = o
    return out


# ------------------------------------------------------------------ inversion por lado
def inversion(U0, K0, Kc, c, dias, nperm=NPERM):
    """La celda es una REGLA DE SELECCION sobre los lados que P0 arma: Sel = K0 & Kcelda, Rej (inversa) = K0 - Kcelda. Se mide el EV de P0 (mismo motor, 1.er relleno mercado-lado, PnL real con fee del dia)
    sobre Sel, sobre Rej y sobre subconjuntos aleatorios (placebo, mismo n por dia que Sel, semilla fija). No arma o no rellena = 0 (EV incondicional); relleno sin desenlace = excluido y contado (missing != 0)."""
    C = [k for k in K0 if k[1] == c and k[0] in dias]
    if not C:
        return dict(estado='NO_APLICABLE', motivo='P0 sin lados armados en los dias')
    U0g = U0[U0.dia.isin(dias)]
    llenos = set(zip(U0g.dia, [c] * len(U0g), U0g.mid, U0g.lado))
    U0r = U0g[U0g.gana.notna()]
    pnl = AG.pnl_u(U0r, 'principal').values if len(U0r) else np.array([])
    cost = (U0r.q * U0r.L).values if len(U0r) else np.array([])
    kp = dict(zip(zip(U0r.dia, [c] * len(U0r), U0r.mid, U0r.lado), zip(pnl, cost)))
    fila = {}; sin_des = 0
    for k in C:
        if k in kp:
            fila[k] = kp[k]
        elif k in llenos:
            sin_des += 1
        else:
            fila[k] = (0.0, 0.0)
    C = [k for k in C if k in fila]
    sel = [k for k in C if k in Kc]; rej = [k for k in C if k not in Kc]
    fuera = len([k for k in Kc if k[1] == c and k[0] in dias and k not in set(C) and k not in llenos])
    base = dict(n_lados_P0=len(C), n_sel=len(sel), n_rej=len(rej), n_lados_celda_fuera_de_P0=fuera, n_rell_P0_sin_desenlace_excluidos=sin_des)
    if len(sel) < MIN_N_INV or len(rej) < MIN_N_INV:
        return dict(base, estado='NO_APLICABLE', motivo=f'n insuficiente para comparar con la inversa (sel {len(sel)}, inversa {len(rej)}; minimo {MIN_N_INV} lados por conjunto): no se publica contraste')

    def ev(ks):
        return sum(fila[k][0] for k in ks) / len(ks) if ks else None

    def eve(ks):
        cs = sum(fila[k][1] for k in ks)
        return (sum(fila[k][0] for k in ks) / cs) if cs > 0 else None

    def evu(ks):
        n = sum(1 for k in ks if fila[k][1] > 0)
        return (sum(fila[k][0] for k in ks) / n) if n else None
    ds = sorted({k[0] for k in C})
    por_dia = {}
    for d in ds:
        a = [k for k in sel if k[0] == d]; b = [k for k in rej if k[0] == d]
        if a and b:
            por_dia[d] = ev(a) - ev(b)
    ic = AG.ic_dias(list(por_dia.values()))
    s2 = None
    if len(por_dia) >= 4:
        top2 = sorted(por_dia, key=lambda d: -por_dia[d])[:2]
        s2 = float(np.mean([v for d, v in por_dia.items() if d not in top2]))
    rng = np.random.default_rng(SEED)
    arr = {d: np.array([fila[k][0] for k in C if k[0] == d]) for d in ds}
    nsel = {d: sum(1 for k in sel if k[0] == d) for d in ds}
    tot_sel = sum(fila[k][0] for k in sel); tot_all = sum(v[0] for v in fila.values()); ns, nr = len(sel), len(rej)
    real_sel = tot_sel / ns; real_diff = real_sel - (tot_all - tot_sel) / nr
    pl_sel, pl_diff = [], []
    for _ in range(nperm):
        t = sum(float(arr[d][rng.choice(len(arr[d]), size=nsel[d], replace=False)].sum()) for d in ds if nsel[d] > 0)
        pl_sel.append(t / ns); pl_diff.append(t / ns - (tot_all - t) / nr)
    p_sel = (1 + sum(1 for v in pl_sel if v >= real_sel - 1e-12)) / (nperm + 1)
    p_diff = (1 + sum(1 for v in pl_diff if v >= real_diff - 1e-12)) / (nperm + 1)
    return dict(base, estado='MEDIDA', ev_inc_sel=ev(sel), ev_inc_rej=ev(rej), ev_cond_unidad_sel=evu(sel), ev_cond_unidad_rej=evu(rej), ev_cond_eur_sel=eve(sel), ev_cond_eur_rej=eve(rej),
                diff_sel_menos_rej=real_diff, diff_por_dia=por_dia, ic90_diff_dias=[ic[1], ic[2]], n_dias_diff=len(por_dia), sin2_diff=(s2 if s2 is not None else 'NO_CALCULABLE (<4 dias)'),
                placebo=dict(n_perm=nperm, semilla=SEED, ev_inc_sel_placebo_media=float(np.mean(pl_sel)), p_sel_vs_placebo=p_sel, p_diff_vs_placebo=p_diff, p_min=1.0 / (nperm + 1)),
                regla_supera_inversa=bool(real_diff > 0), regla_supera_placebo=bool(p_sel <= 0.05), regla_supera_inversa_y_placebo_dias_pos=bool(real_diff > 0 and p_diff <= 0.05 and ic[1] > 0),
                nota='inversion por lado sobre los lados que arma P0; NO mide la parte de mecanismo (hold/cancelacion) de la celda, que ya mide d_ev vs P0 y el placebo de C. PROVISIONAL (EVAL consumida)')


# ------------------------------------------------------------------ moneda
def potencia(dias_c, dev):
    nd = len([d for d in dias_c if d in dev])
    return (nd >= MIN_DIAS_DEV and len(dias_c) >= MIN_DIAS_TOT), nd


def informe_moneda(W, c, dias, excluir, a, cob):
    fj = json.load(open(W + '/C/finalistas_C.json'))
    fin = (fj.get('finalistas') or {}).get(c)
    r = dict(coin=c, concentracion_wallet=NO_MEDIDA)
    dias_c = V.dias_req(dias, c)
    dev = [d for d in dias_c if d in V.DISENO]; evl = [d for d in dias_c if d in V.EVAL]
    r['dias_validos'] = dict(total=len(dias_c), diseno=dev, eval=evl, excluidos_PARTIAL=[d for d in dias if (c, d) in MK.PARTIAL])
    if not fin:
        r['estado'] = 'SIN_FINALISTA'; r['cifras'] = SIN_POT
        r['motivo'] = 'C no elige finalista para la moneda (no se rellena ni se suma a la cartera)'
        return r
    nom = fin['celda']; r['celda'] = nom
    if os.path.exists(f'{W}/C/BLOCKED_{c}'):
        r['estado'] = 'BLOCKED'; r['cifras'] = NO_MEDIDA; r['causa'] = open(f'{W}/C/BLOCKED_{c}').read().strip()
        return r
    ok, nd_dev = potencia(dias_c, V.DISENO)
    if not ok:
        r['estado'] = SIN_POT.replace(' ', '_'); r['cifras'] = SIN_POT
        r['motivo'] = f'{nd_dev} dias DISENO validos (<{MIN_DIAS_DEV}) o {len(dias_c)} dias totales (<{MIN_DIAS_TOT}): sin potencia; sin cifras de EV y fuera de la cartera (no se rellena con 0)'
        return r
    dj = None
    pdec = f'{W}/C/decide_{c}.json'
    if not a.smoke:
        if not os.path.exists(pdec):
            raise Falta(f'falta {pdec} (decide de {c}): moneda NO MEDIDA, nada se rellena')
        dj = json.load(open(pdec)); r['decide_sha'] = sha(pdec)
        if dj.get('dias_por_moneda', {}).get(c) != dias_c:
            raise Falta(f'dias del decide ({dj.get("dias_por_moneda", {}).get(c)}) != dias del informe ({dias_c})')
    p0n = a.p0
    nombres = dict(sup=nom, inf=(None if a.sin_gemela else nom + '_INF'), P0=p0n)
    cells = {k: (carga_celda(v, dias_c, c) if v else None) for k, v in nombres.items()}
    Ustar = set()
    for x in cells.values():
        if x:
            Ustar |= x['K']
    #  ----- control de integridad contra el decide (misma metrica, mismos dias)
    if dj is not None:
        for k, nm in (('sup', nom), ('P0', 'P0')):
            ref = dj['metricas'][nm][c]['todos']; mine = V.metrica(cells[k]['U'], cells[k]['K'], Ustar, c, dias_c)
            for f in ('lados_U', 'rell', 'pnl', 'ev_inc'):
                x, y = ref[f], mine[f]
                if (x is None) != (y is None) or (x is not None and abs(float(x) - float(y)) > 1e-9 * max(1.0, abs(float(x)))):
                    raise Falta(f'INCONSISTENTE con decide: {nm}.{f} decide={x} informe={y}')
        r['control_vs_decide'] = 'OK (lados_U, rell, pnl, ev_inc de sup y P0 identicos)'
    else:
        r['control_vs_decide'] = 'OMITIDO (--smoke)'
    ex = [d for d in excluir if d in dias_c]
    subsets = {'con_todos_los_dias': dias_c}
    sin = [d for d in dias_c if d not in ex]
    subsets['sin_excluidos'] = sin
    if ex:
        subsets['solo_excluidos_marcado'] = ex
    r['excluidos'] = ex
    r['captura_dias'] = {d: cob.get(d) for d in dias_c}
    r['escenarios'] = {}
    for sk, ds in subsets.items():
        okp, ndd = potencia(ds, V.DISENO)
        if sk == 'solo_excluidos_marcado':
            r['escenarios'][sk] = dict(dias=ds, potencia=False, uso='informativo, 1 dia con captura parcial: NO es potencia ni cifra de cartera', cifras=escenario(cells, Ustar, c, ds))
        elif not okp:
            r['escenarios'][sk] = dict(dias=ds, potencia=False, cifras=SIN_POT, motivo=f'{ndd} dias DISENO / {len(ds)} totales: sin potencia')
        else:
            r['escenarios'][sk] = dict(dias=ds, potencia=True, cifras=escenario(cells, Ustar, c, ds))
    # ----- inversion (por subconjunto con potencia)
    r['inversion'] = {}
    for sk, ds in subsets.items():
        if sk != 'solo_excluidos_marcado' and r['escenarios'][sk]['potencia']:
            r['inversion'][sk] = inversion(cells['P0']['U'], cells['P0']['K'], cells['sup']['K'], c, ds)
    # ----- RX_EX (solo markouts; EV invariante)
    ep = {d: (cob[d]['c_epoca'] if cob.get(d) and cob[d].get('c_epoca') is not None else None) for d in dias_c}
    rxs = {f'rx{v}': {d: float(v) for d in dias_c} for v in RX_SENS}
    rxs['epoca_medida'] = {d: (float(v) if v is not None else None) for d, v in ep.items()}
    Urx, acc = recalcula_mk(cells, c, dias_c, rxs)
    bad = valida_rx20(cells, acc['rx20'])
    r['rx_ex'] = dict(via='recalculo post-sim de mkb/mkm sobre unidades ya simuladas (sin re-simular); EV/PnL no dependen de RX_EX', c_epoca_por_dia=ep,
                      validacion_rx20_vs_cache=('OK' if not bad else f'FALLA {bad}'), por_escenario=sens_rx(cells, Ustar, c, dias_c, {k: v for k, v in subsets.items()}, rxs, Urx))
    if bad:
        raise Falta(f'recalculo RX=20 no reproduce los mk de la cache: {bad}')
    r['estado'] = 'COMPLETE'
    r['_cartera'] = {sk: dict(pnl_por_dia=r['escenarios'][sk]['cifras']['sup']['pnl_por_dia'], coste=r['escenarios'][sk]['cifras']['sup']['coste_eur'], pnl=r['escenarios'][sk]['cifras']['sup']['pnl'],
                              n_rell=r['escenarios'][sk]['cifras']['sup']['n_rell_resueltos'], lados_U=r['escenarios'][sk]['cifras']['sup']['lados_U'])
                     for sk in subsets if r['escenarios'][sk]['potencia'] and sk != 'solo_excluidos_marcado'}
    return r


def cartera(res, escs):
    out = dict(concentracion_wallet=NO_MEDIDA, aditiva_no_validada='ver finalistas_C.json::cartera_aditiva_no_validada (suma de monedas simuladas por separado; la conjunta con cupo compartido esta en conj_*.json)')
    for sk in escs:
        inc = {c: r['_cartera'][sk] for c, r in res.items() if r.get('estado') == 'COMPLETE' and sk in r.get('_cartera', {})}
        exc = {c: (r.get('estado') if r.get('estado') != 'COMPLETE' else 'SIN_POTENCIA_EN_ESCENARIO') for c, r in res.items() if c not in inc}
        if not inc:
            out[sk] = dict(estado='SIN_MONEDAS_CON_POTENCIA', excluidas=exc); continue
        dias_com = sorted(set.intersection(*[set(x['pnl_por_dia']) for x in inc.values()]))
        pd_ = {d: sum(x['pnl_por_dia'][d] for x in inc.values()) for d in dias_com}
        ic = AG.ic_dias(list(pd_.values()))
        s2 = None
        if len(dias_com) >= 4:
            top2 = sorted(pd_, key=lambda d: -pd_[d])[:2]
            s2 = float(np.mean([v for d, v in pd_.items() if d not in top2]))
        cost = sum(x['coste'] for x in inc.values()); pnl = sum(x['pnl'] for x in inc.values())
        out[sk] = dict(estado='MEDIDA', monedas=sorted(inc), excluidas=exc, dias_comunes=dias_com, dias_no_comunes_descartados=sorted(set().union(*[set(x['pnl_por_dia']) for x in inc.values()]) - set(dias_com)),
                       pnl_total=pnl, pnl_dia=float(np.mean(list(pd_.values()))), pnl_por_dia=pd_, dias_pos=sum(1 for v in pd_.values() if v > 0), ic90_pnl_dia=[ic[1], ic[2]],
                       pnl_dia_sin2=(s2 if s2 is not None else 'NO_CALCULABLE (<4 dias)'), ev_cond_eur_pond=(pnl / cost if cost > 0 else None), n_rell=sum(x['n_rell'] for x in inc.values()))
    return out


def md(rep):
    L = [f"# Informe de condiciones F7 B/C ({rep['estado']}) {rep['fin_utc']}", f"Escenarios: con todos los dias / sin {rep['excluir']} / solo {rep['excluir']} (marcado). Concentracion de wallet: {NO_MEDIDA}. PROVISIONAL: EVAL consumida; nada confirmatorio.", '']
    for c, r in rep['monedas'].items():
        L.append(f"## {c.upper()}: {r.get('estado')} {r.get('celda', '')}")
        if r.get('cifras') in (SIN_POT, NO_MEDIDA):
            L.append(f"- {r['cifras']}: {r.get('motivo') or r.get('causa', '')}"); continue
        for sk, e in r['escenarios'].items():
            if e['cifras'] == SIN_POT:
                L.append(f"- {sk}: {SIN_POT} ({e.get('motivo')})"); continue
            s, p0 = e['cifras']['sup'], e['cifras']['P0']; dl = e['cifras']['delta_sup_vs_P0']
            f = lambda v: 'NA' if v is None or isinstance(v, str) else f'{v:+.4f}'
            L.append(f"- {sk} dias={len(e['dias'])}: sup ev_inc {f(s['ev_inc'])} IC90 [{f(s['ic90'][0])},{f(s['ic90'][1])}] ev_cond/eur {f(s['ev_cond_eur'])} ev_cond/unid {f(s['ev_cond_unidad'])} sin2 {f(s['sin2'])} "
                     f"no-relleno {f(s['tasa_no_relleno_armado'])} | P0 ev_inc {f(p0['ev_inc'])} | d_ev {f(dl['d_ev_inc'])} dias+ {dl['dias_pos']}/{len(dl['d_ev_por_fecha'])}")
        for sk, iv in r.get('inversion', {}).items():
            if iv['estado'] == 'MEDIDA':
                L.append(f"- inversion {sk}: sel {iv['ev_inc_sel']:+.4f} (n {iv['n_sel']}) vs inversa {iv['ev_inc_rej']:+.4f} (n {iv['n_rej']}); diff {iv['diff_sel_menos_rej']:+.4f}, p_placebo {iv['placebo']['p_diff_vs_placebo']:.3f}")
            else:
                L.append(f"- inversion {sk}: {iv['estado']} ({iv.get('motivo')})")
        rx = r['rx_ex']['por_escenario'].get('sin_excluidos') or r['rx_ex']['por_escenario'].get('con_todos_los_dias')
        L.append('- RX_EX d_as(mkb1 emparejado vs P0): ' + ', '.join(f"{k} {v['d_as_emparejado'] if v['d_as_emparejado'] is None else round(v['d_as_emparejado'], 5)}" for k, v in rx.items()))
    L.append('')
    for sk, cc in rep['cartera'].items():
        if isinstance(cc, dict) and cc.get('estado') == 'MEDIDA':
            L.append(f"## Cartera {sk}: monedas {cc['monedas']} excl {cc['excluidas']} pnl_dia {cc['pnl_dia']:+.3f} (dias {len(cc['dias_comunes'])}, dias+ {cc['dias_pos']}) IC90 [{cc['ic90_pnl_dia'][0]:+.3f},{cc['ic90_pnl_dia'][1]:+.3f}]")
        elif isinstance(cc, dict) and 'estado' in cc:
            L.append(f"## Cartera {sk}: {cc['estado']} {cc.get('excluidas')}")
    return '\n'.join(L) + '\n'


def telegram_txt(rep):
    L = [f"F7 informe condiciones B/C: {rep['estado']} (PROVISIONAL, wallet {NO_MEDIDA})"]
    for c, r in rep['monedas'].items():
        if r.get('cifras') in (SIN_POT, NO_MEDIDA):
            L.append(f"{c.upper()}: {r.get('estado')}"); continue
        e = r['escenarios']
        g = lambda sk: (lambda s: 'SIN POT' if s['cifras'] == SIN_POT else (f"{s['cifras']['sup']['ev_inc']:+.3f}" if s['cifras']['sup']['ev_inc'] is not None else 'NA'))(e[sk]) if sk in e else 'NA'
        L.append(f"{c.upper()} {r.get('celda')}: ev_inc con28 {g('con_todos_los_dias')} / sin28 {g('sin_excluidos')}")
    cc = rep['cartera'].get('sin_excluidos') or {}
    if cc.get('estado') == 'MEDIDA':
        L.append(f"Cartera sin28: {cc['pnl_dia']:+.2f}/dia, monedas {','.join(cc['monedas'])}, IC90 [{cc['ic90_pnl_dia'][0]:+.2f},{cc['ic90_pnl_dia'][1]:+.2f}]")
    L.append(f"Detalle: {rep['salida']}")
    return '\n'.join(L)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--w', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--excluir', default='2026-11-28')
    ap.add_argument('--p0', default='P0C8')
    ap.add_argument('--monedas', default='eth,sol,xrp')
    ap.add_argument('--smoke', action='store_true')
    ap.add_argument('--sin-gemela', action='store_true')
    ap.add_argument('--telegram', action='store_true')
    a = ap.parse_args(argv)
    if a.sin_gemela and not a.smoke:
        raise SystemExit('--sin-gemela solo con --smoke (en la corrida real la gemela INF es obligatoria, A4)')
    W = a.w.rstrip('/'); os.makedirs(a.out, exist_ok=True)
    pf = W + '/C/finalistas_C.json'
    if not os.path.exists(pf):
        print(f'FALTA {pf}: C no ha terminado / sin entrada. Nada que informar.', file=sys.stderr); return 3
    fj = json.load(open(pf))
    t0 = time.strftime('%FT%TZ', time.gmtime())
    dias = list(V.DISENO) + list(V.EVAL)
    excluir = [d for d in a.excluir.split(',') if d]
    cob = cobertura_dias(dias)
    res, errores = {}, {}
    for c in a.monedas.split(','):
        try:
            res[c] = informe_moneda(W, c, dias, excluir, a, cob)
        except Exception as e:       # fail-loud: la moneda queda FALLO con su causa y el estado global no es COMPLETE
            errores[c] = f'{type(e).__name__}: {e}'
            res[c] = dict(coin=c, estado='FALLO', cifras=NO_MEDIDA, causa=errores[c], concentracion_wallet=NO_MEDIDA)
    escs = ['con_todos_los_dias', 'sin_excluidos']
    car = cartera(res, escs)
    estado = 'COMPLETE' if all(r.get('estado') in ('COMPLETE', 'SIN_FINALISTA', 'SIN_POTENCIA') for r in res.values()) else ('FAILED' if all(r.get('estado') in ('FALLO', 'BLOCKED') for r in res.values()) else 'PARTIAL')
    for r in res.values():
        r.pop('_cartera', None)
    rep = dict(job='F7_informe_condiciones', estado=estado, inicio_utc=t0, fin_utc=time.strftime('%FT%TZ', time.gmtime()), w=W, excluir=excluir, dias=dias, cobertura_dias=cob, monedas=res, cartera=car, errores=errores,
               cartera_aditiva_no_validada=fj.get('cartera_aditiva_no_validada'), smoke=bool(a.smoke), salida=os.path.abspath(a.out),
               limites=['PROVISIONAL: EVAL consumida; solo la confirmacion ciega >=29-N confirma', 'concentracion de wallet NO MEDIDA (F7 no la calcula; faltaria on-chain v1+v3)',
                        'inversion de ranking de celdas de B (celda peor clasificada) NO implementada: se mide la inversion de la REGLA de seleccion por lado sobre P0', 'RX_EX: solo markouts/AS; no cambia EV'])
    man = dict(job_id='F7_INFORME_CONDICIONES', codigo_sha=sha(os.path.abspath(__file__)), f7_agrega_v2_sha=V.sha_fich(V.__file__), parametros=dict(excluir=excluir, p0=a.p0, monedas=a.monedas, smoke=a.smoke, nperm=NPERM, semilla=SEED, rx=list(RX_SENS)),
               entradas={'finalistas_C.json': sha(pf), **{f'decide_{c}.json': (sha(f'{W}/C/decide_{c}.json') if os.path.exists(f'{W}/C/decide_{c}.json') else 'AUSENTE') for c in a.monedas.split(',')}},
               fechas_previstas=dias, inicio_utc=t0, fin_utc=rep['fin_utc'], estado=estado, errores=errores,
               reproduccion=f'python3 -I -B {os.path.abspath(__file__)} --w {W} --out {os.path.abspath(a.out)} --excluir {a.excluir}')
    for nm, obj in (('informe_condiciones.json', limpia(rep)), ('run_manifest.json', limpia(man))):
        json.dump(obj, open(f'{a.out}/{nm}.tmp', 'w'), indent=1); os.replace(f'{a.out}/{nm}.tmp', f'{a.out}/{nm}')
    txt = md(limpia(rep)); open(f'{a.out}/informe_condiciones.md.tmp', 'w').write(txt); os.replace(f'{a.out}/informe_condiciones.md.tmp', f'{a.out}/informe_condiciones.md')
    print(txt)
    if a.telegram:
        sys.path.insert(0, '/root/polymarket-research')
        from shadow_digest import enviar_telegram
        enviar_telegram(telegram_txt(limpia(rep)))
    return 0 if estado == 'COMPLETE' else 2


if __name__ == '__main__':
    sys.exit(main())
