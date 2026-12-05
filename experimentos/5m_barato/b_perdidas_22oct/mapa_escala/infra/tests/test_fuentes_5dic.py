import os, sys, tempfile
TMP = os.environ.get('MAPA_INFRA_TEST_TMP') or tempfile.mkdtemp(prefix='mapa_infra_test5_'); os.environ['MAPA_INFRA_TEST_TMP'] = TMP      # un solo TMP por proceso (convive con test_infra en un pytest)
os.environ['MAPA_INFRA_ROOT'] = TMP + '/dl'; os.environ['MAPA_INFRA_VOL'] = TMP + '/vol'
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, '/root/polymarket-research')
import pathlib, pytest
import infra_lib as L, extrae_onchain_ext as E


@pytest.fixture(autouse=True)
def _lock_dir_propio(tmp_path, monkeypatch):
    monkeypatch.setattr(E, 'LOCK_DIR', str(tmp_path))      # ronda 10: nunca el /tmp real (el cron podria tenerlo)


@pytest.fixture
def cadena(tmp_path, monkeypatch):
    """Directorio propio de cadena on-chain; todo lo que se parchea se restaura solo (monkeypatch), sin ensuciar a otros tests."""
    monkeypatch.setattr(E, 'BASE_CHAIN', tmp_path)
    return tmp_path


def touch(base, n): base.mkdir(parents=True, exist_ok=True); (base / n).write_bytes(b'x')


def test_fuentes_v1_v3(cadena):
    assert E.fuentes_onchain('2026-12-04') == []                      # nada
    touch(cadena, 'onchain_fills_2026-12-04.csv.gz'); assert E.fuentes_onchain('2026-12-04') == []   # >=23-Nov solo V1: fail-closed
    touch(cadena, 'onchain_fills_v3_2026-12-04.csv.gz'); assert [x.name for x in E.fuentes_onchain('2026-12-04')] == ['onchain_fills_2026-12-04.csv.gz', 'onchain_fills_v3_2026-12-04.csv.gz']
    touch(cadena, 'onchain_fills_v3_2026-12-06.csv.gz'); assert E.fuentes_onchain('2026-12-06') == []      # ronda 5: V1 SIEMPRE obligatoria (tambien tras el 3-Dic): solo V3 -> [] (sin extraccion parcial)
    touch(cadena, 'onchain_fills_2026-12-06.csv.gz'); assert len(E.fuentes_onchain('2026-12-06')) == 2
    touch(cadena, 'onchain_fills_2026-11-10.csv.gz'); assert [x.name for x in E.fuentes_onchain('2026-11-10')] == ['onchain_fills_2026-11-10.csv.gz']          # antiguo: solo V1, identico a antes
    touch(cadena, 'onchain_fills_v3_2026-12-02.csv.gz'); assert E.fuentes_onchain('2026-12-02') == []        # solo V3 -> [] (sin extraccion parcial)
    touch(cadena, 'onchain_fills_2026-12-02.csv.gz'); assert len(E.fuentes_onchain('2026-12-02')) == 2


def test_tp1_excluye_taker_exchange_v3(tmp_path, monkeypatch):
    import gzip, tp1 as P, cadena_norm as CN
    H = 'tipo,bloque,ts_est,tx,log_index,order_hash,maker,taker,side,token_id,maker_amt,taker_amt,fee\n'
    rows = [f'F,1,900.0,0xa,1,h,0xmk,0xuser,0,111,2.0,10.0,0\n', f'F,1,900.0,0xa,2,h,0xuser,{CN.EX_V1},0,111,2.0,10.0,0\n', f'F,1,900.0,0xb,1,h,0xuser,{CN.EX_V3},0,111,2.0,10.0,0\n']
    f = tmp_path / 'm5.csv.gz'
    with gzip.open(f, 'wt') as fh: fh.write(H + ''.join(rows))
    monkeypatch.setattr(P, 'onchain', lambda marco, d: f)
    X, nrow, ndup = P.calcula_marco('2026-12-04', '5min', {'111': ('ETH', 0, 'M1', 1000, 'YES')})
    assert nrow == 1 and list(X.maker) == ['0xmk'], (nrow, X)


