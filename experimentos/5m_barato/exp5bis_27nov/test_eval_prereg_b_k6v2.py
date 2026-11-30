"""Tests sinteticos del evaluador del prereg B-DEC-K6V2 (30-Nov). Sin datos reales; 0 lectura de dias >=29-N."""
import os, subprocess, sys, json
import numpy as np, pandas as pd, pytest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eval_prereg_b_k6v2 as E
CORTES = dict(C1=4.7, F3_p80=dict(eth=4.0, sol=4.0, xrp=4.0))
DIAS = ['2026-11-16', '2026-11-17', '2026-11-25', '2026-11-26', '2026-11-27', '2026-11-28']


def sim(rng, n_dia=12, p_gana=0.25, L=0.20, rearm_frac=0.0, p_gana_re=None, m5_drift=0.0, coins=('eth', 'sol', 'xrp'), n_wallets=40):
    filas = []
    for d in DIAS:
        for i in range(n_dia):
            re_ = rng.random() < rearm_frac; pg = (p_gana_re if (re_ and p_gana_re is not None) else p_gana)
            filas.append(dict(dia=d, coin=coins[i % len(coins)], mid=f'{d}-{i}', lado='YES', cierre=f'{d}-{i // 2}', t_ex=i, L=L, q=5.0, gana=float(rng.random() < pg), f5_0=float(rng.uniform(1, 6)),
                              m5=L + m5_drift + rng.normal(0, 0.02), caida=bool(rng.random() < 0.3), rearmada=bool(re_), dt_adverso_ms=1000.0, wallet=f'w{rng.integers(0, n_wallets)}'))
    df = pd.DataFrame(filas)
    bl = pd.DataFrame([dict(dia=d, coin=c, mid=f'{d}-{k}', lado='YES', f5_0=2.0, t_elegible_ms=100_000, t_bloq_ms=20_000) for d in DIAS for k, c in enumerate(('eth', 'sol', 'xrp'))])
    return dict(fills=df, bloq=bl)


def sims_todas(rng, **kw):
    return {b: sim(rng, **kw) for b in E.BASES_K6R + (E.BASE_K6V2,)}


def test_39_variantes_unicas():
    v = E.variantes_w1(); assert len(v) == 39 and len({x['id'] for x in v}) == 39 and sum(1 for x in v if x['base'] == E.BASE_K6V2) == 3


def test_veto_f_y_umbrales():
    assert E.veta_f('F3', 'eth', 4.0, CORTES) and not E.veta_f('F3', 'eth', 3.99, CORTES) and E.veta_f('F3', 'eth', float('nan'), CORTES) and E.veta_f('F1', 'sol', 4.7, CORTES) and not E.veta_f('ninguno', 'sol', float('nan'), CORTES)


def test_pnl_con_fee_y_sensibilidades():
    df = pd.DataFrame(dict(L=[0.2], q=[5.0], gana=[1.0])); fee = 0.07 * 0.2 * 0.8 * 5
    assert E.pnl_unidad(df).iloc[0] == pytest.approx(4.0 - fee) and E.pnl_unidad(df, 'fee0').iloc[0] == pytest.approx(4.0) and E.pnl_unidad(df, 'rebate').iloc[0] == pytest.approx(4.0 + 0.2 * fee)


def test_ev_ee_mitades_sin_mejores():
    P = np.array([10., -2., 3., 1., -1., 2.]); C = np.full(6, 10.); ev, ee = E.ev_y_ee(P, C)
    assert ev == pytest.approx(13 / 60) and ee > 0 and E.sin_mejores(P, C) == pytest.approx((3 - 2 - 1 + 1 + 0) / 40 if False else (P.sum() - 10 - 3) / 40) and E.mitades(P, C)[0] == pytest.approx(11 / 30)
    assert np.isnan(E.ev_y_ee(np.zeros(3), np.zeros(3))[0])


def test_rs5_y_cobertura():
    df = pd.DataFrame(dict(q=[5, 5], L=[0.2, 0.2], m5=[0.3, np.nan])); r, n, cob = E.rs5(df); assert r == pytest.approx(0.5) and n == 1 and cob == 0.5


