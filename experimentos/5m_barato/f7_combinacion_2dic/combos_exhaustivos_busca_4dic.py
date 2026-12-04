#!/usr/bin/env python3
"""combos_exhaustivos_busca_4dic.py (polymarket-quantum-alpha-miner, 4-Dic) -- busqueda EXHAUSTIVA de carteras por moneda sobre la tabla POR VENTANA
de combos_exhaustivos_4dic.py (tabla_<coin>.npz + etiquetas.npz). Solo lectura. 0 sims, 0 ordenes, 0 red. Todo es PEGADO por ventana: HIPOTESIS hasta sim exacta.

Opcion = celda exacta F7 (W1 c8, B_ exacta, P0C8) x variante emulada (t_stop 60/120/150/180 x ASENTAR 0/1) [+ OFF]. Duplicados exactos (L030 == vigente, etc.) se colapsan.
Objetivo por moneda: max PnL (fee real, 'principal') s.a. AS ABSOLUTA = sum A / sum C >= tau (cociente de SUMAS ponderado por EUR q*L; tau = 0 criterio Javi 4-Dic).
Universos: HOY (DESPLEGABLE, t60, sin ASENTAR; en carteras misma W y misma banda: lo que expresa bk_f7_config conmuta) | HOY_OFF (+ apagar franja) |
           PIEZAS (DESPLEGABLE + P0C8 x 8 variantes; necesita t_stop/asentar por moneda) | AMPLIO (+ gatillos PA/G3, dup1, OFF).
Familias: F1 estatica | F2 US [13,21) | F3 276 franjas contiguas | F4 regimen rv60_pool alto/bajo (7 umbrales de POBLACION, sin EV) | F5 regimen x US (PD) | G* rejillas 8h..1h (PD).
Honestidad: LODO por dias (seleccion en train, evaluacion en el dia apartado), max-T por inversion de signo de bloques (dia, hora) del Delta PnL vs P0C8 (nulo = maximo SIN
restriccion de AS: conservador), version por dias (sin potencia: p_min 1/8 o 1/4), BH sobre estaticas, error tipico de la AS por bootstrap de horas dentro del dia."""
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

ORDEN = ('xrp', 'eth', 'sol')                 # XRP primero (encargo)
US_H = (13, 21)                               # = f7_camplio_p2 (hora UTC de inicio de la ventana en [13,21))
TAUS = (-0.03, -0.02, -0.01, -0.005, 0.0, 0.005, 0.01, 0.02)
N_PERM = 2000
N_BOOT = 1000
SEMILLA = 20261204
DQ_MIN = 1e-4                                 # EUR: discretizacion minima de la restriccion en la PD (redondeo hacia ABAJO = conservador)
ANCHO_MAX = 300000
GRIDS = (('G3x8h', 8), ('G4x6h', 6), ('G6x4h', 4), ('G8x3h', 3), ('G12x2h', 2), ('G24x1h', 1))
UNIVERSOS = ('HOY', 'HOY_OFF', 'PIEZAS', 'AMPLIO')
METS = ('P', 'A', 'C', 'COSTE', 'R')
OUTJ = CE.P + '/COMBOS_EXHAUSTIVOS_4dic.json'
OUTL = CE.OUT + '/listas'
LISTA_MAX_FILAS = 400000
ETQ_SIM = 'SIM_PW_ETIQUETA_POR_MONEDA(si franjas distintas entre monedas)'


def log(*a):
    print(CE.utc(), *a, flush=True)


# ------------------------------------------------------------------ datos por moneda
def prepara(c):
    T = CE.carga_tabla(c)
    cel = [str(x) for x in T['celdas']]
    var = [tuple(int(y) for y in v) for v in T['variantes']]
    dias = [str(x) for x in T['dias']]
    nC, nV, nD, NW = T['P'].shape
    X = {m: T[m].reshape(nC * nV, nD, NW) for m in METS}
    info = []
    for i in range(nC):
        f = CE.familia(cel[i])
        for v in range(nV):
            ts, asn = var[v]
            info.append(dict(celda=cel[i], t_stop=ts, asentar=asn, **{k: f[k] for k in ('clase', 'banda', 'w', 'k_sem', 'calma', 'g', 'hold', 'f', 'dup')}))

    def prio(k):                                                               # representante de cada grupo de duplicados exactos: SIEMPRE el mas desplegable
        x = info[k]                                                            # (fix 4-Dic 09:40Z: un grupo {G3, sinG} quedaba representado por G3 y el sinG
        n = x['celda']                                                         #  desplegable desaparecia de HOY/PIEZAS)
        cl = {'DESPLEGABLE': 0, 'P0C8': 1, 'REQUIERE_DUP': 2, 'NO_DESPLEGABLE_GATILLO': 3}[x['clase']]
        p = 0 if n.startswith('W1_') else (1 if n == 'P0C8' else (2 if '_vigente_' in n else (3 if '_G0_' in n else 4)))
        return (x['t_stop'] != 60, x['asentar'], cl, p, n, x['t_stop'])
    vista, rep = {}, {}
    for k in sorted(range(nC * nV), key=prio):
        h = hashlib.sha1(b''.join(np.ascontiguousarray(X[m][k]).tobytes() for m in ('P', 'A', 'C', 'R'))).hexdigest()
        if h in vista:
            rep[k] = vista[h]
        else:
            vista[h] = k
            rep[k] = k
    keep = np.array(sorted(set(rep.values())))
    pos = {int(k): i for i, k in enumerate(keep)}
    alias = {}
    for k, r in rep.items():
        if k != r:
            alias.setdefault(pos[r], []).append(k)
    Xk = {m: X[m][keep] for m in METS}
    K = len(keep)
    E = CE.carga_etiquetas()
    rv = np.stack([E[f'rv60_pool__{d}'] for d in dias])                       # (nD, 288), causal (muestras < t_w)
    fine = {'H': {m: Xk[m].reshape(K, nD, 24, 12).sum(-1) for m in METS}}
    hmap = {'H': np.arange(24)}
    for u, thr in CE.UMBRALES_RV.items():
        alto = np.isnan(rv) | (rv > thr)                                       # NaN => alto (fail-closed, = f7_pw_labels)
        fine[f'R_{u}'] = {m: np.stack([(Xk[m] * (~alto)[None]).reshape(K, nD, 24, 12).sum(-1), (Xk[m] * alto[None]).reshape(K, nD, 24, 12).sum(-1)], -1).reshape(K, nD, 48) for m in METS}
        hmap[f'R_{u}'] = np.arange(48) // 2
    Uh = T['U'].reshape(nD, 24, 12).sum(-1)
    k0full = [k for k in range(nC * nV) if info[k]['celda'] == 'P0C8' and info[k]['t_stop'] == 60 and not info[k]['asentar']][0]
    frac_alto = {u: round(float((np.isnan(rv) | (rv > thr)).mean()), 4) for u, thr in CE.UMBRALES_RV.items()}
    return dict(c=c, dias=dias, nD=nD, K=K, keep=keep, info=info, rep=rep, pos=pos, alias=alias, fine=fine, hmap=hmap, U=Uh, k0=pos[rep[k0full]], frac_alto=frac_alto,
                nan_rv=int(np.isnan(rv).sum()), n_opciones_brutas=nC * nV)


