#!/usr/bin/env python3
"""f7_bc.py (engineer 2-Dic; ENMIENDA 1 de 2-Dic noche: ver REGLA_BC_ENMIENDA1_2dic.json y Z/ENGINEER_ENMIENDA_BC_2dic.md) -- logica B/C de la TANDA2 COMPLETA con la regla SELLADA (tanda2/TOTAL/REGLA_BC_SELLADA_2dic.json, sha256 en .sha256; este modulo se NIEGA a operar si no coincide: fail-closed).
No decide ni promociona: ordena, construye colas (B solo DISENO 16/17/25-N; C = EVAL + gemela INF de finalistas) y calcula la puerta de calibracion. Solo funciones puras + CLI; la simulacion la hace f7_orq_v2.
Datos de entrada: tanda2/TOTAL/B/agg/{coin}_{dia}.json = salidas de f7_agrega_moneda (modo explora --posthoc) de UN dia (n=1: ic90 sin informacion, pnl/AS validos). missing != 0: dia-moneda ausente => no cuenta."""
import hashlib
import json
import math
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import f7_cobertura as CO  # noqa: E402
import f7_cribado as CR  # noqa: E402

Z = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/'
W = Z + 'tanda2/TOTAL/'
REGLA = W + 'REGLA_BC_SELLADA_2dic.json'
DEV = ('2026-11-16', '2026-11-17', '2026-11-25')
EVAL = ('2026-11-26', '2026-11-27', '2026-11-28')
MON = ('eth', 'sol', 'xrp')
FS, BANDAS_APROX = ('F1', 'F3', 'ninguno'), ('vigente', 'L030', 'G0')


PARIDAD_ENV = ('F7_MAX_VIVAS=8', 'F7_SLUG_CAP=1', 'F7_BANDA_EJEC=1')   # paridad con el ejecutor real (cupo del micro-real firmado b_k_microreal_config_30nov_v2.json = 8; tope por slug experimento_maker_h47.py:1243). 16-N K30: ordenes bit a bit iguales con y sin estas variables


def con_paridad(lineas):
    """Anade el entorno de paridad real a cada linea de cola (B, C, P0C8 y, tras la ENMIENDA D3, tambien A1/A2 via f7_cribado.con_c8)."""
    return [l + ''.join(' ' + e for e in PARIDAD_ENV if e not in l.split()) for l in lineas if l.strip()]


class BCError(SystemExit):
    pass


def sello(path=REGLA):
    """Fail-closed: el sha256 del fichero de regla debe ser el sellado."""
    h = hashlib.sha256(open(path, 'rb').read()).hexdigest()
    esperado = open(path + '.sha256').read().split()[0]
    if h != esperado:
        raise BCError(f'BLOCKED: regla B/C no coincide con su sello ({h} != {esperado})')
    sello_enmienda()
    return h, json.load(open(path))


ENMIENDA = W + 'REGLA_BC_ENMIENDA1_2dic.json'
CODIGO_SELLADO = ('f7_bc.py', 'f7_cribado.py', 'f7_agrega_moneda.py', 'f7_cartera.py', 'lanza_total_v2.sh', 'f7_agrega_v2.py', 'f7_cobertura.py', 'f7_frec_k6r_v6.py', 'f7_runner_v6.py', 'f7_banda_ejec.py')


def sello_enmienda(path=ENMIENDA, base=AQUI):
    """ENMIENDA 1 (Javi 2-Dic noche): fail-closed si falta, si el sha256 del JSON no coincide con su .sha256 o si CUALQUIERA de los ficheros de codigo sellados (incluido este) cambio. Devuelve el sha256 del JSON."""
    try:
        h = hashlib.sha256(open(path, 'rb').read()).hexdigest(); esperado = open(path + '.sha256').read().split()[0]; j = json.load(open(path))
    except OSError as e:
        raise BCError(f'BLOCKED: enmienda 1 ausente ({e})')
    if h != esperado:
        raise BCError(f'BLOCKED: enmienda 1 no coincide con su sello ({h} != {esperado})')
    for f, sha in (j.get('sha256_codigo') or {}).items():
        real = hashlib.sha256(open(os.path.join(base, f), 'rb').read()).hexdigest() if os.path.exists(os.path.join(base, f)) else None
        if real != sha:
            raise BCError(f'BLOCKED: codigo sellado {f} cambio ({real} != {sha}): enmienda invalida')
    if set(j.get('sha256_codigo') or {}) != set(CODIGO_SELLADO):
        raise BCError('BLOCKED: la lista de ficheros sellados de la enmienda no es la esperada')
    return h


# ---------------------------------------------------------------- lectura de salidas del agregador
def lee_dia(res, coin):
    """-> {celda: {combo|None: dict(pnl, lados_U, ev_inc, as_st, d_as)}} de UN dia-moneda. combo=None = celda exacta (d_as = AS emparejado vs P0 en los MISMOS lados); combo='F1|G0' = cribado a posteriori
    (d_as_aprox = as_mkb1_st(combo) - as_mkb1_st(P0))."""
    out = {}
    p0 = res['metricas']['P0'][coin]['todos']; as0 = p0.get('as_mkb1_st')
    for nom, mc in res['metricas'].items():
        if nom == 'P0':
            continue
        t = mc[coin]['todos']
        if not t or not t.get('n_dias') or t.get('lados_U') in (None, 0):
            continue
        ap = (res['emparejado_P0'][nom][coin].get('as_emparejado') or {})
        d_as = None if ap.get('celda') is None or ap.get('p0') is None else ap['celda'] - ap['p0']
        out.setdefault(nom, {})[None] = dict(pnl=t['pnl'], lados_U=t['lados_U'], ev_inc=t['ev_inc'], d_as=d_as)
    for nom, v in (res.get('posthoc') or {}).items():
        for combo, porc in v['combos'].items():
            if nom not in out:
                continue
            t = porc[coin]['todos']
            if not t or not t.get('n_dias') or t.get('lados_U') in (None, 0):
                continue
            d_as = None if t.get('as_mkb1_st') is None or as0 is None else t['as_mkb1_st'] - as0
            out[nom][combo] = dict(pnl=t['pnl'], lados_U=t['lados_U'], ev_inc=t['ev_inc'], d_as=d_as)
    return out


