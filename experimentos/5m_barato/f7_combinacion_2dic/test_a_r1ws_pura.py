"""Tests de a_r1ws_pura_tag.py (R-A/R-C) y a_r1ws_rd0_cupo.py (R-D paso 0). Sin red, sin ordenes, fixtures sinteticas."""
import hashlib
import json
import os
import sys
import types

import numpy as np
import pandas as pd
import pytest

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import a_r1ws_filtro as AF  # noqa: E402
import a_r1ws_pura_tag as PT  # noqa: E402
import a_r1ws_rd0_cupo as RD  # noqa: E402

T0 = 1_794_787_800_000 + 5 * 3600_000     # hora UTC 5 (R1ws exige >= 4)


class FakePrep:
    """bid15 por (coin, lado) -> lista [(t_rx, bid)]; vol30 fijo. Registra el t consultado (causalidad)."""

    def __init__(self, bids, vol=100.0):
        self.bids, self.vol, self.consultas = bids, vol, []

    def bid15(self, coin, fin5_s, lado, t_ms):
        self.consultas.append(int(t_ms)); s = self.bids.get((coin.upper(), lado))
        if s is None:
            return None, 'sin_15m'
        v = [b for t, b in s if t <= t_ms]
        if not v:
            return None, 'sin_q_previo'
        return (None, 'bid_invalido') if v[-1] <= 0 else (v[-1], None)

    def vol30(self, mid, t_ms):
        return self.vol


def tabla(filas):
    cols = ['dia', 'coin', 'mid', 'k', 'lado', 'n_ord', 'L', 't_dec', 'rel', 'motivo_fin', 'fin', 'q']
    R = pd.DataFrame(filas, columns=cols); R['mid'] = R.mid.astype(str); return R


def R_base():
    f = 1_794_788_100
    return tabla([      # orden de CREACION (t_dec no decreciente), como la tabla del simulador
        ('2026-11-16', 'eth', '1', 5, 'YES', 0, 0.20, T0 + 1000, T0 + 2000, 'repega', f, 0.0),
        ('2026-11-16', 'eth', '1', 5, 'YES', 1, 0.21, T0 + 2000, T0 + 9000, 'regla', f, 0.0),
        ('2026-11-16', 'sol', '2', 7, 'NO', 0, 0.15, T0 + 3000, T0 + 8000, 'cancela_banda', f, 0.0),
        ('2026-11-16', 'sol', '2', 7, 'NO', 1, 0.15, T0 + 9500, T0 + 20000, 't_stop', f, 0.0),
        ('2026-11-16', 'eth', '1', 5, 'YES', 2, 0.21, T0 + 40000, T0 + 41000, 'relleno', f, 5.0),
    ])


def test_motivo_alta_alta_repegado_rearme():
    m = PT.motivo_alta(R_base()).tolist()
    assert m == ['alta', 'repegado', 'alta', 're-arme', 're-arme']


def test_cupo_reconstruido_conteo_y_monotonia():
    R = R_base(); cp, sp = PT.cupo_reconstruido(R)
    # orden 0 (t+1000): 0 previas; orden 1 (t+2000): la 0 tiene rel t+2000 (<= t) => libre => 0; orden 3 (t+3000): la 1 (rel t+9000) activa, mismo mid? no -> cupo 1, slug 1
    assert cp.tolist() == [0, 0, 1, 0, 0] and sp.tolist()[2] == 1
    R2 = R.copy(); R2.loc[1, 't_dec'] = T0 - 5
    with pytest.raises(ValueError):
        PT.cupo_reconstruido(R2)


def test_etiqueta_cierto_fantasma_faltante_y_no_muta_tabla():
    R = R_base(); R0 = R.copy(deep=True)
    P = FakePrep({('ETH', 'YES'): [(T0, 0.22), (T0 + 1500, 0.50)], ('SOL', 'NO'): []})
    T = PT.etiqueta(R, P)
    pd.testing.assert_frame_equal(R, R0)                                     # la dinamica del base (tabla) no se toca
    # inst0: bid 0.22-0.20=0.02 <=0.03 cierto; inst1 (t+2000): bid 0.50-0.21 => A falso; inst2 (t+40000) idem falso; SOL sin_q_previo => faltante
    assert T.cierto.tolist() == [True, False, False, False, False]
    assert T.causa.tolist()[1] == 'A_falso' and T.causa.tolist()[2] == 'sin_q_previo' and T.faltante.tolist() == [False, False, True, True, False]
    assert T.fantasma.tolist() == [False, True, True, True, True]
    assert max(P.consultas) <= T0 + 40000                                    # solo se consulta en t_dec (nunca en el relleno ni despues)