def inf_j(D, j):
    return None if j < 0 else D['info'][int(D['keep'][j])]


def nom_j(D, j):
    if j < 0:
        return 'OFF'
    x = inf_j(D, j)
    p = ([f"T{x['t_stop']}"] if x['t_stop'] != 60 else []) + (['ASENTAR'] if x['asentar'] else [])
    return x['celda'] + ('' if not p else '+' + '+'.join(p))


def opciones(D, uni):
    sel = []
    for j in range(D['K']):
        x = inf_j(D, j)
        base = x['t_stop'] == 60 and not x['asentar']
        if uni in ('HOY', 'HOY_OFF'):
            ok = x['clase'] == 'DESPLEGABLE' and base
        elif uni == 'PIEZAS':
            ok = x['clase'] in ('DESPLEGABLE', 'P0C8')
        else:
            ok = True
        if ok:
            sel.append(j)
    off = uni in ('HOY_OFF', 'AMPLIO')
    js = np.array(sel + ([-1] if off else []), int)
    if uni in ('HOY', 'HOY_OFF'):                                              # bk_f7_config conmuta: dentro de franja NO cambia W ni banda
        gk = [(None if j < 0 else (inf_j(D, j)['w'], inf_j(D, j)['banda'])) for j in js]
        grupos = sorted({g for g in gk if g is not None})
        G = [np.array([i for i, g in enumerate(gk) if g == gg or g is None], int) for gg in grupos]
    else:
        G = [np.arange(len(js))]
    comp = np.zeros((len(js), len(js)), bool)
    for g in G:
        comp[np.ix_(g, g)] = True
    return js, G, comp


# ------------------------------------------------------------------ familias: bloques sobre celdas finas
def familias():
    fam = []
    h = np.arange(24)
    fam.append(dict(nombre='F1_estatica', subs=[dict(fino='H', M=np.ones((24, 1)), parts=np.array([[0]]), desc=['24h'])], pd=False))
    us = ((h >= US_H[0]) & (h < US_H[1])).astype(float)
    fam.append(dict(nombre='F2_US13-21', subs=[dict(fino='H', M=np.stack([us, 1 - us], 1), parts=np.array([[0, 1]]), desc=['US[13,21)', 'resto'])], pd=False))
    fr = [(h0, h1) for h0 in range(24) for h1 in range(h0 + 1, 25) if not ((h0, h1) == (0, 24) or (h1 == 24 and h0 > 0))]
    Mf = np.stack([((h >= a) & (h < b)).astype(float) for a, b in fr], 1)
    n3 = len(fr)
    fam.append(dict(nombre='F3_franja', subs=[dict(fino='H', M=np.concatenate([Mf, 1 - Mf], 1), parts=np.array([[i, n3 + i] for i in range(n3)]),
                                                   desc=[f'[{a},{b})' for a, b in fr] + [f'fuera[{a},{b})' for a, b in fr])], pd=False))
    subs4, subs5 = [], []
    r = np.arange(48) % 2
    hh = np.arange(48) // 2
    usf = (hh >= US_H[0]) & (hh < US_H[1])
    for u in CE.UMBRALES_RV:
        subs4.append(dict(fino=f'R_{u}', M=np.stack([(r == 1), (r == 0)], 1).astype(float), parts=np.array([[0, 1]]), desc=[f'alto>{u}', f'bajo<={u}'], u=u))
        subs5.append(dict(fino=f'R_{u}', M=np.stack([(r == 1) & usf, (r == 1) & ~usf, (r == 0) & usf, (r == 0) & ~usf], 1).astype(float), parts=np.array([[0, 1, 2, 3]]),
                          desc=[f'alto>{u}&US', f'alto>{u}&resto', f'bajo<={u}&US', f'bajo<={u}&resto'], u=u))
    fam.append(dict(nombre='F4_regimen', subs=subs4, pd=False))
    fam.append(dict(nombre='F5_regimenxUS', subs=subs5, pd=True))
    for nom, s in GRIDS:
        M = np.stack([((h >= a) & (h < a + s)).astype(float) for a in range(0, 24, s)], 1)
        fam.append(dict(nombre=nom, subs=[dict(fino='H', M=M, parts=np.array([list(range(M.shape[1]))]), desc=[f'[{a},{a + s})' for a in range(0, 24, s)])], pd=True))
    return fam