def test_tp1_rebate_por_mercado_y_fecha():
    import numpy as np, pandas as pd, tp1 as P
    def X(coin): return pd.DataFrame(dict(coin=[coin], pc=[0.05], coste=[10.0], acc=[200.0], T=[100.0], maker=['0xm'], mid=['M'], lc=['YES'], fin=[1000.0], tx=['t'], li=[0]))
    old = 0.014 * (1 - 0.05) * 10.0
    assert abs(P.clasifica(X('ETH'), '2026-10-30', '5min').reb.iloc[0] - old) < 1e-12 and abs(P.clasifica(X('XRP'), '2026-11-20', '15min').reb.iloc[0] - old) < 1e-12      # dias previos: identico al 0,014 fijo
    assert abs(P.clasifica(X('SOL'), '2026-12-04', '5min').reb.iloc[0] - 0.01 * 0.2 * 0.95 * 10.0) < 1e-12 and abs(P.clasifica(X('BTC'), '2026-12-04', '5min').reb.iloc[0] - 0.05 * 0.2 * 0.95 * 10.0) < 1e-12
    assert np.isnan(P.clasifica(X('SOL'), '2026-11-21', '5min').reb.iloc[0])      # fee ambiguo: missing != 0
    for c in ('BTC', 'ETH', 'SOL', 'XRP', 'DOGE', 'BNB', 'HYPE'):      # identidad con octubre: TODAS las monedas, 5m y 15m, antes del corte = 0,014 fijo de antes
        for m in ('5min', '15min'): assert abs(P.clasifica(X(c), '2026-10-15', m).reb.iloc[0] - old) < 1e-12, (c, m)
    assert np.isnan(P.clasifica(X('DOGE'), '2026-12-04', '5min').reb.iloc[0]) and np.isnan(P.clasifica(X('PEPE'), '2026-12-04', '5min').reb.iloc[0])      # tras el corte sin fee medido: NaN explicito (excluido)


def test_cabecera_distinta_es_runtimeerror_y_el_dia_queda_failed(tmp_path, monkeypatch):
    import gzip, extraer_onchain_15m as EO
    t = tmp_path / 'hdr'; t.mkdir(); cad = tmp_path / 'cad'
    monkeypatch.setattr(E, 'BASE_CHAIN', cad)
    a, b = t / 'a.csv.gz', t / 'b.csv.gz'
    for p, h in ((a, 'tipo,token_id,x\n'), (b, 'tipo,token_id,y\n')):
        with gzip.open(p, 'wt') as f: f.write(h + 'F,1,0\n')
    monkeypatch.setattr(EO, 'OUT', t / 'out'); monkeypatch.setattr(EO, 'PREF', 'm5'); monkeypatch.setattr(EO, 'tokens_15m', lambda d: {'1'})
    with pytest.raises(RuntimeError): EO.extraer('2026-12-04', forzar=True, srcs=[a, b])      # antes SystemExit (BaseException): mataba al orquestador entero
    # y a nivel de dia: extrae_dia captura Exception por marco -> manifest FAILED de ese dia, sin abortar
    monkeypatch.setattr(E.T, 'tokens_dia', lambda d, ms: ({'5min': {'1': ('ETH', 0, 'M1', 1000, 'YES')}}, dict(ficheros=0, truncados=[], en_escritura=[], fuente='x', registro=[])))
    cad.mkdir(); (cad / 'onchain_fills_2026-12-04.csv.gz').write_bytes(a.read_bytes()); (cad / 'onchain_fills_v3_2026-12-04.csv.gz').write_bytes(b.read_bytes())
    monkeypatch.setattr(EO, 'DL', L.ROOT); m = E.extrae_dia('2026-12-04', ['5min'], forzar=True)
    assert m['estado'] == 'FAILED' and m['marcos']['5min']['estado'] == 'FAILED' and (L.INFRA / 'runs' / 'extract_2026-12-04.json').exists(), m
    (L.INFRA / 'runs' / 'extract_2026-12-04.json').unlink()      # no deja el manifest del fixture para otros tests


