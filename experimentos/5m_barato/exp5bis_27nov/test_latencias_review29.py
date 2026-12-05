"""Tests de los hallazgos del /code-review 29-Nov sobre latencias_vigentes.py (2, 5, 7). Cada uno REPRODUCE el fallo con el codigo previo. python3 -m pytest -q test_latencias_review29.py"""
import datetime as dt, json, os, sys
import pytest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import latencias_vigentes as LV

HOY = dt.datetime(2026, 11, 29, 12, 0, tzinfo=dt.timezone.utc)


def mk_run(pq, nombre, coins, version='paquete_l_v24', status='COMPLETE', motivo=None, firma=True, n_cens=0, inicio='2026-11-28T11:00:00+00:00'):
    rd = pq / nombre; rd.mkdir(parents=True, exist_ok=True)
    (rd / 'run_manifest.json').write_text(json.dumps(dict(run_id=nombre, version=version, inicio_utc=inicio, fin_utc=inicio, config_sha='c', codigo_sha=(LV.CODIGO_SHA_V24 if version == 'paquete_l_v24' else 'x' * 64), status_final=status, reloj=dict(chrony=dict(last_offset_s=4.6e-06, system_time_s=4.6e-06, ref_id='X')))))
    if motivo is not None:
        (rd / 'informe_final.json').write_text(json.dumps(dict(status=status, motivo=motivo)))
    (rd / 'ledger.jsonl').write_text('')
    an = []
    for coin in coins:
        for tipo in ('alta', 'cancel'):
            for i in range(10):
                an.append(dict(coin=coin, tipo=tipo, estado='ancla', clase='lo', lat_ex_ms=30.0 + i, lat_rx_ms=50.0 + i, oid=f'{coin}{tipo}{i}'))
            for i in range(n_cens):
                an.append(dict(coin=coin, tipo=tipo, estado='censurada_multi', clase=None, censura_ms=900.0, oid=f'c{coin}{tipo}{i}'))
    return dict(run=nombre, estado='COMPLETE', cobertura=dict(firma_tamano=firma, intenciones=10), entradas=dict(ledger_sha256='l', libro=dict(ficheros=[])), anclas=an)


def construye(tmp_path, runs, **kw):
    j = tmp_path / 'ancla_x.json'; j.write_text(json.dumps(dict(codigo=dict(ancla_p1b_28nov_sha256='a'), sha256_resultado='b', runs=runs)))
    return LV.construye([str(j)], paquete_dir=str(tmp_path / 'paq'), hoy=HOY, seco='/no/existe', **kw)


def test_h2_blocked_por_ack_lento_entra_como_cola_con_aviso_y_sus_censuradas_cuentan(tmp_path):
    pq = tmp_path / 'paq'; r = mk_run(pq, 'rA', ('ETH',), status='BLOCKED', motivo='ack_lento_seguidos_1261ms', n_cens=4)
    d = construye(tmp_path, [r])
    run = d['runs'][0]; assert run['estado'] == 'COMPLETE' and any(a.startswith('bloqueado_por_cola_lenta(ack_lento_seguidos_1261ms)') for a in run['avisos'])
    x = d['por_moneda']['ETH']['cancel']; assert (x['n_enviadas'], x['n_ancladas'], x['n_censuradas']) == (14, 10, 4) and x['provisional']          # la cola NO desaparece: 4/14 = 28,6 % censura => provisional


@pytest.mark.parametrize('status,motivo', [('BLOCKED', 'rechazos_seguidos; ultimo rechazo literal del CLOB: invalid POLY_1271'), ('BLOCKED', 'reloj_no_verificado'), ('FAILED', 'x'), ('ABORTED', None), (None, None)])
def test_h2_otros_status_son_bloqueantes_fail_closed(tmp_path, status, motivo):
    pq = tmp_path / 'paq'; r = mk_run(pq, 'rB', ('ETH',), status=status, motivo=motivo)
    d = construye(tmp_path, [r])
    run = d['runs'][0]; assert run['estado'] == 'RECHAZADO_POR_GUARDA' and any(m.startswith('status_final_') for m in run['motivos'])                    # antes: `pass`, el run entraba en el central
    assert d['por_moneda']['ETH']['cancel'] is None


