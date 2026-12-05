#!/usr/bin/env python3
"""am_zonas_estables_4dic.py (polymarket-quantum-alpha-miner, 4-Dic-2026; encargo chief, mision B item 4 COLA_MAESTRA_B_2dic; feedback Javi 4-Dic).
ZONAS ESTABLES de carteras (reparto franja x fase x estado) en vez del mejor resultado suelto. SOLO LECTURA de la tabla POR VENTANA de COMBOS_EXHAUSTIVOS
(tabla_<c>.npz + etiquetas.npz: unidades F7, motor engine_v5_ms2 + passT_v4, fee bk_fee por mercado/fecha). 0 sims, 0 ordenes, 0 red.
ETIQUETA OBLIGATORIA: «DEV in-sample, solo suelo lo, PEGADO por ventana»: ordena candidatos a sim exacta; ningun EUR es resultado; nada es «validado».
Metodo (prerregistrado en ALPHA_MINER_ZONAS_ESTABLES_4dic.md §1 antes de mirar zonas):
 - Cartera = opcion i en la casilla z, opcion j fuera (j puede ser OFF). Casillas: F franja [a,b) hora UTC de inicio de ventana; E estado rv60_pool causal <= umbral de
   POBLACION (sin EV); FE franja AND calma. Fase = corte T_STOP de la opcion (exacto por filtro); el reparto de fases entre dos piezas NO se mide (pegado no calibrado).
 - Pasa(dias) = PnL_r >= 0,01 EUR en cada regimen r presente (A = fee 0,07 <21-N; B = 0,01 >21-N; NUNCA se suman) y AS absoluta sum A >= 0 (cociente de sumas).
 - Zona = componente conexa (vecinos: frontera +-1 h, umbral +-1, opcion con 1 parametro distinto / T_STOP contiguo) de carteras que pasan; estable = tamano >= S_MIN.
 - Nivel 1 (in-sample): pasa en TODOS los dias y en cada subconjunto LOO. Nivel 2 (fuera de muestra): LODO del PROCEDIMIENTO: con los dias de entrenamiento se buscan
   las zonas, se elige la MAS GRANDE (desempate: maximin EV/lado), su centro (mas vecinos dentro) se mide en el dia apartado; INVERSION (zona perdedora mas grande) y
   PLACEBO (horas permutadas por dia / etiquetas rv60 permutadas) con el mismo procedimiento; delta pareado frente a la base de la moneda y frente a P0C8.
 - Multiplicidad: max-T UNILATERAL (mejora sobre la base) por signos aleatorios en bloques dia-hora, por regimen, sobre los centros de todas las zonas nivel 1; BH q=0,10.
Subcomandos: tabla (construye tabla/etiquetas de dias nuevos en una raiz propia: symlinks a units, CE.extrae/CE.etiquetas parcheados; fail-closed si falta 1 unit)
             zonas (el metodo).  Recursos: ulimit -v 3000000; nice -n 19 ionice -c3; franja 06:00-09:30Z prohibida salvo --sin-puerta (lo pone el lanzador en cron_pesado)."""
import argparse
import hashlib
import json
import os
import sys
import time
from types import SimpleNamespace

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI.rsplit('/', 1)[0] + '/f7_combinacion_2dic')
import combos_exhaustivos_4dic as CE  # noqa: E402
import am_paso2_4dic as AM  # noqa: E402

VERSION = 'am_zonas_estables_4dic v2.1 (profundidad de erosion; tope de grafo y guardado incremental)'
FECHA_CAMBIO_FEE = '2026-11-21'
EPS = 0.01
S_MIN = 5
UMB = (('P25', 98.13), ('P40', 111.59), ('P50', 122.0), ('P60', 134.54), ('P75', 155.15))   # = CE.UMBRALES_RV (poblacion 22-Oct..28-N, sin EV)
TS_ORD = (60, 120, 150, 180)
ATTR_ADJ = ('k_sem', 'calma', 'g', 'hold', 'f', 'dup')
BASES = {'eth': ('W1_K6R_on_G250h250_W0_c8', 60), 'sol': ('B_W1_K6R_on_G250h250_W0_c8_ninguno_G0_dup0', 120), 'xrp': ('B_W1_K6R30_on_G250_W0_c8_F3_vigente_dup0', 60)}
SEM = 20261204
NODOS_MAX, ARISTAS_MAX = 3_000_000, 12_000_000
AVISOS = []
ETIQ = 'DEV in-sample, solo suelo lo, PEGADO por ventana: ordenar, no EUR; nada validado'
B7 = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/'
RAIZ_UNITS = {'sellado': B7 + 'f4/f7/units', 'extra': os.environ.get('F4X_RUN', B7 + 'f4_dias_extra').rstrip('/') + '/f7/units'}   # ronda 17: F4X_RUN = f4 de la corrida