def test_extraer_sin_escribir_devuelve_false_y_main_sale_con_rc1(tmp_path, monkeypatch):
    import gzip, extraer_onchain_15m as EO
    src = tmp_path / 's.csv.gz'
    with gzip.open(src, 'wt') as f: f.write('tipo,token_id,x\nF,9,0\n')
    monkeypatch.setattr(EO, 'OUT', tmp_path / 'out'); monkeypatch.setattr(EO, 'PREF', 'm5'); monkeypatch.setattr(EO, 'tokens_15m', lambda d: {'1'})      # ningun token coincide -> 0 filas
    assert EO.extraer('2026-12-04', forzar=True, srcs=[src]) is False and not list((tmp_path / 'out').glob('*.csv.gz'))
    monkeypatch.setattr(EO.CN, 'rutas', lambda dia, **k: (_ for _ in ()).throw(FileNotFoundError('sin V3')))
    assert EO.extraer('2026-12-04', forzar=True) is False      # cadena incompleta -> no se extrae
    monkeypatch.setattr(EO, 'extraer', lambda *a, **k: False); monkeypatch.setattr(EO, 'retencion', lambda *a: None); monkeypatch.setattr(EO, 'guarda', lambda: None)
    monkeypatch.setattr(sys, 'argv', ['x', '--dia', '2026-12-04']); monkeypatch.setattr(EO, 'MARCO', EO.MARCO); monkeypatch.setattr(EO, 'PREF', EO.PREF); monkeypatch.setattr(EO, 'OUT', EO.OUT)      # main() reasigna estos globals: se restauran
    with pytest.raises(SystemExit) as e: EO.main()
    assert e.value.code == 1


def test_n4_ev_reb_excluye_dias_con_fee_ambiguo():
    import numpy as np, pandas as pd, n4 as N4
    def fila(dia, fin, pnl, reb): return dict(dia=dia, coin='ETH', b=7, tt=0, lc='YES', mid='M', maker='0xm', fin=fin, coste=10.0, acc=100.0, reb=reb, pnl=pnl, nf=1)
    C = pd.DataFrame([fila('2026-11-19', 100, 1.0, 0.1), fila('2026-11-21', 200, -3.0, np.nan), fila('2026-11-24', 300, 2.0, 0.2)])
    R = N4.minera(C, ['2026-11-19', '2026-11-21', '2026-11-24'], '2026-11-21')
    r = R[(R.coin == 'ETH') & (R.bucket == '0.08-0.09') & (R['T'] == '60-120') & (R.lado == 'YES')].iloc[0]
    assert abs(r.ev - (1.0 - 3.0 + 2.0) / 30.0) < 1e-12                       # el EV sin rebate usa TODOS los dias
    assert abs(r.ev_reb - ((1.0 + 2.0 + 0.1 + 0.2) / 20.0)) < 1e-12, r.ev_reb   # ev_reb excluye el dia ambiguo entero (pnl, coste y rebate)
    assert R.attrs['dias_reb_excluidos'] == ['2026-11-21(ETH)'] and '2026-11-21(ETH)' in N4.texto(N4.refina(R, C), 't', 3)


