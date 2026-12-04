#!/usr/bin/env python3
"""am_paso2_4dic.py (polymarket-quantum-alpha-miner, 4-Dic; encargo chief ALPHA_MINER_PASO2_4dic + gate DATA_INTEGRITY_GATE_4dic).
SOLO LECTURA de la tabla POR VENTANA de COMBOS_EXHAUSTIVOS (c_amplio_3dic/combos_exhaustivos_4dic/tabla_<c>.npz: unidades F7 tanda2, motor engine_v5_ms2 + passT_v4,
latencias 144804a5/b5d666a0, fee bk_fee por mercado y fecha) y de sus etiquetas causales (rv60). 0 sims, 0 ordenes, 0 red. Opcional --tabla-ext (celdas nuevas
ingeridas con am_paso2_ingesta_4dic.py: C AMPLIO S1 a 102/102, P2) -> re-ejecutar sin tocar nada mas.
ETIQUETA OBLIGATORIA (gate): todo es PEGADO por ventana, «DEV in-sample, solo suelo lo»; vale SOLO para ORDENAR candidatos a sim exacta conjunta. Ningun EUR es resultado.
Regimenes de fee (bk_fee.rate_serie; cambio 21-N 06:42Z): A = 0,07 (16 y 17-N), B = 0,01 (25-N). PnL, EV/lado (U* fijo por moneda-dia) y EV/EUR se dan POR REGIMEN y NUNCA se suman
entre regimenes. La AS absoluta (sum q*(mkb1+tick)/sum q*L) no depende del fee: se da por regimen y agrupada (AS>=0 <=> sum A >= 0).
Subcomandos: base | xrp | cirugia | cartera | todo   (salida JSON en c_amplio_3dic/alpha_miner_paso2_4dic/; recursos: ulimit -v 3000000; nice -n 19 ionice -c3)."""
import argparse
import hashlib
import itertools
import json
import os
import sys
import time

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import combos_exhaustivos_4dic as CE  # noqa: E402

OUT = CE.P + '/alpha_miner_paso2_4dic'
REG = {'2026-11-16': 'A', '2026-11-17': 'A', '2026-11-25': 'B'}
METS = ('P', 'A', 'C', 'COSTE', 'R')
US = (13, 21)
SEM = 20261204
NB = 2000
BASES_K2 = {'eth': ('W1_K6R_on_G250h250_W0_c8', 'W1_K6R_on_G250h250_W0_c8+T120', 'W1_K6R_on_G250h250_W0_c8+T150', 'W1_K6R30_off_G250h1000_W25_c8'),
            'sol': ('B_W1_K6R_on_G250h250_W0_c8_ninguno_G0_dup0+T120',),
            'xrp': ('B_W1_K6R30_on_G250_W0_c8_F3_vigente_dup0', 'B_W1_K6R30_on_G250_W0_c8_F3_vigente_dup0+T150')}   # bases del paso 1 (k2 = base + 2 piezas)
PARAMS_VEC = ('k_sem', 'calma', 'g', 'hold', 'f')          # lo que el conmutador por franja puede cambiar (W, banda y T_STOP NO cambian dentro de la moneda)


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def guarda(nombre, obj):
    os.makedirs(OUT, exist_ok=True)
    p = f'{OUT}/{nombre}'
    tmp = p + '.tmp'
    with open(tmp, 'w') as f:
        json.dump(obj, f, indent=1, default=lambda x: (None if (isinstance(x, float) and x != x) else (float(x) if isinstance(x, np.floating) else (int(x) if isinstance(x, np.integer) else (x.tolist() if isinstance(x, np.ndarray) else str(x))))))
    os.replace(tmp, p)
    return p


# ------------------------------------------------------------------ datos
def carga(c, ext=None):
    tab = f'{CE.OUT}/tabla_{c}.npz'
    T = np.load(tab, allow_pickle=False)
    cel = [str(x) for x in T['celdas']]
    var = [tuple(int(y) for y in v) for v in T['variantes']]
    dias = [str(x) for x in T['dias']]
    X = {m: T[m].astype(np.float64) for m in METS}
    U = T['U'].astype(np.float64)
    fuentes = {tab: sha(tab)}
    if ext:                                                                      # celdas nuevas (S1/P2) con los MISMOS dias/variantes/U*
        E2 = np.load(ext.replace('{c}', c), allow_pickle=False)
        assert [str(x) for x in E2['dias']] == dias and [tuple(int(y) for y in v) for v in E2['variantes']] == var, 'tabla-ext con dias/variantes distintos'
        cel += [str(x) for x in E2['celdas']]
        for m in METS:
            X[m] = np.concatenate([X[m], E2[m].astype(np.float64)], 0)
        U = np.maximum(U, E2['U'].astype(np.float64))                         # U* = union de lados armados; NO se recalcula el de la tabla base (cota: igual o mayor)
        fuentes[ext.replace('{c}', c)] = sha(ext.replace('{c}', c))
    nC, nV, nD, NW = X['P'].shape
    X = {m: X[m].reshape(nC * nV, nD, NW) for m in METS}
    info = []
    for i in range(nC):
        f = CE.familia(cel[i])
        for v in range(nV):
            ts, asn = var[v]
            info.append(dict(celda=cel[i], t_stop=ts, asentar=asn, **{k: f[k] for k in ('clase', 'banda', 'w', 'k_sem', 'calma', 'g', 'hold', 'f', 'dup')}))

    def prio(k):                                                                 # = combos_exhaustivos_busca_4dic.prepara (representante = el mas desplegable)
        x = info[k]
        n = x['celda']
        cl = {'DESPLEGABLE': 0, 'P0C8': 1, 'REQUIERE_DUP': 2, 'NO_DESPLEGABLE_GATILLO': 3}[x['clase']]
        p = 0 if n.startswith('W1_') else (1 if n == 'P0C8' else (2 if '_vigente_' in n else (3 if '_G0_' in n else 4)))
        return (x['t_stop'] != 60, x['asentar'], cl, p, n, x['t_stop'])
    vista, keep, alias = {}, [], {}
    for k in sorted(range(nC * nV), key=prio):
        h = hashlib.sha1(b''.join(np.ascontiguousarray(X[m][k]).tobytes() for m in ('P', 'A', 'C', 'R'))).hexdigest()
        if h in vista:
            alias.setdefault(vista[h], []).append(k)
        else:
            vista[h] = k
            keep.append(k)
    keep = np.array(sorted(keep))
    Xk = {m: X[m][keep] for m in METS}
    infok = [dict(info[k], alias=len(alias.get(k, []))) for k in keep]
    E = CE.carga_etiquetas()
    rvp = np.stack([E[f'rv60_pool__{d}'] for d in dias])
    rvc = np.stack([E[f'rv60_{c}__{d}'] for d in dias])
    K = len(keep)
    Xh = {m: Xk[m].reshape(K, nD, 24, 12).sum(-1) for m in METS}
    reg = np.array([REG[d] for d in dias])
    return dict(c=c, dias=dias, nD=nD, K=K, info=infok, X=Xk, Xh=Xh, U=U, Ud=U.sum(1), Uh=U.reshape(nD, 24, 12).sum(-1), rvp=rvp, rvc=rvc, reg=reg,
                n_brutas=nC * nV, fuentes=fuentes)


