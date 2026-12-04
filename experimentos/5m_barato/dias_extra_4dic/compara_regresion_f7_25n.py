#!/usr/bin/env python3
"""compara_regresion_f7_25n.py CELDA -- regresion F7 25-N (celda deep): sim v4 (F7_SIN_EXCLUIR=1, raiz f4_dias_extra) + f7_units_v4 frente a lo SELLADO de tanda2 (f4/motor, f4/f7/units). Pasa (rc 0) si ordenes_*, deep_v2_* y units/{celda}_2026-11-25.pkl tienen igual sha256 y frec_2026-11-25.json es igual salvo t_seg/sha/sello."""
import sys, glob, json, hashlib, os
C = sys.argv[1]; D = '2026-11-25'; B = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/'; A = B + 'f4/motor/' + C + '/'; N = B + 'f4_dias_extra/motor/' + C + '/'
sh = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]; ok, bad = [], []
def cmp(pa, pb):
    (ok if os.path.exists(pa) and os.path.exists(pb) and sh(pa) == sh(pb) else bad).append(f'{os.path.basename(pa)} {sh(pa) if os.path.exists(pa) else "NA"} vs {sh(pb) if os.path.exists(pb) else "NA"}')
for pa in sorted(glob.glob(A + f'*_inf/ordenes_*_{D}.pkl') + glob.glob(A + f'*_inf/deep_v2_{D}.pkl')): cmp(pa, pa.replace(A, N))
cmp(B + f'f4/f7/units/{C}_{D}.pkl', B + f'f4_dias_extra/f7/units/{C}_{D}.pkl')
def dif(x, y, p=''):
    if isinstance(x, dict) and isinstance(y, dict):
        for k in sorted(set(x) | set(y)):
            if k == 't_seg' or 'sha' in k or 'sello' in k: continue
            yield from dif(x.get(k), y.get(k), p + '/' + k)
    elif x != y: yield p
for pa in sorted(glob.glob(A + f'*_inf/frec_{D}.json')):
    pb = pa.replace(A, N); d = list(dif(json.load(open(pa)), json.load(open(pb)))) if os.path.exists(pb) else ['falta']
    (ok if not d else bad).append(f'{os.path.basename(pa)} ' + ('identico' if not d else 'DIFIERE ' + ','.join(d[:8])))
# ronda 7 (code-review): exige >=1 ordenes_* y >=1 frec_DIA.json COMPARADOS y el MISMO conjunto de ficheros en A y B (una raiz vacia o con ficheros de menos ya no pasa por vacuidad)
_pat = (f'*_inf/ordenes_*_{D}.pkl', f'*_inf/frec_{D}.json'); _ra = 'A'; _rb = 'N'
_sa = {os.path.relpath(p, A) for q in _pat for p in glob.glob(A + q)}; _sb = {os.path.relpath(p, N) for q in _pat for p in glob.glob(N + q)}
if _sa != _sb: bad.append('conjuntos de ficheros distintos A-B: solo A %s; solo B %s' % (sorted(_sa - _sb)[:4], sorted(_sb - _sa)[:4]))
if not any(x.startswith('ordenes_') for x in ok): bad.append('ningun ordenes_* comparado')
if not any(x.startswith('frec_') for x in ok): bad.append('ningun frec_DIA.json comparado')
print(json.dumps(dict(celda=C, dia=D, identicos=ok, diferencias=bad), indent=1)); sys.exit(1 if bad or not ok else 0)
