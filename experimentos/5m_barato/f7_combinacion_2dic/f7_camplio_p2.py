#!/usr/bin/env python3
"""f7_camplio_p2.py (engineer 3-Dic) -- P2 carteras ADITIVAS por franja (US 13-21Z | resto) de C_AMPLIO, sobre el mecanismo YA SELLADO de config por ventana (f7_porventana, SELLO_PW): sin codigo nuevo de motor para pares con la MISMA banda
por moneda. X = mitad US, F = resto; etiqueta de la ventana 5m True (=> F) si su hora UTC no esta en [13,21) (el armado ocurre dentro de la ventana: equivale a la franja del instante de armado, con dueno pegajoso por mercado).
Pares: regla mecanica preregistrada (COLA::pares_franja.regla), SOLO DISENO: forzados + 5 por pnl_dia + 2 con d_as de cartera >= 0; congelados (P2_PARES.json + sha) antes de simular. Pares con bandas distintas => NECESITA_CODIGO (derivado f7_*_pwb, SIN lanzar hasta /code-review); piezas P0C8 => NO_SIMULABLE.
Subcomandos: sella | verifica | celdas-p0 COIN DIA | pares AGG_DIR | lineas | canario-linea | canario-compara"""
import glob
import hashlib
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import f7_camplio as CA  # noqa: E402
import f7_bc as BC  # noqa: E402

PARES = CA.P + '/C_AMPLIO_P2_PARES.json'
SELLO = CA.Z + '/SELLO_C_AMPLIO_P2_3dic.json'
CODIGO = ('f7_camplio_p2.py', 'lanza_camplio_p2_3dic.sh', 'f7_porventana.py', 'f7_frec_k6r_v7_pw.py', 'f7_runner_v7_pw.py', 'f7_pw_labels.py', 'f7_camplio.py')
CANARIO = 'CANARIO_CAMPLIO_PW'
KD = dict(eth=2, sol=1, xrp=1)
MON, DEV = ('eth', 'sol', 'xrp'), ('2026-11-16', '2026-11-17', '2026-11-25')
ENV_BASE = ('F4_MODE=pcp', 'F4_UP=vigente_sup', 'F7_MAX_VIVAS=8', 'F7_SLUG_CAP=1', 'F7_BANDA_EJEC=1')


def sella():
    if os.path.exists(SELLO):
        CA.falla('ya existe SELLO_C_AMPLIO_P2')
    CA.atomico(SELLO, json.dumps(dict(tipo='SELLO_C_AMPLIO_P2', sellado=CA.utc(), codigo={n: CA.sha(os.path.join(AQUI, n)) for n in CODIGO}), indent=1))


def verifica():
    try:
        d = json.load(open(SELLO))
    except (OSError, ValueError) as e:
        CA.falla(f'sello P2 ilegible ({e})')
    mal = [n for n, h in d['codigo'].items() if CA.sha(os.path.join(AQUI, n)) != h]
    if mal or set(d['codigo']) != set(CODIGO):
        CA.falla(f'codigo P2 cambiado tras el sello: {mal}')


def partes(nom):
    """celda exacta -> (celda_origen, f, banda) | None si no es desplegable. L030 == vigente (generador de la cola)."""
    if '+' in nom or nom.endswith('dup1') or nom.startswith('CANARIO'):
        return None
    base = nom[2:] if nom.startswith('B_') else nom
    if '_c8' not in base:
        return None
    cell = base.split('_c8')[0] + '_c8'
    f, banda = 'ninguno', 'vigente'
    if nom.startswith('B_'):
        r = nom.split('_c8_')[1].split('_')
        f, banda = r[0], ('vigente' if r[1] == 'L030' else r[1])
    elif base != cell:
        return None
    fam, kd = BC.parse_celda(cell)
    if fam is None or kd or fam[2] not in ('G250', 'sinG'):
        return None
    return cell, f, banda


def cfg_de(mitades):
    """{coin: (celda_origen, f, banda)} -> config esquema bk_f7_config (la misma funcion que la cartera conjunta)."""
    fs = [(c, tuple(BC.parse_celda(m[0])[0]), None, (m[1], m[2], 0)) for c, m in sorted(mitades.items())]
    return BC.config_por_moneda(fs, KD)


def candidatas_p0():
    j = json.load(open(CA.Z + '/tanda2/TOTAL/B/candidatas_B.json'))
    return sorted({c['etiqueta'] for c in j['cfgs']})