def regimen(d):
    if d == FECHA_CAMBIO_FEE:
        raise KeyError(f'{d}: dia mixto de fee')
    return 'A' if d < FECHA_CAMBIO_FEE else 'B'


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def franja_prohibida():
    h = time.gmtime()
    m = h.tm_hour * 60 + h.tm_min
    return 360 <= m < 570


def partial_norm(partial):
    return ','.join(sorted(x for x in partial.split(',') if x))


def cache_reinicia(out, partial):
    """5-Dic ronda 12: la cache por celda-dia (out/cache/*.npz) DEPENDE de PARTIAL (por_ventana salta las monedas-dia PARTIAL). Clave = (pkl: tamano+mtime, que mira CE._cache_ok) + PARTIAL: el marcador
    cache/partial_usado.txt se escribe SOLO tras una extraccion completa. Hay cache y el marcador falta o difiere -> True (se rehace TODA, sin reutilizar nada de otro PARTIAL). Sin cache -> False."""
    cd = out + '/cache'
    if not (os.path.isdir(cd) and any(f.endswith('.npz') for f in os.listdir(cd))):
        return False
    try:
        return open(cd + '/partial_usado.txt').read().strip() != partial_norm(partial)
    except OSError:
        return True


def escribe_marca_partial(out, partial):
    cd = out + '/cache'
    os.makedirs(cd, exist_ok=True)
    tmp = cd + f'/partial_usado.txt.tmp{os.getpid()}'
    open(tmp, 'w').write(partial_norm(partial) + '\n')
    os.replace(tmp, cd + '/partial_usado.txt')


# ------------------------------------------------------------------ tabla de dias nuevos (raiz propia; nada sellado se toca)
def cmd_tabla(a):
    if franja_prohibida() and not a.sin_puerta:
        print('franja 06:00-09:30Z'); return 75
    if os.path.abspath(a.out) == os.path.abspath(CE.OUT):
        print('--out no puede ser la raiz sellada de COMBOS_EXHAUSTIVOS'); return 2
    man0 = json.load(open(CE.OUT + '/manifest_tabla.json'))
    celdas = list(man0['celdas'])
    dias, fuente = [], {}
    for tok in a.dias.split(','):
        d, _, r = tok.partition('@')
        regimen(d)
        if d >= '2026-11-26':
            print('EVAL/ciegos precintados', d); return 4
        dias.append(d); fuente[d] = r or 'sellado'
    os.makedirs(a.out + '/units', exist_ok=True)
    falta = []
    for c in celdas:
        for d in dias:
            src = f"{RAIZ_UNITS[fuente[d]]}/{c}_{d}.pkl"
            dst = f'{a.out}/units/{c}_{d}.pkl'
            if not os.path.exists(src):
                falta.append(f'{c}_{d}@{fuente[d]}'); continue
            if os.path.islink(dst) and os.readlink(dst) != src:
                os.remove(dst)
            if not os.path.lexists(dst):
                os.symlink(src, dst)
    if falta:
        print('FALTAN units (fail-closed):', len(falta), falta[:5]); return 3
    CE.UNITS, CE.OUT, CE.DEV = a.out + '/units', a.out, tuple(dias)
    CE.PARTIAL = {tuple(x.split(':')) for x in a.partial.split(',') if x}
    disp = CE.celdas_disponibles()
    if sorted(disp) != sorted(celdas):
        print('celdas disponibles != manifest 118:', len(disp)); return 3
    rc = CE.extrae(SimpleNamespace(sin_puerta=True, max_celdas=None, reinicia=cache_reinicia(a.out, a.partial)))   # ronda 12: cache de otro PARTIAL -> se rehace entera
    if rc:
        return rc
    escribe_marca_partial(a.out, a.partial)   # solo tras extraer todo
    rc = CE.etiquetas(SimpleNamespace())
    if rc:                                                          # ronda 7 (code-review): etiquetas con rc != 0 => NO se escribe el manifest (el encadenador lo toma como tabla sin construir)
        print('ETIQUETAS FALLA rc', rc, '- sin manifest'); return rc
    json.dump(dict(version=VERSION, creado=utc(), dias=dias, fuente=fuente, partial=sorted(CE.PARTIAL), raices=RAIZ_UNITS, n_celdas=len(celdas),
                   script_sha=sha(os.path.abspath(__file__)), tablas={c: sha(f'{a.out}/tabla_{c}.npz') for c in ('eth', 'sol', 'xrp')}),
              open(a.out + '/zonas_tabla_manifest.json', 'w'), indent=1)
    print('TABLA COMPLETE', dias)
    return rc


