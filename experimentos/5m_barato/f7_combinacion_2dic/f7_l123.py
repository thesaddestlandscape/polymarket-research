#!/usr/bin/env python3
"""f7_l123.py (engineer, 3-Dic; v2 tras REDTEAM_L123_B1_3dic.md) -- PARTE A de CONTRATO_DATOS_LIMITES_3dic.md (L1a XRP-parcial, L2 mecanismo, L3 estabilidad de ranking) y medida B1 (18/24-N). 0 re-simulaciones.
SOLO LECTURA de: units/<celda>_<dia>.pkl (cache), motor/<celda>/*_inf (hook_eventos, f4_cfg; bk_frec_markout.unidades en memoria sin escribir cache), sa_ms2 + ms2ref/l2/d_<dia>.csv.zst (cobertura), TOTAL/C/finalistas_C.json.
NO edita nada sellado, NO escribe fuera de --out, NUNCA lee dias >= 29-N (guarda dura).
A1  XRP CON CIFRAS 'BAJA_POTENCIA' (jamas suprimido): dias PARTIAL incluidos, celda y P0C8 sobre el MISMO subconjunto de mercados (mid con tape en su slot y en los dos slots vecinos); tramo contiguo = corrida >= 3 slots
    consecutivos (15 min) o >= 3 faltantes con >= 50 % en una hora (2 huecos separados NO son contiguos). Cartera con y sin XRP (aditiva, no validada).
A2  dPnL(celda - P0C8) = Seleccion + VetoPreArmado + Mecanismo (unidad 1.er relleno mercado-lado; no armado/no relleno = 0, sin_desenlace = no medible). VetoPreArmado = lados armados por una sola celda cuyo
    no_armar fue True en TODAS las consultas de la otra (hook_eventos: Calma/gatillo/banda; la pieza concreta se atribuye por las piezas de politica que difieren, no por evento). Identidad exacta + control_crudo.
    DEV y EVAL son IN-SAMPLE (decide elige la finalista con DEV+EVAL, f7_agrega_v2.py:458-459): inferencia SOLO con ablaciones contra P0C8 (no seleccionadas); vecinas de la finalista = diagnostico (maldicion del ganador).
    Nulo por permutacion de signo por BLOQUE mercado (mismo mid; en una moneda mid == cierre de 5 min), con la version por par solo como referencia anticonservadora; IC90 por dias = principal.
    Ablacion 'una pieza' solo si ambas celdas comparten sha_modulo, sha_anclas, seed, config por moneda y sha de runner/frec; si no, el par se EXCLUYE con motivo.
A3  ESTABILIDAD del ranking de celdas A1c8 dentro de DEV (leave-one-day-out, NO inversion DEV->EVAL). Estadistico, k, nulo y multiplicidad SELLADOS en el json (con sha) antes de calcular nada.
B1  (tras la re-sim de 18/24-N) diferencias pareadas celda-P0C8 sobre los mercados con cobertura del L2 (ms2ref/l2/d_<dia>.csv.zst; >= UMBRAL_L2 de 5 s-bins de la ventana del mercado con alguna fila d) = la fuente del deficit ~0,44;
    lados fuera = no medible, no 0; se declara la fraccion usada por dia-moneda. Nunca EV absoluto.
Exit: 0 COMPLETE, 2 PARTIAL/FAILED, 3 entrada global ausente.
Uso: python3 -I -B f7_l123.py --w <.../tanda2/TOTAL> --out <dir> [--p0 P0C8] [--celdas eth=X,...] [--excluir 2026-11-28] [--k 3] [--nperm 2000] [--partes a1,a2,a3|b1] [--a3-regex '_c8$']"""
import argparse
import functools
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import time

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import f7_informe_condiciones as IC  # noqa: E402  (importa f7_agrega_v2 sin modificarlo)

V = IC.V
AG, AV, MK, FA = V.AG, V.AV, V.MK, V.FA
SEED = IC.SEED
NO_MEDIDA, SIN_POT = IC.NO_MEDIDA, IC.SIN_POT
SA2 = '/root/polymarket-research-datalogs/sa_ms2/ms2_%s.npz'
L2DIR = '/mnt/HC_Volume_106538179/datalogs_auto/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/l2/'
MAX_DIA = '2026-11-28'
MAX_PARES = 12
PIEZA_DE = {'ksem': 'cancelacion_K', 'calma': 'calma', 'g250': 'gatillo', 'g250_var': 'gatillo', 'g_thr': 'gatillo', 'g_w': 'gatillo', 'hold': 'hold', 'shift': 're-arme_W', 'shift_s': 're-arme_W',
            'mode': 'modo', 'max_vivas': 'cupo', 'slug_cap': 'cupo', 'banda_ejec': 'cupo', 'kdeep': 'k_deep', 'dup': 'dup', 'margen': 'margen', 'ddec': 'ddec', 'inv': 'inv', 'delay': 'delay'}
RUN_MIN_TRAMO = 3
FRAC_MIN_HORA = 0.5
UMBRAL_L2 = 0.8                      # mercado con L2 si >= 80 % de sus 60 bins de 5 s (ventana [fin-300 s, fin]) tienen alguna fila d (medido: distribucion bimodal 0/1, 24-N 43,1 % con 1,0)
FRAC_DECLARADA = {('xrp', '2026-11-16'): 0.9931, ('xrp', '2026-11-26'): 0.9931, ('xrp', '2026-11-27'): 0.9861}
FEE_DIA = {'2026-11-16': 0.07, '2026-11-17': 0.07, '2026-11-25': 0.01, '2026-11-26': 0.01, '2026-11-27': 0.01, '2026-11-28': 0.01}   # CONTRATO_DATOS_LIMITES_3dic.md L1 (bk_fee por fecha; BTC no aplica)
B1_DIAS = ('2026-11-18', '2026-11-24')
B1_RAIZ = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/b1/'
MOTOR_CLAVES = ('sha_modulo', 'sha_anclas', 'seed', 'por_moneda', 'runner_sha', 'frec_sha')


class Falta(Exception):
    pass


class Identidad(Exception):
    pass


def guarda_dias(dias):
    mal = [d for d in dias if d > MAX_DIA]
    if mal:
        raise SystemExit(f'f7_l123: dias {mal} >= 29-N: confirmacion ciega, no se leen (guarda dura)')


# ------------------------------------------------------------------ carga (solo lectura)
_REG = {}


def dir_celda(nombre, raiz=None):
    if raiz is not None:
        g = sorted(glob.glob(f'{raiz}motor/{nombre}/*_inf'))
        return (g[0] + '/') if len(g) == 1 else None
    if not _REG:
        _REG.update(FA.registra())
    if nombre in _REG:
        return _REG[nombre]
    s = sorted(glob.glob(FA.F4 + f'motor/{nombre}/*_inf'))
    return (s[0] + '/') if len(s) == 1 else None


@functools.lru_cache(maxsize=6)
def _lee_pkl(p):
    return pd.read_pickle(p)


def carga(celda, dias, c, parcial=False, raiz=None):
    """-> dict(U, R, fuente{dia: cache|recomputado|AUSENTE|EXCLUIDO_PARTIAL}, dir). parcial=True INCLUYE los (c, dia) de MK.PARTIAL (recomputados en memoria con MK.PARTIAL vacio; no se escribe cache)."""
    guarda_dias(dias)
    Us, Rs, fuente = [], [], {}
    d0 = dir_celda(celda, raiz)
    for d in dias:
        es_par = (c, d) in MK.PARTIAL
        if es_par and not parcial:
            fuente[d] = 'EXCLUIDO_PARTIAL'; continue
        p = f'{FA.Z}units/{celda}_{d}.pkl'
        if raiz is None and not es_par and os.path.exists(p):
            U, _m, R = _lee_pkl(p); fuente[d] = 'cache'
        else:
            if d0 is None or not os.path.exists(d0 + f'frec_{d}.json'):
                fuente[d] = 'AUSENTE'; continue
            viejo = MK.PARTIAL
            MK.PARTIAL = frozenset() if es_par else viejo
            try:
                U, _m, R = MK.unidades(d0, d)
            finally:
                MK.PARTIAL = viejo
            fuente[d] = 'recomputado'
        Us.append(U.assign(dia=d)); Rs.append(R.assign(dia=d))
    z = pd.DataFrame()
    U = pd.concat(Us, ignore_index=True) if Us else z
    R = pd.concat(Rs, ignore_index=True) if Rs else z
    for D in (U, R):
        if len(D):
            D['coin'] = D.coin.astype(str).str.lower()
    return dict(U=U[U.coin == c].reset_index(drop=True) if len(U) else U, R=R[R.coin == c].reset_index(drop=True) if len(R) else R, fuente=fuente, celda=celda, dir=d0)


COLS_T = ['pnl', 'pnl_sf', 'cost', 'rell', 'sin_desenlace', 'q', 'L', 'tf', 'mkb1', 'n_ord', 'n_repega', 'n_regla', 'n_banda', 'vida_s', 'n_ord_rell', 'k', 'fin']


