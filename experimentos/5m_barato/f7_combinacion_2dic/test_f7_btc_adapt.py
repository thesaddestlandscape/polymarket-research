"""test_f7_btc_adapt.py -- adaptador v1<-ms2_btc: semantica v1 (reloj EXCHANGE, columnas, tipos, orden), fail-closed por moneda, identidad con datos REALES (solo lectura). Ejecutar con ulimit -v y nice."""
import os
import sys

import numpy as np
import pytest

AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); sys.dont_write_bytecode = True
import f7_btc_adapt_v1 as A  # noqa: E402
import f7_btc_paso0 as G0  # noqa: E402


def ms2(tmp, acts):
    n = len(acts); tm = np.array([[a, '5min', str(i), '2026-11-25 00:05:00+00:00', 'YES'] for i, a in enumerate(acts)])
    p = tmp / 'ms2_x.npz'
    np.savez(p, tokens=np.array([f't{i}' for i in range(n)]), tmap=tm, t0=np.int64(1000), q_t_ex=np.array([5, 7, 9], np.int32), q_t_rx=np.array([25, 27, 29], np.int32), q_k=np.array([0, 0, 1], np.int16),
             q_v0=np.array([.1, .2, np.nan], np.float32), q_v1=np.array([.3, .3, .3], np.float32), q_v2=np.array([1, 2, 3], np.float32), q_v3=np.array([1, 2, 3], np.float32),
             t_t_ex=np.array([6, 8], np.int32), t_t_rx=np.array([16, 18], np.int32), t_k=np.array([0, 1], np.int16), t_pr=np.array([.1, .2], np.float32), t_sd=np.array([1, 0], np.float32), t_sz=np.array([5, 5], np.float32))
    return np.load(p, allow_pickle=True)


def test_semantica_v1_reloj_exchange_tipos_y_orden(tmp_path):
    d = A.a_v1(ms2(tmp_path, ['BTC', 'BTC']), solo_btc=True)
    assert list(d) == list(A.CLAVES_V1) and 'q_t_rx' not in d and 't_t_rx' not in d
    assert d['q_t'].dtype == np.int64 and list(d['q_t']) == [5, 7, 9]          # EXCHANGE, no recepcion (25,27,29)
    assert list(d['t_t']) == [6, 8] and d['q_k'].dtype == np.int16 and d['q_v0'].dtype == np.float32


def test_fail_closed_moneda(tmp_path):
    with pytest.raises(SystemExit) as e: A.a_v1(ms2(tmp_path, ['BTC', 'ETH']), solo_btc=True)
    assert e.value.code == 4
    A.a_v1(ms2(tmp_path, ['BTC', 'ETH']), solo_btc=False)                       # solo la prueba de identidad admite otro universo


def test_no_ms2_falla(tmp_path):
    p = tmp_path / 'v1.npz'; np.savez(p, tokens=np.array(['a']), tmap=np.array([['BTC', '5min', '1', 'x', 'YES']]), t0=np.int64(0), q_t=np.array([1]))
    with pytest.raises(SystemExit): A.a_v1(np.load(p, allow_pickle=True))


@pytest.mark.parametrize('dia', ['2026-11-25', '2026-11-16'])
def test_identidad_real_btc_vs_v1_historico(dia):
    if not os.path.exists(A.SA_V1 + f'btc_ms_{dia}.npz'): pytest.skip('sin v1 BTC historico')
    r = A.identidad_btc(dia); assert r['ok'], r


def test_identidad_real_ajena_vs_v1():
    """adaptador(ms2 ETH/SOL/XRP 25-N) == sa_ms/ms_25-N bit a bit en las 14 claves (el formato que consume capt.Day)."""
    if not os.path.exists(A.SA_V1 + 'ms_2026-11-25.npz'): pytest.skip('sin v1 ajeno')
    r = A.identidad('2026-11-25'); assert r['ok'] and r['mismas_claves_y_orden'], [k for k, v in r['por_clave'].items() if not v['igual']]


# ---------------------------------------------------------------- f7_btc_ordenes_seed (sin ejecutar el motor)
import pandas as pd  # noqa: E402
import pickle  # noqa: E402
import f7_btc_ordenes_seed as S  # noqa: E402
D = '2026-11-25'


def _ords(coins, toks):
    return pd.DataFrame(dict(coin=coins, token=toks, L=[0.1] * len(coins), t_arr=[1] * len(coins), t_end=[2] * len(coins), q=[0.0] * len(coins), mid=['m1'] * len(coins)))


def test_promueve_rechaza_ajeno_y_desajuste(tmp_path, monkeypatch):
    tb = sorted(G0.toks_btc_5m(D))[:2]; seed = tmp_path / 'seed/'; ordd = tmp_path / 'ord/'; seed.mkdir(); ordd.mkdir()
    monkeypatch.setattr(S, 'SEED', str(seed) + '/'); monkeypatch.setattr(S, 'ORD', str(ordd) + '/')
    pickle.dump({('btc', 1): 'lo'}, open(seed / f'clases_causales_v34_{D}.pkl', 'wb'))
    _ords(['btc', 'btc'], tb).to_pickle(seed / f'ordenes_K6_base_{D}.pkl'); _ords(['btc', 'btc'], tb).drop(columns=['token']).to_pickle(seed / f'fn5bis_ordenes_{D}.pkl')
    r = S.promueve(D); assert r['ordenes'] == 2 and (ordd / f'ordenes_K6_base_{D}.pkl').exists()
    _ords(['btc', 'eth'], tb).to_pickle(seed / f'ordenes_K6_base_{D}.pkl')
    with pytest.raises(SystemExit): S.promueve(D)                                       # una orden de ETH basta
    _ords(['btc', 'btc'], tb).to_pickle(seed / f'ordenes_K6_base_{D}.pkl'); _ords(['btc'], tb[:1]).drop(columns=['token']).to_pickle(seed / f'fn5bis_ordenes_{D}.pkl')
    with pytest.raises(SystemExit): S.promueve(D)                                       # fn5bis excluyo ordenes (sin cadena): no se promueve


def test_parches_redirigen_y_universo_btc():
    S.parches()
    import engine_v3 as E3
    assert E3.DayEngV3.__init__.__defaults__[2] == ('BTC',)
    import eng_v5 as EV
    import relojes as RL
    assert RL.SA2 == G0.SA_BTC
    assert EV.PB == S.MCINTA and EV.G.load_capt().DL == S.CAPT_ROOT


def test_scripts_sintaxis():
    import subprocess
    for f in ('run_btc_cinta_f7.sh', 'run_btc_ordenes_f7.sh', 'lanza_f7_btc_paso0.sh'):
        assert subprocess.run(['bash', '-n', os.path.join(AQUI, f)]).returncode == 0
    s = open(os.path.join(AQUI, 'lanza_f7_btc_paso0.sh')).read()
    assert 'run_btc_ordenes_f7.sh' in s and 'run_btc_cinta_f7.sh' in s and 'BLOCKED_ORDENES' in s