def test_extraer_fuente_truncada_no_se_traga_y_no_deja_tmp(tmp_path, monkeypatch):
    import gzip, extraer_onchain_15m as EO
    raw = gzip.compress(('tipo,token_id,x\n' + ''.join('F,1,%d\n' % i for i in range(20000))).encode())
    src = tmp_path / 'trunc.csv.gz'; src.write_bytes(raw[:len(raw) // 2])      # gz truncado a mitad
    monkeypatch.setattr(EO, 'OUT', tmp_path / 'out'); monkeypatch.setattr(EO, 'PREF', 'm5'); monkeypatch.setattr(EO, 'tokens_15m', lambda d: {'1'})
    assert EO.extraer('2026-12-04', forzar=True, srcs=[src]) is False
    out = tmp_path / 'out'; assert not list(out.glob('*'))      # ni destino ni .tmp
    # RuntimeError de cabecera: tampoco deja .tmp
    a, b = tmp_path / 'a.csv.gz', tmp_path / 'b.csv.gz'
    for p, h in ((a, 'tipo,token_id,x\n'), (b, 'tipo,token_id,y\n')):
        with gzip.open(p, 'wt') as f: f.write(h + 'F,1,0\n')
    with pytest.raises(RuntimeError): EO.extraer('2026-12-04', forzar=True, srcs=[a, b])
    assert not list(out.glob('*'))


def test_tp1_ev_con_rebate_excluye_filas_nan_de_numerador_y_denominador(monkeypatch):
    import numpy as np, pandas as pd, tp1 as P
    d = '2026-11-21'; monkeypatch.setattr(L, 'FWD0', d); monkeypatch.setattr(L, 'FWD1', d)
    P.dirs().mkdir(parents=True, exist_ok=True)
    C = pd.DataFrame([dict(nicho='N1', coin='BTC', mid='M1', lc='YES', maker='0xa', coste=10.0, acc=20.0, reb=0.1, nf=1, fin=1000.0),
                      dict(nicho='N1', coin='ETH', mid='M2', lc='NO', maker='0xb', coste=10.0, acc=10.0, reb=np.nan, nf=1, fin=1000.0)])
    C.to_csv(P.dirs() / f'celdas_{d}.csv.gz', index=False, compression='gzip'); L.atomic_json(P.dirs() / f'tp1_{d}.json', dict(estado='COMPLETE'))
    try:
        ev = P.evalua({'M1': 'YES', 'M2': 'YES'}, hoy='2026-12-05')['N1']
        assert abs(ev['ev'] - 0.0) < 1e-12 and abs(ev['ev_con_rebate'] - (10.0 + 0.1) / 10.0) < 1e-12, ev
        assert ev['reb_excluidos'] == [f'{d}(ETH)'] and 'EXCLUIDAS' in P.informe({'N1': ev}, '2026-12-05')
        assert abs(ev['ev_subconjunto_reb_conocido'] - 1.0) < 1e-12 and abs(ev['pct_coste_excluido_reb'] - 0.5) < 1e-12 and 'coste excluido 50.0%' in P.informe({'N1': ev}, '2026-12-05')
    finally:
        for n in (f'celdas_{d}.csv.gz', f'tp1_{d}.json'): (P.dirs() / n).unlink(missing_ok=True)


def _gz(p, texto):
    import gzip
    with gzip.open(p, 'wt') as f: f.write(texto)


def _fixture_dia(tmp_path, monkeypatch, d='2026-12-04', ok_header=True):
    """Cadena V1+V3 minima, un token 'T1' del mapa de 5min, destino en carpeta de test. -> (cad, extractor listo)."""
    import extraer_onchain_15m as EO
    cad = tmp_path / 'cad'; cad.mkdir(); monkeypatch.setattr(E, 'BASE_CHAIN', cad)
    H = 'tipo,bloque,ts_est,tx,log_index,order_hash,maker,taker,side,token_id,maker_amt,taker_amt,fee\n'
    _gz(cad / f'onchain_fills_{d}.csv.gz', H + 'F,1,1.0,0xa,1,h,0xm,0xt,0,T1,1,1,0\n')
    _gz(cad / f'onchain_fills_v3_{d}.csv.gz', (H + 'F,1,2.0,0xb,1,h,0xm,0xt,0,T1,1,1,0\n') if ok_header else 'tipo,token_id,y\nF,T1,0\n')
    monkeypatch.setattr(E, 'carpeta', lambda m: tmp_path / 'out'); (tmp_path / 'out').mkdir()
    monkeypatch.setattr(E.T, 'tokens_dia', lambda dd, ms: ({'5min': {'T1': ('ETH', 0, 'M1', 1000, 'YES')}}, dict(ficheros=1, truncados=[], en_escritura=[], fuente='x', registro=[])))
    monkeypatch.setattr(E, 'ESPERADO', {}); monkeypatch.setattr(E, 'retencion', lambda m, dias=60: None)
    monkeypatch.setattr(EO, 'DL', L.ROOT); return cad, EO


def test_reextraccion_fallida_no_da_evidencia_y_el_dia_siguiente_sigue_en_sin_v3(tmp_path, monkeypatch):
    d = '2026-12-04'; cad, EO = _fixture_dia(tmp_path, monkeypatch, d, ok_header=False)      # V3 con cabecera distinta -> RuntimeError
    dst = E.destino('5min', d); _gz(dst, 'tipo,token_id\nF,T1\n')                           # fichero viejo SOLO V1 (sin sidecar)
    assert E.estado_previo('5min', d) == 'sin_v3'
    m = E.extrae_dia(d, ['5min'], forzar=True); assert m['marcos']['5min']['estado'] == 'FAILED' and 'fuente_onchain' not in m['marcos']['5min']
    assert E.estado_previo('5min', d) == 'sin_v3' and not os.path.exists(E.CN.ruta_evidencia(dst))      # el dia siguiente sigue pendiente de reextraer


def test_extraccion_ok_escribe_evidencia_solo_mapa_infra_y_el_cron_no(tmp_path, monkeypatch):
    d = '2026-12-04'; cad, EO = _fixture_dia(tmp_path, monkeypatch, d)
    m = E.extrae_dia(d, ['5min'], forzar=True); assert m['marcos']['5min']['estado'] == 'COMPLETE', m
    dst = E.destino('5min', d); assert E.estado_previo('5min', d) == 'ok' and E.CN.evidencia_v1v3(dst)
    assert all('/' not in x for x in m['marcos']['5min']['fuente_onchain'])      # basenames
    assert all('/' not in x for x in m['fuente_onchain']) and any('_v3_' in x for x in m['fuente_onchain'])
    # camino del cron (extraer_onchain_15m directo): NO escribe evidencia -> el dia queda 'sin_v3' y mapa_infra lo reextrae (doble extraccion aceptada)
    (L.INFRA / 'runs' / f'extract_{d}.json').unlink()      # el fichero (con evidencia valida) lo REESCRIBE el cron: extraer() solo borra la evidencia justo antes del rename
    monkeypatch.setattr(EO, 'OUT', tmp_path / 'out'); monkeypatch.setattr(EO, 'PREF', 'm5'); monkeypatch.setattr(EO, 'MARCO', '5min'); monkeypatch.setattr(EO, 'tokens_15m', lambda dd: {'T1'})
    monkeypatch.setattr(EO.CN, 'rutas', lambda dia, **k: [('v2', cad / f'onchain_fills_{d}.csv.gz'), ('v3', cad / f'onchain_fills_v3_{d}.csv.gz')])
    assert E.CN.evidencia_v1v3(dst) and EO.extraer(d, forzar=True) is True and dst.exists() and not os.path.exists(E.CN.ruta_evidencia(dst)) and E.estado_previo('5min', d) == 'sin_v3'
    assert E.extrae_dia(d, ['5min'])['marcos']['5min']['estado'] == 'COMPLETE' and E.estado_previo('5min', d) == 'ok'      # mapa_infra reextrae y ahora si hay evidencia
    (L.INFRA / 'runs' / f'extract_{d}.json').unlink()


def test_failed_antes_del_rename_conserva_fichero_y_evidencia(tmp_path, monkeypatch):
    d = '2026-12-04'; cad, EO = _fixture_dia(tmp_path, monkeypatch, d)
    E.extrae_dia(d, ['5min'], forzar=True); dst = E.destino('5min', d); assert E.estado_previo('5min', d) == 'ok'; antes = dst.read_bytes()
    _gz(cad / f'onchain_fills_v3_{d}.csv.gz', 'tipo,token_id,y\nF,T1,0\n')      # la V3 trae otra cabecera -> RuntimeError ANTES del rename -> FAILED
    m = E.extrae_dia(d, ['5min'], forzar=True); assert m['marcos']['5min']['estado'] == 'FAILED'
    assert dst.read_bytes() == antes and E.CN.evidencia_v1v3(dst) and E.estado_previo('5min', d) == 'ok'      # dst y evidencia siguen siendo validos
    (L.INFRA / 'runs' / f'extract_{d}.json').unlink()


def test_partial_se_reintenta_sin_mas_y_no_deja_evidencia(tmp_path, monkeypatch):
    d = '2026-12-04'; cad, EO = _fixture_dia(tmp_path, monkeypatch, d); monkeypatch.setattr(E, 'ESPERADO', {'5min': 99})      # 1 token < 99 esperados -> PARTIAL
    m = E.extrae_dia(d, ['5min'], forzar=True); r = m['marcos']['5min']; dst = E.destino('5min', d)
    assert r['estado'] == 'PARTIAL' and 'huella_fuentes' not in r and 'fuente_onchain' not in r and not os.path.exists(E.CN.ruta_evidencia(dst))
    assert E.estado_previo('5min', d) == 'sin_v3' and not hasattr(E, 'parcial_sin_cambios')
    m2 = E.extrae_dia(d, ['5min']); assert m2['marcos']['5min']['estado'] == 'PARTIAL' and not m2['marcos']['5min'].get('reintento_omitido') and m2['marcos']['5min']['previo'] == 'sin_v3'      # se reintenta (fuentes iguales)
    monkeypatch.setattr(E, 'ESPERADO', {})      # recuperable: al siguiente intento COMPLETE y con evidencia
    assert E.extrae_dia(d, ['5min'])['marcos']['5min']['estado'] == 'COMPLETE' and E.estado_previo('5min', d) == 'ok'
    (L.INFRA / 'runs' / f'extract_{d}.json').unlink()


def test_retenciones_borran_la_evidencia_junto_a_su_csv(tmp_path, monkeypatch):
    import archivo_volumen as A
    # 1) retencion de extrae_onchain_ext (m60/m240/m24h)
    monkeypatch.setattr(E, 'carpeta', lambda m: tmp_path / 'ex'); (tmp_path / 'ex').mkdir()
    for dia in ('2026-01-01', '2026-12-04'):
        f = tmp_path / 'ex' / f'm60_onchain_{dia}.csv.gz'; _gz(f, 'x\n'); E.CN.escribe_evidencia(f, ['onchain_fills_%s.csv.gz' % dia, 'onchain_fills_v3_%s.csv.gz' % dia], marco='60min')
    _gz(tmp_path / 'ex' / 'm60_onchain_2026-12-03.csv.gz', 'x\n'); open(tmp_path / 'ex' / 'm60_onchain_2026-12-02.fuentes.json', 'w').write('{}')      # sidecar HUERFANO (sin su csv.gz)
    E.retencion('60min')
    assert not (tmp_path / 'ex' / 'm60_onchain_2026-12-02.fuentes.json').exists()
    assert not (tmp_path / 'ex' / 'm60_onchain_2026-01-01.csv.gz').exists() and not (tmp_path / 'ex' / 'm60_onchain_2026-01-01.fuentes.json').exists()
    assert (tmp_path / 'ex' / 'm60_onchain_2026-12-04.csv.gz').exists() and (tmp_path / 'ex' / 'm60_onchain_2026-12-04.fuentes.json').exists()
    # 2) retencion de archivo_volumen (m5_onchain / m15_onchain)
    monkeypatch.setattr(A, 'VOL', tmp_path / 'vol'); monkeypatch.setenv('ARCHIVO_BORRA', '1'); (tmp_path / 'vol' / 'm5_onchain').mkdir(parents=True)
    for dia in ('2026-01-01', '2026-12-04'):
        f = tmp_path / 'vol' / 'm5_onchain' / f'm5_onchain_{dia}.csv.gz'; _gz(f, 'x\n'); E.CN.escribe_evidencia(f, ['a', 'b_v3_'], marco='5min')
    open(tmp_path / 'vol' / 'm5_onchain' / 'm5_onchain_2026-12-02.fuentes.json', 'w').write('{}')      # huerfano
    open(tmp_path / 'vol' / 'm5_onchain' / 'm5_onchain_2026-01-05.fuentes.json', 'w').write('{}')      # huerfano y viejo
    A.retencion('m5_onchain')
    assert not (tmp_path / 'vol' / 'm5_onchain' / 'm5_onchain_2026-12-02.fuentes.json').exists() and not (tmp_path / 'vol' / 'm5_onchain' / 'm5_onchain_2026-01-05.fuentes.json').exists()
    assert not (tmp_path / 'vol' / 'm5_onchain' / 'm5_onchain_2026-01-01.fuentes.json').exists() and (tmp_path / 'vol' / 'm5_onchain' / 'm5_onchain_2026-12-04.fuentes.json').exists()


def test_blocked_conserva_entradas_previas(tmp_path, monkeypatch):
    d = '2026-12-04'; cad, EO = _fixture_dia(tmp_path, monkeypatch, d)
    E.extrae_dia(d, ['5min'], forzar=True)
    for n in cad.iterdir(): n.unlink()                                                      # el crudo desaparece -> BLOCKED
    m = E.extrae_dia(d, ['5min']); assert m['estado'] == 'BLOCKED' and m['marcos']['5min']['estado'] == 'COMPLETE', m
    assert E.manifest_dia(d)['marcos']['5min']['estado'] == 'COMPLETE'
    (L.INFRA / 'runs' / f'extract_{d}.json').unlink()


def test_cabecera_ilegible_es_fuente_ilegible_no_excepcion_suelta(tmp_path, monkeypatch):
    import gzip, extraer_onchain_15m as EO
    raw = gzip.compress(b'tipo,token_id,x\n' + b'F,1,0\n' * 5000)
    src = tmp_path / 'cab.csv.gz'; src.write_bytes(raw[:12])                                # truncado dentro de la cabecera gzip
    monkeypatch.setattr(EO, 'OUT', tmp_path / 'out'); monkeypatch.setattr(EO, 'PREF', 'm5'); monkeypatch.setattr(EO, 'MARCO', '5min'); monkeypatch.setattr(EO, 'tokens_15m', lambda d: {'1'})
    assert EO.extraer('2026-12-04', forzar=True, srcs=[src]) is False and not list((tmp_path / 'out').glob('*'))
    vacio = tmp_path / 'vacio.csv.gz'; _gz(vacio, '')                                       # sin cabecera: tampoco excepcion suelta
    assert EO.extraer('2026-12-04', forzar=True, srcs=[vacio]) is False


def test_tp1_tasa_captura_valueerror(monkeypatch):
    import numpy as np, pandas as pd, tp1 as P
    X = pd.DataFrame(dict(coin=['ETH'], pc=[0.05], coste=[10.0], acc=[200.0], T=[100.0], maker=['0xm'], mid=['M'], lc=['YES'], fin=[1000.0], tx=['t'], li=[0]))
    monkeypatch.setattr(P.FM, 'fee_rate', lambda c, m, d: (_ for _ in ()).throw(ValueError('dia invalido')))
    assert np.isnan(P.clasifica(X, '2026-12-04', '5min').reb.iloc[0])


def test_extrae_dia_toma_el_flock_del_cron_durante_todo_el_marco(tmp_path, monkeypatch):
    import fcntl
    d = '2026-12-04'; cad, EO = _fixture_dia(tmp_path, monkeypatch, d); orig = EO.extraer; vistos = []
    def espia(*a, **k):
        f = open(tmp_path / 'extraer_onchain_5m.lock', 'a')
        try: fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB); vistos.append('LIBRE')
        except OSError: vistos.append('TOMADO')
        finally: f.close()
        return orig(*a, **k)
    monkeypatch.setattr(EO, 'extraer', espia)
    assert E.extrae_dia(d, ['5min'], forzar=True)['marcos']['5min']['estado'] == 'COMPLETE' and vistos == ['TOMADO']
    f = open(tmp_path / 'extraer_onchain_5m.lock', 'a'); fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB); f.close()      # y se suelta al acabar
    (L.INFRA / 'runs' / f'extract_{d}.json').unlink()