def tabla(por_dia):
    """por_dia: {(coin, dia): salida del agregador | None}. -> {coin: {(celda, combo): {dia: registro}}}. Dia-moneda ausente (None) no se imputa."""
    T = {c: {} for c in MON}
    for (c, d), res in por_dia.items():
        if res is None:
            continue
        for nom, dd in lee_dia(res, c).items():
            for combo, r in dd.items():
                T[c].setdefault((nom, combo), {})[d] = r
    return T


def resume(porday):
    """porday {dia: registro} -> dict agregado (pnl_dia, ev_inc ponderado por lados_U, d_as medio, dias con d_as>=0, n_dias)."""
    ds = sorted(porday)
    if not ds:
        return None
    pnl = sum(porday[d]['pnl'] for d in ds); nu = sum(porday[d]['lados_U'] for d in ds)
    das = [porday[d]['d_as'] for d in ds if porday[d]['d_as'] is not None]
    evd = [porday[d]['pnl'] / porday[d]['lados_U'] for d in ds if porday[d]['lados_U']]
    return dict(n_dias=len(ds), dias=ds, pnl_dia=pnl / len(ds), ev_inc=(pnl / nu if nu else None), d_as=(sum(das) / len(das) if das else None),
                dias_das_ge0=sum(1 for x in das if x >= 0), n_das=len(das), dias_ev_pos=sum(1 for x in evd if x > 0), n_ev=len(evd), lados_dia=nu / len(ds))


def viable_cribado(r):
    """ENMIENDA D2: pnl_dia>0 y ev_inc>=0 absoluto (por lado armado de U*, neto de fee real). La d_as YA NO FILTRA (Javi 2-Dic noche: nunca descartar una combinacion con mas EV por d_as frente a P0); se publica y desempata."""
    return bool(r and r['pnl_dia'] > 0 and r['ev_inc'] is not None and r['ev_inc'] >= 0)


def viable_final(r):
    """ENMIENDA D2 (B->C): pnl_dia>0, ev_inc>0 absoluto y signo positivo del EV por lado en >=2 de los 3 dias de DISENO (con 2 dias validos, p. ej. XRP: los 2; n_dias<2 => no). d_as no filtra (reportada)."""
    return bool(r and r['n_dias'] >= 2 and r['pnl_dia'] > 0 and r['ev_inc'] is not None and r['ev_inc'] > 0 and r.get('dias_ev_pos', 0) >= min(2, r['n_dias']))


# ---------------------------------------------------------------- clasificacion de piezas (que puede desplegar el ejecutor real)
CLASES = ('B_PURO', 'B_BANDA', 'DUP_SOLO_DESCARTE', 'NO_DESPLEGABLE_SIN_CODIGO', 'OTRA_ESTRATEGIA_G0_SIN_REPEGADO')


def clase_pieza(nom, combo=None, cfg=None):
    """Clasifica una celda/combinacion (Javi 2-Dic noche, matiz al PASO 0):
    B_PURO = DEEP_PEG top-k con repegado, una cara, solo piezas que bk_f7_config implementa (K_SEM, Calma, F, PCP G250/HOLD, W, K_DEEP);
    B_BANDA = B + banda G0 (variante.banda de bk_f7_config; el ejecutor la implementa como VETO en k_no_armar; simulada SOLO exacta con F7_BANDA_EJEC=1);
    DUP_SOLO_DESCARTE = F7_DUP (palanca global del simulador, no existe en el ejecutor; cota optimista: nunca finalista);
    NO_DESPLEGABLE_SIN_CODIGO = gatillos PA/G3, pseudo-celdas DEEPC (pieza_p1v_deep), filtros R1/R2 (franja, ranura `filtros`) : ranuras RESERVADAS o ausentes del ejecutor;
    OTRA_ESTRATEGIA_G0_SIN_REPEGADO = escalera fija L 0,10-0,19 sin repegado (G0 del motor de 17-Nov): NO existe en F7; si se propone va aparte, DESPUES de B."""
    if '+DEEPC' in nom or '+REPEG' in nom or (combo and str(combo).startswith(('R1', 'R2'))):
        return 'NO_DESPLEGABLE_SIN_CODIGO'
    f = tuple(cfg['familia']) if (cfg and cfg.get('familia')) else parse_celda(nom)[0]
    if f is not None and f[2] in ('PA', 'G3'):
        return 'NO_DESPLEGABLE_SIN_CODIGO'
    dup = bool(cfg and cfg.get('dup')) or nom.endswith('_dup1') or combo == 'DUP'
    if dup:
        return 'DUP_SOLO_DESCARTE'
    banda = (cfg or {}).get('banda') if cfg else None
    if banda is None and combo and '|' in str(combo):
        banda = str(combo).split('|')[1]
    if banda is None and '_G0_' in nom:
        banda = 'G0'
    return 'B_BANDA' if banda == 'G0' else 'B_PURO'


def _orden(r):
    return (-round(r['pnl_dia'], 9), -(r['d_as'] if r['d_as'] is not None else -9), r.get('piezas', 0), r['celda'])


# ---------------------------------------------------------------- A2 -> B
def parse_celda(nom):
    """'W1_..._kdA' -> (familia, kd_rot|None); nombres EXISTENTES de tanda1 se mapean a su familia."""
    kd = None
    base = nom[:-len(CR.SUF_C8)] if nom.endswith(CR.SUF_C8) else nom
    nom = base
    for j, suf in enumerate('AB'):
        if nom.endswith('_kd' + suf):
            base, kd = nom[:-len('_kd' + suf)], CO.KD_ROT[j]
    f = CR.familia_de_nombre().get(base)
    return f, kd