def bloque_sumas(D, fino, M, js):
    """-> {m: (n_opc, nD, nb)} sumas por opcion, dia y bloque (fila OFF = 0)."""
    F = D['fine'][fino]
    out = {}
    for m in METS:
        Fj = np.where((js >= 0)[:, None, None], F[m][np.maximum(js, 0)], 0.0)
        out[m] = np.einsum('kdf,fb->kdb', Fj, M)
    return out


# ------------------------------------------------------------------ seleccion
def pareto(P, a):
    o = np.lexsort((-P, -a))
    keep, best = [], -np.inf
    for k in o:
        if P[k] > best + 1e-12:
            keep.append(k)
            best = P[k]
    return np.array(keep, int)


def mckp(Pb, ab, dq=None):
    """max sum P s.a. sum a >= 0 (a discretizado hacia ABAJO => la eleccion es factible siempre; puede perder optimos con sum a en [0, B*dq)).
    dq adaptativo: el mas fino que deja el ancho de estados <= ANCHO_MAX (minimo DQ_MIN). -> (val, eleccion) | (None, None)."""
    if dq is None:
        rango = sum(float(a.max() - a.min()) for a in ab)
        dq = max(DQ_MIN, rango / ANCHO_MAX)
    ints = [np.floor(a / dq + 1e-9).astype(np.int64) for a in ab]
    if sum(int(x.max()) for x in ints) < 0:
        return None, None
    dp = np.zeros(1)
    base = 0
    backs = []
    for P, a in zip(Pb, ints):
        amin, amax = int(a.min()), int(a.max())
        new = np.full(len(dp) + amax - amin, -np.inf)
        arg = np.full(len(new), -1, np.int32)
        for k in range(len(P)):
            sh = int(a[k]) - amin
            cand = dp + P[k]
            seg = new[sh:sh + len(dp)]
            m = cand > seg
            if m.any():
                seg[m] = cand[m]
                arg[sh:sh + len(dp)][m] = k
        backs.append((arg, amin))
        base += amin
        dp = new
    i0 = max(0, -base)
    if i0 >= len(dp) or not np.isfinite(dp[i0:]).any():
        return None, None
    idx = i0 + int(np.argmax(dp[i0:]))
    val = float(dp[idx])
    ele = []
    for (arg, amin), a in zip(reversed(backs), reversed(ints)):
        k = int(arg[idx])
        ele.append(k)
        idx -= int(a[k]) - amin
    return val, ele[::-1]


