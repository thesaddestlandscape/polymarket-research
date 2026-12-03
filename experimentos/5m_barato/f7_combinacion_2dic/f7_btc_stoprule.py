#!/usr/bin/env python3
"""f7_btc_stoprule.py [--evalua | --filtra TIER] -- (engineer 2-Dic noche; F7-BTC ENMIENDA A4: autonomia) SR1 del prereg BTC evaluada SIN persona, lado conservador.
SR1: (i) carreras ganadas BTC (f4_btc_carreras, margenes tf-tau de los rellenos de P0B con salto adverso previo, DEV 16/17/25-N) con cota INFERIOR < 0,5 => AVISO_PCP; (ii) ninguna celda PCP de T1 (F4_MODE=pcp) con EV ponderado por EUR (Σpnl/Σcoste de rellenos, 3 dias DEV)
mayor que P0B => AVISO_PCP; (iii) cualquier dato que falte => AVISO_PCP (missing != OK). ENMIENDA A5: SOLO INFORMATIVA: escribe STOPRULE.json y el latido la muestra; NUNCA filtra colas (T2..T4 completas; nada de successive halving). La decision es de Javi.
EV ponderado de rellenos = PROXY (no es el EV incondicional por lado armado del agregador de B); solo decide el gasto de sims, NO es una cifra de resultado. Escribe tanda/STOPRULE.json. 0 red, 0 ordenes."""
import csv
import glob
import json
import os
import subprocess
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.dont_write_bytecode = True
R = os.environ.get('F7_BTC_ROOT', '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7btc')
DEV = ('2026-11-16', '2026-11-17', '2026-11-25')
CARRERAS_MIN = 0.5
F4C = '/root/polymarket-research-dev-bk-f4/experimentos/5m_barato/f4_precursor/f4_btc_carreras.py'
CP = os.environ.get('F7_CP', '/root/polymarket-research/scripts/cron_pesado.sh')


def ev_pond(pkls):
    """Σpnl/Σcoste sobre rellenos (q>1e-3) de los pkl dados (un pkl por dia). None si no hay coste."""
    import pandas as pd
    pnl = cost = 0.0; n = 0
    for p in pkls:
        d = pd.read_pickle(p); f = d[d.q > 1e-3]
        if len(f) and (f.pnl.isna().any() or f.cost.isna().any()):
            return None, 0                                             # missing != 0
        pnl += float(f.pnl.sum()); cost += float(f.cost.sum()); n += len(f)
    return (pnl / cost if cost > 0 else None), n


def pkls_celda(celda, dias=DEV, motor=None):
    motor = motor or (R + '/motor/')
    out = []
    for d in dias:
        g = sorted(glob.glob(f'{motor}{celda}/*/ordenes_*_base_{d}.pkl'))
        if len(g) != 1:
            return None
        out.append(g[0])
    return out


def decide(carreras_inf, ev_p0b, ev_pcp):
    """ev_pcp: dict celda -> EV ponderado (None si incompleta). Devuelve (decision, motivos)."""
    m = []
    if carreras_inf is None:
        m.append('carreras BTC no evaluables')
    elif carreras_inf < CARRERAS_MIN:
        m.append(f'carreras cota inf {carreras_inf:.3f} < {CARRERAS_MIN}')
    if ev_p0b is None:
        m.append('EV de P0B no evaluable')
    else:
        buenas = {c: v for c, v in ev_pcp.items() if v is not None and v > ev_p0b}
        if not buenas:
            m.append(f'ninguna celda PCP de T1 supera a P0B (EV pond {ev_p0b:.4f}; evaluadas {sum(v is not None for v in ev_pcp.values())}/{len(ev_pcp)})')
    return ('AVISO_PCP' if m else 'PCP_OK'), m


def carreras_p0b(celda_p0b='P0B_BTC'):
    """Genera (si faltan) los margenes por dia con cron_pesado y llama a f4_btc_carreras. Devuelve cota inferior (carreras) o None."""
    os.makedirs(R + '/carreras', exist_ok=True); rows = []
    for d in DEV:
        csvp = f'{R}/carreras/margenes_{celda_p0b}_{d}.csv'
        pk = pkls_celda(celda_p0b, (d,))
        if pk is None:
            return None
        if not os.path.exists(csvp):
            for _ in range(12):
                subprocess.run([CP, 'bash', '-c', f'ulimit -v 3500000; cd {AQUI}; exec nice -n 19 ionice -c3 python3 -I -B f7_btc_margenes.py {d} {pk[0]} --out {csvp}'], capture_output=True)
                if os.path.exists(csvp):
                    break
            if not os.path.exists(csvp):
                return None
        rows += list(csv.DictReader(open(csvp)))
    allc = R + f'/carreras/margenes_{celda_p0b}_DEV.csv'
    with open(allc, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['dia', 'coin', 'margen_ms', 'tau', 'tf', 'motivo_fin']); w.writeheader(); w.writerows(rows)
    out = R + '/carreras/btc_carreras_DEV.json'
    r = subprocess.run([sys.executable, '-I', '-B', F4C, '--margenes', allc, '--out', out], capture_output=True, text=True)
    if r.returncode != 0 or not os.path.exists(out):
        return None
    d = json.load(open(out)); c = (d.get('carreras_btc') or {}).get('cota_inf')
    return None if not c else c['carreras']


def evalua(tanda=None):
    sys.path.insert(0, AQUI); import f7_btc_cfg as CF
    tanda = tanda or (R + '/tanda'); os.makedirs(tanda, exist_ok=True)
    p0 = pkls_celda('P0B_BTC'); ev0, n0 = ev_pond(p0) if p0 else (None, 0)
    pcp = {}
    celdas = sorted({l.split()[0] for l in CF.cola_tier('T1') if 'F4_MODE=pcp' in l} | {l.split()[0] for l in CF.cola_tier('T0') if 'F4_MODE=pcp' in l})
    for c in celdas:
        k = pkls_celda(c); pcp[c] = ev_pond(k)[0] if k else None
    ci = carreras_p0b()
    dec, mot = decide(ci, ev0, pcp)
    res = dict(decision=dec, motivos=mot, carreras_cota_inf=ci, ev_pond_p0b=ev0, n_rellenos_p0b=n0, ev_pond_pcp=pcp, nota='PROXY de rellenos para decidir gasto de sims; no es resultado ni confirmacion')
    json.dump(res, open(tanda + '/STOPRULE.json.tmp', 'w'), indent=1); os.replace(tanda + '/STOPRULE.json.tmp', tanda + '/STOPRULE.json')
    return res


def filtra(lineas, decision):
    """ENMIENDA A5: NO poda (identidad). Se conserva solo por compatibilidad; el lanzador ya no la usa."""
    return list(lineas)


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '--filtra':
        d = json.load(open(R + '/tanda/STOPRULE.json'))['decision']; sys.stdout.write('\n'.join(filtra([l.rstrip('\n') for l in sys.stdin if l.strip()], d)) + '\n')
    else:
        r = evalua(); print(json.dumps(r, indent=1, default=str))
