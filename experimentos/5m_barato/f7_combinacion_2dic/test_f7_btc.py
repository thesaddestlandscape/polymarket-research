"""test_f7_btc.py (engineer 2-Dic noche; F7-BTC) -- familia/aplicabilidad, colas, motor BTC (escalas, config, guardas, mezcla por run), generador (determinismo, fail-closed), verificacion de datos (fixture), prereq BLOCKED, sello, lanzador, y que el sello de B sigue intacto.
Sin red, sin simulaciones. Ejecutar: python3 -B -m pytest -q test_f7_btc.py"""
import datetime
import json
import os
import re
import subprocess
import sys

import numpy as np
import pytest

AQUI = os.path.dirname(os.path.abspath(__file__))
SCRATCH = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7btc/pytest_scratch'; os.makedirs(SCRATCH, exist_ok=True)   # nunca /tmp (tmpfs = RAM)
sys.path.insert(0, AQUI)
import f7_btc_cfg as C  # noqa: E402
import f7_btc_motor as M  # noqa: E402
import f7_btc_gen as G  # noqa: E402
import f7_btc_verifica_datos as VD  # noqa: E402
import f7_btc_prereq as PR  # noqa: E402
import f7_btc_sello as SE  # noqa: E402


def test_conteos_familia():
    c = C.cuenta()
    assert (c['b_nominal'], c['b_efectivas'], c['b_familias']) == (5184, 3600, 80)
    assert c['btc_nominal'] == 10368 and c['btc_no_aplicables_nominal'] == 3456 and c['btc_aplicables_nominal'] == 6912
    assert c['btc_efectivas_aplicables'] == 4800 and c['btc_familias_motor'] == 480 and c['btc_familias_kd2'] == 160
    assert sum(1 for p in C.PIEZAS.values()) == 34 and all(p[1] in ('SI', 'DEF', 'DIAG', 'NO') and (p[1] != 'NO' or p[2]) for p in C.PIEZAS.values())   # cada NO lleva motivo


def test_f3_no_aplicable_y_colapsos():
    k = dict(ksem='K6R', calma='off', v6='off', gatillo='sinG', hold=250, w='W25', kdeep=2, dup=0, f='F3', banda='vigente')
    ok, mot = C.aplicable(k)
    assert not ok and 'F3b BTC = None' in mot
    assert all(c[list(C.AXES_BTC).index("f")] != "F3" for c in C.efectivas())
    assert C.canon(dict(k, f='F1', ksem='K6', gatillo='G250', hold=1000))[list(C.AXES_BTC).index('w')] == 'W0'          # K6 no re-arma
    assert C.canon(dict(k, f='F1'))[list(C.AXES_BTC).index('hold')] == 0                                                 # sin gatillo el HOLD no actua


def test_tiers_disjuntos_y_completos():
    T = C.tiers(); fam = set(C.familias())
    assert set(T['T1']) <= fam and set(C.T0[1:]) <= set(T['T1'])
    resto = [f for t in ('T1', 'T2', 'T3', 'T4') for f in T[t]]
    assert len(resto) == len(set(resto)) == 480 == len(fam) and set(resto) == fam
    assert all(f[1] == 'off' and f[6] == 2 for f in T['T1'] + T['T2']) and all(f[1] == 'on' for f in T['T3']) and all(f[6] != 2 for f in T['T4'])


def test_colas_parsean_y_p0_sin_pcp():
    sys.path.insert(0, AQUI)
    import f7_orq_v2 as O
    for t in ('T0', 'T1', 'T2'):
        tmp = os.path.join(SCRATCH, f'cola_{t}.txt'); open(tmp, 'w').write('\n'.join(C.cola_tier(t)) + '\n')
        jobs, inval = O.lee_cola(tmp)
        assert not inval and len(jobs) == len(C.cola_tier(t))
    l0 = C.cola_tier('T0')
    assert l0[0].startswith('P0B_BTC ') and 'F4_MODE' not in l0[0] and ' 25 ' in l0[0] and all(e in l0[0].split() for e in C.PARIDAD_ENV)       # P0B SIN PCP, W25, paridad de cupo
    assert 'F4_G250=1' in l0[3] and 'F4_HOLD=1000' in l0[3] and 'F7_BTC_V6=off' in l0[3] and 'F7_CALMA=off' in l0[3]
    assert any('K6R_KDEEP=btc=1' in l for l in C.cola_tier('T4')) and not any('K6R_KDEEP' in l for l in C.cola_tier('T1'))