def test_missing_no_es_cero():
    df = pd.DataFrame(dict(dia=['2026-11-16'] * 2, coin=['eth'] * 2, L=[0.2, 0.2], q=[5., 5.], gana=[np.nan, 1.0], f5_0=[1., 1.], m5=[0.2, 0.2], caida=[False] * 2, rearmada=[False] * 2, cierre=['a', 'b'], wallet=['w', 'w'], mid=['a', 'b'], lado=['Y'] * 2))
    r = E.evalua_variante(dict(id='x', base='b', f='ninguno', banda='vigente'), dict(b=dict(fills=df, bloq=None)), ['2026-11-16'], CORTES, np.random.default_rng(1))
    assert r['n'] == 1 and r['n_sin_desenlace_excluidas'] == 1


def test_f_bloq_excluye_lados_vetados():
    bl = pd.DataFrame(dict(coin=['eth', 'eth'], f5_0=[1.0, 9.0], t_elegible_ms=[100, 100], t_bloq_ms=[10, 90]))
    assert E.f_bloq(bl, 'ninguno', CORTES) == pytest.approx(0.5) and E.f_bloq(bl, 'F3', CORTES) == pytest.approx(0.1)


def test_re_sin_rearmadas_no_aplica_y_con_rearmadas_malas_falla():
    rng = np.random.default_rng(5); d = sim(rng, rearm_frac=0.0)['fills']
    assert E.boot_cierres_delta_re(d, np.random.default_rng(1))['aplica'] is False
    # re-armadas con m5 muy por debajo (toxicas) frente a primeras neutras: inf90 << -0,10
    d = sim(rng, rearm_frac=0.4)['fills']; d.loc[d.rearmada, 'm5'] = d.loc[d.rearmada, 'L'] - 0.15
    r = E.boot_cierres_delta_re(d, np.random.default_rng(1)); assert r['aplica'] and r['punto'] < -0.10 and r['inf90'] < -0.10


def test_re_replica_sin_rearmadas_cuenta_menos_inf():
    d = sim(np.random.default_rng(9), n_dia=2, rearm_frac=0.0); d = d['fills']; d.loc[d.index[0], 'rearmada'] = True      # UNA sola re-armada: muchas replicas por cierre no la contienen
    r = E.boot_cierres_delta_re(d, np.random.default_rng(2)); assert r['aplica'] and r['inf90'] == float('-inf')


def test_ruido_sin_edge_no_da_significativo_y_con_edge_si():
    ok_checks = lambda ids: {i: dict(ev_sup_pos=True, ev_l1_47_pos=True, resim_exacta_elegible=True) for i in ids}
    cnt = 0
    for sd in range(6):                                              # SIN edge (p=L=0,20 -> EV~-fee): ninguna variante debe salir DEV_SIGNIFICATIVO
        rng = np.random.default_rng(100 + sd); r0 = E.desarrollo(sims_todas(rng, p_gana=0.20), DIAS, CORTES, ['eth', 'sol', 'xrp'])
        assert r0['veredicto'] == 'DEV_SIN_CANDIDATA' or r0['ganadora'] is None                 # sin checks nadie gana
        r1 = E.desarrollo(sims_todas(np.random.default_rng(100 + sd), p_gana=0.20), DIAS, CORTES, ['eth', 'sol', 'xrp'], checks_ganadora=ok_checks([x['id'] for x in r0['ranking']]))
        cnt += int(r1['veredicto'] == 'DEV_SIGNIFICATIVO')
    assert cnt <= 1                                                 # FWER ~5 % sobre 6 semillas (max-T); tolerancia 1
    rng = np.random.default_rng(7); sims = sims_todas(rng, n_dia=30, p_gana=0.45, m5_drift=0.05)
    r = E.desarrollo(sims, DIAS, CORTES, ['eth', 'sol', 'xrp'], checks_ganadora=ok_checks([x['id'] for x in E.variantes_w1()]))
    assert r['veredicto'] == 'DEV_SIGNIFICATIVO' and r['ganadora']['S'] > 0 and r['monedas_congeladas'] and r['estados']['ELEGIBLE'] > 0


def test_ganadora_exige_checks():
    rng = np.random.default_rng(7); r = E.desarrollo(sims_todas(rng, n_dia=30, p_gana=0.45, m5_drift=0.05), DIAS, CORTES, ['eth', 'sol', 'xrp'])
    assert r['veredicto'] == 'DEV_SIN_CANDIDATA' and r['ganadora'] is None and r['descartadas_de_elegibles']


