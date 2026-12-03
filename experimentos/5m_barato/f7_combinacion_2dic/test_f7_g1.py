"""test_f7_g1.py (engineer 3-Dic, BRIEF G-1). Ejecutar: python3 -m pytest -q test_f7_g1.py (o python3 test_f7_g1.py). Sin red, sin ordenes, sin leer datos: solo codigo."""
import os, sys, ast, re, json, types, subprocess, tempfile, difflib
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import f7_modulos_g1 as G1
DEVBK_E = '/root/polymarket-research-dev-bk/experimentos/5m_barato/b_k_ejecutor/'
F4_E = G1.F4_BKE

def _m(f):
    m = types.ModuleType('x'); m.__file__ = f; return m

def test_verifica_ok_y_rutas_fail_closed():
    ok = {'bk_k6r': _m(F4_E + 'bk_k6r.py'), 'k6r_sim': _m(F4_E + 'k6r_sim.py'), 'os': _m('/usr/lib/python3/os.py')}
    assert set(G1.verifica(ok)) == {'bk_k6r', 'k6r_sim'}
    for bad in ({'bk_k6r': _m(DEVBK_E + 'bk_k6r.py')}, {'k6r_sim': _m(DEVBK_E + 'k6r_sim.py')}, {'siml': _m(DEVBK_E + 'siml.py')},
                {'bk_fee': _m('/tmp/otro/bk_fee.py')}, {'zzz': _m('/root/polymarket-research-dev-bk/otro/zzz.py')}):
        try:
            G1.verifica(bad)
        except SystemExit as e:
            assert 'G-1' in str(e)
        else:
            raise AssertionError(f'no fallo con {bad}')

def test_prefijo_f4_no_confunde_con_devbk():
    assert not (F4_E.startswith(G1.DEVBK)) and G1.F4.startswith('/root/polymarket-research-dev-bk-f4/')

def test_registra_module_file_y_sha():
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, 'bk_x.py'); open(p, 'w').write('x=1\n')
        G1_F4 = G1.F4; G1.F4 = d + '/'
        try:
            m = G1.registra(d, '2026-11-25', {'bk_x': _m(p)})
        finally:
            G1.F4 = G1_F4
        j = json.load(open(os.path.join(d, 'f7_modulos_2026-11-25.json')))['modulos']
        assert j['bk_x']['module_file'] == p and len(j['bk_x']['sha256']) == 64 and j['bk_x']['cargado']
        assert set(G1.NOMBRADOS) <= set(j) and 'bk_fee' in j

def test_v7_es_v6_mas_cuatro_cambios():
    a = open(os.path.join(AQUI, 'f7_frec_k6r_v6.py')).read().splitlines(); b = open(os.path.join(AQUI, 'f7_frec_k6r_v7.py')).read().splitlines()
    ch = [l for l in difflib.unified_diff(a, b, lineterm='', n=0) if l[:1] in '+-' and l[:3] not in ('+++', '---')]
    assert len(ch) == 8, [c[:60] for c in ch]                                      # docstring(-1,+1), BK(-1,+1), P.BK/BKE(+1), import G1 + verifica (+2), registra (+1)
    assert not re.search(r"polymarket-research-dev-bk(?!-f4)", '\n'.join(b)), 'v7 referencia dev-bk'
    r6 = open(os.path.join(AQUI, 'f7_runner_v6.py')).read(); r7 = open(os.path.join(AQUI, 'f7_runner_v7.py')).read()
    assert 'frec_k6r_v6' not in r7.split('"""', 2)[2], 'runner v7 aun apunta a v6'
    assert not re.search(r"polymarket-research-dev-bk(?!-f4)", r7)

def _modulo_sin(fn_name, path):
    t = ast.parse(open(path).read())
    for n in ast.walk(t):
        if isinstance(n, ast.FunctionDef) and n.name == fn_name:
            n.body = [ast.Pass()]
    return ast.dump(t)

def test_bk_k6r_dif_solo_en_crea_clase_neutra_en_sim():
    """(b) T3 / (c) _cfg_c: viven dentro de crea_clase()->ExpBKK6R (ejecutor); el resto del modulo (ConfigK6R, FSMLado, veto_banda, BANDAS, PresupuestoTasa) es IDENTICO."""
    if not os.path.isdir(DEVBK_E):
        return
    assert _modulo_sin('crea_clase', DEVBK_E + 'bk_k6r.py') == _modulo_sin('crea_clase', F4_E + 'bk_k6r.py')
    cadena = ['k6r_sim.py', 'siml.py', 'siml_run.py', 'bk_frecuencia_motor.py', 'bk_f4_pcp_motor.py', 'bk_f4_pcp_pl2.py', 'bk_f4_pcp_up_vigente.py']
    for f in cadena:
        assert 'crea_clase' not in open(F4_E + f).read(), f
    for f in ('f7_frec_k6r_v6.py', 'f7_frec_k6r_v7.py', 'f7_porm.py', 'f7_banda_ejec.py', 'f7_runner_v6.py', 'f7_runner_v7.py'):
        assert 'crea_clase' not in open(os.path.join(AQUI, f)).read(), f
    for f in cadena[:3]:                                          # identicos entre ramas
        assert open(DEVBK_E + f, 'rb').read() == open(F4_E + f, 'rb').read(), f

