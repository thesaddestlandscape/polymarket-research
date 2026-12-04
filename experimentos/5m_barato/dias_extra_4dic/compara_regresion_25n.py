#!/usr/bin/env python3
"""compara_regresion_25n.py CELDA -- regresion 25-N: salida de run_f7_dia_v4.sh (F7_SIN_EXCLUIR=1, raiz f4_dias_extra) frente a la SELLADA (raiz f4). Pasa si: (1) r5_l2_2026-11-25_v3.pkl y r5_snap_..._v3.pkl == sellados (sha256), (2) cada ordenes_*_2026-11-25.pkl igual (sha256), (3) frec_2026-11-25.json igual salvo claves t_seg y las que contienen 'sha'/'sello'. rc 0 = identico; rc 1 = diferencias (listadas)."""
import sys, glob, json, hashlib, os
C = sys.argv[1]; D = '2026-11-25'; F = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/'; M = F + 'sesgo_motor_29nov/ms2ref/'; A = F + 'frecuencia_30nov/f4/motor/' + C + '/'; B = F + 'frecuencia_30nov/f4_dias_extra/motor/' + C + '/'
sh = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]; bad = []; ok = []
for a, b in ((M + f'r5_l2_{D}.pkl', M + f'r5_l2_{D}_v3.pkl'), (M + f'r5_snap_{D}.pkl', M + f'r5_snap_{D}_v3.pkl')):
    (ok if sh(a) == sh(b) else bad).append(os.path.basename(b) + ' ' + sh(a) + ' vs ' + sh(b))
for pa in sorted(glob.glob(A + f'*_inf/ordenes_*_{D}.pkl')):
    pb = pa.replace(A, B)
    if not os.path.exists(pb): bad.append('falta ' + pb); continue
    (ok if sh(pa) == sh(pb) else bad).append(os.path.basename(pa) + ' ' + sh(pa) + ' vs ' + sh(pb))
def dif(x, y, p=''):
    if isinstance(x, dict) and isinstance(y, dict):
        for k in sorted(set(x) | set(y)):
            if k == 't_seg' or 'sha' in k or 'sello' in k: continue
            yield from dif(x.get(k), y.get(k), p + '/' + k)
    elif x != y: yield p
for pa in sorted(glob.glob(A + f'*_inf/frec_{D}.json')):
    pb = pa.replace(A, B); d = list(dif(json.load(open(pa)), json.load(open(pb)))) if os.path.exists(pb) else ['falta']
    (ok if not d else bad).append(os.path.basename(pa) + (' identico (sin t_seg/sha/sello)' if not d else ' DIFIERE en ' + ','.join(d[:8])))
# ronda 7 (code-review): exige >=1 ordenes_* y >=1 frec_DIA.json COMPARADOS y el MISMO conjunto de ficheros en A y B (una raiz vacia o con ficheros de menos ya no pasa por vacuidad)
_pat = (f'*_inf/ordenes_*_{D}.pkl', f'*_inf/frec_{D}.json'); _ra = 'A'; _rb = 'B'
_sa = {os.path.relpath(p, A) for q in _pat for p in glob.glob(A + q)}; _sb = {os.path.relpath(p, B) for q in _pat for p in glob.glob(B + q)}
if _sa != _sb: bad.append('conjuntos de ficheros distintos A-B: solo A %s; solo B %s' % (sorted(_sa - _sb)[:4], sorted(_sb - _sa)[:4]))
if not any(x.startswith('ordenes_') for x in ok): bad.append('ningun ordenes_* comparado')
if not any(x.startswith('frec_') for x in ok): bad.append('ningun frec_DIA.json comparado')
print(json.dumps(dict(celda=C, dia=D, identicos=ok, diferencias=bad), indent=1)); sys.exit(1 if bad or not ok else 0)