def selecciona(BS, G, comp, parts, dsel, taus, es_pd, cuenta=None):
    """mejor eleccion por tau (max P s.a. A - tau C >= 0, C > 0) sobre las particiones. -> ({tau: (val, i_part, eleccion) | None}, conteos, filas).
    cuenta: dict(taus, lista, dmin) => conteos (estatica / 2 bloques) y filas (array: particion, i, j, pnl, as, ev_eur, dias_pnl_pos) con pnl>0 y AS >= -dmin."""
    S = {m: BS[m][:, dsel].sum(1) for m in METS}                              # (n, nb)
    best = {t: None for t in taus}
    cnt = None if cuenta is None else {t: [0, 0] for t in cuenta['taus']}
    filas = [] if (cuenta is not None and cuenta.get('lista')) else None
    nfil = 0
    nb = parts.shape[1]
    dix = np.nonzero(dsel)[0]
    if nb == 1:
        for ip, (b,) in enumerate(parts):
            P, A, C = S['P'][:, b], S['A'][:, b], S['C'][:, b]
            for t in taus:
                ok = (C > 0) & (A - t * C >= -1e-9)
                if ok.any():
                    i = int(np.argmax(np.where(ok, P, -np.inf)))
                    if best[t] is None or P[i] > best[t][0]:
                        best[t] = (float(P[i]), ip, [i])
            if cuenta is not None:
                Pd = BS['P'][:, dix, b]
                tod = (Pd > 0).all(1)
                for t in cuenta['taus']:
                    o2 = (C > 0) & (A - t * C >= -1e-9) & (P > 0)
                    cnt[t][0] += int(o2.sum())
                    cnt[t][1] += int((o2 & tod).sum())
                if filas is not None:
                    ii = np.nonzero((C > 0) & (P > 0) & (A >= -cuenta['dmin'] * C))[0]
                    if len(ii):
                        co = S['COSTE'][ii, b]
                        filas.append(np.column_stack([np.full(len(ii), ip), ii, np.full(len(ii), -1), P[ii], A[ii] / C[ii],
                                                      np.where(co > 0, P[ii] / np.where(co > 0, co, 1.0), np.nan), (Pd[ii] > 0).sum(1)]))
    elif nb == 2 and not es_pd:
        for ip, (b1, b2) in enumerate(parts):
            PM = S['P'][:, b1][:, None] + S['P'][:, b2][None, :]
            AM = S['A'][:, b1][:, None] + S['A'][:, b2][None, :]
            CM = S['C'][:, b1][:, None] + S['C'][:, b2][None, :]
            V = comp & (CM > 0)
            for t in taus:
                ok = V & (AM - t * CM >= -1e-9)
                if ok.any():
                    f = np.where(ok, PM, -np.inf)
                    ix = int(np.argmax(f))
                    i, j = divmod(ix, f.shape[1])
                    if best[t] is None or f[i, j] > best[t][0]:
                        best[t] = (float(f[i, j]), ip, [i, j])
            if cuenta is not None:
                tod = np.ones(PM.shape, bool)
                ndp = np.zeros(PM.shape, np.int8)
                for d in dix:
                    pdd = (BS['P'][:, d, b1][:, None] + BS['P'][:, d, b2][None, :]) > 0
                    tod &= pdd
                    ndp += pdd
                for t in cuenta['taus']:
                    o2 = V & (AM - t * CM >= -1e-9) & (PM > 0)
                    cnt[t][0] += int(o2.sum())
                    cnt[t][1] += int((o2 & tod).sum())
                if filas is not None and nfil < LISTA_MAX_FILAS:
                    ii, jj = np.nonzero(V & (PM > 0) & (AM >= -cuenta['dmin'] * CM))
                    if len(ii):
                        CO = S['COSTE'][ii, b1] + S['COSTE'][jj, b2]
                        filas.append(np.column_stack([np.full(len(ii), ip), ii, jj, PM[ii, jj], AM[ii, jj] / CM[ii, jj],
                                                      np.where(CO > 0, PM[ii, jj] / np.where(CO > 0, CO, 1.0), np.nan), ndp[ii, jj]]))
                        nfil += len(ii)
    else:
        for t in taus:
            for ip, prt in enumerate(parts):
                for g in G:
                    Pb, ab, ids = [], [], []
                    for b in prt:
                        P = S['P'][g, b]
                        a = S['A'][g, b] - t * S['C'][g, b]
                        pk = pareto(P, a)
                        Pb.append(P[pk])
                        ab.append(a[pk])
                        ids.append(g[pk])
                    val, ele = mckp(Pb, ab)
                    if val is None:
                        continue
                    ch = [int(ids[b][e]) for b, e in enumerate(ele)]
                    if sum(S['C'][k, b] for k, b in zip(ch, prt)) <= 0:
                        continue
                    if best[t] is None or val > best[t][0]:
                        best[t] = (val, ip, ch)
    return best, cnt, filas


def metricas(D, BS, prt, ch, dsel=None):
    nD = D['nD']
    dsel = np.ones(nD, bool) if dsel is None else dsel
    pd_ = {m: np.zeros(nD) for m in METS}
    for k, b in zip(ch, prt):
        for m in METS:
            pd_[m] += BS[m][k, :, b]
    s = {m: float(pd_[m][dsel].sum()) for m in METS}
    di = np.nonzero(dsel)[0]
    U = float(D['U'][dsel].sum())
    out = dict(pnl=round(s['P'], 4), pnl_dia_medio=round(s['P'] / len(di), 4), as_abs=(round(s['A'] / s['C'], 5) if s['C'] > 0 else None),
               ev_lado=(round(s['P'] / U, 5) if U > 0 else None), ev_eur=(round(s['P'] / s['COSTE'], 5) if s['COSTE'] > 0 else None), rell=int(round(s['R'])),
               coste_eur=round(s['COSTE'], 2), pnl_por_dia={D['dias'][d]: round(float(pd_['P'][d]), 3) for d in di},
               as_por_dia={D['dias'][d]: (round(float(pd_['A'][d] / pd_['C'][d]), 4) if pd_['C'][d] > 0 else None) for d in di},
               dias_pnl_pos=int((pd_['P'][di] > 0).sum()), dias_as_ge0=int(sum(1 for d in di if pd_['C'][d] > 0 and pd_['A'][d] >= 0)), n_dias=int(len(di)))
    if len(di) >= 2:
        bd = di[int(np.argmax(pd_['P'][di]))]
        rr = [d for d in di if d != bd]
        out['pnl_sin_mejor_dia'] = round(float(pd_['P'][rr].sum()), 3)
        cr = float(pd_['C'][rr].sum())
        out['as_sin_mejor_dia'] = round(float(pd_['A'][rr].sum()) / cr, 5) if cr > 0 else None
    return out, pd_


def combo_horas(D, fino, M, js, prt, ch):
    """(nD, 24) de P, A, C de la combinacion (para bootstrap)."""
    F = D['fine'][fino]
    hm = D['hmap'][fino]
    out = {}
    for m in ('P', 'A', 'C'):
        acc = np.zeros((D['nD'], F[m].shape[2]))
        for k, b in zip(ch, prt):
            j = js[k]
            if j >= 0:
                acc += F[m][j] * M[:, b][None, :]
        h = np.zeros((D['nD'], 24))
        for f in range(acc.shape[1]):
            h[:, hm[f]] += acc[:, f]
        out[m] = h
    return out


def boot_pesos(nD, rng, n=N_BOOT):
    W = np.zeros((n, nD, 24))
    for d in range(nD):
        idx = rng.integers(0, 24, (n, 24))
        for r in range(n):
            W[r, d] = np.bincount(idx[r], minlength=24)
    return W