def nom(D, k):
    if k is None or k < 0:
        return 'OFF'
    x = D['info'][k]
    s = ([f"T{x['t_stop']}"] if x['t_stop'] != 60 else []) + (['ASENTAR'] if x['asentar'] else [])
    return x['celda'] + ('' if not s else '+' + '+'.join(s))


def universo(D, uni):
    """HOY: desplegable T60. HOY_TS: + T_STOP por moneda (f7_tstop, J0 identica). PIEZAS: + ASENTAR (cota) + P0C8. AMPLIO: todo (DUP, PA/G3)."""
    out = []
    for k, x in enumerate(D['info']):
        if uni == 'HOY':
            ok = x['clase'] == 'DESPLEGABLE' and x['t_stop'] == 60 and not x['asentar']
        elif uni == 'HOY_TS':
            ok = x['clase'] == 'DESPLEGABLE' and not x['asentar']
        elif uni == 'BASE':
            ok = x['clase'] in ('DESPLEGABLE', 'P0C8') and not x['asentar']
        elif uni == 'PIEZAS':
            ok = x['clase'] in ('DESPLEGABLE', 'P0C8')
        else:
            ok = True
        if ok:
            out.append(k)
    return np.array(out, int)


def compat(D, js, uni):
    """conmutador por franja (rama f7-cartera-exacta-4dic): dentro de la moneda NO cambian W, banda ni T_STOP; P0C8 no es celda F7. PIEZAS/AMPLIO: sin restriccion (exploratorio)."""
    if uni in ('PIEZAS', 'AMPLIO'):
        return np.ones((len(js), len(js)), bool)
    g = [(D['info'][k]['w'], D['info'][k]['banda'], D['info'][k]['t_stop'], D['info'][k]['clase'] == 'P0C8') for k in js]
    M = np.array([[a[:3] == b[:3] and not a[3] and not b[3] for b in g] for a in g], bool)
    return M


# ------------------------------------------------------------------ metricas (POR REGIMEN; nunca se suman regimenes)
def met(D, S):
    """S: {m: (nD,)} sumas por dia de una cartera. -> dict con PnL/EV por lado/EV por EUR/AS por regimen + AS agrupada + dias PnL>0 + maximin EV/lado por dia."""
    o = {'dias': {}}
    for j, d in enumerate(D['dias']):
        o['dias'][d] = dict(pnl=float(S['P'][j]), ev_lado=float(S['P'][j] / D['Ud'][j]), as_=(float(S['A'][j] / S['C'][j]) if S['C'][j] > 0 else None), rell=int(round(S['R'][j])))
    for r in ('A', 'B'):
        ix = D['reg'] == r
        if not ix.any():
            continue
        P, Uu, CO, A, C = S['P'][ix].sum(), D['Ud'][ix].sum(), S['COSTE'][ix].sum(), S['A'][ix].sum(), S['C'][ix].sum()
        o[r] = dict(pnl=float(P), ev_lado=float(P / Uu), ev_eur=(float(P / CO) if CO > 0 else None), as_=(float(A / C) if C > 0 else None), rell=int(round(S['R'][ix].sum())),
                    lados_ustar=int(Uu), dias=[d for d, rr in zip(D['dias'], D['reg']) if rr == r])
    o['as_pool'] = float(S['A'].sum() / S['C'].sum()) if S['C'].sum() > 0 else None
    o['dias_pos'] = int((S['P'] > 0).sum())
    o['maximin_ev_lado'] = float(np.min(S['P'] / D['Ud']))
    o['ok_regimenes'] = bool(all(o[r]['pnl'] > 0 for r in ('A', 'B') if r in o))
    return o


def sumas_static(D, k):
    return {m: D['X'][m][k].sum(-1) for m in METS}


def boot_se(D, Sh, B=NB, seed=SEM):
    """bootstrap de HORAS dentro de cada dia (cota inferior del error: horas no independientes). Sh: {m: (nD,24)}. -> se PnL por dia, se AS agrupada."""
    rng = np.random.default_rng(seed)
    nD = D['nD']
    W = np.stack([rng.multinomial(24, np.full(24, 1 / 24), size=B) for _ in range(nD)], 1).astype(float)     # (B, nD, 24)
    P = np.einsum('bdh,dh->bd', W, Sh['P'])
    A = np.einsum('bdh,dh->b', W, Sh['A'])
    C = np.einsum('bdh,dh->b', W, Sh['C'])
    return P.std(0, ddof=1), float((A / np.where(C > 0, C, np.nan)).std(ddof=1))