def tabla_lados(x, c):
    """Una fila por lado ARMADO (dia, mid, lado). pnl/cost = 0 si no relleno (no armado/no relleno = 0, NO missing); pnl_sf = sin fee (sensibilidad de fee comun); sin_desenlace = relleno sin gana (no medible)."""
    R, U = x['R'], x['U']
    if not len(R):
        return pd.DataFrame(columns=COLS_T)
    R = R.assign(_mid=R.mid.astype(str), _rep=(R.motivo_fin == 'repega').astype(int), _reg=(R.motivo_fin == 'regla').astype(int), _ban=(R.motivo_fin == 'cancela_banda').astype(int))
    g = R.groupby(['dia', '_mid', 'lado'])
    T = pd.DataFrame({'n_ord': g.size(), 'n_repega': g['_rep'].sum(), 'n_regla': g['_reg'].sum(), 'n_banda': g['_ban'].sum(), 'k': g['k'].first(), 'fin': g['fin'].first()})
    Rf = R[R.q > 1e-3].sort_values(['dia', '_mid', 'lado', 'n_ord']).drop_duplicates(['dia', '_mid', 'lado']).set_index(['dia', '_mid', 'lado'])
    T['vida_s'] = ((Rf.t_end - Rf.t_arr) / 1000.0).reindex(T.index)
    T['n_ord_rell'] = Rf.n_ord.reindex(T.index)
    for col, v in (('pnl', 0.0), ('pnl_sf', 0.0), ('cost', 0.0), ('q', np.nan), ('L', np.nan), ('tf', np.nan), ('mkb1', np.nan)):
        T[col] = v
    T['rell'] = False; T['sin_desenlace'] = False
    if len(U):
        Uc = U.assign(_mid=U.mid.astype(str))
        if Uc.duplicated(['dia', '_mid', 'lado']).any():
            raise Falta(f'{x["celda"]}: unidades duplicadas por (dia, mercado, lado): unicidad rota')
        Uc = Uc.set_index(['dia', '_mid', 'lado'])
        fuera = Uc.index.difference(T.index)
        if len(fuera):
            raise Falta(f'{x["celda"]}: {len(fuera)} unidades rellenas sin lado armado en las ordenes (inconsistencia)')
        Ur = Uc[Uc.gana.notna()]
        T.loc[Uc.index, 'rell'] = True
        T.loc[Uc.index, 'sin_desenlace'] = Uc.gana.isna().values
        for col in ('q', 'L', 'tf', 'mkb1'):
            if col in Uc:
                T.loc[Uc.index, col] = Uc[col].astype(float).values
        if len(Ur):
            T.loc[Ur.index, 'pnl'] = AG.pnl_u(Ur.reset_index(), 'principal').values
            T.loc[Ur.index, 'pnl_sf'] = AG.pnl_u(Ur.reset_index(), 'sin_fee').values
            T.loc[Ur.index, 'cost'] = (Ur.q * Ur.L).astype(float).values
    return T


# ------------------------------------------------------------------ pequenos estadisticos
def sin2(d):
    if len(d) < 4:
        return 'NO_CALCULABLE (<4 dias)'
    top = sorted(d, key=lambda k: -d[k])[:2]
    return float(np.mean([v for k, v in d.items() if k not in top]))


def ic90(v):
    ic = AG.ic_dias(list(v))
    return [ic[1], ic[2]]


def sub_as(T, keys):
    S = T.loc[T.index.intersection(keys)]
    S = S[S.rell & S.mkb1.notna()]
    return AV.as_media(pd.DataFrame(dict(mkb1=S.mkb1.values, L=S.L.values, q=S.q.values)), 'mkb1', True) if len(S) else None


# ------------------------------------------------------------------ vetos antes de armar (hook_eventos)
def eventos_veto(d0, dia, claves):
    """{(mid, k): [n_veto(True), n_libre(False)]} de las consultas no_armar de la celda en el dia; None si no hay hook_eventos."""
    p = (d0 or '') + f'hook_eventos_{dia}.pkl'
    if d0 is None or not os.path.exists(p):
        return None
    cnt = {}
    for e in pd.read_pickle(p)['eventos']:
        if e[0] != 'no_armar':
            continue
        kk = (str(e[1]), int(e[2]))
        if kk in claves:
            a = cnt.setdefault(kk, [0, 0]); a[0 if e[4] else 1] += 1
    return cnt


def clasifica_vetos(a, b, TA, TB, dias):
    """-> (v_0, v_x, info). v_0: lados armados SOLO por la celda (a) que P0 (b) vetó en TODAS sus consultas no_armar; v_x: lados armados solo por P0 que la celda vetó siempre. Sin eventos => queda en Seleccion (declarado)."""
    sx = set(TA.index) - set(TB.index); s0 = set(TB.index) - set(TA.index)
    v0, vx, sin_ev = set(), set(), []
    for d in dias:
        for solo, T, cell, dest in ((sx, TA, b, v0), (s0, TB, a, vx)):
            ks = {(k[1], int(T.k[k])): k for k in solo if k[0] == d and T.k[k] == T.k[k]}
            if not ks:
                continue
            ev = eventos_veto(cell['dir'], d, set(ks))
            if ev is None:
                sin_ev.append(d); continue
            for kk, key in ks.items():
                nv = ev.get(kk)
                if nv and nv[0] > 0 and nv[1] == 0:
                    dest.add(key)
    return v0, vx, dict(dias_sin_hook_eventos=sorted(set(sin_ev)), n_vetados_por_P0=len(v0), n_vetados_por_celda=len(vx),
                        criterio='no_armar True en todas las consultas de la otra celda para ese (mercado, token); la pieza (Calma/gatillo/banda) se atribuye por piezas de politica que difieren')


