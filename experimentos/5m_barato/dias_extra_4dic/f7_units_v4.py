#!/usr/bin/env python3
"""f7_units_v4.py CELDA DIA [--motor-root R] [--units-root U] -- (4-Dic, engineer, OK Javi) copia versionada del camino que genera units/{celda}_{dia}.pkl: MISMO codigo que f7_agrega_v2.carga_real (bk_f4_agrega.carga -> bk_frec_markout.unidades), con la cache apuntada a otra raiz.
 motor-root (defecto f4_dias_extra/): contiene motor/<celda>/*_inf/ (salida de run_f7_dia_v4); units-root (defecto f4_dias_extra/f7/): escribe units/{celda}_{dia}.pkl. Para REGRESION: --motor-root <f4 sellado> --units-root <scratch>/ y comparar el pkl con f4/f7/units/. Solo lectura de la salida del motor; 0 red."""
import sys, os, glob, argparse
BKE = '/root/polymarket-research-dev-bk-f4/experimentos/5m_barato/b_k_ejecutor'; sys.path[:0] = [BKE]
import bk_f4_agrega as AG  # noqa: E402
B = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/'
ap = argparse.ArgumentParser(); ap.add_argument('celda'); ap.add_argument('dia'); ap.add_argument('--motor-root', default=B + 'f4_dias_extra/'); ap.add_argument('--units-root', default=B + 'f4_dias_extra/f7/'); a = ap.parse_args()
s = sorted(glob.glob(a.motor_root + f'motor/{a.celda}/*_inf'))
if len(s) != 1: sys.exit(f'celda {a.celda}: {len(s)} directorios motor/{a.celda}/*_inf (se exige exactamente 1) en {a.motor_root}')
if a.dia >= '2026-11-26' : sys.exit('EVAL/ciegos precintados')
AG.F4 = a.units_root; AG.CELDAS[a.celda] = s[0] + '/'
U, O, R, faltan = AG.carga(a.celda, [a.dia])
if faltan: sys.exit(f'FALTA frec_{a.dia}.json en {s[0]}')
print('units OK', a.celda, a.dia, 'filas U', len(U), 'ordenes', len(R), '->', a.units_root + f'units/{a.celda}_{a.dia}.pkl')