# ------------------------------------------------------------------ 1) BASE por moneda
def base(D):
    js = universo(D, 'BASE')
    filas = []
    for k in js:
        m = met(D, sumas_static(D, k))
        filas.append(dict(k=int(k), nombre=nom(D, k), clase=D['info'][k]['clase'], t_stop=D['info'][k]['t_stop'], **m))
    filas.sort(key=lambda r: -r['maximin_ev_lado'])
    # LODO de la REGLA de base (maximin y suma; con y sin AS>=0): elegir en 2 dias, medir el 3.o (mismo dia => mismo regimen en la comparacion)
    lodo = {}
    for regla in ('maximin', 'maximin_AS0', 'suma_AS0'):
        pl = []
        for t in range(D['nD']):
            tr = [j for j in range(D['nD']) if j != t]
            best, bk = -1e18, None
            for k in js:
                S = sumas_static(D, k)
                if regla.endswith('AS0') and S['A'][tr].sum() < 0:
                    continue
                sc = (np.min(S['P'][tr] / D['Ud'][tr]) if regla.startswith('maximin') else S['P'][tr].sum())
                if sc > best:
                    best, bk = sc, k
            if bk is None:
                pl.append(dict(test=D['dias'][t], eleccion=None))
                continue
            S = sumas_static(D, bk)
            pl.append(dict(test=D['dias'][t], regimen=REG[D['dias'][t]], eleccion=nom(D, bk), pnl_test=float(S['P'][t]), ev_lado_test=float(S['P'][t] / D['Ud'][t]),
                           A_test=float(S['A'][t]), C_test=float(S['C'][t]), as_test=(float(S['A'][t] / S['C'][t]) if S['C'][t] > 0 else None)))
        lodo[regla] = pl
    p0 = [r for r in filas if r['nombre'] == 'P0C8'][0]
    return dict(filas=filas[:40], n_opciones=len(js), p0c8=p0, lodo=lodo)


# ------------------------------------------------------------------ franjas (F3) y enumeracion vectorizada
def franjas():
    return [(a, b) for a in range(24) for b in range(a + 1, 25) if not ((a, b) == (0, 24) or (b == 24 and a > 0))]


def mask_h(a, b):
    h = np.arange(24)
    return (h >= a) & (h < b)


def suma_zona(D, js, z):
    """-> {m: (len(js), nD)} sumas en las horas z (bool 24)."""
    return {m: D['Xh'][m][js][:, :, z].sum(-1) for m in METS}


def cuenta_f3(D, uni, guarda_top=200, criterio='maximin'):
    """Enumeracion EXHAUSTIVA de carteras de 2 bloques (pieza i en franja [a,b), base j fuera) + estaticas. Cuenta por niveles y guarda las mejores por criterio robusto."""
    js = universo(D, uni)
    M = compat(D, js, uni)
    np.fill_diagonal(M, False)
    tot = {m: D['Xh'][m][js].sum(-1) for m in METS}                             # (n, nD)
    nD = D['nD']
    ia = np.where(D['reg'] == 'A')[0]
    ib = np.where(D['reg'] == 'B')[0]
    Ud = D['Ud']
    niv = dict(total=0, ev_regA=0, ev_regA_regB=0, ev_reg_y_as=0, todos_dias=0, loo_as=0, as_cada_dia=0)
    top, top_loo = [], []
    fr = franjas()
    for (a, b) in fr:
        z = mask_h(a, b)
        I = {m: D['Xh'][m][js][:, :, z].sum(-1) for m in ('P', 'A')}
        O = {m: tot[m] - I[m] for m in ('P', 'A')}
        S = {m: I[m][:, None, :] + O[m][None, :, :] for m in ('P', 'A')}         # (n, n, nD): i dentro, j fuera
        valid = M
        niv['total'] += int(valid.sum())
        pA = S['P'][:, :, ia].sum(-1)
        pB = S['P'][:, :, ib].sum(-1) if len(ib) else np.ones_like(pA)
        Asum = S['A'].sum(-1)
        c1 = valid & (pA > 0)
        c2 = c1 & (pB > 0)
        c3 = c2 & (Asum >= 0)
        c4 = c3 & (S['P'] > 0).all(-1)
        loo = np.ones_like(c4)
        for t in range(nD):
            loo &= (Asum - S['A'][:, :, t]) >= 0
        c5 = c4 & loo
        c6 = c5 & (S['A'] >= 0).all(-1)
        niv['ev_regA'] += int(c1.sum()); niv['ev_regA_regB'] += int(c2.sum()); niv['ev_reg_y_as'] += int(c3.sum())
        niv['todos_dias'] += int(c4.sum()); niv['loo_as'] += int(c5.sum()); niv['as_cada_dia'] += int(c6.sum())
        if c3.any():
            sc = (S['P'] / Ud[None, None, :]).min(-1) if criterio == 'maximin' else S['P'].sum(-1)
            for cc, lst in ((c3, top), (c5, top_loo)):
                ii, jj = np.where(cc)
                o = np.argsort(-sc[ii, jj])[:guarda_top]
                for q in o:
                    lst.append((float(sc[ii[q], jj[q]]), a, b, int(js[ii[q]]), int(js[jj[q]]), bool(c5[ii[q], jj[q]]), bool(c6[ii[q], jj[q]])))
    top.sort(key=lambda r: -r[0])
    top_loo.sort(key=lambda r: -r[0])
    # estaticas del mismo universo (1 bloque)
    est = dict(total=len(js), ev_reg_y_as=0, todos_dias=0, loo_as=0)
    for q, k in enumerate(js):
        S = {m: tot[m][q] for m in METS}
        okr = S['P'][ia].sum() > 0 and (S['P'][ib].sum() > 0 if len(ib) else True)
        if okr and S['A'].sum() >= 0:
            est['ev_reg_y_as'] += 1
            if (S['P'] > 0).all():
                est['todos_dias'] += 1
                if all(S['A'].sum() - S['A'][t] >= 0 for t in range(nD)):
                    est['loo_as'] += 1
    return dict(universo=uni, n_opciones=len(js), n_franjas=len(fr), niveles_2bloques=niv, estaticas=est, top=top[:guarda_top], top_loo=top_loo[:guarda_top])