def test_markout_aditivo():
    """(a) bk_frec_markout de f4 = dev-bk + lineas AÑADIDAS (solo '>' en el diff, ninguna borrada salvo la cabecera de docstring)."""
    if not os.path.isdir(DEVBK_E):
        return
    a = open(DEVBK_E + 'bk_frec_markout.py').read().splitlines(); b = open(F4_E + 'bk_frec_markout.py').read().splitlines()
    borradas = [l for l in difflib.unified_diff(a, b, lineterm='', n=0) if l.startswith('-') and not l.startswith('---')]
    assert len(borradas) == 1 and 'Dias >= 29-N' in borradas[0], borradas        # solo la ultima linea del docstring (se le añade texto)
    assert 'bk_frec_markout' not in open(os.path.join(AQUI, 'f7_frec_k6r_v7.py')).read()   # la sim no lo importa (lo usan los agregadores, ya en f4)

def test_resolucion_real_de_imports_v7():
    """Emula sys.path de runner v7 + frec v7 y comprueba (proceso aislado, -I) que bk_k6r/k6r_sim/siml/siml_run/bk_frecuencia_motor resuelven bajo dev-bk-f4."""
    code = r'''
import sys, os, importlib.util as U
BK='/root/polymarket-research-dev-bk-f4'; BKE=BK+'/experimentos/5m_barato/b_k_ejecutor'
EXP='/root/polymarket-research/experimentos/5m_barato/exp5bis_27nov'
sys.path[:0]=[EXP, os.path.dirname(EXP)+'/capacidad_b_27nov','/root/polymarket-research-dev/misiones/5m_barato/sonda1/p2/escalera_B',BK,BKE]
sys.path.insert(0,'%s')
for n in ('bk_k6r','k6r_sim','siml','siml_run','bk_frecuencia_motor','bk_f4_pcp_motor','bk_fee','bk_frec_markout','bk_ejecutor_piezas'):
    s=U.find_spec(n); print(n, s.origin if s else None)
''' % AQUI
    out = subprocess.run([sys.executable, '-I', '-B', '-c', code], capture_output=True, text=True, timeout=60).stdout.strip().splitlines()
    assert len(out) == 9, out
    for l in out:
        n, o = l.split(' ', 1)
        assert o.startswith(G1.F4), l


# ---------------- ronda 2 (3-Dic) ----------------
def _txt(f):
    return open(os.path.join(AQUI, f)).read()

def test_registra_antes_de_frec_json_y_verifica_antes_de_etapa1():
    for f in ('f7_frec_k6r_v7.py', 'f7_frec_k6r_v7_btc.py'):
        t = _txt(f)
        assert t.count('G1.registra(') == 1 and t.count('G1.verifica()') == 1 and t.count('P.BK, P.BKE = BK, BKE') == 1, f
        assert t.index('P.BK, P.BKE = BK, BKE') < t.index('G1.verifica()') < t.index('P.etapa1(dia)') < t.index('G1.registra(')
        assert t.index('G1.registra(') < t.index("open(OUT + f'frec_{dia}.json'"), f           # fail-closed: sin frec json no hay dia hecho
        assert t.index('G1.registra(') < t.index("pickle.dump(_hev, open(OUT + f'hook_eventos_")

def test_v7_btc_regenerable_y_v6_btc_intacto():
    import f7_btc_gen_v7 as GG
    meta, txt = GG.genera(escribe=False)
    for n, t in txt.items():
        assert t == _txt(n), n + ' no coincide con su regeneracion desde v7'
        assert not re.search(r"polymarket-research-dev-bk(?!-f4)", t), n
    sv6 = json.load(open(os.path.join(AQUI, 'SUSTITUCIONES_BTC.json')))['ficheros']              # los BTC v6 siguen siendo los generados (no alterados)
    import hashlib
    for n, d in sv6.items():
        assert hashlib.sha256(open(os.path.join(AQUI, n), 'rb').read()).hexdigest() == d['sha_destino'], n

