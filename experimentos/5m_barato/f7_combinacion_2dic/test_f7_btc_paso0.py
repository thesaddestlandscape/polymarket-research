"""test_f7_btc_paso0.py -- PASO 0 BTC: guardas de moneda fail-closed, generador PRE propio, wrapper BLOQUEADO sin cinta/ordenes BTC. Ligero (fixtures + 2 lecturas de ficheros reales de solo lectura). Scratch en datalogs, nunca /tmp.
Ejecutar: python3 -B -m pytest -q test_f7_btc_paso0.py --basetemp=<datalogs>/f7btc/pytest_scratch/bt"""
import os
import subprocess
import sys

import numpy as np
import pandas as pd
import pytest

AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.dont_write_bytecode = True
import f7_btc_paso0 as G0  # noqa: E402
import f7_btc_pre_gen as GEN  # noqa: E402

TB = {'tb1', 'tb2'}; TA = {'te1', 'ts1'}
D = '2026-11-25'


def tape(tokens):
    n = len(tokens)
    return pd.DataFrame(dict(token_id=tokens, price=[0.1] * n, sh=[5.0] * n, side=[0] * n, t_ws_ms=list(range(n)), src=['tx_ws'] * n, tx=[f'x{i}' for i in range(n)], log_index=[0] * n, maker=['m'] * n, ts_est=[1.0] * n))


def test_tape_btc_ok_y_ajena_o_vacia_falla():
    assert G0.exige_tape_btc(tape(['tb1', 'tb2'] * 50), TB, TA)['filas_ajenas'] == 0
    with pytest.raises(SystemExit) as e: G0.exige_tape_btc(tape(['tb1', 'te1']), TB, TA)          # una fila de ETH basta
    assert e.value.code == 4
    with pytest.raises(SystemExit): G0.exige_tape_btc(tape([]), TB, TA)
    with pytest.raises(SystemExit): G0.exige_tape_btc(tape(['zz'] * 10), TB, set())              # ni BTC ni conocido: moneda/dia equivocados
    with pytest.raises(SystemExit): G0.exige_tape_btc(tape(['tb1']).drop(columns=['tx']), TB, TA)


def ordenes(coins, toks):
    return pd.DataFrame(dict(coin=coins, token=toks, L=[0.1] * len(coins), t_arr=[1] * len(coins), t_end=[2] * len(coins)))


def test_ordenes_solo_btc():
    assert G0.exige_ordenes_btc(ordenes(['btc', 'BTC'], ['tb1', 'tb2']), TB)['ordenes'] == 2
    for R in (ordenes(['btc', 'eth'], ['tb1', 'tb2']), ordenes(['btc'], ['te1']), ordenes([], [])):
        with pytest.raises(SystemExit) as e: G0.exige_ordenes_btc(R, TB)
        assert e.value.code == 4


def test_npz_clases_eventos_ruta():
    G0.exige_npz_btc(pd.DataFrame(dict(act=['BTC', 'BTC'])))
    with pytest.raises(SystemExit): G0.exige_npz_btc(pd.DataFrame(dict(act=['BTC', 'ETH'])))
    G0.exige_clases_btc({('btc', 1): 'lo'})
    with pytest.raises(SystemExit): G0.exige_clases_btc({('btc', 1): 'lo', ('eth', 2): 'hi'})
    G0.exige_eventos_btc(pd.DataFrame(dict(coin=['BTC'])))
    with pytest.raises(SystemExit): G0.exige_eventos_btc(pd.DataFrame(dict(coin=['BTC', 'SOL'])))
    for ajena in (G0.CINTA_AJENA + f'tape_{D}.pkl', '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/cierre_29nov/motor/ordenes_K6_base_%s.pkl' % D, G0.SA_AJENO + f'ms2_{D}.npz'):
        with pytest.raises(SystemExit): G0.exige_ruta_btc(ajena)
    G0.exige_ruta_btc(G0.CINTA_AJENA + f'tape_btc_{D}.pkl'); G0.exige_ruta_btc(G0.CINTA_BTC + f'tape_btc_{D}.pkl')