def cartera_f3(D, a, b, i, j):
    z = mask_h(a, b)
    S = {m: D['Xh'][m][i][:, z].sum(-1) + D['Xh'][m][j][:, ~z].sum(-1) for m in METS}
    Sh = {m: np.where(z[None, :], D['Xh'][m][i], D['Xh'][m][j]) for m in METS}
    return S, Sh


def vecinos(D, uni, a, b, i, j):
    """sensibilidad: fronteras +-1 h (8 vecinos validos) y celdas vecinas (1 parametro del conmutador distinto) con las mismas restricciones; fraccion que conserva PnL>0 por dia y AS>=0."""
    fr = set(franjas())
    res_f = []
    for da in (-1, 0, 1):
        for db in (-1, 0, 1):
            if da == 0 and db == 0:
                continue
            a2, b2 = a + da, b + db
            if (a2, b2) not in fr:
                continue
            S, _ = cartera_f3(D, a2, b2, i, j)
            res_f.append(bool((S['P'] > 0).all() and S['A'].sum() >= 0))
    js = universo(D, uni)
    M = compat(D, js, uni)
    pos = {int(k): q for q, k in enumerate(js)}

    def vec(k):
        x = D['info'][k]
        out = []
        if k not in pos:
            return out
        for k2 in js:
            y = D['info'][k2]
            if k2 == k or not M[pos[k], pos[int(k2)]]:
                continue
            if sum(x[p] != y[p] for p in PARAMS_VEC) == 1:
                out.append(int(k2))
        return out
    res_c = []
    for i2 in vec(i):
        if i2 == j:
            continue
        S, _ = cartera_f3(D, a, b, i2, j)
        res_c.append(bool((S['P'] > 0).all() and S['A'].sum() >= 0))
    for j2 in vec(j):
        if j2 == i:
            continue
        S, _ = cartera_f3(D, a, b, i, j2)
        res_c.append(bool((S['P'] > 0).all() and S['A'].sum() >= 0))
    return dict(frontera_n=len(res_f), frontera_ok=int(sum(res_f)), celda_n=len(res_c), celda_ok=int(sum(res_c)))


# ------------------------------------------------------------------ 2) XRP con 2 dias
def xrp(D):
    """Reproduce las 16 franjas HOY con PnL total>0 y AS>=0 (COMBOS_EXHAUSTIVOS) y las ordena por robustez con los 2 dias (17-N regimen A, 25-N regimen B: NO se suman)."""
    js = universo(D, 'HOY')
    M = compat(D, js, 'HOY')
    np.fill_diagonal(M, False)
    tot = {m: D['Xh'][m][js].sum(-1) for m in METS}
    cand = []
    for (a, b) in franjas():
        z = mask_h(a, b)
        I = suma_zona(D, js, z)
        O = {m: tot[m] - I[m] for m in METS}
        Ptot = I['P'].sum(-1)[:, None] + O['P'].sum(-1)[None, :]
        Asum = I['A'].sum(-1)[:, None] + O['A'].sum(-1)[None, :]
        ii, jj = np.where(M & (Ptot > 0) & (Asum >= 0))
        for q in range(len(ii)):
            cand.append((a, b, int(js[ii[q]]), int(js[jj[q]])))
    filas = []
    for (a, b, i, j) in cand:
        S, Sh = cartera_f3(D, a, b, i, j)
        m = met(D, S)
        seP, seAS = boot_se(D, Sh, B=1000)
        v = vecinos(D, 'HOY', a, b, i, j)
        marg = float(np.min(S['P'] / seP))
        Sb = sumas_static(D, j)
        Si = sumas_static(D, i)
        filas.append(dict(franja=f'[{a},{b})', dentro=nom(D, i), fuera=nom(D, j), **m, se_pnl_dia=seP.tolist(), se_as=seAS, margen_min_z=marg,
                          z_as=(m['as_pool'] / seAS if seAS > 0 else None), vecinos=v,
                          base_fuera_24h=met(D, Sb), pieza_dentro_24h=met(D, Si),
                          horas=b - a))
    def score(r):
        v = r['vecinos']
        fv = (v['frontera_ok'] / v['frontera_n']) if v['frontera_n'] else 0
        fc = (v['celda_ok'] / v['celda_n']) if v['celda_n'] else 0
        return (r['dias_pos'] == 2, round(fv, 2) >= 0.5, r['margen_min_z'], fv, fc)
    filas.sort(key=score, reverse=True)
    return dict(n=len(filas), filas=filas)


# ------------------------------------------------------------------ 3) cirugia: procedimientos de seleccion evaluados por LODO + max-T
def _sel_f3(D, js, M, tr, fr_list, obj, vecin=False, as_req='pool'):
    """elige (a,b,i,j) en los dias tr. obj: 'suma' | 'maximin'. vecin: puntuacion = minimo sobre la franja y sus vecinos +-1 h de frontera (meseta). -> (a,b,i,j) | None."""
    tot = {m: D['Xh'][m][js][:, tr].sum(-1) for m in METS}
    Ud = D['Ud'][tr]
    cache = {}

    def sco(a, b):
        if (a, b) in cache:
            return cache[(a, b)]
        z = mask_h(a, b)
        I = {m: D['Xh'][m][js][:, tr][:, :, z].sum(-1) for m in ('P', 'A')}
        O = {m: tot[m] - I[m] for m in ('P', 'A')}
        SP = I['P'][:, None, :] + O['P'][None, :, :]
        SA = I['A'][:, None, :] + O['A'][None, :, :]
        sc = (SP / Ud).min(-1) if obj == 'maximin' else SP.sum(-1)
        okA = SA.sum(-1) >= 0
        cache[(a, b)] = (sc, okA)
        return cache[(a, b)]
    frs = set(franjas())
    best, arg = -1e18, None
    for (a, b) in fr_list:
        sc, okA = sco(a, b)
        sc = sc.copy()
        okA = okA.copy()
        if vecin:
            for da in (-1, 0, 1):
                for db in (-1, 0, 1):
                    if (da, db) == (0, 0) or (a + da, b + db) not in frs:
                        continue
                    s2, o2 = sco(a + da, b + db)
                    sc = np.minimum(sc, s2)
                    okA &= o2
        val = M & okA
        if not val.any():
            continue
        scm = np.where(val, sc, -1e18)
        q = int(np.argmax(scm))
        ii, jj = divmod(q, scm.shape[1])
        if scm[ii, jj] > best:
            best, arg = scm[ii, jj], (a, b, int(js[ii]), int(js[jj]))
    return arg


