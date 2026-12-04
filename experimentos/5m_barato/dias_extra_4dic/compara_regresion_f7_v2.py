#!/usr/bin/env python3
"""compara_regresion_f7_v2.py CELDA [DIA=2026-11-25] -- comparador v2 de la regresion F7 (referencia para regresiones futuras). Sellado (f4/) frente a raiz f4_dias_extra/.
 ordenes_*, deep_v2_*: sha256 identico. frec_DIA.json: igual salvo t_seg y claves sha/sello. UNIT (units/{celda}_{dia}.pkl = (U, meta, R)): U y R con DataFrame.equals; meta igual salvo meta['celda'], donde basta que el SUFIJO (nombre de celda sin ruta) sea igual (la ruta de f4/ vs f4_dias_extra/ es lo unico que cambia). rc 0 = identico; 1 = difiere (lista)."""
import sys, glob, json, hashlib, os
import pandas as pd
C = sys.argv[1]; D = sys.argv[2] if len(sys.argv) > 2 else '2026-11-25'; B = os.environ.get('F7REG_BASE', '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/')
A = B + 'f4/motor/' + C + '/'; N = B + 'f4_dias_extra/motor/' + C + '/'; ok, bad = [], []
sh = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]
def cmp(pa, pb):
    e = os.path.exists(pa) and os.path.exists(pb) and sh(pa) == sh(pb); (ok if e else bad).append(f'{os.path.basename(pa)} {sh(pa) if os.path.exists(pa) else "NA"} vs {sh(pb) if os.path.exists(pb) else "NA"}')
for pa in sorted(glob.glob(A + f'*_inf/ordenes_*_{D}.pkl') + glob.glob(A + f'*_inf/deep_v2_{D}.pkl')): cmp(pa, pa.replace(A, N))
def dif(x, y, p=''):
    if isinstance(x, dict) and isinstance(y, dict):
        for k in sorted(set(x) | set(y)):
            if k == 't_seg' or 'sha' in k or 'sello' in k: continue
            yield from dif(x.get(k), y.get(k), p + '/' + k)
    elif x != y: yield p
for pa in sorted(glob.glob(A + f'*_inf/frec_{D}.json')):
    pb = pa.replace(A, N); d = list(dif(json.load(open(pa)), json.load(open(pb)))) if os.path.exists(pb) else ['falta']; (ok if not d else bad).append(f'{os.path.basename(pa)} ' + ('identico' if not d else 'DIFIERE ' + ','.join(d[:8])))
def unit(pa, pb):
    if not (os.path.exists(pa) and os.path.exists(pb)): bad.append('unit falta'); return
    (Ua, ma, Ra), (Ub, mb, Rb) = pd.read_pickle(pa), pd.read_pickle(pb); d = []
    if not Ua.equals(Ub): d.append('U')
    if not Ra.equals(Rb): d.append('R')
    ca, cb = str(ma.get('celda', '')), str(mb.get('celda', '')); ma2 = {k: v for k, v in ma.items() if k != 'celda'}; mb2 = {k: v for k, v in mb.items() if k != 'celda'}
    if os.path.basename(ca.rstrip('/')) != os.path.basename(cb.rstrip('/')) and ca.split(C)[-1] != cb.split(C)[-1] : d.append('meta.celda(sufijo)')
    if str(ma2) != str(mb2): d.append('meta')
    (ok if not d else bad).append(f'unit {os.path.basename(pa)} ' + ('U/R equals, meta igual salvo prefijo de ruta de celda' if not d else 'DIFIERE ' + ','.join(d)))
unit(B + f'f4/f7/units/{C}_{D}.pkl', B + f'f4_dias_extra/f7/units/{C}_{D}.pkl')
# ronda 7 (code-review): exige >=1 ordenes_* y >=1 frec_DIA.json COMPARADOS y el MISMO conjunto de ficheros en A y B (una raiz vacia o con ficheros de menos ya no pasa por vacuidad)
_pat = (f'*_inf/ordenes_*_{D}.pkl', f'*_inf/frec_{D}.json'); _ra = 'A'; _rb = 'N'
_sa = {os.path.relpath(p, A) for q in _pat for p in glob.glob(A + q)}; _sb = {os.path.relpath(p, N) for q in _pat for p in glob.glob(N + q)}
if _sa != _sb: bad.append('conjuntos de ficheros distintos A-B: solo A %s; solo B %s' % (sorted(_sa - _sb)[:4], sorted(_sb - _sa)[:4]))
if not any(x.startswith('ordenes_') for x in ok): bad.append('ningun ordenes_* comparado')
if not any(x.startswith('frec_') for x in ok): bad.append('ningun frec_DIA.json comparado')
print(json.dumps(dict(celda=C, dia=D, identicos=ok, diferencias=bad), indent=1)); sys.exit(1 if bad or not ok else 0)