TOP_B, MARGEN_EV, CAP_B_MONEDA = 10, 0.005, 14       # ENMIENDA F1/G0: top-10 por moneda O toda celda dentro del margen |dEV| < 0,005 EUR/lado del mejor (tope 14); siempre las mejores F1 y G0 (diversidad)


def candidatas_b(T, top=TOP_B, solo_dev=True, margen=MARGEN_EV, cap=CAP_B_MONEDA):
    """ENMIENDA de la regla A2->B. -> (cfgs [dict], traza). Por moneda: de las combinaciones F/banda a posteriori VIABLES (cribado D2: pnl_dia>0, ev_inc>=0; la AS no filtra) de familias DESPLEGABLES (sin PA/G3), ordenadas por pnl_dia:
    el top-`top`, mas toda dentro de `margen` EUR/lado de ev_inc del mejor (la aproximacion por filtrado no incluye las ordenes de reemplazo: dentro de ese margen NO ordena), con tope `cap`; ademas SIEMPRE la mejor combinacion con F1 y la mejor con banda G0 (diversidad).
    Las 3 mejores por moneda llevan ademas la pieza DEEPC (post-paso, NO desplegable sin codigo). + 1 config DUP (mejor exacta viable; solo para descartar). Union deduplicada; cola ETH, SOL, XRP. Las combinaciones con banda G0 se re-simulan SIEMPRE exactas (ejecutor)."""
    cfgs, traza, vistos = [], {}, set()
    for c in MON:
        ap, ex = [], []
        for (nom, combo), pd_ in T[c].items():
            pd_ = {d: v for d, v in pd_.items() if (d in DEV or not solo_dev)}
            r = resume(pd_)
            if r is None:
                continue
            r.update(celda=nom, combo=combo, piezas=0)
            if clase_pieza(nom, combo) in ('NO_DESPLEGABLE_SIN_CODIGO',):
                continue
            if combo is None:
                if viable_cribado(r):
                    ex.append(r)
            elif '|' in str(combo) and viable_cribado(r) and combo.split('|')[0] in FS and combo.split('|')[1] in BANDAS_APROX:
                ap.append(r)
        ap = sorted(ap, key=_orden)
        sel = ap[:top]
        if ap:
            mejor = ap[0]['ev_inc']
            for r in ap[top:]:
                if len(sel) < cap and r['ev_inc'] is not None and mejor is not None and abs(r['ev_inc'] - mejor) < margen:
                    sel.append(r)
            for pred in (lambda r: r['combo'].split('|')[0] == 'F1', lambda r: r['combo'].split('|')[1] == 'G0'):
                if not any(pred(r) for r in sel):
                    k = next((r for r in ap if pred(r)), None)
                    if k is not None:
                        sel.append(k)
        sel = list(sel)
        for n_, r in enumerate(sel):
            r['deepc'] = n_ < 3
        if ex:
            sel.append(dict(sorted(ex, key=_orden)[0], combo='DUP', deepc=False))
        for r in sel:
            f, kd = parse_celda(r['celda'])
            if f is None:
                continue
            fb = (r['combo'].split('|') if r['combo'] not in (None, 'DUP') else ['ninguno', 'vigente'])
            cfg = dict(familia=list(f), f=fb[0], banda=fb[1], dup=int(r['combo'] == 'DUP'), kd=kd, celda_origen=r['celda'], combo=r['combo'], coin=c, deepc=bool(r.get('deepc')))
            cfg['etiqueta'] = 'B_' + r['celda'] + f"_{cfg['f']}_{cfg['banda']}_dup{cfg['dup']}"
            cfg['clase'] = clase_pieza(cfg['etiqueta'], r['combo'], cfg)
            traza.setdefault(c, []).append(dict(etiqueta=cfg['etiqueta'], pnl_dia_cribado=r['pnl_dia'], ev_inc_cribado=r['ev_inc'], d_as_cribado=r['d_as'], clase=cfg['clase']))
            if cfg['etiqueta'] not in vistos:
                vistos.add(cfg['etiqueta']); cfgs.append(cfg)
            else:                                                                           # misma etiqueta pedida por otra moneda: conserva deepc si alguna lo pide
                for x in cfgs:
                    if x['etiqueta'] == cfg['etiqueta']:
                        x['deepc'] = x['deepc'] or cfg['deepc']
    return cfgs, traza


def cola_b(cfgs):
    """B SOLO DISENO (correccion 1 del contrato de datos: la cola_b por defecto de f7_cribado usaba 6 dias incl. EVAL)."""
    return CR.cola_b([{k: c[k] for k in ('familia', 'f', 'banda', 'dup', 'kd', 'etiqueta')} | {'deepc': bool(c.get('deepc'))} for c in cfgs], dias=DEV)


# ---------------------------------------------------------------- calibracion (puerta automatica)
def _rangos(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]:
            j += 1
        for k in range(i, j + 1):
            r[o[k]] = (i + j) / 2.0 + 1
        i = j + 1
    return r


def spearman(a, b):
    if len(a) < 3 or len(a) != len(b):
        return None
    ra, rb = _rangos(a), _rangos(b); ma, mb = sum(ra) / len(ra), sum(rb) / len(rb)
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb)); da = math.sqrt(sum((x - ma) ** 2 for x in ra)); db = math.sqrt(sum((y - mb) ** 2 for y in rb))
    return None if da == 0 or db == 0 else num / (da * db)


def _sg(x):
    return (x > 0) - (x < 0)