def test_frontera_th_y_vol30_AR1():
    R = R_base().iloc[:1]
    P = FakePrep({('ETH', 'YES'): [(T0, 0.23)]}, vol=26.0)                  # lvl = 0.03 exacto
    assert PT.etiqueta(R, P).cierto.tolist() == [True]
    assert PT.etiqueta(R, FakePrep({('ETH', 'YES'): [(T0, 0.23)]}, vol=25.9)).cierto.tolist() == [False]   # R1ws falso => fantasma


def test_cupo_de_tabla_completa_incluye_monedas_excluidas():
    R = R_base(); P = FakePrep({}); T = PT.etiqueta(R[R.coin == 'eth'], P)                    # carga_celda excluyo SOL (PARTIAL)
    T2 = PT.cupo_de_tabla_completa(T, R)
    assert T.cupo_pre.max() == 0 and T2.cupo_pre.max() == 0 and len(T2) == 3
    R3 = R.copy(); R3.loc[2, 'rel'] = T0 + 50000                                              # una orden SOL viva hasta el final: ahora la ultima ETH la ve
    assert PT.cupo_de_tabla_completa(T, R3).cupo_pre.tolist()[-1] == 1


def test_duplicados_invalidos():
    R = pd.concat([R_base(), R_base().iloc[:1]], ignore_index=True)
    with pytest.raises(ValueError):
        PT.etiqueta(R, FakePrep({}))


def mk_U(R, filas):
    return pd.DataFrame([dict(coin=c, mid=m, lado=l, n_ord=n, q=5.0, L=L, gana=g, tf=T0 + 1, dia='2026-11-16') for c, m, l, n, L, g in filas])


def test_une_unidades_y_delta_ev_ponderado_nan_no_es_cero():
    R = R_base(); P = FakePrep({('ETH', 'YES'): [(T0, 0.22), (T0 + 1500, 0.50)]}); T = PT.etiqueta(R, P)
    U = mk_U(R, [('eth', '1', 'YES', 2, 0.21, 0.0)])
    X = PT.une_unidades(T, U); assert (~X.cierto).all()
    bk = types.SimpleNamespace(pnl_unidad=lambda d, *a, **k: pd.Series(d.q * (d.gana - d.L)))
    X['pnl'] = PT.pnl_unidades(X, bk); assert X.pnl.iloc[0] == pytest.approx(-5 * 0.21)
    d = PT.delta_obs(X, n_lados=2)
    assert d['delta_usd'] == pytest.approx(5 * 0.21) and d['delta_por_lado'] == pytest.approx(0.525) and d['ev_rell_falso'] == pytest.approx(-1.0) and d['ev_rell_cierto'] is None
    Xn = X.copy(); Xn['gana'] = np.nan; Xn['pnl'] = PT.pnl_unidades(Xn, bk)
    assert np.isnan(Xn.pnl.iloc[0]) and PT.delta_obs(Xn, 2)['n_sin_desenlace'] == 1          # missing != 0
    with pytest.raises(ValueError):
        PT.une_unidades(T, mk_U(R, [('eth', '1', 'YES', 9, 0.21, 0.0)]))


