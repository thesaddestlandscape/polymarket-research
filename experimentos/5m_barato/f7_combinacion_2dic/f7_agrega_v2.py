#!/usr/bin/env python3
"""f7_agrega_v2.py (F7 tanda2, alpha-miner, 2-Dic) -- agregador FAIL-CLOSED. Sustituye a f7_agrega.py + f7_placebo.py + f7_tabla.py para TODA
comparacion o ganadora de tanda2 (CONTRATO_DATOS_F7_TANDA2_2dic C.0/C.4; correcciones 1, 2, 3, 5, 6). f7_agrega.py NO se edita (lo usa tanda1 en curso).

ABORTA (exit 3, NO emite resumen) si:
  A1 una celda declarada (o P0) no tiene TODOS los dias requeridos por moneda (dias pedidos menos MK.PARTIAL), o 0 lados armados en un dia-moneda requerido
     => nunca se comparan celdas con dias distintos (el 'F7_K0 sin 17/25' y los ENG_* de 3 dias de tanda1 ya no pueden colarse en una tabla de 6 dias);
  A2 una celda mezcla configuraciones entre dias (f4_cfg), las celdas PCP no comparten sha_modulo/sha_anclas, o la SIM-L (etapa1_latencias) difiere entre celdas;
  A3 el max-statistic recibe bloques con fechas distintas (alineacion por FECHA, no por posicion: corrige bk_f4_agrega.py:145-154);
  A4 (--modo decide) una celda de la tabla de ganadora no tiene gemela vigente_inf declarada y completa, o faltan dias de DISENO o de EVALUACION;
  A5 (--modo decide, placebo declarado) la identidad s0 del placebo no es bit a bit.
Denominador FIJO (C.0.1): universo U* = union de lados armados de TODAS las celdas declaradas + P0 (+ semillas de placebo completas) por dia-moneda;
lado no armado por la politica = 0. Se publica P(armar) x P(relleno|armado) x EV|relleno junto al EV incondicional por lado de U*.
Modos: --modo explora (sin elegibilidad ni ganadora; banner EXPLORATORIO; --posthoc anade F x banda y R1/R2 como HIPOTESIS)
       --modo decide (C.4 a-e; ganadora PROVISIONAL si el placebo no tiene potencia: p_min = 1/(N+1) > 0,05).
Pseudo-celdas: 'X+REPEG<H>' = repegue L-1 tras CUALQUIER cancelacion por regla (lo de tanda1, deep_DIA.pkl; NO es P1v-DEEP);
               'X+DEEPC<H>' = P1v-DEEP condicionado (deep_v2_DIA.pkl, modo DEEPC; spec F7_INVENTARIO_Y_PLAN_TANDA2_2dic §C4).
Uso: python3 -I -B f7_agrega_v2.py --celdas A,B[,X+REPEG250] --out X.json [--md X.md] [--dias d1,..] [--modo explora|decide] [--placebo CELDA=PREFIJO_SEMILLA] [--posthoc]
"""
import argparse
import glob
import hashlib
import itertools
import json
import os
import re
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import f7_agrega as FA  # noqa: E402  (efecto: AG.F4 = f4/f7 => cache de unidades F7; reutiliza registra/carga_deep/unidades_deep/filtra/f5_mapa/regimen_r1)

AG, AV = FA.AG, FA.AV
MK = AG.MK
DISENO, EVAL, MON = list(FA.DISENO), list(FA.EVAL), FA.MON
EXIT_ABORTA = 3
ALPHA = 0.05
CLAVES_POL = ('mode', 'ddec', 'margen', 'g250', 'hold', 'inv', 'shift_s', 'delay', 'seed', 'sha_anclas')
F7_POL = (('ksem', 'K6R'), ('calma', 'on'), ('dup', '0'), ('kdeep', ''), ('g_thr', ''), ('g_w', ''), ('max_vivas', ''), ('slug_cap', ''), ('banda_ejec', ''))   # ENMIENDA 2-Dic noche (D3): cupo/tope por slug/banda-ejecutor en la politica => una celda con dias mezclados aborta (A2) y las celdas de un agregado deben compartir cupo (A6)
P0_CELDA = None   # ENMIENDA: celda de referencia P0 re-simulada con el cupo de B/C (p. ej. 'P0C8'); None = P0 historico E3 (F3, cupo 5 del simulador)


def cupo_de(pol):
    """Cupo efectivo de una politica: (MAX_VIVAS, tope por slug, banda ejecutor). Sin f4_cfg (P0 historico F3) o sin la clave (runners <= v4 sin registro) = valores por defecto del simulador (5, sin tope, banda por anulacion)."""
    if pol is None:
        return ('5', '0', '0')
    return (str(pol.get('max_vivas') or '5'), str(pol.get('slug_cap') or '0'), str(pol.get('banda_ejec') or '0'))