def test_pre_original_lee_entradas_ajenas_y_el_nuevo_no():
    """DEMUESTRA el riesgo: el PRE original (btc_pipe/r1, r5) referencia ordenes/cinta de ETH-SOL-XRP; el generado no."""
    a = G0.audita_original()
    assert 'r1_ref_ms2.py' in a and 'r5_l2_v2.py' in a
    rep = GEN.genera(dry=True)
    assert set(rep) == {'r1_ref_ms2_btc.py', 'r5_l2_v2_btc.py'}
    GEN.genera(dry=False)
    for f in rep:
        s = open(GEN.OUTC + f).read()
        assert 'cierre_29nov/motor' not in s and 'cierre_29nov/cinta' not in s and "f'tape_{d}.pkl'" not in s and "'ETH'" not in s
        assert 'G0.exige_tape_btc' in s and 'G0.exige_eventos_btc' in s
    r1 = open(GEN.OUTC + 'r1_ref_ms2_btc.py').read()
    assert r1.index('G0.exige_ordenes_btc(R, TOKS_BTC)') < r1.index("R['k'] = R.token.map(tokidx)")      # la guarda va ANTES de usar las ordenes
    assert GEN.ORD in r1 and 'ordenes_K6_base' in r1


def test_generador_falla_si_btc_pipe_cambia(tmp_path):
    bp = str(tmp_path) + '/'
    for f in ('r1_ref_ms2.py', 'r5_l2_v2.py'): open(bp + f, 'w').write(open(G0.BP + f).read())
    open(bp + 'r5_l2_v2.py', 'a').write("\nE = pd.read_pickle(H + f'r1_ev_{d}.pkl')\n")     # un patron aparece 2 veces => error explicito, no sustitucion silenciosa
    with pytest.raises(SystemExit): GEN.genera(dry=True, bp=bp)


def test_datos_reales_ajenos_rechazados_y_btc_aceptado():
    """Ficheros REALES (solo lectura): ordenes y cinta de ETH/SOL/XRP del 25-N son rechazadas; la cinta BTC del 25-N es aceptada."""
    mo = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/cierre_29nov/motor/ordenes_K6_base_%s.pkl' % D
    tb = G0.toks_btc_5m(D)
    if os.path.exists(mo):
        with pytest.raises(SystemExit): G0.exige_ordenes_btc(pd.read_pickle(mo), tb)
    ta = G0.CINTA_AJENA + f'tape_{D}.pkl'
    if os.path.exists(ta):
        T = pd.read_pickle(ta)
        with pytest.raises(SystemExit): G0.exige_tape_btc(T, tb, G0.toks_ajenos_5m(D))
        del T
    tbtc = G0.CINTA_AJENA + f'tape_btc_{D}.pkl'
    if os.path.exists(tbtc):
        assert G0.exige_tape_btc(pd.read_pickle(tbtc), tb, G0.toks_ajenos_5m(D))['filas_ajenas'] == 0


def test_wrapper_bloquea_sin_cinta_o_sin_ordenes(tmp_path):
    env = dict(os.environ, F7_BTC_ROOT=str(tmp_path), F7_CP='/bin/false')
    r = subprocess.run(['bash', os.path.join(AQUI, 'run_btc_pre_f7.sh'), '2026-11-16'], env=env, capture_output=True, text=True, timeout=120)
    assert r.returncode == 4 and 'BLOCKED' in r.stdout
    assert (tmp_path / 'pre' / 'BLOCKED_2026-11-16').exists()
    # con cinta BTC valida (real, solo lectura, enlazada) pero SIN ordenes BTC propias => BLOCKED por ordenes, no usa las de ETH
    (tmp_path / 'cinta_btc').mkdir()
    for f in (f'tape_btc_{D}.pkl', f'cinta_manifest_{D}.json'): os.symlink(G0.CINTA_AJENA + f, str(tmp_path / 'cinta_btc' / f))
    r = subprocess.run(['bash', os.path.join(AQUI, 'run_btc_pre_f7.sh'), D], env=env, capture_output=True, text=True, timeout=300)
    assert r.returncode == 4 and 'falta' in r.stdout and 'ordenes_K6_base' in r.stdout and 'NO se usan las de ETH/SOL/XRP' in r.stdout


