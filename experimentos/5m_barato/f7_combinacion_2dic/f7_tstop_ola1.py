#!/usr/bin/env python3
"""f7_tstop_ola1.py (engineer T_STOP, 4-Dic) -- 1.a OLA de T_STOP por moneda: J0 (identidad) + J1_HOY + J2b_SOL_T120 = 7 dia-sims (COMBOS_EXHAUSTIVOS_4dic.md, cola_sim_exacta). Solo simulacion: 0 ordenes, 0 red. No edita nada sellado.
J0 = 2026-11-16, PW con ETIQUETAS POR MONEDA distintas pero X == F == config de la cartera CONJUNTA ya simulada y T_STOP = 60 en las 3 monedas: debe dar los MISMOS bytes que la CONJUNTA (status_motor, need42, ordenes).
J1 = HOY por moneda y franja UTC (XRP [2,13), ETH [12,22), SOL [13,21)); J2b = J1 con SOL estatica B_W1_K6R_on_G250h250_W0_c8_ninguno_G0_dup0 (X == F) y T_STOP = 120 SOLO en SOL. Dias 16/17/25-N, las 3 monedas en UNA sim (cupo 8/slug e hilo compartidos).
Etiqueta de ventana: True => F (fuera de la franja de la moneda); la ventana 5m cuenta por la hora UTC de su inicio (fin-300), como f7_camplio_p2.labels_dia. Subcomandos: prepara | sella | verifica | compara-j0 | estado [motivo]"""
import calendar
import glob
import hashlib
import json
import os
import subprocess
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import f7_camplio as CA  # noqa: E402
import f7_camplio_p2 as P2  # noqa: E402

Z = CA.Z
T = Z + '/t_stop_4dic'
CFG, RUN = T + '/cfg', T + '/estado'
SELLO = Z + '/SELLO_TSTOP_OLA1_4dic.json'
DIAS = ('2026-11-16', '2026-11-17', '2026-11-25')
ENV_BASE = P2.ENV_BASE
J0, J1, J2B = 'TSJ0_PWPC_T60', 'TSJ1_HOY_T60', 'TSJ2b_SOL_T120'
FRANJAS = {'xrp': (2, 13), 'eth': (12, 22), 'sol': (13, 21)}
HOY = {'xrp': ('W1_K6R30_off_G250_W25_c8', 'W1_K6R_on_sinG_W25_c8'),
       'eth': ('W1_K6R_off_sinG_W0_c8', 'B_W1_K6R_on_G250_W0_c8_F1_vigente_dup0'),
       'sol': ('W1_K6R30_off_sinG_W0_c8', 'W1_K6R_on_G250h250_W0_c8')}                 # (X = dentro de la franja, F = fuera)
SOL_ESTATICA = 'B_W1_K6R_on_G250h250_W0_c8_ninguno_G0_dup0'
CODIGO = ('f7_tstop.py', 'f7_porventana_pc.py', 'f7_frec_k6r_v8_ts.py', 'f7_runner_v8_ts.py', 'f7_tstop_ola1.py', 'lanza_tstop_ola1_4dic.sh', 'test_f7_tstop.py')
CONTROL = ('f7_frec_k6r_v7.py', 'f7_runner_v7.py', 'f7_frec_k6r_v7_pw.py', 'f7_runner_v7_pw.py', 'f7_porventana.py', 'f7_porm.py', 'f7_modulos_g1.py', 'run_f7_dia_v3.sh', 'f7_camplio_p2.py', 'f7_camplio.py',
           'f7_orq_v2.py', 'f7_ventana.py', 'f7_guarda_y_exec.sh', 'f7_banda_ejec.py', 'f7_g1_sello.py')
RF5 = '/root/polymarket-research/misiones/5m_barato/alpha_miner_B_F5_15nov/f5_v4_17nov/b_real_sim/ver_todos_17nov/re_f5_23nov'


def _w(p, obj):
    txt = json.dumps(obj, indent=1, sort_keys=True)
    if os.path.exists(p) and open(p).read() != txt:
        CA.falla(f'{p} existe y difiere (no se sobrescribe)')
    CA.atomico(p, txt)
    return p


def _tw(dia):
    t0 = calendar.timegm(time.strptime(dia, '%Y-%m-%d'))
    return range(t0, t0 + 86400, 300)