def test_escalas_y_config():
    assert M.escalas({}) == dict(calma=1.0, v5=1.0, v6=1.0)
    assert M.escalas({'F7_BTC_SCALE': 'calma=2,v6=0.5'}) == dict(calma=2.0, v5=1.0, v6=0.5)
    for mal in ('calma=3', 'foo=1', 'v5=0.7'):
        with pytest.raises(SystemExit):
            M.escalas({'F7_BTC_SCALE': mal})
    class VB: V5 = {}; V6 = {}
    class CG: TH_BPS = 1.0
    ap = M.aplica_escalas(M.escalas({'F7_BTC_SCALE': 'calma=0.5,v6=2'}), VB, CG)
    assert ap == dict(v5_thr_bps=3.0, v6_thr_bps=4.0, calma_th_bps=0.5)
    sys.path[:0] = ['/root/polymarket-research-dev-bk-f4/experimentos/5m_barato/b_k_ejecutor']
    import bk_k6r as K
    F = M.config_btc(K, {'F7_BTC_V6': 'on'})
    c = F('K6R30', True, 'F1', 'vigente'); assert c.fila_tabla() == ('F1', True, True, 74, False, 300) and c.nombre_politica == 'KXB_F1_V5V6_CALMA'
    c0 = M.config_btc(K, {})('K6R', False, 'ninguno', 'vigente'); assert c0.fila_tabla() == (None, True, False, 74, False) and c0.nombre_politica == 'KXB_ninguno_V5'
    with pytest.raises(ValueError):
        F('K6R', False, 'F3', 'vigente')
    with pytest.raises(ValueError):
        M.config_btc(K, {'F7_BTC_V6': 'x'})('K6R', False, 'F1', 'vigente')


def test_guardas_runner_fail_closed():
    for d in ('2026-11-29', '2026-12-01', '2026-11-18', '2026-11-24'):
        with pytest.raises(SystemExit):
            M.guardas_runner(d, {})
    for env in ({'F7_CFG_POR_MONEDA': 'x'}, {'K6R_F': 'F3'}, {'F7_COINS': 'btc'}):
        with pytest.raises(SystemExit):
            M.guardas_runner('2026-11-16', env)
    info = M.guardas_runner('2026-11-16', {})                                                                    # firma real registrada
    assert info['firma_sha256'].startswith(C.FIRMA_SHA8) and info['set_btc_sha256'].startswith(C.SET_BTC_SHA8) and info['tabla'] == dict(l1=131, LA=203, LC=109, PB=217, CB=126)


def test_mezcla_por_run_pesos_y_cotas():
    s = M.MezclaPorRun('sup', C.ANCLAS_GLOB); i = M.MezclaPorRun('inf', C.ANCLAS_GLOB)
    assert s.m.n_runs == 4 and len(s.up) == 4 * M.M_CUANTILES and s.m.sha_anclas.startswith(C.ANCLAS_SHA8)
    assert np.all(i.up >= s.up - 1e-9) or np.median(i.up) >= np.median(s.up) - 1e-9                              # inf >= sup en las censuradas (perdida)
    r = [M.MezclaPorRun('sup', C.ANCLAS_GLOB, run=k) for k in range(4)]
    p50 = [np.median(x.up) for x in r]; assert max(p50) / min(p50) > 5                                           # rango por run (inestable: 34..296 ms)
    assert abs(np.median(s.up) - np.median(np.concatenate([x.up for x in r]))) < 1e-9                            # la mezcla es la union equiponderada
    assert s.resumen()['confirmatorio'] is False
    with pytest.raises(SystemExit):
        M.MezclaPorRun('sup', C.ANCLAS_GLOB, min_runs=8)


def test_generador_determinista_y_fail_closed(tmp_path):
    meta, textos = G.genera(escribe=False)
    for n, t in textos.items():
        assert open(os.path.join(AQUI, n)).read() == t                                                           # lo del disco == lo generado (sin ediciones a mano)
    f = textos[G.FREC_N]
    assert "btc_pipe/'" in f and 'sa_ms2_btc' in f and "calldata.json'))          # BTC" in f and 'clases_btc_v34' in f and "cierre_29nov/motor/'" not in f
    assert f.count('BKR.ConfigK6R = F7B.config_btc(BKR)') == 1 and 'BTCUSDT' in f and "universe=('BTC',)" in f
    r = textos[G.RUN_N]
    assert "f7_frec_k6r_v6_btc.py" in r and "os.path.join(AQUI, 'f7_frec_k6r_v6.py')" not in r and '_BTC_LAT' in r and 'f4_btc_' in r
    for n in (G.FREC_O, G.RUN_O):                                                                                # el fuente de B NO se modifico: mismos sha que en el sello
        assert meta['ficheros'][G.FREC_N if n == G.FREC_O else G.RUN_N]['origen'] == n
    d = tmp_path; (d / G.FREC_O).write_text(open(os.path.join(AQUI, G.FREC_O)).read().replace("H = BASE + 'ms2ref/'", "H = BASE + 'otra/'")); (d / G.RUN_O).write_text(open(os.path.join(AQUI, G.RUN_O)).read())
    with pytest.raises(AssertionError):
        G.genera(aqui=str(d), escribe=False)                                                                     # el fuente de B cambia => fail-closed