def test_h2_partial_entra_con_aviso_y_complete_sin_aviso(tmp_path):
    pq = tmp_path / 'paq'; d = construye(tmp_path, [mk_run(pq, 'rP', ('ETH',), status='PARTIAL', motivo='objetivo de anclas no alcanzado'), mk_run(pq, 'rC', ('SOL',))])
    assert d['runs'][0]['estado'] == 'COMPLETE' and 'run_parcial_objetivo_no_alcanzado' in d['runs'][0]['avisos'] and d['runs'][1]['avisos'] == ['camino_envio_heredado']      # ronda 9: run v24 sin campo hereda la referencia y lo avisa


def test_h5_btc_con_firma_produce_su_central_y_sin_firma_no(tmp_path):
    pq = tmp_path / 'paq'; d = construye(tmp_path, [mk_run(pq, 'rBTC', ('BTC', 'ETH'), firma=True)])
    c = d['L_alta_central']['BTC']; assert c['rx_ms'] is not None and c['usable_central'] and c['n'] == 10                                                    # antes: `coin != 'BTC'` a fuego => rx_ms None siempre
    assert d['L_cancel_central']['BTC']['usable_central']
    d2 = construye(tmp_path, [mk_run(pq, 'rBTC2', ('BTC', 'ETH'), firma=False)])
    assert d2['L_alta_central']['BTC']['rx_ms'] is None and 'no_medido' in d2['L_alta_central']['BTC']['calidad'] and d2['excluidos_btc_sin_firma'] == {'alta': 10, 'cancel': 10}


def test_h5_btc_con_censura_alta_queda_provisional_no_usable(tmp_path):
    pq = tmp_path / 'paq'; d = construye(tmp_path, [mk_run(pq, 'rBTC', ('BTC',), n_cens=20)])
    c = d['L_alta_central']['BTC']; assert c['rx_ms'] is not None and c['provisional'] and not c['usable_central']


def test_h7_la_bandera_previo_es_por_tipo_y_moneda_no_global(tmp_path):
    pq = tmp_path / 'paq'
    r_prev = mk_run(pq, 'rPrev', ('ETH',), version='paquete_l_v23')                      # envio previo, solo ETH
    r_nuevo = mk_run(pq, 'rNuevo', ('SOL', 'BTC'), version='paquete_l_v24', firma=True)  # envio vigente, SOL y BTC
    d = construye(tmp_path, [r_prev, r_nuevo], permite_previo=True)
    assert d['L_cancel_central']['ETH']['provisional'] and not d['L_cancel_central']['ETH']['usable_central']                                              # ETH viene de envio previo
    for c in ('SOL', 'BTC'):
        assert d['L_alta_central'][c]['usable_central'] and not d['L_alta_central'][c]['provisional'], c                                                    # antes: el previo de ETH contaminaba a SOL y BTC


# ---------------------------------------------------------------------------------------------- autorrevision recalcula_latencias_29nov.py
def test_recalcula_ancla_corrupta_se_aparta_y_run_en_marcha_se_rechaza(tmp_path, monkeypatch):
    import recalcula_latencias_29nov as RC
    pq = tmp_path / 'paq'; mk_run(pq, 'rOK', ('ETH',)); (pq / 'rEnMarcha').mkdir(); (pq / 'rEnMarcha' / 'run_manifest.json').write_text(json.dumps(dict(run_id='x', version='v', inicio_utc='2026-11-28T11:00:00+00:00')))
    anc = tmp_path / 'anc'; anc.mkdir(); (anc / 'ancla_rOK.json').write_text('{"runs": [')                  # fichero a medias (crash)
    llamadas = []
    def falso(cmd, **kw):
        llamadas.append(cmd); out = cmd[-1].split('--out ')[1]; open(out, 'w').write(json.dumps(dict(runs=[], sha256_resultado='z'))); return type('R', (), dict(stderr='', stdout='', returncode=0))()
    monkeypatch.setattr(RC.subprocess, 'run', falso)
    out = RC.ancla_de(str(pq / 'rOK'), str(anc))
    assert len(llamadas) == 1 and json.load(open(out))['sha256_resultado'] == 'z' and any(f.startswith('ancla_rOK.json.corrupto_') for f in os.listdir(anc))    # antes: size>0 => se reutilizaba el JSON roto
    assert RC.ancla_de(str(pq / 'rOK'), str(anc)) == out and len(llamadas) == 1                                                                        # idempotente: valido => no se recalcula
    with pytest.raises(SystemExit):
        RC.ancla_de(str(pq / 'rEnMarcha'), str(anc))                                                                                                   # sin status_final => no se ancla
    assert len(llamadas) == 1