RX_PSEUDO = re.compile(r'^(?P<base>.+)\+(?P<tag>REPEG|DEEPC)(?P<h>\d+)$')


class Aborta(SystemExit):
    pass


def aborta(motivos):
    print('F7_AGREGA_V2 ABORTA (fail-closed; NO se emite resumen):', file=sys.stderr)
    for m in motivos:
        print('  - ' + str(m), file=sys.stderr)
    raise Aborta(EXIT_ABORTA)


def dias_req(dias, c):
    return [d for d in dias if (c, d) not in MK.PARTIAL]


# ---------------------------------------------------------------- configuracion y manifiesto
def lee_cfg(d0, dias):
    out = {}
    for d in dias:
        f = d0 + f'f4_cfg_{d}.json'
        out[d] = json.load(open(f)) if os.path.exists(f) else None
    return out


def politica(j):
    """Clave de POLITICA (todo lo que cambia las ordenes simuladas) salvo `up` (vigente_sup/inf) y el post-paso DEEP (no altera la celda)."""
    if j is None:
        return None
    c = j.get('cfg', {}) or {}
    f7 = j.get('f7') or {}
    pol = {k: c.get(k) for k in CLAVES_POL}
    pol.update({k: str(f7.get(k) or dflt) for k, dflt in F7_POL})
    gv = dict(j.get('g250_var') or {})
    gv.pop('no_armar_ms', None)                       # el HOLD real va en cfg.hold (G250_VAR del modulo no lo refleja)
    pol['g250_var'] = json.dumps(gv, sort_keys=True)
    pol['sha_modulo'] = (j.get('sha_modulo') or '')[:16]
    pol['shift'] = float(j.get('pl2_shift_s') or 0.0)
    return pol


def piezas(pol, tag=None, posthoc=None):
    """Numero de piezas sobre P0 (desempate <=5 %: la mas simple)."""
    if pol is None:
        return 0
    g = json.loads(pol['g250_var'] or '{}')
    n = int(pol['mode'] == 'pcp') + int(bool(pol['g250'])) + int((pol['hold'] or 0) > 0) + int(pol['ksem'] != 'K6R') + int(pol['calma'] == 'off')
    n += int(pol['dup'] == '1') + int(pol['kdeep'] != '') + int(g.get('thr_bps', 2.0) != 2.0 or g.get('w_ms', 250) != 250)
    return n + int(tag is not None) + int(posthoc is not None)


def sha_fich(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16] if os.path.exists(p) else None


# ---------------------------------------------------------------- carga
def dir_celda(nombre, reg):
    if nombre in reg:
        return reg[nombre]
    s = sorted(glob.glob(FA.F4 + f'motor/{nombre}/*_inf'))
    if len(s) != 1:
        aborta([f'celda {nombre}: {len(s)} directorios motor/{nombre}/*_inf (se exige exactamente 1)'])
    return s[0] + '/'


def carga_real(nombre, d0, dias):
    AG.CELDAS[nombre] = d0
    U, O, R, faltan = AG.carga(nombre, dias)
    if len(U):
        U = U[[(str(c).lower(), d) not in MK.PARTIAL for c, d in zip(U.coin, U.dia)]]
    K = {k for k in AV.claves(R) if (k[1], k[0]) not in MK.PARTIAL}
    return dict(U=U, R=R, K=K, faltan=faltan, dir=d0, cfg=lee_cfg(d0, dias))


def carga_deep_v2(d0, dias):
    out = []
    for d in dias:
        p = d0 + f'deep_v2_{d}.pkl'
        if os.path.exists(p):
            out.append(pd.read_pickle(p).assign(dia=d))
    return pd.concat(out, ignore_index=True) if out else pd.DataFrame()


def carga_pseudo(nombre, base, tag, H, dias):
    d0 = base['dir']
    if tag == 'REPEG':
        D = FA.carga_deep(d0, dias)
        if len(D) and 'modo' in D.columns:
            aborta([f'{nombre}: deep_DIA.pkl trae columna modo (fichero v2): usar +DEEPC'])
    else:
        D = carga_deep_v2(d0, dias)
        D = D[D.modo == 'DEEPC'] if len(D) else D
    dd = sorted(D.dia.unique().tolist()) if len(D) else []
    falt = [d for d in dias if d not in dd]
    Ud, nrep = FA.unidades_deep(base['U'], D, int(H)) if len(D) else (base['U'], 0)
    x = dict(base)
    x.update(U=Ud, faltan=sorted(set(base['faltan']) | set(falt)), n_reemplazos=int(nrep), pseudo=(tag, int(H)))
    return x


