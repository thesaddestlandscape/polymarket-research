#!/usr/bin/env python3
"""f7_ciega_cola.py (engineer 3-Dic) -- genera la cola de la confirmacion CIEGA: por dia simulable (preflight.json) las 3 celdas P0C8, BASE y X (orden fijo: un dia completo antes del siguiente).
P0C8 y BASE = EXACTAMENTE la linea de entorno de sus colas de F7 (tanda2/TOTAL/P0C8/cola_P0C8.txt y A1c8/cola_A1c8.txt, celda W1_K6R30_on_G250h1000_W0_c8), cambiando solo el dia. X = F7_CFG_POR_MONEDA=<cartera FREEZE> + F4_MODE=pcp F4_UP=vigente_sup + flags c8 (cartera por moneda JUNTA, como el ejecutor).
Uso: f7_ciega_cola.py PREFLIGHT.json OUT_COLA.txt"""
import os, sys, json
TOT = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/tanda2/TOTAL/'
BASE_CELDA = 'W1_K6R30_on_G250h1000_W0_c8'; REF = '2026-11-16'     # celda de ORIGEN en las colas de F7
CELDAS = ('CIEGA_P0C8', 'CIEGA_BASE', 'CIEGA_X')                    # nombres PROPIOS de la ciega (no chocan con celdas de F7 ni con el match de OMITIDO)
C8 = 'F7_MAX_VIVAS=8 F7_SLUG_CAP=1 F7_BANDA_EJEC=1'
def plantilla(archivo, celda):      # celda = nombre ORIGEN en la cola de F7
    for l in open(archivo):
        t = l.split()
        if len(t) > 3 and t[0] == celda and t[1] == REF: return t[2], t[3:]
    raise SystemExit(f'sin linea {celda} {REF} en {archivo}: fail-closed')
def lineas(dias, cartera, tot=TOT, coins_dia=None):
    wP, eP = plantilla(tot + 'P0C8/cola_P0C8.txt', 'P0C8'); wB, eB = plantilla(tot + 'A1c8/cola_A1c8.txt', BASE_CELDA)
    eX = ['F7_CFG_POR_MONEDA=' + cartera, 'F4_MODE=pcp', 'F4_UP=vigente_sup'] + C8.split()
    out = []
    for d in dias:
        cd = (coins_dia or {}).get(d) or ['eth', 'sol', 'xrp']; ex = [] if len(cd) == 3 else ['F7_COINS=' + ','.join(cd)]      # decision (5): dia con moneda invalida => solo las validas (NO bit a bit)
        for c, w, e in ((CELDAS[0], wP, eP), (CELDAS[1], wB, eB), (CELDAS[2], '0', eX)): out.append(' '.join([c, d, w] + e + ex))
    return out
if __name__ == '__main__':
    inf = json.load(open(sys.argv[1]))
    if inf.get('estado') != 'OK': raise SystemExit('preflight no OK: fail-closed')
    L = lineas(inf['dias_simulables'], inf['cartera']['ruta'], coins_dia=inf.get('coins_dia')); tmp = sys.argv[2] + '.tmp'; open(tmp, 'w').write('# cola CIEGA ENMIENDA2 (f7_ciega_cola.py)\n' + '\n'.join(L) + '\n'); os.replace(tmp, sys.argv[2]); print(len(L), 'jobs')
