#!/usr/bin/env python3
"""semillas_a_casillas_4dic.py OUT.json zonas1.json [zonas2.json ...] -- convierte las ZONAS ESTABLES del alpha-miner (nivel1_top[].centro y nivel1_mas_interior.centro de estructura F, formato '[a,b): X | resto: Y') en una spec --casillas del buscador v4: rejilla ZONAS_ESTABLES cuyas franjas parten [0,24) en los cortes de TODAS las fronteras semilla (mismos universos HOY/LIBRE/AMPLIO que US2_TODAS) y se anade a CASILLAS_DEFAULT (no la sustituye). Semillas = fronteras; el buscador decide opciones (incl. C AMPLIO y aditivas) por franja."""
import sys, json, re, os, copy, importlib.util
out, zs = sys.argv[1], sys.argv[2:]
spec = importlib.util.spec_from_file_location('b4', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'f7_carteras_buscador_4dic_v4.py')); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
cuts = {0, 24}; n = 0
for z in zs:
    for r in json.load(open(z))['resultados']:
        if r.get('estructura') != 'F': continue
        cs = [t.get('centro', '') for t in r.get('nivel1_top', [])] + [r.get('nivel1_mas_interior', {}).get('centro', '')]
        for c in cs:
            for a, b in re.findall(r'\[(\d+),(\d+)\)', c.split('|')[0]): cuts.update((int(a), int(b))); n += 1
cuts = sorted(cuts); fr = {f'{a:02d}-{b:02d}': [[a, b]] for a, b in zip(cuts, cuts[1:])}
S = copy.deepcopy(m.CASILLAS_DEFAULT); base = next(r for r in S['rejillas'] if r['id'] == 'US2_TODAS')
S['rejillas'].insert(0, dict(id='ZONAS_ESTABLES', franjas=fr, fase=base['fase'], estado=None, universos=copy.deepcopy(base['universos'])))
json.dump(S, open(out, 'w'), indent=1); print('semillas', n, 'cortes', cuts, 'franjas', len(fr))