def se_boot(H, W, base=None):
    """error tipico de la AS (y IC90 del Delta PnL vs base) por bootstrap de horas dentro del dia (cota INFERIOR del ruido: horas de un dia correlacionadas)."""
    A = np.einsum('dh,rdh->r', H['A'], W)
    C = np.einsum('dh,rdh->r', H['C'], W)
    asr = A / np.where(C > 0, C, np.nan)
    out = dict(se_as=round(float(np.nanstd(asr)), 4), p_boot_as_ge0=round(float(np.nanmean(asr >= 0)), 3))
    if base is not None:
        dP = np.einsum('dh,rdh->r', H['P'] - base['P'], W)
        out['ic90_delta_pnl_boot_horas'] = [round(float(np.percentile(dP, 5)), 3), round(float(np.percentile(dP, 95)), 3)]
    return out


def expresable(D, fam, js, ch):
    labs = set()
    xs = [inf_j(D, js[k]) for k in ch]
    for x in xs:
        if x is None:
            labs.add('NECESITA_CODIGO_OFF')
            continue
        if x['clase'] == 'NO_DESPLEGABLE_GATILLO':
            labs.add('NO_DESPLEGABLE_GATILLO(PA/G3)')
        if x['clase'] == 'REQUIERE_DUP':
            labs.add('REQUIERE_DUP')
        if x['t_stop'] != 60:
            labs.add('NECESITA_T_STOP')
        if x['asentar']:
            labs.add('NECESITA_ASENTAR(emulacion=cota)')
    jj = [int(js[k]) for k in ch]
    multi = len(set(jj)) > 1
    if multi:
        xo = [x for x in xs if x is not None]
        if len({x['w'] for x in xo}) > 1:
            labs.add('NECESITA_CODIGO_W')
        if len({x['banda'] for x in xo}) > 1:
            labs.add('NECESITA_CODIGO_BANDA')
        if any(x['clase'] == 'P0C8' for x in xo):
            labs.add('NECESITA_CODIGO_P0C8_EN_CONMUTA')
        if len({(x['t_stop'], x['asentar']) for x in xo}) > 1:
            labs.add('NECESITA_PIEZA_POR_FRANJA')
        if fam.startswith('F4') or fam.startswith('F5'):
            labs.add('NECESITA_CODIGO_REGIMEN(ejecutor; sim PW si)')
        if fam.startswith('G') or fam.startswith('F5'):
            arcs = sum(1 for i in range(len(jj)) if jj[i] != jj[i - 1])
            if fam.startswith('G') and arcs > 2:
                labs.add('NECESITA_CODIGO_MULTI(>2 franjas)')
        labs.add(ETQ_SIM)
    if not (labs - {ETQ_SIM}):
        labs.add('EXPRESABLE_HOY(conmuta 0db2029deed pendiente /code-review)' if multi else 'EXPRESABLE_HOY')
    return sorted(labs)


def describe(D, fam, sub, js, ip, ch, BS, base_h, W):
    prt = sub['parts'][ip]
    met, _ = metricas(D, BS, prt, ch)
    H = combo_horas(D, sub['fino'], sub['M'], js, prt, ch)
    out = dict(familia=fam, sub=sub.get('u'), particion=' | '.join(sub['desc'][b] for b in prt),
               bloques=[dict(bloque=sub['desc'][b], opcion=nom_j(D, js[k])) for k, b in zip(ch, prt)], **met)
    out.update(se_boot(H, W, base_h))
    out['delta_pnl_vs_p0c8'] = round(met['pnl'] - D['p0c8']['pnl'], 4)
    out['expresable'] = expresable(D, fam, js, ch)
    return out


# ------------------------------------------------------------------ max-T (inversion de signo de bloques dia x hora)
def nulo_familia(D, fam, js, G, signos):
    """T(s) = max_sub max_g max_part sum_b max_{k in g} S_s[k,b]; S_s = sum_{d,f} s_{d,h(f)} Delta_{k,d,f} (Delta vs P0C8; OFF => -P0C8). (n_signos,)"""
    out = np.full(len(signos), -np.inf)
    for sub in fam['subs']:
        F = D['fine'][sub['fino']]['P']
        hm = D['hmap'][sub['fino']]
        Fj = np.where((js >= 0)[:, None, None], F[np.maximum(js, 0)], 0.0)
        Dl = Fj - F[D['k0']][None]
        M = sub['M']
        parts = sub['parts']
        for r, s in enumerate(signos):
            S = np.einsum('kdf,df->kf', Dl, s[:, hm]) @ M
            for g in G:
                v = S[g].max(0)[parts].sum(1).max()
                if v > out[r]:
                    out[r] = v
    return out


def signos_dh(nD, rng, n):
    s = rng.choice([-1.0, 1.0], size=(n, nD, 24))
    s[0] = 1.0                                                                 # identidad incluida
    return s


def signos_dia(nD):
    return np.array([np.repeat(np.array(p, float)[:, None], 24, 1) for p in itertools.product([1.0, -1.0], repeat=nD)])


def bh(p, q=0.10):
    o = np.argsort(p)
    m = len(p)
    ok = p[o] <= q * (np.arange(1, m + 1) / m)
    kmax = int(np.nonzero(ok)[0].max()) + 1 if ok.any() else 0
    sel = np.zeros(m, bool)
    sel[o[:kmax]] = True
    return sel


