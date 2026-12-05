"""Tests de ab_camino_envio.py y del registro de caminos validados (5-Dic, ronda 12). python3 -m pytest -q test_ab_camino_envio_5dic.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import latencias_vigentes as LV
import ab_camino_envio as AB
from test_latencias_recalculo_29nov import _run

HOY = '2026-11-29T12:00:00Z'; SHA_NUEVO = 'd' * 64


def _mk(tmp, nombre, sha, delta):
    """Run sintetico (10 anclas lo por moneda/tipo con latencia 30..39 + delta; 12 posts por moneda con D_post 20 + delta) con su sha_camino_envio."""
    j, pq = _run(tmp, nombre); rd = os.path.join(pq, nombre); m = json.load(open(os.path.join(rd, 'run_manifest.json'))); m['sha_camino_envio'] = sha; json.dump(m, open(os.path.join(rd, 'run_manifest.json'), 'w'))
    a = json.load(open(j))
    for f in a['runs'][0]['anclas']: f['lat_ex_ms'] += delta; f['lat_rx_ms'] += delta
    json.dump(a, open(j, 'w')); L = []
    for c in ('BTC', 'ETH', 'SOL', 'XRP'):
        for i in range(12):
            o = f'{nombre}{c}{i}'; t = 1_000_000_000 * (i + 1); L += [dict(k='intencion', oid_local=o, coin=c, t_decision_ns=t), dict(k='post', oid_local=o, t_send_ns=t + int((20 + delta + i * 0.1) * 1e6), t_ack_ns=t + int((90 + delta) * 1e6), clase='ok')]
    open(os.path.join(rd, 'ledger.jsonl'), 'w').write('\n'.join(json.dumps(x) for x in L) + '\n'); return rd


def _registro(tmp):
    p = tmp / 'reg.json'; p.write_text(json.dumps(dict(version=1, entradas=[dict(sha_camino_envio=LV.CAMINO_ENVIO_REF_V24, aprobado_por='test', validado_utc='x', informe_ab=None, dp50_ms={})]))); return str(p)


def _corre(tmp_path, delta, registrar=False, aprobado='Javi', hook_nuevo=None, hook_ref=None, hoy=HOY):
    tmp_path.mkdir(exist_ok=True); (tmp_path / 'n').mkdir(exist_ok=True); reg = _registro(tmp_path); ref = _mk(tmp_path, 'ref1', LV.CAMINO_ENVIO_REF_V24, 0.0); nuevo = _mk(tmp_path / 'n', 'nuevo', SHA_NUEVO, delta)
    for nm in ('nuevo',):                                                                     # el ancla del run nuevo vive en tmp/n; se copia al ancla_dir comun
        os.replace(tmp_path / 'n' / f'ancla_{nm}.json', tmp_path / f'ancla_{nm}.json')
    if hook_nuevo: hook_nuevo(nuevo)
    if hook_ref: hook_ref(ref)
    args = ['--run-nuevo', nuevo, '--runs-ref', ref, '--ancla-dir', str(tmp_path), '--informe', str(tmp_path / 'inf.json'), '--registro', reg, '--hoy', hoy]
    if registrar: args += ['--registrar', '--aprobado-por', aprobado]
    rc = AB.main(args); return rc, json.load(open(tmp_path / 'inf.json')), json.load(open(reg))


def test_ab_pasa_si_dp50_dentro_de_10ms_y_no_registra_sin_pedirlo(tmp_path):
    rc, inf, reg = _corre(tmp_path, 4.0)
    assert inf['veredicto'] == 'PASA' and rc == 0 and len(reg['entradas']) == 1 and inf['sha_camino_envio_nuevo'] == SHA_NUEVO                         # sin --registrar: nunca escribe en el registro
    t = inf['tabla']['L_alta']['ETH']; assert abs(t['dp50_ms'] - 4.0) < 1e-6 and t['n_nuevo'] == 10 and t['n_ref'] == 10 and len(t['ic90']) == 2 and inf['tabla']['D_post']['SOL']['dp50_ms'] is not None


def test_ab_registra_solo_con_pasa_y_aprobado_por(tmp_path):
    rc, inf, reg = _corre(tmp_path / 'a', 4.0, registrar=True, aprobado='   ')                       # aprobado_por vacio => no registra
    assert inf['veredicto'] == 'PASA' and rc == 2 and len(reg['entradas']) == 1
    rc, inf, reg = _corre(tmp_path / 'b', 4.0, registrar=True, aprobado='Javi')
    assert rc == 0 and [e['sha_camino_envio'] for e in reg['entradas']] == [LV.CAMINO_ENVIO_REF_V24, SHA_NUEVO] and reg['entradas'][1]['aprobado_por'] == 'Javi' and reg['entradas'][1]['dp50_ms']['L_alta']['ETH'] is not None
    assert SHA_NUEVO in {e['sha_camino_envio'] for e in LV.carga_caminos_validados(str(tmp_path / 'b' / 'reg.json'))}                                    # y ahora evalua_guardas lo acepta como central


def test_ab_que_falla_no_registra(tmp_path):
    rc, inf, reg = _corre(tmp_path, 25.0, registrar=True, aprobado='Javi')                           # +25 ms > 10 ms
    assert inf['veredicto'] == 'FALLA' and rc == 2 and len(reg['entradas']) == 1


def test_ab_sin_datos_suficientes_no_concluye_y_nunca_pasa():
    n = {m: {c: [1.0] * 3 for c in AB.MONEDAS} for m in AB.METRICAS}; r = {m: {c: [1.0] * 3 for c in AB.MONEDAS} for m in AB.METRICAS}
    tabla, v = AB.compara(n, [r]); assert v == 'NO_CONCLUYE' and tabla['L_alta']['ETH']['dp50_ms'] is None
    n = {m: {c: [50.0] * 12 if c == 'BTC' else [1.0] * 12 for c in AB.MONEDAS} for m in AB.METRICAS}; r = {m: {c: [1.0] * 12 for c in AB.MONEDAS} for m in AB.METRICAS}
    tabla, v = AB.compara(n, [r]); assert v == 'PASA' and tabla['L_cancel']['BTC']['informativo'] and tabla['L_cancel']['BTC']['dp50_ms'] == 49.0              # BTC solo informativo


def test_referencia_con_camino_no_validado_no_pasa(tmp_path):
    (tmp_path / 'n').mkdir(); reg = _registro(tmp_path); ref = _mk(tmp_path, 'ref1', 'e' * 64, 0.0); nuevo = _mk(tmp_path / 'n', 'nuevo', SHA_NUEVO, 1.0); os.replace(tmp_path / 'n' / 'ancla_nuevo.json', tmp_path / 'ancla_nuevo.json')
    rc = AB.main(['--run-nuevo', nuevo, '--runs-ref', ref, '--ancla-dir', str(tmp_path), '--informe', str(tmp_path / 'i.json'), '--registro', reg, '--hoy', HOY, '--registrar', '--aprobado-por', 'X'])
    inf = json.load(open(tmp_path / 'i.json')); assert rc == 2 and inf['veredicto'] == 'NO_CONCLUYE' and any('NO validado' in m for m in inf['motivos_no_concluye']) and len(json.load(open(reg))['entradas']) == 1


def test_sha_registrado_es_central_y_no_registrado_requiere_ab(tmp_path):
    j, pq = _run(tmp_path, 'r1'); rd = os.path.join(pq, 'r1'); m = json.load(open(os.path.join(rd, 'run_manifest.json'))); m['sha_camino_envio'] = SHA_NUEVO; json.dump(m, open(os.path.join(rd, 'run_manifest.json'), 'w'))
    hoy = LV.dt.datetime(2026, 11, 29, 12, tzinfo=LV.dt.timezone.utc)
    d = LV.construye([j], paquete_dir=pq, hoy=hoy, seco='/no/existe', validados=[LV.CAMINO_ENVIO_REF_V24, SHA_NUEVO]); assert d['L_cancel_central']['ETH']['usable_central'] and d['runs'][0]['estado'] == 'COMPLETE'
    d = LV.construye([j], paquete_dir=pq, hoy=hoy, seco='/no/existe', validados=[LV.CAMINO_ENVIO_REF_V24]); assert d['runs'][0]['estado'] == 'RECHAZADO_POR_GUARDA' and any(x.startswith('requiere_ab') for x in d['runs'][0]['motivos'])
    d = LV.construye([j], paquete_dir=pq, hoy=hoy, seco='/no/existe', validados=[LV.CAMINO_ENVIO_REF_V24], permite_previo=True); x = d['L_cancel_central']['ETH']; assert x['provisional'] and not x['usable_central'] and 'requiere_ab' in x['calidad']      # motivo real en la calidad


def test_meta_run_firmador_roto_por_ledger_y_falla_cerrado(tmp_path):
    j, pq = _run(tmp_path, 'r1'); rd = os.path.join(pq, 'r1')
    assert LV.meta_run(rd)['firmador_roto_en_fase_b'] is False                                                                                           # sin informe, ledger legible y sin alerta
    open(os.path.join(rd, 'ledger.jsonl'), 'w').write(json.dumps(dict(k='alerta_firmador_fase_b', clave='run')) + '\n'); assert LV.meta_run(rd)['firmador_roto_en_fase_b'] is True
    os.remove(os.path.join(rd, 'ledger.jsonl')); assert LV.meta_run(rd)['firmador_roto_en_fase_b'] is True                                                # ni informe ni ledger => falla cerrado
    open(os.path.join(rd, 'informe_final.json'), 'w').write('{rota'); assert LV.meta_run(rd)['firmador_roto_en_fase_b'] is True                         # informe corrupto y sin ledger => cerrado


def test_anclas_de_runs_provisionales_van_a_pool_aparte(tmp_path):
    j, pq = _run(tmp_path, 'rOK'); tmp2 = tmp_path / 'b'; tmp2.mkdir(); j2, pq2 = _run(tmp2, 'rPrev', version='paquete_l_v23')
    os.replace(os.path.join(pq2, 'rPrev'), os.path.join(pq, 'rPrev'))
    hoy = LV.dt.datetime(2026, 11, 29, 12, tzinfo=LV.dt.timezone.utc)
    d = LV.construye([j, j2], paquete_dir=pq, hoy=hoy, seco='/no/existe', validados=[LV.CAMINO_ENVIO_REF_V24], permite_previo=True)
    x = d['por_moneda']['ETH']['cancel']; assert x['n_ancladas'] == 10 and x['usable_central'] and not x['provisional']                                     # solo las del run validado (no 20)


# ---------------------------------------------------------------- ronda 13
def _informe(rd, **kw): open(os.path.join(rd, 'informe_final.json'), 'w').write(json.dumps(dict(status='COMPLETE', motivo='ok', **kw)))


def _manifest(rd, **kw):
    f = os.path.join(rd, 'run_manifest.json'); m = json.load(open(f)); m.update(kw); json.dump(m, open(f, 'w'))


def test_r13_1_avisos_del_run_nuevo_distintos_de_requiere_ab_no_concluyen(tmp_path):
    rc, inf, _ = _corre(tmp_path / 'a', 4.0, hook_nuevo=lambda rd: _informe(rd, firmador_roto_en_fase_b=True))
    assert inf['veredicto'] == 'NO_CONCLUYE' and rc == 2 and any('firmador_roto_en_fase_b' in m for m in inf['motivos_no_concluye'])
    rc, inf, _ = _corre(tmp_path / 'b', 4.0, hook_nuevo=lambda rd: _manifest(rd, status_final='PARTIAL'))
    assert inf['veredicto'] == 'NO_CONCLUYE' and any('run_parcial' in m for m in inf['motivos_no_concluye'])
    rc, inf, _ = _corre(tmp_path / 'c', 4.0); assert inf['veredicto'] == 'PASA'                                                          # control: sin avisos


def test_r13_2_referencias_pasan_por_las_guardas(tmp_path):
    rc, inf, _ = _corre(tmp_path / 'a', 4.0, hook_ref=lambda rd: _informe(rd, firmador_roto_en_fase_b=True))
    assert inf['veredicto'] == 'NO_CONCLUYE' and any(m.startswith('aviso_ref:') and 'firmador_roto_en_fase_b' in m for m in inf['motivos_no_concluye'])
    rc, inf, _ = _corre(tmp_path / 'b', 4.0, hook_ref=lambda rd: _manifest(rd, chrony={}, reloj={'chrony': {'system_time_s': 0.05}}))        # chrony fuera => guarda bloqueante de la referencia
    assert inf['veredicto'] == 'NO_CONCLUYE' and any(m.startswith('guarda_ref:') for m in inf['motivos_no_concluye'])


def test_r13_3_pasa_exige_todo_el_ic90_dentro_de_10ms():
    n = {m: {c: [-30.0] * 6 + [30.0] * 6 for c in AB.MONEDAS} for m in AB.METRICAS}; r = {m: {c: [0.0] * 12 for c in AB.MONEDAS} for m in AB.METRICAS}
    tabla, v = AB.compara(n, [r]); t = tabla['L_alta']['ETH']
    assert abs(t['dp50_ms']) <= 10 and (t['ic90'][0] < -10 or t['ic90'][1] > 10) and v == 'NO_CONCLUYE'                                  # |dp50| pequeno pero IC90 cruza +-10: no pasa
    n = {m: {c: [1.0 + 0.1 * i for i in range(12)] for c in AB.MONEDAS} for m in AB.METRICAS}; tabla, v = AB.compara(n, [r]); assert v == 'PASA' and tabla['D_post']['XRP']['ic90'][1] <= 10


def test_r13_6_muestras_de_run_salta_no_complete_y_btc_sin_firma(tmp_path):
    rd = _mk(tmp_path, 'r6', LV.CAMINO_ENVIO_REF_V24, 0.0); j = tmp_path / 'ancla_r6.json'; a = json.load(open(j))
    extra = json.loads(json.dumps(a['runs'][0])); extra['estado'] = 'PARTIAL'; extra['anclas'] = [dict(f, lat_ex_ms=999.0) for f in extra['anclas']]; a['runs'].append(extra)
    a['runs'][0]['cobertura']['firma_tamano'] = False; json.dump(a, open(j, 'w'))
    m = AB.muestras_de_run(rd, str(tmp_path))
    assert m['L_alta']['BTC'] == [] and m['L_cancel']['BTC'] == [] and len(m['L_alta']['ETH']) == 10 and max(m['L_alta']['ETH']) < 100          # sin la entrada PARTIAL (999) ni anclas BTC sin firma
    a['runs'][0]['cobertura']['firma_tamano'] = True; json.dump(a, open(j, 'w')); assert len(AB.muestras_de_run(rd, str(tmp_path))['L_alta']['BTC']) == 10


def test_r13_7_hoy_sin_zona_se_toma_utc(tmp_path):
    rc, inf, _ = _corre(tmp_path, 4.0, hoy='2026-11-29T12:00:00')                                                                          # naive: antes TypeError al restar
    assert inf['veredicto'] == 'PASA' and rc == 0 and inf['generado_utc'] == '2026-11-29T12:00:00Z'


def test_r13_8_registro_ilegible_o_ausente_rc_no_cero_sin_escribir_y_flock(tmp_path, monkeypatch):
    import threading, time
    monkeypatch.setattr(LV, 'carga_caminos_validados', lambda path=None: [dict(sha_camino_envio=LV.CAMINO_ENVIO_REF_V24, aprobado_por='t')])   # la validacion previa pasa; el fichero se estropea ANTES de escribir
    def estropea(rd): pass
    for nombre, accion in (('ilegible', lambda reg: open(reg, 'w').write('{no es json')), ('ausente', lambda reg: os.remove(reg))):
        d = tmp_path / nombre; d.mkdir(); (d / 'n').mkdir(); reg = _registro(d); ref = _mk(d, 'ref1', LV.CAMINO_ENVIO_REF_V24, 0.0); nuevo = _mk(d / 'n', 'nuevo', SHA_NUEVO, 4.0); os.replace(d / 'n' / 'ancla_nuevo.json', d / 'ancla_nuevo.json')
        accion(reg); antes = open(reg).read() if os.path.exists(reg) else None
        rc = AB.main(['--run-nuevo', nuevo, '--runs-ref', ref, '--ancla-dir', str(d), '--informe', str(d / 'i.json'), '--registro', reg, '--hoy', HOY, '--registrar', '--aprobado-por', 'Javi'])
        assert rc != 0 and json.load(open(d / 'i.json'))['veredicto'] == 'PASA'
        assert (open(reg).read() if os.path.exists(reg) else None) == antes and not os.path.exists(reg + '.tmp')                         # nada escrito, no se recrea vacio
    d = tmp_path / 'flock'; d.mkdir(); (d / 'n').mkdir(); reg = _registro(d); ref = _mk(d, 'ref1', LV.CAMINO_ENVIO_REF_V24, 0.0); nuevo = _mk(d / 'n', 'nuevo', SHA_NUEVO, 4.0); os.replace(d / 'n' / 'ancla_nuevo.json', d / 'ancla_nuevo.json')
    import fcntl; lk = open(reg + '.lock', 'a'); fcntl.flock(lk, fcntl.LOCK_EX); res = {}
    args = ['--run-nuevo', nuevo, '--runs-ref', ref, '--ancla-dir', str(d), '--informe', str(d / 'i.json'), '--registro', reg, '--hoy', HOY, '--registrar', '--aprobado-por', 'Javi']
    th = threading.Thread(target=lambda: res.setdefault('rc', AB.main(args))); th.start()
    t0 = time.time()
    while not os.path.exists(d / 'i.json') and time.time() - t0 < 30: time.sleep(0.05)
    time.sleep(0.5); assert th.is_alive() and len(json.load(open(reg))['entradas']) == 1                                                   # bloqueado por el flock: aun no escribio
    fcntl.flock(lk, fcntl.LOCK_UN); th.join(30); assert res.get('rc') == 0 and len(json.load(open(reg))['entradas']) == 2


def test_r13_5_firmador_roto_es_informe_O_ledger_siempre_y_falla_cerrado(tmp_path):
    import subprocess
    j, pq = _run(tmp_path, 'r1'); rd = os.path.join(pq, 'r1'); led = os.path.join(rd, 'ledger.jsonl'); alerta = json.dumps(dict(k='alerta_firmador_fase_b', clave='run')) + '\n'
    _informe(rd, firmador_roto_en_fase_b=False); assert LV.meta_run(rd)['firmador_roto_en_fase_b'] is False                                  # informe NO + ledger limpio
    open(led, 'w').write(alerta); assert LV.meta_run(rd)['firmador_roto_en_fase_b'] is True                                                # informe NO pero ledger con alerta => roto
    open(led, 'w').write(''); _informe(rd, firmador_roto_en_fase_b=True); assert LV.meta_run(rd)['firmador_roto_en_fase_b'] is True       # informe SI, ledger limpio => roto
    _informe(rd, firmador_roto_en_fase_b=False); os.remove(led); assert LV.meta_run(rd)['firmador_roto_en_fase_b'] is True                  # informe NO y ledger ilegible => falla cerrado
    # misma regla en la puerta (bash): p1b_ultimo_run_firmador_roto
    sh = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'l2_carrera_10nov', 'paquete_l', 'p1b_v26', 'p1b_verifica_listo.sh')
    def gate(informe, ledger):
        L = tmp_path / f'L{informe}{ledger}'; d = L / 'p1b_real_B_20261205T100000Z'; d.mkdir(parents=True)
        if informe is not None: (d / 'informe_final.json').write_text(json.dumps(dict(firmador_roto_en_fase_b=informe)))
        if ledger is not None: (d / 'ledger.jsonl').write_text(alerta if ledger else '{"k":"post"}\n')
        r = subprocess.run(['bash', '-c', f'L={L}; source {sh}; p1b_ultimo_run_firmador_roto; echo "rc=$?"; echo "MOT=$VERIFICA_MOTIVO"'], capture_output=True, text=True, timeout=30); return r.stdout
    assert 'rc=0' in gate(False, False)                                                                                                     # informe NO + ledger limpio: pasa
    assert 'rc=1' in gate(False, True)                                                                                                      # informe NO + alerta en ledger: bloquea
    assert 'rc=1' in gate(True, False)                                                                                                      # informe SI + ledger limpio: bloquea
    assert 'rc=1' in gate(False, None)                                                                                                      # informe NO + ledger ausente: falla cerrado
    assert 'rc=1' in gate(None, True) and 'rc=0' in gate(None, False)                                                                       # sin informe: decide el ledger
