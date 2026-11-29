#!/usr/bin/env python3
"""cinta_invariancia_29nov.py -- compara cada cinta_manifest_DIA (cinta V2+V3 nueva) con baseline_cinta_previa.json (cinta previa). ETH y todos los dias <=22-Nov deben ser IDENTICOS por sha256 (filas ordenadas); SOL/XRP <=22-Nov deben tener las MISMAS filas que la previa (si la previa tenia 0 y la nueva tiene >0 es 'amplia' y se lista). Escribe cinta/invariancia.json. Solo lee."""
import json, glob, os, sys
B = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/cierre_29nov/cinta/'
base = json.load(open(B + 'baseline_cinta_previa.json'))['dias']; res = {}; ok = True
for f in sorted(glob.glob(B + 'cinta_manifest_*.json')):
    m = json.load(open(f)); d = m['dia']; b = base.get(d)
    if b is None: res[d] = 'sin baseline'; continue
    r = {}
    for c, nuevo in m['por_moneda'].items():
        pb = b.get(c); filas0 = pb['filas'] if pb else 0
        if filas0 and (pb['sha256'] != nuevo['sha256']): r[c] = 'DIFIERE'; ok = False if c == 'eth' or d <= '2026-11-22' else ok
        elif filas0: r[c] = 'IDENTICO'
        else: r[c] = f"previa 0 filas, nueva {nuevo['filas_tape']}" + (' (DIFIERE de lo previo vacio)' if (d <= '2026-11-22' and nuevo['filas_tape'] and c != 'eth') else '')
    res[d] = r
    if d <= '2026-11-22' and any(v == 'DIFIERE' for v in r.values()): ok = False
json.dump(dict(ok_eth_y_le22=ok, dias=res), open(B + 'invariancia.json', 'w'), indent=1)
print('ETH y <=22-N identicos:', ok, '| dias:', len(res)); [print(d, v) for d, v in sorted(res.items())[:60]]