def test_lanzadores_sintaxis_y_encadenado():
    for f in ('run_btc_pre_f7.sh', 'lanza_f7_btc_paso0.sh', 'lanza_f7_btc.sh', 'r5b_extrae_btc.sh'):
        assert subprocess.run(['bash', '-n', os.path.join(AQUI, f)]).returncode == 0
    s = open(os.path.join(AQUI, 'lanza_f7_btc.sh')).read()
    assert s.index('FIN_BC') < s.index('lanza_f7_btc_paso0.sh') < s.index('f7_btc_verifica_datos.py')       # BTC espera FIN_BC, luego PASO 0 COMPLETE, luego datos/T0/T1
    p = open(os.path.join(AQUI, 'lanza_f7_btc_paso0.sh')).read()
    assert 'FIN_BC' in p and 'cron_pesado' in p.lower() or '$CP' in p


def test_r5b_dedup_por_pid_y_keep():
    s = open(os.path.join(AQUI, 'r5b_extrae_btc.sh')).read()
    assert 'keep_libro5_ms_prot_permanente' in s and "sub(/\\.csv\\.(gz|zst)$/" in s and "/\\.zst$/)?0:1" in s and 'PIPESTATUS' in s and 'exit 5' in s     # dedup por pid, dir keep, rc del descompresor
    assert 'ms2ref/btc_pipe' in s and "ms2ref\n" not in s


# ---------------------------------------------------------------- ENMIENDA A: mascara de horas malas (fail-closed)
def test_mascara_formato_y_regla_del_motor():
    assert G0.mascara_de(['2026-11-16 08:00:00+00:00', '2026-11-16 00:00:00+00:00']) == [['2026-11-16', 0], ['2026-11-16', 8]]
    bad = [['2026-11-16', 8]]
    import calendar
    fin = calendar.timegm((2026, 11, 16, 8, 2, 0))                         # t0 = 07:57 (hora 7), fin = 08:02 (hora 8) => cae en la mascara por la hora de fin
    assert G0._mercado_en_mascara(fin, bad)
    assert G0._mercado_en_mascara(calendar.timegm((2026, 11, 16, 8, 30, 0)), bad)
    assert not G0._mercado_en_mascara(calendar.timegm((2026, 11, 16, 9, 10, 0)), bad)       # t0 09:05 y fin 09:10: fuera
    assert G0._mercado_en_mascara(calendar.timegm((2026, 11, 16, 9, 2, 0)), bad)             # t0 = 08:57 (hora 8): dentro por la hora de apertura
    assert not G0._mercado_en_mascara(fin, [])


def test_bad_motor_une_cinta_y_mascara_y_es_fichero_real(tmp_path):
    c = str(tmp_path) + '/'
    open(c + 'bad_2026-11-16.json', 'w').write('{"bad": [["2026-11-16", 3]]}')
    open(c + 'mascara_horas_2026-11-16.json', 'w').write('{"bad": [["2026-11-16", 0], ["2026-11-16", 8]]}')
    assert G0.bad_motor('2026-11-16', c) == [('2026-11-16', 0), ('2026-11-16', 3), ('2026-11-16', 8)]
    dst = str(tmp_path / 'm' / 'bad_2026-11-16.json'); os.makedirs(os.path.dirname(dst)); os.symlink('/dev/null', dst)
    G0.instala_bad_motor('2026-11-16', dst, c)
    assert not os.path.islink(dst)
    import json
    assert {tuple(x) for x in json.load(open(dst))['bad']} == {('2026-11-16', 0), ('2026-11-16', 3), ('2026-11-16', 8)}    # lo que lee engine.sane: {tuple(x) for x in bad}


def test_bad_motor_sin_mascara_y_sin_bad_falla(tmp_path):
    c = str(tmp_path) + '/'
    with pytest.raises(SystemExit):
        G0.bad_motor('2026-11-25', c)                                                    # sin bad_DIA.json de la cinta: CoinError (rc 4), nunca lista vacia silenciosa
    open(c + 'bad_2026-11-25.json', 'w').write('{"bad": []}')
    assert G0.bad_motor('2026-11-25', c) == []


def test_enmienda_a_umbrales_y_sello_incluye_enmienda():
    assert G0.UMBRAL_TX_WS_MASCARA == 0.99 and G0.UMBRAL_TX_WS == 0.995 and G0.MASCARA_MAX_HORAS == 4
    import f7_btc_sello as SE
    assert SE.verifica()[0], SE.verifica()
    import json
    assert json.load(open(SE.REGLA))['enmienda_a']['sha256'] == SE.sha(SE.ENMIENDA_A)