def _sel_reg(D, js, M, tr, lab_fn, obj):
    """regimen observable al decidir: lab_fn(tr) -> lista de mascaras (nD,288) 'alto' (umbral fijo de poblacion o cuantil de los dias de ENTRENAMIENTO). Pieza i en alto, j en bajo."""
    best, arg = -1e18, None
    Ud = D['Ud'][tr]
    for nomr, alto in lab_fn(tr):
        I = {m: (D['X'][m][js][:, tr] * alto[tr][None]).sum(-1) for m in ('P', 'A')}
        O = {m: (D['X'][m][js][:, tr] * (~alto[tr])[None]).sum(-1) for m in ('P', 'A')}
        SP = I['P'][:, None, :] + O['P'][None, :, :]
        SA = I['A'][:, None, :] + O['A'][None, :, :]
        sc = (SP / Ud).min(-1) if obj == 'maximin' else SP.sum(-1)
        val = M & (SA.sum(-1) >= 0)
        if not val.any():
            continue
        scm = np.where(val, sc, -1e18)
        q = int(np.argmax(scm))
        ii, jj = divmod(q, scm.shape[1])
        if scm[ii, jj] > best:
            best, arg = scm[ii, jj], (nomr, alto, int(js[ii]), int(js[jj]))
    return arg


def _sel_suave(D, js, M, tr, sigma=2.0):
    """hora -> celda con suavizado de nucleo (gaussiano circular sigma h) de P + lam*A en los dias tr; lam minimo (biseccion) para AS agrupada de ENTRENAMIENTO >= 0; un grupo (W,banda,T) por moneda."""
    h = np.arange(24)
    dd = np.minimum(np.abs(h[:, None] - h[None, :]), 24 - np.abs(h[:, None] - h[None, :]))
    Kn = np.exp(-0.5 * (dd / sigma) ** 2)
    Ph = D['Xh']['P'][js][:, tr].sum(1)                                           # (n,24)
    Ah = D['Xh']['A'][js][:, tr].sum(1)
    grupos = {}
    for q, k in enumerate(js):
        x = D['info'][k]
        grupos.setdefault((x['w'], x['banda'], x['t_stop']), []).append(q)
    best, arg = -1e18, None
    for g, qs in grupos.items():
        qs = np.array(qs)
        Ps, As = Ph[qs] @ Kn, Ah[qs] @ Kn

        def elige(lam):
            ch = np.argmax(Ps + lam * As, 0)
            return ch, Ph[qs][ch, h].sum(), Ah[qs][ch, h].sum()
        lo, hi = 0.0, 1e4
        ch, pp, aa = elige(0.0)
        if aa < 0:
            ch, pp, aa = elige(hi)
            if aa < 0:
                continue
            for _ in range(40):
                mid = (lo + hi) / 2
                c2, p2, a2 = elige(mid)
                if a2 >= 0:
                    hi, ch, pp, aa = mid, c2, p2, a2
                else:
                    lo = mid
        if pp > best:
            best, arg = pp, ('suave', [int(js[qs[c]]) for c in ch])
    return arg


def _sumas_politica(D, pol):
    """pol -> {m: (nD,)} y {m: (nD,24)} por hora."""
    tipo = pol[0]
    if tipo == 'static':
        k = pol[1]
        return {m: D['X'][m][k].sum(-1) for m in METS}, {m: D['Xh'][m][k] for m in METS}
    if tipo == 'f3':
        _, a, b, i, j = pol
        S, Sh = cartera_f3(D, a, b, i, j)
        return S, Sh
    if tipo == 'reg':
        _, nomr, alto, i, j = pol
        Xw = {m: np.where(alto, D['X'][m][i], D['X'][m][j]) for m in METS}
        return {m: Xw[m].sum(-1) for m in METS}, {m: Xw[m].reshape(D['nD'], 24, 12).sum(-1) for m in METS}
    if tipo == 'suave':
        ch = pol[1]
        Sh = {m: np.stack([D['Xh'][m][ch[hh]][:, hh] for hh in range(24)], 1) for m in METS}
        return {m: Sh[m].sum(-1) for m in METS}, Sh
    raise ValueError(tipo)


