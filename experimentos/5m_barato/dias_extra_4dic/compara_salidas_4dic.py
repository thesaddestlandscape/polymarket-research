#!/usr/bin/env python3
"""compara_salidas_4dic.py DIR_A DIR_B DIA -- compara dos raices de salida de UNA celda (cada una con <x>_inf/): conjunto de ficheros *DIA* SIMETRICO (salvo prefijos explicitos de compara_comun_4dic.IGNORAR_FICHEROS_PREFIJO), ordenes_/deep_v2_/status/hook por sha o DataFrame.equals, y *.json igual salvo claves de compara_comun_4dic.IGNORAR_JSON (lista explicita). Exige >=1 ordenes_* y >=1 frec_DIA.json. rc 0 = identicas."""
import sys, glob, json, hashlib, os
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import compara_comun_4dic as CC
A, B, D = sys.argv[1:4]; ok, bad = [], []
sh = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]
SA, SB = CC.conjunto(A, (f'*_inf/*{D}*',)), CC.conjunto(B, (f'*_inf/*{D}*',))
for rel in sorted(SA & SB):
    pa, pb = A.rstrip('/') + '/' + rel, B.rstrip('/') + '/' + rel; n = os.path.basename(pa)
    if n.endswith('.json'): e = not list(CC.dif(json.load(open(pa)), json.load(open(pb))))
    elif sh(pa) == sh(pb): e = True
    else:
        try: xa, xb = pd.read_pickle(pa), pd.read_pickle(pb); e = xa.equals(xb) if hasattr(xa, 'equals') else str(xa) == str(xb)
        except Exception: e = False
    (ok if e else bad).append(n)
if SA != SB: bad.append('conjuntos distintos A-B: solo A %s; solo B %s' % (sorted(SA - SB)[:4], sorted(SB - SA)[:4]))
if not any(x.startswith('ordenes_') for x in ok): bad.append('ningun ordenes_* comparado')
if not any(x.startswith('frec_') for x in ok): bad.append('ningun frec_DIA.json comparado')
print(f'{len(ok)} identicos, {len(bad)} difieren', bad[:6]); sys.exit(1 if bad or not ok else 0)