# ------------------------------------------------------------------ A2: Sel + VetoPre + Mec
def descompone(TX, T0, nperm=2000, semilla=SEED, v_0=frozenset(), v_x=frozenset(), veto_info=None):
    """TX, T0: tablas de lados armados (celda, P0C8). v_0 / v_x: lados 'solo X' vetados por P0 / 'solo P0' vetados por X (clasifica_vetos)."""
    ux, u0 = set(TX.index), set(T0.index)
    nomed = {k for k in ux if TX.sin_desenlace[k]} | {k for k in u0 if T0.sin_desenlace[k]}
    ux, u0 = ux - nomed, u0 - nomed
    both, sx, s0 = sorted(ux & u0), sorted(ux - u0), sorted(u0 - ux)
    U = ux | u0
    sx_v = [k for k in sx if k in v_0]; sx_s = [k for k in sx if k not in v_0]
    s0_v = [k for k in s0 if k in v_x]; s0_s = [k for k in s0 if k not in v_x]
    P = lambda T, ks: float(T.loc[list(ks), 'pnl'].sum()) if len(ks) else 0.0
    sel = P(TX, sx_s) - P(T0, s0_s)
    veto = P(TX, sx_v) - P(T0, s0_v)
    mec = float((TX.loc[both, 'pnl'] - T0.loc[both, 'pnl']).sum()) if both else 0.0
    totx, tot0 = P(TX, ux), P(T0, u0)
    if abs((sel + veto + mec) - (totx - tot0)) > 1e-9 * max(1.0, abs(totx), abs(tot0)):
        raise Identidad(f'Sel+VetoPre+Mec ({sel + veto + mec:.12f}) != dPnL ({totx - tot0:.12f}): identidad rota')
    dias = sorted({k[0] for k in U})
    pd_ = {}
    for d in dias:
        kd = lambda ks: [k for k in ks if k[0] == d]
        bd = kd(both)
        pd_[d] = dict(sel=P(TX, kd(sx_s)) - P(T0, kd(s0_s)), veto=P(TX, kd(sx_v)) - P(T0, kd(s0_v)), mec=float((TX.loc[bd, 'pnl'] - T0.loc[bd, 'pnl']).sum()) if bd else 0.0,
                      n_U=len([k for k in U if k[0] == d]), n_both=len(bd), n_solo_x=len(kd(sx)), n_solo_0=len(kd(s0)))
        pd_[d]['tot'] = pd_[d]['sel'] + pd_[d]['veto'] + pd_[d]['mec']
    pu = lambda f: [pd_[d][f] / pd_[d]['n_U'] for d in dias if pd_[d]['n_U']]
    fx, f0 = TX.rell.reindex(both).values.astype(bool), T0.rell.reindex(both).values.astype(bool)
    px, p0 = TX.pnl.reindex(both).values.astype(float), T0.pnl.reindex(both).values.astype(float)
    cat = {}
    for nm, m in (('ambas_rellenan', fx & f0), ('solo_celda_rellena', fx & ~f0), ('solo_P0_rellena', ~fx & f0), ('ninguna_rellena', ~fx & ~f0)):
        cat[nm] = dict(n=int(m.sum()), d_pnl=float((px[m] - p0[m]).sum()) if m.any() else 0.0)
    kk = [k for k, a, b in zip(both, fx, f0) if a and b]
    dl, dq, dt = ((TX[c].reindex(kk) - T0[c].reindex(kk)) if kk else pd.Series(dtype=float) for c in ('L', 'q', 'tf'))
    asx, as0 = sub_as(TX, kk), sub_as(T0, kk)
    camp = lambda T: {f: (float(T.loc[both, f].mean()) if both else None) for f in ('n_ord', 'n_repega', 'n_regla', 'n_banda')}
    rd = dict(categorias=cat, ambas_rellenan=dict(n=len(kk), d_L_medio=(float(dl.mean()) if len(dl) else None), d_q_medio=(float(dq.mean()) if len(dq) else None), d_tf_ms_mediana=(float(dt.median()) if len(dt) else None),
                                                  as_mkb1_celda=asx, as_mkb1_P0=as0, d_as=(None if asx is None or as0 is None else asx - as0)),
              p_rell_pares=dict(celda=(float(fx.mean()) if len(fx) else None), P0=(float(f0.mean()) if len(f0) else None)),
              ordenes_por_lado_en_pares=dict(celda=camp(TX) if both else None, P0=camp(T0) if both else None,
                                             vida_orden_rellena_s_mediana=dict(celda=(float(TX.vida_s.reindex(kk).median()) if kk else None), P0=(float(T0.vida_s.reindex(kk).median()) if kk else None))))
    # nulo: cambio de signo por BLOQUE mercado (mismo dia+mid), version por par solo como referencia
    d_pair = px - p0
    rng = np.random.default_rng(semilla)
    p_par = p_bloque = None; ncl = 0
    if len(d_pair):
        real = abs(d_pair.sum())
        sg = rng.choice([-1.0, 1.0], size=(nperm, len(d_pair)))
        p_par = (1 + int((np.abs((sg * d_pair).sum(axis=1)) >= real - 1e-12).sum())) / (nperm + 1)
        cl = pd.Series(d_pair, index=pd.MultiIndex.from_tuples([(k[0], k[1]) for k in both])).groupby(level=[0, 1]).sum().values
        ncl = len(cl)
        sg2 = rng.choice([-1.0, 1.0], size=(nperm, ncl))
        p_bloque = (1 + int((np.abs((sg2 * cl).sum(axis=1)) >= real - 1e-12).sum())) / (nperm + 1)
    ds = list(pd_)
    return dict(n_U=len(U), n_celda=len(ux), n_P0=len(u0), n_pares=len(both), n_solo_celda=len(sx), n_solo_P0=len(s0), n_veto_pre_celda_vs_P0=len(sx_v), n_veto_pre_P0_vs_celda=len(s0_v), n_no_medibles_sin_desenlace=len(nomed),
                d_pnl_eur=totx - tot0, seleccion_eur=sel, veto_pre_armado_eur=veto, mecanismo_eur=mec, identidad='OK (Sel+VetoPre+Mec == dPnL, tol 1e-9)', veto_clasificado=veto_info is not None, veto_info=veto_info,
                por_puja_U=dict(seleccion=sel / len(U) if U else None, veto_pre=veto / len(U) if U else None, mecanismo=mec / len(U) if U else None, total=(totx - tot0) / len(U) if U else None),
                por_dia=pd_, ic90_dias=dict(sel_eur=ic90([pd_[d]['sel'] for d in ds]), veto_eur=ic90([pd_[d]['veto'] for d in ds]), mec_eur=ic90([pd_[d]['mec'] for d in ds]), tot_eur=ic90([pd_[d]['tot'] for d in ds]), mec_por_puja=ic90(pu('mec'))),
                sin2=dict(sel_eur=sin2({d: pd_[d]['sel'] for d in ds}), mec_eur=sin2({d: pd_[d]['mec'] for d in ds}), tot_eur=sin2({d: pd_[d]['tot'] for d in ds})),
                dias_pos=dict(sel=sum(pd_[d]['sel'] > 0 for d in ds), veto=sum(pd_[d]['veto'] > 0 for d in ds), mec=sum(pd_[d]['mec'] > 0 for d in ds), tot=sum(pd_[d]['tot'] > 0 for d in ds), n_dias=len(ds)),
                desglose_mecanismo=rd, nulo_permutacion=dict(n_perm=nperm, semilla=semilla, bloque='mercado (dia, mid); en una moneda mid == cierre de 5 min', n_bloques=ncl, p_dos_colas_mec_por_bloque=p_bloque,
                                                             p_dos_colas_mec_por_par_anticonservador=p_par, p_min=1.0 / (nperm + 1), nota='NO usa PL_*; el IC90 por dias sigue siendo el principal'))


def control_crudo(x, T, c, nomed_keys=()):
    U = x['U']
    if not len(U):
        return 0.0
    Ur = U[U.gana.notna()]
    idx = set(T.index)
    k = list(zip(Ur.dia, Ur.mid.astype(str), Ur.lado))
    keep = np.array([kk in idx and kk not in nomed_keys for kk in k], bool)
    return float(AG.pnl_u(Ur[keep], 'principal').sum()) if keep.any() else 0.0


def par_completo(a, b, dias_c, c, nperm, rotulo, con_vetos=True):
    TA, TB = tabla_lados(a, c), tabla_lados(b, c)
    dd = set(dias_c)
    TA, TB = TA[[k[0] in dd for k in TA.index]], TB[[k[0] in dd for k in TB.index]]
    v0 = vx = frozenset(); info = None
    if con_vetos:
        v0, vx, info = clasifica_vetos(a, b, TA, TB, sorted(dd))
    r = descompone(TA, TB, nperm, v_0=v0, v_x=vx, veto_info=info)
    nom = {k for k in TA.index if TA.sin_desenlace[k]} | {k for k in TB.index if TB.sin_desenlace[k]}
    ca = control_crudo({'U': a['U'][a['U'].dia.isin(dd)]}, TA, c, nom)
    cb = control_crudo({'U': b['U'][b['U'].dia.isin(dd)]}, TB, c, nom)
    if abs((ca - cb) - r['d_pnl_eur']) > 1e-9 * max(1.0, abs(ca), abs(cb)):
        raise Identidad(f'{rotulo}: control crudo {ca - cb:.12f} != dPnL de la tabla {r["d_pnl_eur"]:.12f}')
    r['control_crudo'] = 'OK (pnl desde unidades crudas == tabla)'
    return r


# ------------------------------------------------------------------ piezas / pares de ablacion
def cfg_celda(celda, raiz=None):
    d0 = dir_celda(celda, raiz)
    if d0 is None:
        return None
    for d in V.DISENO + V.EVAL + list(B1_DIAS):
        j = V.lee_cfg(d0, [d])[d]
        if j is not None:
            return j
    return None


def politica_celda(celda, raiz=None):
    j = cfg_celda(celda, raiz)
    return V.politica(j) if j is not None else None


def identidad_motor(celda, raiz=None):
    """sha_modulo, sha_anclas, seed, config por moneda, sha de runner/frec: dos celdas son 'el mismo motor' solo si coinciden todos. None si no hay f4_cfg."""
    j = cfg_celda(celda, raiz)
    if j is None:
        return None
    f7, c = j.get('f7') or {}, j.get('cfg') or {}
    return dict(_mode=c.get('mode'), sha_modulo=j.get('sha_modulo'), sha_anclas=c.get('sha_anclas'), seed=c.get('seed'), por_moneda=json.dumps(f7.get('por_moneda'), sort_keys=True, default=str), runner_sha=f7.get('runner_sha'), frec_sha=f7.get('frec_sha'))


def motor_comparable(ca, cb, raiz=None):
    ma, mb = identidad_motor(ca, raiz), identidad_motor(cb, raiz)
    if ma is None or mb is None:
        return False, f'sin f4_cfg ({ca if ma is None else cb}): motor no verificable'
    solo_pcp = ('sha_anclas',) if not (ma.get('_mode') == 'pcp' and mb.get('_mode') == 'pcp') else ()      # las anclas de latencia solo existen en el modulo PCP: P0C8 (sin PCP) no las tiene
    dif = [k for k in MOTOR_CLAVES if k not in solo_pcp and ma[k] != mb[k]]
    return (not dif), ('' if not dif else 'distinto motor/config: ' + ','.join(dif))


def piezas_dif(pa, pb):
    if pa is None or pb is None:
        return None
    return sorted({PIEZA_DE.get(k, k) for k in set(pa) | set(pb) if k not in ('sha_modulo', 'sha_anclas', 'seed') and pa.get(k) != pb.get(k)})