# ---------------------------------------------------------------------------------------------- autorrevision btc_vs_eth_ack_29nov.py
def test_btc_vs_eth_min_acks_t_extendida_y_run_sin_status(tmp_path):
    import btc_vs_eth_ack_29nov as B
    run = lambda b, e, nb=40, ne=40: dict(BTC=dict(post_p50=b, post_n=nb), ETH=dict(post_p50=e, post_n=ne))
    assert B.ratio([run(200., 100.), run(300., 100., nb=3), run(300., 100., ne=9)], 'post_p50') == [2.0]       # runs con <10 acks de BTC o de ETH no aportan cociente (antes entraban con n=3)
    assert B.ic90([2.0, 2.1, 1.9, 2.2, 2.0, 2.1, 2.0, 1.9, 2.1])[0] < 2.0                                       # df>=7 ya no cae a 1,645 (t95 compartida)
    pq = tmp_path / 'paq'; rd = pq / 'rX'; rd.mkdir(parents=True); (rd / 'ledger.jsonl').write_text('')
    with pytest.raises(SystemExit):
        B.por_run(str(rd))                                                                                    # sin run_manifest => no se usa


# ---------------------------------------------------------------------------------------------- autorrevision fn12_carrera_29nov.py
def _lv_real_con_anclas(tmp_path):
    pq = tmp_path / 'paq'; r = mk_run(pq, 'rF', ('ETH', 'SOL', 'XRP'), n_cens=1)
    j = tmp_path / 'ancla_f.json'; j.write_text(json.dumps(dict(codigo=dict(ancla_p1b_28nov_sha256='a'), sha256_resultado='b', runs=[r])))
    d = LV.construye([str(j)], paquete_dir=str(pq), hoy=HOY)                 # seco real: D_det real
    lv = tmp_path / 'lv.json'; LV.escribe(d, str(lv)); return str(lv), j


def test_fn12_exige_sha_de_las_anclas_y_sello_motor_y_es_idempotente(tmp_path):
    import fn12_carrera_29nov as F
    lv, j = _lv_real_con_anclas(tmp_path)
    R, S = F.run(lv, B=20, out=str(tmp_path / 'o1') + '/'); R2, S2 = F.run(lv, B=20, out=str(tmp_path / 'o2') + '/')
    assert S['denominador'] == 12 and S['veredictos'] == S2['veredictos'] and R.veredicto.tolist() == R2.veredicto.tolist() and S['aviso_mezcla_clases'] == []      # determinista (semilla fija)
    j.write_text(j.read_text() + ' ')                                                                          # alguien toca el JSON de anclas: ya no es la fuente sellada
    with pytest.raises(SystemExit):
        F.run(lv, B=20, out=str(tmp_path / 'o3') + '/')
    d = json.load(open(lv)); d['sello_motor'] = 'passT_v3'; LV.escribe(d, str(tmp_path / 'lv3.json'))
    j.write_text(j.read_text().rstrip())
    with pytest.raises(SystemExit):
        F.run(str(tmp_path / 'lv3.json'), B=20, out=str(tmp_path / 'o4') + '/')