# ---------------------------------------------------------------- comprobaciones fail-closed
def comprueba_dias(datos, dias):
    mot = []
    for nom, x in datos.items():
        for c in MON:
            req = dias_req(dias, c)
            pres = {k[0] for k in x['K'] if k[1] == c}
            falt = [d for d in req if d not in pres or d in x['faltan']]
            if falt:
                mot.append(f'A1 {nom}|{c}: faltan dias {falt} (requeridos {req})')
    if mot:
        aborta(mot + ['=> no se comparan celdas con dias distintos: complete las celdas o pase --dias con la interseccion (DEV) explicita'])


def comprueba_manifiesto(datos, dias):
    mot, pcp = [], {}
    for nom, x in datos.items():
        if x.get('pseudo'):
            continue
        pols = {d: politica(j) for d, j in x['cfg'].items() if j is not None}
        ups = {d: (j.get('cfg') or {}).get('up') for d, j in x['cfg'].items() if j is not None}
        if nom != 'P0':
            if len(pols) != len(dias):
                mot.append(f'A2 {nom}: f4_cfg en {len(pols)} de {len(dias)} dias')
            if len({json.dumps(p, sort_keys=True) for p in pols.values()}) > 1 or len(set(ups.values())) > 1:
                mot.append(f'A2 {nom}: configuracion distinta entre dias (f4_cfg)')
            p = next(iter(pols.values()), None)
            if p is not None and p.get('mode') == 'pcp':
                pcp[nom] = (p['sha_modulo'], p['sha_anclas'])
        x['pol'] = next(iter(pols.values()), None)
        x['up'] = next(iter(ups.values()), None)
    if len(set(pcp.values())) > 1:
        mot.append(f'A2 celdas PCP con sha_modulo/sha_anclas distintos: {pcp}')
    cupos = {nom: cupo_de(x['pol']) for nom, x in datos.items() if not x.get('pseudo')}
    if len(set(cupos.values())) > 1:
        mot.append(f'A6 cupo/tope por slug/banda-ejecutor distintos entre celdas (comparacion no homogenea; re-simular P0 con el mismo cupo: --p0 P0C8): {cupos}')
    for d in dias:
        hs = {nom: sha_fich(x['dir'] + f'etapa1_latencias_{d}.json') for nom, x in datos.items() if not x.get('pseudo')}
        if len(set(hs.values())) > 1:
            mot.append(f'A2 SIM-L (etapa1_latencias) distinta el {d}: {hs}')
    if mot:
        aborta(mot)


# ---------------------------------------------------------------- metricas con denominador FIJO
def resta(a, b):
    """a - b; None (NA, nunca 0) si falta cualquiera de los dos (moneda-dia PARTIAL/MISSING)."""
    return None if a is None or b is None else a - b


def universo(datos):
    Us = {c: set() for c in MON}
    for x in datos.values():
        for k in x['K']:
            if k[1] in Us:
                Us[k[1]].add(k)
    return Us


def metrica(U, S, Ustar, c, dias):
    """EV incondicional por lado de U* (no armado = 0). U: unidades (1.er relleno) de la celda; S: lados cuyas unidades cuentan (armados y que pasan filtro)."""
    Uni = [k for k in Ustar if k[0] in dias and k[1] == c]
    n_u = {d: 0 for d in dias}
    for k in Uni:
        n_u[k[0]] += 1
    ds = [d for d in dias if n_u[d] > 0]
    Sd = {k for k in S if k[0] in ds and k[1] == c}
    Uc = AV.sub_u(U[U.dia.isin(ds)], Sd, c) if len(U) else U
    Ug = Uc[Uc.gana.notna()] if len(Uc) else Uc
    pr = AG.pnl_u(Ug, 'principal').values if len(Ug) else np.array([])
    p1 = AG.pnl_u(Ug, 'd1').values if len(Ug) else np.array([])
    p0 = AG.pnl_u(Ug, 'sin_fee').values if len(Ug) else np.array([])
    dv = Ug.dia.values if len(Ug) else np.array([])
    p_d = {d: float(pr[dv == d].sum()) for d in ds}
    ev_d = {d: p_d[d] / n_u[d] for d in ds}
    nl = sum(n_u[d] for d in ds)
    s2 = None
    if len(ds) >= 4:
        top2 = sorted(ds, key=lambda d: -p_d[d])[:2]
        resto = [d for d in ds if d not in top2]
        s2 = sum(p_d[d] for d in resto) / sum(n_u[d] for d in resto)
    ic = AG.ic_dias([ev_d[d] for d in ds])
    cost = float((Ug.q * Ug.L).sum()) if len(Ug) else 0.0
    return dict(dias=ds, lados_U=nl, lados_armados=len(Sd), p_armar=(len(Sd) / nl if nl else None), rell=int(len(Uc)), p_rell_armado=(len(Uc) / len(Sd) if Sd else None),
                ev_inc=(float(pr.sum()) / nl if nl else None), ev_inc_d1=(float(p1.sum()) / nl if nl else None), ev_inc_sin_fee=(float(p0.sum()) / nl if nl else None),
                ev_rell_eur=(float(pr.sum()) / cost if cost > 0 else None), pnl=(float(pr.sum()) if nl else None), estado=('OK' if nl else 'MISSING'), ev_por_dia=ev_d, pnl_por_dia=p_d, ic90=[ic[1], ic[2]], n_dias=len(ds), sin2=s2,
                dias_pos=sum(1 for d in ds if ev_d[d] > 0), as_mkb1_st=AV.as_media(Uc, 'mkb1', True), as_mkm1_st=AV.as_media(Uc, 'mkm1', True), rell_dia=(len(Uc) / len(ds) if ds else None))