def pares_ablacion(finalista, p0, universo):
    """-> (pares incluidos [(celda, base, pieza, rol)], excluidos [dict motivo], politicas). Una pieza + mismo motor; vecinas de P0C8 = inferencia, vecinas de la finalista = diagnostico (maldicion del ganador)."""
    pol = {n: politica_celda(n) for n in set(universo) | {finalista, p0}}
    inc, exc = [], []
    for base in (p0, finalista):
        for n in sorted(universo):
            if n in (base, p0, finalista) or n.endswith('_INF') or pol.get(n) is None or pol.get(base) is None:
                continue
            dif = piezas_dif(pol[n], pol[base])
            if dif is None or len(dif) != 1:
                continue
            ok, mot = motor_comparable(n, base)
            if not ok:
                exc.append(dict(celda=n, referencia=base, pieza=dif[0], motivo=mot)); continue
            inc.append((n, base, dif[0], 'inferencia (vs P0C8, no seleccionada)' if base == p0 else 'diagnostico (vecina de la finalista: maldicion del ganador)'))
    inc = sorted(set(inc), key=lambda t: (t[3] != 'inferencia (vs P0C8, no seleccionada)', t[2], t[0], t[1]))[:MAX_PARES]
    return inc, exc[:50], {n: v for n, v in pol.items() if v is not None}


def universo_c8():
    return sorted({os.path.basename(p.rstrip('/')) for p in glob.glob(FA.F4 + 'motor/*_c8')})


def dias_ok(x, ds):
    return all(x['fuente'].get(d) in ('cache', 'recomputado') for d in ds)


IN_SAMPLE = ('IN-SAMPLE: decide elige la finalista con DEV+EVAL (f7_agrega_v2.py:458-459), asi que DEV y EVAL NO son fuera de muestra. Inferencia solo con ablaciones contra P0C8 (no seleccionadas); '
             'las vecinas de la finalista son diagnostico (maldicion del ganador). Primera medida fuera de muestra del mecanismo: B1 (18/24-N) o la confirmacion >=29-N.')


def a2_moneda(c, fin, p0, ds_dev, ds_ev, nperm, ex):
    dias_all = [d for d in ds_dev + ds_ev if (c, d) not in MK.PARTIAL]
    a, b = carga(fin, dias_all, c), carga(p0, dias_all, c)
    r = dict(coin=c, celda=fin, p0=p0, dias_usados=dias_all, fuente_celda=a['fuente'], fuente_p0=b['fuente'], lectura=IN_SAMPLE,
             etiqueta=('BAJA_POTENCIA (XRP: 2 DEV / 1 EVAL sin dias PARTIAL)' if c == 'xrp' else 'PROVISIONAL (IN-SAMPLE)'))
    ok_m, mot = motor_comparable(fin, p0)
    r['motor_comparable'] = dict(ok=ok_m, motivo=mot or None)
    falt = [d for d in dias_all if not (dias_ok(a, [d]) and dias_ok(b, [d]))]
    if falt:
        r['estado'] = 'PARTIAL'; r['faltan_dias_celda_o_P0'] = falt
    dd = [d for d in dias_all if d not in falt]
    sub = {'todos_IN_SAMPLE': dd, 'DEV_IN_SAMPLE': [d for d in dd if d in ds_dev], 'EVAL_IN_SAMPLE': [d for d in dd if d in ds_ev]}
    if ex:
        sub['sin_excluidos_IN_SAMPLE'] = [d for d in dd if d not in ex]
    r['descomposicion'] = {sk: (par_completo(a, b, ds, c, nperm, f'{c}/{sk}') if ds else dict(estado='SIN_DIAS')) for sk, ds in sub.items()}
    gem = carga(fin + '_INF', dias_all, c)
    r['gemela_INF_vs_celda'] = (par_completo(gem, a, [d for d in dd if dias_ok(gem, [d])], c, nperm, f'{c}/INF') if any(dias_ok(gem, [d]) for d in dd) else NO_MEDIDA)
    pares, exc, pols = pares_ablacion(fin, p0, universo_c8() if p0.endswith('C8') else sorted(FA.registra()))
    r['piezas_celda_vs_P0'] = piezas_dif(pols.get(fin), pols.get(p0))
    r['ablaciones'] = dict(pares=[], excluidos=exc, tope=MAX_PARES, criterio='celdas ya simuladas que difieren en UNA pieza Y comparten sha_modulo/sha_anclas/seed/config por moneda/sha runner+frec; orden estructural, no por resultado', nota='una pieza no simulada (p. ej. cupo) no se ablaciona')
    for n, base, pz, rol in pares:
        x, y = carga(n, dias_all, c), carga(base, dias_all, c)
        e = dict(celda=n, referencia=base, pieza=pz, rol=rol)
        for sk, ds in (('DEV', ds_dev), ('EVAL', ds_ev)):
            ds = [d for d in ds if (c, d) not in MK.PARTIAL]
            e[sk] = par_completo(x, y, ds, c, nperm, f'{c}/{n}/{sk}') if ds and dias_ok(x, ds) and dias_ok(y, ds) else dict(estado='NO_SIMULADA', motivo=f'celda o referencia sin los dias {sk} ya simulados (missing, no 0)')
        r['ablaciones']['pares'].append(e)
    r.setdefault('estado', 'COMPLETE')
    return r


# ------------------------------------------------------------------ cobertura (tape sa_ms2 para A1; L2 para B1)
def cobertura_desde_slots(slots, falta):
    """Pura: histograma por hora y contigüidad de los slots sin tape. Contiguo = corrida >= RUN_MIN_TRAMO slots consecutivos, o >= 3 faltantes con >= 50 % en una hora. 2 huecos separados NO son contiguos."""
    por_hora = {h: dict(esperados=12, faltan=0) for h in range(24)}
    for s in falta:
        por_hora[s.hour]['faltan'] += 1
    idx = {s: i for i, s in enumerate(slots)}
    run = best = 0; prev = None
    for i in sorted(idx[s] for s in falta):
        run = run + 1 if prev is not None and i == prev + 1 else 1
        best = max(best, run); prev = i
    max_hora = max((v['faltan'] for v in por_hora.values()), default=0)
    contiguo = bool(falta) and (best >= RUN_MIN_TRAMO or (len(falta) >= 3 and max_hora >= FRAC_MIN_HORA * len(falta)))
    return dict(estado='MEDIDA', n_slots=len(slots), n_faltan=len(falta), fraccion_con_tape=1.0 - len(falta) / len(slots), faltan_utc=[s.strftime('%H:%M') for s in falta], por_hora={h: v for h, v in por_hora.items() if v['faltan']},
                corrida_contigua_max_slots=best, max_faltan_en_una_hora=max_hora, tramo_contiguo=contiguo,
                veredicto=('TRAMO_CONTIGUO: marcar/excluir solo ese tramo' if contiguo else 'DISPERSO: no es un tramo contiguo'),
                criterio=f'contiguo si corrida >= {RUN_MIN_TRAMO} slots consecutivos (15 min) o >= 3 faltantes con >= {int(FRAC_MIN_HORA * 100)} % en una hora; slot = inicio (tmap trae el FIN: inicio = fin - 5 min); proxy = mid 5min con algun q en sa_ms2')


def _slots_con_tape(c, dia):
    z = np.load(SA2 % dia, allow_pickle=True)
    tm = z['tmap']; cnt = np.bincount(z['q_k'].astype(np.int64), minlength=len(tm))
    t0 = pd.Timestamp(dia, tz='UTC')
    slots = [t0 + pd.Timedelta(minutes=5 * i) for i in range(288)]
    cub, mids = {}, {}
    for i, row in enumerate(tm):
        if str(row[0]).lower() == c and str(row[1]) == '5min':
            ini = pd.Timestamp(str(row[3])) - pd.Timedelta(minutes=5)
            cub[ini] = cub.get(ini, 0) + int(cnt[i]); mids[ini] = str(row[2])
    return slots, cub, mids


def cobertura_tape_hora(c, dia):
    if not os.path.exists(SA2 % dia):
        return dict(estado=NO_MEDIDA, motivo=f'sin {SA2 % dia}')
    slots, cub, _ = _slots_con_tape(c, dia)
    return cobertura_desde_slots(slots, [s for s in slots if cub.get(s, 0) <= 0])


def mids_con_tape(c, dia):
    """Mids con tape en su slot Y en los dos vecinos (los del borde de un hueco tienen tape parcial: se quitan, N2 del red-team). Fuera del dia se asume presente."""
    slots, cub, mids = _slots_con_tape(c, dia)
    ok = lambda s: cub.get(s, 1 if (s < slots[0] or s > slots[-1]) else 0) > 0
    d5 = pd.Timedelta(minutes=5)
    return {mids[s] for s in slots if s in mids and ok(s) and ok(s - d5) and ok(s + d5)}