def calibra(T_aprox, T_exacta, cfgs, regla, coin):
    """Parejas (config, dia DISENO) de B para `coin`: ev_inc aprox (posthoc de la celda origen) vs ev_inc exacta (celda B). -> dict(n, spearman, conc_ev, conc_das_cfg, pasa, motivo). Fail-closed: n<9 => no pasa."""
    c_ = regla['calibracion_puerta_automatica']; xs, ys, cs_ev, cs_das = [], [], [], []
    for cfg in [x for x in cfgs if x['coin'] == coin and x['combo'] not in (None, 'DUP')]:
        pa = T_aprox[coin].get((cfg['celda_origen'], cfg['combo']), {}); pe = T_exacta[coin].get((cfg['etiqueta'], None), {})
        dias = [d for d in DEV if d in pa and d in pe and pa[d]['ev_inc'] is not None and pe[d]['ev_inc'] is not None]
        for d in dias:
            xs.append(pa[d]['ev_inc']); ys.append(pe[d]['ev_inc']); cs_ev.append(_sg(pa[d]['ev_inc']) == _sg(pe[d]['ev_inc']))
        ra, re_ = resume({d: pa[d] for d in dias}), resume({d: pe[d] for d in dias})
        if ra and re_ and ra['d_as'] is not None and re_['d_as'] is not None:
            cs_das.append(_sg(ra['d_as']) == _sg(re_['d_as']))
    n = len(xs); rho = spearman(xs, ys); ce = (sum(cs_ev) / n) if n else None; cd = (sum(cs_das) / len(cs_das)) if cs_das else None
    pasa = bool(n >= 9 and rho is not None and rho >= c_['spearman_min'] and ce is not None and ce >= c_['concordancia_signo_ev_inc_min'] and cd is not None and cd >= c_['concordancia_signo_d_as_por_config_min'])
    motivo = 'OK' if pasa else ('n<9 parejas: cribado no calibrado' if n < 9 else 'umbral no cumplido: cribado no calibrado')
    return dict(coin=coin, n_parejas=n, n_cfg_das=len(cs_das), spearman=rho, conc_signo_ev_inc=ce, conc_signo_d_as_cfg=cd, pasa=pasa, motivo=motivo)


# ---------------------------------------------------------------- B -> C
def finalistas(T, cfgs, calib, regla=None):
    """ENMIENDA B->C: por moneda hasta 1 (ETH primero) = mejor pnl_dia EXACTO DISENO entre celdas exactas con viable_final (D2). La calibracion NO excluye exactas (tampoco las re-sims exactas de B): solo informa de si el cribado aproximado ordena.
    Nunca finalista: DUP (cota no ejecutable), gatillos PA/G3, pseudo-celdas DEEPC y filtros R1/R2 (no desplegables sin codigo; ver `candidatas_con_codigo`). Solo B_PURO y B_BANDA (desplegables con bk_f7_config).
    -> {coin: dict(celda, clase, ...) | None}. 'Sin finalista' no se rellena."""
    cfg_de = {c['etiqueta']: c for c in cfgs}; out = {}
    for c in MON:
        cand = []
        for (nom, combo), pd_ in T[c].items():
            if combo is not None:
                continue
            cl = clase_pieza(nom, None, cfg_de.get(nom))
            if cl not in ('B_PURO', 'B_BANDA'):
                continue
            r = resume({d: v for d, v in pd_.items() if d in DEV})
            if r is not None and viable_final(r):
                cand.append(dict(r, celda=nom, piezas=0, clase=cl, informativa=bool(r['n_dias'] < 3)))
        out[c] = sorted(cand, key=_orden)[0] if cand else None
    return out


def candidatas_con_codigo(T, top=5):
    """Candidatas que el ejecutor real NO puede desplegar sin codigo (NO finalistas; se publican para decidir si se implementan): pseudo-celdas DEEPC, filtros R1/R2 (franja) y gatillos PA/G3, con el codigo que haria falta.
    -> {coin: [dict(celda, combo, clase, pnl_dia, ev_inc, d_as, n_dias, codigo)]} (top por pnl_dia con pnl_dia>0)."""
    falta = dict(DEEPC='ranura `pieza_p1v_deep` (repegar a L-0,01 durante HOLD): implementar y validar en el ejecutor', R='ranura `filtros` (franja horaria/regimen): implementar el gate de hora', PA='gatillo precursor anticipado PA (0,7 bps/100 ms): bk_f7_config.pcp solo tiene G250', G3='gatillo G3 (umbral 3 bps): bk_f7_config.pcp solo tiene G250')
    out = {}
    for c in MON:
        rows = []
        for (nom, combo), pd_ in T[c].items():
            if clase_pieza(nom, combo) != 'NO_DESPLEGABLE_SIN_CODIGO':
                continue
            r = resume({d: v for d, v in pd_.items() if d in DEV})
            if r is None or not r['pnl_dia'] > 0:
                continue
            f, _ = parse_celda(nom)
            k = 'DEEPC' if '+DEEPC' in nom else ('R' if combo and str(combo).startswith(('R1', 'R2')) else (f[2] if f else '?'))
            rows.append(dict(celda=nom, combo=combo, clase='NO_DESPLEGABLE_SIN_CODIGO', pnl_dia=r['pnl_dia'], ev_inc=r['ev_inc'], d_as=r['d_as'], n_dias=r['n_dias'], codigo=falta.get(k, '?')))
        out[c] = sorted(rows, key=lambda x: -x['pnl_dia'])[:top]
    return out


def cartera_franja(T, coin):
    """Cartera por PARTICIONES disjuntas (franja US 13-21Z | resto) con f7_cartera.cartera_particiones (D2: maximiza EV, sin restriccion de AS; d_as agregada reportada): elige la celda de mayor EV en cada franja a partir de los combos R2_us/R2_resto de cada celda (DISENO).
    NO desplegable sin la ranura `filtros` del ejecutor: se publica como candidata con codigo. -> dict de cartera_particiones | None."""
    import f7_cartera as CA
    partes = {f'{coin}|us': [], f'{coin}|resto': []}
    for (nom, combo), pd_ in T[coin].items():
        if combo not in ('R2_us', 'R2_resto'):
            continue
        r = resume({d: v for d, v in pd_.items() if d in DEV})
        if r is None or r['d_as'] is None:
            continue
        partes[f"{coin}|{'us' if combo == 'R2_us' else 'resto'}"].append(dict(celda=nom + '|' + combo, pnl_dia=r['pnl_dia'], d_as=r['d_as'], coste=r['lados_dia'], ev_sin2=r['ev_inc']))
    if not all(partes.values()):
        return None
    return CA.cartera_particiones(partes)


