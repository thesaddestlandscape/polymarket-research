#!/usr/bin/env python3
"""f7_agrega_moneda.py COIN [args de f7_agrega_v2] -- f7_agrega_v2 restringido a UNA moneda (engineer 2-Dic, contrato (5): memoria). U* es por moneda (union de lados armados de TODAS las celdas declaradas + P0), asi que el resultado
de una moneda es IDENTICO al de la corrida con las 3 (se comprueba con test sobre celdas reales). NO edita f7_agrega_v2.py (lo usan procesos vivos): fija su MON en el proceso."""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
coin = sys.argv[1].lower()
assert coin in ('eth', 'sol', 'xrp')
sys.argv = [sys.argv[0]] + sys.argv[2:]
import f7_agrega_v2 as V  # noqa: E402
V.MON = (coin,)
V.main()
