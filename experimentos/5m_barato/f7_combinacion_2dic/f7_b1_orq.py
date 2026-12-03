#!/usr/bin/env python3
"""f7_b1_orq.py (engineer 3-Dic; B1 PREPARADO, NO LANZADO) -- ejecuta el orquestador f7_orq_v2 SIN editarlo para la cola B1: solo amplia DIAS_OK en memoria a 18/24-N y fija --runner run_f7_dia_b1.sh.
Mismos reintentos/plazo/ventanas/manifiesto/checkpoint del orquestador (estado idempotente: relanzar retoma). Uso: python3 -I -B f7_b1_orq.py --cola .../B1/cola_B1.txt --estado .../B1/estado --plazo ISO --job-id F7B1"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import f7_orq_v2 as O  # noqa: E402
O.DIAS_OK = ('2026-11-18', '2026-11-24')
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--runner' not in a:
        a += ['--runner', os.path.join(AQUI, 'run_f7_dia_b1.sh')]
    sys.exit(O.main(a))
