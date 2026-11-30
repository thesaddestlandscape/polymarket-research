import os, sys, tempfile, json, pytest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import manifiesto_precinto as M

def mk(tmp, nombre, data):
    p = os.path.join(tmp, 'p', nombre); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'wb').write(data); return p

def test_escribe_verifica_y_deteccion(tmp_path):
    t = str(tmp_path); P = os.path.join(t, 'p'); O = os.path.join(t, 'o')
    a = mk(t, 'sa_ms2/ms2_2026-11-29.npz', b'aaa'); mk(t, 'sa_ms2_btc/ms2_2026-11-29.manifest.json', b'{}'); mk(t, 'sa_ms2/ms2_2026-11-30.npz', b'otro dia')
    M.escribe('2026-11-29', P, O); m = json.load(open(os.path.join(O, 'MANIFEST_2026-11-29.json'))); assert len(m['ficheros']) == 2          # el 30 no entra
    assert M.verifica('2026-11-29', P, O) == []
    with pytest.raises(SystemExit): M.escribe('2026-11-29', P, O)                                    # inmutable
    open(a, 'wb').write(b'aab'); assert any('sha distinto' in x for x in M.verifica('2026-11-29', P, O))   # fichero alterado
    open(a, 'wb').write(b'aaa'); mk(t, 'sa_ms2/ms2_2026-11-29.extra', b'x'); assert any('nuevo' in x for x in M.verifica('2026-11-29', P, O))
    os.remove(os.path.join(P, 'sa_ms2/ms2_2026-11-29.extra')); os.remove(a); assert any('falta' in x for x in M.verifica('2026-11-29', P, O))

def test_cadena(tmp_path):
    t = str(tmp_path); P = os.path.join(t, 'p'); O = os.path.join(t, 'o')
    mk(t, 'x/ms2_2026-11-29.npz', b'1'); mk(t, 'x/ms2_2026-11-30.npz', b'2'); M.escribe('2026-11-29', P, O); M.escribe('2026-11-30', P, O)
    assert M.verifica('2026-11-30', P, O) == []
    mp = os.path.join(O, 'MANIFEST_2026-11-29.json'); d = json.load(open(mp)); d['ficheros'][0]['bytes'] = 99; json.dump(d, open(mp, 'w'))   # alterar el previo rompe la cadena del siguiente
    assert any('cadena rota' in x for x in M.verifica('2026-11-30', P, O))

def test_sin_ficheros(tmp_path):
    with pytest.raises(SystemExit): M.escribe('2026-12-01', str(tmp_path), str(tmp_path / 'o'))
    assert M.verifica('2026-12-01', str(tmp_path), str(tmp_path / 'o'))
