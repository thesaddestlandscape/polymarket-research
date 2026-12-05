"""Tests de las guardas/versionado del recalculo de latencias_vigentes (29-Nov, ANEXO6 §4). python3 -m pytest -q test_latencias_recalculo_29nov.py"""
import datetime as dt, json, os, sys
import pytest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import latencias_vigentes as LV
import recalcula_latencias_29nov as RC

HOY = dt.datetime(2026, 11, 29, 12, 0, tzinfo=dt.timezone.utc)


def _run(tmp_path, nombre, version='paquete_l_v24', inicio='2026-11-28T11:00:00+00:00', chrony=4.6e-06, firma=True, n_cancel=None):
    """Fixture: dir de run (run_manifest + ledger vacio) + JSON de ancla sintetico con 10 anclas lo (30..39 ms ex / +20 rx) por moneda y tipo y las censuradas pedidas."""
    pq = tmp_path / 'paq'; rd = pq / nombre; rd.mkdir(parents=True)
    (rd / 'run_manifest.json').write_text(json.dumps(dict(run_id=nombre, version=version, inicio_utc=inicio, fin_utc=inicio, config_sha='c', codigo_sha=(LV.CODIGO_SHA_V24 if version == 'paquete_l_v24' else 'x' * 64), status_final='COMPLETE', reloj=dict(chrony=dict(last_offset_s=chrony, system_time_s=chrony, ref_id='X')))))
    (rd / 'ledger.jsonl').write_text('')
    an = []
    for coin in ('BTC', 'ETH', 'SOL', 'XRP'):
        for tipo in ('alta', 'cancel'):
            for i in range(10):
                an.append(dict(coin=coin, tipo=tipo, estado='ancla', clase='lo', lat_ex_ms=30.0 + i, lat_rx_ms=50.0 + i, oid=f'{coin}{tipo}{i}'))
            for i in range((n_cancel or {}).get((coin, tipo), 0)):
                an.append(dict(coin=coin, tipo=tipo, estado='censurada_multi', clase=None, censura_ms=500.0, oid=f'c{coin}{tipo}{i}'))
    j = tmp_path / f'ancla_{nombre}.json'
    j.write_text(json.dumps(dict(codigo=dict(ancla_p1b_28nov_sha256='a'), sha256_resultado='b', runs=[dict(run=nombre, estado='COMPLETE', cobertura=dict(firma_tamano=firma, intenciones=10),
                entradas=dict(ledger_sha256='l', libro=dict(ficheros=[])), anclas=an)])))
    return str(j), str(pq)


def _construye(j, pq, **kw):
    return LV.construye([j], paquete_dir=pq, hoy=HOY, seco='/no/existe', **kw)


def test_run_vigente_con_firma_es_central_usable_y_btc_central_con_firma(tmp_path):
    j, pq = _run(tmp_path, 'r1'); d = _construye(j, pq)
    assert [r['estado'] for r in d['runs']] == ['COMPLETE']
    for c in ('BTC', 'ETH', 'SOL', 'XRP'):
        x = d['por_moneda'][c]['cancel']; assert x['tasa_censura'] == 0 and x['n_censuradas'] == 0 and x['usable_central'] is True
    assert d['L_cancel_central']['ETH']['usable_central'] and d['L_cancel_central']['BTC']['rx_ms'] is not None and d['L_cancel_central']['BTC']['usable_central']   # review 5: BTC SI es central cuando sus anclas vienen de un run con firma de tamano (el ensayo BTC produce su central)


@pytest.mark.parametrize('kw,motivo', [(dict(inicio='2026-11-10T00:00:00+00:00'), 'edad'), (dict(chrony=0.02), 'chrony'), (dict(version='paquete_l_v23'), 'requiere_ab')])
def test_guardas_rechazan_fail_closed(tmp_path, kw, motivo):
    j, pq = _run(tmp_path, 'r1', **kw); d = _construye(j, pq)
    r = d['runs'][0]; assert r['estado'] == 'RECHAZADO_POR_GUARDA' and any(motivo in m for m in r['motivos'])
    assert all(not d['L_cancel_central'][c]['usable_central'] and d['L_cancel_central'][c]['rx_ms'] is None for c in LV.MONEDAS)   # sin run aceptado no hay central


def test_sin_run_manifest_se_rechaza(tmp_path):
    j, pq = _run(tmp_path, 'r1'); os.remove(os.path.join(pq, 'r1', 'run_manifest.json')); d = _construye(j, pq)
    assert d['runs'][0]['motivos'] == ['sin_run_manifest']


def test_permite_previo_entra_provisional_no_usable(tmp_path):
    j, pq = _run(tmp_path, 'r1', version='paquete_l_v23'); d = _construye(j, pq, permite_previo=True)
    assert d['runs'][0]['estado'] == 'COMPLETE' and 'requiere_ab' in d['runs'][0]['avisos'][0]
    x = d['L_cancel_central']['ETH']; assert x['rx_ms'] is not None and x['provisional'] and not x['usable_central']
    assert LV.l_cancel_rx(d, 'ETH') == x['rx_ms'] and LV.l_cancel_rx(d, 'ETH', solo_usable=True) is None