def celdas_p0(coin, dia):
    """Celdas EXACTAS desplegables (B de DISENO + S1) completas ese dia."""
    L = set(candidatas_p0()) | set(CA.s1_celdas(coin, dia))
    return sorted(n for n in L if partes(n) and any(os.path.getsize(f) > 0 for f in CA.salidas(n, dia, 'frec_{d}.json')))


def mitades(agg_p0):
    """{coin: {'us'|'resto': {(celda,f,banda): dict(pnl, das, lados)}}} media por dia de DISENO; solo celdas con TODOS los dias DISENO de la moneda. Exactas mandan sobre el cribado A1c8."""
    out = {}
    for c in MON:
        dias = [d for d in DEV if os.path.exists(f'{agg_p0}/{c}_{d}.json')]
        if len(dias) < 2:
            CA.falla(f'P2: agregados P0 insuficientes para {c}')
        H = {'us': {}, 'resto': {}}
        for src in (CA.Z + '/tanda2/TOTAL/B/agg', agg_p0):                       # el segundo (exacto) pisa al primero
            tmp = {'us': {}, 'resto': {}}
            for d in dias:
                p = f'{src}/{c}_{d}.json'
                ph = json.load(open(p))['posthoc']
                p0 = {k: ph['P0']['combos'][k][c]['todos'] for k in ('R2_us', 'R2_resto')}
                for nom, v in ph.items():
                    k3 = partes(nom) if nom != 'P0' else None
                    if not k3:
                        continue
                    for k, fr in (('R2_us', 'us'), ('R2_resto', 'resto')):
                        t = v['combos'][k][c]['todos']
                        if not t or not t.get('n_dias') or not t.get('lados_U'):
                            continue
                        das = None if t.get('as_mkb1_st') is None or p0[k].get('as_mkb1_st') is None else t['as_mkb1_st'] - p0[k]['as_mkb1_st']
                        tmp[fr].setdefault(k3, {})[d] = (t['pnl'], das, t['lados_U'], t.get('as_mkb1_st'))
            for fr in H:
                for k3, pd_ in tmp[fr].items():
                    if len(pd_) < len(dias):
                        continue
                    ds = [x[1] for x in pd_.values() if x[1] is not None]
                    aa = [(x[3], x[2]) for x in pd_.values() if x[3] is not None]                      # 4-Dic (enmienda AS ABSOLUTA): as_mkb1_st de la celda en la franja, media por lados_U
                    H[fr][k3] = dict(pnl=sum(x[0] for x in pd_.values()) / len(pd_), das=(sum(ds) / len(ds) if ds else None), lados=sum(x[2] for x in pd_.values()) / len(pd_),
                                     as_abs=(sum(a * w for a, w in aa) / sum(w for _, w in aa) if aa and sum(w for _, w in aa) > 0 else None))
        out[c] = H
    return out


def par(H, a, b):
    x, y = H['us'][a], H['resto'][b]
    das = None if x['das'] is None or y['das'] is None else (x['das'] * x['lados'] + y['das'] * y['lados']) / (x['lados'] + y['lados'])
    xa, ya = x.get('as_abs'), y.get('as_abs')                                  # 4-Dic: AS ABSOLUTA del par = media de las dos mitades ponderada por lados_U (aproximacion por franja; la exacta la da la sim pegada)
    ab = None if xa is None or ya is None else (xa * x['lados'] + ya * y['lados']) / (x['lados'] + y['lados'])
    return dict(us=list(a), resto=list(b), pnl_dia=round(x['pnl'] + y['pnl'], 4), d_as=das, as_abs=ab, as_abs_us=xa, as_abs_resto=ya)