def cirugia(D, uni='HOY_TS', base_k=None, n_flip=4000):
    js = universo(D, uni)
    M = compat(D, js, uni)
    np.fill_diagonal(M, False)
    nD = D['nD']
    frs = franjas()
    bord = {0, 4, 8, 12, 13, 16, 20, 21, 24}
    grueso = [(a, b) for (a, b) in frs if a in bord and b in bord]
    UMB = CE.UMBRALES_RV

    def lab_pool(tr):
        return [(f'pool>{u}', np.isnan(D['rvp']) | (D['rvp'] > thr)) for u, thr in UMB.items()]

    def lab_coin(tr):
        v = D['rvc'][tr]
        out = []
        for q in (0.25, 0.5, 0.75):
            thr = float(np.nanquantile(v, q))                                    # cuantil SOLO de los dias de entrenamiento (causal frente al dia de prueba)
            out.append((f'{D["c"]}>q{int(q * 100)}tr', np.isnan(D['rvc']) | (D['rvc'] > thr)))
        return out

    def lab_us_pool(tr):
        hh = np.repeat(np.arange(24), 12)[None, :].repeat(nD, 0)
        us = (hh >= US[0]) & (hh < US[1])
        return [(f'US&pool>{u}', us & (np.isnan(D['rvp']) | (D['rvp'] > thr))) for u, thr in UMB.items()]
    procs = {
        'S0_base_maximin': lambda tr: ('static', max(([k for k in js if D['X']['A'][k][tr].sum() >= 0] or list(js)), key=lambda k: np.min(D['X']['P'][k][tr].sum(-1) / D['Ud'][tr]))),
        'S0b_base_maximin_sinAS': lambda tr: ('static', max(list(js), key=lambda k: np.min(D['X']['P'][k][tr].sum(-1) / D['Ud'][tr]))),
        'S1_F3_suma': lambda tr: ('f3',) + _sel_f3(D, js, M, tr, frs, 'suma'),
        'S2_F3_maximin': lambda tr: ('f3',) + _sel_f3(D, js, M, tr, frs, 'maximin'),
        'S3_F3_meseta_suma': lambda tr: ('f3',) + _sel_f3(D, js, M, tr, frs, 'suma', vecin=True),
        'S4_F3_meseta_maximin': lambda tr: ('f3',) + _sel_f3(D, js, M, tr, frs, 'maximin', vecin=True),
        'S5_F3_grueso_maximin': lambda tr: ('f3',) + _sel_f3(D, js, M, tr, grueso, 'maximin'),
        'S6_REG_pool_maximin': lambda tr: ('reg',) + _sel_reg(D, js, M, tr, lab_pool, 'maximin'),
        'S7_REG_moneda_maximin': lambda tr: ('reg',) + _sel_reg(D, js, M, tr, lab_coin, 'maximin'),
        'S8_US_x_pool_maximin': lambda tr: ('reg',) + _sel_reg(D, js, M, tr, lab_us_pool, 'maximin'),
        'S9_hora_suave_s2': lambda tr: _sel_suave(D, js, M, tr, 2.0),
        'S10_hora_suave_s4': lambda tr: _sel_suave(D, js, M, tr, 4.0),
    }
    res = {}
    dlt = {}                                                                     # OOS (prueba) por (dia, hora): P_proc - P_base
    oos_h = {}
    for pn, fn in procs.items():
        folds = []
        Ph_oos = np.zeros((nD, 24))
        Ah_oos = np.zeros((nD, 24))
        Ch_oos = np.zeros((nD, 24))
        for t in range(nD):
            tr = [x for x in range(nD) if x != t]
            try:
                pol = fn(tr)
            except TypeError:
                pol = None
            if pol is None:
                folds.append(dict(test=D['dias'][t], eleccion=None))
                continue
            S, Sh = _sumas_politica(D, pol)
            Ph_oos[t], Ah_oos[t], Ch_oos[t] = Sh['P'][t], Sh['A'][t], Sh['C'][t]
            desc = (nom(D, pol[1]) if pol[0] == 'static' else (f'[{pol[1]},{pol[2]}):{nom(D, pol[3])} | fuera:{nom(D, pol[4])}' if pol[0] == 'f3' else
                    (f'{pol[1]}:{nom(D, pol[3])} | resto:{nom(D, pol[4])}' if pol[0] == 'reg' else 'hora->celda ' + ','.join(sorted({nom(D, k) for k in pol[1]})))))
            folds.append(dict(test=D['dias'][t], regimen=REG[D['dias'][t]], eleccion=desc, pnl_test=float(S['P'][t]), ev_lado_test=float(S['P'][t] / D['Ud'][t]),
                              as_test=(float(S['A'][t] / S['C'][t]) if S['C'][t] > 0 else None), A_test=float(S['A'][t]), C_test=float(S['C'][t])))
        oos_h[pn] = (Ph_oos, Ah_oos, Ch_oos)
        res[pn] = dict(folds=folds)
    k0 = [k for k, x in enumerate(D['info']) if x['celda'] == 'P0C8' and x['t_stop'] == 60 and not x['asentar']][0]
    Pb = D['Xh']['P'][k0]                                                         # referencia FIJA (no elegida): P0C8 = B actual; mismo dia => mismo regimen
    rng = np.random.default_rng(SEM)
    sg = rng.choice((-1.0, 1.0), size=(n_flip, nD, 24))
    T, Tn = {}, {}
    for pn in procs:
        d = oos_h[pn][0] - Pb
        dlt[pn] = d
        T[pn] = float(d.sum())
        Tn[pn] = np.einsum('bdh,dh->b', sg, d)
    sd = {pn: float(Tn[pn].std()) or 1.0 for pn in Tn}
    mx = np.max(np.stack([np.abs(Tn[pn]) / sd[pn] for pn in Tn]), 0)
    praw = {pn: float((np.abs(Tn[pn]) >= abs(T[pn]) - 1e-12).mean()) for pn in Tn}
    padj = {pn: float((mx >= abs(T[pn]) / sd[pn] - 1e-12).mean()) for pn in Tn}
    orden = sorted(praw, key=lambda k: praw[k])
    m = len(orden)
    bh = {}
    prev = 1.0
    for r, pn in reversed(list(enumerate(orden, 1))):
        prev = min(prev, praw[pn] * m / r)
        bh[pn] = prev
    for pn in procs:
        Ph_oos, Ah_oos, Ch_oos = oos_h[pn]
        f = res[pn]['folds']
        res[pn]['oos'] = dict(por_dia=[x.get('pnl_test') for x in f], A_pool=float(Ah_oos.sum()), as_pool_oos=(float(Ah_oos.sum() / Ch_oos.sum()) if Ch_oos.sum() > 0 else None),
                              pliegues_as_ge0=int(sum(1 for x in f if x.get('A_test') is not None and x['A_test'] >= 0)),
                              pliegues_pnl_pos_y_as=int(sum(1 for x in f if x.get('A_test') is not None and x['A_test'] >= 0 and x['pnl_test'] > 0)),
                              regA_pnl=float(sum(x.get('pnl_test') or 0 for x in f if x.get('regimen') == 'A')), regB_pnl=float(sum(x.get('pnl_test') or 0 for x in f if x.get('regimen') == 'B')))
        if pn in T:
            res[pn]['delta_vs_base'] = dict(por_dia=dlt[pn].sum(1).tolist(), pliegues_pos=int((dlt[pn].sum(1) > 0).sum()), p_raw=praw[pn], p_maxT=padj[pn], q_BH=bh[pn],
                                            regA=float(dlt[pn][D['reg'] == 'A'].sum()), regB=float(dlt[pn][D['reg'] == 'B'].sum()))
    return dict(universo=uni, procedimientos=res, referencia='P0C8 T60 (fija)', nota='LODO: elegir con 2 dias (XRP 1), medir el dia apartado; delta vs P0C8 por dia (mismo dia => mismo regimen). p por sign-flip de bloques dia-hora (anticonservador si hay correlacion intradia); max-T studentizado y BH q=0,10 sobre los procedimientos.')


