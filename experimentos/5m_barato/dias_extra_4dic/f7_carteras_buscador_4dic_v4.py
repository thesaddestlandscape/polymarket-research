#!/usr/bin/env python3
"""f7_carteras_buscador_4dic.py (polymarket-quantum-alpha-miner, 4-Dic; spec DEFINITIVA chief + OK Javi) -- BUSCADOR AUTOMATICO Y GENERICO de carteras = REPARTO DEL TERRENO por moneda.
Corre SIN agente en cuanto existan FIN_C_AMPLIO y estado/P2_COMPLETE (modo definitivo) o, con --parcial, con lo que haya (TODO marcado NO DEFINITIVO).

Uso:  python3 -I -B f7_carteras_buscador_4dic.py --monedas ETH,SOL,XRP --salida DIR [--parcial | --solo-f7] [--piezas SPEC.json] [--casillas SPEC.json] [--top 100] [--nb 100] [--sin-puerta]
      python3 del SISTEMA (los pickles de unidades exigen pyarrow, que el .venv no trae). RAM <= 3 GB (RLIMIT_AS propio), nice 19 + ionice -c3, NO anida cron_pesado.
Salida en DIR: CARTERAS_<MONEDA>.json/.md (tabla top-100 con columnas de motivos GENERADAS), CARTERAS_RESUMEN.md, CARTERAS_TOPN_SIM.json, SPEC_*_usada.json y, al final, CARTERAS_DONE
(sha de cada salida). Idempotente (caches por pieza-dia en DIR/terreno, DIR/cache, DIR/units). rc: 0 ok | 3 fallo cerrado (sellos distintos, piezas incompletas en modo definitivo,
identidad o prueba de terreno rotas; escribe CARTERAS_FALLO.json) | 4 puerta de recursos | 75 franja 06:00-09:30Z (reintentar despues; no gasta intento).

MODELO (generico, entradas declarativas):
  PIEZAS (--piezas; por defecto F7 tanda2 118 celdas + C AMPLIO S1 + P2 del MISMO sello): lista de {id, origen, fuente (pkl de unidades con {dia}: formato bk_frec_markout.unidades
    (U, meta, R)), dias, clase, familia, grupo_cupo, aditiva, w, banda, ...}. Toda pieza se descompone en TERRENO: por moneda x dia x ventana 5m x FASE de la ventana
    (Tf = s antes del fin: T-300..-180, -180..-150, -150..-120, -120..-60) x ASENTAR {0,1}: P (pnl bk_fee por mercado/fecha), A = q*(mkb1+tick), C = q*L, COSTE, rellenos, lados rellenados.
    Recompone EXACTAMENTE las 8 variantes de la tabla F7 (prueba_terreno, fallo cerrado si no).
  CASILLAS (--casillas; por defecto CASILLAS_DEFAULT): rejillas = franjas horarias (hora UTC del inicio de la ventana) x fase ('todas' con T_STOP como variante, o 'base') x estado
    observable en el instante sin look-ahead (rv60 causal por ventana con umbrales de poblacion sin EV); cada rejilla declara sus universos (clases, origenes, ASENTAR, T_STOP,
    mismo_grupo = claves fijas en toda la moneda (conmutador de hoy: W, banda, T_STOP), fase_prefijo = corte de fase por franja, as_casilla_min opcional).
  CARTERA: en cada casilla opera UNA opcion no aditiva (comparten cupo 8 vivas / 1 por slug e hilo) o NINGUNA; las piezas aditivas que no restan cupo se apilan.
  BUSQUEDA: MILP exacto (HiGHS, gap 0): max PnL total (solo para ORDENAR) con EV > 0 en CADA regimen de fee y AS absoluta del TOTAL >= 0; k mejores por cortes no-good (hasta --top
    carteras economicamente distintas; si se agotan antes, el numero es el REAL); frontera EV/AS por barrido de tau y no dominadas; LOO del PROCEDIMIENTO (re-optimizar sin el dia y medirlo)
    y LOO de cada cartera; multiplicidad: max-statistic EXACTO del universo (sign-flip dia-hora de P - P0C8 y re-optimizacion en cada permutacion) + BH q=0,10; desglose por regimen
    A = fee 0,07 (16,17-N) y B = fee 0,01 (25-N), nunca sumados como cifra comparable; EV/lado con U* fijo (union de lados armados de TODAS las piezas) y EV/EUR = sum pnl / sum coste.
  E1/E2 (EVAL 26-28-N de C AMPLIO): solo se comprueba su sello; sus desenlaces NO se leen (prerregistro C_AMPLIO_DISENO §5). P2: ademas calibra el error del PEGADO (exacta vs pegado).
«DEV in-sample, solo suelo lo, pegado por ventana: ordenar, no EUR». Nada se declara rentable: la cola es para sim EXACTA CONJUNTA de las 3 monedas (comparten cupo e hilo).
"""
import argparse
import re
import glob
import hashlib
import itertools
import json

import os
import resource
import sys
import time

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI); sys.path.insert(1, AQUI.rsplit('/', 1)[0] + '/f7_combinacion_2dic')   # v3 vive en dias_extra_4dic; los modulos hermanos siguen en f7_combinacion_2dic
import combos_exhaustivos_4dic as CE  # noqa: E402
# PARTIAL: ASIGNADO (no unido al fijo {xrp:16,26,27} de combos_exhaustivos_4dic) y de UNA sola fuente, partial_de_cobertura_4dic.py. BUSC_PARTIAL (lo pasan los lanzadores, que ya la llamaron) o, si la variable no existe, se calcula aqui sobre los DEV; rc!=0 -> aborta (fail-closed). Los dias EVAL no entran en DEV.
_bp = os.environ.get('BUSC_PARTIAL')
if _bp is None:
    import subprocess
    _r = subprocess.run([sys.executable, '-I', AQUI + '/partial_de_cobertura_4dic.py'] + [x for x in os.environ.get('BUSC_DEV', '2026-11-16,2026-11-17,2026-11-25').split(',') if x], capture_output=True, text=True)
    if _r.returncode: raise SystemExit(f'BUSC_PARTIAL ausente y partial_de_cobertura_4dic.py rc={_r.returncode} (fail-closed): {_r.stderr.strip()[:300]}')
    _bp = _r.stdout.strip()
CE.PARTIAL = {tuple(x.split(':')) for x in _bp.split(',') if x}