# ------------------------------------------------------------------ analisis por moneda
def analiza(D, rng, unis=UNIVERSOS, fams_sel=None):
    c, nD, dias = D['c'], D['nD'], D['dias']
    t0 = time.time()
    W = boot_pesos(nD, rng)
    fam = familias()
    if fams_sel:
        fam = [f for f in fam if f['nombre'] in fams_sel]
    js_all = np.arange(D['K'])
    M1 = np.ones((24, 1))
    BSall = bloque_sumas(D, 'H', M1, js_all)
    D['p0c8'], _ = metricas(D, BSall, [0], [D['k0']])
    base_h = combo_horas(D, 'H', M1, js_all, [0], [D['k0']])
    D['p0c8'].update(se_boot(base_h, W))
    jsh, _, _ = opciones(D, 'HOY')
    ses = np.array([se_boot(combo_horas(D, 'H', M1, jsh, [0], [k]), W)['se_as'] for k in range(len(jsh))])
    dmin = float(np.nanmedian(ses))
    pot = dict(se_as_estaticas_HOY=dict(p10=round(float(np.nanpercentile(ses, 10)), 4), p50=round(dmin, 4), p90=round(float(np.nanpercentile(ses, 90)), 4), n=int(len(ses))),
               banda_error_criba=round(dmin, 4),
               nota='bootstrap de 24 horas con reemplazo dentro de cada dia: cota INFERIOR del ruido real (las horas de un dia no son independientes); por dias no hay potencia.')
    sd = signos_dh(nD, rng, N_PERM)
    sdia = signos_dia(nD)
    grp = {}
    for k, r in D['rep'].items():
        x = D['info'][k]
        if x['t_stop'] == 60 and not x['asentar']:
            grp.setdefault(r, []).append(x['celda'])
    dup_t60 = [sorted(v, key=lambda n: n != D['info'][r]['celda']) for r, v in grp.items() if len(v) > 1]
    res = dict(moneda=c, dias=dias, n_opciones_brutas=D['n_opciones_brutas'], n_opciones_unicas=D['K'], n_alias=int(sum(len(v) for v in D['alias'].values())),
               grupos_duplicados_exactos_t60=dup_t60, nan_rv60=D['nan_rv'], frac_ventanas_alto=D['frac_alto'], p0c8=D['p0c8'], potencia=pot, universos={})
    for uni in unis:
        js, G, comp = opciones(D, uni)
        n = len(js)
        ru = dict(n_opciones=int(n), n_grupos_compat=len(G), familias={})
        nulos_dh, nulos_dia, tobs = {}, {}, {}
        for f in fam:
            nom = f['nombre']
            es_pd = f['pd']
            fr = dict(frontera={}, conteos=None, lodo=None)
            nparts = sum(len(s['parts']) for s in f['subs'])
            nb = f['subs'][0]['parts'].shape[1]
            fr['n_particiones'] = int(nparts)
            fr['n_combinaciones'] = (int(nparts * (n ** nb)) if nb <= 2 else f'{nparts} x {n}^{nb} ~ 10^{nb * np.log10(max(n, 2)) + np.log10(nparts):.1f} (optimo exacto por PD, no enumerable)')
            BSs = [bloque_sumas(D, s['fino'], s['M'], js) for s in f['subs']]
            dall = np.ones(nD, bool)
            enum = nb <= 2 and not es_pd
            lista_ok = enum and (uni in ('HOY', 'HOY_OFF') or nom in ('F1_estatica', 'F2_US13-21'))
            cnt_tot = {t: [0, 0] for t in (0.0, -round(dmin, 4))} if enum else None
            filas_tot = [] if lista_ok else None
            best_t = {t: None for t in TAUS}
            for isub, (s, BS) in enumerate(zip(f['subs'], BSs)):
                cu = dict(taus=list(cnt_tot), lista=lista_ok, dmin=dmin) if enum else None
                b, cn, fl = selecciona(BS, G, comp, s['parts'], dall, TAUS, es_pd, cu)
                if cn is not None:
                    for t in cn:
                        cnt_tot[t][0] += cn[t][0]
                        cnt_tot[t][1] += cn[t][1]
                if fl:
                    filas_tot.extend(np.column_stack([np.full(len(x), isub), x]) for x in fl)
                for t in TAUS:
                    if b[t] is not None and (best_t[t] is None or b[t][0] > best_t[t][0]):
                        best_t[t] = (b[t][0], isub, b[t][1], b[t][2])
            for tau in TAUS:
                if best_t[tau] is None:
                    fr['frontera'][str(tau)] = None
                    continue
                _, isub, ip, ch = best_t[tau]
                fr['frontera'][str(tau)] = describe(D, nom, f['subs'][isub], js, ip, ch, BSs[isub], base_h, W)
                if tau == 0.0:
                    tobs[nom] = fr['frontera'][str(tau)]['delta_pnl_vs_p0c8']
            if cnt_tot is not None:
                fr['conteos'] = {f'tau={t}': dict(pnl_pos_y_as_ge_tau=v[0], ademas_pnl_pos_todos_los_dias=v[1]) for t, v in cnt_tot.items()}
            if filas_tot:
                fn = f'{OUTL}/{c}_{uni}_{nom}.npz'
                arr = np.concatenate(filas_tot, 0)
                np.savez_compressed(fn, filas=arr.astype(np.float32), columnas=np.array(['sub', 'particion', 'i', 'j', 'pnl', 'as_abs', 'ev_eur', 'dias_pnl_pos']),
                                    opciones=np.array([nom_j(D, j) for j in js]), desc_sub=np.array([str(s.get('u')) for s in f['subs']]),
                                    desc_part=np.array(['|'.join(s['desc'][b] for b in p) for s in f['subs'] for p in s['parts']]))
                fr['lista'] = dict(fichero=fn, filas=int(len(arr)), as_ge0=int((arr[:, 5] >= 0).sum()), criterio=f'pnl>0 y AS >= -{dmin:.4f} (banda de error de la criba)',
                                   truncada=bool(len(arr) >= LISTA_MAX_FILAS))
            lo = dict(pliegues=[])
            acc = dict(oP=0.0, oA=0.0, oC=0.0, bP=0.0, bA=0.0, bC=0.0)
            for d in range(nD):
                tr = np.ones(nD, bool)
                tr[d] = False
                best = None
                for isub, (s, BS) in enumerate(zip(f['subs'], BSs)):
                    bb, _, _ = selecciona(BS, G, comp, s['parts'], tr, [0.0], es_pd)
                    b = bb[0.0]
                    if b is not None and (best is None or b[0] > best[0]):
                        best = (b[0], isub, b[1], b[2])
                bp = float(BSall['P'][D['k0'], d, 0])
                acc['bP'] += bp
                acc['bA'] += float(BSall['A'][D['k0'], d, 0])
                acc['bC'] += float(BSall['C'][D['k0'], d, 0])
                if best is None:
                    lo['pliegues'].append(dict(test=dias[d], eleccion=None, p0c8_test_pnl=round(bp, 3)))
                    continue
                _, isub, ip, ch = best
                s = f['subs'][isub]
                prt = s['parts'][ip]
                _, pdd = metricas(D, BSs[isub], prt, ch)
                acc['oP'] += float(pdd['P'][d])
                acc['oA'] += float(pdd['A'][d])
                acc['oC'] += float(pdd['C'][d])
                lo['pliegues'].append(dict(test=dias[d], eleccion=' | '.join(f"{s['desc'][b]}:{nom_j(D, js[k])}" for k, b in zip(ch, prt)), train_pnl=round(best[0], 3),
                                           test_pnl=round(float(pdd['P'][d]), 3), test_as=(round(float(pdd['A'][d] / pdd['C'][d]), 4) if pdd['C'][d] > 0 else None),
                                           p0c8_test_pnl=round(bp, 3)))
            lo.update(oos_pnl=round(acc['oP'], 3), oos_as=(round(acc['oA'] / acc['oC'], 5) if acc['oC'] > 0 else None), p0c8_pnl=round(acc['bP'], 3),
                      p0c8_as=(round(acc['bA'] / acc['bC'], 5) if acc['bC'] > 0 else None), oos_delta_pnl_vs_p0c8=round(acc['oP'] - acc['bP'], 3),
                      pliegues_sin_eleccion=int(sum(1 for p in lo['pliegues'] if p['eleccion'] is None)))
            fr['lodo'] = lo
            nulos_dh[nom] = nulo_familia(D, f, js, G, sd)
            nulos_dia[nom] = nulo_familia(D, f, js, G, sdia)
            ru['familias'][nom] = fr
            log(c, uni, nom, f'n={n}', f'{time.time() - t0:.0f}s')
        glob_dh = np.max(np.stack(list(nulos_dh.values())), 0)
        glob_dia = np.max(np.stack(list(nulos_dia.values())), 0)
        for nom, fr in ru['familias'].items():
            to = tobs.get(nom)
            if to is None:
                fr['maxT'] = None
                continue
            fr['maxT'] = dict(T_obs_delta_pnl=to, p_familia_bloques_dia_hora=round(float((nulos_dh[nom] >= to - 1e-9).mean()), 4),
                              p_global_universo_bloques_dia_hora=round(float((glob_dh >= to - 1e-9).mean()), 4),
                              p_familia_por_dias=round(float((nulos_dia[nom] >= to - 1e-9).mean()), 4), p_min_por_dias=round(1.0 / len(sdia), 4),
                              p_global_universo_por_dias=round(float((glob_dia >= to - 1e-9).mean()), 4))
        F = D['fine']['H']['P']
        Fj = np.where((js >= 0)[:, None, None], F[np.maximum(js, 0)], 0.0)
        Dl = Fj - F[D['k0']][None]
        obs = Dl.sum((1, 2))
        nul = np.einsum('kdh,rdh->rk', Dl, sd)
        pk = (nul >= obs[None] - 1e-9).mean(0)
        BSst = bloque_sumas(D, 'H', M1, js)
        Ast, Cst = BSst['A'][:, :, 0].sum(1), BSst['C'][:, :, 0].sum(1)
        asok = (Cst > 0) & (Ast >= 0)
        sel_all = bh(pk)
        sel_as = np.zeros(len(pk), bool)
        if asok.any():
            sel_as[np.nonzero(asok)[0][bh(pk[asok])]] = True
        ru['BH_estaticas'] = dict(q=0.10, n_tests=int(len(pk)), descubrimientos_todas=[nom_j(D, js[k]) for k in np.nonzero(sel_all)[0]],
                                  n_as_ge0=int(asok.sum()), descubrimientos_entre_as_ge0=[nom_j(D, js[k]) for k in np.nonzero(sel_as)[0]],
                                  p_min=round(float(pk.min()), 4), opcion_p_min=nom_j(D, js[int(np.argmin(pk))]))
        res['universos'][uni] = ru
    res['segundos'] = round(time.time() - t0, 1)
    return res