# ---------------------------------------------------------------------------------------------- review de confirmacion 29-Nov (4, 5, 8, 9)
def _chrony_run(pq, nombre, st, last):
    r = mk_run(pq, nombre, ('ETH',))
    m = json.load(open(pq / nombre / 'run_manifest.json')); m['reloj']['chrony'] = dict(last_offset_s=last, ref_id='X') if st is None else dict(last_offset_s=last, system_time_s=st, ref_id='X')
    (pq / nombre / 'run_manifest.json').write_text(json.dumps(m)); return r


@pytest.mark.parametrize('st,last,esperado', [(-0.004, 0.5, 'COMPLETE'), (0.020, 1e-6, 'RECHAZADO_POR_GUARDA'), (-0.020, 1e-6, 'RECHAZADO_POR_GUARDA'), (None, 1e-6, 'RECHAZADO_POR_GUARDA'), (float('nan'), 1e-6, 'RECHAZADO_POR_GUARDA')])
def test_c4_guarda_chrony_usa_system_time_con_signo(tmp_path, st, last, esperado):
    pq = tmp_path / 'paq'; d = construye(tmp_path, [_chrony_run(pq, 'rK', st, last)])
    assert d['runs'][0]['estado'] == esperado            # antes: guardaba last_offset_s (un -20 ms de System time con last_offset 1 us pasaba; un last_offset grande con System time bueno se rechazaba)


def test_c5_ic_de_ev_motor_devuelve_lista():
    import ev_motor_29nov as E
    r = E.ic([0.1, 0.2, 0.3, 0.0]); assert isinstance(r, list) and len(r) == 2 and r[0] < 0.15 < r[1]       # antes: el return quedo dentro de un comentario => None
    assert E.ic([1.0]) is None


def test_c8_censura_por_reloj_en_ancla_y_en_km():
    import ancla_p1b_28nov as AN
    oid = 'o1'; led = dict(intenciones={oid: dict(coin='ETH', tok='T', size='5')}, posts={oid: dict(t_send_ns=int(1000e6), t_ack_ns=int(1100e6))}, cancels={})
    ev = [(1200.0, 500, 1250.0, 1), (1300.0, 500, 1330.0, 2)]                                                  # 2 candidatos (t_ex, delta, rx, seq) => censurada_multi
    f = AN.ancla_orden(oid, led, ev)[0]
    assert f['estado'] == 'censurada_multi' and f['censura_ex_ms'] == 200.0 and f['censura_rx_ms'] == 250.0 and f['censura_ms'] == 200.0
    ev0 = []; f0 = AN.ancla_orden(oid, led, ev0)[0]; assert f0['estado'] == 'censurada_0' and f0['censura_ex_ms'] == f0['censura_rx_ms'] == f0['censura_ms']
    assert LV.censura_de(f, 'ex') == 200.0 and LV.censura_de(f, 'rx') == 250.0 and LV.censura_de(dict(censura_ms=7.0), 'rx') == 7.0       # ancla antigua: cae a censura_ms


def test_c8_km_rx_usa_la_censura_rx(tmp_path):
    pq = tmp_path / 'paq'; r = mk_run(pq, 'rM', ('ETH',))
    r['anclas'] += [dict(coin='ETH', tipo='cancel', estado='censurada_multi', clase=None, censura_ex_ms=35.0, censura_rx_ms=500.0, censura_ms=35.0, oid=f'cx{i}') for i in range(5)]
    d = construye(tmp_path, [r]); x = d['por_moneda']['ETH']['cancel']
    assert x['km_ex']['p90'] is not None and x['km_ex']['p90'] < 100                                          # ex: las 5 censuras salen del riesgo en medio de las anclas (30..39)
    assert x['km_rx']['p90'] is None or x['km_rx']['p90'] > 100                                              # rx: censuradas a 500 => la cola queda sin resolver (antes ambos KM usaban censura_ms=35)