def test_placebo_estratos_semilla_y_p():
    n = 40; rng = np.random.default_rng(1)
    T = pd.DataFrame(dict(coin=['eth'] * n, dia=['d'] * n, bloque4h=[0] * 20 + [1] * 20, fantasma=[True] * 5 + [False] * 15 + [True] * 2 + [False] * 18))
    pnl = rng.normal(size=n)
    a, ia = PT.placebo(T, pnl, 500, 7); b, ib = PT.placebo(T, pnl, 500, 7)
    assert np.array_equal(a, b) and np.array_equal(ia, ib)                   # determinista
    # Delta + inversion = -suma total en cada permutacion (mismo n por estrato)
    assert np.allclose(a + ia, -pnl.sum())
    # fantasmas de un estrato = todo / nada: sin sorteo
    T2 = T.copy(); T2['fantasma'] = True; c, _ = PT.placebo(T2, pnl, 10, 1); assert np.allclose(c, -pnl.sum())
    assert 0 < PT.p_perm(0.0, a) <= 1 and PT.p_perm(1e9, a) == pytest.approx(1 / 501)


def test_placebo_media_cero_sin_senal():
    n = 400; rng = np.random.default_rng(3); pnl = rng.normal(size=n)
    T = pd.DataFrame(dict(coin=['eth'] * n, dia=['d'] * n, bloque4h=[0] * n, fantasma=rng.random(n) < 0.3))
    d, _ = PT.placebo(T, pnl, 800, 11)
    assert abs(d.mean() - (-T.fantasma.sum() * pnl.mean())) < 0.5 * d.std()    # la media del placebo es la de un reparto al azar


def test_rc_resumen():
    r = PT.rc_resumen({'a': 1.0, 'b': -1.0, 'c': 2.0}, {c: np.random.default_rng(i).normal(size=200) for i, c in enumerate('abc')})
    assert r['n_configs'] == 3 and r['frac_obs_pos'] == pytest.approx(2 / 3) and 0 < r['p_perm_frac'] <= 1
    assert PT.rc_resumen({}, {}) == dict(n_configs=0)


def test_guarda_precinto(tmp_path):
    reg = tmp_path / 'REGLAS.json'; reg.write_text('{"x":1}'); (tmp_path / 'REGLAS.json.sha256').write_text(hashlib.sha256(reg.read_bytes()).hexdigest() + '  REGLAS.json\n')
    PT.guarda_dias(['2026-11-16', '2026-11-28'], str(reg), {})                  # dias usados: sin sello
    with pytest.raises(SystemExit):
        PT.guarda_dias(['2026-11-29'], str(reg), {})                           # sin sello
    sello = tmp_path / 'FREEZE'; sello.write_text('x')
    PT.guarda_dias(['2026-12-02'], str(reg), {'A_R1WS_FREEZE_SELLO': str(sello)})
    reg.write_text('{"x":2}')                                                  # REGLAS alteradas => bloquea
    with pytest.raises(SystemExit):
        PT.guarda_dias(['2026-12-02'], str(reg), {'A_R1WS_FREEZE_SELLO': str(sello)})