# ------------------------------------------------------------------ 4) buscador de carteras aditivas (base + piezas)
def contrib(D, base_k, piezas):
    """piezas: lista de (a,b,k). -> metricas de base sola, cartera, y contribucion incremental de cada pieza (sola sobre la base y Shapley si 2)."""
    def sumas(ps):
        z_all = np.zeros(24, bool)
        S = {m: np.zeros(D['nD']) for m in METS}
        for (a, b, k) in ps:
            z = mask_h(a, b)
            for m in METS:
                S[m] += D['Xh'][m][k][:, z].sum(-1)
            z_all |= z
        for m in METS:
            S[m] += D['Xh'][m][base_k][:, ~z_all].sum(-1)
        return S
    b0 = sumas([])
    full = sumas(piezas)
    out = dict(base=met(D, b0), cartera=met(D, full), piezas=[])
    for q, p in enumerate(piezas):
        solo = sumas([p])
        resto = sumas([x for r, x in enumerate(piezas) if r != q])
        dP_solo = (solo['P'] - b0['P']).tolist()
        dP_marg = (full['P'] - resto['P']).tolist()
        dA_solo = float(solo['A'].sum() - b0['A'].sum())
        dA_marg = float(full['A'].sum() - resto['A'].sum())
        out['piezas'].append(dict(franja=f'[{p[0]},{p[1]})', celda=nom(D, p[2]), dP_solo_por_dia=dP_solo, dP_marginal_por_dia=dP_marg,
                                  dP_shapley_por_dia=((np.array(dP_solo) + np.array(dP_marg)) / 2).tolist(), dA_solo=dA_solo, dA_marginal=dA_marg))
    return out


def k2(D, base_k, uni='HOY_TS', paso=1, top_n=30):
    """base fija + 2 piezas en franjas disjuntas (3 bloques; NECESITA_CODIGO_MULTI en el ejecutor). Cuenta EXHAUSTIVA en el grupo (W,banda,T) de la base."""
    js = universo(D, uni)
    xb = D['info'][base_k]
    js = np.array([k for k in js if (D['info'][k]['w'], D['info'][k]['banda'], D['info'][k]['t_stop']) == (xb['w'], xb['banda'], xb['t_stop'])], int)
    nD = D['nD']
    ia = np.where(D['reg'] == 'A')[0]
    ib = np.where(D['reg'] == 'B')[0]
    bnds = list(range(0, 25, paso))
    niv = dict(total=0, ev_reg_y_as=0, todos_dias=0, loo_as=0)
    top = []
    Xb = {m: D['Xh'][m][base_k] for m in METS}                                  # (nD,24)
    for a, b, c, d in itertools.combinations_with_replacement(bnds, 4):
        if not (a < b <= c < d) or (a == 0 and d == 24 and b == c):
            continue
        z1, z2 = mask_h(a, b), mask_h(c, d)
        rest = ~(z1 | z2)
        I1 = {m: D['Xh'][m][js][:, :, z1].sum(-1) for m in METS}
        I2 = {m: D['Xh'][m][js][:, :, z2].sum(-1) for m in METS}
        R0 = {m: Xb[m][:, rest].sum(-1) for m in METS}
        S = {m: I1[m][:, None, :] + I2[m][None, :, :] + R0[m][None, None, :] for m in ('P', 'A')}
        valid = np.ones((len(js), len(js)), bool)
        qb = np.where(js == base_k)[0]
        if len(qb):
            valid[qb[0], :] = False
            valid[:, qb[0]] = False
        if b == c:
            np.fill_diagonal(valid, False)
        niv['total'] += int(valid.sum())
        pA = S['P'][:, :, ia].sum(-1)
        pB = S['P'][:, :, ib].sum(-1) if len(ib) else np.ones_like(pA)
        As = S['A'].sum(-1)
        c3 = valid & (pA > 0) & (pB > 0) & (As >= 0)
        c4 = c3 & (S['P'] > 0).all(-1)
        loo = np.ones_like(c4)
        for t in range(nD):
            loo &= (As - S['A'][:, :, t]) >= 0
        c5 = c4 & loo
        niv['ev_reg_y_as'] += int(c3.sum()); niv['todos_dias'] += int(c4.sum()); niv['loo_as'] += int(c5.sum())
        if c5.any():
            sc = (S['P'] / D['Ud'][None, None, :]).min(-1)
            ii, jj = np.where(c5)
            o = np.argsort(-sc[ii, jj])[:top_n]
            for q in o:
                top.append((float(sc[ii[q], jj[q]]), a, b, int(js[ii[q]]), c, d, int(js[jj[q]])))
    top.sort(key=lambda r: -r[0])
    return dict(base=nom(D, base_k), n_piezas=len(js), niveles=niv, top=top[:top_n])


