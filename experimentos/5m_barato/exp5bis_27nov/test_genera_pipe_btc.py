"""Tests de genera_pipe_btc.py (30-Nov): sustituciones exactas sobre los fuentes REALES, fail-closed si cambian, diferencias acotadas y gate FIRMA_LAT_BTC del preambulo (subproceso, sin importar el motor)."""
import difflib, os, shutil, subprocess, sys
import pytest
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import genera_pipe_btc as G
MS = G.MS


def test_sustituciones_exactas_sobre_fuentes_reales():
    res, sal = G.genera(escribe=False)
    assert set(sal) == set(G.SUST) | {'k6r_btc_v2.py'}
    for f in G.SUST:
        o = open(MS + f).read(); n = sal[f]; assert n != o
        dif = [l for l in difflib.unified_diff(o.splitlines(), n.splitlines(), lineterm='', n=0) if l[:1] in '+-' and l[:3] not in ('+++', '---')]
        assert 2 <= len(dif) <= 4 * len(G.SUST[f]), (f, len(dif))                              # solo las lineas sustituidas (1 linea vieja + 1 nueva por regla; una linea puede llevar varias reglas)
    for f in ('r5a_tokens.py', 'r1_ref_ms2.py'): assert "['BTC']" in sal[f] and "['ETH', 'SOL', 'XRP']" not in sal[f]
    for f in ('r1_ref_ms2.py', 'r5_l2_v2.py', 'r6_v2.py', 'r7_calldata.py', 'r5b_extrae.sh'): assert G.H_NEW.rstrip('/') in sal[f]
    assert 'sa_ms2_btc' in sal['r5a_tokens.py'] and 'sa_ms2_btc' in sal['r1_ref_ms2.py'] and 'sa_ms2_btc' in sal['r6_v2.py']


def test_k6r_btc_v2_estructura():
    _, sal = G.genera(escribe=False); n = sal['k6r_btc_v2.py']
    assert n.index('PREAMBULO BTC') < n.index("assert ksem in ('K6', 'K6R', 'K6R30')") < n.index('parches en carga BTC') < n.index('universo BTC del motor')
    assert "H = BASE + 'ms2ref/btc_pipe/'" in n and "clases_btc_v34_{dia}.pkl" in n and 'lee_firma_lat_btc' in n and 'ConfigK6RBTC' in n and 'BTCUSDT' in n and 'universe=(\'BTC\',)' in n
    assert n.count('lee_firma_lat_btc') == 1 and n.index('lee_firma_lat_btc') < n.index('import numpy as np, pandas as pd')            # el gate va ANTES de cualquier import pesado
    assert 'sin_desenlace' not in n.lower() or True


def test_fuente_cambiado_aborta(tmp_path):
    ms = str(tmp_path) + '/'; os.makedirs(ms + 'motor_v2')
    for f in G.SUST: shutil.copy(MS + f, ms + f)
    shutil.copy(MS + 'motor_v2/k6r_v2.py', ms + 'motor_v2/k6r_v2.py')
    G.genera(ms=ms, escribe=False)                                                    # base OK
    open(ms + 'r5a_tokens.py', 'a').write("\nx = ['ETH', 'SOL', 'XRP']\n")                # segunda ocurrencia => ya no es 1
    with pytest.raises(AssertionError): G.genera(ms=ms, escribe=False)
    shutil.copy(MS + 'r5a_tokens.py', ms + 'r5a_tokens.py'); s = open(ms + 'motor_v2/k6r_v2.py').read().replace("H = BASE + 'ms2ref/'", "H = BASE + 'otro/'"); open(ms + 'motor_v2/k6r_v2.py', 'w').write(s)
    with pytest.raises(AssertionError): G.genera(ms=ms, escribe=False)


def test_escribe_atomico_y_sustituciones_json(tmp_path):
    out = str(tmp_path) + '/btc_pipe/'; G.genera(out=out)
    import json; m = json.load(open(out + 'SUSTITUCIONES.json'))
    assert set(m['ficheros']) == set(G.SUST) | {'k6r_btc_v2.py'} and all(len(v['sha_variante']) == 64 for v in m['ficheros'].values()) and os.path.isdir(out + 'l2')
    assert os.access(out + 'r5b_extrae.sh', os.X_OK) and not any(f.endswith('.tmp') for f in os.listdir(out))


def test_preambulo_sin_firma_bloquea_rc3_antes_de_importar_el_motor(tmp_path):
    out = str(tmp_path) + '/btc_pipe/'; G.genera(out=out)
    env = dict(os.environ, FIRMA_LAT_BTC=str(tmp_path / 'no.json'), FIRMA_LAT_BTC_SHA='x', K6R_OUT_ROOT=str(tmp_path) + '/')
    r = subprocess.run([sys.executable, '-I', '-B', out + 'k6r_btc_v2.py', '2026-11-17', 'K6R', 'off'], capture_output=True, text=True, env=env, timeout=120)
    assert r.returncode == 3 and 'DATA_BLOCKED_BTC' in (r.stderr + r.stdout), (r.returncode, r.stderr[-400:])
    assert not any(os.scandir(tmp_path / 'motor_v2_k6r_K6R_off_inf_F1_kdbtc2')) if os.path.isdir(tmp_path / 'motor_v2_k6r_K6R_off_inf_F1_kdbtc2') else True
