"""test_f7_ciega.py (engineer 3-Dic) -- confirmacion ciega ENMIENDA2: runner/orq derivados, run_f7_dia_ciega.sh (stubs), guardas, cola (BASE == celda de F7 == BASE del ejecutor), pares, k sin signo. 0 sims, 0 red, 0 ordenes.
Uso: ulimit -v 2500000; python3 -m pytest -q test_f7_ciega.py"""
import sys, os, json, stat, subprocess, hashlib, datetime, shutil
import numpy as np, pandas as pd, pytest
from pathlib import Path
AQUI = Path(__file__).resolve().parent
BKE = '/root/polymarket-research-dev-bk-f4/experimentos/5m_barato/b_k_ejecutor'
for p in (str(AQUI), BKE, '/root/polymarket-research-dev-bk-f4'):
    if p not in sys.path: sys.path.insert(0, p)
import f7_runner_v7_ciega as RC, f7_orq_ciega as OC, f7_ciega_guardas as G, f7_ciega_cola as CO, f7_ciega_pares as PA, f7_k_sin_signo as KS
BASE_JSON = BKE + '/b_k_f7_config_BASE.json'
UTC = datetime.timezone.utc
def test_runner_y_orq_derivados():
    s = RC.fuente(); compile(s, 'r', 'exec'); assert "'2026-11-29', '2026-11-30', '2026-12-01'" in s and "dias >= 29-N CIEGOS (prereg): rechazado" not in s
    assert s.count("FREC_PRECINTO") >= 1 and RC.SHA16 == hashlib.sha256((AQUI / 'f7_runner_v7.py').read_bytes()).hexdigest()[:16]
    o = OC.fuente(); compile(o, 'o', 'exec'); assert "DIAS_OK = ('2026-11-29', '2026-11-30', '2026-12-01')" in o and '2026-11-16' not in o.split('DIAS_OK =')[1].split('\n')[0]
def test_derivados_failclosed_si_cambia_origen(monkeypatch, tmp_path):
    f = tmp_path / 'x.py'; f.write_text('a=1'); monkeypatch.setattr(RC, 'ORIG', str(f)); monkeypatch.setattr(OC, 'ORIG', str(f))
    with pytest.raises(SystemExit): RC.fuente()
    with pytest.raises(SystemExit): OC.fuente()