def as_emparejado(Ux, U0, c, dias):
    """AS (mkb1 sin tick, EUR-pond.) de celda y P0 sobre los lados con relleno en AMBAS (mismos lados)."""
    key = lambda D: set(zip(D.dia, D.mid.astype(str), D.lado))
    a = Ux[(Ux.coin == c) & Ux.dia.isin(dias)] if len(Ux) else Ux
    b = U0[(U0.coin == c) & U0.dia.isin(dias)] if len(U0) else U0
    comun = key(a) & key(b) if len(a) and len(b) else set()
    if not comun:
        return dict(n=0, celda=None, p0=None)
    fa = a[[k in comun for k in key_list(a)]]
    fb = b[[k in comun for k in key_list(b)]]
    return dict(n=len(comun), celda=AV.as_media(fa, 'mkb1', True), p0=AV.as_media(fb, 'mkb1', True))


def key_list(D):
    return list(zip(D.dia, D.mid.astype(str), D.lado))


# ---------------------------------------------------------------- max-statistic ALINEADO POR FECHA
def max_stat_fecha(fam):
    """fam = {celda: {fecha: delta}} de UNA moneda. Permutacion de signos por bloque-FECHA, el MISMO vector de signos para todas las celdas (enumeracion exacta 2^n).
    Aborta (A3) si las celdas no tienen exactamente las mismas fechas. Familia efectiva sin duplicados (mismo vector => cuenta una vez). p_min = 1/2^n."""
    if not fam:
        return {}
    ref = sorted(next(iter(fam.values())).keys())
    mot = [f'A3 max_stat: {k} fechas {sorted(v)} != {ref}' for k, v in fam.items() if sorted(v) != ref]
    if mot:
        aborta(mot)
    n = len(ref)
    if n < 2:
        return {k: dict(t=None, p_max_stat=None, n_dias=n, motivo='n_dias<2') for k in fam}
    claves = sorted(fam, key=lambda k: (0 if k.endswith('_sup') else 1, k))
    vistos, efect, dup = {}, [], {}
    for k in claves:
        sig = tuple(round(float(fam[k][d]), 12) for d in ref)
        if sig in vistos:
            dup[k] = vistos[sig]
        else:
            vistos[sig] = k
            efect.append(k)
    X = np.array([[float(fam[k][d]) for d in ref] for k in efect])
    sg = np.array(list(itertools.product((-1.0, 1.0), repeat=n)))

    def tt(M):
        m = M.mean(-1)
        s = M.std(-1, ddof=1)
        with np.errstate(divide='ignore', invalid='ignore'):
            return np.where(s > 0, m / (s / np.sqrt(n)), 0.0)
    t_obs = tt(X)
    mx = tt(sg[:, None, :] * X[None, :, :]).max(axis=1)
    out = {}
    for i, k in enumerate(efect):
        out[k] = dict(t=float(t_obs[i]), p_max_stat=float((mx >= t_obs[i] - 1e-12).mean()), n_dias=n, fechas=ref, n_perm=len(sg), p_min_alcanzable=1.0 / len(sg), m_efectiva=len(efect))
    for k, k0 in dup.items():
        out[k] = dict(out[k0], duplicada_de=k0)
    return out