def test_maxT_acumulado_no_decrece_con_oleadas():
    rng = np.random.default_rng(3); sims = sims_todas(rng, p_gana=0.2); rr = np.random.default_rng(1)
    res1 = [E.evalua_variante(v, sims, DIAS, CORTES, rr) for v in E.variantes_w1()]
    c1, _ = E.max_t(res1[:20], len(DIAS)); c2, _ = E.max_t(res1, len(DIAS)); assert c2 >= c1 - 1e-12                                # mismos indices: anadir variantes no baja c


def test_dia_mirada():
    d = [f'2026-11-{x}' for x in range(29, 31)] + [f'2026-12-0{x}' for x in range(1, 8)]
    assert E.dia_mirada({x: 10 for x in d}, d)[0] == d[5]                                                              # k>=6 y 60 unidades acumuladas
    assert E.dia_mirada({x: 1 for x in d}, d)[0] is None and 'INSUFFICIENT' in E.dia_mirada({x: 1 for x in d}, d)[1]
    assert E.dia_mirada({x: 7 for x in d}, d)[0] == d[5]                                                               # 42 >= 40 en el dia 6
    assert E.dia_mirada({x: 0 for x in d}, d[:3])[0] is None


def _repo(tmp):
    r = str(tmp / 'repo'); os.makedirs(r); subprocess.run(['git', 'init', '-q', r], check=True); subprocess.run(['git', '-C', r, 'config', 'user.email', 'a@b'], check=True); subprocess.run(['git', '-C', r, 'config', 'user.name', 'a'], check=True); return r


def test_precinto_aborta(tmp_path):
    import manifiesto_precinto as M
    pre = str(tmp_path / 'pre'); man = str(tmp_path / 'man'); os.makedirs(pre); f = os.path.join(pre, 'ms2_2026-11-29.npz'); open(f, 'wb').write(b'x'); M.escribe('2026-11-29', pre, man)
    repo = _repo(tmp_path); fr = os.path.join(repo, 'FREEZE_B_K6V2.json'); ap = str(tmp_path / 'ap.log')
    with pytest.raises(E.PrecintoRoto): E.verifica_precinto(['2026-11-29'], pre, man, fr, ap)                           # FREEZE sin commit
    open(fr, 'w').write('{}'); subprocess.run(['git', '-C', repo, 'add', '.'], check=True); subprocess.run(['git', '-C', repo, 'commit', '-qm', 'freeze'], check=True)
    E.verifica_precinto(['2026-11-29'], pre, man, fr, ap); assert os.path.exists(ap)                                  # ok y registra la apertura
    open(ap, 'w').write('1 apertura previa\n')                                                                       # apertura anterior al commit de FREEZE
    with pytest.raises(E.PrecintoRoto): E.verifica_precinto(['2026-11-29'], pre, man, fr, ap)
    os.remove(ap); open(f, 'wb').write(b'y')                                                                          # fichero alterado
    with pytest.raises(E.PrecintoRoto): E.verifica_precinto(['2026-11-29'], pre, man, fr, ap)


def test_confirma_insufficient_aceptada_y_no_confirmada():
    dv = [f'2026-11-{x}' for x in (29, 30)] + [f'2026-12-0{x}' for x in range(1, 5)]
    def conf(p, drift, n=12):
        rng = np.random.default_rng(11); filas = []
        for d in dv:
            for i in range(n):
                filas.append(dict(dia=d, coin='eth', mid=f'{d}{i}', lado='Y', cierre=f'{d}-{i}', t_ex=i, L=0.2, q=5., gana=float(rng.random() < p), f5_0=2.0, m5=0.2 + drift + rng.normal(0, 0.02), caida=False, rearmada=False, dt_adverso_ms=1., wallet=f'w{rng.integers(0, 30)}'))
        return dict(fills=pd.DataFrame(filas), bloq=pd.DataFrame([dict(dia=d, coin='eth', mid='m', lado='Y', f5_0=1., t_elegible_ms=100, t_bloq_ms=10) for d in dv]))
    fr = dict(id='K6R_CALMA|F3|vigente', f='F3', banda='vigente', m=1); ck = dict(ev_sup_pos=True, ev_l1_47_pos=True)
    assert E.confirma(fr, None, dv[:3], {d: 12 for d in dv}, CORTES, conf(.5, .1), ck)['veredicto'] == 'INSUFFICIENT'
    a = E.confirma(fr, None, dv, {d: 12 for d in dv}, CORTES, conf(.5, .1, 30), ck); assert a['veredicto'] == 'ACEPTADA' and a['mirada_unica'] and a['mirada_dia'] == dv[5]
    n = E.confirma(fr, None, dv, {d: 12 for d in dv}, CORTES, conf(.2, 0.0, 12), ck); assert n['veredicto'] in ('NO_CONFIRMADA', 'REFUTADA') and not n['rechaza']
    assert E.confirma(fr, None, dv, {d: 12 for d in dv}, CORTES, conf(.5, .1, 30), dict(ev_sup_pos=False, ev_l1_47_pos=True))['veredicto'] == 'AMBER_MONEDA'