def test_btc_sin_firma_se_excluye_y_el_resto_entra_contado(tmp_path):
    j, pq = _run(tmp_path, 'r1', firma=False); d = _construye(j, pq)
    assert d['por_moneda']['BTC']['alta'] is None and d['por_moneda']['BTC']['cancel'] is None and d['excluidos_btc_sin_firma'] == {'alta': 10, 'cancel': 10}
    assert d['por_moneda']['ETH']['cancel']['n_ancladas'] == 10 and 'sin_firma_de_tamano' in d['runs'][0]['avisos']


def test_censura_se_cuenta_no_se_excluye_y_provisional_si_mayor_10(tmp_path):
    j, pq = _run(tmp_path, 'r1', n_cancel={('ETH', 'cancel'): 2, ('SOL', 'cancel'): 1}); d = _construye(j, pq)
    e = d['por_moneda']['ETH']['cancel']; assert (e['n_enviadas'], e['n_ancladas'], e['n_censuradas']) == (12, 10, 2) and e['provisional'] and not e['usable_central']      # 2/12 = 16,7 %
    s = d['por_moneda']['SOL']['cancel']; assert (s['n_enviadas'], s['n_censuradas']) == (11, 1) and s['tasa_censura'] == pytest.approx(1 / 11, abs=1e-3) and s['usable_central']           # 9,1 % <= 10 %
    assert e['km_ex']['p50'] is not None


def test_carga_rechaza_central_igual_a_brazo_heredado(tmp_path):
    j, pq = _run(tmp_path, 'r1'); d = _construye(j, pq)
    for brazo in (74.0, 119.0, 147.0, 1320.0):
        x = json.loads(json.dumps(d)); x['L_cancel_central']['ETH']['rx_ms'] = brazo
        p = tmp_path / 'x.json'; LV.escribe(x, str(p))
        with pytest.raises(LV.LatenciasInvalidas): LV.carga(str(p))


def test_versionado_escribe_una_vez_archiva_anterior_y_puntero_atomico(tmp_path):
    j, pq = _run(tmp_path, 'r1'); d = _construye(j, pq); vd = str(tmp_path / 'v'); pu = str(tmp_path / 'puntero.json')
    ant = LV.escribe(d, pu)                                                    # vigente previo
    d2 = dict(d); d2['nota_test'] = 'otro'
    ruta, s2 = LV.escribe_version(d2, vd, pu)
    assert os.path.exists(ruta) and LV.carga(pu)['sha256_contenido'] == s2['sha256_contenido'] != ant['sha256_contenido']
    assert os.path.exists(os.path.join(vd, f"latencias_vigentes_{ant['sha256_contenido'][:16]}.json"))               # el anterior queda archivado e intacto
    ruta2, s3 = LV.escribe_version(d2, vd, pu); assert ruta2 == ruta and s3['sha256_contenido'] == s2['sha256_contenido']   # idempotente
    open(ruta, 'a').write(' ')                                                  # alguien toca una version: la siguiente escritura del mismo contenido falla
    with pytest.raises(LV.LatenciasInvalidas): LV.escribe_version(d2, vd, pu)


def test_recalculo_sin_run_aceptado_deja_el_puntero_intacto(tmp_path):
    j, pq = _run(tmp_path, 'r1', inicio='2026-11-01T00:00:00+00:00'); pu = tmp_path / 'p.json'; pu.write_text('{"intacto": 1}')
    anc = tmp_path / 'ancla'; anc.mkdir(); os.replace(j, anc / 'ancla_r1.json')
    # el orquestador usa construye() con la guardas reales: forzamos paquete_dir via monkeypatch del modulo
    LV_PAQ = LV.PAQUETE_L_DIR; LV.PAQUETE_L_DIR = pq
    try:
        rc = RC.main(['--ancla-dir', str(anc), '--puntero', str(pu), '--versiones-dir', str(tmp_path / 'v'), '--hoy', '2026-11-29T12:00:00+00:00'])
    finally:
        LV.PAQUETE_L_DIR = LV_PAQ
    assert rc == 3 and pu.read_text() == '{"intacto": 1}'


def test_d_det_real_se_construye_del_k_resumen_y_no_es_el_hold(tmp_path):
    seco = tmp_path / 's.jsonl'
    seco.write_text(json.dumps(dict(tipo='k_resumen', ts='t', lags_ms=dict(trig_a_dec_libro=dict(n=20000, p50=3.0, p90=5.1, p99=12.0, max=107.0), trig_a_dec_binance=dict(n=10, p50=3.5, p90=6.4, p99=14.0, max=117.0)))) + '\n')
    dd = LV.d_det_real(str(seco), dict(p50=0.01, p90=0.015)); assert dd['estado'].startswith('medido') and dd['p50'] == pytest.approx(3.01) and dd['p90'] == pytest.approx(5.115) and dd['n'] == 20000
    assert LV.d_det_real('/no/existe')['estado'] == 'no_medido'