def test_c9_denominador_es_mediana_de_eth_sol_xrp():
    import btc_vs_eth_ack_29nov as B
    m = lambda p, n=30: dict(post_p50=p, post_n=n)
    run = dict(BTC=m(300.), ETH=m(100.), SOL=m(150.), XRP=m(1000.))
    assert B.ratio([run], 'post_p50') == [2.0]                                                                  # 300 / mediana(100,150,1000)=150
    run2 = dict(BTC=m(300.), ETH=m(100.), SOL=m(150., n=3), XRP=m(1000., n=9))                                  # SOL y XRP con <10 acks no cuentan
    assert B.ratio([run2], 'post_p50') == [3.0]


def _ledger_mixto(path):
    base = 10**18; rows = []
    def orden(i, clase='ok', ack_ms=70, cancel=None):
        oid = f'o{i}'; ts = base + i * 10**10
        rows.append(dict(k='intencion', oid_local=oid, coin='ETH'))
        rows.append(dict(k='post', oid_local=oid, t_send_ns=ts, t_ack_ns=ts + ack_ms * 10**6, clase=clase))
        if cancel:
            tc = ts + 2 * 10**9; ok, err, ms = cancel
            rows.append(dict(k='cancel', oid=oid, intento=1, t_send_ns=tc, t_ack_ns=tc + ms * 10**6, ok=ok, error=err))
    for i in range(10): orden(i, cancel=(True, None, 60))
    orden(10, clase='ambiguo', ack_ms=6000, cancel=(False, 'TimeoutError: read timed out', 7000))
    orden(11, clase='429', ack_ms=40, cancel=(False, 'PolyApiException[status_code=429, error_message=x]', 40))
    orden(12, clase='rechazo', ack_ms=40, cancel=(False, None, 50))
    open(path, 'w').write('\n'.join(json.dumps(r) for r in rows) + '\n')


def test_c1_ledger_ack_censura_ambiguo_y_timeout_y_excluye_rechazos(tmp_path):
    _ledger_mixto(tmp_path / 'ledger.jsonl'); a = LV._ledger_ack(str(tmp_path))['ETH']
    assert len(a['post_http']) == 10 and a['post_cens'] == [6000.0] and a['delete_cens'] == [7000.0] and len(a['delete_http']) == 10      # antes: la cola de 6-7 s desaparecia del ledger_ack


def test_c1_btc_vs_eth_p50_con_censura_km(tmp_path):
    import btc_vs_eth_ack_29nov as B
    rd = tmp_path / 'r'; rd.mkdir(); _ledger_mixto(rd / 'ledger.jsonl')
    (rd / 'run_manifest.json').write_text(json.dumps(dict(run_id='r', version='v', inicio_utc='2026-11-28T11:00:00+00:00', status_final='COMPLETE')))
    d = B.por_run(str(rd))['ETH']; assert d['post_n'] == 10 and d['post_cens_n'] == 1 and d['del_cens_n'] == 1 and d['post_p50'] == 70.0


# ---------------------------------------------------------------------------------------------- RONDA FINAL (tercer review): imp 3, imp 4
def test_f3_envio_sin_t_ack_es_censurado_por_fin_utc_y_sale_en_ack_http_km(tmp_path):
    base = 10**18; rows = []
    for i in range(10):
        oid = f'o{i}'; ts = base + i * 10**10
        rows += [dict(k='intencion', oid_local=oid, coin='ETH'), dict(k='post', oid_local=oid, t_send_ns=ts, t_ack_ns=ts + 70 * 10**6, clase='ok'), dict(k='cancel', oid=oid, intento=1, t_send_ns=ts + 2 * 10**9, t_ack_ns=ts + 2 * 10**9 + 60 * 10**6, ok=True)]
    ts = base + 200 * 10**9
    rows += [dict(k='intencion', oid_local='p', coin='ETH'), dict(k='post', oid_local='p', t_send_ns=ts)]                            # POST sin t_ack_ns (pendiente al cierre)
    rows += [dict(k='intencion', oid_local='q', coin='ETH'), dict(k='post', oid_local='q', t_send_ns=ts + 10**9, t_ack_ns=ts + 10**9 + 70 * 10**6, clase='ok'), dict(k='cancel', oid='q', intento=1, t_send_ns=ts + 2 * 10**9)]   # DELETE sin t_ack_ns
    (tmp_path / 'ledger.jsonl').write_text('\n'.join(json.dumps(r) for r in rows) + '\n')
    fin = dt.datetime.fromtimestamp((ts + 4 * 10**9) / 1e9, dt.timezone.utc).isoformat()
    (tmp_path / 'run_manifest.json').write_text(json.dumps(dict(fin_utc=fin)))
    a = LV._ledger_ack(str(tmp_path))['ETH']
    assert a['post_cens'] == [pytest.approx(4000.0, abs=1)] and a['delete_cens'] == [pytest.approx(2000.0, abs=1)]                     # antes: ni se miraban
    sin_manifest = tmp_path / 'sm'; sin_manifest.mkdir(); (sin_manifest / 'ledger.jsonl').write_text((tmp_path / 'ledger.jsonl').read_text())
    b = LV._ledger_ack(str(sin_manifest))['ETH']; assert b['post_cens'] and b['post_cens'][0] >= 0                                  # sin fin_utc: el ultimo instante visto


