#!/usr/bin/env python3
"""arma_vista_mixta_4dic.py OUT --dias d@sellado|extra,... -- vista de SOLO SYMLINKS (no copia ni toca nada sellado) para f7_carteras_buscador_4dic_v4: OUT/{motor,estado,units}. Para cada dia, los ficheros del motor/units salen de la raiz sellada (f4/) o de f4_dias_extra/.
 units: 118 celdas F7 + 35 S1 (unit del dia). motor/<celda>/<subdir_inf>/: ficheros sin dia -> sellada; ficheros del dia d -> raiz elegida. estado/: cola_S1/P2 y S1|P2/hechas.txt regenerados para los dias pedidos (plantilla = lineas de 17-N; 'hechas' = frec_DIA.json existe en la raiz del dia); resto de estado/ = symlink a lo sellado.
 Fail-closed: lista y devuelve rc 3 si falta alguna unit F7/S1 o motor de un dia pedido. EVAL >=26-N rechazado. Uso del buscador: BUSC_F4M=OUT/motor BUSC_EST=OUT/estado BUSC_UNITS=OUT/units BUSC_DEV=d1,d2,.. [BUSC_CE_OUT=dir de tablas] python3 f7_carteras_buscador_4dic_v4.py ..."""
import os, sys, glob, json, argparse, re
B = os.environ.get('VISTA_BASE', '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/').rstrip('/') + '/'   # VISTA_BASE: solo para tests (fixture)
RAIZ = {'sellado': B + 'f4/', 'extra': os.environ.get('F4X_RUN', B + 'f4_dias_extra').rstrip('/') + '/'}   # ronda 17: F4X_RUN = f4 de la corrida
EST0 = B + 'f4/f7/c_amplio_3dic/estado/'; MAN = B + 'f4/f7/c_amplio_3dic/combos_exhaustivos_4dic/manifest_tabla.json'
ap = argparse.ArgumentParser(); ap.add_argument('out'); ap.add_argument('--dias', required=True); a = ap.parse_args()
fu = {}
for t in a.dias.split(','):
    d, _, r = t.partition('@'); r = r or 'sellado'
    if d >= '2026-11-26': sys.exit('EVAL/ciegos precintados: ' + d)
    if r not in RAIZ: sys.exit('raiz desconocida ' + r)
    fu[d] = r
f7 = json.load(open(MAN))['celdas']
tpl = {blo: [l.split() for l in open(EST0 + f'cola_{blo}.txt') if l.split()[1] == '2026-11-17'] for blo in ('S1', 'P2')}
s1 = [t[0] for t in tpl['S1']]; p2 = [t[0] for t in tpl['P2']]; falta = []; incompletas = []   # S1/P2: celda-dia sin sim (p.ej. 3 celdas S1 sin 16-N sellado) = incompleta, el buscador la OMITE (missing != 0); F7 o motor ausente = fail-closed
def ln(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if os.path.islink(dst) or os.path.exists(dst): os.remove(dst)
    os.symlink(src, dst)
for c in f7 + s1:
    for d, r in fu.items():
        src = f"{RAIZ[r]}f7/units/{c}_{d}.pkl"
        (ln(src, f'{a.out}/units/{c}_{d}.pkl') if os.path.exists(src) else (falta if c in f7 else incompletas).append(f'unit {c}_{d}@{r}'))
for c in f7 + s1 + p2:
    sd = sorted(glob.glob(RAIZ['sellado'] + f'motor/{c}/*_inf')); xd = sorted(glob.glob(RAIZ['extra'] + f'motor/{c}/*_inf'))
    nom = os.path.basename((sd or xd or [None])[0] or '')
    if not nom: falta.append(f'motor {c}'); continue
    O = f'{a.out}/motor/{c}/{nom}/'
    for f in (glob.glob(sd[0] + '/*') if sd else []):
        if not re.search(r'_\d{4}-\d{2}-\d{2}\.', os.path.basename(f)): ln(f, O + os.path.basename(f))   # ficheros SIN fecha desde lo sellado; todo fichero con fecha (los dias pedidos y cualquier EVAL/otro) se enlaza solo para los dias de --dias
    for d, r in fu.items():
        root = sd if r == 'sellado' else xd
        fs = glob.glob(root[0] + f'/*_{d}.*') if root else []
        if not fs: (falta if c in f7 else incompletas).append(f'motor {c} {d}@{r}'); continue
        for f in fs: ln(f, O + os.path.basename(f))
os.makedirs(a.out + '/estado', exist_ok=True)
for f in os.listdir(EST0):
    if f not in ('cola_S1.txt', 'cola_P2.txt', 'S1', 'P2'): ln(EST0 + f, f'{a.out}/estado/{f}')
for blo in ('S1', 'P2'):
    cola = []; hechas = []
    for d, r in fu.items():
        for t in tpl[blo]:
            l = ' '.join([t[0], d] + t[2:]); cola.append(l)
            sdirs = glob.glob(RAIZ[r] + f'motor/{t[0]}/*_inf/frec_{d}.json')
            if sdirs: hechas.append(l)
    open(f'{a.out}/estado/cola_{blo}.txt', 'w').write('\n'.join(cola) + '\n'); os.makedirs(f'{a.out}/estado/{blo}', exist_ok=True)
    for f in os.listdir(EST0 + blo):
        if f != 'hechas.txt': ln(EST0 + blo + '/' + f, f'{a.out}/estado/{blo}/{f}')
    open(f'{a.out}/estado/{blo}/hechas.txt', 'w').write('\n'.join(hechas) + '\n')
json.dump(dict(dias=fu, n_f7=len(f7), n_s1=len(s1), n_p2=len(p2), falta=falta, incompletas_s1_p2=incompletas), open(a.out + '/vista_manifest.json', 'w'), indent=1)
print('vista', a.out, 'dias', fu, 'FALTAN', len(falta), falta[:6], 'incompletas S1/P2', len(incompletas)); sys.exit(3 if falta else 0)