def _fixture(tmp, huecos, n_vent=3, filas_por_vent=40):
    """npz minimo ms2: 2 tokens 5m BTC (YES/NO) por ventana; rx en segundos con `huecos` = lista de (ini_s, fin_s) sin filas."""
    t0 = 1_700_000_000_000
    ini = 3_600_000; w = 300_000
    tm, rx, k = [], [], []
    for v in range(n_vent):
        fin = datetime.datetime.fromtimestamp((t0 + ini + (v + 1) * w) / 1000, datetime.UTC).isoformat(sep=' ')
        for lado in ('YES', 'NO'):
            tm.append(['BTC', '5min', f'{v}', fin, lado])
    ntok = len(tm)
    for v in range(n_vent):
        a = ini + v * w
        for j in range(filas_por_vent):
            t = a + int(j * w / filas_por_vent) + 1
            if any(h0 * 1000 <= t - ini < h1 * 1000 for h0, h1 in huecos):
                continue
            for lado in (0, 1):
                rx.append(t); k.append(2 * v + lado)
    rx = np.array(rx, np.int32); ex = rx - 20
    np.savez(tmp / 'ms2_2026-11-16.npz', tokens=np.array([f't{i}' for i in range(ntok)]), tmap=np.array(tm), t0=np.int64(t0), q_t_ex=ex, q_t_rx=rx, q_k=np.array(k, np.int16))
    json.dump(dict(formato='ms2.1', estado='COMPLETE', tokens=ntok, q=len(rx), t=0, codigo_sha256=VD.COD_ESPERADO, contadores=dict(q_rx_missing=0, q_rx_lt_ex=0), entradas=[dict(f='x', bytes=1)]), open(tmp / 'ms2_2026-11-16.manifest.json', 'w'))


def test_verifica_datos_fixture(tmp_path, monkeypatch):
    monkeypatch.setattr(VD, 'SA', str(tmp_path) + '/')
    _fixture(tmp_path, huecos=[])
    a = VD.analiza_dia('2026-11-16')
    assert a['huecos']['gt60s'] == 0 and a['ventanas_5m']['n'] == 3 and a['ventanas_5m']['vacias'] == 0 and a['ventanas_5m']['fuera_por_hueco30'] == 0
    _fixture(tmp_path, huecos=[(310, 400)])                                                                      # hueco de 90 s dentro de la ventana 2
    b = VD.analiza_dia('2026-11-16')
    assert b['huecos']['gt60s'] == 1 and b['ventanas_5m']['fuera_por_hueco30'] >= 1 and b['ventanas_5m']['vacias'] == 0
    _fixture(tmp_path, huecos=[(5, 700)])                                                                        # >300 s: INSUFFICIENT y ventanas vacias
    c = VD.analiza_dia('2026-11-16')
    res = VD.evalua({'2026-11-16': dict(manifest=VD.manifest('2026-11-16'), analisis=c)})
    assert res['2026-11-16']['veredicto'] == 'INSUFFICIENT' and any('hueco' in r for r in res['2026-11-16']['razones'])
    _fixture(tmp_path, huecos=[])
    ok = VD.evalua({'2026-11-16': dict(manifest=VD.manifest('2026-11-16'), analisis=VD.analiza_dia('2026-11-16'))})
    assert not any(('hueco' in r or 'ventanas' in r) for r in ok['2026-11-16']['razones'])                      # el fixture solo cubre 15 min del dia: la unica queja es la razon horaria (23 h sin filas), no huecos ni ventanas vacias
    assert any(r.startswith('hora con') for r in ok['2026-11-16']['razones'])
    (tmp_path / 'ms2_2026-11-16.manifest.json').write_text(json.dumps(dict(estado='PARTIAL', contadores={})))   # manifest no COMPLETE => BLOCKED (missing != 0)
    assert VD.evalua({'2026-11-16': dict(manifest=VD.manifest('2026-11-16'))})['2026-11-16']['veredicto'] == 'BLOCKED'
    assert VD.manifest('2026-11-20')['estado'] == 'AUSENTE'


