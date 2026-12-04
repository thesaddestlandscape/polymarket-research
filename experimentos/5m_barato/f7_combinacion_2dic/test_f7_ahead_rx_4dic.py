"""Test del parche ex->rx del ahead (f7_runner_v8_ts_rxl2) y del desglose por regimen de fee. Sin red ni ordenes."""
import importlib
import os
import sys
import types

import pytest

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)


def _carga(monkeypatch, D):
    llamadas = []

    class L2Day:
        def level(self, token, L, ta, te):
            llamadas.append((ta, te))
            return 7.0, [(1000, 5.0, 7.0), (1010, 0.0, 5.0)], 'ok'

    fake = types.ModuleType('engine_v5_ms2')
    fake.L2Day = L2Day
    monkeypatch.setitem(sys.modules, 'engine_v5_ms2', fake)
    sys.modules.pop('f7_runner_v8_ts_rxl2', None)
    if D is None:
        monkeypatch.delenv('F7_AHEAD_RX_MS', raising=False)
    else:
        monkeypatch.setenv('F7_AHEAD_RX_MS', str(D))
    return fake, llamadas


def test_sin_variable_falla_cerrado(monkeypatch):
    _carga(monkeypatch, None)
    with pytest.raises(SystemExit):
        importlib.import_module('f7_runner_v8_ts_rxl2')


def test_level_busca_con_ta_menos_D_y_devuelve_filas_mas_D(monkeypatch):
    fake, llamadas = _carga(monkeypatch, 20)
    importlib.import_module('f7_runner_v8_ts_rxl2')
    s0, rows, why = fake.L2Day().level('tok', 0.1, 5000, 6000)
    assert llamadas == [(4980, 5980)] and s0 == 7.0 and why == 'ok'
    assert rows == [(1020, 5.0, 7.0), (1030, 0.0, 5.0)]


def test_el_fichero_dev_no_se_edita():
    t = open(os.path.join(AQUI, 'f7_runner_v8_ts_rxl2.py')).read()
    assert 'V5.L2Day.level = _level_rx' in t and 'write' not in t


def test_desglose_usa_rate_de_bk_fee_por_fecha():
    import f7_desglose_fee_4dic as DF
    r = DF.BKFEE.rate_serie(['eth', 'eth', 'btc'], ['2026-11-16', '2026-11-25', '2026-11-25'], '5m')
    assert list(r) == [0.07, 0.01, 0.05]


def test_runner_antepone_el_directorio_de_engine_v5_ms2():
    t = open(os.path.join(AQUI, 'f7_runner_v8_ts_rxl2.py')).read()
    assert t.index("sys.path[:0] = ['/root/polymarket-research-dev/misiones/5m_barato/sonda1/p2/escalera_B']") < t.index('import engine_v5_ms2 as V5')