def test_extrae_dia_con_el_cron_ocupado_falla_sin_tocar_fichero_ni_evidencia(tmp_path, monkeypatch):
    import fcntl
    d = '2026-12-04'; cad, EO = _fixture_dia(tmp_path, monkeypatch, d)
    monkeypatch.setattr(E, 'ESPERA_LOCK_S', 0.3)
    cron = open(tmp_path / 'extraer_onchain_5m.lock', 'a'); fcntl.flock(cron, fcntl.LOCK_EX | fcntl.LOCK_NB)
    try: m = E.extrae_dia(d, ['5min'], forzar=True)
    finally: cron.close()
    r = m['marcos']['5min']; assert r['estado'] == 'FAILED' and 'flock' in r['motivo'] and m['estado'] == 'FAILED'
    assert not E.destino('5min', d).exists() and not os.path.exists(E.CN.ruta_evidencia(E.destino('5min', d)))
    (L.INFRA / 'runs' / f'extract_{d}.json').unlink()


def test_fichero_cambiado_entre_validar_y_evidencia_no_escribe_evidencia(tmp_path, monkeypatch):
    d = '2026-12-04'; cad, EO = _fixture_dia(tmp_path, monkeypatch, d); real = E.CN.escribe_evidencia
    def reescrito(dst, *a, **k):
        with open(dst, 'ab') as f: f.write(b'otro proceso')      # otro proceso reescribe el fichero tras validarlo
        return real(dst, *a, **k)
    monkeypatch.setattr(E.CN, 'escribe_evidencia', reescrito)
    m = E.extrae_dia(d, ['5min'], forzar=True); r = m['marcos']['5min']
    assert r['estado'] == 'FAILED' and 'no coincide' in r['motivo'] and 'fuente_onchain' not in r and not E.CN.evidencia_v1v3(E.destino('5min', d)) and m['estado'] == 'FAILED'
    assert E.estado_previo('5min', d) == 'sin_v3'
    (L.INFRA / 'runs' / f'extract_{d}.json').unlink()