def elige(H, forzados, n_pnl=7, n_as=0, asabs=True):
    """ENMIENDA 4-Dic (OK Javi): criterio de CARTERA ABSOLUTO. Con `asabs` (defecto) todo par elegido exige as_abs del par >= 0 (as_mkb1_st); la dAS vs P0 deja de ser criterio de seleccion de la aditiva final y solo ordena/informa. Seleccion = forzados que cumplan + top `n_pnl` por pnl_dia
    entre los pares con as_abs >= 0 y MISMA banda (SIMULABLE con el mecanismo sellado); los de banda distinta que cumplen se registran en `no_sim` (NECESITA_CODIGO_BANDA: PWB sin /code-review). `asabs=False` = regla anterior (5 por pnl_dia + 2 con dAS>=0)."""
    sel, vistos, no_sim = [], set(), []

    def mete(p, motivo):
        k = (tuple(p['us']), tuple(p['resto']))
        if k in vistos:
            return False
        vistos.add(k)
        p['motivo'] = motivo
        p['estado'] = 'SIMULABLE' if p['us'][2] == p['resto'][2] else 'NECESITA_CODIGO_BANDA'
        if asabs and p['estado'] != 'SIMULABLE':
            no_sim.append(dict(us=p['us'], resto=p['resto'], pnl_dia=p['pnl_dia'], as_abs=p.get('as_abs'), motivo='NECESITA_CODIGO_BANDA (PWB sin review): fuera de la corrida'))
            return False
        sel.append(p)
        return True
    for fz in forzados:
        k = [partes(n) for n in fz['piezas']]
        if None in k:
            no_sim.append(dict(piezas=fz['piezas'], motivo='pieza no expresable en bk_f7_config (p. ej. P0C8)')); continue
        ops = [(a, b) for a, b in ((k[0], k[1]), (k[1], k[0])) if a in H['us'] and b in H['resto']]
        if not ops or k[0] == k[1]:
            no_sim.append(dict(piezas=fz['piezas'], motivo=('mitades identicas' if k[0] == k[1] else 'mitad sin datos DISENO exactos'))); continue
        pf = max((par(H, a, b) for a, b in ops), key=lambda p: p['pnl_dia'])
        if asabs and not (pf.get('as_abs') is not None and pf['as_abs'] >= 0):
            no_sim.append(dict(piezas=fz['piezas'], motivo=f"AS absoluta del par {pf.get('as_abs')} < 0 o ausente (criterio 4-Dic)")); continue
        mete(pf, 'forzado')
    todos = sorted((par(H, a, b) for a in H['us'] for b in H['resto'] if a != b and H['us'][a]['pnl'] > 0 and H['resto'][b]['pnl'] > 0), key=lambda p: (-p['pnl_dia'], str(p['us']), str(p['resto'])))
    unicos, firmas = [], set()
    for p in todos:                                                            # mitades DISENO-identicas fusionadas
        f = (round(H['us'][tuple(p['us'])]['pnl'], 3), round(H['resto'][tuple(p['resto'])]['pnl'], 3))
        if f not in firmas:
            firmas.add(f); unicos.append(p)
    ok_abs = (lambda p: p.get('as_abs') is not None and p['as_abs'] >= 0) if asabs else (lambda p: True)
    for cond, n, motivo in ((ok_abs, n_pnl, 'top_pnl_asabs' if asabs else 'top_pnl'), (lambda p: ok_abs(p) and p['d_as'] is not None and p['d_as'] >= 0, n_as, 'top_as_ok')):
        m = 0
        for p in unicos:
            if m >= n:
                break
            if cond(p):
                m += mete(dict(p), motivo)
    return sel, no_sim


def pares(agg_p0):
    if os.path.exists(PARES):                                                  # congelados: no se re-eligen
        carga_pares(); print('P2_PARES ya congelados'); return
    cola = CA.lee_cola()
    M = mitades(agg_p0)
    out = {}
    for c in MON:
        sel, no = elige(M[c], cola['pares_franja'][c]['forzados'])
        out[c] = dict(pares=sel, no_simulables=no)
    fin = json.load(open(CA.Z + '/tanda2/TOTAL/C/finalistas_C.json'))['finalistas']
    d = dict(tipo='C_AMPLIO_P2_PARES', congelado=CA.utc(), X0={c: list(partes(fin[c]['celda'])) for c in MON}, por_moneda=out,
             agg_p0={os.path.basename(p): CA.sha(p) for p in sorted(glob.glob(agg_p0 + '/*.json'))})
    CA.atomico(PARES, json.dumps(d, indent=1))
    CA.atomico(PARES + '.sha256', CA.sha(PARES) + '  ' + os.path.basename(PARES) + '\n')
    print({c: (len([p for p in out[c]['pares'] if p['estado'] == 'SIMULABLE']), len(out[c]['pares'])) for c in MON})


def carga_pares():
    if open(PARES + '.sha256').read().split()[0] != CA.sha(PARES):
        CA.falla('P2_PARES no coincide con su sha256')
    return json.load(open(PARES))


def escribe(p, obj):
    txt = json.dumps(obj, indent=1, sort_keys=True)
    if os.path.exists(p) and open(p).read() != txt:
        CA.falla(f'{p} existe y difiere')
    CA.atomico(p, txt)