# ------------------------------------------------------------------ datos por moneda
def prepara(c, uni):
    D = AM.carga(c)
    js = list(AM.universo(D, uni))
    n1 = len(js) + 1                                                   # + OFF (fila de ceros)
    X = {m: np.concatenate([D['X'][m][js], np.zeros((1,) + D['X'][m].shape[1:])], 0) for m in AM.METS}
    M = np.ones((n1, n1), bool)
    M[:-1, :-1] = AM.compat(D, np.array(js), uni)
    np.fill_diagonal(M, False)
    info = [D['info'][k] for k in js]
    adj = []
    for p in range(len(js)):
        for q in range(p + 1, len(js)):
            x, y = info[p], info[q]
            if x['w'] != y['w'] or x['banda'] != y['banda'] or x['clase'] != y['clase'] or x['asentar'] != y['asentar']:
                continue
            dif = [k for k in ATTR_ADJ if x[k] != y[k]]
            dts = abs(TS_ORD.index(x['t_stop']) - TS_ORD.index(y['t_stop']))
            if (len(dif) == 1 and dts == 0) or (not dif and dts == 1):
                adj.append((p, q))
    T = np.load(f'{CE.OUT}/tabla_{c}.npz', allow_pickle=False)
    cel = [str(x) for x in T['celdas']]
    var = [tuple(int(y) for y in v) for v in T['variantes']]
    bases = {}
    for nomb, (cn, ts) in (('base_moneda', BASES[c]), ('P0C8', ('P0C8', 60))):
        i, v = cel.index(cn), var.index((ts, 0))
        bases[nomb] = dict(nombre=cn + ('' if ts == 60 else f'+T{ts}'), **{m: T[m][i, v].astype(np.float64) for m in AM.METS})
    noms = [AM.nom(D, k) for k in js] + ['OFF']
    return D, X, M, adj, noms, bases


def masks(D, est):
    """-> lista de (clave, coord, z (nD,288) bool). coord para la vecindad en rejilla."""
    nD = D['nD']
    hora = np.repeat(np.arange(24), 12)
    rv = D['rvp']                                                      # (nD,288) causal; NaN -> NO calma (fail-closed)
    out = []
    if est == 'F':
        for (a, b) in AM.franjas():
            z = np.broadcast_to((hora >= a) & (hora < b), (nD, 288)).copy()
            out.append((f'[{a},{b})', (0, a, b), z))
    elif est == 'E':
        for u, (nm, thr) in enumerate(UMB):
            out.append((f'rv60<={nm}', (u, 0, 0), np.nan_to_num(rv, nan=1e9) <= thr))
    else:
        for u, (nm, thr) in enumerate(UMB):
            cal = np.nan_to_num(rv, nan=1e9) <= thr
            for (a, b) in AM.franjas():
                out.append((f'[{a},{b})&rv60<={nm}', (u, a, b), cal & ((hora >= a) & (hora < b))[None, :]))
    return out


def vecinos_mask(mk):
    idx = {m[1]: g for g, m in enumerate(mk)}
    pares = []
    for g, (_, (u, a, b), _) in enumerate(mk):
        for du in (-1, 0, 1):
            for da in (-1, 0, 1):
                for db in (-1, 0, 1):
                    h = idx.get((u + du, a + da, b + db))
                    if h is not None and h > g:
                        pares.append((g, h))
    return pares


def integrales(X, mk):
    """I[m]: (G, n1, nD) = suma en la casilla; Tt[m]: (n1, nD) total."""
    Z = np.stack([z for (_, _, z) in mk]).astype(np.float64)          # (G,nD,288)
    I = {m: np.einsum('kdw,gdw->gkd', X[m], Z, optimize=True) for m in ('P', 'A')}
    Tt = {m: X[m].sum(-1) for m in ('P', 'A')}
    return I, Tt