def cola_c(fin, cfg_de_etiqueta=None):
    """C: por finalista EVAL 3 dias sup + gemela INF 6 dias. -> lineas de cola (la celda INF se llama <celda>_INF)."""
    L = []
    for c in MON:
        f = fin.get(c)
        if not f:
            continue
        nom = f['celda']
        if cfg_de_etiqueta and nom in cfg_de_etiqueta:
            base = CR.cola_b([{k: cfg_de_etiqueta[nom][k] for k in ('familia', 'f', 'banda', 'dup', 'kd', 'etiqueta')}], dias=DEV + EVAL)
        else:
            fam, kd = parse_celda(nom)
            base = CR.cola_b([dict(familia=list(fam), f='ninguno', banda='vigente', dup=0, kd=kd, etiqueta=nom)], dias=DEV + EVAL)
        for ln in base:
            p = ln.split(' ')
            if p[1] in EVAL:
                L.append(ln)
            L.append(ln.replace(p[0] + ' ', p[0] + '_INF ', 1).replace('F4_UP=vigente_sup', 'F4_UP=vigente_inf'))
    return L


def nombres(a2_cola=None, c8=True):
    """Celdas declarables en el agregador. ENMIENDA (D3): por defecto las celdas _c8 (80 familias de A1 con cupo 8 + las de A2 de su cola si existe); c8=False = las de A1 historico (cupo 5)."""
    if c8:
        N = [CO.nombre(f) + CR.SUF_C8 for f in CO.familias()]
    else:
        N = [CO.nombre(f) if f not in CO.EXISTENTES else CO.EXISTENTES[f] for f in CO.familias()]
    if a2_cola and os.path.exists(a2_cola):
        N += sorted({ln.split()[0] for ln in open(a2_cola) if ln.strip() and not ln.startswith('#')})
    return N


MOTOR = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/motor/'
P0_CELDA = 'P0C8'
P0_ENV = ('F7_KSEM=K6R',)


def cola_p0(dias=DEV + EVAL):
    """P0 re-simulado con el cupo de B/C (D3): politica del P0 historico E3/F3 (K6R tau=0 + Calma on, F ninguno: el "KX_ninguno_CALMA" de bk_frec_k6r_v2.py que produjo E3/F3; identidad ordenes bit a bit con E3 comprobada en cupo 5 el 16-N, banda vigente, sin PCP, re-arme por ack con W25, HYST 2/1) con cupo 8 + tope por slug + banda ejecutor. 6 dias."""
    return con_paridad([' '.join([P0_CELDA, d, '25'] + list(P0_ENV)) for d in dias])


def completa(celda, dias, motor=MOTOR):
    """True si motor/<celda>/*_inf/frec_<dia>.json existe para todos los dias (un dia-sim fallido no tumba la tanda: la celda se marca incompleta y se omite del agregado; missing != 0)."""
    import glob
    return all(any(os.path.getsize(f) > 0 for f in glob.glob(f'{motor}{celda}/*_inf/frec_{d}.json')) for d in dias)


def celdas_completas(cola, dias=DEV, motor=MOTOR):
    """-> (completas, incompletas) de las celdas de una cola (ficheros 'CELDA DIA W ENV...')."""
    cel = sorted({ln.split()[0] for ln in open(cola) if ln.strip() and not ln.startswith('#')})
    ok = [c for c in cel if completa(c, dias, motor)]
    return ok, [c for c in cel if c not in ok]


# ---------------------------------------------------------------- cartera CONJUNTA (una sola corrida con las monedas del portafolio)
PARIDAD_OK = AQUI + '/PARIDAD_POR_MONEDA_OK.json'
ARCHIVOS_PARIDAD = ('f7_porm.py', 'f7_frec_k6r_v5.py', 'f7_runner_v5.py')


def paridad_validada(path=PARIDAD_OK):
    """True solo si existe el sello de paridad (a identidad + b por moneda, escrito a mano tras pasar las pruebas) Y los sha de los ficheros v5 coinciden con los sellados (fail-closed: cualquier cambio del codigo invalida el sello)."""
    try:
        j = json.load(open(path))
        return bool(j.get('a_identidad') == 'PASS' and j.get('b_por_moneda') == 'PASS' and all(j.get('sha256', {}).get(f) == hashlib.sha256(open(os.path.join(AQUI, f), 'rb').read()).hexdigest() for f in ARCHIVOS_PARIDAD))
    except (OSError, ValueError, KeyError):
        return False


def config_por_moneda(fs, kdj):
    """fs = [(coin, familia, kd, (f, banda, dup))] -> dict esquema bk_f7_config (monedas, k_deep, por_moneda con la variante COMPLETA de cada moneda). Una familia con gatillo PA/G3 no existe en esa config => None."""
    por, mon = {}, []
    for c, (ks, ca, g, h, w), _, (f, banda, _d) in fs:
        if g not in ('G250', 'sinG'):
            return None
        mon.append(c)
        por[c] = dict(variante=dict(k_sem=ks, calma=ca, f=f, banda=banda), pcp=dict(g250=(g != 'sinG'), hold_ms=(int(h) if g != 'sinG' else 0)), rearme=dict(w=('w0' if w == 'W0' else 'congelado')))
    return dict(monedas=mon, k_deep={c: kdj[c] for c in mon}, por_moneda=por)


