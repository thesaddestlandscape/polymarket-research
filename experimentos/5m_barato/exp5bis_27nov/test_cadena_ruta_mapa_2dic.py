#!/usr/bin/env python3
"""2-Dic (engineer, item 1a): el mapa token->moneda de cadena_v2v3 sale de la ms2 del precinto (existe de madrugada) con fallback a sa_ms2 y a la v1 (10:44Z del dia+1); mismo mapa. python3 -I -B test_cadena_ruta_mapa_2dic.py"""
import os
import sys
import tempfile

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import cadena_v2v3 as CV


def _npz(path, toks):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmap = np.array([[a, m, '1', '2026-12-01 00:00:00+00:00', 'YES'] for a, m in toks.values()], dtype=object)
    np.savez(path, tokens=np.array(list(toks), dtype=object), tmap=tmap)


def main():
    base0 = CV.BASE
    try:
        with tempfile.TemporaryDirectory() as t:
            CV.BASE = t + '/'
            toks = {'11': ('ETH', '5min'), '12': ('SOL', '5min'), '13': ('XRP', '15min')}
            try:
                CV.ruta_mapa('2026-12-01'); raise SystemExit('FALLO: debia dar FileNotFoundError sin ningun mapa')
            except FileNotFoundError:
                pass
            _npz(t + '/sa_ms/ms_2026-12-01.npz', toks)                                          # solo v1
            assert CV.ruta_mapa('2026-12-01').endswith('sa_ms/ms_2026-12-01.npz')
            _npz(t + '/sa_ms2/ms2_2026-12-01.npz', toks)                                        # aparece la ms2 (madrugada)
            assert CV.ruta_mapa('2026-12-01').endswith('sa_ms2/ms2_2026-12-01.npz')
            _npz(t + '/precinto_29nov/sa_ms2/ms2_2026-12-01.npz', toks)                         # y la del precinto: manda
            assert 'precinto_29nov' in CV.ruta_mapa('2026-12-01')
            os.remove(t + '/sa_ms/ms_2026-12-01.npz')                                           # la v1 ya NO hace falta (era el fallo S1 diario)
            m = CV.mapa_token_moneda('2026-12-01')
            assert m == {'11': 'eth', '12': 'sol'}, m                                            # solo 5min, moneda en minusculas
            assert CV.mapa_token_moneda('2026-12-01', marco=None) == {'11': 'eth', '12': 'sol', '13': 'xrp'}
    finally:
        CV.BASE = base0
    print('OK test_cadena_ruta_mapa_2dic')


def test_rutas_v1_y_v3_siempre_obligatorias():
    """2-Dic (AUDITORIA_V2 ambar 1): eth/btc exigen V3 desde 1-Dic; 5-Dic: V1 y V3 SIEMPRE obligatorias desde 23-Nov (V1 opcional eliminada, resolvedor unico = cadena_norm); nunca lista vacia."""
    assert CV.V3_DESDE['eth'] == CV.V3_DESDE['btc'] == '2026-12-01' and CV.V3_DESDE['sol'] == '2026-11-23' and min(CV.V3_DESDE.values()) == '2026-11-23'
    import cadena_norm as CN
    base0, v2d, v3d, keep0 = CV.BASE, CV.V2_DIRS, CV.V3_DIRS, CN.KEEP_V1
    try:
        with tempfile.TemporaryDirectory() as t:
            CV.V2_DIRS = (t + '/', ); CV.V3_DIRS = (t + '/', ); CN.KEEP_V1 = ()      # aislamiento: sin las carpetas keep_ reales
            def f(n): open(t + '/' + n, 'w').close()
            for dia, v1, v3, esperado in (('2026-12-01', 1, 1, ['v2', 'v3']), ('2026-12-01', 0, 1, 'FNF'), ('2026-12-01', 1, 0, 'FNF'), ('2026-12-02', 0, 1, 'FNF'),
                                          ('2026-12-03', 0, 1, 'FNF'), ('2026-12-03', 1, 1, ['v2', 'v3']), ('2026-12-03', 0, 0, 'FNF'), ('2026-12-03', 1, 0, 'FNF'), ('2026-11-20', 1, 0, ['v2'])):
                for fn in os.listdir(t): os.remove(t + '/' + fn)
                if v1: f(f'onchain_fills_{dia}.csv.gz')
                if v3: f(f'onchain_fills_v3_{dia}.csv.gz')
                try: got = [v for v, _ in CV.rutas_cadena(dia)]
                except FileNotFoundError: got = 'FNF'
                assert got == esperado, (dia, v1, v3, got, esperado)
            for fn in os.listdir(t): os.remove(t + '/' + fn)
            try: CV.rutas_cadena('2026-12-04', exigir_v3=False); raise SystemExit('FALLO: lista vacia sin FileNotFoundError')
            except FileNotFoundError: pass
    finally:
        CV.BASE, CV.V2_DIRS, CV.V3_DIRS, CN.KEEP_V1 = base0, v2d, v3d, keep0
    print('OK test_rutas_v1_y_v3_siempre_obligatorias')


if __name__ == '__main__':
    main(); test_rutas_v1_y_v3_siempre_obligatorias()