def pasa(I, Tt, M, reg, sub, inv=False):
    """-> (G,n1,n1) bool: la cartera (i en z, j fuera) pasa en los dias sub (EV>0 por regimen presente + sum A >= 0); inv: la zona perdedora."""
    G = I['P'].shape[0]
    out = np.zeros((G,) + M.shape, bool)
    regs = sorted({reg[d] for d in sub})
    for g in range(G):
        SP = I['P'][g][:, None, :] + (Tt['P'] - I['P'][g])[None, :, :]
        SA = I['A'][g][:, None, :] + (Tt['A'] - I['A'][g])[None, :, :]
        ok = M.copy()
        for r in regs:
            ix = [d for d in sub if reg[d] == r]
            ok &= (SP[:, :, ix].sum(-1) <= -EPS) if inv else (SP[:, :, ix].sum(-1) >= EPS)
        ok &= (SA[:, :, sub].sum(-1) < 0) if inv else (SA[:, :, sub].sum(-1) >= 0)
        out[g] = ok
    return out


def zonas(PASS, vm, adj, con_opcion=True):
    """componentes conexas de los nodos que pasan (con_opcion=False: solo vecindad de casilla = meseta de franja/umbral de UN par). -> (nodos flat, etiqueta, grado)."""
    G, n1, _ = PASS.shape
    flat = np.flatnonzero(PASS.ravel())
    if flat.size == 0:
        return flat, np.zeros(0, int), np.zeros(0, int)
    ne = sum(int((PASS[g] & PASS[h]).sum()) for g, h in vm)
    if con_opcion:
        ne += sum(int((PASS[:, p, :] & PASS[:, q, :]).sum() + (PASS[:, :, p] & PASS[:, :, q]).sum()) for p, q in adj)
    if flat.size > NODOS_MAX or ne > ARISTAS_MAX:                       # 4-Dic: SOL PIEZAS F agoto 3 GB (31,6 M aristas). Percolado: 1 componente (declarado)
        AVISOS.append(f'percolado: {flat.size} nodos, {ne} aristas > tope ({NODOS_MAX}, {ARISTAS_MAX}): se trata como 1 componente')
        return flat, np.zeros(flat.size, int), np.zeros(flat.size, int)
    ea, eb = [], []
    nn = n1 * n1
    base = np.arange(nn)
    for g, h in vm:
        both = PASS[g].ravel() & PASS[h].ravel()
        if both.any():
            ea.append(g * nn + base[both]); eb.append(h * nn + base[both])
    for p, q in (adj if con_opcion else ()):
        bi = PASS[:, p, :] & PASS[:, q, :]                              # (G,n1) i-lado
        gi, jj = np.nonzero(bi)
        ea.append(gi * nn + p * n1 + jj); eb.append(gi * nn + q * n1 + jj)
        bj = PASS[:, :, p] & PASS[:, :, q]
        gi, ii = np.nonzero(bj)
        ea.append(gi * nn + ii * n1 + p); eb.append(gi * nn + ii * n1 + q)
    if ea:
        ea, eb = np.concatenate(ea), np.concatenate(eb)
        ia, ib = np.searchsorted(flat, ea).astype(np.int32), np.searchsorted(flat, eb).astype(np.int32)
        del ea, eb
    else:
        ia = ib = np.zeros(0, int)
    N = flat.size
    A = coo_matrix((np.ones(ia.size, np.float32), (ia, ib)), shape=(N, N))
    _, lab = connected_components(A, directed=False)
    deg = np.bincount(np.concatenate([ia, ib]), minlength=N) if ia.size else np.zeros(N, int)
    return flat, lab, deg


def nodo_sp(I, Tt, flat, n1, m='P'):
    g, r = np.divmod(flat, n1 * n1)
    i, j = np.divmod(r, n1)
    return I[m][g, i, :] + Tt[m][j, :] - I[m][g, j, :], g, i, j          # (N, nD)


def cartera_sumas(X, z, i, j):
    """sumas por dia (y por hora) de la cartera i en z, j fuera, todas las metricas."""
    S, H = {}, {}
    for m in AM.METS:
        v = X[m][i] * z + X[m][j] * (~z)
        S[m] = v.sum(-1)
        H[m] = v.reshape(v.shape[0], 24, 12).sum(-1)
    return S, H