def conjunta(fin, cfg_de, paridad_ok=None, cfg_path=None):
    """Re-simulacion CONJUNTA de la cartera final = UNA corrida del motor con SOLO las monedas con finalista (F7_COINS) y UNA variante POR MONEDA (runner v5: f7_porm, config con el esquema de bk_f7_config; cupo, hilo y tope por slug
    COMPARTIDOS como en el ejecutor real). Antes solo admitia una variante global. DUP es una palanca global del sim (no existe en la config del ejecutor): si difiere entre monedas => 'CONJUNTA_NO_SIMULABLE'. Gatillos PA/G3 (no en la
    config del ejecutor): solo si TODAS las monedas comparten familia+F+banda+DUP (ruta v4 de siempre); mezclados => NO_SIMULABLE.
    `cartera_aditiva_no_validada` solo pasa a False si hay sello de paridad (identidad + por moneda) vigente (paridad_validada()); `paridad_ok` fuerza el valor en pruebas.
    -> dict(estado, ...); con estado 'SIMULABLE' lleva `etiqueta`, `coins`, `kd`, `lineas` (cola DEV+EVAL sup), `ruta` ('v5_por_moneda'|'v4_uniforme') y, en v5, `config`."""
    fs = []
    for c in MON:
        f = fin.get(c)
        if not f:
            continue
        nom = f['celda']
        if nom in cfg_de:
            x = cfg_de[nom]; fam, kd, fb = tuple(x['familia']), x['kd'], (x['f'], x['banda'], int(x['dup']))
        else:
            fam, kd = parse_celda(nom); fb = ('ninguno', 'vigente', 0)
        if fam is None:
            return dict(estado='CONJUNTA_NO_SIMULABLE', motivo=f'celda {nom} sin familia identificable')
        fs.append((c, fam, kd, fb))
    if len(fs) < 2:
        return dict(estado='NO_APLICA', motivo='menos de 2 finalistas: no hay cartera multi-moneda que simular conjuntamente')
    ok = paridad_validada() if paridad_ok is None else bool(paridad_ok)
    aditiva = not ok
    kdj = {c: int(((kd or {}).get(c)) or CO.KD_DEFECTO[c]) for c, _, kd, _ in fs}
    coins = [x[0] for x in fs]
    if len({x[3][2] for x in fs}) > 1:
        return dict(estado='CONJUNTA_NO_SIMULABLE', motivo='DUP distinto entre monedas: es una palanca global del simulador, no esta en la config del ejecutor (bk_f7_config)', finalistas={x[0]: dict(familia=list(x[1]), fbd=list(x[3])) for x in fs})
    uniforme = len({(x[1], x[3]) for x in fs}) == 1
    cfg = config_por_moneda(fs, kdj)
    if cfg is None:
        if not uniforme:
            return dict(estado='CONJUNTA_NO_SIMULABLE', motivo='gatillo PA/G3 con variantes distintas por moneda: la config del ejecutor solo tiene G250 (bk_f7_config.pcp)', finalistas={x[0]: dict(familia=list(x[1]), fbd=list(x[3])) for x in fs})
        fam, fb = fs[0][1], fs[0][3]                                                  # ruta v4 de siempre (PA/G3 global)
        etq = 'CONJ_' + CO.nombre(fam) + '_' + ''.join(coins) + '_kd' + ''.join(f'{c}{kdj[c]}' for c in coins) + f'_{fb[0]}_{fb[1]}_dup{fb[2]}'
        lin = CR.cola_b([dict(familia=list(fam), f=fb[0], banda=fb[1], dup=fb[2], kd=kdj, etiqueta=etq)], dias=DEV + EVAL)
        lin = con_paridad([l + ' F7_COINS=' + ','.join(coins) for l in lin])
        return dict(estado='SIMULABLE', ruta='v4_uniforme', etiqueta=etq, coins=coins, kd=kdj, lineas=lin, cartera_aditiva_no_validada=aditiva,
                    nota='misma familia en todas las monedas con gatillo PA/G3: ruta v4 (variante global); la corrida conjunta mide el ACOPLAMIENTO entre monedas')
    try:
        import f7_porm as PMX
        c_ok, _ef = PMX.valida_cfg(cfg)
    except SystemExit as e:
        return dict(estado='CONJUNTA_NO_SIMULABLE', motivo=f'config por moneda invalida: {e}')
    sha = hashlib.sha256(json.dumps(cfg, sort_keys=True).encode()).hexdigest()[:8]
    etq = 'CONJ_PM_' + ''.join(coins) + '_' + sha
    path = cfg_path or (W + 'C/conjunta_config.json')
    env = ['F7_KSEM=K6R30', 'F4_MODE=pcp', 'F4_UP=vigente_sup', 'F7_CFG_POR_MONEDA=' + path, 'F7_COINS=' + ','.join(coins)]
    lin = con_paridad([' '.join([etq, d, '0'] + env) for d in DEV + EVAL])
    lin = [l.replace(' F7_KSEM=K6R30', '') for l in lin]                                # F7_KSEM seria una 2.a fuente (la config manda): fuera
    return dict(estado='SIMULABLE', ruta='v5_por_moneda', etiqueta=etq, coins=coins, kd=kdj, lineas=lin, config=cfg, cfg_path=path, cartera_aditiva_no_validada=aditiva,
                nota='la corrida conjunta (runner v5, variante POR MONEDA como bk_por_moneda) mide el ACOPLAMIENTO entre monedas (hilo unico, cupo y tope por slug compartidos); cartera_aditiva_no_validada se baja SOLO con el sello PARIDAD_POR_MONEDA_OK.json vigente')


def compara_conjunta(coin, res_conj, etq_conj, etq_solo):
    """res_conj: salida de f7_agrega_moneda (explora) con celdas [conj, solo] de UNA moneda, 6 dias. -> acoplamiento por moneda (conj - solo): pnl_dia, ev_inc, rellenos/dia. Sin umbral inventado: se publica el delta."""
    m = res_conj['metricas']; a, b = m[etq_conj][coin]['todos'], m[etq_solo][coin]['todos']
    if not a or not b:
        return dict(coin=coin, estado='INSUFFICIENT', motivo='falta alguna celda')
    f = lambda t: dict(pnl_dia=t['pnl'] / t['n_dias'], ev_inc=t['ev_inc'], rell_dia=t['rell_dia'], n_dias=t['n_dias'])
    A, Bb = f(a), f(b)
    return dict(coin=coin, conjunta=A, sola=Bb, delta_pnl_dia=A['pnl_dia'] - Bb['pnl_dia'], delta_ev_inc=(None if A['ev_inc'] is None or Bb['ev_inc'] is None else A['ev_inc'] - Bb['ev_inc']))