def test_btc_vs_eth_ack_veredictos():
    import btc_vs_eth_ack_29nov as B
    assert B.veredicto([2.5, 2.2, 3.0, 2.8]).startswith('BTC_LENTO') and B.veredicto([1.0, 0.9, 1.1, 1.05]).startswith('RITMO_COMUN')
    assert B.veredicto([3.0]).startswith('INSUFFICIENT') and B.ic90([2.0, 2.0]) == [2.0, 2.0]
    assert B.ratio([dict(BTC=dict(post_p50=200.0, post_n=30), ETH=dict(post_p50=100.0, post_n=30)), dict(BTC=dict(post_p50=None, post_n=0), ETH=dict(post_p50=100.0, post_n=30))], 'post_p50') == [2.0]


def _ledger_con_post(pq, nombre):
    L = [dict(k='intencion', oid_local='o1', coin='ETH', t_decision_ns=1_000_000_000), dict(k='post', oid_local='o1', t_send_ns=1_020_000_000, t_ack_ns=1_090_000_000, clase='ok')]
    (pq / nombre / 'ledger.jsonl').write_text('\n'.join(json.dumps(x) for x in L) + '\n')


def test_run_provisional_no_alimenta_d_post_ni_ack_http(tmp_path):
    from pathlib import Path
    j, pq = _run(tmp_path, 'r1'); _ledger_con_post(Path(pq), 'r1'); d = _construye(j, pq)                                               # run vigente: SI alimenta
    assert d['por_moneda']['ETH']['ack_http'].get('post_http', {}).get('n') == 1 and d['D_post']['n'] == 1 and d['D_post']['ack_runs_provisionales_excluidos'] == []
    tmp2 = tmp_path / 'b'; tmp2.mkdir(); j, pq = _run(tmp2, 'r2', version='paquete_l_v23'); _ledger_con_post(Path(pq), 'r2'); d = _construye(j, pq, permite_previo=True)     # run previo/PROVISIONAL: NO
    assert d['runs'][0]['estado'] == 'COMPLETE' and not d['por_moneda']['ETH']['ack_http'] and not d['por_moneda']['ETH']['d_post_decision_a_envio'].get('n') and not d['D_post']['n'] and d['D_post']['ack_runs_provisionales_excluidos'] == ['r2'], d['D_post']
    assert d['por_moneda']['ETH']['ack_http_km']['post']['n_validas'] == 0


def test_firmador_roto_en_fase_b_deja_el_run_provisional_con_aviso(tmp_path):
    from pathlib import Path
    j, pq = _run(tmp_path, 'r1'); _ledger_con_post(Path(pq), 'r1'); (Path(pq) / 'r1' / 'informe_final.json').write_text(json.dumps(dict(status='COMPLETE', motivo='ok', firmador_roto_en_fase_b=True)))
    m = LV.meta_run(os.path.join(pq, 'r1')); assert m['firmador_roto_en_fase_b'] is True
    d = _construye(j, pq); assert 'firmador_roto_en_fase_b' in d['runs'][0]['avisos'] and d['L_cancel_central']['ETH']['provisional'] and not d['L_cancel_central']['ETH']['usable_central'] and not d['D_post']['n']


def test_r13_4_recalculo_sin_run_no_provisional_o_sin_d_post_no_escribe_ni_mueve_puntero(tmp_path):
    from pathlib import Path
    def corre(tmp, nombre, ledger, **kw):
        tmp.mkdir(); j, pq = _run(tmp, nombre, **kw)
        if ledger: _ledger_con_post(Path(pq), nombre)
        pu = tmp / 'p.json'; pu.write_text('{"intacto": 1}'); anc = tmp / 'ancla'; anc.mkdir(); os.replace(j, anc / f'ancla_{nombre}.json'); vd = tmp / 'v'
        orig = LV.construye; LV.construye = lambda *a, **k: orig(*a, **dict(k, paquete_dir=pq, seco='/no/existe'))                    # paquete_dir se liga en la definicion: hay que inyectarlo
        try: rc = RC.main(['--ancla-dir', str(anc), '--puntero', str(pu), '--versiones-dir', str(vd), '--hoy', '2026-11-29T12:00:00+00:00', '--permite-previo'])
        finally: LV.construye = orig
        return rc, pu.read_text(), vd
    rc, pu, vd = corre(tmp_path / 'prov', 'r1', True, version='paquete_l_v23')                       # solo un run PROVISIONAL (requiere_ab, aceptado por --permite-previo)
    assert rc == 3 and pu == '{"intacto": 1}' and not vd.exists()
    rc, pu, vd = corre(tmp_path / 'sinpost', 'r2', False)                                              # run valido pero D_post n==0 (ledger sin posts)
    assert rc == 3 and pu == '{"intacto": 1}' and not vd.exists()
    rc, pu, vd = corre(tmp_path / 'ok', 'r3', True)                                                    # control: run valido con un post => escribe
    assert rc == 0 and pu != '{"intacto": 1}' and vd.exists()