def profundidad(PASS, vm, adj, M, kmax=15):
    """erosion iterada: prof = n.o de pasos que sobrevive el nodo exigiendo que TODOS sus vecinos VALIDOS (casilla +-1, opcion 1 parametro/T_STOP contiguo; validos = compat) sigan dentro.
    0 = pasa pero toca el borde; -1 = no pasa. v2 (4-Dic): sustituye a 'la zona mas grande' (percola: 1 componente gigante con 276/276 casillas)."""
    nM = ~M
    prof = np.where(PASS, 0, -1).astype(np.int16)
    E = PASS.copy()
    for k in range(1, kmax + 1):
        N = E.copy()
        for g, h in vm:
            N[g] &= E[h]; N[h] &= E[g]
        for p, q in adj:
            N[:, p, :] &= E[:, q, :] | nM[q][None, :]; N[:, q, :] &= E[:, p, :] | nM[p][None, :]
            N[:, :, p] &= E[:, :, q] | nM[:, q][None, :]; N[:, :, q] &= E[:, :, p] | nM[:, p][None, :]
        E = N
        if not E.any():
            break
        prof[E] = k
    return prof


def elige2(PASS, vm, adj, M, I, Tt, Ud, sub, n1):
    """procedimiento v2 prerregistrado (4-Dic ~18:05Z, tras ver que v1 percola): el nodo MAS INTERIOR (max profundidad de erosion); desempate maximin EV/lado en sub.
    Zona = componente del conjunto {prof >= prof_max - 1} que contiene al elegido."""
    prof = profundidad(PASS, vm, adj, M)
    pm = int(prof.max())
    if pm < 0:
        return None
    flat = np.flatnonzero((prof >= pm).ravel())
    SP, g, i, j = nodo_sp(I, Tt, flat, n1)
    mm = (SP[:, sub] / Ud[sub]).min(-1)
    c = int(np.argmax(mm))
    Z = prof >= max(pm - 1, 0)
    fz, lab, _ = zonas(Z, vm, adj)
    kc = lab[np.searchsorted(fz, flat[c])]
    nod = np.where(lab == kc)[0]
    gz, rz = np.divmod(fz[nod], n1 * n1)
    return dict(nodos=nod, flat=fz, lab=lab, centro=(int(g[c]), int(i[c]), int(j[c])), tam=int(nod.size), prof=pm,
                n_casillas=int(np.unique(gz).size), n_pares=int(np.unique(rz).size))


def elige(PASS, vm, adj, I, Tt, Ud, sub, n1):
    """procedimiento prerregistrado: la zona MAS GRANDE (>= S_MIN; desempate maximin EV/lado en sub); centro = mas vecinos dentro (desempate maximin)."""
    flat, lab, deg = zonas(PASS, vm, adj)
    if flat.size == 0:
        return None
    sz = np.bincount(lab)
    SP, g, i, j = nodo_sp(I, Tt, flat, n1)
    mm = (SP[:, sub] / Ud[sub]).min(-1)
    cand = np.where(sz >= S_MIN)[0]
    if cand.size == 0:
        return None
    med = np.array([np.median(mm[lab == k]) for k in cand])
    k = cand[np.lexsort((med, sz[cand]))[-1]]
    nod = np.where(lab == k)[0]
    c = nod[np.lexsort((mm[nod], deg[nod]))[-1]]
    return dict(nodos=nod, centro=(int(g[c]), int(i[c]), int(j[c])), tam=int(sz[k]), n_casillas=int(np.unique(g[nod]).size),
                n_pares=int(np.unique(i[nod] * n1 + j[nod]).size), flat=flat, lab=lab)


def mide_test(z_list, X, I, Tt, sel, t, D, bases, n1):
    g, i, j = sel['centro']
    S, _ = cartera_sumas(X, z_list[g], i, j)
    SPn, _, _, _ = nodo_sp(I, Tt, sel['flat'][sel['nodos']], n1, 'P')
    SAn, _, _, _ = nodo_sp(I, Tt, sel['flat'][sel['nodos']], n1, 'A')
    o = dict(pnl_test=float(S['P'][t]), ev_lado_test=float(S['P'][t] / D['Ud'][t]), as_test=(float(S['A'][t] / S['C'][t]) if S['C'][t] > 0 else None),
             rell_test=int(round(S['R'][t])), frac_zona_gana_test=float(((SPn[:, t] > 0) & (SAn[:, t] >= 0)).mean()), mediana_zona_test=float(np.median(SPn[:, t])))
    for b, B in bases.items():
        o[f'delta_vs_{b}'] = float(S['P'][t] - B['P'][t].sum())
    return o