# ---------------------------------------------------------------- placebo
def placebo(nombre, prefijo, datos, dias, reg, Ustar_extra):
    """Semillas PREFIJO1..N (s0 = identidad). Solo cuentan semillas COMPLETAS (todos los dias requeridos). p = (1 + #{placebo >= real}) / (N + 1)."""
    seeds = {}
    for p in sorted(glob.glob(FA.F4 + f'motor/{prefijo}*')):
        m = re.match(re.escape(prefijo) + r'(\d+)$', os.path.basename(p))
        if m:
            seeds[int(m.group(1))] = os.path.basename(p)
    res = dict(prefijo=prefijo, semillas_encontradas=sorted(seeds), completas=[], incompletas={}, identidad_s0='NO_VERIFICADA')
    cargadas = {}
    pr = dict(datos[nombre]['pol'] or {}); pr.pop('shift', None)
    for i, nm in sorted(seeds.items()):
        x = carga_real(nm, dir_celda(nm, reg), dias)
        j0 = next((j for j in x['cfg'].values() if j is not None), None)
        ps = dict(politica(j0) or {}); ps.pop('shift', None)
        if ps != pr or (j0 or {}).get('cfg', {}).get('up') != datos[nombre].get('up'):
            aborta([f'A2 semilla {nm}: politica/up distinta de {nombre} (el placebo solo puede cambiar el desplazamiento)'])
        falt = {c: [d for d in dias_req(dias, c) if d not in {k[0] for k in x['K'] if k[1] == c}] for c in MON}
        if i == 0:
            res['identidad_s0'] = identidad(datos[nombre]['dir'], x['dir'], sorted({k[0] for k in x['K']}))
            if res['identidad_s0'] == 'FALLA':
                aborta([f'A5 identidad s0 de {prefijo} vs {nombre} NO es bit a bit: maquinaria de placebo rota'])
            continue
        if any(falt.values()):
            res['incompletas'][nm] = {c: v for c, v in falt.items() if v}
            continue
        cargadas[nm] = x
        res['completas'].append(nm)
        for k in x['K']:
            Ustar_extra.setdefault(k[1], set()).add(k)
    return res, cargadas


def identidad(d_real, d_s0, dias_s0):
    if not dias_s0:
        return 'NO_VERIFICADA'
    for d in dias_s0:
        a = sorted(glob.glob(d_real + f'ordenes_*_{d}.pkl'))
        b = sorted(glob.glob(d_s0 + f'ordenes_*_{d}.pkl'))
        if len(a) != 1 or len(b) != 1:
            return 'NO_VERIFICADA'
        try:
            pd.testing.assert_frame_equal(pd.read_pickle(a[0]), pd.read_pickle(b[0]), check_exact=True)
        except AssertionError:
            return 'FALLA'
    return 'BIT_A_BIT ' + ','.join(dias_s0)