def test_procesa_idempotente_y_manifest_corrupto(tmp_path, monkeypatch):
    R = R_base(); P = FakePrep({('ETH', 'YES'): [(T0, 0.22), (T0 + 1500, 0.50)]})
    U = mk_U(R, [('eth', '1', 'YES', 2, 0.21, 0.0)])
    celda = tmp_path / 'celda'; celda.mkdir(); R.to_pickle(celda / 'ordenes_X_base_2026-11-16.pkl')
    prep = tmp_path / 'prep'; prep.mkdir(); np.savez(prep / 'a15_2026-11-16.npz', x=np.zeros(1))
    monkeypatch.setattr(AF, 'PREP', str(prep) + '/'); monkeypatch.setattr(AF.Prep, 'desde_dia', staticmethod(lambda d, ruta=None: P))
    llamadas = []
    ag = types.ModuleType('a_r1ws_agrega'); ag.carga_celda = lambda c, d: (llamadas.append(1), (U, R, {('eth', '1', 'YES'), ('sol', '2', 'NO')}))[1]
    bk = types.ModuleType('bk_fee'); bk.pnl_unidad = lambda d, *a, **k: pd.Series(d.q * (d.gana - d.L))
    monkeypatch.setitem(sys.modules, 'a_r1ws_agrega', ag); monkeypatch.setitem(sys.modules, 'bk_fee', bk)
    out = tmp_path / 'out'
    r1 = PT.procesa(str(celda), '2026-11-16', str(out), True, 50, 1, 0.03)
    od = next(out.iterdir()); mf = od / 'manifest_2026-11-16.json'; m1 = json.load(open(mf)); assert m1['status'] == 'COMPLETE' and m1['cobertura']['instancias_etiquetadas'] == 5
    assert r1['eth']['fantasmas'] == 2 and r1['eth']['rellenos_fantasma'] == 1 and r1['sol']['faltantes'] == 2 and 'p_perm' in r1['eth']
    r2 = PT.procesa(str(celda), '2026-11-16', str(out), True, 50, 1, 0.03)
    assert len(llamadas) == 1 and r2 == json.loads(json.dumps(r1, default=str)) or r2 == r1                      # 2.a vez: no recalcula (sin duplicar filas/PnL)
    assert len(pd.read_pickle(od / 'tag_2026-11-16.pkl')) == 5
    mf.write_text('{corrupto')                                                 # manifest corrupto => recalcula (checkpoint no valido no se reanuda)
    PT.procesa(str(celda), '2026-11-16', str(out), True, 50, 1, 0.03); assert len(llamadas) == 2 and len(pd.read_pickle(od / 'tag_2026-11-16.pkl')) == 5
    m3 = json.load(open(mf)); assert m3['status'] == 'COMPLETE'
    # cambiar parametros (n_perm) => entradas distintas => recalcula
    PT.procesa(str(celda), '2026-11-16', str(out), True, 60, 1, 0.03); assert len(llamadas) == 3


def test_procesa_sin_tabla_es_blocked_no_cero(tmp_path, monkeypatch):
    celda = tmp_path / 'c'; celda.mkdir(); monkeypatch.setattr(AF, 'PREP', str(tmp_path) + '/')
    assert PT.procesa(str(celda), '2026-11-16', str(tmp_path / 'o'), False, 1, 1, 0.03) is None
    assert json.load(open(next((tmp_path / 'o').iterdir()) / 'manifest_2026-11-16.json'))['status'] == 'BLOCKED'


def test_partial_es_missing(tmp_path):
    R = R_base(); T = PT.etiqueta(R, FakePrep({})); U = mk_U(R, [('eth', '1', 'YES', 2, 0.21, 0.0)]); X = PT.une_unidades(T, U)
    T['dia'] = '2026-11-16'; T['coin'] = 'xrp'; X['coin'] = 'xrp'
    r = PT.resumen_celda(T, X, {'xrp': 3}, False, None, 1, 1)
    assert r['xrp']['estado'].startswith('MISSING')


def test_modo_seguro_sin_red_ni_ordenes():
    for f in ('a_r1ws_pura_tag.py', 'a_r1ws_rd0_cupo.py'):
        s = open(os.path.join(AQUI, f)).read()
        for prohibido in ('requests', 'py_clob_client', 'urllib', 'socket', '/.env', 'load_dotenv', 'private_key', 'post_order', 'ClobClient', 'subprocess'):
            assert prohibido not in s, (f, prohibido)


def test_rd0_cupo():
    assert RD.maxv_de('B_W1_K6R30_on_G250_W0_c8_F3_vigente_dup0') == 8 and RD.maxv_de('B_W1_K6R30_on_G250_W0_F3_vigente_dup0') == 5
    t = np.array([0, 1000, 2000]); rel = np.array([5000, 3000, 2500])
    lleno, activo = RD.tiempo_en_cupo_lleno(t, rel, 3)
    assert lleno == 500.0 and activo == 5000.0                                   # 3 activas entre 2000 y 2500
    R = tabla([('d', 'eth', str(i), 1, 'YES', 0, 0.2, 1000 * i, 1000 * i + 5000, 'regla', 1, 0.0) for i in range(6)])
    m = RD.mide(R, 8); assert m['max_ocupados'] == 5 and m['bloqueos_cupo_exactos_cero'] is True and m['frac_altas_al_borde'] == 0.0
    m5 = RD.mide(R, 5); assert m5['bloqueos_cupo_exactos_cero'] is False and m5['altas_al_borde'] == 2 and m5['frac_tiempo_cupo_lleno'] > 0