@functools.lru_cache(maxsize=4)
def cobertura_l2(dia):
    """{(coin, mid): fraccion de bins de 5 s con alguna fila d del L2 en la ventana [fin-300 s, fin]} desde ms2ref/l2/d_<dia>.csv.zst (la fuente del deficit ~0,44). Ausente => Falta (fail-closed, sin sustituto)."""
    p = L2DIR + f'd_{dia}.csv.zst'; p2 = L2DIR + f'd_{dia}.csv'
    if not os.path.exists(SA2 % dia) or not (os.path.exists(p) or os.path.exists(p2)):
        raise Falta(f'sin L2 de {dia} ({p}) o sin sa_ms2: no se mide cobertura (no se sustituye por tape)')
    tm = np.load(SA2 % dia, allow_pickle=True)['tmap']
    T0 = int(pd.Timestamp(dia, tz='UTC').timestamp() * 1000); NB = 17280
    A = np.zeros((len(tm), NB), bool)
    pr = subprocess.Popen(['zstd', '-dc', p], stdout=subprocess.PIPE) if os.path.exists(p) else None
    src = pr.stdout if pr else p2
    for ch in pd.read_csv(src, header=None, names=['f', 'k', 't', 'seq', 'p', 's'], usecols=[1, 2], dtype={'k': np.int32, 't': np.int64}, chunksize=2_000_000):
        b = (ch.t.values - T0) // 5000; ok = (b >= 0) & (b < NB); A[ch.k.values[ok], b[ok]] = True
    if pr:
        pr.wait()
        if pr.returncode != 0:
            raise Falta(f'zstd -dc fallo rc={pr.returncode} en {p}')
    out = {}
    for i, r in enumerate(tm):
        if str(r[1]) != '5min' or str(r[0]) not in ('ETH', 'SOL', 'XRP'):
            continue
        fin = int(pd.Timestamp(str(r[3])).timestamp() * 1000); b0 = (fin - 300000 - T0) // 5000
        if b0 < 0 or b0 + 60 > NB:
            continue
        k = (str(r[0]).lower(), str(r[2])); out[k] = out.get(k, np.zeros(60, bool)) | A[i, b0:b0 + 60]
    return {k: float(v.mean()) for k, v in out.items()}


def resumen_l2(cov, c, dia):
    fr = {m: v for (cc, m), v in cov.items() if cc == c}
    cub = {m for m, v in fr.items() if v >= UMBRAL_L2}
    return dict(umbral=UMBRAL_L2, n_mercados=len(fr), n_cubiertos=len(cub), fraccion_usada=(len(cub) / len(fr) if fr else None), fuente=f'ms2ref/l2/d_{dia}.csv.zst', distribucion=dict(cero=sum(v == 0 for v in fr.values()), uno=sum(v >= 0.999 for v in fr.values()), intermedio=sum(0 < v < 0.999 for v in fr.values())))


# ------------------------------------------------------------------ A1: XRP parcial
def a1_xrp(fin, p0, ds_dev, ds_ev, nperm, ex):
    c = 'xrp'; dias = ds_dev + ds_ev
    r = dict(coin=c, celda=fin, p0=p0, etiqueta='BAJA_POTENCIA: 3 dias DEV / 3 EVAL con tape 0,986-0,993 en 16/26/27-N; cifras PROVISIONAL IN-SAMPLE, nunca confirmatorias, no suprimida', dias=dias, dias_parciales=[d for d in dias if (c, d) in MK.PARTIAL])
    cob = {d: cobertura_tape_hora(c, d) for d in dias if (c, d) in MK.PARTIAL}
    for d, cb in cob.items():
        decl = FRAC_DECLARADA.get((c, d))
        if cb.get('estado') == 'MEDIDA' and decl is not None:
            cb['fraccion_declarada_contrato'] = decl; cb['proxy_coincide_declarada'] = bool(abs(cb['fraccion_con_tape'] - decl) <= 1.5 / 288)
            cb['nota_proxy'] = None if cb['proxy_coincide_declarada'] else 'el proxy difiere de la fraccion declarada en >1 slot: cautela'
    r['cobertura_horaria_parciales'] = cob
    cubiertos = {d: (mids_con_tape(c, d) if (c, d) in MK.PARTIAL else None) for d in dias}
    a, b = carga(fin, dias, c, parcial=True), carga(p0, dias, c, parcial=True)
    falt = [d for d in dias if not (dias_ok(a, [d]) and dias_ok(b, [d]))]
    r['fuente_celda'], r['fuente_p0'] = a['fuente'], b['fuente']
    if falt:
        r['faltan_dias'] = falt
    dd = [d for d in dias if d not in falt]
    TA, TB = tabla_lados(a, c), tabla_lados(b, c)
    fuera = {}
    for T, nm in ((TA, 'celda'), (TB, 'P0')):
        mal = [k for k in T.index if cubiertos.get(k[0]) is not None and k[1] not in cubiertos[k[0]]]
        fuera[nm] = len(mal)
        if mal:
            T.drop(index=mal, inplace=True)
    r['lados_armados_fuera_del_subconjunto_con_tape'] = fuera
    r['subconjunto'] = 'solo mercados con tape en su slot y en los dos vecinos (dias parciales); celda y P0C8 sobre ese MISMO subconjunto (union de lados armados)'
    sub = {'todos': dd, 'DEV': [d for d in dd if d in ds_dev], 'EVAL': [d for d in dd if d in ds_ev]}
    if ex:
        sub['sin_excluidos'] = [d for d in dd if d not in ex]
    r['escenarios'] = {}
    for sk, ds in sub.items():
        if not ds:
            r['escenarios'][sk] = dict(estado='SIN_DIAS'); continue
        s = set(ds)
        A = TA[[k[0] in s for k in TA.index]]; B = TB[[k[0] in s for k in TB.index]]
        d = descompone(A, B, nperm)
        nU = d['n_U']
        pdc = {x: float(A.loc[[k for k in A.index if k[0] == x], 'pnl'].sum()) for x in ds}
        pdp = {x: float(B.loc[[k for k in B.index if k[0] == x], 'pnl'].sum()) for x in ds}
        nud = {x: v['n_U'] for x, v in d['por_dia'].items()}
        evd = {x: pdc[x] / nud[x] for x in ds if nud.get(x)}; evp = {x: pdp[x] / nud[x] for x in ds if nud.get(x)}
        cost = float(A.cost.sum())
        r['escenarios'][sk] = dict(dias=ds, n_U=nU, celda=dict(pnl=float(A.pnl.sum()), pnl_por_dia=pdc, ev_inc=float(A.pnl.sum()) / nU if nU else None, ic90_dias=ic90(list(evd.values())), sin2=sin2(evd),
                                                                ev_cond_eur=(float(A.pnl.sum()) / cost if cost > 0 else None), n_rell=int(A.rell.sum()), tasa_no_relleno=(1 - float(A.rell.sum()) / len(A)) if len(A) else None),
                                   P0=dict(pnl=float(B.pnl.sum()), pnl_por_dia=pdp, ev_inc=float(B.pnl.sum()) / nU if nU else None, ic90_dias=ic90(list(evp.values())), n_rell=int(B.rell.sum())),
                                   d_celda_vs_P0=dict(d_pnl=d['d_pnl_eur'], seleccion=d['seleccion_eur'], mecanismo=d['mecanismo_eur'], ic90_tot_dias=d['ic90_dias']['tot_eur'], dias_pos=d['dias_pos']['tot'], n_dias=d['dias_pos']['n_dias']), marca='BAJA_POTENCIA')
    r['estado'] = 'COMPLETE' if not falt else 'PARTIAL'
    return r, TA


def cartera_con_sin_xrp(celdas, ds_all, ex, xrp_tabla):
    pn = {}
    for c in ('eth', 'sol'):
        if c not in celdas:
            continue
        T = tabla_lados(carga(celdas[c], [d for d in ds_all if (c, d) not in MK.PARTIAL], c), c)
        pn[c] = {d: float(T.loc[[k for k in T.index if k[0] == d], 'pnl'].sum()) for d in sorted({k[0] for k in T.index})}
    if xrp_tabla is not None:
        pn['xrp'] = {d: float(xrp_tabla.loc[[k for k in xrp_tabla.index if k[0] == d], 'pnl'].sum()) for d in sorted({k[0] for k in xrp_tabla.index})}
    out = dict(nota='suma aditiva de monedas simuladas por separado (cupo/hilo compartido NO modelado: no usar como cifra de cartera); XRP BAJA_POTENCIA')
    for nombre, mon in (('sin_XRP', ('eth', 'sol')), ('con_XRP_BAJA_POTENCIA', ('eth', 'sol', 'xrp'))):
        for sub, excl in (('con_todos_los_dias', ()), ('sin_excluidos', tuple(ex))):
            ms = [m for m in mon if m in pn]
            if not ms:
                out[f'{nombre}/{sub}'] = dict(estado='SIN_MONEDAS'); continue
            dias = sorted(set.intersection(*[set(pn[m]) for m in ms]) - set(excl))
            if not dias:
                out[f'{nombre}/{sub}'] = dict(estado='SIN_DIAS'); continue
            pdia = {d: sum(pn[m][d] for m in ms) for d in dias}
            out[f'{nombre}/{sub}'] = dict(estado='MEDIDA', monedas=ms, dias=dias, pnl_por_dia=pdia, pnl_dia=float(np.mean(list(pdia.values()))), ic90_dias=ic90(list(pdia.values())), sin2=sin2(pdia), dias_pos=sum(v > 0 for v in pdia.values()))
    return out