# ---- run_f7_dia_ciega.sh con stubs
def sha_de(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def pon_esperado(z, cart):
    f = z / 'CARTERA_FREEZE_4dic.sha_esperado'
    if f.exists(): f.chmod(0o644)
    f.write_text(sha_de(cart) + '\n'); f.chmod(0o444)
def sella_ciega(z):
    r = subprocess.run([sys.executable, '-I', '-B', str(AQUI / 'f7_ciega_sello.py'), 'sella'], capture_output=True, text=True, env=dict(os.environ, F7_CIEGA_Z=str(z) + '/')); assert r.returncode == 0, r.stdout + r.stderr
@pytest.fixture
def stubs(tmp_path):
    z = tmp_path / 'z'; z.mkdir(); prec = tmp_path / 'prec'; prec.mkdir()
    cp = tmp_path / 'cp.sh'; cp.write_text('#!/bin/bash\nexec "$@"\n'); cp.chmod(0o755)
    rn = tmp_path / 'runner.py'; rn.write_text(
        "import os,sys,json\nd=sys.argv[1]; o=os.environ['FREC_OUT_ROOT']+'stub_inf/'; os.makedirs(o,exist_ok=True)\n"
        "json.dump({k:os.environ.get(k) for k in ('FREC_PRECINTO','K6R_SIN_DESENLACE','FREC_FREEZE_V4_FILE','FREC_OUT_ROOT','F7_CFG_POR_MONEDA','F7_KSEM','F7_CARTERA_SHA')},open(o+'env%d.json'%len([x for x in os.listdir(o) if x.startswith('env')]),'w'))\n"
        "sys.path.insert(0,'"+str(AQUI)+"'); import f7_runner_v7_ciega as RC\n"
        "b={'cartera_sha':os.environ['F7_CARTERA_SHA'],'job_sha256':os.environ['F7_JOB_SHA']}\nif not os.environ.get('STUB_SIN_CODIGO'): b.update(RC.hashes_codigo())\n"
        "json.dump({'ciega':b},open(o+'frec_'+d+'.json','w')); open(o+'f7_modulos_'+d+'.json','w').write('{}')\n")
    fz = tmp_path / 'freeze.json'; fz.write_text(open(BASE_JSON).read()); pon_esperado(z, fz); sella_ciega(z)
    e = dict(os.environ, F7_CP=str(cp), F7_RUNNER=str(rn), F7_F4_ROOT=str(prec / 'f7') + '/', F7_PRECINTO_ROOT=str(prec), F7_LOCK=str(tmp_path / 'l.lock'), F7_HHMM_FAKE='1200', F7_FREEZE_FILE=str(fz),
             F7_CIEGA_Z=str(z) + '/', F7_CP_LOG=str(tmp_path / 'cp.log'), F7_CIEGA_TEST='1')
    e.pop('F7_FREC', None); return e, tmp_path
def corre(e, *a): return subprocess.run(['bash', str(AQUI / 'run_f7_dia_ciega.sh'), *a], capture_output=True, text=True, env=e)
def test_run_rechaza_dias_fuera_y_sin_freeze(stubs):
    e, t = stubs
    assert corre(e, 'C', '2026-11-16', '0').returncode == 4 and corre(e, 'C', '2026-12-02', '0').returncode == 4
    e2 = dict(e); e2.pop('F7_FREEZE_FILE'); assert corre(e2, 'C', '2026-11-30', '0').returncode == 3
def test_run_ciego_precinto_idempotente(stubs):
    e, t = stubs
    r = corre(e, 'CELDA', '2026-11-30', '0', 'F7_KSEM=K6R30'); assert r.returncode == 0, r.stdout + r.stderr
    d = json.load(open(next((t / 'prec').glob('f7/motor/CELDA/stub_inf/env0.json'))))
    assert d['FREC_PRECINTO'] == '1' and d['K6R_SIN_DESENLACE'] == '1' and d['FREC_FREEZE_V4_FILE'] == e['F7_FREEZE_FILE'] and d['FREC_OUT_ROOT'].startswith(str(t / 'prec')) and d['F7_KSEM'] == 'K6R30'
    assert d['F7_CARTERA_SHA'] == sha_de(e['F7_FREEZE_FILE'])
    r2 = corre(e, 'CELDA', '2026-11-30', '0', 'F7_KSEM=K6R30'); assert r2.returncode == 0 and 'ya hecho' in r2.stdout
# (2) cartera: re-verificacion antes de CADA job + sha en la clave de HECHO
def test_run_cartera_manipulada_rc3_incluso_si_ya_hecho(stubs):
    e, t = stubs; assert corre(e, 'CELDA', '2026-11-30', '0').returncode == 0
    Path(e['F7_FREEZE_FILE']).write_text(Path(e['F7_FREEZE_FILE']).read_text() + ' ')                  # cambia la cartera SIN actualizar el sha esperado fijado aparte
    r = corre(e, 'CELDA', '2026-11-30', '0'); assert r.returncode == 3 and 'cartera' in r.stdout
def test_run_cartera_nueva_con_sha_nuevo_reejecuta(stubs):
    e, t = stubs; z = Path(e['F7_CIEGA_Z']); assert corre(e, 'CELDA', '2026-11-30', '0').returncode == 0
    Path(e['F7_FREEZE_FILE']).write_text(Path(e['F7_FREEZE_FILE']).read_text() + ' '); pon_esperado(z, e['F7_FREEZE_FILE'])      # sha esperado legitimamente actualizado
    r = corre(e, 'CELDA', '2026-11-30', '0'); assert r.returncode == 0 and 'ya hecho' not in r.stdout                                   # el frec antiguo lleva OTRA cartera => no es HECHO
    assert len(list((t / 'prec').glob('f7/motor/CELDA/stub_inf/env*.json'))) == 2
# (3) sello
def test_run_sin_sello_o_alterado_rc3(stubs):
    e, t = stubs; z = Path(e['F7_CIEGA_Z']); (z / 'SELLO_CIEGA_3dic.json').write_text((z / 'SELLO_CIEGA_3dic.json').read_text() + ' ')
    assert corre(e, 'C', '2026-11-30', '0').returncode == 3
    os.remove(z / 'SELLO_CIEGA_3dic.json'); assert corre(e, 'C', '2026-11-30', '0').returncode == 3
def test_sello_ciega_ciclo_y_deteccion(tmp_path, monkeypatch):
    import f7_ciega_sello as S
    monkeypatch.setattr(S, 'SELLO', str(tmp_path / 's.json')); assert not S.verifica()[0]
    d = S.sella(); assert set(d['nuevos']) == set(S.NUEVOS) and 'run_f7_dia_ciega.sh' in d['nuevos'] and 'f7_runner_v7.py' in d['control_no_cambian'] and S.verifica()[0]
    with pytest.raises(SystemExit): S.sella()
    j = json.load(open(S.SELLO)); j['nuevos']['f7_ciega_cola.py'] = '0' * 64; json.dump(j, open(S.SELLO, 'w'))
    assert not S.verifica()[0]                                                                   # sidecar no cuadra
    (tmp_path / 's.json.sha256').write_text(sha_de(S.SELLO) + '  s.json\n'); ok, m = S.verifica(); assert not ok and 'f7_ciega_cola.py' in m      # hash de un fichero distinto
# (8) OMITIDO por linea completa
def test_omitido_match_por_linea_completa(stubs):
    e, t = stubs; rn = t / 'vacio.py'; rn.write_text('pass\n'); e = dict(e, F7_RUNNER=str(rn)); F4 = e['F7_F4_ROOT'].rstrip('/')
    def linea(celda): return f"2026-12-04T13:00:00Z OMITIDO (cola >55 min): bash -c ... FREC_OUT_ROOT={F4}/motor/{celda}/ F4_SEED=F4-v1 nice python3 -I -B -u {rn} 2026-11-30 inf"
    Path(e['F7_CP_LOG']).write_text(linea('CIEGA_X_otra') + '\n'); r = corre(e, 'CIEGA_X', '2026-11-30', '0'); assert r.returncode == 1, r.stdout          # otra celda con prefijo comun: NO es la nuestra
    Path(e['F7_CP_LOG']).write_text(linea('CIEGA_X') + '\n'); r = corre(e, 'CIEGA_X', '2026-11-30', '0'); assert r.returncode == 75, r.stdout            # la nuestra: omitida
def test_run_f4_fuera_del_precinto_rc3(stubs):
    e, t = stubs; assert corre(dict(e, F7_F4_ROOT=str(t / 'fuera') + '/'), 'C', '2026-11-30', '0').returncode == 3
# ---- guardas
def cartera(tmp, contenido=None):
    c = tmp / 'cart.json'; c.write_text(contenido if contenido is not None else open(BASE_JSON).read()); return str(c)
def esp(tmp, c, h=None):
    f = tmp / 'esperado'
    if f.exists(): f.chmod(0o644)
    f.write_text((h or sha_de(c)) + '\n'); f.chmod(0o444); return str(f)
def test_hora_y_enmienda():
    assert not G.hora_ok(datetime.datetime(2026, 12, 4, 11, 59, tzinfo=UTC)) and G.hora_ok(datetime.datetime(2026, 12, 4, 12, 0, tzinfo=UTC))
    ok, m = G.enmienda_ok(); assert ok, m
    assert not G.enmienda_ok(esperado='00')[0] and not G.enmienda_ok(md='/no/existe')[0]
def test_cartera_ok_y_failclosed(tmp_path):
    c = cartera(tmp_path); e = esp(tmp_path, c); ok, m, h = G.cartera_ok(c, e); assert ok, m
    assert not G.cartera_ok(c, esp(tmp_path, c, 'a' * 64))[0]                                     # sha esperado distinto (cartera cambiada)
    assert not G.cartera_ok(c, str(tmp_path / 'noexiste'))[0]                                     # sin sha esperado fijado aparte
    e = esp(tmp_path, c); os.chmod(e, 0o644); ok, m, _ = G.cartera_ok(c, e); assert not ok and '444' in m              # esperado escribible => no es un sello
    c2 = cartera(tmp_path, '{"x":1}'); assert not G.cartera_ok(c2, esp(tmp_path, c2))[0]          # sha cuadra pero esquema invalido
    assert not G.cartera_ok('/no/existe', esp(tmp_path, c2))[0]
def test_frec_cartera_ok(tmp_path):
    f = tmp_path / 'frec.json'; f.write_text(json.dumps({'ciega': {'cartera_sha': 'abc'}})); assert G.frec_cartera_ok(str(f), 'abc', {}) and not G.frec_cartera_ok(str(f), 'abd', {})
    f.write_text('{}'); assert not G.frec_cartera_ok(str(f), 'abc', {}) and not G.frec_cartera_ok(str(tmp_path / 'no'), 'abc', {})
    import f7_runner_v7_ciega as RC0; b = dict(RC0.hashes_codigo(), cartera_sha='abc'); f.write_text(json.dumps({'ciega': b})); assert G.frec_cartera_ok(str(f), 'abc')          # (3) codigo actual
    for k in ('wrapper_sha256', 'runner_modificado_sha256', 'frec_modificado_sha256'):
        f.write_text(json.dumps({'ciega': dict(b, **{k: '0' * 64})})); assert not G.frec_cartera_ok(str(f), 'abc'), k
def manifiesto(d, tape=1.0, estado='COMPLETE', xrp_tape=None):
    pm = {m: {'frac_mercados_tape': tape} for m in G.MONEDAS}; pm['xrp']['frac_mercados_tape'] = xrp_tape if xrp_tape is not None else tape
    return {'por_moneda': pm, 'estado_cadena_v2v3': {m: {'estado': estado} for m in G.MONEDAS}}
def dirs(tmp, dia, man, ms2=True, clases=True):
    (tmp / 'cinta').mkdir(exist_ok=True); (tmp / 'prec/sa_ms2').mkdir(parents=True, exist_ok=True); (tmp / 'mot').mkdir(exist_ok=True)
    if man is not None: (tmp / f'cinta/cinta_manifest_{dia}.json').write_text(json.dumps(man))
    if ms2: (tmp / f'prec/sa_ms2/ms2_{dia}.npz').write_bytes(b'x')
    if clases: (tmp / f'mot/clases_causales_v34_{dia}.pkl').write_bytes(b'x')
    return dict(cinta=str(tmp) + '/cinta/', precinto=str(tmp) + '/prec/', clases=str(tmp) + '/mot/')
def test_cobertura_por_moneda_dia(tmp_path):
    kw = dirs(tmp_path, '2026-11-29', manifiesto('d', xrp_tape=0.9931)); r = G.cobertura_dia('2026-11-29', **kw)
    assert r['eth'][0] and r['sol'][0] and not r['xrp'][0] and '0.9931' in r['xrp'][1]                       # frontera: < 0,995 => invalida (missing != 0)
    kw = dirs(tmp_path, '2026-11-30', manifiesto('d', tape=0.995)); assert all(v[0] for v in G.cobertura_dia('2026-11-30', **kw).values())   # == 0,995 pasa
    kw = dirs(tmp_path, '2026-12-01', manifiesto('d', estado='PARTIAL')); assert not any(v[0] for v in G.cobertura_dia('2026-12-01', **kw).values())
    assert not any(v[0] for v in G.cobertura_dia('2026-12-01', cinta='/no/', precinto='/no/', clases='/no/').values())
def test_preflight_bloquea_antes_de_hora_y_ok_despues(tmp_path):
    c = cartera(tmp_path); e = esp(tmp_path, c); kw = {}
    for d in G.DIAS: kw = dirs(tmp_path, d, manifiesto('d', xrp_tape=0.99 if d == '2026-11-29' else 1.0))
    antes = G.preflight(c, now=datetime.datetime(2026, 12, 4, 11, 0, tzinfo=UTC), esperado=e, sello=False, **kw); assert antes['estado'] == 'BLOCKED' and any('hora' in m for m in antes['motivos'])
    out = tmp_path / 'pf.json'; ok = G.preflight(c, now=datetime.datetime(2026, 12, 4, 12, 5, tzinfo=UTC), salida=str(out), esperado=e, sello=False, **kw)
    assert ok['estado'] == 'OK', ok['motivos']; assert json.load(open(out))['dias_simulables'] == list(G.DIAS) and not ok['dias']['2026-11-29']['xrp']['ok']
    sin = G.preflight(str(tmp_path / 'no.json'), now=datetime.datetime(2026, 12, 4, 13, 0, tzinfo=UTC), esperado=e, sello=False, **kw); assert sin['estado'] == 'BLOCKED'
def test_cola_base_es_la_de_F7_y_la_del_ejecutor():
    L = CO.lineas(['2026-11-29', '2026-12-01'], '/x/cart.json'); assert len(L) == 6 and [l.split()[0] for l in L[:3]] == ['CIEGA_P0C8', 'CIEGA_BASE', 'CIEGA_X']
    wB, eB = CO.plantilla(CO.TOT + 'A1c8/cola_A1c8.txt', CO.BASE_CELDA); assert L[1] == ' '.join(['CIEGA_BASE', '2026-11-29', wB] + eB)
    # BASE de F7 (celda) == BASE del ejecutor (bk_f7_config BASE json), traducida a entorno por f7_porm
    import f7_porm as P; env = {'REARM_MODE': 'ack'}; env[P.ENV_CFG] = BASE_JSON; pm = P.desde_env(env); e = P.traduce_a_env(pm); kv = dict(x.split('=') for x in eB)
    assert (kv['F7_KSEM'], kv['F4_MODE'], kv['F4_G250'], kv['F4_HOLD']) == (e['F7_KSEM'], e['F4_MODE'], e['F4_G250'], e['F4_HOLD']) and wB == e['FREC_W'] == '0'
    assert 'F7_CALMA' not in kv and 'F7_CALMA' not in e and 'K6R_F' not in kv and 'K6R_BANDA' not in kv and kv['F7_BANDA_EJEC'] == '1'
    x = L[2].split(); assert any(t == 'F7_CFG_POR_MONEDA=/x/cart.json' for t in x) and 'F7_KSEM=K6R30' not in x
# ---- pares y k
def ordenes(mids, coin='eth', q=1.0, cost=0.2, fin=1794700800 + 300):
    return pd.DataFrame([dict(mid=m, coin=coin, lado='YES', k=0, n_ord=0, size=5.0, q=q, cost=cost, fin=fin + 300 * (i % 4)) for i, m in enumerate(mids)])
def test_pares_construye_y_excluye_invalida(tmp_path):
    ordenes(range(10)).to_pickle(tmp_path / 'a.pkl'); pd.concat([ordenes(range(5, 12)), ordenes([1], coin='xrp')]).to_pickle(tmp_path / 'b.pkl')
    T = PA.construye('2026-11-29', {'A': str(tmp_path / 'a.pkl'), 'B': str(tmp_path / 'b.pkl')}, {'eth': True, 'xrp': False})
    assert not T.duplicated(['mid', 'coin', 'lado']).any() and len(T) == 12 and set(T.coin) == {'eth'}                          # union 0..11; xrp invalida fuera
    assert T.set_index('mid').loc[0, 'pres__B'] == False and T.set_index('mid').loc[0, 'cost__B'] == 0 and T.set_index('mid').loc[11, 'pres__A'] == False
    assert T.fin.notna().all()
def test_desenlace_solo_en_mirada_unica(tmp_path):
    ordenes(range(3)).to_pickle(tmp_path / 'a.pkl'); T = PA.construye('d', {'A': str(tmp_path / 'a.pkl')}, {'eth': True})
    with pytest.raises(PermissionError): PA.une_desenlace(T, {}, ['A'])
    U = PA.une_desenlace(T, {(0, 'YES'): 1, (1, 'YES'): 0}, ['A'], mirada_unica=True); p = U.set_index('mid').pnl__A
    assert p[0] == pytest.approx(1 - 0.2) and p[1] == pytest.approx(-0.2) and np.isnan(p[2])                                    # sin desenlace => NaN, no 0
def test_pares_duplicados_y_columnas(tmp_path):
    R = pd.concat([ordenes([1]), ordenes([1])]); R.to_pickle(tmp_path / 'd.pkl')
    with pytest.raises(ValueError): PA.construye('d', {'A': str(tmp_path / 'd.pkl')}, {'eth': True})
    ordenes([1]).drop(columns=['fin']).to_pickle(tmp_path / 'c.pkl')
    with pytest.raises(ValueError): PA.construye('d', {'A': str(tmp_path / 'c.pkl')}, {'eth': True})
def tabla(rng, n, rho):
    base = rng.normal(0, 1, n); a = base * rho + rng.normal(0, 1, n) * np.sqrt(1 - rho ** 2); b = base * rho + rng.normal(0, 1, n) * np.sqrt(1 - rho ** 2)
    return pd.DataFrame(dict(mid=np.arange(n), coin='eth', lado='YES', fin=1794700800 + 300 * np.arange(n), pnl__A=a, cost__A=1.0, pnl__B=b, cost__B=1.0))
def test_k_sube_con_correlacion_y_es_determinista():
    rng = np.random.default_rng(1); k_alto = KS.k_hat([tabla(rng, 3000, .8) for _ in range(3)], 'A', 'B'); k_nulo = KS.k_hat([tabla(rng, 3000, 0.0) for _ in range(3)], 'A', 'B')
    assert k_alto['eth'] > 2.0 and 0.6 < k_nulo['eth'] < 1.6
    assert KS.k_hat([tabla(np.random.default_rng(1), 800, .8)], 'A', 'B') == KS.k_hat([tabla(np.random.default_rng(1), 800, .8)], 'A', 'B')
def test_k_no_imprime_signo(tmp_path, capsys):
    t = tabla(np.random.default_rng(2), 500, .5); t.to_pickle(tmp_path / 'p.pkl'); sys.argv = ['k', 'A', 'B', str(tmp_path / 'p.pkl')]
    exec(compile(open(AQUI / 'f7_k_sin_signo.py').read(), 'k', 'exec'), {'__name__': '__main__'}); out = capsys.readouterr().out
    assert out.startswith('k^ eth: ') and 'pnl' not in out and '+' not in out and '-' not in out.replace('k^', '').strip()[0:3]
def test_pares_sobre_tablas_reales_16N_solo_mecanica():
    M = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/motor/'
    a = list(Path(M, 'P0C8').glob('*_inf/ordenes_*_base_2026-11-16.pkl')); b = list(Path(M, 'W1_K6R30_on_G250h1000_W0_c8').glob('*_inf/ordenes_*_base_2026-11-16.pkl'))
    if not (a and b): pytest.skip('sin tablas')
    T = PA.construye('2026-11-16', {'P0C8': str(a[0]), 'BASE': str(b[0])}, {'eth': True, 'sol': True, 'xrp': True}); assert not T.duplicated(['mid', 'coin', 'lado']).any() and T.fin.notna().all() and len(T) > 100
# (5) moneda-dia invalida => solo validas + marca no bit a bit
def test_cola_dia_con_moneda_invalida_usa_F7_COINS():
    L = CO.lineas(['2026-11-29', '2026-11-30'], '/x/c.json', coins_dia={'2026-11-29': ['eth', 'sol'], '2026-11-30': ['eth', 'sol', 'xrp']})
    assert all('F7_COINS=eth,sol' in l.split() for l in L[:3]) and not any(t.startswith('F7_COINS') for l in L[3:] for t in l.split())
def test_preflight_marca_no_bit_a_bit(tmp_path):
    c = cartera(tmp_path); e = esp(tmp_path, c); kw = {}
    for d in G.DIAS: kw = dirs(tmp_path, d, manifiesto('d', xrp_tape=0.99 if d == '2026-11-29' else 1.0))
    inf = G.preflight(c, now=datetime.datetime(2026, 12, 4, 12, 5, tzinfo=UTC), esperado=e, sello=False, **kw)
    assert inf['coins_dia']['2026-11-29'] == ['eth', 'sol'] and inf['no_bit_a_bit'] == ['2026-11-29'] and inf['coins_dia']['2026-11-30'] == ['eth', 'sol', 'xrp']
# (4) pares solo con los 3 jobs HECHA y frec/modulos frescos
import f7_runner_v7_ciega as RC
def bloque_ok(sha='abc', linea=''): return dict(RC.hashes_codigo(), cartera_sha=sha, job_sha256=G.sha_job(linea))
def monta_dia(t, dia, hechas=True, frec_viejo=False, ciega=True, sha='abc', carpeta='x_inf'):
    cel = list(CO.CELDAS); L = [f'{c} {dia} 0 A=1' for c in cel]; (t / 'cola.txt').write_text('# x\n' + '\n'.join(L) + '\n')
    (t / 'hechas.txt').write_text('\n'.join(L if hechas is True else L[:2]) + '\n')
    for c in cel:
        d = t / 'motor' / c / carpeta; d.mkdir(parents=True, exist_ok=True); pk = d / f'ordenes_K_base_{dia}.pkl'; ordenes(range(3)).to_pickle(pk)
        fr, mo = d / f'frec_{dia}.json', d / f'f7_modulos_{dia}.json'; fr.write_text(json.dumps({'ciega': bloque_ok(sha, f'{c} {dia} 0 A=1')} if ciega else {})); mo.write_text('{}')
        if frec_viejo: os.utime(fr, (1, 1))
    return str(t / 'cola.txt'), str(t / 'hechas.txt'), str(t / 'motor')
def test_pares_dia_completo(tmp_path):
    cola, h, m = monta_dia(tmp_path, '2026-11-29'); ok, mot, cmap = PA.dia_completo('2026-11-29', cola, h, m, list(CO.CELDAS), 'abc'); assert ok, mot and set(cmap) == set(CO.CELDAS)
def test_pares_rehusa_dia_incompleto_y_corrida_no_vigente(tmp_path):
    D = '2026-11-29'; cel = list(CO.CELDAS)
    cola, h, m = monta_dia(tmp_path, D, hechas=False); ok, mot, _ = PA.dia_completo(D, cola, h, m, cel, 'abc'); assert not ok and any('sin HECHA' in x for x in mot)
    t2 = tmp_path / 'b'; t2.mkdir(); cola, h, m = monta_dia(t2, D, frec_viejo=True); ok, mot, _ = PA.dia_completo(D, cola, h, m, cel, 'abc'); assert not ok
    t3 = tmp_path / 'c'; t3.mkdir(); cola, h, m = monta_dia(t3, D, ciega=False); assert not PA.dia_completo(D, cola, h, m, cel, 'abc')[0]
    t4 = tmp_path / 'd'; t4.mkdir(); cola, h, m = monta_dia(t4, D); assert not PA.dia_completo(D, cola, h, m, cel, 'otra-cartera')[0]                 # (4) cartera distinta a la actual
    t5 = tmp_path / 'e'; t5.mkdir(); cola, h, m = monta_dia(t5, D); fr = next((t5 / 'motor/CIEGA_X').glob('*/frec_*.json')); j = json.load(open(fr)); j['ciega']['wrapper_sha256'] = '0' * 64; json.dump(j, open(fr, 'w'))
    assert not PA.dia_completo(D, cola, h, m, cel, 'abc')[0]                                                                                          # (4) codigo distinto al actual
    os.remove(next((t3 / 'motor' / 'CIEGA_X').glob('*/f7_modulos_*.json'))); assert not PA.dia_completo(D, cola, h, m, cel, 'abc')[0]
def test_pares_ignora_carpeta_vieja_si_hay_una_vigente(tmp_path):
    D = '2026-11-29'; cola, h, m = monta_dia(tmp_path, D)
    for c in CO.CELDAS:                                              # carpeta vieja de OTRA corrida (otra cartera) junto a la vigente
        d = tmp_path / 'motor' / c / 'vieja_inf'; d.mkdir(); ordenes(range(2)).to_pickle(d / f'ordenes_K_base_{D}.pkl'); (d / f'frec_{D}.json').write_text(json.dumps({'ciega': bloque_ok('vieja', f'{c} {D} 0 A=1')})); (d / f'f7_modulos_{D}.json').write_text('{}')
    ok, mot, cmap = PA.dia_completo(D, cola, h, m, list(CO.CELDAS), 'abc'); assert ok, mot; assert all('x_inf' in p for p in cmap.values())          # la vieja se rechaza, la vigente se usa
# (7) m5 NaN + runner ciega (guarda, F7_DEEP, bloque, anotacion)
import f7_frec_k6r_v7_ciega as FC
def test_frec_ciega_m5_nan_y_anclas(monkeypatch, tmp_path):
    s = FC.fuente(); compile(s, 'f', 'exec'); assert "cae, float('nan'))" in s and 'cae, m5)' not in s
    f = tmp_path / 'x.py'; f.write_text('a=1'); monkeypatch.setattr(FC, 'ORIG', str(f))
    with pytest.raises(SystemExit): FC.fuente()
def test_runner_ciega_usa_frec_ciega_y_rechaza_F7_DEEP():
    s = RC.fuente(); assert 'f7_frec_k6r_v7_ciega' in s and "runpy.run_path(os.path.join(AQUI, 'f7_frec_k6r_v7.py')" not in s and "os.environ.get('F7_DEEP')" in s and "os.environ.get('F7_DEEP_V2')" in s
def test_bloque_y_anotacion(tmp_path, monkeypatch):
    c = tmp_path / 'c.json'; c.write_text('{}'); monkeypatch.setenv('FREC_OUT_ROOT', str(tmp_path / 'out') + '/'); d = tmp_path / 'out' / 'tag_inf'; d.mkdir(parents=True)
    monkeypatch.setenv('F7_CARTERA_SHA', sha_de(c)); monkeypatch.setenv('F7_JOB_SHA', 'j' * 64); b = RC.bloque(str(c), RC.fuente(), FC.fuente())
    assert b['cartera_sha'] == sha_de(c) and b['wrapper_sha256'] == sha_de(AQUI / 'f7_runner_v7_ciega.py') and len(b['runner_modificado_sha256']) == 64 and len(b['frec_modificado_sha256']) == 64 and b['job_sha256'] == 'j' * 64 and b['m5'].startswith('NaN')
    import time; t0 = time.time() - 1
    (d / 'frec_2026-11-30.json').write_text('{"a":1}')
    with pytest.raises(SystemExit): RC.anota('2026-11-30', 'inf', b, t0)                                   # falta f4_cfg => fail-closed
    (d / 'f4_cfg_2026-11-30.json').write_text('{}'); RC.anota('2026-11-30', 'inf', b, t0)
    assert json.load(open(d / 'frec_2026-11-30.json'))['ciega']['cartera_sha'] == b['cartera_sha'] and json.load(open(d / 'frec_2026-11-30.json'))['a'] == 1 and 'ciega' in json.load(open(d / 'f4_cfg_2026-11-30.json'))
    monkeypatch.setenv('F7_CARTERA_SHA', '0' * 64)
    with pytest.raises(SystemExit): RC.bloque(str(c), 'x', 'y')                                         # lanzador y runner discrepan
# (1)(6) lanzador
def cp_falla(tmp_path):
    """stub de cron_pesado que FALLA si se llama (y deja marca): un test de lanzador jamas puede llegar al cron_pesado real."""
    f = tmp_path / 'cp_falla.sh'; f.write_text(f'#!/bin/bash\ntouch {tmp_path}/CP_LLAMADO\nexit 99\n'); f.chmod(0o755); return str(f)
def lanza(tmp_path, *a, env=None, timeout=60):
    prec = tmp_path / 'prec'; prec.mkdir(exist_ok=True)
    e = dict(os.environ, F7_BC_PGREP='[n]o_existe_este_orq_xyz', F7_CP=cp_falla(tmp_path), F7_PRECINTO_ROOT=str(prec), F7_CIEGA_OUT=str(prec / 'f7'), F7_FINBC=str(tmp_path / 'FIN_BC'), F7_BC_PID=str(tmp_path / 'bc.pid'), F7_ESPERA_S='1', F7_CIEGA_Z=str(tmp_path / 'z') + '/', F7_FREEZE_T='202001010000', F7_CIEGA_TEST='1'); e.update(env or {})
    r = subprocess.run(['bash', str(AQUI / 'lanza_ciega_3dic.sh'), *a], capture_output=True, text=True, env=e, timeout=timeout)
    assert not (tmp_path / 'CP_LLAMADO').exists(), 'el stub de cron_pesado fue llamado: un test de lanzador debe pararse antes'; return r
def estado(tmp_path): return json.load(open(tmp_path / 'prec/f7/run_manifest.json'))
def cart_ok(tmp_path):
    z = tmp_path / 'z'; z.mkdir(exist_ok=True); fz = tmp_path / 'freeze.json'; fz.write_text(open(BASE_JSON).read()); pon_esperado(z, fz); return str(fz)
def test_lanzador_sin_FIN_BC_bloquea_al_plazo_y_hay_manifiesto_al_lanzar(tmp_path):
    r = lanza(tmp_path, str(tmp_path / 'c.json'), '2020-01-01T00:00:00Z'); assert r.returncode == 3
    m = estado(tmp_path); assert m['estado'] == 'BLOCKED' and m['inicio'] and 'f7_ciega_guardas.py' in m['codigo']['nuevos'] and not (tmp_path / 'prec/f7/preflight.json').exists()
def test_lanzador_con_BC_vivo_bloquea_por_cmdline_y_pid_reutilizado_no_cuenta(tmp_path):
    (tmp_path / 'FIN_BC').write_text(''); f = tmp_path / 'lanza_total_v2_fake.sh'; f.write_text('#!/bin/bash\nsleep 30\n'); p = subprocess.Popen(['bash', str(f)]); (tmp_path / 'bc.pid').write_text(str(p.pid))
    try: r = lanza(tmp_path, str(tmp_path / 'c.json'), '2020-01-01T00:00:00Z'); assert r.returncode == 3 and 'B/C vivo' in open(tmp_path / 'prec/f7/lanza_ciega.log').read()
    finally: p.kill(); p.wait()
    q = subprocess.Popen(['sleep', '30']); (tmp_path / 'bc.pid').write_text(str(q.pid))                       # PID vivo pero de OTRO proceso (reutilizado): no es B/C
    try: r = lanza(tmp_path, cart_ok(tmp_path)); assert 'B/C parado' in open(tmp_path / 'prec/f7/lanza_ciega.log').read()
    finally: q.kill(); q.wait()
def test_lanzador_espera_la_hora_del_FREEZE(tmp_path):
    (tmp_path / 'FIN_BC').write_text(''); (tmp_path / 'bc.pid').write_text('999999')
    r = lanza(tmp_path, str(tmp_path / 'c.json'), '2020-01-01T00:00:00Z', env=dict(F7_FREEZE_T='209912312359')); assert r.returncode == 3 and 'hora < FREEZE' in open(tmp_path / 'prec/f7/lanza_ciega.log').read() and not (tmp_path / 'prec/f7/preflight.json').exists()
def test_lanzador_rechaza_overrides_sin_flag_y_los_registra_con_flag(tmp_path):
    r = lanza(tmp_path, str(tmp_path / 'c.json'), env=dict(F7_CIEGA_TEST='')); assert r.returncode == 3 and 'F7_CIEGA_TEST=1' in r.stderr and not (tmp_path / 'prec/f7').exists()
    (tmp_path / 'FIN_BC').write_text(''); (tmp_path / 'bc.pid').write_text('999999'); lanza(tmp_path, cart_ok(tmp_path))
    assert any(x.startswith('F7_FINBC=') for x in estado(tmp_path)['overrides_prueba'])
def test_lanzador_manifiesto_no_escribible_bloquea(tmp_path):
    (tmp_path / 'prec/f7/run_manifest.json').mkdir(parents=True)                                              # os.replace sobre un directorio => falla
    r = lanza(tmp_path, str(tmp_path / 'c.json')); assert r.returncode == 3 and 'manifiesto' in open(tmp_path / 'prec/f7/lanza_ciega.log').read()
def test_lanzador_realpath_symlink_fuera_rc3(tmp_path):
    (tmp_path / 'fuera').mkdir(); (tmp_path / 'prec').mkdir(); os.symlink(tmp_path / 'fuera', tmp_path / 'prec' / 'enlace')
    r = lanza(tmp_path, str(tmp_path / 'c.json'), env=dict(F7_CIEGA_OUT=str(tmp_path / 'prec' / 'enlace' / 'f7'))); assert r.returncode == 3 and not (tmp_path / 'fuera' / 'f7').exists()
def test_lanzador_con_FIN_BC_y_BC_parado_llega_al_preflight(tmp_path):
    (tmp_path / 'FIN_BC').write_text(''); (tmp_path / 'bc.pid').write_text('999999')                          # pid muerto
    r = lanza(tmp_path, cart_ok(tmp_path)); assert r.returncode == 3 and 'B/C parado' in open(tmp_path / 'prec/f7/lanza_ciega.log').read()
    pf = json.load(open(tmp_path / 'prec/f7/preflight.json')); assert pf['estado'] == 'BLOCKED' and pf['motivos']
def test_lanzador_flock_exclusivo_sale_sin_tocar_nada(tmp_path):
    o = tmp_path / 'prec/f7'; o.mkdir(parents=True); h = subprocess.Popen(['flock', '-n', str(o / 'lanza.lock'), 'sleep', '20'])
    import time; time.sleep(0.5)
    try:
        r = lanza(tmp_path, str(tmp_path / 'c.json')); assert r.returncode == 6 and not (o / 'run_manifest.json').exists() and not (o / 'lanza_ciega.pid').exists() and not (o / 'lanza_ciega.log').exists()
    finally: h.kill(); h.wait()
def test_lanzador_O_fuera_del_precinto_rc3(tmp_path):
    r = lanza(tmp_path, str(tmp_path / 'c.json'), env=dict(F7_CIEGA_OUT=str(tmp_path / 'fuera'))); assert r.returncode == 3 and not (tmp_path / 'fuera').exists()
def test_anota_solo_carpeta_de_esta_corrida(tmp_path, monkeypatch):
    import time; monkeypatch.setenv('FREC_OUT_ROOT', str(tmp_path) + '/'); v = tmp_path / 'vieja_inf'; n = tmp_path / 'nueva_inf'; v.mkdir(); n.mkdir()
    for d in (v, n):
        (d / 'frec_2026-11-30.json').write_text('{}'); (d / 'f4_cfg_2026-11-30.json').write_text('{}')
    os.utime(v / 'frec_2026-11-30.json', (1, 1)); RC.anota('2026-11-30', 'inf', {'cartera_sha': 'z'}, time.time() - 60)
    assert 'ciega' in json.load(open(n / 'frec_2026-11-30.json')) and 'ciega' not in json.load(open(v / 'frec_2026-11-30.json')) and 'ciega' not in json.load(open(v / 'f4_cfg_2026-11-30.json'))
def test_bloque_sin_F7_CARTERA_SHA_falla(tmp_path, monkeypatch):
    c = tmp_path / 'c.json'; c.write_text('{}'); monkeypatch.delenv('F7_CARTERA_SHA', raising=False)
    with pytest.raises(SystemExit): RC.bloque(str(c), 'x', 'y')
def test_run_codigo_distinto_en_el_frec_no_es_hecho(stubs):
    e, t = stubs; assert corre(e, 'CELDA', '2026-11-30', '0').returncode == 0; assert 'ya hecho' in corre(e, 'CELDA', '2026-11-30', '0').stdout
    fr = next((t / 'prec/f7').rglob('frec_2026-11-30.json')); j = json.load(open(fr)); j['ciega']['frec_modificado_sha256'] = '0' * 64; json.dump(j, open(fr, 'w'))
    r = corre(e, 'CELDA', '2026-11-30', '0'); assert 'ya hecho' not in r.stdout                                                      # (3) sha de codigo distinto al actual => no es HECHO (se re-ejecuta y el stub lo reescribe)
    assert json.load(open(fr))['ciega']['frec_modificado_sha256'] != '0' * 64
def test_estado_final_degrada_por_pares():
    f = G.estado_final; assert f(0, 3, 3) == ('COMPLETE', 0) and f(0, 2, 3) == ('PARTIAL', 1) and f(0, 0, 3) == ('FAILED', 2) and f(0, 0, 0) == ('FAILED', 2) and f(1, 3, 3) == ('PARTIAL', 1) and f(3, 0, 0) == ('BLOCKED', 3) and f(2, 3, 3)[0] == 'FAILED'
def test_run_realpath_symlink_fuera_del_precinto_rc3(stubs):
    e, t = stubs; (t / 'fuera').mkdir(); os.symlink(t / 'fuera', t / 'prec' / 'enlace')
    assert corre(dict(e, F7_F4_ROOT=str(t / 'prec' / 'enlace') + '/'), 'C', '2026-11-30', '0').returncode == 3
    assert corre(dict(e, F7_F4_ROOT=str(t / 'prec' / '..' / 'fuera') + '/'), 'C', '2026-11-30', '0').returncode == 3
def test_lanzador_espera_cartera_valida_antes_del_preflight(tmp_path):
    (tmp_path / 'FIN_BC').write_text(''); (tmp_path / 'bc.pid').write_text('999999'); fz = cart_ok(tmp_path); (tmp_path / 'z/CARTERA_FREEZE_4dic.sha_esperado').chmod(0o644)      # .sha_esperado con bit de escritura => no valido
    r = lanza(tmp_path, fz, '2020-01-01T00:00:00Z'); assert r.returncode == 3 and 'cartera no valida' in open(tmp_path / 'prec/f7/lanza_ciega.log').read() and not (tmp_path / 'prec/f7/preflight.json').exists()
def test_bc_vivo_tambien_por_orquestador_de_tanda2(tmp_path):
    (tmp_path / 'FIN_BC').write_text(''); (tmp_path / 'bc.pid').write_text('999999'); f = tmp_path / 'f7_orq_v2.py'; f.write_text('import time; time.sleep(30)\n')
    p = subprocess.Popen([sys.executable, str(f), '--cola', str(tmp_path) + '/tanda2/TOTAL/cola.txt'])
    try: r = lanza(tmp_path, cart_ok(tmp_path), '2020-01-01T00:00:00Z', env=dict(F7_BC_PGREP='[f]7_orq_v2.py --cola .*tanda2/TOTAL')); assert r.returncode == 3 and 'B/C vivo' in open(tmp_path / 'prec/f7/lanza_ciega.log').read()
    finally: p.kill(); p.wait()
def test_overrides_run_script_tambien_rechazados_sin_flag(tmp_path):
    for v in ('F7_FREC', 'F7_EST_MIN', 'ULIM'):
        assert lanza(tmp_path, cart_ok(tmp_path), env={v: '1', 'F7_CIEGA_TEST': ''}).returncode == 3
def test_job_sha_distinta_linea_no_es_hecho_ni_dia_completo(tmp_path):
    D = '2026-11-29'; cola, h, m = monta_dia(tmp_path, D)
    assert PA.dia_completo(D, cola, h, m, list(CO.CELDAS), 'abc')[0]
    l = open(cola).read().replace('A=1', 'A=1 F7_COINS=ETH'); open(cola, 'w').write(l); assert not PA.dia_completo(D, cola, h, m, list(CO.CELDAS), 'abc')[0]          # la linea de job cambio (F7_COINS): no vale el frec viejo
    assert G.sha_job('X  d 0  A=1') == G.sha_job('X d 0 A=1') != G.sha_job('X d 0 A=2')
def test_bloque_sin_F7_JOB_SHA_falla(tmp_path, monkeypatch):
    c = tmp_path / 'c.json'; c.write_text('{}'); monkeypatch.setenv('F7_CARTERA_SHA', sha_de(c)); monkeypatch.delenv('F7_JOB_SHA', raising=False)
    with pytest.raises(SystemExit): RC.bloque(str(c), 'x', 'y')
def test_omitido_solo_lineas_posteriores_al_job(stubs):
    e, t = stubs; rn = t / 'vacio.py'; rn.write_text('pass\n'); e = dict(e, F7_RUNNER=str(rn)); F4 = e['F7_F4_ROOT'].rstrip('/')
    Path(e['F7_CP_LOG']).write_text(f"2020-01-01T00:00:00Z OMITIDO (cola >55 min): bash -c ... FREC_OUT_ROOT={F4}/motor/CIEGA_X/ F4_SEED=F4-v1 nice python3 -I -B -u {rn} 2026-11-30 inf\n")
    r = corre(e, 'CIEGA_X', '2026-11-30', '0'); assert r.returncode == 1, r.stdout                                                       # OMITIDO viejo (anterior a este job): no cuenta
def test_estado_por_defecto_si_falla_la_guarda():
    t = open(AQUI / 'lanza_ciega_3dic.sh').read(); assert 'EST=${EST:-FAILED}; RCF=${RCF:-2}' in t
def test_lanzador_modo_test_exige_aislamiento_total(tmp_path):
    e = {k: v for k, v in os.environ.items() if not k.startswith('F7_')}; e['F7_CIEGA_TEST'] = '1'
    r = subprocess.run(['bash', str(AQUI / 'lanza_ciega_3dic.sh')], capture_output=True, text=True, env=e, timeout=30); assert r.returncode == 3 and 'exige' in r.stderr          # sin F7_CP/F7_CIEGA_Z/... no arranca (nunca cron_pesado/sello reales)
def test_run_script_overrides_de_ejecucion_sin_flag_rc3(stubs):
    e, t = stubs; e = dict(e, F7_CIEGA_TEST=''); r = corre(e, 'CELDA', '2026-11-30', '0'); assert r.returncode == 3 and 'sin F7_CIEGA_TEST=1' in r.stdout and not (t / 'prec/f7/motor').exists()
