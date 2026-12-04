#!/usr/bin/env python3
"""compara_salidas_4dic.py DIR_A DIR_B DIA -- compara dos raices de salida de UNA celda (cada una con <x>_inf/): ordenes_*_DIA.pkl, deep_v2_DIA.pkl, status_motor/hook_eventos por DataFrame.equals/sha, y frec_DIA.json igual salvo t_seg/sha/sello/ruta. rc 0 = identicas."""
import sys, glob, json, hashlib, os
import pandas as pd
A, B, D = sys.argv[1:4]; ok, bad = [], []
sh = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]
def norm(x):
    if isinstance(x, dict): return {k: norm(v) for k, v in x.items() if k not in ('t_seg', 'segundos') and 'sha' not in k and 'sello' not in k and 'path' not in k and 'ruta' not in k and 'cfg' not in k and 'PH' not in k and 'profile' not in k.lower()}
    return x
fa = sorted(glob.glob(A.rstrip('/') + f'/*_inf/*{D}*'))
for pa in fa:
    pb = pa.replace(A.rstrip('/'), B.rstrip('/'), 1); n = os.path.basename(pa)
    if not os.path.exists(pb): bad.append('falta ' + n); continue
    if n.startswith('f4_cfg') or n.startswith('f7_modulos'): continue
    if n.endswith('.json'): e = norm(json.load(open(pa))) == norm(json.load(open(pb)))
    elif sh(pa) == sh(pb): e = True
    else:
        try:
            xa, xb = pd.read_pickle(pa), pd.read_pickle(pb); e = xa.equals(xb) if hasattr(xa, 'equals') else str(xa) == str(xb)
        except Exception as ex: e = False
    (ok if e else bad).append(n)
print(f'{len(ok)} identicos, {len(bad)} difieren', bad[:6]); sys.exit(1 if bad or not ok else 0)
