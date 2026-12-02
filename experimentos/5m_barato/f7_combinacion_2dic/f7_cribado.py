#!/usr/bin/env python3
"""f7_cribado.py (tarea 2a/2b/2c, F7 tanda2, engineer 2-Dic) -- puente entre las salidas de f7_agrega_v2 (modo explora, SOLO dias de DISENO) y la cola siguiente (A2 rotaciones de K_DEEP; B exactas top-N) + la cartera por moneda.
NO decide ni promociona: ordena y propone colas; toda celda sigue pasando por f7_agrega_v2 (fail-closed: A1-A5). Con 3 dias de DISENO no hay `sin2` (exige >=4 dias): en el CRIBADO se usa ev_inc como sustituto y el registro lo marca
(`sin2_no_disponible`); la decision (6 dias) usa el estricto.
Uso:  python3 -I -B f7_cribado.py a2 --agrega A1.json --n2 16 --out cola_A2.txt     |   python3 -I -B f7_cribado.py cartera --agrega X.json --out cartera.json"""
import argparse
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f7_cartera as CA  # noqa: E402
import f7_cobertura as CO  # noqa: E402

MON = ('eth', 'sol', 'xrp')
SUF_C8 = '_c8'                                   # ENMIENDA B/C (D3): celdas simuladas con cupo 8 + tope por slug + banda ejecutor llevan este sufijo (no pisan las de cupo 5 de A1 historico)
PARIDAD_ENV = ('F7_MAX_VIVAS=8', 'F7_SLUG_CAP=1', 'F7_BANDA_EJEC=1')


def base_nombre(n):
    return n[:-len(SUF_C8)] if n.endswith(SUF_C8) else n


def registros(res, coin, solo=None, nivel='L1_cribada'):
    """Registros de celda de una salida de f7_agrega_v2 para una moneda. pnl_dia = pnl/n_dias; d_as = AS(celda) - AS(P0) sobre los MISMOS lados (as_emparejado); coste = rell_dia (peso proxy de la AS)."""
    out = []
    for nom, mc in res['metricas'].items():
        if nom == 'P0' or (solo and nom not in solo):
            continue
        t = mc[coin]['todos']; e = res['emparejado_P0'][nom][coin]
        if t is None or not t.get('n_dias'):
            continue
        s2 = t.get('sin2'); marca = False
        if s2 is None:
            s2 = t.get('ev_inc'); marca = True                                              # cribado de 3 dias: sin2 no existe
        ap = e.get('as_emparejado') or {}
        d_as = None if ap.get('celda') is None or ap.get('p0') is None else ap['celda'] - ap['p0']
        out.append(dict(celda=nom, coin=coin, pnl_dia=(t['pnl'] / t['n_dias']), ev_inc=t.get('ev_inc'), ev_sin2=s2, sin2_no_disponible=marca, d_as=d_as, coste=float(t.get('rell_dia') or 0.0), piezas=mc[coin].get('piezas', 0), nivel=nivel, n_dias=t['n_dias']))
    return out


def familia_de_nombre():
    m = {CO.nombre(f): f for f in CO.familias()}
    m.update({n: f for f, n in CO.EXISTENTES.items()})
    return m


def top_familias(res, n2, solo=None):
    """Selecciona n2 familias por ronda-robin entre monedas: por moneda primero las VIABLES (restriccion AS) por pnl_dia y luego el resto de la frontera de Pareto (intercambios EV-AS) y el resto por pnl_dia. Devuelve (lista de familias, trazabilidad)."""
    f_de = familia_de_nombre(); listas = {}
    for c in MON:
        r = registros(res, c, solo)
        v = sorted([x for x in r if CA.viable(x)], key=lambda x: (-x['pnl_dia'], -x['d_as'], x['celda']))
        par = [x for x in CA.pareto(r) if x not in v]
        rest = sorted([x for x in r if x not in v and x not in par and x['pnl_dia'] is not None], key=lambda x: -x['pnl_dia'])
        listas[c] = [x['celda'] for x in v + par + rest]
    elegidas, traza, i = [], {}, 0
    while len(elegidas) < n2 and any(i < len(l) for l in listas.values()):
        for c in MON:
            if i < len(listas[c]):
                n = base_nombre(listas[c][i]); f = f_de.get(n)
                if f is not None and f not in elegidas and len(elegidas) < n2:
                    elegidas.append(f); traza[CO.nombre(f)] = f'{c}#{i + 1}'
        i += 1
    return elegidas, traza


