#!/usr/bin/env python3
"""f7_cartera.py (tarea 2c, F7 tanda2, engineer 2-Dic) -- CARTERA por moneda: EV neto MAXIMO con la restriccion de que la SELECCION ADVERSA no nos haga perder dinero (objetivo definitivo de Javi, 2-Dic).
Entrada (por moneda): registros de celda/particion producidos por f7_agrega_v2 (fee real, dias emparejados, sin 2 mejores dias; AS = markout 1 s al bid sin tick, EUR-ponderado, CONTRA la base/placebo emparejada):
  dict(celda, pnl_dia (EUR/dia neto de fee real), ev_sin2 (EV/lado sin 2 mejores dias; >=4 dias o None), d_as (= as_mkb1_st(celda) - as_mkb1_st(base emparejada) sobre los MISMOS lados; >=0 = no peor que la base), coste (EUR colocados/dia: peso del AS), nivel ('L2_exacta'|'L1_cribada'), n_dias, piezas)
DEFINICION OPERATIVA DE LA RESTRICCION (supuesto declarado, a confirmar por el validador): VIABLE <=> ev_sin2 >= 0 (neto de fee) Y d_as >= -tol (la AS no es peor que la base emparejada) Y pnl_dia > 0. Una pieza que sube el EV y empeora la AS PUEDE entrar si OTRA de la misma cartera
compensa la AS AGREGADA (la restriccion se evalua sobre el AGREGADO ponderado por coste, no pieza a pieza). Intercambios EV-AS se publican como FRONTERA DE PARETO (para que decida Javi); lo que no cumple en ninguna mezcla va a ANEXO.
Compatibilidad: dos combinaciones solo pueden operar a la vez si sus PARTICIONES (moneda x lado x franja...) son DISJUNTAS: el relleno es 1.o por (mercado, lado): dos ordenes en el mismo lado no suman, compiten.
Proyeccion anual = pnl_dia_total x 365 frente a 200.000 EUR/ano (la CAPACIDAD/tamano la mide objetivo-200k; aqui q = 5 acc)."""
import itertools

OBJETIVO_ANUAL_EUR = 200000.0


def viable(c, tol=None):
    """ENMIENDA B/C (Javi 2-Dic noche, D2 + correccion 2 del contrato de datos): VIABLE <=> pnl_dia > 0, EV incondicional por lado armado `ev_inc` >= 0 (neto de fee real; si falta se usa `ev_sin2`), EV sin 2 mejores dias >= 0 cuando existe (>=4 dias) y,
    con `dias_ev_pos`/`n_dias`, signo positivo en >= 2 de 3 dias (>= 2 de n si n < 3: el cribado de 2 dias XRP exige los 2). La AS (`d_as`) YA NO FILTRA: se publica y se mitiga con las piezas, pero NUNCA descarta una combinacion con mas EV (D2). `tol` se acepta por compatibilidad y se ignora."""
    if c.get('pnl_dia') is None or not c['pnl_dia'] > 0:
        return False
    ev = c.get('ev_inc') if c.get('ev_inc') is not None else c.get('ev_sin2')
    if ev is None or ev < 0:
        return False
    ev2 = c.get('ev_sin2')
    if ev2 is not None and not c.get('sin2_no_disponible') and ev2 < 0:
        return False
    dp, n = c.get('dias_ev_pos'), c.get('n_dias')
    if dp is not None and n:
        if dp < min(2, n):
            return False
    return True


def pareto(celdas):
    """Frontera de Pareto (max pnl_dia, max d_as). Ordenada por pnl_dia descendente. Registros sin d_as o pnl_dia se excluyen (missing != 0)."""
    pts = [c for c in celdas if c.get('pnl_dia') is not None and c.get('d_as') is not None]
    fr = [c for c in pts if not any((o['pnl_dia'] >= c['pnl_dia'] and o['d_as'] >= c['d_as']) and (o['pnl_dia'] > c['pnl_dia'] or o['d_as'] > c['d_as']) for o in pts)]
    return sorted(fr, key=lambda c: (-c['pnl_dia'], -c['d_as'], c['celda']))


def mejor_por_moneda(celdas, tol=None):
    """-> dict(ganadora (viable de mayor pnl_dia; empate: mayor d_as, luego menos piezas, luego nombre) | None, viables, frontera, anexo (True si NO hay viable)). Nunca promociona: ganadora = PROVISIONAL (EVAL consumida, placebo sin potencia)."""
    v = [c for c in celdas if viable(c, tol)]
    g = min(v, key=lambda c: (-round(c['pnl_dia'], 9), -(c['d_as'] if c.get('d_as') is not None else -9.0), c.get('piezas', 0), c['celda'])) if v else None
    return dict(ganadora=g, n_celdas=len(celdas), n_viables=len(v), frontera=pareto(celdas), anexo=(g is None), estado='PROVISIONAL' if g else 'ANEXO_SIN_COMBINACION_VIABLE')


def agrega(asig):
    """asig: lista de registros (uno por particion asignada). -> pnl_dia, d_as ponderado por coste, coste."""
    pnl = sum(c['pnl_dia'] for c in asig); w = sum(c.get('coste', 0.0) for c in asig)
    das = (sum(c['d_as'] * c.get('coste', 0.0) for c in asig) / w) if w > 0 else 0.0
    return dict(pnl_dia=pnl, d_as=das, coste=w)


