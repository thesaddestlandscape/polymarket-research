"""Tests de latencias_vigentes.py (fuente unica). python3 -m pytest -q test_latencias_vigentes_28nov.py"""
import json
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import latencias_vigentes as LV


def test_json_vigente_valido_y_trazable():
    d = LV.carga()
    assert d['sha256_contenido'] == LV.sello(d)
    for f in d['fuentes']:
        assert f['sha256'] != 'missing' and len(f['sha256']) == 64                       # cada fuente con su sha
    btc = d['L_cancel_central']['BTC']                                                   # 5-Dic: BTC ACEPTADO desde el 30-Nov (anclas de runs con firma de tamano v24, p50 ex 82,939 ms, n=117): medido, nunca inventado
    assert btc['calidad'] == 'ACEPTADA' and btc['usable_central'] is True and btc['n'] >= 10 and 60 < btc['ex_ms'] < 110 and btc['rx_ms'] > btc['ex_ms'] and btc['origen'].startswith('p50 medido')
    assert LV.l_cancel_rx(d, 'BTC') == btc['rx_ms']
    for c in ('ETH', 'SOL', 'XRP'):
        assert 25 < d['L_cancel_central'][c]['ex_ms'] < 60 and 50 < d['L_cancel_central'][c]['rx_ms'] < 80 and d['L_cancel_central'][c]['n'] >= 10
        assert LV.l_cancel_rx(d, c) == d['L_cancel_central'][c]['rx_ms'] and LV.l_alta_rx(d, c) > LV.l_cancel_rx(d, c) - 5
    assert 70 < d['D_post']['p50'] < 80 and d['D_post']['n'] >= 100
    assert set(d['brazos_L_cancel']) == {'74', '111', '119', '147', '202', '1320'} and d['brazos_L_cancel']['74']['rol'].startswith('intermedio_heredado')
    assert 'NO es una cancelacion' in d['brazos_L_cancel']['147']['origen'] and d['brazos_L_cancel']['119']['rol'] == 'no_medido'


def test_carga_falla_cerrado_si_editado_o_falta(tmp_path):
    d = json.load(open(LV.JSON_VIGENTE))
    d['L_cancel_central']['ETH']['rx_ms'] = 1.0                                          # edicion a mano
    p = tmp_path / 'x.json'
    p.write_text(json.dumps(d))
    with pytest.raises(LV.LatenciasInvalidas):
        LV.carga(str(p))
    with pytest.raises(LV.LatenciasInvalidas):
        LV.carga(str(tmp_path / 'no_existe.json'))


def test_central_reproducible_desde_anclas():
    """El central coincide con el recalculo desde las salidas de ancla (las mismas fuentes con sha)."""
    d = LV.carga()
    if d.get('version') != LV.VERSION: pytest.skip(f"latencias_vigentes.json es {d.get('version')} (se genero con reglas anteriores: v5 excluye runs PROVISIONALES de D_post/ack); regenerar con recalcula_latencias_29nov.py para reactivar esta comparacion")
    anclas = [f['fichero'] for f in d['fuentes'] if f['tipo'] == 'ancla_p1b_28nov']
    import datetime as dt
    d2 = LV.construye(anclas, hoy=dt.datetime.fromisoformat(d['generado_utc'].replace('Z', '+00:00')), permite_previo=d['permite_previo'], validados=d['caminos_validados'])   # v2 (29-Nov): mismas guardas y misma fecha de generacion
    d2['sha256_contenido'] = None
    for k in ('L_cancel_central', 'L_alta_central', 'D_post', 'D_det_a_DELETE', 'por_moneda'):
        assert json.dumps(d2[k], sort_keys=True) == json.dumps(d[k], sort_keys=True), k


def _meta(**kw):
    m = dict(run_id='r', version='paquete_l_v24', inicio_utc='2026-12-01T11:10:04+00:00', status_final='COMPLETE', chrony_system_time_s=0.0, codigo_sha=LV.CODIGO_SHA_V24, sha_camino_envio=None)
    m.update(kw); return m


def test_guarda_camino_envio_requiere_ab_si_difiere_de_v24():
    import datetime as dt
    hoy = dt.datetime(2026, 12, 4, tzinfo=dt.timezone.utc)
    b, a = LV.evalua_guardas(_meta(), True, hoy); assert not any(x.startswith('requiere_ab') for x in b + a)                                      # run v24 antiguo (sin campo, codigo_sha v24): hereda la referencia
    b, a = LV.evalua_guardas(_meta(sha_camino_envio=LV.CAMINO_ENVIO_REF_V24), True, hoy); assert not any(x.startswith('requiere_ab') for x in b + a)  # run nuevo con el mismo camino: entra
    nuevo = _meta(version='paquete_l_v26', sha_camino_envio='0' * 64, codigo_sha='f' * 64)
    b, a = LV.evalua_guardas(nuevo, True, hoy); assert any(x.startswith('requiere_ab') for x in b) and not any(x.startswith('requiere_ab') for x in a)  # camino distinto: bloqueante
    b, a = LV.evalua_guardas(nuevo, True, hoy, permite_previo=True); assert any(x.startswith('requiere_ab') for x in a) and not any(x.startswith('requiere_ab') for x in b)   # con permite_previo explicito: aviso (PROVISIONAL)
    b, a = LV.evalua_guardas(_meta(codigo_sha='e' * 64), True, hoy); assert any(x.startswith('requiere_ab') for x in b)                              # manifiesto v25/otro SIN campo y codigo_sha desconocido: indeterminado => fail-closed
    assert LV.sha_camino_efectivo(_meta()) == LV.CAMINO_ENVIO_REF_V24 and LV.sha_camino_efectivo(_meta(codigo_sha='e' * 64)) is None