def cola_a2(fams, dias=('2026-11-17', '2026-11-25', '2026-11-16'), c8=False):
    """A2 (rotaciones de K_DEEP). c8=True (ENMIENDA): celdas con sufijo _c8 y entorno de paridad (cupo 8, tope por slug, banda ejecutor)."""
    L = []
    for j, rot in enumerate(CO.KD_ROT):
        l, _ = CO.cola_familias(fams, list(dias), kd_rot=rot, sufijo='AB'[j])
        L += l
    return con_c8(L) if c8 else L


def con_c8(lineas):
    """Sufija '_c8' al nombre de celda y anade el entorno de paridad a cada linea 'CELDA DIA W ENV...' (idempotente)."""
    out = []
    for l in lineas:
        if not l.strip() or l.startswith('#'):
            continue
        p = l.split(' ')
        if not p[0].endswith(SUF_C8):
            p[0] += SUF_C8
        out.append(' '.join(p + [e for e in PARIDAD_ENV if e not in p]))
    return out


def cola_a1_c8(dias=('2026-11-17', '2026-11-25', '2026-11-16')):
    """A1 con cupo 8: LAS 80 familias (tambien las 3 ya simuladas en tanda1 con cupo 5, que no son comparables con P0C8), 3 dias de DISENO."""
    L = []
    for f in CO.familias():
        env, w = CO.env_familia(f)
        for d in dias:
            L.append(' '.join([CO.nombre(f), d, w] + env))
    return con_c8(L)


def cola_b(cfgs, dias=('2026-11-16', '2026-11-17', '2026-11-25', '2026-11-26', '2026-11-27', '2026-11-28')):
    """cfgs: [dict(familia=(ks,ca,g,h,w), f='F1'|'ninguno'|'F3', banda='G0'|'vigente', dup=0|1, kd={eth,sol,xrp}|None, etiqueta=str)]. Exactas con 6 dias (DISENO+EVAL: EVAL se mira UNA vez en finalistas; B usa SOLO DISENO si se pasa dias)."""
    L = []
    for c in cfgs:
        env, w = CO.env_familia(tuple(c['familia']))
        if c.get('f', 'ninguno') != 'ninguno':
            env.append('K6R_F=' + c['f'])
        if c.get('banda', 'vigente') != 'vigente':
            env.append('K6R_BANDA=' + c['banda'])
        if c.get('dup'):
            env.append('F7_DUP=1')
        if c.get('deepc'):
            env.append('F7_DEEP_V2=250,1000')                                   # post-paso P1v-DEEP condicionado (f7_deepc): pseudo-celdas <etiqueta>+DEEPC250/1000 en el agregador
        if c.get('kd'):
            env.append(CO.kd_env(c['kd']))
        for d in dias:
            L.append(' '.join([c['etiqueta'], d, w] + env))
    return L


def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument('cmd', choices=('a2', 'cartera')); ap.add_argument('--agrega', required=True); ap.add_argument('--n2', type=int, default=16); ap.add_argument('--out', required=True); ap.add_argument('--c8', action='store_true')
    a = ap.parse_args(argv)
    res = json.load(open(a.agrega))
    if a.cmd == 'a2':
        fams, traza = top_familias(res, a.n2)
        open(a.out, 'w').write('# A2: rotaciones de K_DEEP para las top-%d familias del cribado A1 (ronda-robin ETH/SOL/XRP; viables AS primero, luego Pareto). Trazabilidad: %s\n' % (a.n2, json.dumps(traza)) + '\n'.join(cola_a2(fams, c8=a.c8)) + '\n')
        print(f'A2: {len(fams)} familias -> {a.out}')
    else:
        out = {c: CA.mejor_por_moneda(registros(res, c)) for c in MON}
        json.dump(out, open(a.out, 'w'), indent=1, default=str); print('cartera por moneda ->', a.out)


if __name__ == '__main__':
    main()
