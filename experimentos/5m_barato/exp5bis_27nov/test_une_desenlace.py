import json, os, sys, subprocess
import numpy as np, pandas as pd, pytest
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import une_desenlace as U, manifiesto_precinto as M, eval_prereg_b_k6v2 as E


def fills(gana=np.nan):
    return pd.DataFrame(dict(dia=['2026-11-29'] * 4, mid=['10', '10', '11', '12'], lado=['YES', 'NO', 'YES', 'YES'], cierre=[1000, 1000, 2000, 3000], t_ex=[600_000, 996_000, 1_900_000, 2_000_000], m5=[0.4, np.nan, np.nan, np.nan], gana=[gana] * 4))


def test_une_regla_y_cobertura():
    F, cob = U.une(fills(), {'2026-11-29': {'10': 'YES', '11': 'NO'}})            # mid 12 sin desenlace
    assert F.gana.tolist()[:3] == [1.0, 0.0, 0.0] and np.isnan(F.gana.iloc[3])
    assert cob['2026-11-29'] == dict(n_unidades=4, n_con_desenlace=3, n_sin_desenlace=1)
    # m5: fila 1 (cierre*1000=1.000.000 <= 996.000+5.000) recibe gana (=0.0); fila 0 conserva su m5; fila 2 (cierre 2.000.000 > 1.905.000) sigue NaN; fila 3 sin desenlace => NaN
    assert F.m5.iloc[0] == 0.4 and F.m5.iloc[1] == 0.0 and np.isnan(F.m5.iloc[2]) and np.isnan(F.m5.iloc[3])


def test_aborta_si_no_es_ciega():
    with pytest.raises(SystemExit): U.une(fills(gana=1.0), {})


def test_gmap_faltante_aborta(tmp_path):
    with pytest.raises(SystemExit): U.carga_gmap('2026-11-29', str(tmp_path))


def test_no_lee_gmap_si_el_precinto_esta_roto(tmp_path, monkeypatch):
    leidos = []; monkeypatch.setattr(U, 'carga_gmap', lambda d, g=None: leidos.append(d) or {})
    t = str(tmp_path); P = os.path.join(t, 'r'); O = os.path.join(t, 'o'); os.makedirs(P)
    open(os.path.join(P, 'x_2026-11-29.bin'), 'wb').write(b'a'); M.escribe('2026-11-29', P, O); open(os.path.join(P, 'x_2026-11-29.bin'), 'wb').write(b'roto')
    with pytest.raises(E.PrecintoRoto): U.abre_y_une({'v': fills()}, ['2026-11-29'], os.path.join(t, 'FREEZE.json'), os.path.join(t, 'ap.log'), O, ((P, 'MANIFEST'),))
    assert leidos == []


def test_freeze_sin_commit_aborta_antes_de_leer(tmp_path, monkeypatch):
    leidos = []; monkeypatch.setattr(U, 'carga_gmap', lambda d, g=None: leidos.append(d) or {})
    t = str(tmp_path); P = os.path.join(t, 'r'); O = os.path.join(t, 'o'); os.makedirs(P)
    open(os.path.join(P, 'x_2026-11-29.bin'), 'wb').write(b'a'); M.escribe('2026-11-29', P, O)
    fz = os.path.join(t, 'FREEZE.json'); open(fz, 'w').write('{}'); subprocess.run(['git', 'init', '-q', t]); # fichero sin commit
    with pytest.raises(E.PrecintoRoto): U.abre_y_une({'v': fills()}, ['2026-11-29'], fz, os.path.join(t, 'ap.log'), O, ((P, 'MANIFEST'),))
    assert leidos == []


def test_camino_feliz_con_freeze_commiteado(tmp_path):
    t = str(tmp_path); P = os.path.join(t, 'r'); O = os.path.join(t, 'o'); G = os.path.join(t, 'g'); os.makedirs(P); os.makedirs(G)
    open(os.path.join(P, 'x_2026-11-29.bin'), 'wb').write(b'a'); M.escribe('2026-11-29', P, O)
    json.dump({'s1': {'id': '10', 'des': 'YES'}, 's2': {'id': '11', 'des': 'NO'}}, open(os.path.join(G, 'gmap_2026-11-29.json'), 'w'))
    fz = os.path.join(t, 'FREEZE.json'); open(fz, 'w').write('{}'); env = dict(os.environ, GIT_AUTHOR_NAME='t', GIT_AUTHOR_EMAIL='t@t', GIT_COMMITTER_NAME='t', GIT_COMMITTER_EMAIL='t@t')
    subprocess.run(['git', 'init', '-q', t], check=True); subprocess.run(['git', '-C', t, 'add', 'FREEZE.json'], check=True); subprocess.run(['git', '-C', t, 'commit', '-qm', 'f'], check=True, env=env)
    out, cob = U.abre_y_une({'v': fills()}, ['2026-11-29'], fz, os.path.join(t, 'ap.log'), O, ((P, 'MANIFEST'),), G)
    assert out['v'].gana.iloc[0] == 1.0 and cob['v']['2026-11-29']['n_sin_desenlace'] == 1 and os.path.exists(os.path.join(t, 'ap.log'))