# ------------------------------------------------------------------ comprobaciones cruzadas (P2 y PIEZAS)
def cruces(D, W):
    c = D['c']
    fam = familias()
    js = np.arange(D['K'])
    M1 = np.ones((24, 1))
    M2 = fam[1]['subs'][0]['M']
    BS2 = bloque_sumas(D, 'H', M2, js)
    BS1 = bloque_sumas(D, 'H', M1, js)
    base_h = combo_horas(D, 'H', M1, js, [0], [D['k0']])
    full = {D['info'][k]['celda']: k for k in range(len(D['info'])) if D['info'][k]['t_stop'] == 60 and not D['info'][k]['asentar']}

    def jx(nom):
        k = full.get(nom)
        return None if k is None else D['pos'][D['rep'][k]]

    def spec(sp):
        cel, f, banda = sp
        if f == 'ninguno' and banda == 'vigente':
            cands = [cel, f'B_{cel}_ninguno_vigente_dup0', f'B_{cel}_ninguno_L030_dup0']
        else:
            cands = [f'B_{cel}_{f}_{banda}_dup0'] + ([f'B_{cel}_{f}_L030_dup0'] if banda == 'vigente' else [])
        for nm in cands:
            if jx(nm) is not None:
                return jx(nm), nm
        return None, cands[0]
    p2 = json.load(open(CE.P + '/C_AMPLIO_P2_PARES.json'))
    filas = []
    for p in p2['por_moneda'].get(c, {}).get('pares', []):
        a, na = spec(p['us'])
        b, nb_ = spec(p['resto'])
        if a is None or b is None:
            filas.append(dict(us=na, resto=nb_, error='celda sin tabla'))
            continue
        met, _ = metricas(D, BS2, [0, 1], [a, b])
        H = combo_horas(D, 'H', M2, js, [0, 1], [a, b])
        filas.append(dict(us=nom_j(D, a), resto=nom_j(D, b), p2_pnl_dia=p.get('pnl_dia'), p2_as_abs_por_lados=p.get('as_abs'), pnl_dia=met['pnl_dia_medio'],
                          as_abs_eur=met['as_abs'], ev_eur=met['ev_eur'], dias_pnl_pos=met['dias_pnl_pos'], as_por_dia=met['as_por_dia'], **se_boot(H, W, base_h)))
    ref = {'xrp': [('W1_K6R_on_G250h250_W0_c8', -0.032, 0.002), ('W1_K6R_off_G250h250_W25_c8', -0.013, 0.012), ('P0C8', None, None)],
           'eth': [('W1_K6R_on_G250h250_W0_c8', -0.015, -0.0001), ('P0C8', None, None)],
           'sol': [('W1_K6R_on_G250h250_W0_c8', -0.0002, 0.007), ('P0C8', None, None)]}[c]
    fil2 = []
    for nom, a_base, a_t150 in ref:
        r = dict(celda=nom, piezas_as_base=a_base, piezas_as_t150=a_t150)
        for ts, asn in ((60, 0), (120, 0), (150, 0), (180, 0), (60, 1), (150, 1)):
            ks = [k for k in range(len(D['info'])) if D['info'][k]['celda'] == nom and D['info'][k]['t_stop'] == ts and D['info'][k]['asentar'] == asn]
            if not ks:
                continue
            met, _ = metricas(D, BS1, [0], [D['pos'][D['rep'][ks[0]]]])
            r[f'T{ts}{"+ASENTAR" if asn else ""}'] = dict(pnl=met['pnl'], as_abs=met['as_abs'], rell=met['rell'], ev_eur=met['ev_eur'])
        fil2.append(r)
    return dict(P2_pares_recalculados=filas, PIEZAS_reproduccion=fil2)