# ---------------------------------------------------------------- cobertura REAL (solo cuenta lo que tiene metrica)
SIN_CALCULAR = (
    'K6 (ksem=K6: 720/moneda; solo prefijo exacto de K6R, sin derivar)', 'DUP=1 (1.440 nominales: solo cota optimista, nunca finalista; 1 variante exacta por moneda en B)', 'F3 (supuesto F3 == F1: 480 nominales sin metrica propia; se publica como supuesto)',
    'kdeep != firmado en familias fuera del top-N de A2', 'banda L030 (== vigente en el ejecutor, verificado en codigo: cuenta como vigente)', 'banda 0,16-0,19 (FREC_BANDA franja F, post-paso)', 'M30-X/R (salida a +30 s, post-paso)',
    'E7/E8 (margen corto, otros makers), E9 (HYST fijo 2/1 en run_f7_dia_v2.sh:20), E10, E11', 'P3, INV, placebo con potencia, Bybit, CXB60, BTC/BNB/DOGE/HYPE', 'gatillos PA/G3: simulados pero NO desplegables sin codigo (no finalistas)',
    'R1/R2 (franja US, regimen), DEEPC (F7_DEEP_V2): post-pasos sobre las celdas simuladas; DEEPC solo en B (3 mejores por moneda)')


def cobertura_real(simuladas, b_exactas=(), coins=MON, kd_sim=()):
    """Cobertura REAL por moneda sobre las 5.184 nominales (efectivas por moneda): una combinacion cuenta SOLO si tiene metrica.
    simuladas: conjunto de nombres BASE de familia (sin _c8) con sus 3 dias de DISENO completos en A1 con K_DEEP firmado; `simuladas_a2`: via b_exactas no. b_exactas: iterable de (familia, f, banda, dup, coin) re-simuladas EXACTAS completas.
    -> {coin: dict(efectivas, exactas, aprox, sin_metrica, por_causa)}. `exacta` = config literal (F ninguno, banda vigente, DUP 0, K_DEEP firmado, ksem != K6) o re-sim exacta de B; `aprox` = F1/F3(supuesto)/G0 a posteriori (filtro: no incluye ordenes de reemplazo) de una familia simulada."""
    out = {}
    ef = CO.efectivas(); be = {(tuple(f), fb, ba, int(d), c) for f, fb, ba, d, c in b_exactas}
    for coin in coins:
        n = dict(exactas=0, aprox=0, sin_metrica=0, por_causa={})
        for c in ef:
            k = dict(zip(CO.AXES, c)); fam = CO.familia(c)
            causa = None
            if k['ksem'] == 'K6':
                causa = 'K6_sin_derivar'
            elif k['kdeep'] != CO.KD_DEFECTO[coin] and (CO.nombre(fam), coin, k['kdeep']) not in set(kd_sim):
                causa = 'kdeep_no_simulado'
            elif CO.nombre(fam) not in simuladas:
                causa = 'familia_no_simulada_o_incompleta'
            elif k['dup'] == 1 and (fam, k['f'], k['banda'], 1, coin) not in be:
                causa = 'DUP_solo_cota'
            if causa is None:
                if (k['dup'] == 0 and k['f'] == 'ninguno' and k['banda'] == 'vigente') or (fam, k['f'], k['banda'], k['dup'], coin) in be:
                    n['exactas'] += 1
                elif k['f'] == 'F3':
                    causa = 'F3_supuesto_igual_F1'
                else:
                    n['aprox'] += 1
            if causa is not None:
                n['sin_metrica'] += 1; n['por_causa'][causa] = n['por_causa'].get(causa, 0) + 1
        n['efectivas'] = len(ef); n['cobertura_con_metrica'] = (n['exactas'] + n['aprox']) / len(ef); n['cobertura_exacta'] = n['exactas'] / len(ef)
        out[coin] = n
    return out


def cobertura_real_dir(out, motor=MOTOR):
    """Lee el disco (cola A1 c8, cola A2, candidatas B/exactas) y escribe out/cobertura_real.json + .md con la cobertura REAL por moneda y la lista exacta de lo que queda sin calcular."""
    sim = set()
    for cola in (W + 'A1c8/cola_A1c8.txt',):
        if os.path.exists(cola):
            ok, _ = celdas_completas(cola, DEV, motor); sim |= {CR.base_nombre(x) for x in ok}
    kd_sim = set()
    c2 = W + 'A2c8/cola_A2c8.txt'
    if os.path.exists(c2):
        ok2, _ = celdas_completas(c2, DEV, motor)
        for x in ok2:
            f, kd = parse_celda(x)
            if f is not None and kd:
                kd_sim |= {(CO.nombre(f), cn, int(v)) for cn, v in kd.items()}
    be = []
    cb = W + 'B/candidatas_B.json'
    if os.path.exists(cb):
        for x in json.load(open(cb))['cfgs']:
            if completa(x['etiqueta'], DEV, motor):
                be.append((x['familia'], x['f'], x['banda'], x['dup'], x['coin']))
    res = cobertura_real(sim, be, kd_sim=kd_sim)
    os.makedirs(out, exist_ok=True)
    md = ['# Cobertura REAL (solo combinaciones con metrica)'] + [f"- {c}: {v['exactas']} exactas + {v['aprox']} aprox de {v['efectivas']} efectivas ({100 * v['cobertura_con_metrica']:.1f} % con metrica, {100 * v['cobertura_exacta']:.1f} % exacta); sin metrica {v['sin_metrica']}: {v['por_causa']}" for c, v in res.items()]
    md += ['', '## Queda SIN calcular'] + ['- ' + x for x in SIN_CALCULAR]
    json.dump(dict(por_moneda=res, sin_calcular=SIN_CALCULAR, familias_simuladas_A1=len(sim)), open(out + '/cobertura_real.json', 'w'), indent=1); open(out + '/cobertura_real.md', 'w').write('\n'.join(md) + '\n')
    return dict(resumen=res)