# ---------------------------------------------------------------- principal
def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--celdas', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--md', default='')
    ap.add_argument('--dias', default=','.join(DISENO + EVAL))
    ap.add_argument('--modo', choices=('explora', 'decide'), default='decide')
    ap.add_argument('--placebo', action='append', default=[])
    ap.add_argument('--posthoc', action='store_true')
    a = ap.parse_args(argv)
    dias = [d for d in a.dias.split(',') if d]
    if any(d >= '2026-11-29' for d in dias):
        aborta(['dias >= 29-N CIEGOS (prereg F7): rechazados'])
    tr_dev, tr_eval = [d for d in dias if d in DISENO], [d for d in dias if d in EVAL]
    if a.modo == 'decide' and (not tr_dev or not tr_eval):
        aborta(['A4 modo decide exige dias de DISENO y de EVALUACION (regla (a) del PREREG)'])
    reg = FA.registra()
    pedidas = [c for c in a.celdas.split(',') if c and c != 'P0']
    datos = {'P0': carga_real((P0_CELDA or 'P0'), (dir_celda(P0_CELDA, reg) if P0_CELDA else reg['P0']), dias)}      # la cache de unidades se indexa por el NOMBRE: P0C8 no debe leer la cache del P0 historico
    for nom in [c for c in pedidas if not RX_PSEUDO.match(c)]:
        datos[nom] = carga_real(nom, dir_celda(nom, reg), dias)
    for nom in [c for c in pedidas if RX_PSEUDO.match(c)]:
        m = RX_PSEUDO.match(nom)
        if m.group('base') not in datos:
            aborta([f'pseudo-celda {nom}: su base {m.group("base")} no esta declarada en --celdas'])
        datos[nom] = carga_pseudo(nom, datos[m.group('base')], m.group('tag'), m.group('h'), dias)
    comprueba_dias(datos, dias)
    comprueba_manifiesto(datos, dias)
    for nom, x in datos.items():
        if x.get('pseudo'):
            b = datos[RX_PSEUDO.match(nom).group('base')]
            x['pol'], x['up'] = b['pol'], b['up']
    plc, Ux = {}, {}
    for spec in a.placebo:
        cel, pref = spec.split('=', 1)
        if cel not in datos:
            aborta([f'--placebo {spec}: celda no declarada'])
        plc[cel] = placebo(cel, pref, datos, dias, reg, Ux)
    Ustar = universo(datos)
    for c, ks in Ux.items():
        Ustar[c] |= ks
    res = dict(job='F7_agrega_v2', modo=a.modo, dias=dias, dias_por_moneda={c: dias_req(dias, c) for c in MON}, celdas=sorted(datos), U_star={c: len(v) for c, v in Ustar.items()},
               lados_P0={c: sum(1 for k in datos['P0']['K'] if k[1] == c) for c in MON},
               manifiesto=dict(f7_agrega_v2=sha_fich(os.path.abspath(__file__)), f7_agrega=sha_fich(FA.__file__), agrega=sha_fich(AG.__file__), agrega_v=sha_fich(AV.__file__), bk_fee=sha_fich(AG.BKFEE.__file__), fee_fecha=AG.BKFEE.fuente_fecha()),
               p0_celda=(P0_CELDA or 'E3_F3_historico'), metricas={}, emparejado_P0={}, max_stat={}, posthoc={}, placebo={}, elegibilidad={}, ganadora={})
    # 1) metricas (U* fijo) por celda x moneda x tramo
    for nom, x in datos.items():
        r = {}
        for c in MON:
            dc = dias_req(dias, c)
            r[c] = dict(todos=metrica(x['U'], x['K'], Ustar[c], c, dc), diseno=metrica(x['U'], x['K'], Ustar[c], c, [d for d in dc if d in tr_dev]),
                        eval=metrica(x['U'], x['K'], Ustar[c], c, [d for d in dc if d in tr_eval]), piezas=piezas(x.get('pol'), (x.get('pseudo') or (None,))[0]), up=x.get('up'))
        res['metricas'][nom] = r
    # 2) emparejado vs P0 por FECHA (mismo U*) + max-stat alineado por fecha
    fam = {c: {} for c in MON}
    for nom in datos:
        if nom == 'P0':
            continue
        e = {}
        for c in MON:
            mx_, m0 = res['metricas'][nom][c]['todos'], res['metricas']['P0'][c]['todos']
            dd = {d: mx_['ev_por_dia'][d] - m0['ev_por_dia'][d] for d in mx_['ev_por_dia'] if d in m0['ev_por_dia']}
            ap_ = as_emparejado(datos[nom]['U'], datos['P0']['U'], c, dias_req(dias, c))
            e[c] = dict(d_ev_inc=resta(mx_['ev_inc'], m0['ev_inc']), d_pnl=resta(mx_['pnl'], m0['pnl']), d_ev_por_fecha=dd, dias_pos=sum(1 for v in dd.values() if v > 0), as_emparejado=ap_,
                        d_as_mkb1_st=(None if ap_['celda'] is None or ap_['p0'] is None else ap_['celda'] - ap_['p0']))
            fam[c][nom] = dd
        res['emparejado_P0'][nom] = e
    for c in MON:
        res['max_stat'][c] = max_stat_fecha(fam[c])
    # 3) placebo (d_ev vs P0 en U*)
    for cel, (info, seeds) in plc.items():
        out = dict(info)
        for c in MON:
            dc = dias_req(dias, c)
            m0 = metrica(datos['P0']['U'], datos['P0']['K'], Ustar[c], c, dc)
            real = resta(metrica(datos[cel]['U'], datos[cel]['K'], Ustar[c], c, dc)['ev_inc'], m0['ev_inc'])
            pl = [] if real is None else [d for d in (resta(metrica(s['U'], s['K'], Ustar[c], c, dc)['ev_inc'], m0['ev_inc']) for s in seeds.values()) if d is not None]
            N = len(pl)
            out[c] = dict(d_ev_real=real, d_ev_placebo=pl, n=N, p=((1 + sum(1 for v in pl if v >= real - 1e-12)) / (N + 1) if N else None), p_min=(1.0 / (N + 1) if N else None),
                          potencia=bool(N and 1.0 / (N + 1) <= ALPHA and info['identidad_s0'].startswith('BIT_A_BIT')))
        res['placebo'][cel] = out
    # 4) posthoc (solo explora): F x banda y R1/R2 sobre U* fijo = HIPOTESIS (exigen re-simulacion exacta o filtro exacto antes de ser candidatas)
    if a.posthoc:
        if a.modo == 'decide':
            aborta(['--posthoc solo en modo explora (los filtros a posteriori no son candidatas sin re-simulacion exacta)'])
        for nom, x in datos.items():
            if x.get('pseudo') or not len(x['R']):
                continue
            f5m = FA.f5_mapa(x['dir'], dias)
            mapa = FA.regimen_r1(x['R'])
            thr = {}
            for c in MON:
                v = [mapa[(d, c)][1] for d in DISENO if (d, c) in mapa]
                v = np.concatenate(v) if v else np.array([])
                v = v[np.isfinite(v)]
                thr[c] = float(np.median(v)) if len(v) else np.nan
            combos = [(f'{f}|{b}', (f, b, None)) for f in FA.FS for b in FA.BANDAS if not (f == 'ninguno' and b == 'vigente')]
            combos += [('R1_calma', ('ninguno', 'vigente', ('R1', thr, mapa, 'calma'))), ('R1_toxico', ('ninguno', 'vigente', ('R1', thr, mapa, 'toxico'))),
                       ('R2_us', ('ninguno', 'vigente', ('R2', 'us'))), ('R2_resto', ('ninguno', 'vigente', ('R2', 'resto')))]
            r = {}
            for nm, (f, b, rg) in combos:
                Uf, Sf = FA.filtra(x['U'], x['R'], f, b, f5m, rg)
                Sf = {k for k in Sf if (k[1], k[0]) not in MK.PARTIAL}
                r[nm] = {c: dict(todos=metrica(Uf, Sf, Ustar[c], c, dias_req(dias, c)), diseno=metrica(Uf, Sf, Ustar[c], c, [d for d in dias_req(dias, c) if d in tr_dev]),
                                 eval=metrica(Uf, Sf, Ustar[c], c, [d for d in dias_req(dias, c) if d in tr_eval])) for c in MON}
            res['posthoc'][nom] = dict(umbral_r1_diseno=thr, combos=r, familia=len(combos))
    # 5) elegibilidad y ganadora (solo decide; C.4 a-e)
    if a.modo == 'decide':
        for c in MON:
            el = {}
            m0 = res['metricas']['P0'][c]
            if m0['todos']['estado'] == 'MISSING':      # moneda sin ningun dia valido: ni elegibilidad ni ganadora, las demas monedas siguen
                res['ganadora'][c], res['elegibilidad'][c] = dict(celda=None, estado='MISSING', pnl=None), el
                continue
            for nom in datos:
                if nom == 'P0' or datos[nom].get('up') == 'vigente_inf':
                    continue
                m = res['metricas'][nom][c]
                ea = (m['diseno']['ev_inc'] or 0) > 0 and (m['eval']['ev_inc'] or 0) > 0
                eb = None if m['todos']['sin2'] is None else m['todos']['sin2'] >= 0
                ap_ = res['emparejado_P0'][nom][c]['as_emparejado']
                if ap_['n'] >= 20 and ap_['celda'] is not None and ap_['p0'] is not None:
                    ec = ap_['celda'] >= ap_['p0']
                else:                                          # pocos lados comunes: AS de rellenos propios; dato ausente => NO pasa (fail-closed)
                    a1, a0 = m['todos']['as_mkb1_st'], m0['todos']['as_mkb1_st']
                    ec = a1 is not None and a0 is not None and a1 >= a0
                el[nom] = dict(a=ea, b=eb, c=bool(ec), pnl=m['todos']['pnl'], ev_inc=m['todos']['ev_inc'], piezas=m['piezas'])
            cand = [k for k, v in el.items() if v['a'] and v['b'] and v['c']]
            tabla = cand if cand else sorted(el, key=lambda k: -el[k]['pnl'])[:1]
            gem = comprueba_gemelas(tabla, datos, c)
            for nom in tabla:
                tw = gem[nom]
                el[nom]['gemela_inf'] = tw
                el[nom]['d'] = (res['metricas'][tw][c]['todos']['ev_inc'] or -1) >= 0
                pl = res['placebo'].get(nom, {}).get(c)
                el[nom]['e'] = 'SIN_PLACEBO' if pl is None else ('SIN_POTENCIA' if not pl['potencia'] else ('PASA' if pl['p'] <= ALPHA else 'FALLA'))
            final = [k for k in cand if el[k].get('d') and el[k].get('e') != 'FALLA']
            g = None
            if final:
                best = max(final, key=lambda k: el[k]['pnl'])
                cerca = [k for k in final if el[k]['pnl'] >= el[best]['pnl'] - 0.05 * abs(el[best]['pnl'])]
                g = min(cerca, key=lambda k: (el[k]['piezas'], -el[k]['pnl']))
                seg = sorted([k for k in el if k != g], key=lambda k: -el[k]['pnl'])
                res['ganadora'][c] = dict(celda=g, estado=('PROVISIONAL' if el[g]['e'] != 'PASA' else 'PASA_EN_MUESTRA'), ev_inc=el[g]['ev_inc'], pnl=el[g]['pnl'],
                                          ev_inc_segunda=(el[seg[0]]['ev_inc'] if seg else None), segunda=(seg[0] if seg else None), xrp_informativa=(c == 'xrp'),
                                          nota='EVAL consumida: solo la confirmacion ciega >=29-N (FREEZE previo, >=5 dias/moneda) confirma')
            else:
                b = tabla[0] if tabla else None
                res['ganadora'][c] = dict(celda=None, estado='NO_EV>0_DEFENDIBLE', mejor_por_pnl=b, pnl=(el[b]['pnl'] if b else None))
            res['elegibilidad'][c] = el
    json.dump(res, open(a.out + '.tmp', 'w'), indent=1, default=lambda o: None if o != o else str(o))
    os.replace(a.out + '.tmp', a.out)
    txt = tabla_txt(res)
    if a.md:
        open(a.md + '.tmp', 'w').write(txt)
        os.replace(a.md + '.tmp', a.md)
    print(txt)
    return res