def labels_dia(dia, d):
    import calendar
    import time
    t0 = calendar.timegm(time.strptime(dia, '%Y-%m-%d'))
    p = f'{d}/labels_franja_{dia}.json'
    escribe(p, {str(t): not (13 <= ((t % 86400) // 3600) < 21) for t in range(t0, t0 + 86400, 300)})
    return p


def linea(etq, dia, x, f, d):
    return ' '.join((etq, dia, '0', f'F7_PW_X_CFG={x}', f'F7_PW_F_CFG={f}', f'F7_PW_LABELS={labels_dia(dia, d)}', 'F7_COINS=eth,sol,xrp') + ENV_BASE)


def lineas():
    """Ranura i = par SIMULABLE i de cada moneda en la MISMA corrida; moneda sin par i => X0 en ambas franjas (neutro, declarado)."""
    j = carga_pares()
    d = CA.RUN + '/p2_cfg'
    os.makedirs(d, exist_ok=True)
    sim = {c: [p for p in j['por_moneda'][c]['pares'] if p['estado'] == 'SIMULABLE'] for c in MON}
    L, mapa = [], {}
    for i in range(max(len(v) for v in sim.values())):
        h = {c: (sim[c][i] if i < len(sim[c]) else dict(us=j['X0'][c], resto=j['X0'][c])) for c in MON}
        x, f = cfg_de({c: tuple(h[c]['us']) for c in MON}), cfg_de({c: tuple(h[c]['resto']) for c in MON})
        sx = hashlib.sha256(json.dumps([x, f], sort_keys=True).encode()).hexdigest()[:8]
        etq = f'AD{i:02d}_{sx}'
        px, pf = f'{d}/{etq}_X.json', f'{d}/{etq}_F.json'
        escribe(px, x); escribe(pf, f)
        mapa[etq] = {c: dict(us=h[c]['us'], resto=h[c]['resto'], neutro=i >= len(sim[c])) for c in MON}
        L += [linea(etq, dia, px, pf, d) for dia in CA.DIAS]
    escribe(d + '/mapa_ranuras.json', mapa)
    p = CA.RUN + '/cola_P2.txt'
    txt = ''.join(x + '\n' for x in L)
    if os.path.exists(p) and open(p).read() != txt:
        CA.falla('cola_P2 existe y difiere')
    CA.atomico(p, txt)
    print(len(L))


def canario_linea():
    """PW con X == F == config de la cartera CONJUNTA ya simulada (16-N): el pegado por franja degenerado debe reproducirla."""
    d = CA.RUN + '/p2_cfg'
    os.makedirs(d, exist_ok=True)
    cfg = json.load(open(CA.Z + '/tanda2/TOTAL/C/conjunta_config.json'))
    px = d + '/canario_cfg.json'
    escribe(px, cfg)
    CA.atomico(CA.RUN + '/cola_P2CAN.txt', linea(CANARIO, CA.DIAS[0], px, px, d) + '\n')
    print(1)


def canario_compara():
    import pandas as pd
    ref = json.load(open(CA.Z + '/tanda2/TOTAL/C/conjunta_plan.json'))['etiqueta']
    dia, res, ok = CA.DIAS[0], {}, True
    for pat in ('status_motor_{d}.pkl', 'need42_{d}.json', 'ordenes_*_base_{d}.pkl'):
        a, b = CA.salidas(ref, dia, pat), CA.salidas(CANARIO, dia, pat)
        ig = len(a) == 1 and len(b) == 1 and (CA.sha(a[0]) == CA.sha(b[0]) or (pat.endswith('pkl') and pd.read_pickle(a[0]).equals(pd.read_pickle(b[0]))))
        res[pat.format(d=dia)] = bool(ig)
        ok &= bool(ig)
    CA.atomico(CA.RUN + '/canario_p2.json', json.dumps(dict(ok=ok, ref=ref, ficheros=res, t=CA.utc()), indent=1))
    if not ok:
        CA.falla(f'canario P2 distinto de la CONJUNTA: {res}')
    print('CANARIO P2 OK')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'sella':
        sella(); print('sellado', SELLO)
    elif a[0] == 'verifica':
        verifica(); print('SELLO P2 OK')
    elif a[0] == 'celdas-p0':
        print(','.join(celdas_p0(a[1], a[2])))
    elif a[0] == 'pares':
        pares(a[1])
    elif a[0] == 'lineas':
        lineas()
    elif a[0] == 'canario-linea':
        canario_linea()
    elif a[0] == 'canario-compara':
        canario_compara()
    else:
        CA.falla('subcomando desconocido')