def cartera(D, bases, ks=(1, 2)):
    out = dict(conteos_f3={}, k2={}, mejores={})
    for uni in ('HOY', 'HOY_TS', 'PIEZAS', 'AMPLIO'):
        r = cuenta_f3(D, uni)
        best = []
        for (sc, a, b, i, j, loo, asd) in r['top_loo'][:60]:
            S, Sh = cartera_f3(D, a, b, i, j)
            v = vecinos(D, uni, a, b, i, j)
            best.append(dict(franja=f'[{a},{b})', dentro=nom(D, i), fuera=nom(D, j), maximin_ev_lado=sc, as_cada_dia=asd, vecinos=v, contrib=contrib(D, j, [(a, b, i)])))
            if len(best) >= 12:
                break
        r['mejores_loo'] = best
        r['top'] = [(sc, f'[{a},{b})', nom(D, i), nom(D, j), loo, asd) for (sc, a, b, i, j, loo, asd) in r['top'][:30]]
        r['top_loo'] = [(sc, f'[{a},{b})', nom(D, i), nom(D, j), loo, asd) for (sc, a, b, i, j, loo, asd) in r['top_loo'][:100]]
        out['conteos_f3'][uni] = r
    if 2 in ks:
        for bk in bases:
            r = k2(D, bk)
            r['mejores'] = [dict(maximin_ev_lado=sc, piezas=[f'[{a},{b}):{nom(D, i)}', f'[{c},{d}):{nom(D, j)}'], contrib=contrib(D, bk, [(a, b, i), (c, d, j)]))
                            for (sc, a, b, i, c, d, j) in r['top'][:8]]
            r['top'] = [(sc, f'[{a},{b}):{nom(D, i)}', f'[{c},{d}):{nom(D, j)}') for (sc, a, b, i, c, d, j) in r['top']]
            out['k2'][nom(D, bk)] = r
    return out


def lodo_cartera(D, uni='HOY_TS'):
    """LODO del BUSCADOR: elegir la cartera de 2 bloques con mejor maximin y AS>=0 en los dias de entrenamiento (con meseta de fronteras) -> medir el dia apartado."""
    js = universo(D, uni)
    M = compat(D, js, uni)
    np.fill_diagonal(M, False)
    out = []
    for t in range(D['nD']):
        tr = [x for x in range(D['nD']) if x != t]
        for vec in (False, True):
            arg = _sel_f3(D, js, M, tr, franjas(), 'maximin', vecin=vec)
            if arg is None:
                out.append(dict(test=D['dias'][t], meseta=vec, eleccion=None))
                continue
            a, b, i, j = arg
            S, _ = cartera_f3(D, a, b, i, j)
            out.append(dict(test=D['dias'][t], regimen=REG[D['dias'][t]], meseta=vec, eleccion=f'[{a},{b}):{nom(D, i)} | fuera:{nom(D, j)}', pnl_test=float(S['P'][t]),
                            ev_lado_test=float(S['P'][t] / D['Ud'][t]), as_test=(float(S['A'][t] / S['C'][t]) if S['C'][t] > 0 else None)))
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=('base', 'xrp', 'cirugia', 'cartera', 'todo'))
    ap.add_argument('--monedas', default='eth,sol,xrp')
    ap.add_argument('--tabla-ext', default='')
    ap.add_argument('--sin-k2', action='store_true')
    a = ap.parse_args(argv)
    ok, mot = CE.puerta(False)
    if not ok:
        print('PUERTA cerrada:', mot)
        return 4
    meta = dict(creado=utc(), script_sha256=sha(os.path.abspath(__file__)), etiqueta='PEGADO por ventana; DEV in-sample, solo suelo lo; SOLO para ordenar (gate DATA_INTEGRITY_GATE_4dic)',
                regimenes_fee={'A': '0,07 (16,17-N)', 'B': '0,01 (25-N)'}, tabla_ext=a.tabla_ext or None)
    for c in a.monedas.split(','):
        D = carga(c, a.tabla_ext or None)
        meta_c = dict(meta, moneda=c, dias=D['dias'], ustar_por_dia=D['Ud'].tolist(), opciones_unicas=D['K'], opciones_brutas=D['n_brutas'], fuentes=D['fuentes'])
        if a.cmd in ('base', 'todo'):
            r = base(D)
            guarda(f'base_{c}.json', dict(meta_c, **r))
            print(c, 'BASE top maximin:', [(x['nombre'], round(x['maximin_ev_lado'], 4), round(x['as_pool'], 4)) for x in r['filas'][:5]])
        if a.cmd in ('xrp', 'todo') and c == 'xrp':
            r = xrp(D)
            guarda('xrp_franjas_2dias.json', dict(meta_c, **r))
            print('XRP franjas:', r['n'])
        if a.cmd in ('cirugia', 'todo'):
            r = cirugia(D)
            guarda(f'cirugia_{c}.json', dict(meta_c, **r))
            print(c, 'CIRUGIA:', {k: (v.get('delta_vs_base', {}).get('pliegues_pos'), v['oos']['pliegues_as_ge0'], round(v.get('delta_vs_base', {}).get('p_maxT', 1), 3)) for k, v in r['procedimientos'].items()})
        if a.cmd in ('cartera', 'todo'):
            bases = [k for k in range(D['K']) if nom(D, k) in BASES_K2.get(c, ())]
            r = cartera(D, bases, ks=(1,) if a.sin_k2 else (1, 2))
            r['lodo_buscador'] = lodo_cartera(D)
            guarda(f'cartera_{c}.json', dict(meta_c, **r))
            print(c, 'CARTERA conteos:', {u: (v['niveles_2bloques']['ev_reg_y_as'], v['niveles_2bloques']['todos_dias'], v['niveles_2bloques']['loo_as'], v['estaticas']['ev_reg_y_as']) for u, v in r['conteos_f3'].items()})
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
