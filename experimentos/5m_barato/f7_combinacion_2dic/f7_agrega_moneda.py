#!/usr/bin/env python3
"""f7_agrega_moneda.py COIN [args de f7_agrega_v2] -- f7_agrega_v2 restringido a UNA moneda (engineer 2-Dic, contrato (5): memoria). U* es por moneda (union de lados armados de TODAS las celdas declaradas + P0), asi que el resultado
de una moneda es IDENTICO al de la corrida con las 3 (se comprueba con test sobre celdas reales). NO edita f7_agrega_v2.py (lo usan procesos vivos): fija su MON en el proceso."""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
coin = sys.argv[1].lower()
assert coin in ('eth', 'sol', 'xrp')
rest = sys.argv[2:]
p0 = None
if '--p0' in rest:                                                       # ENMIENDA B/C (D3): P0 re-simulado con el cupo de B/C (celda motor/<P0>/*_inf, p. ej. P0C8); sin la opcion = P0 historico E3
    i = rest.index('--p0'); p0 = rest[i + 1]; rest = rest[:i] + rest[i + 2:]
sys.argv = [sys.argv[0]] + rest
import f7_agrega_v2 as V  # noqa: E402
V.MON = (coin,)
V.P0_CELDA = p0
V.main()