def _guarda_sims(dirx, sims):
    for b, s in sims.items():
        d = os.path.join(dirx, b); os.makedirs(d, exist_ok=True); s['fills'].to_pickle(d + '/fills.pkl'); s['bloq'].to_pickle(d + '/bloq.pkl')


def test_oleada_variantes_y_spec_firmada(tmp_path):
    bases = ['K6R_CALMA_kd1', 'K6R_SINCALMA_kd1']
    v = E.variantes_oleada(bases); assert len(v) == 2 * 3 * 3 and len({x['id'] for x in v}) == 18
    rng = np.random.default_rng(5); s = sims_todas(rng, p_gana=0.2); extra = {b: s['K6R_CALMA'] for b in bases}
    _guarda_sims(str(tmp_path / 'w2'), extra); md = tmp_path / 'OLEADA_2.md'; md.write_text('catalogo W2')
    spec = [dict(ola='W2', md=str(md), md_sha256=E.sha256_fichero(str(md)), dir=str(tmp_path / 'w2'), bases=bases)]; sp = tmp_path / 'spec.json'; sp.write_text(json.dumps(spec))
    out = E.carga_oleadas(str(sp)); assert len(out) == 1 and len(out[0][0]) == 18 and set(out[0][1]) == set(bases)
    spec[0]['md_sha256'] = '0' * 64; sp.write_text(json.dumps(spec))
    with pytest.raises(SystemExit): E.carga_oleadas(str(sp))                                  # no firmada => aborta
    spec[0]['md_sha256'] = E.sha256_fichero(str(md)); spec[0]['ola'] = 'W3'; sp.write_text(json.dumps(spec))
    with pytest.raises(SystemExit): E.carga_oleadas(str(sp))                                  # fuera de orden
    spec[0]['ola'] = 'W2'; spec[0]['bases'] = bases + ['NO_EXISTE']; sp.write_text(json.dumps(spec))
    with pytest.raises(SystemExit): E.carga_oleadas(str(sp))                                  # falta simulacion (missing != 0)


def test_desarrollo_con_oleada_acumula_y_usa_monedas_validas(tmp_path):
    rng = np.random.default_rng(11); sims = sims_todas(rng, p_gana=0.2); bases = ['K6R_CALMA_kd1']
    extra = {bases[0]: sims['K6R_CALMA']}; vx = E.variantes_oleada(bases)
    r1 = E.desarrollo(sims, DIAS, CORTES, ['eth', 'sol'], oleadas_extra=[(vx, extra)])
    r0 = E.desarrollo(sims, DIAS, CORTES, ['eth', 'sol'])
    assert len(r1['ranking']) == len(r0['ranking']) + 9 and [o['ola'] for o in r1['oleadas']] == ['W1', 'W2'] and r1['c_maxT'] >= r0['c_maxT'] - 1e-12
    assert all(x['id'] in {y['id'] for y in r1['ranking']} for x in vx)
    # W1 no cambia por existir W2 (mismo rng consumido en el mismo orden, W1 primero)
    a = {x['id']: x['ev'] for x in r0['ranking']}; b = {x['id']: x['ev'] for x in r1['ranking']}
    assert all(abs(a[k] - b[k]) < 1e-12 for k in a if a[k] == a[k])
