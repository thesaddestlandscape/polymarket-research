#!/usr/bin/env python3
"""cierre_motor_29nov.py {etapa1|etapa2|adaptador|m4} DIA...   (29-Nov, ronda de cierre, ANEXO6 puntos 2/7). Re-ejecuta, SIN modificar sus ficheros, fn5bis_etapa1 / fn5bis_etapa2 / f2_adaptador5a / m4_por_moneda con la CINTA V2+V3 reconstruida
(cierre_29nov/cinta/) y SALIDAS en cierre_29nov/motor/ (nada pisa lo previo): redirige los globales de cada modulo (OUT5/OUT3/O/PB, eng_v5.PB, siml_run.PB_CINTA). PESADO (etapa1/adaptador): por scripts/cron_pesado.sh + ulimit.
m4: calcula por moneda con los dias elegibles = dias con cinta COMPLETE para esa moneda (manifest de la cinta) y escribe cierre_29nov/m4_por_moneda_v2v3.json (+ conjunto extendido con dias V1 de SOL/XRP, rotulado). 0 ordenes, 0 red."""
import sys, os, json, glob, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
BASE = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/cierre_29nov/'
CINTA = BASE + 'cinta/'; MOTOR = BASE + 'motor/'
P2 = '/root/polymarket-research-dev/misiones/5m_barato/sonda1/p2/'


def prepara_motor():
    import piloto_m1_m4 as P
    sys.path.insert(0, os.path.dirname(HERE) + '/capacidad_b_27nov')
    sys.path.insert(0, P.BK); sys.path.insert(0, P.BKE)
    import experimento_maker_bk as BKm
    sys.path.insert(0, str(BKm.D_RF5)); sys.path.insert(0, '/root/polymarket-research/misiones/5m_barato/alpha_miner_B_F5_15nov/f5_v4_17nov/b_real_sim')
    import eng_v5 as EV
    EV.PB = CINTA
    try:
        import siml_run as SR; SR.PB_CINTA = CINTA
    except ImportError: pass
    return EV


def dias_complete(coin, min_join=0.95, min_mercados=0.90):
    """Dias con cinta V2+V3 COMPLETE PARA ESA MONEDA: estado COMPLETE, join en ambos sentidos >= 0,95, mercados con fila de tape / esperados >= 0,90 (manifest de la cinta). Nada se toma por fecha."""
    out = {}
    for f in sorted(glob.glob(CINTA + 'cinta_manifest_*.json')):
        m = json.load(open(f)); e = (m.get('estado_cadena_v2v3') or {}).get(coin); pm = (m.get('por_moneda') or {}).get(coin)
        if not e or not pm: continue
        ok = (e.get('estado') == 'COMPLETE' and min(e.get('join_prints_a_cadena') or 0, e.get('join_cadena_a_prints') or 0) >= min_join and (pm.get('frac_mercados_tape') or 0) >= min_mercados)
        out[m['dia']] = dict(ok=bool(ok), estado=e.get('estado'), join=min(e.get('join_prints_a_cadena') or 0, e.get('join_cadena_a_prints') or 0), frac_mercados_tape=pm.get('frac_mercados_tape'), filas_tape=pm.get('filas_tape'))
    return out


def m4(dias_extra):
    """M4 por moneda con las CELDAS del motor sobre la cinta V2+V3 (etapa2 ya ejecutada en MOTOR). Conjunto ESTRICTO = dias COMPLETE de la moneda con celdas; EXTENDIDO = + dias V1 (18/19-Nov de SOL/XRP) si existieran, rotulado."""
    import numpy as np, pandas as pd, m4_por_moneda_28nov as M
    res = {}; G = []
    for f in sorted(glob.glob(MOTOR + 'fn5bis_celdas_*.pkl')): G.append(pd.read_pickle(f))
    G = pd.concat(G, ignore_index=True) if G else pd.DataFrame(columns=['coin', 'dia', 'motor', 'obs_nivel', 'obs_duro'])
    for c in ('eth', 'sol', 'xrp'):
        dc = dias_complete(c); con_celdas = set(G[G.coin == c].dia.unique()); elig = tuple(sorted(d for d, v in dc.items() if v['ok'] and d in con_celdas))
        r = M.evalua_moneda(G, c, elig) if elig else dict(coin=c, veredicto='INSUFFICIENT (sin dias COMPLETE con celdas)')
        r['dias_complete_cinta'] = dc; r['dias_elegibles'] = list(elig); r['dias_con_celdas_no_complete'] = sorted(con_celdas - set(elig))
        if len(G[(G.coin == c) & (G.dia.isin(elig))]):                                          # EV/diagnostico descriptivo por dia
            r['por_dia'] = {d: dict(celdas=int(len(x)), P_motor=float(x.motor.mean()), P_obs_duro=float(x.obs_duro.mean()), P_obs_nivel=float(x.obs_nivel.mean()), n_duro=int(x.obs_duro.sum()), n_motor1=int(x.motor.sum())) for d, x in G[(G.coin == c) & (G.dia.isin(elig))].groupby('dia')}
        res[c] = r
    res['btc'] = dict(veredicto='BLOCKED (motor BTC sin libros BTC en sa_ms; cinta BTC existe pero el motor no ha corrido sobre BTC)')
    json.dump(res, open(BASE + 'm4_por_moneda_v2v3.json', 'w'), indent=1, default=float)
    for c in ('eth', 'sol', 'xrp'): print(c, res[c]['veredicto'], res[c].get('dias_elegibles'))


def main(argv):
    os.makedirs(MOTOR, exist_ok=True); os.makedirs(MOTOR + 'paso3/', exist_ok=True)
    modo, dias = argv[0], argv[1:]
    sys.path.insert(0, os.path.dirname(HERE) + '/capacidad_b_27nov')
    if modo == 'etapa1':
        import fn5bis_etapa1 as F; F.OUT5 = MOTOR; prepara_motor()
        for d in dias: F.main(d)
    elif modo == 'etapa2':
        import fn5bis_etapa2 as F; F.OUT5 = MOTOR
        for d in dias: F.dia(d)
    elif modo == 'adaptador':
        import f2_adaptador5a_28nov as F; F.OUT5 = MOTOR; F.OUT3 = MOTOR + 'paso3/'; prepara_motor()
        for d in dias: F.main(d)
    elif modo == 'm4': m4(dias)
    else: raise SystemExit('modo desconocido')


if __name__ == '__main__':
    main(sys.argv[1:])
