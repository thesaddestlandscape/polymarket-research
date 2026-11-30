import json, os, sys, time, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vigia_estado_dashboard as V


def _est(tmp, edad_s_, ahora):
    g = dt.datetime.fromtimestamp(ahora - edad_s_, dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    p = tmp / 'e.json'; p.write_text(json.dumps({'generado_utc': g})); return str(p)


def test_edad_y_decide(tmp_path):
    now = time.time(); p = _est(tmp_path, 7200, now)
    e, _ = V.edad_s(p, now); assert abs(e - 7200) < 2
    assert V.decide(7200, False) == ('rancio', True)
    assert V.decide(7200, True) == (None, True)          # latch: sin spam
    assert V.decide(100, True) == ('recuperado', False)
    assert V.decide(100, False) == (None, False)
    assert V.decide(None, False) == ('rancio', True)     # ilegible = rancio, nunca 0


def test_main_episodio(tmp_path, monkeypatch):
    now = time.time(); msgs = []
    monkeypatch.setattr(V, 'ESTADO', _est(tmp_path, 7200, now)); monkeypatch.setattr(V, 'LATCH', str(tmp_path / 'l.json'))
    monkeypatch.setattr(V, 'edad_s', lambda ruta=None, ahora=None, _f=V.edad_s: _f(str(tmp_path / 'e.json'), ahora))
    V.main(now, msgs.append); V.main(now, msgs.append); assert len(msgs) == 1 and 'RANCIO' in msgs[0]
    _est(tmp_path, 10, now); V.main(now, msgs.append); assert len(msgs) == 2 and 'recuperado' in msgs[1]
    V.main(now, msgs.append); assert len(msgs) == 2


def test_fichero_inexistente_es_rancio(tmp_path):
    e, d = V.edad_s(str(tmp_path / 'no.json'), time.time()); assert e is None