# ---------------------------------------------------------------- CLI
def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument('cmd', choices=('sello', 'nombres', 'b', 'c', 'conj', 'conj-informe', 'cola-p0', 'cola-a1', 'completas', 'cobertura'))
    ap.add_argument('--agg', default=W + 'B/agg'); ap.add_argument('--aggb', default=W + 'B/aggB'); ap.add_argument('--out', default=None); ap.add_argument('--a2', default=W + 'A2/cola_A2.txt'); ap.add_argument('--cola', default=None); ap.add_argument('--dias', default=','.join(DEV)); ap.add_argument('--historico', action='store_true')
    a = ap.parse_args(argv)
    h, regla = sello()
    if a.cmd == 'sello':
        print('sello OK', h); return
    if a.cmd == 'nombres':
        print(','.join(nombres(a.a2, c8=not a.historico))); return
    if a.cmd == 'cola-p0':
        print('\n'.join(cola_p0())); return
    if a.cmd == 'cola-a1':
        print('\n'.join(CR.cola_a1_c8())); return
    if a.cmd == 'completas':
        ok, mal = celdas_completas(a.cola, tuple(a.dias.split(',')))
        print(','.join(ok)); print('INCOMPLETAS(' + str(len(mal)) + '): ' + ','.join(mal), file=sys.stderr); return
    if a.cmd == 'cobertura':
        r = cobertura_real_dir(a.out); print(json.dumps(r['resumen'], indent=1)); return

    def carga(dd):
        out = {}
        for c in MON:
            for d in DEV + EVAL:
                p = f'{dd}/{c}_{d}.json'
                out[(c, d)] = json.load(open(p)) if os.path.exists(p) else None
        return out
    if a.cmd == 'b':
        T = tabla({k: v for k, v in carga(a.agg).items() if k[1] in DEV}); cfgs, traza = candidatas_b(T)
        os.makedirs(a.out, exist_ok=True)
        open(a.out + '/cola_B.txt', 'w').write('\n'.join(con_paridad(cola_b(cfgs))) + '\n'); json.dump(dict(cfgs=cfgs, traza=traza, sha_regla=h, sha_enmienda=sello_enmienda(), pseudos_deepc=[e + s_ for x in cfgs if x.get('deepc') for e in [x['etiqueta']] for s_ in ('+DEEPC250', '+DEEPC1000')]), open(a.out + '/candidatas_B.json', 'w'), indent=1, default=str)
        print(f'B: {len(cfgs)} configs, {len(cola_b(cfgs))} dia-sims (solo DISENO)'); return
    if a.cmd == 'conj':
        cj = json.load(open(W + 'B/candidatas_B.json')); fj = json.load(open(W + 'C/finalistas_C.json'))
        os.makedirs(a.out, exist_ok=True); r = conjunta(fj['finalistas'], {x['etiqueta']: x for x in cj['cfgs']}, cfg_path=os.path.abspath(a.out) + '/conjunta_config.json')
        if r['estado'] == 'SIMULABLE' and r.get('config'):
            json.dump(r['config'], open(a.out + '/conjunta_config.json', 'w'), indent=1, sort_keys=True); 
        json.dump(r, open(a.out + '/conjunta_plan.json', 'w'), indent=1, default=str)
        if r['estado'] == 'SIMULABLE':
            open(a.out + '/cola_CONJ.txt', 'w').write('\n'.join(r['lineas']) + '\n')
        print('CONJ:', r['estado'], r.get('etiqueta', r.get('motivo', ''))); return
    if a.cmd == 'conj-informe':
        plan = json.load(open(a.out + '/conjunta_plan.json')); fj = json.load(open(W + 'C/finalistas_C.json')); out = {}
        for c in plan.get('coins', []):
            p = f'{a.out}/conj_{c}.json'
            out[c] = compara_conjunta(c, json.load(open(p)), plan['etiqueta'], fj['finalistas'][c]['celda']) if os.path.exists(p) else dict(coin=c, estado='INSUFFICIENT', motivo='agregado conjunto ausente')
        json.dump(dict(plan=plan, por_moneda=out), open(a.out + '/conjunta_informe.json', 'w'), indent=1, default=str); print('informe conjunta ->', a.out + '/conjunta_informe.json'); return
    if a.cmd == 'c':
        cj = json.load(open(os.path.dirname(a.agg.rstrip('/')) + '/candidatas_B.json'))
        Ta = tabla({k: v for k, v in carga(a.agg).items() if k[1] in DEV}); Te = tabla({k: v for k, v in carga(a.aggb).items() if k[1] in DEV})
        cal = {c: calibra(Ta, Te, cj['cfgs'], regla, c) for c in MON}; fin = finalistas(Te, cj['cfgs'], cal, regla)
        for c in MON:                                                                                          # prioridad ETH primero; max 4 (aqui <=3)
            pass
        cfg_de = {x['etiqueta']: x for x in cj['cfgs']}
        os.makedirs(a.out, exist_ok=True)
        open(a.out + '/cola_C.txt', 'w').write('\n'.join(con_paridad(cola_c(fin, cfg_de))) + '\n')
        cc_a, cc_e = candidatas_con_codigo(Ta), candidatas_con_codigo(Te); cod = {c: sorted(cc_a[c] + cc_e[c], key=lambda x: -x['pnl_dia'])[:8] for c in MON}
        fr = {c: cartera_franja(Ta, c) for c in MON}
        json.dump(dict(calibracion=cal, calibracion_uso='solo informa si el cribado aproximado ordena; NO excluye celdas exactas (enmienda 1)', finalistas=fin, candidatas_con_codigo=cod, cartera_franja_US_resto=fr, sha_regla=h, sha_enmienda=sello_enmienda(),
                         cartera_aditiva_no_validada=not paridad_validada()), open(a.out + '/finalistas_C.json', 'w'), indent=1, default=str)
        print('C: finalistas', {c: (f['celda'] if f else None) for c, f in fin.items()}); return


if __name__ == '__main__':
    main()