# ------------------------------------------------------------------ A3: estabilidad del ranking dentro de DEV (leave-one-day-out)
def spec_a3(k, nperm):
    s = dict(tipo='ESTABILIDAD del ranking dentro de DEV (leave-one-day-out); NO es inversion DEV->EVAL', pliegues='un pliegue por dia DEV apartado (16,17,25-N; XRP 17,25 con el 16 PARTIAL: BAJA_POTENCIA)', k=k,
             ranking_entrenamiento='ROI EUR-ponderado = suma pnl / suma coste de la celda en los OTROS dias DEV (celdas sin coste o con coste de entrenamiento < p10 excluidas del pliegue y contadas)',
             estadistico='suma sobre pliegues de [ROI(top-k agrupado) - ROI(peor-k agrupado)] en el dia apartado, ROI agrupado = suma pnl / suma coste de las k celdas (no premia armar menos)',
             nulo='permutacion de las etiquetas de celda DENTRO del dia apartado, independiente por pliegue (estratificada); p = (1+#>=real)/(N+1)', n_perm=nperm, multiplicidad='Bonferroni por monedas medidas; k y criterio no se barren',
             sensibilidad='pnl sin fee (fee comun) y pliegue por pliegue; fee por fecha: ' + json.dumps({d: FEE_DIA[d] for d in ('2026-11-16', '2026-11-17', '2026-11-25')}),
             secundarios_sin_inferencia='EV incondicional por lado de U*, EV por unidad rellena, lados armados medios de top y peor, familias distintas en el top',
             rejilla='la rejilla A1c8 (80 familias de f7_cobertura) se definio por estructura, pero se simula SOLO en 16/17/25-N y tanda1 ya se miro en esos dias: el dia apartado NO es limpio y la estabilidad sale inflada (declarado)')
    s['sha256'] = hashlib.sha256(json.dumps(s, sort_keys=True).encode()).hexdigest()
    return s


def a3_nucleo(cand, D, dias_dev, k, nperm, pnl_col='pnl', semilla=SEED):
    """Pura. D[celda][dia] = dict(pnl, pnl_sf, cost, n_arm, n_fill). -> dict con estadistico real, nulo y secundarios por pliegue."""
    rng = np.random.default_rng(semilla)
    pl, reales, per_fold, excl = {}, {}, {}, {}
    for h in dias_dev:
        tr = [d for d in dias_dev if d != h]
        val = [n for n in cand if sum(D[n][d]['cost'] for d in tr) > 0]
        if val:  # 3-Dic red-team D1: suelo de coste = p10 del coste de entrenamiento (celdas con coste infimo = ROI ruidoso)
            ct = np.array([sum(D[n][d]['cost'] for d in tr) for n in val]); piso = float(np.percentile(ct, 10))
            val = [n for n, c in zip(val, ct) if c >= piso]
        excl[h] = len(cand) - len(val)
        if len(val) < 3 * k:
            per_fold[h] = dict(estado='NO_APLICABLE', motivo=f'{len(val)} celdas validas (<3k={3 * k})'); continue
        sc = np.array([sum(D[n][d][pnl_col] for d in tr) / sum(D[n][d]['cost'] for d in tr) for n in val])
        o = np.argsort(-sc, kind='stable'); top, peor = o[:k], o[-k:]

        def roi(idx, val=val, h=h):
            c_ = sum(D[val[i]][h]['cost'] for i in idx)
            return (sum(D[val[i]][h][pnl_col] for i in idx) / c_) if c_ > 0 else None
        rt, rp = roi(top), roi(peor)
        if rt is None or rp is None:
            per_fold[h] = dict(estado='NO_MEDIBLE', motivo='sin coste agrupado en el dia apartado (top o peor)'); continue
        reales[h] = rt - rp; pl[h] = (val, roi)
        per_fold[h] = dict(estado='MEDIDA', top=[val[i] for i in top], peor=[val[i] for i in peor], roi_top=rt, roi_peor=rp, diferencia=rt - rp, celdas_validas=len(val), celdas_sin_coste_entrenamiento=excl[h],
                           lados_armados_medios=dict(top=float(np.mean([D[val[i]][h]['n_arm'] for i in top])), peor=float(np.mean([D[val[i]][h]['n_arm'] for i in peor]))),
                           ev_por_unidad_rellena=dict(top=(sum(D[val[i]][h][pnl_col] for i in top) / max(1, sum(D[val[i]][h]['n_fill'] for i in top))), peor=(sum(D[val[i]][h][pnl_col] for i in peor) / max(1, sum(D[val[i]][h]['n_fill'] for i in peor)))))
    if not reales or len(reales) < len(dias_dev):
        return dict(estado='NO_APLICABLE' if not reales else 'PARCIAL', pliegues=per_fold, motivo='algun pliegue no medible: no se publica estadistico combinado (no se rellena)', pnl_col=pnl_col)
    real = float(sum(reales.values()))
    ge = 0
    for _ in range(nperm):
        t = 0.0; ok = True
        for h, (val, roi) in pl.items():
            p = rng.permutation(len(val)); a, b = roi(p[:k], val, h), roi(p[-k:], val, h)
            if a is None or b is None:
                ok = False; break
            t += a - b
        ge += int(ok and t >= real - 1e-12)
    return dict(estado='MEDIDA', pnl_col=pnl_col, estadistico_real=real, p=(1 + ge) / (nperm + 1), p_min=1.0 / (nperm + 1), n_perm=nperm, pliegues=per_fold, pliegues_positivos=sum(v > 0 for v in reales.values()), n_pliegues=len(reales),
                celdas_distintas_en_top=len({n for v in per_fold.values() if v['estado'] == 'MEDIDA' for n in v['top']}))


def a3_estabilidad(c, cand, ds_dev, k, nperm, pol_sig):
    dias = [d for d in ds_dev if (c, d) not in MK.PARTIAL]
    r = dict(coin=c, k=k, n_celdas_candidatas=len(cand), pliegues_dias=dias, etiqueta=('BAJA_POTENCIA (2 pliegues)' if c == 'xrp' else 'ESTABILIDAD EN DEV (no inversion DEV->EVAL)'))
    if len(dias) < 2 or len(cand) < 3 * k:
        r['estado'] = 'NO_APLICABLE'; r['motivo'] = f'{len(dias)} dias DEV / {len(cand)} celdas (<3k={3 * k}): nada se rellena'; return r
    D, excl = {}, {}
    for n in cand:
        x = carga(n, dias, c)
        if not dias_ok(x, dias):
            excl[n] = 'faltan dias DEV'; continue
        T = tabla_lados(x, c)
        D[n] = {d: (lambda S: dict(pnl=float(S.pnl.sum()), pnl_sf=float(S.pnl_sf.sum()), cost=float(S.cost.sum()), n_arm=int(len(S)), n_fill=int(S.rell.sum())))(T[[kk[0] == d for kk in T.index]]) for d in dias}
    ok = sorted(D)
    r['celdas_excluidas'] = excl
    r['principal_con_fee_por_fecha'] = a3_nucleo(ok, D, dias, k, nperm, 'pnl')
    r['sensibilidad_fee_comun_cero'] = a3_nucleo(ok, D, dias, k, nperm, 'pnl_sf')
    top = {n for v in r['principal_con_fee_por_fecha'].get('pliegues', {}).values() if v.get('estado') == 'MEDIDA' for n in v['top']}
    r['familias_distintas_en_top'] = len({pol_sig.get(n) for n in top})
    r['estado'] = r['principal_con_fee_por_fecha']['estado']
    return r


def sig_politica(n):
    p = politica_celda(n)
    return None if p is None else (p.get('ksem'), p.get('calma'), p.get('g250'), p.get('g250_var'))


def bonferroni(res):
    ms = [c for c, v in res.items() if v.get('estado') == 'MEDIDA']
    m = len(ms)
    for c in ms:
        v = res[c]; pr = v['principal_con_fee_por_fecha']; se = v['sensibilidad_fee_comun_cero']
        v['p_bonferroni_monedas'] = min(1.0, pr['p'] * m)
        v['ranking_estable_en_DEV'] = bool(pr['p'] * m <= 0.05 and pr['pliegues_positivos'] == pr['n_pliegues'] and se.get('estado') == 'MEDIDA' and se['estadistico_real'] > 0)
        v['lectura'] = 'estabilidad dentro de DEV con rejilla mirada en esos dias (inflada); n efectivo << n celdas (vecinas correladas); no es validacion DEV->EVAL'
    return m


