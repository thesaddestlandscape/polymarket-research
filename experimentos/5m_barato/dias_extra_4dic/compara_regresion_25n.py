#!/usr/bin/env python3
"""compara_regresion_25n.py CELDA -- regresion 25-N: salida de run_f7_dia_v4.sh (F7_SIN_EXCLUIR=1, raiz f4_dias_extra) frente a la SELLADA (raiz f4). Pasa si: (1) r5_l2_2026-11-25_v3.pkl y r5_snap_..._v3.pkl == sellados (sha256), (2) cada ordenes_*_2026-11-25.pkl igual (sha256), (3) frec_2026-11-25.json igual salvo las claves/rutas EXPLICITAS de compara_comun_4dic (IGNORAR_JSON/IGNORAR_RUTAS: tiempos, fecha, huellas de codigo; sin subcadenas; los shas de contenido SI se comparan), y (4) conjuntos de ficheros A/B simetricos con >=1 ordenes_* y >=1 frec_ comparados. rc 0 = identico; rc 1 = diferencias (listadas)."""
import sys, glob, json, hashlib, os
C = sys.argv[1]; D = '2026-11-25'; F = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/'; M = F + 'sesgo_motor_29nov/ms2ref/'; A = F + 'frecuencia_30nov/f4/motor/' + C + '/'; B = os.environ.get('F4X_RUN', F + 'frecuencia_30nov/f4_dias_extra').rstrip('/') + '/motor/' + C + '/'; M3 = os.environ.get('R5_OUT', M).rstrip('/') + '/'   # ronda 17: raiz de la corrida
sh = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]; bad = []; ok = []
for a, b in ((M + f'r5_l2_{D}.pkl', M3 + f'r5_l2_{D}_v3.pkl'), (M + f'r5_snap_{D}.pkl', M3 + f'r5_snap_{D}_v3.pkl')):
    (ok if sh(a) == sh(b) else bad).append(os.path.basename(b) + ' ' + sh(a) + ' vs ' + sh(b))
for pa in sorted(glob.glob(A + f'*_inf/ordenes_*_{D}.pkl')):
    pb = pa.replace(A, B)
    if not os.path.exists(pb): bad.append('falta ' + pb); continue
    (ok if sh(pa) == sh(pb) else bad).append(os.path.basename(pa) + ' ' + sh(pa) + ' vs ' + sh(pb))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import compara_comun_4dic as CC; dif = CC.dif
for pa in sorted(glob.glob(A + f'*_inf/frec_{D}.json')):
    pb = pa.replace(A, B); d = list(dif(json.load(open(pa)), json.load(open(pb)))) if os.path.exists(pb) else ['falta']
    (ok if not d else bad).append(os.path.basename(pa) + (' identico (sin t_seg/sha/sello)' if not d else ' DIFIERE en ' + ','.join(d[:8])))
CC.valida_conjuntos(A, B, (f'*_inf/ordenes_*_{D}.pkl', f'*_inf/frec_{D}.json'), ok, bad)
print(json.dumps(dict(celda=C, dia=D, identicos=ok, diferencias=bad), indent=1)); sys.exit(1 if bad or not ok else 0)