def labels_hoy(dia):
    """{moneda: {t_w: True si FUERA de la franja de la moneda}}."""
    return {c: {str(t): not (h0 <= ((t % 86400) // 3600) < h1) for t in _tw(dia)} for c, (h0, h1) in FRANJAS.items()}


def labels_j0(dia):
    """Etiquetas por moneda DISTINTAS y no triviales (X == F en J0: cualquiera debe dar lo mismo que la conjunta)."""
    return {c: {str(t): bool(((t // 300) * (i + 2) + i) % 7 < 3) for t in _tw(dia)} for i, c in enumerate(('eth', 'sol', 'xrp'))}


def linea(etq, dia, x, f, lab, ts):
    return ' '.join((etq, dia, '0', f'F7_PW_X_CFG={x}', f'F7_PW_F_CFG={f}', f'F7_PW_LABELS={lab}', f'F7_T_STOP_CFG={ts}', 'F7_COINS=eth,sol,xrp') + ENV_BASE)


def prepara():
    os.makedirs(CFG, exist_ok=True)
    os.makedirs(RUN, exist_ok=True)
    ts60 = _w(CFG + '/ts60.json', {'eth': 60, 'sol': 60, 'xrp': 60})
    ts120 = _w(CFG + '/ts_sol120.json', {'eth': 60, 'sol': 120, 'xrp': 60})
    conj = json.load(open(Z + '/tanda2/TOTAL/C/conjunta_config.json'))
    cj = _w(CFG + '/J0_conjunta_cfg.json', conj)
    x1 = P2.cfg_de({c: P2.partes(HOY[c][0]) for c in HOY})
    f1 = P2.cfg_de({c: P2.partes(HOY[c][1]) for c in HOY})
    hs2 = dict(HOY, sol=(SOL_ESTATICA, SOL_ESTATICA))
    x2 = P2.cfg_de({c: P2.partes(hs2[c][0]) for c in hs2})
    f2 = P2.cfg_de({c: P2.partes(hs2[c][1]) for c in hs2})
    assert all(P2.partes(n) is not None for c in HOY for n in HOY[c]) and P2.partes(SOL_ESTATICA) is not None
    px1, pf1, px2, pf2 = (_w(f'{CFG}/{n}.json', v) for n, v in (('J1_X', x1), ('J1_F', f1), ('J2b_X', x2), ('J2b_F', f2)))
    L = []
    for d in DIAS[:1]:
        L.append(linea(J0, d, cj, cj, _w(f'{CFG}/labels_J0_{d}.json', labels_j0(d)), ts60))
    open(RUN + '/cola_J0.tmp', 'w').write('\n'.join(L) + '\n')
    os.replace(RUN + '/cola_J0.tmp', RUN + '/cola_J0.txt')
    L = []
    for d in DIAS:
        lab = _w(f'{CFG}/labels_HOY_{d}.json', labels_hoy(d))
        L.append(linea(J1, d, px1, pf1, lab, ts60))
    for d in DIAS:
        L.append(linea(J2B, d, px2, pf2, f'{CFG}/labels_HOY_{d}.json', ts120))
    p = RUN + '/cola_OLA1.txt'
    txt = '\n'.join(L) + '\n'
    if os.path.exists(p) and open(p).read() != txt:
        CA.falla('cola_OLA1 existe y difiere')
    CA.atomico(p, txt)
    print('J0 1 + OLA1', len(L))


def _hashes(nombres):
    return {n: CA.sha(os.path.join(AQUI, n)) for n in nombres}


def _datos():
    d = {os.path.relpath(p, T): CA.sha(p) for p in sorted(glob.glob(CFG + '/*.json') + glob.glob(RUN + '/cola_*.txt'))}
    d['../PREREG_T_STOP_OLA1_4dic.md'] = CA.sha(Z + '/PREREG_T_STOP_OLA1_4dic.md')
    return d


def _registro():
    cmd = f"import sys, json; sys.path.insert(0, {RF5!r}); import rf5_run as R; print(json.dumps(R.verifica_registro()))"
    r = subprocess.run([sys.executable, '-I', '-c', cmd], capture_output=True, text=True, cwd='/')
    return r.stdout.strip() if r.returncode == 0 else f'ERROR {r.stderr[-200:]}'


def sella():
    if os.path.exists(SELLO):
        CA.falla('ya existe SELLO_TSTOP_OLA1 (re-sellar exige decision del chief y borrar el anterior a mano)')
    if _registro() != '[]':
        CA.falla(f'verifica_registro != []: {_registro()}')
    CA.atomico(SELLO, json.dumps(dict(tipo='SELLO_TSTOP_OLA1_4dic', sellado=CA.utc(), codigo=_hashes(CODIGO), control_no_cambian=_hashes(CONTROL), datos=_datos(), verifica_registro='[]'), indent=1, sort_keys=True))
    CA.atomico(SELLO + '.sha256', CA.sha(SELLO) + '  ' + os.path.basename(SELLO) + '\n')
    print('sellado', SELLO)


def verifica():
    try:
        if open(SELLO + '.sha256').read().split()[0] != CA.sha(SELLO):
            CA.falla('SELLO_TSTOP_OLA1 cambiado tras sellarse')
        d = json.load(open(SELLO))
    except (OSError, ValueError) as e:
        CA.falla(f'sello T_STOP ilegible ({e})')
    mal = [n for k, h in (('codigo', _hashes(CODIGO)), ('control_no_cambian', _hashes(CONTROL))) for n, v in d[k].items() if h.get(n) != v]
    mal += [n for n, v in d['datos'].items() if _datos().get(n) != v]
    if mal:
        CA.falla(f'cambiado tras el sello: {mal}')
    if _registro() != '[]':
        CA.falla(f'verifica_registro != []: {_registro()}')
    print('SELLO_TSTOP_OLA1 OK')


def compara_j0():
    """TSJ0 (PW por moneda + T_STOP 60) == CONJUNTA sellada, mismos bytes (o DataFrame igual en los pkl), 2026-11-16."""
    import pandas as pd
    ref = json.load(open(Z + '/tanda2/TOTAL/C/conjunta_plan.json'))['etiqueta']
    dia, res, ok = DIAS[0], {}, True
    for pat in ('status_motor_{d}.pkl', 'need42_{d}.json', 'ordenes_*_base_{d}.pkl'):
        a, b = CA.salidas(ref, dia, pat), CA.salidas(J0, dia, pat)
        ig = len(a) == 1 and len(b) == 1 and (CA.sha(a[0]) == CA.sha(b[0]) or (pat.endswith('pkl') and pd.read_pickle(a[0]).equals(pd.read_pickle(b[0]))))
        res[pat.format(d=dia)] = dict(igual=bool(ig), bytes_iguales=bool(len(a) == 1 and len(b) == 1 and CA.sha(a[0]) == CA.sha(b[0])), n_ref=len(a), n_j0=len(b))
        ok &= bool(ig)
    ts = CA.salidas(J0, dia, 'f7_tstop_{d}.json')
    res['f7_tstop'] = json.load(open(ts[0])) if ts else None
    ok &= bool(ts) and all(v == 60.0 for v in res['f7_tstop']['t_stop_s'].values())
    CA.atomico(RUN + '/j0.json', json.dumps(dict(ok=ok, ref=ref, ficheros=res, t=CA.utc()), indent=1))
    if not ok:
        CA.falla(f'J0 distinto de la CONJUNTA: {res}')
    print('J0 IDENTIDAD OK', res)


def estado(motivo=''):
    esperado = [(J0, DIAS[0])] + [(J1, d) for d in DIAS] + [(J2B, d) for d in DIAS]
    hechos = [(e, d) for e, d in esperado if CA.salidas(e, d, 'frec_{d}.json') and CA.salidas(e, d, 'f7_modulos_{d}.json') and CA.salidas(e, d, 'f7_tstop_{d}.json')]
    j0 = os.path.exists(RUN + '/j0.json') and json.load(open(RUN + '/j0.json')).get('ok')
    st = 'COMPLETE' if len(hechos) == len(esperado) and j0 else 'PARTIAL'
    m = dict(job_id='F7TSTOP-OLA1', estado=st, esperado=len(esperado), hechos=len(hechos), pendientes=[f'{e} {d}' for e, d in esperado if (e, d) not in hechos], j0_identidad_ok=bool(j0), motivo=motivo, t=CA.utc(),
             sello=SELLO, sello_sha256=CA.sha(SELLO) if os.path.exists(SELLO) else None, comando=f'bash {AQUI}/lanza_tstop_ola1_4dic.sh 2026-12-05T05:55:00Z')
    CA.atomico(T + '/run_manifest.json', json.dumps(m, indent=1))
    print(st, len(hechos), '/', len(esperado))


if __name__ == '__main__':
    a = sys.argv[1:] or ['verifica']
    {'prepara': prepara, 'sella': sella, 'verifica': verifica, 'compara-j0': compara_j0}.get(a[0], lambda: estado(' '.join(a[1:])) if a[0] == 'estado' else CA.falla('subcomando desconocido'))()
