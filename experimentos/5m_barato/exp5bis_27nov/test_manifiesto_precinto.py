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


def test_dos_raices(tmp_path):
    t = str(tmp_path); P1 = os.path.join(t, 'r1'); P2 = os.path.join(t, 'r2'); O = os.path.join(t, 'o')
    for P, n, d in ((P1, 'sa_ms2/ms2_2026-11-29.npz', b'a'), (P2, 'cinta/tape_2026-11-29.pkl', b'b'), (P2, 'sims/ordenes_2026-11-29.pkl', b'c')):
        q = os.path.join(P, n); os.makedirs(os.path.dirname(q), exist_ok=True); open(q, 'wb').write(d)
    R = ((P1, 'MANIFEST'), (P2, 'MANIFEST_PIPE'))
    assert any('sin manifest' in x for x in M.verifica_raices('2026-11-29', R, O))                    # missing != OK
    M.escribe('2026-11-29', P1, O); M.escribe('2026-11-29', P2, O, 'MANIFEST_PIPE')
    assert sorted(os.listdir(O)) == ['MANIFEST_2026-11-29.json', 'MANIFEST_PIPE_2026-11-29.json']       # no colisionan
    assert M.verifica_raices('2026-11-29', R, O) == []
    open(os.path.join(P2, 'sims/ordenes_2026-11-29.pkl'), 'wb').write(b'MANIPULADO')
    d = M.verifica_raices('2026-11-29', R, O); assert d and d[0].startswith('[MANIFEST_PIPE]') and 'sha distinto' in d[0]
    open(os.path.join(P1, 'sa_ms2/ms2_2026-11-29.npz'), 'ab').write(b'x'); assert any(x.startswith('[MANIFEST] ') for x in M.verifica_raices('2026-11-29', R, O))
    os.remove(os.path.join(P2, 'cinta/tape_2026-11-29.pkl')); assert any('falta fichero' in x for x in M.verifica_raices('2026-11-29', R, O))


def test_cadena_por_prefijo(tmp_path):
    t = str(tmp_path); P = os.path.join(t, 'p'); O = os.path.join(t, 'o')
    for d in ('2026-11-29', '2026-11-30'):
        q = os.path.join(P, f'x_{d}.bin'); os.makedirs(P, exist_ok=True); open(q, 'wb').write(d.encode()); M.escribe(d, P, O, 'MANIFEST_PIPE')
    m = json.load(open(os.path.join(O, 'MANIFEST_PIPE_2026-11-30.json'))); assert m['manifest_previo'] == 'MANIFEST_PIPE_2026-11-29.json' and m['prefijo'] == 'MANIFEST_PIPE'
    assert M.verifica('2026-11-30', P, O, 'MANIFEST_PIPE') == []
    os.remove(os.path.join(O, 'MANIFEST_PIPE_2026-11-29.json')); M.escribe('2026-11-29', P, O, 'MANIFEST_PIPE') if False else None