# ------------------------------------------------------------------ B1: pareado 18/24-N sobre mercados con L2
def cobertura_por_hora_l2(cov, c, dia):
    fr = {m: v for (cc, m), v in cov.items() if cc == c}
    tm = np.load(SA2 % dia, allow_pickle=True)['tmap']
    hora = {str(r[2]): (pd.Timestamp(str(r[3])) - pd.Timedelta(minutes=5)).hour for r in tm if str(r[0]).lower() == c and str(r[1]) == '5min'}
    por = {h: [0, 0] for h in range(24)}
    for m, v in fr.items():
        if m in hora:
            por[hora[m]][1] += 1; por[hora[m]][0] += int(v >= UMBRAL_L2)
    frac = {h: (a / b if b else None) for h, (a, b) in por.items()}
    cub = [h for h in range(24) if frac[h] is not None and frac[h] >= 0.9]
    bl, prev = 0, None
    for h in cub:
        bl += 0 if prev is not None and h == prev + 1 else 1; prev = h
    return dict(por_hora_fraccion=frac, horas_cubiertas=cub, n_bloques_cubiertos=bl, patron=('BLOQUES_HORARIOS: la comparacion vale SOLO en esas horas' if 0 < len(cub) < 24 and bl <= 3 else ('TODO_EL_DIA' if len(cub) == 24 else 'DISPERSO')))


def b1_pareado(celdas, p0, nperm, raiz=B1_RAIZ, cov_fn=cobertura_l2):
    out = {}
    for c, fin in celdas.items():
        r = dict(coin=c, celda=fin, p0=p0, etiqueta=('BAJA_POTENCIA' if c == 'xrp' else 'PROVISIONAL') + '; captura L2 ~0,44; fee 18-N 0,07 / 24-N 0,01: solo diferencias pareadas, nunca EV absoluto')
        dias = list(B1_DIAS)
        a, b, g = (carga(x, dias, c, raiz=raiz) for x in (fin, p0, fin + '_INF'))
        r['fuente'] = dict(celda=a['fuente'], p0=b['fuente'], gemela=g['fuente'])
        ok = [d for d in dias if dias_ok(a, [d]) and dias_ok(b, [d])]
        r['dias_medidos'] = ok; r['dias_faltantes'] = [d for d in dias if d not in ok]
        covs = {d: cov_fn(d) for d in ok}                                           # Falta => la moneda queda FALLO (fail-closed)
        r['cobertura_L2'] = {d: dict(resumen_l2(covs[d], c, d), **cobertura_por_hora_l2(covs[d], c, d)) for d in ok}
        TA, TB, TG = (tabla_lados(x, c) for x in (a, b, g))
        fuera = {}
        for T, nm in ((TA, 'celda'), (TB, 'P0'), (TG, 'gemela')):
            mal = [k for k in T.index if covs.get(k[0]) is not None and covs[k[0]].get((c, k[1]), 0.0) < UMBRAL_L2]
            fuera[nm] = len(mal)
            if mal:
                T.drop(index=mal, inplace=True)
        r['lados_fuera_cobertura_L2_no_medibles'] = fuera
        sub = {d: [d] for d in ok}
        if len(ok) > 1:
            sub['ambos_dias'] = ok
        r['celda_vs_P0'], r['gemela_vs_celda'] = {}, {}
        for sk, ds in sub.items():
            s_ = set(ds)
            f_ = lambda T: T[[k[0] in s_ for k in T.index]]
            r['celda_vs_P0'][sk] = par_completo_t(a, b, f_(TA), f_(TB), ds, nperm)
            r['gemela_vs_celda'][sk] = par_completo_t(g, a, f_(TG), f_(TA), ds, nperm) if len(TG) else NO_MEDIDA
        r['estado'] = 'COMPLETE' if ok and not r['dias_faltantes'] else ('PARTIAL' if ok else 'NO_MEDIDA')
        out[c] = r
    return out


def par_completo_t(a, b, TA, TB, ds, nperm):
    v0, vx, info = clasifica_vetos(a, b, TA, TB, ds)
    return descompone(TA, TB, nperm, v_0=v0, v_x=vx, veto_info=info)


# ------------------------------------------------------------------ salida
def atomico(obj, ruta):
    json.dump(IC.limpia(obj), open(ruta + '.tmp', 'w'), indent=1)
    os.replace(ruta + '.tmp', ruta)


def md(rep):
    f = lambda v: 'NA' if v is None or isinstance(v, str) else f'{v:+.4f}'
    L = [f"# L1a/L2/L3 F7 ({rep['estado']}) {rep['fin_utc']}", 'PROVISIONAL; A2 DEV/EVAL = IN-SAMPLE (decide elige con ellos): inferencia solo con ablaciones vs P0C8; XRP BAJA_POTENCIA (con cifras).', '']
    for c, r in rep.get('a2', {}).items():
        L.append(f"## A2 {c.upper()} {r.get('celda')} vs {r.get('p0')}: {r.get('estado')} piezas_dif={r.get('piezas_celda_vs_P0')} motor_comparable={r.get('motor_comparable')}")
        for sk, d in r.get('descomposicion', {}).items():
            if 'seleccion_eur' in d:
                L.append(f"- {sk}: dPnL {f(d['d_pnl_eur'])} = Sel {f(d['seleccion_eur'])} + VetoPre {f(d['veto_pre_armado_eur'])} + Mec {f(d['mecanismo_eur'])} EUR (U {d['n_U']}, pares {d['n_pares']}); IC90 dias Mec {d['ic90_dias']['mec_eur']}; sin2 Mec {f(d['sin2']['mec_eur'])}; "
                         f"p_bloque {d['nulo_permutacion']['p_dos_colas_mec_por_bloque']} (por par {d['nulo_permutacion']['p_dos_colas_mec_por_par_anticonservador']}); d_AS {f(d['desglose_mecanismo']['ambas_rellenan']['d_as'])}")
        for e in r.get('ablaciones', {}).get('pares', []):
            L.append(f"  - ablacion [{e['pieza']}] {e['celda']} vs {e['referencia']} ({e['rol']}): " + '; '.join(f"{sk} " + (f"dPnL {f(e[sk]['d_pnl_eur'])} (Sel {f(e[sk]['seleccion_eur'])}, Veto {f(e[sk]['veto_pre_armado_eur'])}, Mec {f(e[sk]['mecanismo_eur'])})" if 'seleccion_eur' in e[sk] else e[sk].get('estado', '?')) for sk in ('DEV', 'EVAL')))
        for e in r.get('ablaciones', {}).get('excluidos', [])[:10]:
            L.append(f"  - EXCLUIDO {e['celda']} vs {e['referencia']} [{e['pieza']}]: {e['motivo']}")
    x = rep.get('a1_xrp')
    if x:
        L.append(f"## A1 XRP BAJA_POTENCIA: {x.get('estado')} {x.get('celda')}")
        for d, cb in x.get('cobertura_horaria_parciales', {}).items():
            L.append(f"- tape {d}: " + (f"{cb['n_faltan']} slots sin tape, {cb['veredicto']}" if cb.get('estado') == 'MEDIDA' else str(cb.get('motivo'))))
        for sk, e in x.get('escenarios', {}).items():
            if 'celda' in e:
                L.append(f"- {sk} dias={len(e['dias'])}: celda ev_inc {f(e['celda']['ev_inc'])} IC90 {e['celda']['ic90_dias']} | P0 {f(e['P0']['ev_inc'])} | dPnL {f(e['d_celda_vs_P0']['d_pnl'])} dias+ {e['d_celda_vs_P0']['dias_pos']}/{e['d_celda_vs_P0']['n_dias']}")
    for k, v in (rep.get('cartera') or {}).items():
        if isinstance(v, dict) and v.get('estado') == 'MEDIDA':
            L.append(f"## Cartera (aditiva, no cifra de cartera) {k}: pnl_dia {f(v['pnl_dia'])} dias {len(v['dias'])} IC90 {v['ic90_dias']}")
    for c, r in (rep.get('b1') or {}).items():
        if isinstance(r, dict) and 'celda_vs_P0' in r:
            for sk, d in r['celda_vs_P0'].items():
                if 'seleccion_eur' in d:
                    L.append(f"## B1 pareado {c.upper()} {sk}: celda-P0 dPnL {f(d['d_pnl_eur'])} = Sel {f(d['seleccion_eur'])} + VetoPre {f(d['veto_pre_armado_eur'])} + Mec {f(d['mecanismo_eur'])} (U {d['n_U']}); fraccion L2 usada {[(k, round(v['fraccion_usada'], 3)) for k, v in r['cobertura_L2'].items()]}")
    for c, v in rep.get('a3', {}).items():
        pr = v.get('principal_con_fee_por_fecha') or {}
        L.append(f"## A3 estabilidad DEV {c.upper()}: {v.get('estado')} " + (f"estadistico {pr['estadistico_real']:+.4f} p {pr['p']:.3f} (bonf {v['p_bonferroni_monedas']:.3f}) pliegues+ {pr['pliegues_positivos']}/{pr['n_pliegues']} estable={v['ranking_estable_en_DEV']}" if v.get('estado') == 'MEDIDA' else str(v.get('motivo'))))
    return '\n'.join(L) + '\n'