def test_f3_ack_http_km_con_censuradas_en_la_salida(tmp_path):
    pq = tmp_path / 'paq'; r = mk_run(pq, 'rK', ('ETH',))
    base = 10**18; rows = []
    for i in range(12):
        oid = f'o{i}'; ts = base + i * 10**10
        rows += [dict(k='intencion', oid_local=oid, coin='ETH'), dict(k='post', oid_local=oid, t_send_ns=ts, t_ack_ns=ts + 70 * 10**6, clase='ok')]
    ts = base + 99 * 10**10; rows += [dict(k='intencion', oid_local='z', coin='ETH'), dict(k='post', oid_local='z', t_send_ns=ts, t_ack_ns=ts + 9 * 10**9, clase='ambiguo', error='Timeout')]
    (pq / 'rK' / 'ledger.jsonl').write_text('\n'.join(json.dumps(x) for x in rows) + '\n')
    d = construye(tmp_path, [r]); k = d['por_moneda']['ETH']['ack_http_km']['post']
    assert k['n_validas'] == 12 and k['n_censuradas'] == 1 and k['p50'] == pytest.approx(70.0)


def test_f4_t95_unica_scipy_o_tabla_hasta_30():
    import tdist as T, ev_motor_29nov as E, btc_vs_eth_ack_29nov as B
    assert T.t95(5) == pytest.approx(2.015, abs=2e-3) and T.t95(30) == pytest.approx(1.697, abs=2e-3) and T.t95(100) == pytest.approx(1.660, abs=2e-3)
    assert not hasattr(E, 'T90') and not hasattr(B, 'T90')                                                                          # sin copias de la tabla
    with pytest.raises(ValueError):
        T.t95(0)


def test_f4_sin_scipy_tabla_exacta_hasta_df30_y_normal_despues(monkeypatch):
    import builtins, tdist as T
    real = builtins.__import__
    monkeypatch.setattr(builtins, '__import__', lambda n, *a, **k: (_ for _ in ()).throw(ImportError()) if n.startswith('scipy') else real(n, *a, **k))
    assert T.t95(12) == 1.782 and T.t95(30) == 1.697 and T.t95(31) == 1.645 and T.t95(500) == 1.645


def test_f4_ev_motor_y_btc_vs_eth_usan_la_misma_funcion():
    import ev_motor_29nov as E, btc_vs_eth_ack_29nov as B, tdist as T
    v = [0.1, 0.2, 0.3, 0.0, 0.25, 0.15, 0.05, 0.12, 0.22, 0.18, 0.09, 0.14]
    import numpy as np, statistics, math
    ic = E.ic(v); m = float(np.mean(v)); se = float(np.std(v, ddof=1)) / math.sqrt(len(v)); assert ic == pytest.approx([m - T.t95(11) * se, m + T.t95(11) * se])
    assert B.ic90(v) == pytest.approx(ic)                                                                                            # df 11 (> 10): antes 1,70 vs 1,645 en copias distintas