def desc(mk, noms, sel):
    g, i, j = sel['centro']
    return f'{mk[g][0]}: {noms[i]} | resto: {noms[j]}'


def maxT(H, Hb, reg, nb, seed):
    """H: (Z, nD, 24) PnL por bloque de los centros; Hb: (nD,24) base. Unilateral (mejora). -> por regimen: p_adj por zona, p_raw, BH."""
    out = {}
    rng = np.random.default_rng(seed)
    for r in sorted(set(reg)):
        ix = [d for d in range(len(reg)) if reg[d] == r]
        Dz = (H[:, ix, :] - Hb[None, ix, :]).reshape(H.shape[0], -1)     # (Z, B)
        den = np.sqrt((Dz ** 2).sum(-1)) + 1e-12
        T0 = Dz.sum(-1) / den
        eps = rng.choice((-1.0, 1.0), size=(nb, Dz.shape[1]))
        Tp = (eps @ Dz.T) / den[None, :]                                # (nb, Z)
        mx = Tp.max(1)
        padj = np.array([(1 + (mx >= t).sum()) / (nb + 1) for t in T0])
        praw = np.array([(1 + (Tp[:, z] >= T0[z]).sum()) / (nb + 1) for z in range(len(T0))])
        o = np.argsort(praw)
        q = praw[o] * len(praw) / (np.arange(len(praw)) + 1)
        q = np.minimum.accumulate(q[::-1])[::-1]
        out[r] = dict(n_bloques=int(Dz.shape[1]), dias=len(ix), p_min_por_dias=2.0 ** -len(ix), p_adj_mejor=float(padj.min()) if len(padj) else None,
                      n_bh_q10=int((q <= 0.10).sum()), T_mejor=float(T0.max()) if len(T0) else None, p_adj=padj.tolist())
    return out