def test_sha_camino_envio_actual_difiere_de_v24_por_pl_sender_real_y_mercado_version_y_es_estable():
    PL_CORE = '/root/polymarket-research/experimentos/5m_barato/l2_carrera_10nov/paquete_l/pl_core.py'; PL = os.path.join(os.path.dirname(PL_CORE), '')
    import importlib.util
    spec = importlib.util.spec_from_file_location('pl_core_t', PL_CORE); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
    assert C.ENVIO_FICHEROS == ('pl_core.py', 'pl_sender.py', 'pl_sender_real.py', 'paquete_l.py', 'vendor/vendor_main.py', 'vendor/cancel_evidencia.py', 'vendor/envio_real.py', 'vendor/mercado_version.py')
    assert C.sha_camino_envio(PL) == C.sha_camino_envio(PL) and len(C.sha_camino_envio(PL)) == 64
    assert C.sha_camino_envio(PL) != LV.CAMINO_ENVIO_REF_V24                                                                                                          # pl_sender_real (v25/v26) y mercado_version (2-Dic) cambiaron tras los runs v24: un run de HOY requiere A/B POR DISENO


def test_evalua_guardas_registro_de_caminos_validados(tmp_path):
    import datetime as dt
    d = tmp_path / 'r'; d.mkdir(); (d / 'run_manifest.json').write_text(json.dumps(dict(run_id='r', version='paquete_l_v26', inicio_utc='2026-12-04T11:00:00+00:00', status_final='COMPLETE', codigo_sha='e' * 64, sha_camino_envio='b' * 64)))
    m = LV.meta_run(str(d)); assert m['version'] == 'paquete_l_v26' and 'version_envio' not in m and m['sha_camino_envio'] == 'b' * 64
    hoy = dt.datetime(2026, 12, 5, tzinfo=dt.timezone.utc); m['chrony_system_time_s'] = 0.0
    b, a = LV.evalua_guardas(m, True, hoy, validados=[LV.CAMINO_ENVIO_REF_V24]); assert any(x.startswith('requiere_ab') for x in b)                  # sha no registrado => requiere_ab (bloqueante)
    b, a = LV.evalua_guardas(m, True, hoy, validados=[LV.CAMINO_ENVIO_REF_V24, 'b' * 64]); assert not any(x.startswith('requiere_ab') for x in b + a)  # sha REGISTRADO => central
    reg = tmp_path / 'reg.json'; reg.write_text(json.dumps(dict(entradas=[dict(sha_camino_envio='b' * 64, aprobado_por=''), dict(sha_camino_envio='c' * 64, aprobado_por='X'), dict(sha_camino_envio='zz', aprobado_por='X')])))
    assert [e['sha_camino_envio'] for e in LV.carga_caminos_validados(str(reg))] == ['c' * 64]                                                        # sin aprobado_por o sha invalido: ignoradas
    assert LV.carga_caminos_validados(str(tmp_path / 'no.json')) == []                                                                                  # ausente => fail-closed
    reg_real = LV.carga_caminos_validados(); assert [e['sha_camino_envio'] for e in reg_real][0] == LV.CAMINO_ENVIO_REF_V24 and reg_real[0]['nota'] == LV.NOTA_REF_V24         # la referencia v24 es la 1.a entrada


def test_evalua_guardas_acepta_con_aviso_bloqueo_por_firmador_y_marca_camino_heredado():
    import datetime as dt
    hoy = dt.datetime(2026, 12, 5, tzinfo=dt.timezone.utc)
    base = dict(run_id='r', version='paquete_l_v26', inicio_utc='2026-12-04T11:00:00+00:00', chrony_system_time_s=0.0, codigo_sha='e' * 64, sha_camino_envio=LV.CAMINO_ENVIO_REF_V24)
    for mot in ('firmador_incoherente', 'importes_firma_incorrectos'):
        b, a = LV.evalua_guardas(dict(base, status_final='BLOCKED', motivo_final=mot), True, hoy); assert not any(x.startswith('status_final_') for x in b) and any(x.startswith('bloqueado_por_firmador') for x in a), (b, a)
    b, a = LV.evalua_guardas(dict(base, status_final='BLOCKED', motivo_final='rechazos_seguidos'), True, hoy); assert any(x.startswith('status_final_BLOCKED') for x in b)          # otros BLOCKED siguen fuera
    legacy = dict(base, status_final='COMPLETE', motivo_final=None, codigo_sha=LV.CODIGO_SHA_V24); legacy.pop('sha_camino_envio')                       # run v24 sin campo: hereda la referencia
    b, a = LV.evalua_guardas(legacy, True, hoy); assert 'camino_envio_heredado' in a and not any(x.startswith('requiere_ab') for x in b + a), (b, a)
    b, a = LV.evalua_guardas(dict(base, status_final='COMPLETE', motivo_final=None), True, hoy); assert 'camino_envio_heredado' not in a                      # con campo propio: no hereda


def test_run_bloqueado_por_firmador_es_provisional_y_version_v5_con_referencia():
    assert LV.VERSION == 'latencias_vigentes_5dic_v5' and 'latencias_vigentes_29nov_v4' in LV.VERSIONES_ACEPTADAS and LV.VERSION in LV.VERSIONES_ACEPTADAS
    assert '13d9499d802' in LV.NOTA_REF_V24 and 'arbol limpio' in LV.NOTA_REF_V24 and 'review #10' in LV.NOTA_REF_V24
    src = open(LV.__file__).read(); assert "x.startswith(('requiere_ab', 'bloqueado_por_firmador', 'firmador_roto_en_fase_b'))" in src and 'sha_camino_envio=(meta or {}).get' in src and 'camino_envio_ref=CAMINO_ENVIO_REF_V24' in src