def cartera_particiones(partes, top_m=8, tol=None, max_comb=2_000_000):
    """partes: {particion: [registros de celda en ESA particion]} (particiones disjuntas). Elige UNA celda (o 'no operar') por particion maximizando pnl_dia TOTAL (ENMIENDA D2: `tol=None` = SIN restriccion de AS: se maximiza el EV neto y la d_as agregada se REPORTA; con tol numerico se recupera la restriccion d_as >= -tol de antes) con cada elegida de pnl_dia > 0.
    La compensacion entre particiones esta permitida (restriccion sobre el agregado). Exhaustivo sobre las top_m por particion por pnl_dia (+ 'no operar'); si el producto excede max_comb: voraz por perdida de EV por unidad de AS ganada.
    -> dict(asignacion, agregado, anual_eur, frente_objetivo, frontera (pnl_dia, d_as del agregado), estado)."""
    nombres = sorted(partes)
    cand = {}
    for p in nombres:
        pos = sorted([c for c in partes[p] if c.get('pnl_dia') is not None and c.get('d_as') is not None and c['pnl_dia'] > 0], key=lambda c: (-c['pnl_dia'], -c['d_as'], c['celda']))
        cand[p] = pos[:top_m] + [None]                                         # None = no operar la particion (EV 0, AS 0)
    n = 1
    for p in nombres:
        n *= len(cand[p])
    if n <= max_comb:
        mejor, todas = None, []
        for combo in itertools.product(*[cand[p] for p in nombres]):
            asg = [c for c in combo if c is not None]
            a = agrega(asg) if asg else dict(pnl_dia=0.0, d_as=0.0, coste=0.0)
            todas.append((a['pnl_dia'], a['d_as'], combo))
            if (tol is None or a['d_as'] >= -tol) and (mejor is None or (round(a['pnl_dia'], 9), a['d_as']) > (round(mejor[0], 9), mejor[1])):
                mejor = (a['pnl_dia'], a['d_as'], combo)
        fr = [(x, y) for x, y, _ in todas if not any((x2 >= x and y2 >= y) and (x2 > x or y2 > y) for x2, y2, _ in todas)]
    else:                                                                       # voraz: parte de lo mejor en EV y sustituye por la opcion mas segura de menor coste en EV hasta cumplir
        combo = [cand[p][0] for p in nombres]
        def ag(cb):
            a = [c for c in cb if c is not None]; return agrega(a) if a else dict(pnl_dia=0.0, d_as=0.0, coste=0.0)
        while tol is not None and ag(combo)['d_as'] < -tol:
            best = None
            for i, p in enumerate(nombres):
                for alt in cand[p]:
                    cb = combo[:i] + [alt] + combo[i + 1:]; x, y = ag(combo), ag(cb)
                    if y['d_as'] > x['d_as'] + 1e-12:
                        ratio = (x['pnl_dia'] - y['pnl_dia']) / (y['d_as'] - x['d_as'])
                        if best is None or ratio < best[0]:
                            best = (ratio, cb)
            if best is None:
                break
            combo = best[1]
        a = ag(combo); mejor = (a['pnl_dia'], a['d_as'], tuple(combo)) if (tol is None or a['d_as'] >= -tol) else None; fr = []
    if mejor is None:
        return dict(asignacion={}, agregado=dict(pnl_dia=0.0, d_as=0.0, coste=0.0), anual_eur=0.0, frente_objetivo=0.0, frontera=[], estado='ANEXO_SIN_CARTERA_VIABLE')
    asg = {p: (c['celda'] if c else None) for p, c in zip(nombres, mejor[2])}
    a = agrega([c for c in mejor[2] if c is not None]) if any(c is not None for c in mejor[2]) else dict(pnl_dia=0.0, d_as=0.0, coste=0.0)
    anual = a['pnl_dia'] * 365.0
    return dict(asignacion=asg, agregado=a, anual_eur=anual, frente_objetivo=anual / OBJETIVO_ANUAL_EUR, frontera=sorted(set(fr)), estado='PROVISIONAL')


def incremental(base, candidatas, tol=0.0):
    """Inclusion incremental (formulacion previa del chief, util como diagnostico): una pieza entra si sube el pnl_dia agregado O mejora d_as agregada; si mejora uno y empeora el otro se marca INTERCAMBIO (Pareto), no se descarta."""
    out = []
    cur = list(base)
    for c in candidatas:
        a0, a1 = agrega(cur), agrega(cur + [c])
        up, ua = a1['pnl_dia'] > a0['pnl_dia'] + 1e-12, a1['d_as'] > a0['d_as'] + 1e-12
        dn_p, dn_a = a1['pnl_dia'] < a0['pnl_dia'] - 1e-12, a1['d_as'] < a0['d_as'] - 1e-12
        if (up and not dn_a) or (ua and not dn_p):
            est = 'ENTRA'; cur.append(c)
        elif (up and dn_a) or (ua and dn_p):
            est = 'INTERCAMBIO_PARETO'
        else:
            est = 'NO_APORTA'
        out.append(dict(celda=c['celda'], estado=est, d_pnl=a1['pnl_dia'] - a0['pnl_dia'], d_d_as=a1['d_as'] - a0['d_as']))
    return out, agrega(cur)