def test_seed_margenes_v7_sin_devbk_y_suelo_sellado():
    for f in ('f7_btc_ordenes_seed_v7.py', 'f7_btc_margenes_v7.py'):
        t = [l for l in _txt(f).splitlines() if re.search(r"polymarket-research-dev-bk(?!-f4)", l)]
        assert all(('SUELO_P5_OLD' in l or l.lstrip().startswith(('"""', '#')) or 'IDENTICO' in l or 'dev-bk/' in l) for l in t), t
    assert 'f7_btc_ordenes_seed_v7' in _txt('f7_btc_margenes_v7.py') and 'import f7_btc_ordenes_seed as' not in _txt('f7_btc_margenes_v7.py')
    d = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/g1_suelo_p5_sellado/'
    if os.path.isdir(d):
        import hashlib
        for l in open(d + 'SHA256SUMS').read().splitlines():
            h, n = l.split()
            assert hashlib.sha256(open(d + n, 'rb').read()).hexdigest() == h, n

def test_run_scripts_v3_exigen_modulos_y_apuntan_a_v7():
    r = _txt('run_f7_dia_v3.sh'); assert 'f7_modulos_$D.json' in r and 'f7_runner_v7.py' in r and 'f7_frec_k6r_v7.py' in r
    b = _txt('run_f7_btc_dia_v7.sh'); assert 'v7_btc' in b and 'run_f7_dia_v3.sh' in b and 'v6' not in b.replace('VALIDO', '')
    l = _txt('lanza_f7_btc_v7.sh'); assert 'run_f7_btc_dia_v7.sh' in l and 'f7_g1_sello.py verifica' in l and '--runner $F7C/run_f7_btc_dia.sh' not in l

def test_sellados_g1b_fail_closed_registra_y_comparan():
    """G-1b: engine_v5_ms2/lv_a_siml/... cargados con sha != sellado => SystemExit; coinciden => manifiesto con sello_coincide; modulos de /root/polymarket-research-dev/ se registran."""
    import hashlib
    assert {'engine_v5_ms2', 'lv_a_siml', 'engine_v4', 'passT_v4', 'engine', 'capt', 'engine_v3', 'engine_clock', 'relojes'} <= set(G1.SELLADOS)
    assert G1.DEVR.endswith('/') and not G1.DEVBK.startswith(G1.DEVR) and not G1.F4.startswith(G1.DEVR)
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, 'engine_v5_ms2.py'); open(p, 'w').write('x=1\n'); sha = hashlib.sha256(open(p, 'rb').read()).hexdigest()
        try:
            G1.verifica({'engine_v5_ms2': _m(p)})
        except SystemExit as e:
            assert 'sellado' in str(e) and 'engine_v5_ms2' in str(e)
        else:
            raise AssertionError('sha distinto del sellado no fallo')
        orig = dict(G1.SELLADOS)
        try:
            G1.SELLADOS['engine_v5_ms2'] = (sha[:16], p, 'test')
            assert 'engine_v5_ms2' in G1.verifica({'engine_v5_ms2': _m(p)})
            m = G1.registra(d, '2026-11-25', {'engine_v5_ms2': _m(p)})
        finally:
            G1.SELLADOS.clear(); G1.SELLADOS.update(orig)
        j = json.load(open(os.path.join(d, 'f7_modulos_2026-11-25.json')))['modulos']
        assert j['engine_v5_ms2']['cargado'] and j['engine_v5_ms2']['sello_coincide'] is True and j['engine_v5_ms2']['sha256'] == sha
        assert j['lv_a_siml']['sello_esperado'] == '2466a2f83b46cd6b' and 'sello_coincide' in j['lv_a_siml']
    rel = G1.modulos_relevantes({'capt': _m(G1.DEVR + 'misiones/otro/capt.py'), 'zzz': _m(G1.DEVR + 'x/zzz.py'), 'os': _m('/usr/lib/python3/os.py')})
    assert set(rel) == {'capt', 'zzz'}, rel                          # lo que cuelga de /root/polymarket-research-dev/ se registra aunque no sea bk_*

def test_sellados_g1b_ficheros_reales_coinciden_con_el_sello():
    """Los ficheros canonicos AHORA en disco coinciden con los sha sellados (si alguien edita engine_v5_ms2/lv_a_siml/passT_v4... este test y la sim fallan)."""
    import hashlib
    for n, (esp, ruta, fuente) in G1.SELLADOS.items():
        assert os.path.isfile(ruta), (n, ruta)
        assert hashlib.sha256(open(ruta, 'rb').read()).hexdigest().startswith(esp), (n, fuente)

if __name__ == '__main__':
    for k, v in sorted(globals().items()):
        if k.startswith('test_'):
            v(); print('OK', k)