def analiza(c, uni, est, nb, n_plac):
    D, X, M, adj, noms, bases = prepara(c, uni)
    n1 = M.shape[0]
    reg = list(D['reg'])
    nD = D['nD']
    mk = masks(D, est)
    zl = [z for (_, _, z) in mk]
    vm = vecinos_mask(mk)
    I, Tt = integrales(X, mk)
    allD = list(range(nD))
    # nivel 1: pasa en todos y en cada LOO
    P1 = pasa(I, Tt, M, reg, allD)
    for t in allD:
        P1 &= pasa(I, Tt, M, reg, [d for d in allD if d != t])
    flat, lab, deg = zonas(P1, vm, adj)
    res = dict(moneda=c, universo=uni, estructura=est, n_opciones=n1 - 1, n_casillas=len(mk), n_carteras=int(M.sum()) * len(mk),
               nivel1_carteras=int(flat.size), dias=D['dias'], reg=reg, Ud=D['Ud'].tolist(), bases={b: B['nombre'] for b, B in bases.items()})
    zs = []
    if flat.size:
        sz = np.bincount(lab)
        SP, g, i, j = nodo_sp(I, Tt, flat, n1)
        mm = (SP / D['Ud']).min(-1)
        Hc = []
        for k in np.where(sz >= S_MIN)[0]:
            nod = np.where(lab == k)[0]
            cc = nod[np.lexsort((mm[nod], deg[nod]))[-1]]
            sel = dict(centro=(int(g[cc]), int(i[cc]), int(j[cc])), nodos=nod)
            S, H = cartera_sumas(X, zl[sel['centro'][0]], sel['centro'][1], sel['centro'][2])
            Hc.append(H['P'])
            zs.append(dict(tam=int(sz[k]), n_casillas=int(np.unique(g[nod]).size), n_pares=int(np.unique(i[nod] * n1 + j[nod]).size),
                           centro=desc(mk, noms, sel), met=AM.met(D, S), delta_dia={b: (S['P'] - B['P'].sum(-1)).tolist() for b, B in bases.items()},
                           pnl_dia_min_zona=float(SP[nod].min()), as_dia_min_zona=None))
        if Hc:
            Hc = np.stack(Hc)
            for b, B in bases.items():
                mt = maxT(Hc, B['P'].reshape(nD, 24, 12).sum(-1), reg, nb, SEM)
                for r, o in mt.items():
                    for q, p in enumerate(o.pop('p_adj')):
                        zs[q].setdefault('p_adj', {})[f'{b}_{r}'] = p
                res.setdefault('maxT', {})[b] = mt
    zs.sort(key=lambda x: -x['tam'])
    fm, lm, _ = zonas(P1, vm, adj, con_opcion=False)
    szm = np.bincount(lm) if fm.size else np.zeros(0, int)
    res['nivel1_mesetas_par'] = int((szm >= S_MIN).sum())
    res['nivel1_pares_con_meseta'] = int(np.unique(np.divmod(fm[np.isin(lm, np.where(szm >= S_MIN)[0])], n1 * n1)[1]).size) if fm.size else 0
    res['nivel1_meseta_max'] = int(szm.max()) if szm.size else 0
    pr1 = profundidad(P1, vm, adj, M)
    res['nivel1_prof_max'] = int(pr1.max())
    res['nivel1_prof_hist'] = {int(k): int((pr1 == k).sum()) for k in range(0, int(pr1.max()) + 1)}
    if pr1.max() >= 0:
        fl = np.flatnonzero((pr1 == pr1.max()).ravel())
        SPd, g1, i1, j1 = nodo_sp(I, Tt, fl, n1)
        c1 = int(np.argmax((SPd / D['Ud']).min(-1)))
        S, _ = cartera_sumas(X, zl[g1[c1]], i1[c1], j1[c1])
        res['nivel1_mas_interior'] = dict(centro=desc(mk, noms, dict(centro=(int(g1[c1]), int(i1[c1]), int(j1[c1])))), n_nodos_prof_max=int(fl.size), met=AM.met(D, S),
                                          delta_dia={b: (S['P'] - B['P'].sum(-1)).tolist() for b, B in bases.items()})
    res['nivel1_zonas'] = len(zs)
    res['nivel1_top'] = zs[:12]
    # nivel 2: LODO del procedimiento + inversion + placebo
    lodo = []
    for t in allD:
        tr = [d for d in allD if d != t]
        fila = dict(test=D['dias'][t], regimen=reg[t])
        for modo in ('real', 'inversion'):
            Pt = pasa(I, Tt, M, reg, tr, inv=(modo == 'inversion'))
            sel = elige2(Pt, vm, adj, M, I, Tt, D['Ud'], tr, n1)
            fila[modo] = None if sel is None else dict(eleccion=desc(mk, noms, sel), tam=sel['tam'], prof=sel['prof'], n_casillas=sel['n_casillas'], n_pares=sel['n_pares'],
                                                       **mide_test(zl, X, I, Tt, sel, t, D, bases, n1))
            if modo == 'real':
                s1 = elige(Pt, vm, adj, I, Tt, D['Ud'], tr, n1)
                fila['v1_mayor'] = None if s1 is None else dict(eleccion=desc(mk, noms, s1), tam=s1['tam'], n_casillas=s1['n_casillas'],
                                                                **{k: v for k, v in mide_test(zl, X, I, Tt, s1, t, D, bases, n1).items() if k in ('pnl_test', 'as_test', 'delta_vs_base_moneda')})
        pl = []
        rng = np.random.default_rng(SEM + t)
        for r_ in range(n_plac):
            Xp = {m: X[m].copy() for m in AM.METS}
            for d in allD:
                if est == 'E':
                    continue
                pi = rng.permutation(24)
                for m in AM.METS:
                    Xp[m][:, d] = X[m][:, d].reshape(n1, 24, 12)[:, pi].reshape(n1, 288)
            mkp = mk
            if est == 'E':
                mkp = []
                for (kk, co, z) in mk:
                    z2 = z.copy()
                    for d in allD:
                        z2[d] = z[d][rng.permutation(288)]
                    mkp.append((kk, co, z2))
            Ip, Ttp = integrales(Xp, mkp)
            Pt = pasa(Ip, Ttp, M, reg, tr)
            sel = elige2(Pt, vm, adj, M, Ip, Ttp, D['Ud'], tr, n1)
            if sel is not None:
                pl.append(mide_test([z for (_, _, z) in mkp], Xp, Ip, Ttp, sel, t, D, bases, n1))
        if pl:
            fila['placebo'] = dict(n=len(pl), sin_zona=n_plac - len(pl), pnl_test_media=float(np.mean([p['pnl_test'] for p in pl])),
                                   frac_pnl_test_pos=float(np.mean([p['pnl_test'] > 0 for p in pl])),
                                   delta_base_media=float(np.mean([p['delta_vs_base_moneda'] for p in pl])),
                                   pct_placebo_ge_real=(float(np.mean([p['pnl_test'] >= fila['real']['pnl_test'] for p in pl])) if fila['real'] else None))
        else:
            fila['placebo'] = dict(n=0, sin_zona=n_plac)
        lodo.append(fila)
    res['lodo'] = lodo
    ok = [f for f in lodo if f['real'] and f['real']['pnl_test'] > 0 and (f['real']['as_test'] is None or f['real']['as_test'] >= 0)]
    res['lodo_resumen'] = dict(pliegues=nD, gana_y_as=len(ok), mejora_base=sum(1 for f in lodo if f['real'] and f['real']['delta_vs_base_moneda'] > 0),
                               mejora_p0c8=sum(1 for f in lodo if f['real'] and f['real']['delta_vs_P0C8'] > 0))
    return res