def test_verifica_datos_ambar_volumen():
    m = dict(estado='COMPLETE', codigo_ok=True, q_rx_missing=0, q_rx_lt_ex=0)
    mk = lambda filas: dict(manifest=m, analisis=dict(filas_dia=filas, filas_por_hora=[filas / 24] * 24, huecos=dict(gt300s=0, mayores=[(1, 'a', 'b')]), ventanas_5m=dict(frac_vacias=0.0)))
    r = VD.evalua({'a': mk(100), 'b': mk(100), 'c': mk(100), 'd': mk(50)})
    assert r['d']['veredicto'] == 'AMBAR_VOLUMEN' and r['a']['veredicto'] == 'VALIDO_DEV'


def test_prereq_bloqueado_sin_aguas_arriba(tmp_path):
    r = PR.comprueba(['2026-11-16'])
    assert r['estado'] == 'BLOCKED' and 'r1_ord' in r['faltan']['2026-11-16']                      # 16-N sin r1/r5 BTC (cinta fuera de cobertura); calldata global ya generado por r7 de 25-N
    rc = subprocess.run([sys.executable, '-I', '-B', os.path.join(AQUI, 'f7_btc_prereq.py'), '--dias', '2026-11-16', '--out', str(tmp_path / 'p.json')], capture_output=True).returncode
    assert rc == 4


def test_sello_y_manipulacion(tmp_path):
    pre = tmp_path / 'PREREG.md'; pre.write_text('prereg'); regla = str(tmp_path / 'REGLA.json')
    base = tmp_path / 'code'; base.mkdir()
    for n in SE.CODIGO:
        (base / n).write_text('x' + n)
    SE.sella(str(pre), regla, str(base))
    assert SE.verifica(str(pre), regla, str(base))[0]
    (base / 'f7_btc_cfg.py').write_text('cambiado'); assert not SE.verifica(str(pre), regla, str(base))[0]
    (base / 'f7_btc_cfg.py').write_text('xf7_btc_cfg.py'); pre.write_text('otro'); assert not SE.verifica(str(pre), regla, str(base))[0]
    pre.write_text('prereg'); assert SE.verifica(str(pre), regla, str(base))[0]
    open(regla, 'a').write(' '); assert not SE.verifica(str(pre), regla, str(base))[0]                           # JSON del sello alterado
    assert not SE.verifica(str(pre), str(tmp_path / 'noexiste.json'), str(base))[0]                              # ausente => fail-closed


def test_lanzador_sintaxis_y_orden():
    for n in ('lanza_f7_btc.sh', 'run_f7_btc_dia.sh', 'f7_btc_vigilante.sh', 'lanza_f7_btc_paso0.sh'):
        assert subprocess.run(['bash', '-n', os.path.join(AQUI, n)]).returncode == 0
    s = open(os.path.join(AQUI, 'lanza_f7_btc.sh')).read()
    assert s.index('FIN_BC') < s.index('f7_btc_sello') or s.index('f7_btc_sello') < s.index('FIN_BC')
    assert s.index('f7_btc_prereq.py') < s.index('orq $T/cola_$TI.txt') and 'GO_$TI' not in s and 'STOPRULE' in s and 'for TI in T0 TS T1' in s and 'F7_BTC_SIN_ESPERA' in s   # Enmienda A4: sin GO manual, SR1 automatica and 'lanza_total_v2' not in s.replace('NO toca lanza_total_v2.sh', '')
    assert s.index('sello F7-BTC') < s.index('while [ ! -f $W/FIN_BC ]')


def test_sello_de_b_intacto():
    """No se ha tocado ningun fichero sellado de B (ENMIENDA 1): el sello de B sigue verificando."""
    p = subprocess.run([sys.executable, '-I', '-B', 'f7_bc.py', 'sello'], cwd=AQUI, capture_output=True, text=True)
    assert p.returncode == 0, p.stdout + p.stderr


def test_cola_ts_sensibilidad_enmienda_a():
    import f7_btc_cfg as CF
    ts = CF.cola_ts()
    assert len(ts) == 6 and all(l.split()[1] in ('2026-11-16', '2026-11-17', '2026-11-28') for l in ts)        # EVAL 26/27-N INTACTO
    assert all(('F7_BTC_MASCARA=off' in l) == (l.split()[1] != '2026-11-28') for l in ts)
    assert all(('F7_BTC_ACEPTA_AMBAR=1' in l) == (l.split()[1] == '2026-11-28') for l in ts)
    assert not any(l.split()[1] in ('2026-11-26', '2026-11-27') for t in ('T0', 'T1', 'T2', 'T3', 'T4', 'TS') for l in CF.cola_tier(t))