def resumen_txt(rep):
    L = [f"F7 L1a/L2/L3: {rep['estado']} (PROVISIONAL; A2 IN-SAMPLE)"]
    for c, r in rep.get('a2', {}).items():
        d = (r.get('descomposicion') or {}).get('EVAL_IN_SAMPLE') or {}
        L.append((f"{c.upper()} mec EVAL(in-sample): dPnL {d['d_pnl_eur']:+.2f} = Sel {d['seleccion_eur']:+.2f} + Veto {d['veto_pre_armado_eur']:+.2f} + Mec {d['mecanismo_eur']:+.2f} EUR") if 'seleccion_eur' in d else f"{c.upper()} mecanismo: {r.get('estado')}")
    for c, v in rep.get('a3', {}).items():
        L.append(f"{c.upper()} estabilidad ranking DEV: {v.get('estado')}" + (f" estable={v['ranking_estable_en_DEV']}" if v.get('estado') == 'MEDIDA' else ''))
    L.append('XRP: cifras BAJA_POTENCIA en l123.json/md')
    L.append(f"Detalle: {rep['salida']}/l123.md")
    return '\n'.join(L)


def corre(a):
    W = a.w.rstrip('/'); os.makedirs(a.out, exist_ok=True)
    t0 = time.strftime('%FT%TZ', time.gmtime())
    dias = list(V.DISENO) + list(V.EVAL)
    guarda_dias(dias)
    if a.celdas:
        celdas = {kv.split('=')[0]: kv.split('=')[1] for kv in a.celdas.split(',')}
    else:
        pf = W + '/C/finalistas_C.json'
        if not os.path.exists(pf):
            print(f'FALTA {pf}: C no ha terminado. Nada que hacer.', file=sys.stderr); return 3
        celdas = {c: v['celda'] for c, v in (json.load(open(pf)).get('finalistas') or {}).items() if v}
    partes = set(a.partes.split(','))
    ex = [d for d in a.excluir.split(',') if d]
    ds_dev, ds_ev = list(V.DISENO), list(V.EVAL)
    rep = dict(job='F7_L123', inicio_utc=t0, w=W, celdas=celdas, p0=a.p0, excluir=ex, partes=sorted(partes), a2={}, a3={}, errores={}, salida=os.path.abspath(a.out))
    cov = dict(esperadas=0, medidas=0, fallo=0)

    def paso(nombre, fn):
        cov['esperadas'] += 1
        try:
            fn(); cov['medidas'] += 1
        except Exception as e:                         # fail-loud: la parte queda FALLO con su causa y el resto sigue
            rep['errores'][nombre] = f'{type(e).__name__}: {e}'; cov['fallo'] += 1
        atomico(rep, f'{a.out}/l123.json')
    if 'a2' in partes:
        for c in a.monedas.split(','):
            if c not in celdas:
                rep['a2'][c] = dict(coin=c, estado='SIN_FINALISTA', motivo='C no elige finalista (no se rellena)'); continue
            def f2(c=c):
                try:
                    rep['a2'][c] = a2_moneda(c, celdas[c], a.p0, ds_dev, ds_ev, a.nperm, ex)
                except Exception as e:
                    rep['a2'][c] = dict(coin=c, estado='FALLO', causa=f'{type(e).__name__}: {e}'); raise
            paso(f'a2/{c}', f2)
    xrp_tabla = []
    if 'a1' in partes:
        if 'xrp' in celdas:
            def f1():
                try:
                    rep['a1_xrp'], t = a1_xrp(celdas['xrp'], a.p0, ds_dev, ds_ev, a.nperm, ex); xrp_tabla.append(t)
                except Exception as e:
                    rep['a1_xrp'] = dict(estado='FALLO', causa=f'{type(e).__name__}: {e}'); raise
            paso('a1/xrp', f1)
        else:
            rep['a1_xrp'] = dict(estado='SIN_FINALISTA', motivo='C no elige finalista para XRP: sin cifras que marcar (no se rellena)')
        if xrp_tabla or 'xrp' not in celdas:
            paso('a1/cartera', lambda: rep.__setitem__('cartera', cartera_con_sin_xrp({c: v for c, v in celdas.items() if c != 'xrp'} if not xrp_tabla else celdas, dias, ex, xrp_tabla[0] if xrp_tabla else None)))
    if 'a3' in partes:
        rep['a3_sellado'] = spec_a3(a.k, a.nperm)                      # estadistico, k, nulo y multiplicidad fijados ANTES de calcular
        atomico(rep, f'{a.out}/l123.json')
        cand = [n for n in sorted(set(FA.registra()) | set(universo_c8())) if re.search(a.a3_regex, n) and n != a.p0 and not n.endswith('_INF') and not n.startswith(('PL', 'PCF7', 'P0')) and '+' not in n]
        rep['a3_universo'] = dict(regex=a.a3_regex, n_celdas=len(cand), celdas=cand)
        sig = {n: sig_politica(n) for n in cand}
        for c in a.monedas.split(','):
            def f3(c=c):
                try:
                    rep['a3'][c] = a3_estabilidad(c, cand, ds_dev, a.k, a.nperm, sig)
                except Exception as e:
                    rep['a3'][c] = dict(coin=c, estado='FALLO', causa=f'{type(e).__name__}: {e}'); raise
            paso(f'a3/{c}', f3)
        rep['a3_multiplicidad_monedas'] = bonferroni(rep['a3'])
    if 'b1' in partes:
        def fb():
            try:
                rep['b1'] = b1_pareado(celdas, a.p0, a.nperm)
            except Exception as e:
                rep['b1'] = dict(estado='FALLO', causa=f'{type(e).__name__}: {e}'); raise
        paso('b1', fb)
    rep['cobertura'] = cov
    rep['estado'] = 'COMPLETE' if not rep['errores'] and all(r.get('estado') != 'PARTIAL' for r in rep['a2'].values()) else ('FAILED' if cov['medidas'] == 0 and cov['fallo'] else 'PARTIAL')
    rep['fin_utc'] = time.strftime('%FT%TZ', time.gmtime())
    rep['limites'] = ['PROVISIONAL', 'A2 DEV/EVAL IN-SAMPLE (decide elige con ellos): inferencia solo vs P0C8', 'cartera aditiva (cupo compartido no modelado)', 'A3 = estabilidad dentro de DEV con rejilla mirada en esos dias', 'concentracion de wallet NO MEDIDA', 'sin dias >= 29-N']
    man = dict(job_id='F7_L123', codigo_sha=IC.sha(os.path.abspath(__file__)), informe_sha=IC.sha(IC.__file__), f7_agrega_v2_sha=V.sha_fich(V.__file__),
               parametros=dict(p0=a.p0, k=a.k, nperm=a.nperm, semilla=SEED, excluir=ex, monedas=a.monedas, partes=sorted(partes), celdas=celdas, a3_regex=a.a3_regex, umbral_L2=UMBRAL_L2), fechas_previstas=dias, inicio_utc=t0, fin_utc=rep['fin_utc'], estado=rep['estado'],
               cobertura=cov, errores=rep['errores'], reproduccion=f'python3 -I -B {os.path.abspath(__file__)} --w {W} --out {os.path.abspath(a.out)} --p0 {a.p0} --k {a.k} --nperm {a.nperm} --partes {a.partes}' + (f' --celdas {a.celdas}' if a.celdas else ''))
    atomico(rep, f'{a.out}/l123.json'); atomico(man, f'{a.out}/run_manifest_l123.json')
    t = md(IC.limpia(rep)); open(f'{a.out}/l123.md.tmp', 'w').write(t); os.replace(f'{a.out}/l123.md.tmp', f'{a.out}/l123.md')
    open(f'{a.out}/l123_resumen.txt.tmp', 'w').write(resumen_txt(IC.limpia(rep))); os.replace(f'{a.out}/l123_resumen.txt.tmp', f'{a.out}/l123_resumen.txt')
    print(t)
    return 0 if rep['estado'] == 'COMPLETE' else 2


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--w', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--p0', default='P0C8')
    ap.add_argument('--celdas', default='')
    ap.add_argument('--excluir', default='2026-11-28')
    ap.add_argument('--monedas', default='eth,sol,xrp')
    ap.add_argument('--partes', default='a1,a2,a3', help='a1,a2,a3 (por defecto) y/o b1 (solo tras la re-sim B1 de 18/24-N)')
    ap.add_argument('--a3-regex', dest='a3_regex', default='_c8$', help='celdas de la rejilla para A3 (por defecto las A1c8)')
    ap.add_argument('--k', type=int, default=3)
    ap.add_argument('--nperm', type=int, default=2000)
    return corre(ap.parse_args(argv))


if __name__ == '__main__':
    sys.exit(main())
