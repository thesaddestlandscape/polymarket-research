#!/usr/bin/env python3
"""a_r1ws_cola.py (3-Dic, engineer) -- genera la COLA (formato f7_orq_v2) del brazo A sobre una LISTA de configs F7 (salida de A1c8/B/C): para cada celda y dia pedidos toma la linea de las colas F7 (mismo W y mismo entorno, p. ej. F7_CFG_POR_MONEDA)
y la reescribe como celda `AR_<celda>` con A_R1WS_MODE=<modo> (el control NO se re-simula: ya existe en f4/motor/<celda>). Idempotente: solo escribe lineas nuevas por (celda, dia). Presupuesto de computo explicito.
Uso: python3 -I -B a_r1ws_cola.py --colas COLA1,COLA2 --celdas LISTA.txt|'*' --dias d1,d2 [--modo A] [--min-job 3.5] --out cola.txt [--lista-salida]
Solo DEV/EVAL (16/17/25/26/27/28-N). 0 simulaciones aqui."""
import argparse
import json
import os
import sys

DIAS = ('2026-11-16', '2026-11-17', '2026-11-25', '2026-11-26', '2026-11-27', '2026-11-28')


def lee_colas(paths):
    L = {}
    for p in paths:
        for l in open(p):
            s = ' '.join(l.split())
            if not s or s.startswith('#'):
                continue
            t = s.split()
            if len(t) >= 3 and t[1] in DIAS:
                L.setdefault((t[0], t[1]), t)
    return L


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--colas', required=True); ap.add_argument('--celdas', required=True); ap.add_argument('--dias', required=True); ap.add_argument('--modo', default='A'); ap.add_argument('--min-job', type=float, default=3.5)
    ap.add_argument('--out', required=True); ap.add_argument('--th', default=None)
    a = ap.parse_args()
    dias = [d for d in a.dias.split(',') if d]
    if any(d not in DIAS for d in dias):
        raise SystemExit('dias fuera de DEV/EVAL (fail-closed)')
    L = lee_colas(a.colas.split(','))
    cel = sorted({c for c, _ in L}) if a.celdas == '*' else [x.strip() for x in open(a.celdas) if x.strip() and not x.startswith('#')]
    lineas, faltan = [], []
    for c in cel:
        for d in dias:
            t = L.get((c, d))
            if t is None:
                faltan.append((c, d)); continue
            env = [x for x in t[3:] if not x.startswith('A_R1WS_')] + [f'A_R1WS_MODE={a.modo}'] + ([f'A_R1WS_TH={a.th}'] if a.th else [])
            lineas.append(f'AR{"" if a.modo == "A" else "_" + a.modo}_{c} {d} {t[2]} ' + ' '.join(env))
    ya = set()
    if os.path.exists(a.out):
        ya = {' '.join(l.split()) for l in open(a.out)}
    nuevas = [l for l in lineas if l not in ya]
    with open(a.out, 'a') as f:
        for l in nuevas:
            f.write(l + '\n')
    n = len(lineas)
    pres = dict(celdas=len(cel), dias=len(dias), jobs=n, jobs_nuevos=len(nuevas), faltan_en_colas=len(faltan), min_por_job=a.min_job, horas_total=round(n * a.min_job / 60, 2), nota='1 job a la vez (cron_pesado), sin contar espera por jobs de F7')
    print(json.dumps(pres)); json.dump(pres, open(a.out + '.presupuesto.json', 'w'), indent=1)
    if faltan:
        print('SIN LINEA EN COLAS:', faltan[:5], '...' if len(faltan) > 5 else '', file=sys.stderr)


if __name__ == '__main__':
    main()