Z, P = CE.Z, CE.P
F4M = Z.rsplit('/f7', 1)[0] + '/motor'
EST = P + '/estado'
# v4 (4-Dic, engineer): rutas configurables para leer ademas f4_dias_extra (vista mixta armada por arma_vista_mixta_4dic.py). Sin variables = rutas selladas = v3.
F4M = os.environ.get('BUSC_F4M', F4M); EST = os.environ.get('BUSC_EST', EST); ZU = os.environ.get('BUSC_UNITS', Z + '/units')
if os.environ.get('BUSC_CE_OUT'): CE.OUT = os.environ['BUSC_CE_OUT']          # tablas/etiquetas/manifest de CE (p.ej. salida de am_zonas_estables 'tabla')
CE.UNITS = ZU
# v3 (4-Dic, engineer dias extra): DEV ampliable por entorno (BUSC_DEV=d1,d2,...; defecto = los 3 dias sellados) y regimen de fee DERIVADO de la fecha (bk_fee: 0,07 hasta 2026-11-21 06:42Z; ETH/SOL/XRP 5m 0,01 despues).
# 21-N es dia MIXTO (cambio a las 06:42Z): no tiene regimen unico y se rechaza (hay que partirlo por mercado). Los regimenes A y B NUNCA se suman.
FECHA_CAMBIO_FEE = '2026-11-21'
DEV = tuple(x for x in os.environ.get('BUSC_DEV', '2026-11-16,2026-11-17,2026-11-25').split(',') if x)
_dev_mal = [d for d in DEV if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', d) or d >= '2026-11-26' or d == '2026-11-21']   # ronda 8: EVAL/ciegos (26-28-N y >=29-N) y el dia MIXTO 21-N NUNCA entran en DEV (falla al importar)
if _dev_mal or len(set(DEV)) != len(DEV):
    raise SystemExit(f'BUSC_DEV invalido (EVAL/>=26-N/21-N/formato/duplicados): {_dev_mal or DEV}')


class _Reg(dict):
    def __missing__(self, d):
        if d == FECHA_CAMBIO_FEE: raise KeyError(f'{d}: dia mixto de fee (cambio 06:42Z), sin regimen unico')
        if not (isinstance(d, str) and len(d) == 10): raise KeyError(d)
        r = 'A' if d < FECHA_CAMBIO_FEE else 'B'; self[d] = r; return r


REG = _Reg({d: ('A' if d < FECHA_CAMBIO_FEE else 'B') for d in DEV if d != FECHA_CAMBIO_FEE})
EVAL = ('2026-11-26', '2026-11-27', '2026-11-28')
METS = ('P', 'A', 'C', 'COSTE', 'R')
TAUS = (-0.03, -0.02, -0.01, -0.005, 0.0, 0.005, 0.01, 0.02)
PARAMS_VEC = ('k_sem', 'calma', 'g', 'hold', 'f')
MAXT_MAX_TRIPLETAS = 6_000_000
SEM = 20261204
VERSION = 'f7_carteras_buscador_4dic v4 (reparto del terreno, MILP; DEV por entorno, regimen de fee por fecha)'


def utc():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def jdump(p, obj):
    tmp = p + '.tmp'
    with open(tmp, 'w') as f:
        json.dump(obj, f, indent=1, default=lambda x: (None if (isinstance(x, float) and x != x) else (float(x) if isinstance(x, np.floating) else (int(x) if isinstance(x, np.integer) else (x.tolist() if isinstance(x, np.ndarray) else str(x))))))
    os.replace(tmp, p)


def log(*a):
    print(utc(), *a, flush=True)


class Falla(RuntimeError):
    pass


# ------------------------------------------------------------------ sellos y piezas
def dir_motor(nom):
    s = sorted(glob.glob(f'{F4M}/{nom}/*_inf'))
    return s[0] + '/' if len(s) == 1 else None


def huella(nom, d):
    d0 = dir_motor(nom)
    if d0 is None or not os.path.exists(d0 + f'frec_{d}.json'):
        return None
    j = json.load(open(d0 + f'frec_{d}.json'))
    ms = str(j.get('muestras_sha', ''))
    base, _, anc = ms.partition('|')
    return dict(sha_modulo=j.get('sha_modulo'), sha_fuente=j.get('sha_fuente'), muestras=base, anclas=(anc or None))


def ficheros_pieza(nom, d):
    d0 = dir_motor(nom)
    if d0 is None:
        return None
    fs = glob.glob(d0 + f'ordenes_*_base_{d}.pkl') + [d0 + f'status_motor_{d}.pkl', d0 + f'hook_eventos_{d}.pkl', d0 + f'frec_{d}.json']
    if len(fs) != 4 or not all(os.path.exists(f) for f in fs):
        return None
    return fs


def cola(blo, dias=None):
    p = f'{EST}/cola_{blo}.txt'
    if not os.path.exists(p):
        return None
    cel = {}
    for ln in open(p):
        t = ln.split()
        if len(t) >= 2 and t[1] in (dias or DEV):
            cel.setdefault(t[0], set()).add(t[1])
    return {k: sorted(v) for k, v in cel.items()}


def estado_bloques():
    """estado de C AMPLIO/P2 (marcas de fin) y de E1/E2 (solo estado; sus desenlaces EVAL no se leen)."""
    p2fin = None
    if os.path.exists(P + '/P2_FIN_4dic'):
        try:
            p2fin = json.load(open(P + '/P2_FIN_4dic'))
        except Exception:
            p2fin = 'ilegible'
    can = None
    if os.path.exists(EST + '/canario_p2.json'):
        try:
            can = json.load(open(EST + '/canario_p2.json')).get('ok')
        except Exception:
            can = 'ilegible'
    ev = {}
    for b in ('E1', 'E2'):
        c = f'{EST}/cola_{b}.txt'
        ev[b] = ('sin_cola' if not os.path.exists(c) else f'{sum(1 for _ in open(c))} lineas (desenlaces NO leidos: ciego por C_AMPLIO_DISENO §5)')
    return dict(FIN_C_AMPLIO=os.path.exists(P + '/FIN_C_AMPLIO'), FIN_C_AMPLIO_txt=(open(P + '/FIN_C_AMPLIO').read().strip()[:300] if os.path.exists(P + '/FIN_C_AMPLIO') else None),
                P2_COMPLETE=os.path.exists(EST + '/P2_COMPLETE'), P2_FIN=p2fin, canario_p2_ok=can, E1_E2=ev)


def dias_moneda(c):
    return [d for d in DEV if (c, d) not in CE.PARTIAL]


def registra_piezas(args, monedas):
    """-> (ref_huella, piezas_ext [(bloque, nombre, dias)], censura [..], est). Falla cerrado en modo definitivo."""
    est = estado_bloques()
    man = json.load(open(CE.OUT + '/manifest_tabla.json'))
    f7 = man['celdas']
    hs = {}
    for nom in f7:
        for d in DEV:
            h = huella(nom, d)
            if h is None:
                raise Falla(f'F7 {nom} {d}: sin frec/huella')
            hs.setdefault((h['sha_modulo'], h['sha_fuente'], h['muestras']), []).append((nom, d, h['anclas']))
    if len(hs) != 1:
        raise Falla(f'F7 con {len(hs)} huellas distintas: {list(hs)[:3]}')
    (ref_mod, ref_fu, ref_mu), lst = next(iter(hs.items()))
    anclas = {a for (_, _, a) in lst if a}
    if len(anclas) > 1:
        raise Falla(f'F7 con anclas distintas {anclas}')
    ref = dict(sha_modulo=ref_mod, sha_fuente=ref_fu, muestras=ref_mu, anclas=(next(iter(anclas)) if anclas else None), n_f7=len(f7),
               sin_anclas_en_frec=sorted({n for (n, _, a) in lst if not a}))
    piezas, censura = [], []
    if args.solo_f7:
        return ref, piezas, censura, est
    definitivo = not args.parcial
    if definitivo:
        falta = [k for k, v in (('FIN_C_AMPLIO', est['FIN_C_AMPLIO']), ('P2_COMPLETE', est['P2_COMPLETE'])) if not v]
        if falta:
            raise Falla(f'modo definitivo sin {falta} (usar --parcial para un ensayo NO definitivo)')
    def verif(cmd):
        import subprocess
        r = subprocess.run([sys.executable, '-I', '-B'] + cmd, cwd=AQUI, capture_output=True, text=True, timeout=600)
        return r.returncode == 0, (r.stdout + r.stderr).strip()[-200:]
    g1 = json.load(open(EST + '/canario.json')).get('ok') if os.path.exists(EST + '/canario.json') else None
    p2_ok, p2_mot, p2_fu = None, None, set()
    for blo in ('S1', 'P2'):
        cl = cola(blo)
        if cl is None:
            if definitivo:
                raise Falla(f'{blo}: sin cola en {EST}')
            censura.append(dict(bloque=blo, motivo='sin cola todavia'))
            continue
        if blo == 'S1' and g1 is not True:
            raise Falla('S1 sin canario G-1 ok (estado/canario.json)')
        if blo == 'P2':
            ok1, m1 = verif(['f7_pw_sello.py', 'verifica'])
            ok2, m2 = verif(['f7_camplio_p2.py', 'verifica'])
            p2_ok = bool(est['canario_p2_ok'] is True and ok1 and ok2)
            p2_mot = dict(canario_p2=est['canario_p2_ok'], sello_pw=m1, sello_p2=m2)
            if not p2_ok:
                if definitivo:
                    raise Falla(f'P2 sin canario/sellos ok: {p2_mot}')
                censura.append(dict(bloque='P2', motivo=f'excluido: {p2_mot}'))
                continue
        hh = hechas(blo)
        for nom, ds in sorted(cl.items()):
            okd, mal = [], []
            for d in ds:
                fs = ficheros_pieza(nom, d)
                h = huella(nom, d) if fs else None
                if (nom, d) not in hh or h is None:
                    mal.append((d, 'no HECHA en estado/%s/hechas.txt o sin ficheros' % blo))
                    continue
                if blo == 'S1' and not os.path.exists(dir_motor(nom) + f'f7_modulos_{d}.json'):
                    mal.append((d, 'sin f7_modulos (no HECHO segun G-1 v3)'))
                    continue
                igual_base = h['sha_modulo'] == ref_mod and h['muestras'] == ref_mu and (h['anclas'] == ref['anclas'] or not ref['anclas'])
                fu_ok = h['sha_fuente'] == ref_fu if blo == 'S1' else True
                if not (igual_base and fu_ok):
                    raise Falla(f'SELLO distinto {blo} {nom} {d}: {h} vs ref {ref}')
                if blo == 'P2':
                    p2_fu.add(h['sha_fuente'])
                okd.append(d)
            if mal:
                if definitivo:
                    raise Falla(f'{blo} {nom}: pieza incompleta {mal}')
                censura.append(dict(bloque=blo, celda=nom, faltan=mal, hechos=okd))
            if okd:
                piezas.append((blo, nom, okd))
    if len(p2_fu) > 1:
        raise Falla(f'P2 con {len(p2_fu)} fuentes de runner distintas: {p2_fu}')
    ref['p2'] = dict(ok=p2_ok, motivo=p2_mot, sha_fuente_runner_pw=(next(iter(p2_fu)) if p2_fu else None))
    # E1/E2 (EVAL 26-28-N): SOLO claves de sello de frec_<dia>.json de las lineas HECHAS; sus desenlaces NO se leen (prerregistro C_AMPLIO_DISENO §5).
    for blo in ('E1', 'E2'):
        cl = cola(blo, dias=EVAL)
        if cl is None:
            if definitivo:
                censura.append(dict(bloque=blo, motivo='sin cola (no se exige: E1/E2 no entran en la busqueda DEV)'))
            continue
        hh = hechas(blo)
        for nom, ds in cl.items():
            for d in ds:
                if (nom, d) in hh:
                    h = huella(nom, d)
                    if h is None or not (h['sha_modulo'] == ref_mod and h['sha_fuente'] == ref_fu and h['muestras'] == ref_mu):
                        raise Falla(f'SELLO distinto {blo} {nom} {d}')
    return ref, piezas, censura, est


def hechas(blo):
    p = f'{EST}/{blo}/hechas.txt'
    out = set()
    if os.path.exists(p):
        for ln in open(p):
            t = ln.split()
            if len(t) >= 2:
                out.add((t[0], t[1]))
    return out


# ------------------------------------------------------------------ ingesta (bk_frec_markout.unidades + CE.por_ventana) con cache idempotente
def _mk():
    sys.path[:0] = [CE.BKE]
    import bk_frec_markout as MK
    return MK


def _fp_src(nom, d):
    fs = ficheros_pieza(nom, d)
    return '|'.join(f'{os.path.basename(f)}:{os.stat(f).st_size}:{int(os.stat(f).st_mtime)}' for f in fs)


def ingesta(piezas, salida):
    """-> {(nom, d): path npz por ventana}. Una carga de sa_ms2 por dia (union de tokens). Cache: DIR/cache/<nom>_<d>.npz con huella de fuentes."""
    import pandas as pd
    MK = _mk()
    os.makedirs(salida + '/cache', exist_ok=True)
    os.makedirs(salida + '/units', exist_ok=True)
    out, pend = {}, {}
    for (blo, nom, ds) in piezas:
        for d in ds:
            pc = f'{salida}/cache/{nom}_{d}.npz'
            fp = _fp_src(nom, d)
            if os.path.exists(pc):
                try:
                    z = np.load(pc, allow_pickle=False)
                    if str(z['fp_src']) == fp:
                        out[(nom, d)] = pc
                        continue
                except Exception:
                    pass
            pend.setdefault(d, []).append(nom)
    orig = MK.carga_top
    for d, noms in sorted(pend.items()):
        ks = set()
        for nom in noms:
            R, _ = MK.lee_celda(dir_motor(nom), d)
            F = R[R.q > 1e-3]
            ks |= set(F.k.astype(int))
        log(f'ingesta {d}: {len(noms)} piezas, {len(ks)} tokens -> sa_ms2 una vez')
        top = orig(d, ks)
        MK.carga_top = lambda dia, kk, _t=top, _d=d: ({k: _t[k] for k in kk if k in _t} if dia == _d else orig(dia, kk))
        try:
            for nom in noms:
                U, meta, R = MK.unidades(dir_motor(nom), d)
                pu = f'{salida}/units/{nom}_{d}.pkl'
                pd.to_pickle((U, meta, R), pu + '.tmp')
                os.replace(pu + '.tmp', pu)
                CE.UNITS = salida + '/units'
                r, fuera, _ = CE.por_ventana(nom, d)
                kw = dict(fp_src=np.array(_fp_src(nom, d)), fuera=np.array(fuera))
                for c, o in r.items():
                    for k in ('P', 'A', 'C', 'R', 'COSTE'):
                        kw[f'{c}__{k}'] = o[k]
                    kw[f'{c}__NL'] = o['NL']
                    kw[f'{c}__lados'] = o['lados']
                    kw[f'{c}__sin_tf'] = np.array(o['sin_tf'])
                pc = f'{salida}/cache/{nom}_{d}.npz'
                np.savez_compressed(pc + '.tmp.npz', **kw)
                os.replace(pc + '.tmp.npz', pc)
                out[(nom, d)] = pc
        finally:
            MK.carga_top = orig
            del top
    return out


def prueba_identidad(salida, celda='W1_K6R_on_G250h250_W0_c8', d='2026-11-25'):
    """unidades nuevas == cache del agregador (f4/f7/units) y por_ventana == tabla F7 en una celda-dia F7. Si no, NADA de piezas nuevas (fallo cerrado)."""
    import pandas as pd
    MK = _mk()
    U, meta, R = MK.unidades(dir_motor(celda), d)
    U0, meta0, R0 = pd.read_pickle(f'{ZU}/{celda}_{d}.pkl')
    pd.testing.assert_frame_equal(U.reset_index(drop=True), U0.reset_index(drop=True), check_exact=True)
    pd.testing.assert_frame_equal(R.reset_index(drop=True), R0.reset_index(drop=True), check_exact=True)
    os.makedirs(salida + '/units_identidad', exist_ok=True)
    pd.to_pickle((U, meta, R), f'{salida}/units_identidad/{celda}_{d}.pkl')
    uni0 = CE.UNITS
    CE.UNITS = salida + '/units_identidad'
    try:
        r, _, _ = CE.por_ventana(celda, d)
    finally:
        CE.UNITS = uni0
    for c in r:
        T = np.load(f'{CE.OUT}/tabla_{c}.npz', allow_pickle=False)
        cel = [str(x) for x in T['celdas']]
        dias = [str(x) for x in T['dias']]
        if d not in dias:
            continue
        i, j = cel.index(celda), dias.index(d)
        for k in ('P', 'A', 'C', 'R', 'COSTE'):
            if not np.array_equal(T[k][i, :, j], r[c][k]):
                raise Falla(f'identidad por_ventana rota {celda} {d} {c} {k}')
    return dict(celda=celda, dia=d, unidades=int(len(U)), ordenes=int(len(R)), resultado='IDENTICA (unidades, ordenes y 8 variantes x 288 ventanas x P/A/C/R/COSTE)')


# ------------------------------------------------------------------ datos por moneda (F7 + piezas)
def mask_h(a, b):
    h = np.arange(24)
    return (h >= a) & (h < b)


def bh(pv, q=0.10):
    o = sorted(range(len(pv)), key=lambda i: pv[i])
    m = len(pv)
    adj = [1.0] * m
    prev = 1.0
    for r in range(m, 0, -1):
        i = o[r - 1]
        prev = min(prev, pv[i] * m / r)
        adj[i] = prev
    return adj


def celda_cfg(x):
    """config PW por moneda (estado/p2_cfg/*_X|F.json) -> nombre de celda F7."""
    v, pc, rw = x['variante'], x['pcp'], x['rearme']
    g = ('G250' + (f"h{int(pc['hold_ms'])}" if int(pc.get('hold_ms') or 0) else '')) if pc.get('g250') else 'sinG'
    w = {'w0': 'W0', 'congelado': 'W25'}.get(rw.get('w'), '?')
    base = f"W1_{v['k_sem']}_{v['calma']}_{g}_{w}_c8"
    return base if (v['f'] == 'ninguno' and v['banda'] == 'vigente') else f"B_{base}_{v['f']}_{v['banda']}_dup0"


def calibra_p2(c, ext):
    """P2 EXACTA (PW: X en [13,21) UTC por inicio de ventana, F fuera; f7_camplio_p2.labels_dia) frente al PEGADO por ventana de las MISMAS 2 celdas F7 (T60, sin ASENTAR).
    Mide el error del PEGADO con el que se cuentan las carteras (interaccion de cupo/hilo/estado en la frontera). Ranuras con X == F en la moneda = control de identidad."""
    T = np.load(f'{CE.OUT}/tabla_{c}.npz', allow_pickle=False)
    cel = [str(x) for x in T['celdas']]
    dias = [str(x) for x in T['dias']]
    v0 = [tuple(int(y) for y in v) for v in T['variantes']].index((60, 0))
    hz = np.repeat(mask_h(13, 21), 12)
    out = []
    for (blo, n, ds), paths in ext:
        if blo != 'P2':
            continue
        try:
            X = celda_cfg(json.load(open(f'{EST}/p2_cfg/{n}_X.json'))['por_moneda'][c])
            F = celda_cfg(json.load(open(f'{EST}/p2_cfg/{n}_F.json'))['por_moneda'][c])
        except Exception as e:
            out.append(dict(ranura=n, error=f'{type(e).__name__}: {e}'))
            continue
        fila = dict(ranura=n, X_us=X, F_resto=F, identidad=(X == F), dias={})
        if X not in cel or F not in cel:
            fila['nota'] = 'celda fuera de la tabla F7: sin PEGADO comparable'
            out.append(fila)
            continue
        for d in ds:
            if d not in dias:
                continue
            j = dias.index(d)
            z = np.load(paths[d], allow_pickle=False)
            if f'{c}__P' not in z.files:
                continue
            ex = {k: float(z[f'{c}__{k}'][v0].sum()) for k in ('P', 'A', 'C', 'R', 'COSTE')}
            pg = {k: float(np.where(hz, T[k][cel.index(X), v0, j], T[k][cel.index(F), v0, j]).sum()) for k in ('P', 'A', 'C', 'R', 'COSTE')}
            fila['dias'][d] = dict(regimen=REG[d], pnl_exacta=ex['P'], pnl_pegado=pg['P'], err_pnl=ex['P'] - pg['P'], rell_exacta=ex['R'], rell_pegado=pg['R'],
                                   as_exacta=(ex['A'] / ex['C'] if ex['C'] > 0 else None), as_pegado=(pg['A'] / pg['C'] if pg['C'] > 0 else None))
        out.append(fila)
    errs = [x['err_pnl'] for f in out if not f.get('identidad') for x in f.get('dias', {}).values()]
    ide = [x['err_pnl'] for f in out if f.get('identidad') for x in f.get('dias', {}).values()]
    dAS = [x['as_exacta'] - x['as_pegado'] for f in out if not f.get('identidad') for x in f.get('dias', {}).values() if x['as_exacta'] is not None and x['as_pegado'] is not None]
    res = dict(n_pares_dia=len(errs), err_pnl_medio=(float(np.mean(errs)) if errs else None), err_pnl_sd=(float(np.std(errs, ddof=1)) if len(errs) > 1 else None),
               err_pnl_abs_max=(float(np.max(np.abs(errs))) if errs else None), err_as_medio=(float(np.mean(dAS)) if dAS else None),
               identidad_n=len(ide), identidad_err_abs_max=(float(np.max(np.abs(ide))) if ide else None), filas=out)
    return res


def f2(x, s='%+.4f'):
    return '—' if x is None else (s % x)


def rg(m, r, k, s='%+.4f'):
    return f2((m.get(r) or {}).get(k), s)


# ================================================================== MOTOR GENERICO: CARTERA = REPARTO DEL TERRENO (spec chief 4-Dic, OK Javi)
FASES_BASE = (300, 180, 150, 120, 60)       # Tf = s antes del fin del mercado; fase k = (FASES[k+1], FASES[k]] (k=0 la mas temprana); Tf > 300 -> fase 0; Tf <= 60 -> ultima
EPS_EV = 0.01                                # EV > 0 por regimen = PnL del regimen >= 0,01 EUR
TIME_LIMIT = 60.0
ETIQUETA = 'DEV in-sample, solo suelo lo, pegado por ventana: ordenar, no EUR'
_FR_US = {'US': [[13, 21]], 'resto': [[21, 24], [0, 13]]}
CASILLAS_DEFAULT = dict(
    tipo='casillas_5m_barato', fases_base=list(FASES_BASE),
    rejillas=[
        dict(id='US2_TODAS', franjas=_FR_US, fase='todas', estado=None, universos=[
            dict(id='HOY', clases=['DESPLEGABLE'], asentar=[0], tstop=[60, 120, 150, 180], origenes=['F7'], mismo_grupo=['w', 'banda', 't_stop'],
                 nota='desplegable: conmutador por franja (rama f7-cartera-exacta-4dic) + T_STOP por moneda (f7_tstop)'),
            dict(id='LIBRE', clases=['DESPLEGABLE', 'P0C8'], asentar=[0], tstop=[60, 120, 150, 180], origenes=['F7'], nota='W/banda/T_STOP distintos por franja: requiere codigo'),
            dict(id='AMPLIO', clases='*', asentar=[0, 1], tstop=[60, 120, 150, 180], origenes='*', nota='+ASENTAR (cota), DUP, PA/G3, C AMPLIO, P2: no desplegable hoy')]),
        dict(id='US2_FASE4', franjas=_FR_US, fase='base', estado=None, universos=[
            dict(id='CORTE', clases=['DESPLEGABLE', 'P0C8'], asentar=[0], origenes=['F7'], fase_prefijo=True, nota='1 pieza por franja con corte de fase propio (T_STOP por franja): requiere codigo'),
            dict(id='LIBRE', clases=['DESPLEGABLE', 'P0C8'], asentar=[0], origenes=['F7'], nota='piezas distintas por fase de la ventana: requiere codigo (traspaso de lado entre fases)'),
            dict(id='AMPLIO', clases='*', asentar=[0, 1], origenes='*', nota='no desplegable hoy')]),
        dict(id='US2_FASE4_RV2', franjas=_FR_US, fase='base', estado=dict(etiqueta='rv60_pool', cortes=['P50']), universos=[
            dict(id='CORTE', clases=['DESPLEGABLE', 'P0C8'], asentar=[0], origenes=['F7'], fase_prefijo=True, nota='requiere codigo (estado rv60 causal + corte por franja)'),
            dict(id='LIBRE', clases=['DESPLEGABLE', 'P0C8'], asentar=[0], origenes=['F7'], nota='requiere codigo'),
            dict(id='AMPLIO', clases='*', asentar=[0, 1], origenes='*', nota='no desplegable hoy')]),
        dict(id='H6_FASE4', franjas={f'{h:02d}-{h + 4:02d}': [[h, h + 4]] for h in range(0, 24, 4)}, fase='base', estado=None, universos=[
            dict(id='LIBRE', clases=['DESPLEGABLE', 'P0C8'], asentar=[0], origenes=['F7'], nota='requiere codigo'),
            dict(id='AMPLIO', clases='*', asentar=[0, 1], origenes='*', nota='no desplegable hoy')])])


def atributos(n):
    f = CE.familia(n)
    if f is None:
        return dict(clase='P2_PW', familia='P2:' + n.split('_')[0], grupo_cupo='B', aditiva=False, w='?', banda='?', hold=0)
    return dict(clase=f['clase'], familia=f"{f['k_sem']}_{f['calma']}_{f['gatillo']}_{f['w']}_{f['f']}_{f['banda']}_dup{f['dup']}", grupo_cupo='B', aditiva=False,
                w=f['w'], banda=f['banda'], hold=f['hold'])


def spec_piezas_auto(salida, ext_piezas):
    man = json.load(open(CE.OUT + '/manifest_tabla.json'))
    ps = [dict(id=n, origen='F7', fuente=f'{ZU}/{n}_{{dia}}.pkl', dias=list(DEV), **atributos(n)) for n in man['celdas']]
    ps += [dict(id=n, origen=b, fuente=f'{salida}/units/{n}_{{dia}}.pkl', dias=list(ds), **atributos(n)) for (b, n, ds) in ext_piezas]
    return dict(tipo='piezas_5m_barato', marco='5m', dias=list(DEV), regimen=REG, parcial=sorted(map(list, CE.PARTIAL)), referencia='P0C8', piezas=ps)


def dt_prev(Uc, Rc):
    if not len(Rc):
        return np.full(len(Uc), np.nan)
    Rs = Rc[['mid', 'lado', 'n_ord', 't_dec']].copy()
    Rs['mid'] = Rs.mid.astype(str)
    Rs = Rs.sort_values(['mid', 'lado', 't_dec'], kind='stable')
    Rs['dt_prev'] = Rs.groupby(['mid', 'lado'], sort=False).t_dec.diff() / 1000.0
    Rs = Rs.drop_duplicates(['mid', 'lado', 'n_ord'])
    m = Uc.assign(mid_s=Uc.mid.astype(str))[['mid_s', 'lado', 'n_ord']].merge(Rs.rename(columns={'mid': 'mid_s'}), on=['mid_s', 'lado', 'n_ord'], how='left')
    return m.dt_prev.values


def terreno_pieza(p, d, fases, cdir, marco='5m'):
    """unidades (formato bk_frec_markout.unidades: U, meta, R) -> por moneda: P/A/C/R/COSTE (asentar 0|1, fase 0..nF-1 + ranura nF = sin tf, 288 ventanas),
    lados rellenados (idem x 2 lados) y lados armados (288 x 2, para U*). Mismas definiciones que combos_exhaustivos_4dic.por_ventana (verificado en prueba_terreno). Cache idempotente."""
    pkl = p['fuente'].format(dia=d)
    st = os.stat(pkl)
    fp = f"{st.st_size}:{int(st.st_mtime)}:{','.join(map(str, fases))}:{marco}"
    pc = f"{cdir}/{p['id']}_{d}.npz"
    if os.path.exists(pc):
        try:
            z = np.load(pc, allow_pickle=False)
            if str(z['fp']) == fp:
                return z
        except Exception:
            pass
    import pandas as pd
    U, meta, R = pd.read_pickle(pkl)
    t0, nF = CE.t0_dia(d), len(fases) - 1
    inner = np.array(fases[1:-1], float)
    kw = dict(fp=np.array(fp))
    for c in CE.MON:
        if (c, d) in CE.PARTIAL:
            continue
        arr = {k: np.zeros((2, nF + 1, 288)) for k in ('P', 'A', 'C', 'R', 'COSTE')}
        rell = np.zeros((2, nF + 1, 288, 2), bool)
        Uc = U[U.coin == c] if len(U) else U
        Rc = R[R.coin.astype(str).str.lower() == c] if len(R) else R
        if len(Uc):
            w = ((Uc.fin.values.astype(np.int64) - 300 - t0) // 300).astype(int)
            ok = (w >= 0) & (w < 288)
            Uc, w = Uc[ok].copy(), w[ok]
            dtp = dt_prev(Uc, Rc)
            Tf = Uc.fin.values.astype(float) - Uc.tf.values.astype(float) / 1000.0
            k = np.where(np.isnan(Tf), nF, (inner[None, :] >= np.nan_to_num(Tf, nan=0.0)[:, None]).sum(1))
            g = Uc.gana.notna().values
            pr = np.zeros(len(Uc))
            if g.any():
                pr[g] = CE.BKFEE.pnl_unidad(Uc[g], 'principal', marco, 'tf').values
            mk = Uc.mkb1.notna().values if 'mkb1' in Uc else np.zeros(len(Uc), bool)
            amk = np.where(mk, Uc.q.values * (np.nan_to_num(Uc.mkb1.values.astype(float)) + CE.tick(Uc.L.values)), 0.0)
            cmk = np.where(mk, Uc.q.values * Uc.L.values, 0.0)
            cos = np.where(g, Uc.q.values * Uc.L.values, 0.0)
            ly = np.array([1 if str(la).upper() in ('YES', 'UP') else 0 for la in Uc.lado], int)
            for a in (0, 1):
                kp = np.ones(len(Uc), bool) if a == 0 else ~(dtp < CE.ASENTAR_S)
                for key, val in (('P', pr), ('A', amk), ('C', cmk), ('COSTE', cos), ('R', np.ones(len(Uc)))):
                    np.add.at(arr[key][a], (k[kp], w[kp]), val[kp])
                rell[a, k[kp], w[kp], ly[kp]] = True
        lados = np.zeros((288, 2), bool)
        if len(Rc):
            g1 = Rc.groupby(['mid', 'lado'], sort=False).fin.first()
            wl = ((g1.values.astype(np.int64) - 300 - t0) // 300).astype(int)
            okl = (wl >= 0) & (wl < 288)
            lyl = np.array([1 if str(la).upper() in ('YES', 'UP') else 0 for (_, la) in g1.index], int)
            lados[wl[okl], lyl[okl]] = True
        for key in arr:
            kw[f'{c}__{key}'] = arr[key]
        kw[f'{c}__rell'] = rell
        kw[f'{c}__lados'] = lados
    np.savez_compressed(pc + '.tmp.npz', **kw)
    os.replace(pc + '.tmp.npz', pc)
    return np.load(pc, allow_pickle=False)


def fases_tstop(fases, ts):
    """fases incluidas al cortar en T_STOP ts (Tf > ts) y si entra la ranura sin tf (solo ts = corte del motor: celda tal cual)."""
    return [k for k in range(len(fases) - 1) if fases[k + 1] >= ts], ts <= fases[-1]


def prueba_terreno(cdir, fases, celda='W1_K6R_on_G250h250_W0_c8', d='2026-11-17'):
    """terreno (fases) recompuesto en las 8 variantes de la tabla F7 (T_STOP x ASENTAR) == tabla, ventana a ventana, P/A/C/R/COSTE, todas las monedas. Si no, fallo cerrado."""
    p = dict(id=celda, fuente=f'{ZU}/{celda}_{{dia}}.pkl')
    z = terreno_pieza(p, d, fases, cdir)
    for c in CE.MON:
        if (c, d) in CE.PARTIAL:
            continue
        T = np.load(f'{CE.OUT}/tabla_{c}.npz', allow_pickle=False)
        i, j = [str(x) for x in T['celdas']].index(celda), [str(x) for x in T['dias']].index(d)
        for v, (ts, asn) in enumerate(tuple(int(y) for y in x) for x in T['variantes']):
            ks, sin = fases_tstop(fases, ts)
            for m in ('P', 'A', 'C', 'R', 'COSTE'):
                a = z[f'{c}__{m}'][asn][ks].sum(0) + (z[f'{c}__{m}'][asn][len(fases) - 1] if sin else 0)
                if not np.allclose(a, T[m][i, v, j], rtol=1e-12, atol=1e-9):
                    raise Falla(f'prueba_terreno: {celda} {d} {c} ({ts},{asn}) {m} != tabla F7')
    return dict(celda=celda, dia=d, resultado='IDENTICO a la tabla F7 en 8 variantes x 288 ventanas x 5 metricas x monedas')


def mapa_casillas(grid, dias, fases):
    """-> cid (nD, 288, nPh) con el indice de casilla, etiquetas de casilla, meta (franjas, fases, estados, NaN de la etiqueta)."""
    fr = list(grid['franjas'].items())
    hora = np.full(24, -1)
    for i, (n, ivs) in enumerate(fr):
        for (h0, h1) in ivs:
            if np.any(hora[h0:h1] >= 0):
                raise Falla(f"rejilla {grid['id']}: franjas solapadas en {n}")
            hora[h0:h1] = i
    if np.any(hora < 0):
        raise Falla(f"rejilla {grid['id']}: horas sin franja {np.where(hora < 0)[0].tolist()}")
    nF = len(fases) - 1
    nPh = 1 if grid['fase'] == 'todas' else nF
    est = grid.get('estado')
    nSt = 1 + (len(est['cortes']) if est else 0)
    cid = np.zeros((len(dias), 288, nPh), int)
    n_nan = 0
    E = np.load(CE.OUT + '/etiquetas.npz', allow_pickle=False) if est else None
    for j, d in enumerate(dias):
        st = np.zeros(288, int)
        if est:
            lab = E[f"{est['etiqueta']}__{d}"]
            n_nan += int(np.isnan(lab).sum())
            st = sum((np.nan_to_num(lab, nan=-1e18) > CE.UMBRALES_RV[q]).astype(int) for q in est['cortes'])
        for ph in range(nPh):
            cid[j, :, ph] = (hora[np.arange(288) // 12] * nPh + ph) * nSt + st
    def et(s):
        i, r = divmod(s, nPh * nSt)
        ph, stt = divmod(r, nSt)
        e = fr[i][0]
        if nPh > 1:
            e += f'·T-{fases[ph]}..-{fases[ph + 1]}'
        if est:
            q = est['cortes']
            e += '·' + est['etiqueta'].replace('rv60_', 'rv') + ('≤' + q[0] if stt == 0 else ('>' + q[-1] if stt == len(q) else f'({q[stt - 1]},{q[stt]}]'))
        return e
    S = len(fr) * nPh * nSt
    return cid, [et(s) for s in range(S)], dict(franjas=[n for n, _ in fr], nPh=nPh, nSt=nSt, nan_etiqueta=n_nan, S=S)


def opciones(terr, piezas, uni, grid, fases, dias, c):
    """opciones de la casilla = pieza x ASENTAR (x T_STOP si fase 'todas'), filtradas por el universo; V[m]: (O, nD, 288, nPh)."""
    todas = grid['fase'] == 'todas'
    nF = len(fases) - 1
    cl, og = uni.get('clases', '*'), uni.get('origenes', '*')
    opts, V = [], {m: [] for m in METS}
    for p in piezas:
        if (cl != '*' and p['clase'] not in cl) or (og != '*' and p['origen'] not in og):
            continue
        Z3 = terr[p['id']]
        for a in uni.get('asentar', [0]):
            for ts in (uni.get('tstop', [60]) if todas else [None]):
                if todas:
                    ks, sin = fases_tstop(fases, ts)
                    arrs = {m: np.stack([z[m][a][ks].sum(0) + (z[m][a][nF] if sin else 0) for z in Z3])[:, :, None] for m in METS}
                else:
                    arrs = {m: np.stack([np.moveaxis(z[m][a][:nF], 0, -1) for z in Z3]) for m in METS}
                opts.append(dict(pieza=p['id'], origen=p['origen'], clase=p['clase'], familia=p['familia'], w=p.get('w'), banda=p.get('banda'), aditiva=bool(p.get('aditiva')),
                                 asentar=a, t_stop=ts))
                for m in METS:
                    V[m].append(arrs[m])
    return opts, {m: np.stack(V[m]) for m in METS}


def agrega(V, cid, S):
    """(O, nD, 288, nPh) -> X (O, nD, S) y Xh (O, nD, 24, S) para las permutaciones."""
    O, nD = V['P'].shape[:2]
    X, Xh = {}, {}
    for m in METS:
        Xh[m] = np.zeros((O, nD, 24, S))
        for j in range(nD):
            fi = (np.arange(288)[:, None] // 12) * S + cid[j]                    # (288, nPh)
            OH = np.zeros((fi.size, 24 * S))
            OH[np.arange(fi.size), fi.ravel()] = 1.0
            Xh[m][:, j] = (V[m][:, j].reshape(O, -1) @ OH).reshape(O, 24, S)
        X[m] = Xh[m].sum(2)
    return X, Xh


def dedup(opts, X):
    def prio(i):
        o = opts[i]
        return (o['origen'] != 'F7', {'DESPLEGABLE': 0, 'P0C8': 1}.get(o['clase'], 2), o['asentar'], -(o['t_stop'] or 60), o['pieza'])
    vista, keep, alias = {}, [], {}
    for i in sorted(range(len(opts)), key=prio):
        h = hashlib.sha1(b''.join(np.ascontiguousarray(np.round(X[m][i], 9)).tobytes() for m in ('P', 'A', 'C', 'R', 'COSTE'))).hexdigest()
        if h in vista:
            alias.setdefault(vista[h], []).append(i)
        else:
            vista[h] = i
            keep.append(i)
    keep = sorted(keep)
    return keep, {k: len(alias.get(k, [])) for k in keep}


class Modelo:
    """MILP exacto (HiGHS via scipy.optimize.milp, mip_rel_gap 0): x[o,s] binaria = la opcion o opera la casilla s.
    Cada casilla: como mucho 1 opcion NO aditiva (comparten cupo 8/slug 1 e hilo); las aditivas (que no restan cupo) se apilan. Ninguna = no operar.
    Restricciones: AS absoluta del TOTAL >= tau (sum x*(A - tau*C) >= 0); EV > 0 en CADA regimen presente (PnL_r >= EPS); opcional mismo grupo (mismas claves en todas las casillas);
    opcional fase_prefijo (por franja-estado, una pieza en las fases 0..k y nada despues = corte de fase); cortes no-good para las k mejores.
    Sin prefijo: x[o,s] = 0 si la opcion no tiene actividad en la casilla (dias de ajuste) o es clon de otra del MISMO grupo en esa casilla (equivalentes: no inflan las k mejores)."""

    def __init__(self, X, opts, S, uni, grid, tr, dias, Ud, meta):
        from scipy import sparse
        self.sp = sparse
        self.O, self.S = len(opts), S
        self.nx = self.O * S
        self.Ad = np.array([o['aditiva'] for o in opts])
        self.cP = X['P'][:, tr].sum(1).ravel()
        self.cA = X['A'][:, tr].sum(1).ravel()
        self.cC = X['C'][:, tr].sum(1).ravel()
        self.regs = {}
        for r in ('A', 'B'):
            ix = [j for j in tr if REG[dias[j]] == r]
            if ix:
                self.regs[r] = X['P'][:, ix].sum(1).ravel()
        R_, C_, V_, lb, ub = [], [], [], [], []

        def fila(cs, vs, lo, hi):
            R_.append(np.full(len(cs), len(lb))); C_.append(np.asarray(cs, int)); V_.append(np.asarray(vs, float)); lb.append(lo); ub.append(hi)
        na = np.where(~self.Ad)[0]
        for s in range(S):
            fila(na * S + s, np.ones(len(na)), -np.inf, 1.0)
        mg = uni.get('mismo_grupo') or []
        gk = [tuple(str(o.get(k)) for k in mg) for o in opts]
        self.ng = 0
        if mg:
            claves = sorted(set(gk))
            self.ng = len(claves)
            por = {k: np.array([o for o in range(self.O) if gk[o] == k]) for k in claves}
            for s in range(S):
                for ki, k in enumerate(claves):
                    fila(np.r_[por[k] * S + s, self.nx + ki], np.r_[np.ones(len(por[k])), -1.0], -np.inf, 0.0)
            fila(self.nx + np.arange(self.ng), np.ones(self.ng), -np.inf, 1.0)
        self.prefijo = bool(uni.get('fase_prefijo')) and grid['fase'] != 'todas'
        self.ubx = np.ones(self.nx)
        if self.prefijo:                                                  # corte de fase: fases 0..k de UNA pieza y nada despues; un tramo final sin actividad seria un clon -> prohibido
            nPh, nSt = meta['nPh'], meta['nSt']
            act = (np.abs(X['R'][:, tr]).sum(1) + np.abs(X['C'][:, tr]).sum(1) + np.abs(X['P'][:, tr]).sum(1)) > 0      # (O, S)
            for i in range(len(meta['franjas'])):
                for st in range(nSt):
                    ss = [(i * nPh + ph) * nSt + st for ph in range(nPh)]
                    for f in range(nPh):
                        for o in range(self.O):
                            if f < nPh - 1:
                                fila([o * S + ss[f + 1], o * S + ss[f]], [1.0, -1.0], -np.inf, 0.0)
                                if not act[o, ss[f]]:
                                    fila([o * S + ss[f], o * S + ss[f + 1]], [1.0, -1.0], -np.inf, 0.0)
                            elif not act[o, ss[f]]:
                                self.ubx[o * S + ss[f]] = 0.0
        if uni.get('as_casilla_min') is not None:
            bad = (self.cC > 0) & (self.cA < uni['as_casilla_min'] * self.cC)
            self.ubx[bad] = 0.0
        self.n_clon = 0
        if not self.prefijo:
            Xs = np.concatenate([X[m][:, tr] for m in METS], 1)                      # (O, 5*ntr, S)
            for s in range(S):
                vista = set()
                for o in range(self.O):
                    v = np.round(Xs[o, :, s], 9)
                    if not np.any(v):
                        self.ubx[o * S + s] = 0.0
                        continue
                    k = (gk[o], v.tobytes())
                    if k in vista:
                        self.ubx[o * S + s] = 0.0
                        self.n_clon += 1
                    vista.add(k)
        self.base = (np.concatenate(R_), np.concatenate(C_), np.concatenate(V_), lb, ub)
        self.nv = self.nx + self.ng
        self.cortes = []

    def resuelve(self, tau=0.0, coef=None, exigir_ev=True):
        from scipy.optimize import milp, LinearConstraint, Bounds
        R0, C0, V0, lb0, ub0 = self.base
        Rs, Cs, Vs, lb, ub = [R0], [C0], [V0], list(lb0), list(ub0)
        nz = np.arange(self.nx)

        def fila(cs, vs, lo, hi):
            Rs.append(np.full(len(cs), len(lb))); Cs.append(np.asarray(cs, int)); Vs.append(np.asarray(vs, float)); lb.append(lo); ub.append(hi)
        fila(nz, self.cA - tau * self.cC, 0.0, np.inf)
        if exigir_ev:
            for r, pr in self.regs.items():
                fila(nz, pr, EPS_EV, np.inf)
        for (cs, vs, hi) in self.cortes:
            fila(cs, vs, -np.inf, hi)
        A = self.sp.csr_matrix((np.concatenate(Vs), (np.concatenate(Rs), np.concatenate(Cs))), shape=(len(lb), self.nv))
        c = np.zeros(self.nv)
        c[:self.nx] = -(self.cP if coef is None else coef)
        t0 = time.time()
        res = milp(c, constraints=LinearConstraint(A, lb, ub), integrality=np.ones(self.nv), bounds=Bounds(0, np.r_[self.ubx, np.ones(self.ng)]),
                   options=dict(time_limit=TIME_LIMIT, mip_rel_gap=0.0, presolve=True))
        dt = time.time() - t0
        if res.status == 0 and res.x is not None:
            x = res.x[:self.nx] > 0.5
            return dict(ok=True, exacto=True, sel=[(int(i) // self.S, int(i) % self.S) for i in np.where(x)[0]], obj=-float(res.fun), dt=dt)
        return dict(ok=False, exacto=(res.status == 2), estado=int(res.status), mensaje=str(res.message)[:120], dt=dt)   # 2 = infactible probado

    def corte_nogood(self, sel):
        """excluye EXACTAMENTE esta asignacion. Sin aditivas: sum_sel x - sum_{casillas vacias} sum_o x <= |sel|-1 (vale por la exclusividad <=1 por casilla); con aditivas: corte binario general."""
        on = np.array(sorted(o * self.S + s for (o, s) in sel), int)
        if not self.Ad.any():
            usadas = {s for (o, s) in sel}
            vac = np.array([o * self.S + s for s in range(self.S) if s not in usadas for o in range(self.O)], int)
            self.cortes.append((np.r_[on, vac], np.r_[np.ones(len(on)), -np.ones(len(vac))], float(len(on) - 1)))
        else:
            v = -np.ones(self.nx)
            v[on] = 1.0
            self.cortes.append((np.arange(self.nx), v, float(len(on) - 1)))


def metricas(X, sel, dias, Ud):
    S = {m: (sum(X[m][o, :, s] for (o, s) in sel) if sel else np.zeros(len(dias))) for m in METS}
    out = {'dias': {d: dict(pnl=float(S['P'][j]), as_=(float(S['A'][j] / S['C'][j]) if S['C'][j] > 0 else None), rell=int(round(S['R'][j]))) for j, d in enumerate(dias)}}
    for r in ('A', 'B'):
        ix = [j for j, d in enumerate(dias) if REG[d] == r]
        if ix:
            P_, CO, A_, C_ = S['P'][ix].sum(), S['COSTE'][ix].sum(), S['A'][ix].sum(), S['C'][ix].sum()
            out[r] = dict(fee=('0,07' if r == 'A' else '0,01'), dias=[dias[j] for j in ix], pnl=float(P_), ev_lado=float(P_ / Ud[ix].sum()), ev_eur=(float(P_ / CO) if CO > 0 else None),
                          as_=(float(A_ / C_) if C_ > 0 else None), rell=int(round(S['R'][ix].sum())))
    out['pnl_total'] = float(S['P'].sum())
    out['ev_eur_total'] = float(S['P'].sum() / S['COSTE'].sum()) if S['COSTE'].sum() > 0 else None
    out['as_pool'] = float(S['A'].sum() / S['C'].sum()) if S['C'].sum() > 0 else None
    out['rell_total'] = int(round(S['R'].sum()))
    loo = {}
    for j, d in enumerate(dias):
        ix = [k for k in range(len(dias)) if k != j]
        okr = all(S['P'][[k for k in ix if REG[dias[k]] == r]].sum() > 0 for r in {REG[dias[k]] for k in ix})
        loo[d] = bool(okr and S['A'][ix].sum() >= 0)
    out['loo_sin_dia_ok'] = loo
    out['_S'] = S
    return out


def nombre_opcion(o):
    n = o['pieza'].replace('W1_', '').replace('_c8', '')
    return n + ('+ASENTAR' if o['asentar'] else '') + (f"+T{o['t_stop']}" if o['t_stop'] not in (None, 60) else '')


def combinacion(sel, opts, etq, meta, fases):
    """texto GENERADO del reparto: ORIGEN{opcion @casillas; ...} (casillas comprimidas por franja/estado y tramo de fases)."""
    nPh, nSt = meta['nPh'], meta['nSt']
    por = {}
    for (o, s) in sel:
        por.setdefault(o, []).append(s)
    grupos = {}
    for o, ss in por.items():
        cel = {}
        for s in ss:
            i, r = divmod(s, nPh * nSt)
            ph, st = divmod(r, nSt)
            cel.setdefault((i, st), []).append(ph)
        partes = []
        for (i, st), phs in sorted(cel.items()):
            phs = sorted(phs)
            e = meta['franjas'][i]
            if nPh > 1:
                e += '·' + (f'T-{fases[phs[0]]}..-{fases[phs[-1] + 1]}' if phs == list(range(phs[0], phs[-1] + 1)) else ','.join(f'T-{fases[p]}..-{fases[p + 1]}' for p in phs))
            if nSt > 1:
                e += '·' + etq[(i * nPh) * nSt + st].split('·')[-1]
            partes.append(e)
        org = {'F7': 'F7', 'S1': 'C', 'P2': 'ADIT_P2'}.get(opts[o]['origen'], opts[o]['origen']) if not opts[o]['aditiva'] else 'ADIT'
        grupos.setdefault(org, []).append(f"{nombre_opcion(opts[o])} @{', '.join(partes)}")
    return ' + '.join(f"{g}{{{'; '.join(v)}}}" for g, v in grupos.items()) or 'NINGUNA (no operar)'


def explica(X, Xfull, sel, opts, etq, dias, Ud, m0, terr_full, c):
    """columnas de motivos GENERADAS: encaje, mitigacion de AS y aportacion incremental."""
    piezas = sorted({opts[o]['pieza'] for (o, s) in sel})
    # encaje: solape de rellenos (Jaccard de lados-mercado rellenados en la corrida completa) y correlacion del PnL por (dia, hora) entre piezas
    J, Cc = [], []
    for a, b in itertools.combinations(piezas, 2):
        ra, rb = terr_full[a]['rell'], terr_full[b]['rell']
        u = (ra | rb).sum()
        J.append((a, b, float((ra & rb).sum() / u) if u else 0.0))
        pa, pb = terr_full[a]['ph'], terr_full[b]['ph']
        Cc.append((a, b, float(np.corrcoef(pa, pb)[0, 1]) if pa.std() > 0 and pb.std() > 0 else None))
    cas = {}
    for (o, s) in sel:
        cas.setdefault(nombre_opcion(opts[o]), []).append(etq[s])
    S_ = X['P'].shape[2]
    usados = {s for (o, s) in sel}
    # mitigacion: AS por franja/fase y casillas toxicas dejadas sin operar (mejor alternativa por PnL con AS < 0)
    tr = list(range(len(dias)))
    por_tramo = {}
    for (o, s) in sel:
        k = etq[s].split('·')[0]
        t = por_tramo.setdefault(k, [0.0, 0.0, 0.0])
        t[0] += X['A'][o, tr, s].sum(); t[1] += X['C'][o, tr, s].sum(); t[2] += X['P'][o, tr, s].sum()
    toxicas = []
    for s in range(S_):
        if s in usados:
            continue
        Pp = X['P'][:, tr, s].sum(1)
        ob = int(np.argmax(Pp))
        A_, C_ = X['A'][ob, tr, s].sum(), X['C'][ob, tr, s].sum()
        if Pp[ob] > 0:
            toxicas.append(dict(casilla=etq[s], mejor=nombre_opcion(opts[ob]), pnl=float(Pp[ob]), as_=(float(A_ / C_) if C_ > 0 else None)))
    # aportacion incremental: cartera sin la pieza (sus casillas a NINGUNA)
    apo = []
    for pz in piezas:
        sel2 = [(o, s) for (o, s) in sel if opts[o]['pieza'] != pz]
        m2 = metricas(X, sel2, dias, Ud)
        apo.append(dict(pieza=pz, dP_por_dia=[m0['dias'][d]['pnl'] - m2['dias'][d]['pnl'] for d in dias], dP_total=m0['pnl_total'] - m2['pnl_total'],
                        dA=float(m0['_S']['A'].sum() - m2['_S']['A'].sum()), as_sin=m2['as_pool'], cumple_sin=bool(all(m2.get(r, {}).get('pnl', 1) > 0 for r in ('A', 'B')) and (m2['as_pool'] or -1) >= 0)))
    return dict(encaje=dict(n_piezas=len(piezas), casillas=cas, jaccard=J, corr_dia_hora=Cc),
                mitigacion=dict(as_por_franja={k: (v[0] / v[1] if v[1] > 0 else None) for k, v in por_tramo.items()}, pnl_por_franja={k: v[2] for k, v in por_tramo.items()},
                                sin_operar=sorted(toxicas, key=lambda x: -x['pnl'])[:6]),
                aportacion=apo)


def texto_motivos(e):
    J = [x for x in e['encaje']['jaccard']]
    Cc = [x for x in e['encaje']['corr_dia_hora'] if x[2] is not None]
    enc = f"{e['encaje']['n_piezas']} pieza(s)" + (f"; solape rellenos máx {max(x[2] for x in J):.2f}" if J else '') + (f"; corr PnL día-hora máx {max(x[2] for x in Cc):+.2f}" if Cc else '')
    mit = '; '.join(f"{k} AS {v:+.3f}" for k, v in e['mitigacion']['as_por_franja'].items() if v is not None)
    tox = [x for x in e['mitigacion']['sin_operar'] if x['as_'] is not None and x['as_'] < 0][:2]
    if tox:
        mit += '; sin operar (tóxico): ' + ', '.join(f"{x['casilla']} [{x['mejor'][:28]} PnL {x['pnl']:+.1f} AS {x['as_']:+.3f}]" for x in tox)
    por = '; '.join(f"{a['pieza'].replace('W1_', '').replace('_c8', '')[:30]} ΔPnL {a['dP_total']:+.1f} ΔA {a['dA']:+.2f}" + ('' if a['cumple_sin'] else ' (sin ella no cumple)') for a in e['aportacion'])
    return enc, mit, por


def max_t_cartera(mod, Xh, Pref_h, nb, observados, exigir_ev=False):
    """max-statistic EXACTO sobre TODO el universo: bajo H0 (sin mejora sobre P0C8) se invierte el signo de (P - P_ref) por bloque dia-hora, a la vez para todas las opciones,
    y se re-optimiza el MILP (AS >= 0 con A sin tocar; sin la condicion de EV por regimen, que depende de P: familia nula mayor = conservador). Estadistico = mejora en EUR."""
    rng = np.random.default_rng(SEM)
    O, nD, _, S = Xh['P'].shape
    nulos, propios, exactos = [], [], 0
    for _ in range(nb):
        sg = rng.choice((-1.0, 1.0), size=(nD, 24))
        coef = np.einsum('odhs,dh->os', Xh['P'], sg).ravel()
        cte = float((Pref_h * sg[:, :, None]).sum())
        r = mod.resuelve(coef=coef, exigir_ev=exigir_ev)
        if r['ok']:
            exactos += 1
            nulos.append(r['obj'] - cte)
        propios.append([float(sum((Xh['P'][o, :, :, s] * sg).sum() for (o, s) in sel) - cte) for sel in observados])
    nulos = np.array(nulos)
    propios = np.array(propios) if observados else np.zeros((nb, 0))
    return nulos, propios, exactos


def busca_combo(c, X, Xh, opts, etq, meta, uni, grid, dias, Ud, fases, Pref, Pref_h, terr_full, args):
    O, nD, S = X['P'].shape
    tr = list(range(nD))
    mod = Modelo(X, opts, S, uni, grid, tr, dias, Ud, meta)
    sols, est_fin, t0, vistos, it = [], None, time.time(), set(), 0
    while len(sols) < args.top and it < 5 * args.top:
        it += 1
        r = mod.resuelve()
        if not r['ok']:
            est_fin = (f'agotado tras {it - 1} asignaciones: nº EXACTO de carteras distintas que cumplen' if r['exacto'] else f"PARCIAL: solver estado {r.get('estado')} {r.get('mensaje')}")
            break
        mod.corte_nogood(r['sel'])
        k = tuple(np.round(sum((X[m][o, :, s] for (o, s) in r['sel']), np.zeros(nD)), 6).tobytes() for m in ('P', 'A', 'C'))
        if k in vistos:
            continue
        vistos.add(k)
        sols.append(r)
    if est_fin is None:
        est_fin = (f'parado en {args.top}: hay >= {args.top}' if len(sols) >= args.top else f'tope de {it} asignaciones (clones económicos): >= {len(sols)}')
    filas = []
    for k, r in enumerate(sols):
        m = metricas(X, r['sel'], dias, Ud)
        e = explica(X, None, r['sel'], opts, etq, dias, Ud, m, terr_full, c)
        filas.append(dict(rank=k + 1, combinacion=combinacion(r['sel'], opts, etq, meta, fases), sel=r['sel'], firma_familias=sorted({opts[o]['familia'] for (o, s) in r['sel']}),
                          mejora_vs_p0c8=float(m['pnl_total'] - Pref.sum()), **{kk: v for kk, v in m.items() if kk != '_S'}, motivos=e))
    # multiplicidad: max-T exacto del universo + p propios + BH
    mt = None
    if args.nb > 0:
        nulos, propios, exn = max_t_cartera(Modelo(X, opts, S, uni, grid, tr, dias, Ud, meta), Xh, Pref_h, args.nb, [f['sel'] for f in filas])
        for i, f in enumerate(filas):
            f['p_raw'] = float((propios[:, i] >= f['mejora_vs_p0c8'] - 1e-9).mean()) if len(propios) else None
            f['p_maxT'] = float((nulos >= f['mejora_vs_p0c8'] - 1e-9).mean()) if len(nulos) else None
        if filas and all(f['p_raw'] is not None for f in filas):
            for f, q in zip(filas, bh([f['p_raw'] for f in filas])):
                f['q_BH'] = q
        mt = dict(nb=args.nb, nulos_exactos=exn, nulo_max_p50=(float(np.median(nulos)) if len(nulos) else None), nulo_max_p95=(float(np.quantile(nulos, 0.95)) if len(nulos) else None))
        for f in filas:
            f['exceso_nulo_p95'] = (f['mejora_vs_p0c8'] - mt['nulo_max_p95']) if mt['nulo_max_p95'] is not None else None
    # LOO del PROCEDIMIENTO: re-optimizar sin el dia y medir el dia apartado
    loo = []
    for j in range(nD):
        trj = [k for k in tr if k != j]
        mj = Modelo(X, opts, S, uni, grid, trj, dias, Ud, meta)
        rj = mj.resuelve()
        if not rj['ok']:
            loo.append(dict(test=dias[j], eleccion=None, estado=rj.get('mensaje')))
            continue
        Pd = sum(X['P'][o, j, s] for (o, s) in rj['sel']) if rj['sel'] else 0.0
        Ad = sum(X['A'][o, j, s] for (o, s) in rj['sel']) if rj['sel'] else 0.0
        Cd = sum(X['C'][o, j, s] for (o, s) in rj['sel']) if rj['sel'] else 0.0
        loo.append(dict(test=dias[j], regimen=REG[dias[j]], eleccion=combinacion(rj['sel'], opts, etq, meta, fases), pnl_test=float(Pd), as_test=(float(Ad / Cd) if Cd > 0 else None),
                        pnl_p0c8_test=float(Pref[j]), ok=bool(Pd > 0 and (Cd == 0 or Ad >= 0))))
    # frontera EV/AS (barrido de tau) + no dominadas entre las encontradas
    fr = []
    for tau in TAUS:
        rt = mod.__class__(X, opts, S, uni, grid, tr, dias, Ud, meta).resuelve(tau=tau)
        if rt['ok']:
            mt_ = metricas(X, rt['sel'], dias, Ud)
            fr.append(dict(tau=tau, pnl_total=mt_['pnl_total'], as_pool=mt_['as_pool'], A=mt_.get('A'), B=mt_.get('B'), combinacion=combinacion(rt['sel'], opts, etq, meta, fases)))
    nd = [f['rank'] for f in filas if not any((g['pnl_total'] >= f['pnl_total'] and (g['as_pool'] or -9) >= (f['as_pool'] or -9) and
                                              (g['pnl_total'] > f['pnl_total'] or (g['as_pool'] or -9) > (f['as_pool'] or -9))) for g in filas)]
    log(c, grid['id'], uni['id'], f'opciones {O} casillas {S}: {len(filas)} carteras ({est_fin}); {time.time() - t0:.0f} s')
    log_u = sum(np.log10(1 + (np.ones(S) * O)))
    return dict(rejilla=grid['id'], universo=uni['id'], nota=uni.get('nota'), opciones=O, casillas=S, etiquetas_casilla=etq, log10_universo_libre=float(log_u),
                n_cumplen=len(filas), estado_enumeracion=est_fin, carteras=filas, max_t=mt, loo_procedimiento=loo, frontera_tau=fr, no_dominadas=nd,
                nan_etiqueta=meta['nan_etiqueta'])


def analiza_moneda2(c, spec_p, spec_c, salida, args, ext):
    fases = tuple(spec_c.get('fases_base', FASES_BASE))
    dias = [d for d in spec_p['dias'] if (c, d) not in CE.PARTIAL]
    piezas = [p for p in spec_p['piezas'] if all(d in p['dias'] for d in dias)]
    cdir = salida + '/terreno'
    os.makedirs(cdir, exist_ok=True)
    terr, lados = {}, np.zeros((len(dias), 288, 2), bool)
    terr_full = {}
    lf = np.zeros_like(lados)
    for p in piezas:
        zs = [terreno_pieza(p, d, fases, cdir, spec_p.get('marco', '5m')) for d in dias]
        terr[p['id']] = [{k: z[f'{c}__{k}'] for k in METS} for z in zs]
        for j, z in enumerate(zs):
            lados[j] |= z[f'{c}__lados']
            if p['origen'] == 'F7':
                lf[j] |= z[f'{c}__lados']
        rell = np.stack([z[f'{c}__rell'][0].any(0) for z in zs])                          # (nD, 288, 2) corrida completa, sin ASENTAR
        ph = np.stack([z[f'{c}__P'][0].sum(0).reshape(24, 12).sum(1) for z in zs]).ravel()
        terr_full[p['id']] = dict(rell=rell, ph=ph)
    Ud = lados.sum((1, 2)).astype(float)
    if os.path.exists(f'{CE.OUT}/tabla_{c}.npz'):
        T = np.load(f'{CE.OUT}/tabla_{c}.npz', allow_pickle=False)
        f7 = [p for p in piezas if p['origen'] == 'F7']
        if len(f7) == len(T['celdas']):
            if not np.array_equal(lf.sum(2).astype(float), T['U']):
                raise Falla(f'{c}: U* del terreno != tabla F7')
    ref = spec_p.get('referencia', 'P0C8')
    res = dict(moneda=c, dias=dias, ustar_por_dia=Ud.tolist(), n_piezas=len(piezas), fases=list(fases), combos=[])
    for grid in spec_c['rejillas']:
        cid, etq, meta = mapa_casillas(grid, dias, fases)
        for uni in grid['universos']:
            opts, V = opciones(terr, piezas, uni, grid, fases, dias, c)
            if not opts:
                continue
            X, Xh = agrega(V, cid, meta['S'])
            keep, alias = dedup(opts, X)
            opts = [dict(opts[i], alias=alias[i]) for i in keep]
            X = {m: X[m][keep] for m in METS}
            Xh = {m: Xh[m][keep] for m in METS}
            del V
            pr = [p for p in piezas if p['id'] == ref]
            if not pr:
                raise Falla(f'referencia {ref} ausente')
            ro, rV = opciones(terr, pr, dict(clases='*', origenes='*', asentar=[0], tstop=[60]), grid, fases, dias, c)
            rX, rXh = agrega(rV, cid, meta['S'])
            Pref, Pref_h = rX['P'][0].sum(1), rXh['P'][0]
            res['combos'].append(busca_combo(c, X, Xh, opts, etq, meta, uni, grid, dias, Ud, fases, Pref, Pref_h, terr_full, args))
    # tabla consolidada de la moneda: dedup por (PnL, A, C) diarios
    vistos, todas = set(), []
    for cb in res['combos']:
        for f in cb['carteras']:
            k = tuple(round(f['dias'][d]['pnl'], 6) for d in dias) + (round(f['as_pool'] or 0, 9), f['rell_total'])
            if k in vistos:
                continue
            vistos.add(k)
            todas.append(dict(f, rejilla=cb['rejilla'], universo=cb['universo']))
    todas.sort(key=lambda f: (f.get('p_maxT') if f.get('p_maxT') is not None else 1.0, -(f.get('exceso_nulo_p95') if f.get('exceso_nulo_p95') is not None else -1e9), -f['pnl_total']))   # primero lo que supera el techo de ruido de SU universo
    res['top'] = todas[:args.top]
    for i, f in enumerate(res['top'], 1):
        f['rank_global'] = i
    div = {}
    for f in res['top']:
        div.setdefault(' | '.join(f['firma_familias']), []).append(f['rank_global'])
    res['diversidad'] = sorted(({'firma': k, 'n': len(v), 'mejor_rank': min(v)} for k, v in div.items()), key=lambda x: x['mejor_rank'])
    res['no_dominadas_global'] = [f['rank_global'] for f in res['top'] if not any((g['pnl_total'] >= f['pnl_total'] and (g['as_pool'] or -9) >= (f['as_pool'] or -9) and
                                                                                  (g['pnl_total'] > f['pnl_total'] or (g['as_pool'] or -9) > (f['as_pool'] or -9))) for g in res['top'])]
    return res


def md_moneda(salida, r, meta):
    c = r['moneda']
    L = [f"# CARTERAS_{c.upper()} — {meta['modo']} ({meta['creado']})", '', f'**{ETIQUETA}**', '',
         f"Días {', '.join(d[5:] for d in r['dias'])} (A = fee 0,07: {','.join(d[5:] for d in r['dias'] if REG[d]=='A')}; B = fee 0,01: {','.join(d[5:] for d in r['dias'] if REG[d]=='B')}; PnL «{len(r['dias'])} d» se da con su desglose A | B, nunca como cifra única comparable). "
         f"U* {[int(x) for x in r['ustar_por_dia']]}; piezas {r['n_piezas']}; fases {r['fases']}. Cumple = EV>0 en CADA régimen y AS absoluta del total ≥ 0. Objetivo: PnL total (solo para ordenar).", '',
         'Orden de la tabla: p max-T (selección corregida sobre TODO su universo) y luego exceso de la mejora sobre el p95 del máximo nulo de SU universo; dentro de cada universo, las k mejores por PnL.', '',
         f'| # | Combinación (reparto) | PnL € ({len(r["dias"])} d)' ' [A · B] | EV €/€ [A · B] | AS abs [A · B] | LOO (PnL del día · ¿cumple sin él?) | Encaje | Cómo mitigan la AS | Por qué maximizan el EV | mejora vs P0C8 − p95 nulo (€) | p max-T (q BH) |',
         '|---|---|---|---|---|---|---|---|---|---|---|']
    for f in r['top']:
        enc, mit, por = texto_motivos(f['motivos'])
        A, B = f.get('A', {}), f.get('B', {})
        loo = ' '.join(f"{d[8:]}:{f['dias'][d]['pnl']:+.1f}{'✓' if f['loo_sin_dia_ok'][d] else '✗'}" for d in r['dias'])
        L.append(f"| {f['rank_global']} | [{f['rejilla']}/{f['universo']}] {f['combinacion']} | {f['pnl_total']:+.1f} [{A.get('pnl', 0):+.1f} · {B.get('pnl', 0):+.1f}] | "
                 f"{f2(f['ev_eur_total'], '%+.3f')} [{f2(A.get('ev_eur'), '%+.3f')} · {f2(B.get('ev_eur'), '%+.3f')}] | {f2(f['as_pool'])} [{f2(A.get('as_'), '%+.3f')} · {f2(B.get('as_'), '%+.3f')}] | "
                 f"{loo} | {enc} | {mit} | {por} | {f2(f.get('exceso_nulo_p95'), '%+.1f')} | {f2(f.get('p_maxT'), '%.3f')} ({f2(f.get('q_BH'), '%.2f')}) |")
    L += ['', '## Universo evaluado y nº que cumplen (por rejilla × universo)', '',
          '| rejilla / universo | opciones × casillas | log10 universo libre | nº que cumplen | enumeración | LOO del procedimiento (día apartado: PnL · AS · P0C8) | max-T nulo p95 (€) | nota |', '|---|---|---|---|---|---|---|---|']
    for cb in r['combos']:
        lo = '; '.join(f"{x['test'][8:]}: {f2(x.get('pnl_test'), '%+.1f')} · {f2(x.get('as_test'), '%+.3f')} · {f2(x.get('pnl_p0c8_test'), '%+.1f')}" for x in cb['loo_procedimiento'])
        L.append(f"| {cb['rejilla']} / {cb['universo']} | {cb['opciones']} × {cb['casillas']} | {cb['log10_universo_libre']:.0f} | {cb['n_cumplen']} | {cb['estado_enumeracion']} | {lo} | "
                 f"{f2((cb['max_t'] or {}).get('nulo_max_p95'), '%+.1f')} | {cb['nota'] or ''} |")
    L += ['', '## Frontera EV/AS (barrido de τ: máx PnL con AS ≥ τ, EV>0 en cada régimen)', '']
    for cb in r['combos']:
        if cb['frontera_tau']:
            L.append(f"- {cb['rejilla']}/{cb['universo']}: " + '; '.join(f"τ {x['tau']:+.3f} → PnL {x['pnl_total']:+.1f} AS {f2(x['as_pool'], '%+.4f')}" for x in cb['frontera_tau']))
    L.append(f"- No dominadas (PnL total vs AS) en la tabla: {r['no_dominadas_global']}")
    L += ['', '## Diversidad por familia (firma = familias de las piezas usadas)', '']
    for x in r['diversidad'][:15]:
        L.append(f"- {x['firma']}: {x['n']} carteras, mejor #{x['mejor_rank']}")
    p = f"{salida}/CARTERAS_{c.upper()}.md"
    with open(p + '.tmp', 'w') as fh:
        fh.write('\n'.join(L) + '\n')
    os.replace(p + '.tmp', p)
    return p


def topn_conjunta(todo, n):
    """por moneda: la mejor de cada familia, primero universos desplegables (HOY, CORTE), luego el resto; ranura i = la i-esima de cada moneda en la MISMA corrida."""
    out = {}
    for c, r in todo.items():
        filas = sorted(r['top'], key=lambda f: (f['universo'] not in ('HOY', 'CORTE'), -f['pnl_total']))
        vistas, lst = set(), []
        for f in filas:
            k = ' | '.join(f['firma_familias'])
            if k in vistas:
                continue
            vistas.add(k)
            lst.append(dict(rank_global=f['rank_global'], rejilla=f['rejilla'], universo=f['universo'], combinacion=f['combinacion'], sel=f['sel'], pnl_total=f['pnl_total'],
                            A=f.get('A'), B=f.get('B'), as_pool=f['as_pool'], p_maxT=f.get('p_maxT')))
            if len(lst) >= n:
                break
        out[c] = lst
    return out


def resumen_md2(salida, todo, meta, cola):
    L = [f"# CARTERAS_RESUMEN — {meta['modo']} ({meta['creado']})", '', f'**{ETIQUETA}**', '',
         f"Script `{meta['script']}` sha256 {meta['script_sha256'][:16]}; piezas nuevas {meta['n_piezas_nuevas']} ({', '.join(meta['bloques_nuevos']) or 'ninguna'}); censura {len(meta['censura'])}; "
         f"identidad ingesta: {(meta['identidad'] or {}).get('resultado', 'no aplica')}; prueba terreno: {meta['prueba_terreno']['resultado']}.", '',
         '| moneda | combos (rejilla×universo) | carteras que cumplen (únicas, top) | mejor PnL (' + str(max((len(r['dias']) for r in todo.values()), default=0)) + ' d) [A · B] | su AS | mejor desplegable hoy (HOY) | LOO procedimiento OK (días) en HOY |', '|---|---|---|---|---|---|---|']
    for c, r in todo.items():
        b = r['top'][0] if r['top'] else None
        hoy = [f for f in r['top'] if f['universo'] == 'HOY']
        lh = [cb for cb in r['combos'] if cb['universo'] == 'HOY']
        okh = sum(1 for cb in lh for x in cb['loo_procedimiento'] if x.get('ok'))
        nh = sum(len(cb['loo_procedimiento']) for cb in lh)
        cnt = '; '.join(f"{cb['rejilla']}/{cb['universo']}: {cb['n_cumplen']}" for cb in r['combos'])
        L.append(f"| {c.upper()} | {len(r['combos'])} | {len(r['top'])} ({cnt}) | "
                 + (f"{b['pnl_total']:+.1f} [{b.get('A', {}).get('pnl', 0):+.1f} · {b.get('B', {}).get('pnl', 0):+.1f}] | {f2(b['as_pool'])} | " if b else '— | — | ')
                 + (f"#{hoy[0]['rank_global']} {hoy[0]['pnl_total']:+.1f} AS {f2(hoy[0]['as_pool'])}" if hoy else 'ninguna') + f" | {okh}/{nh} |")
    L += ['', '## Top-N para simulación EXACTA CONJUNTA (las 3 monedas en la MISMA corrida: comparten cupo 8 / slug 1 e hilo)', '']
    n = max((len(v) for v in cola.values()), default=0)
    for i in range(n):
        L.append(f"- Ranura {i}: " + ' ‖ '.join(f"{c.upper()} [{x[i]['rejilla']}/{x[i]['universo']}] {x[i]['combinacion']} (PnL {x[i]['pnl_total']:+.1f}, AS {f2(x[i]['as_pool'])})" if i < len(x) else f"{c.upper()} X0/neutro" for c, x in cola.items()))
    L += ['', 'Nada de esto es resultado: el PEGADO solo ORDENA. Antes de € hace falta la sim EXACTA conjunta y días distintos de los que construyeron la lista (EVAL/ciegos).']
    p = f'{salida}/CARTERAS_RESUMEN.md'
    with open(p + '.tmp', 'w') as fh:
        fh.write('\n'.join(L) + '\n')
    os.replace(p + '.tmp', p)
    return p


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--monedas', default='ETH,SOL,XRP')
    ap.add_argument('--salida', required=True)
    ap.add_argument('--parcial', action='store_true', help='ensayo con lo que haya de C AMPLIO/P2: TODO marcado NO DEFINITIVO')
    ap.add_argument('--solo-f7', action='store_true', help='solo F7 (sin C AMPLIO ni P2)')
    ap.add_argument('--piezas', help='spec JSON de piezas (generico; por defecto F7 + C AMPLIO S1 + P2 del mismo sello)')
    ap.add_argument('--casillas', help='spec JSON de casillas/rejillas/universos (generico; por defecto CASILLAS_DEFAULT)')
    ap.add_argument('--sin-puerta', action='store_true', help='no comprobar carga/RAM (el lanzador ya va dentro de cron_pesado); la franja 06:00-09:30Z SIEMPRE se respeta')
    ap.add_argument('--top', type=int, default=100)
    ap.add_argument('--nb', type=int, default=100, help='permutaciones del max-T exacto (cada una re-optimiza el MILP)')
    ap.add_argument('--topn-sim', type=int, default=5)
    a = ap.parse_args(argv)
    try:
        soft, hard = resource.getrlimit(resource.RLIMIT_AS)
        lim = 3_000_000_000
        if soft == resource.RLIM_INFINITY or soft > lim:
            resource.setrlimit(resource.RLIMIT_AS, (lim, hard))
        os.nice(19)
        os.system(f'ionice -c3 -p {os.getpid()} >/dev/null 2>&1')
    except Exception:
        pass
    hm = time.gmtime()
    if 6 * 60 <= hm.tm_hour * 60 + hm.tm_min < 9 * 60 + 30:
        print('franja 06:00-09:30Z: no se corre (rc 75, no gasta intento)')
        return 75
    if not a.sin_puerta:
        ok, mot = CE.puerta(False)
        if not ok:
            print('PUERTA cerrada:', mot)
            return 4
    os.makedirs(a.salida, exist_ok=True)
    for f in ('CARTERAS_DONE', 'CARTERAS_FALLO.json'):
        if os.path.exists(f'{a.salida}/{f}'):
            os.remove(f'{a.salida}/{f}')
    monedas = [m.strip().lower() for m in a.monedas.split(',') if m.strip()]
    modo = 'SOLO_F7 (F7xF7)' if a.solo_f7 else ('PARCIAL — NO DEFINITIVO' if a.parcial else 'DEFINITIVO')
    try:
        spec_c = json.load(open(a.casillas)) if a.casillas else CASILLAS_DEFAULT
        fases = tuple(spec_c.get('fases_base', FASES_BASE))
        ident, ext, piezas_ext, ref, censura, est = None, [], [], None, [], None
        if a.piezas:
            spec_p = json.load(open(a.piezas))
            pt = dict(resultado='no aplica (spec externa)')
        else:
            ref, piezas_ext, censura, est = registra_piezas(a, monedas)
            if piezas_ext:
                ident = prueba_identidad(a.salida)
                log('identidad:', ident['resultado'])
                paths = ingesta(piezas_ext, a.salida)
                ext = [((b, n, ds), {d: paths[(n, d)] for d in ds}) for (b, n, ds) in piezas_ext]
            spec_p = spec_piezas_auto(a.salida, piezas_ext)
            os.makedirs(a.salida + '/terreno', exist_ok=True)
            pt = prueba_terreno(a.salida + '/terreno', fases)
            log('prueba terreno:', pt['resultado'])
        jdump(a.salida + '/SPEC_PIEZAS_usada.json', spec_p)
        jdump(a.salida + '/SPEC_CASILLAS_usada.json', spec_c)
        todo = {}
        for c in monedas:
            todo[c] = analiza_moneda2(c, spec_p, spec_c, a.salida, a, ext)
            if ext and any(b == 'P2' for (b, _, _), _ in ext):
                todo[c]['calibracion_pegado_p2'] = calibra_p2(c, ext)
    except Falla as e:
        print('FALLO CERRADO:', e)
        jdump(a.salida + '/CARTERAS_FALLO.json', dict(creado=utc(), modo=modo, motivo=str(e)))
        return 3
    meta = dict(creado=utc(), version=VERSION, modo=modo, script=os.path.abspath(__file__), script_sha256=sha(os.path.abspath(__file__)), ce_sha256=sha(CE.__file__),
                etiqueta=ETIQUETA + ('' if modo == 'DEFINITIVO' else ' — ' + modo), ref=ref, estado=est, censura=censura, identidad=ident, prueba_terreno=pt,
                n_piezas_nuevas=len(piezas_ext), bloques_nuevos=sorted({b for (b, _, _) in piezas_ext}), argumentos=vars(a))
    outs = []
    for c, r in todo.items():
        p = f'{a.salida}/CARTERAS_{c.upper()}.json'
        jdump(p, dict(meta=meta, **r))
        outs += [p, md_moneda(a.salida, r, meta)]
    cola = topn_conjunta(todo, a.topn_sim)
    p = f'{a.salida}/CARTERAS_TOPN_SIM.json'
    jdump(p, dict(meta=dict(creado=meta['creado'], modo=modo, etiqueta=meta['etiqueta']), por_moneda=cola))
    outs += [p, resumen_md2(a.salida, todo, meta, cola)]
    no_ex = sum(1 for r in todo.values() for cb in r['combos'] if cb['estado_enumeracion'].startswith('PARCIAL'))
    jdump(a.salida + '/CARTERAS_DONE', dict(creado=utc(), modo=modo, salidas={os.path.basename(x): sha(x) for x in outs}, piezas_nuevas=len(piezas_ext), censura=len(censura),
                                             combos_no_exactos=no_ex))
    log('CARTERAS_DONE', modo, a.salida, 'combos no exactos', no_ex)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