def comprueba_gemelas(nombres, datos, c):
    """A4: toda celda de la tabla de ganadora exige su gemela vigente_inf (misma politica, mismo post-paso) declarada y completa; si falta => ABORTA."""
    gem = {n: gemela_inf(n, datos) for n in nombres}
    mot = [f'A4 {n}|{c}: falta gemela vigente_inf (declarar la celda con F4_UP=vigente_inf y la misma politica)' for n, g in gem.items() if g is None]
    if mot:
        aborta(mot)
    return gem


def gemela_inf(nom, datos):
    x = datos[nom]
    if x.get('up') != 'vigente_sup' or x.get('pol') is None:
        return None
    for k, y in datos.items():
        if k != nom and y.get('up') == 'vigente_inf' and y.get('pol') == x['pol'] and y.get('pseudo') == x.get('pseudo'):
            return k
    return None


def f_(v, s='%+.3f'):
    return 'NA' if v is None or v != v else s % v


def tabla_txt(res):
    L = []
    ban = 'EXPLORATORIO - SIN ELEGIBILIDAD NI GANADORA' if res['modo'] == 'explora' else 'DECIDE (C.4 a-e; EVAL consumida => ganadora solo PROVISIONAL hasta confirmacion ciega >=29-N)'
    L.append(f"# F7 agrega v2 - {ban}")
    L.append(f"Dias por moneda (comunes a TODAS las celdas, si no ABORTA): {res['dias_por_moneda']}")
    L.append(f"Denominador FIJO U* (lados): {res['U_star']} | lados armados P0: {res['lados_P0']}")
    for c in MON:
        L.append(f'==== {c.upper()} ====')
        L.append('celda | piezas | up | EV_inc DEV | EVAL | todos [IC90 dias] | sin2 | d+ | PnL | P(armar) | rell/d | EV|rell EUR | AS1 st | dEV vs P0 por fecha | p_maxstat(n)')
        for nom in res['celdas']:
            m = res['metricas'][nom][c]
            t = m['todos']
            e = res['emparejado_P0'].get(nom, {}).get(c)
            ms = res['max_stat'][c].get(nom, {})
            dd = ' '.join(f'{d[5:]}:{f_(v)}' for d, v in sorted(e['d_ev_por_fecha'].items())) if e else '-'
            L.append(f"{nom} | {m['piezas']} | {m['up']} | {f_(m['diseno']['ev_inc'])} | {f_(m['eval']['ev_inc'])} | {f_(t['ev_inc'])} [{f_(t['ic90'][0])};{f_(t['ic90'][1])}] | {f_(t['sin2'])} | "
                     f"{t['dias_pos']}/{t['n_dias']} | {f_(t['pnl'], '%+.1f')} | {f_(t['p_armar'], '%.3f')} | {f_(t['rell_dia'], '%.1f')} | {f_(t['ev_rell_eur'])} | {f_(t['as_mkb1_st'])} | {dd} | "
                     f"{f_(ms.get('p_max_stat'), '%.3f')}({ms.get('n_dias', '-')})")
        if res['posthoc']:
            L.append(f'-- posthoc (HIPOTESIS; familia {sum(v["familia"] for v in res["posthoc"].values())} combos x 3 monedas; exigen re-simulacion/filtro exacto) --')
            for nom, v in res['posthoc'].items():
                for nm, cc in v['combos'].items():
                    m = cc[c]
                    L.append(f"{nom}::{nm} | DEV {f_(m['diseno']['ev_inc'])} | EVAL {f_(m['eval']['ev_inc'])} | todos {f_(m['todos']['ev_inc'])} [{f_(m['todos']['ic90'][0])};{f_(m['todos']['ic90'][1])}] | sin2 {f_(m['todos']['sin2'])} | PnL {f_(m['todos']['pnl'], '%+.1f')} | rell {m['todos']['rell']}")
        for cel, p in res['placebo'].items():
            q = p.get(c, {})
            L.append(f"placebo {cel}: N={q.get('n')} p={f_(q.get('p'), '%.3f')} p_min={f_(q.get('p_min'), '%.3f')} potencia={q.get('potencia')} identidad_s0={p.get('identidad_s0')} incompletas={list(p.get('incompletas', {}))}")
        if res['modo'] == 'decide':
            L.append(f"elegibilidad: {json.dumps(res['elegibilidad'].get(c), default=str)}")
            L.append(f"GANADORA {c}: {json.dumps(res['ganadora'].get(c), default=str)}")
    L.append(f"manifiesto: {json.dumps(res['manifiesto'])}")
    return '\n'.join(L) + '\n'


if __name__ == '__main__':
    main()