def busca(a):
    ok, mot = CE.puerta(a.sin_puerta)
    if not ok:
        print('PUERTA cerrada:', mot)
        return 4
    os.makedirs(OUTL, exist_ok=True)
    rng = np.random.default_rng(SEMILLA)
    man = json.load(open(CE.OUT + '/manifest_tabla.json'))
    res = dict(tipo='COMBOS_EXHAUSTIVOS_4dic', creado=CE.utc(), script_busca_sha256=CE.sha(os.path.abspath(__file__)), script_tabla_sha256=CE.sha(os.path.abspath(CE.__file__)),
               manifest_tabla=dict(creado=man['creado'], n_celdas=len(man['celdas']), tablas={k: v for k, v in man.items() if k.startswith('tabla_')}),
               parametros=dict(TAUS=TAUS, N_PERM=N_PERM, N_BOOT=N_BOOT, SEMILLA=SEMILLA, DQ_MIN=DQ_MIN, ANCHO_MAX=ANCHO_MAX, US=US_H, umbrales_rv=CE.UMBRALES_RV, variantes=CE.VARIANTES, universos=UNIVERSOS),
               por_moneda={})
    monedas = [m for m in ORDEN if (not getattr(a, 'monedas', None)) or m in a.monedas.split(',')]
    for c in monedas:
        D = prepara(c)
        log(c, 'opciones', D['n_opciones_brutas'], '->', D['K'], 'unicas')
        r = analiza(D, rng)
        r['cruces'] = cruces(D, boot_pesos(D['nD'], rng, 400))
        res['por_moneda'][c] = r
        CE.atomico_json(OUTJ + '.parcial', res)
        del D
    CE.atomico_json(OUTJ, res)
    if os.path.exists(OUTJ + '.parcial'):
        os.remove(OUTJ + '.parcial')
    log('BUSCA COMPLETE', OUTJ)
    return 0