def cmd_zonas(a):
    if franja_prohibida() and not a.sin_puerta:
        print('franja 06:00-09:30Z'); return 75
    if a.tabla_dir:
        CE.OUT = a.tabla_dir
    E = CE.carga_etiquetas()
    AM.REG = {str(d): regimen(str(d)) for d in E['dias']}
    t0 = time.time()
    out = dict(version=VERSION, etiqueta=ETIQ, creado=utc(), tabla_dir=CE.OUT, script_sha=sha(os.path.abspath(__file__)), am_paso2_sha=sha(AM.__file__),
               S_MIN=S_MIN, EPS=EPS, umbrales=UMB, nb=a.nb, placebo=a.placebo, resultados=[])
    for c in a.monedas.split(','):
        for uni in a.universos.split(','):
            for est in a.estructuras.split(','):
                if est == 'FE' and uni != 'HOY_TS':
                    continue
                while franja_prohibida():                                # la franja 06:00-09:30Z se respeta SIEMPRE (tambien con --sin-puerta)
                    time.sleep(300)
                AVISOS.clear()
                r = analiza(c, uni, est, a.nb, a.placebo if est != 'FE' else max(1, a.placebo // 3))
                r['avisos'] = sorted(set(AVISOS))
                out['resultados'].append(r)
                os.makedirs(os.path.dirname(a.out), exist_ok=True)
                json.dump(out, open(a.out + '.parcial.tmp', 'w'), indent=1, default=float)      # 4-Dic: guardado incremental (un fallo no pierde lo hecho)
                os.replace(a.out + '.parcial.tmp', a.out + '.parcial')
                lr = r['lodo_resumen']
                print(f"{utc()} {c} {uni} {est}: nivel1 {r['nivel1_carteras']} carteras / {r['nivel1_zonas']} zonas; LODO gana+AS {lr['gana_y_as']}/{lr['pliegues']} "
                      f"mejora base {lr['mejora_base']} P0C8 {lr['mejora_p0c8']} ({time.time() - t0:.0f} s)", flush=True)
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    tmp = a.out + '.tmp'
    json.dump(out, open(tmp, 'w'), indent=1, default=float)
    os.replace(tmp, a.out)
    print('ZONAS COMPLETE', a.out)
    return 0


def main(argv):
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest='cmd', required=True)
    t = sp.add_parser('tabla')
    t.add_argument('--dias', required=True, help='d@sellado|d@extra,...')
    t.add_argument('--out', required=True)
    t.add_argument('--partial', required=True, help="'moneda:dia,...' (vacio permitido): lo calcula dias_extra_4dic/partial_de_cobertura_4dic.py; sin default")
    t.add_argument('--sin-puerta', action='store_true')
    z = sp.add_parser('zonas')
    z.add_argument('--tabla-dir', default='')
    z.add_argument('--out', required=True)
    z.add_argument('--monedas', default='eth,sol,xrp')
    z.add_argument('--universos', default='HOY_TS,PIEZAS')
    z.add_argument('--estructuras', default='F,E,FE')
    z.add_argument('--nb', type=int, default=2000)
    z.add_argument('--placebo', type=int, default=10)
    z.add_argument('--sin-puerta', action='store_true')
    a = ap.parse_args(argv)
    return cmd_tabla(a) if a.cmd == 'tabla' else cmd_zonas(a)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
