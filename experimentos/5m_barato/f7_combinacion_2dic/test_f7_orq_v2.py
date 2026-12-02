#!/usr/bin/env python3
"""Tests E-6 (orquestador F7 tanda2 + ventana + guarda dentro del cerrojo). Sin motor ni datos reales: runners sinteticos en tmp. pytest -q test_f7_orq_v2.py (<30 s, <200 MB)."""
import json
import os
import stat
import subprocess
import sys
import textwrap

import pytest

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import f7_orq_v2 as O  # noqa: E402
import f7_ventana as V  # noqa: E402

D = '2026-11-16'


# ------------------------------------------------------------ ventana
def test_ventana_puertas_y_duracion(monkeypatch):
    monkeypatch.setattr(V, 'FLAG_NOCHE', '/nonexistent/NOCHE_ABIERTA')   # 2-Dic: la bandera real NOCHE_ABIERTA abre la noche; el test fija el caso cerrado
    assert not V.libre(1503, 0) and V.espera_s(1503, 6) == 28 * 60            # 15:03 -> espera a 15:31
    assert V.libre(1445, 6) and not V.libre(1453, 6)                           # un job de 6 min a las 14:53 pisaria la puerta 14:58
    assert not V.libre(1100, 0) and not V.libre(1058, 0) and V.libre(1131, 0) and V.libre(1050, 6) and not V.libre(1053, 6)
    assert not V.libre(600, 0) and not V.libre(914, 0) and V.libre(915, 0) and not V.libre(555, 6)
    assert not V.libre(2150, 0) and not V.libre(2355, 0) and not V.libre(0, 0) and not V.libre(229, 0) and V.libre(230, 0) and not V.libre(2145, 6)


def test_ventana_cli_rc75():
    env = dict(os.environ, F7_HHMM_FAKE='1503')
    r = subprocess.run([sys.executable, '-I', '-B', os.path.join(AQUI, 'f7_ventana.py'), '--dur', '6', '--espera'], env=env, capture_output=True, text=True)
    assert r.returncode == 75 and 'ESPERA_S=1680' in r.stdout
    r = subprocess.run([sys.executable, '-I', '-B', os.path.join(AQUI, 'f7_ventana.py'), '--dur', '6'], env=dict(os.environ, F7_HHMM_FAKE='1200'))
    assert r.returncode == 0


# ------------------------------------------------------------ run_f7_dia_v2.sh (cadena real con sustitutos)
def _stub_runner(tmp, modo='ok'):
    p = tmp / f'stub_runner_{modo}.py'
    if p.exists():
        return p
    p.write_text(textwrap.dedent(f'''
        import os, sys
        d = sys.argv[1]; out = os.environ['FREC_OUT_ROOT']; modo = {modo!r}
        open(os.environ['STUB_CONTADOR'], 'a').write('x\\n')
        if modo == 'blocked': print('BLOCKED: hora 1500 dentro de ventana prohibida 1500-1530'); sys.exit(1)
        if modo == 'falla': print('Traceback: boom'); sys.exit(1)
        os.makedirs(out + 'cel_inf', exist_ok=True); open(out + f'cel_inf/frec_{{d}}.json', 'w').write('{{"ok":1}}')
    '''))
    return p


def _cp_stub(tmp, nuevo_hhmm=None):
    p = tmp / 'cp_stub.sh'
    p.write_text('#!/bin/bash\n' + (f'export F7_HHMM_FAKE={nuevo_hhmm}\n' if nuevo_hhmm else '') + 'exec "$@"\n'); p.chmod(p.stat().st_mode | stat.S_IEXEC)
    return p


def _corre_dia(tmp, hhmm, modo='ok', cp_hhmm=None, celda='CELDA_T'):
    cont = tmp / 'cont.txt'; cont.write_text('')
    env = dict(os.environ, F7_HHMM_FAKE=str(hhmm), F7_F4_ROOT=str(tmp / 'f4'), F7_CP=str(_cp_stub(tmp, cp_hhmm)), F7_RUNNER=str(_stub_runner(tmp, modo)), F7_FREC=str(_stub_runner(tmp, modo)),
               F7_LOCK=str(tmp / 'lock'), STUB_CONTADOR=str(cont), F7_EST_MIN='6')
    r = subprocess.run(['bash', os.path.join(AQUI, 'run_f7_dia_v2.sh'), celda, D, '0', 'F7_KSEM=K6R'], env=env, capture_output=True, text=True, timeout=60)
    return r, len(cont.read_text().split())


def test_a_las_1503_no_encola_ni_falla(tmp_path):
    r, n = _corre_dia(tmp_path, 1503)
    assert r.returncode == 75 and n == 0, r.stdout + r.stderr                  # espera: NO es fallo (rc 1), no corre el motor


def test_ventana_vuelve_a_comprobarse_dentro_del_cerrojo(tmp_path):
    r, n = _corre_dia(tmp_path, 1445, cp_hhmm=1503)                            # pre-check ok a las 14:45; la cola/flock arrastra el arranque a las 15:03
    assert r.returncode == 75 and n == 0 and 'GUARDA-DENTRO' in (tmp_path / 'f4/f7/logs' / f'CELDA_T_{D}.log').read_text()


def test_camino_feliz_e_idempotente(tmp_path):
    r, n = _corre_dia(tmp_path, 1200)
    assert r.returncode == 0 and n == 1, r.stdout + r.stderr
    r, n2 = _corre_dia(tmp_path, 1200)                                          # 2.a vez: 'ya hecho' (fichero fresco), el motor no se vuelve a lanzar (cont se reinicia a 0 en el helper)
    assert r.returncode == 0 and n2 == 0 and 'ya hecho' in r.stdout


def test_blocked_del_motor_no_gasta_intento_y_fallo_real_si(tmp_path):
    r, n = _corre_dia(tmp_path, 1200, modo='blocked', celda='CB')
    assert r.returncode == 75 and n == 1
    r, n = _corre_dia(tmp_path, 1200, modo='falla', celda='CF')
    assert r.returncode == 1 and n == 1


def test_dia_fuera_de_dev_eval_rechazado(tmp_path):
    env = dict(os.environ, F7_F4_ROOT=str(tmp_path / 'f4'))
    r = subprocess.run(['bash', os.path.join(AQUI, 'run_f7_dia_v2.sh'), 'X', '2026-11-29', '0'], env=env, capture_output=True, text=True)
    assert r.returncode == 4


# ------------------------------------------------------------ orquestador (runner sintetico controlable)
def _fake_runner(tmp):
    """Runner falso: estado por (celda,dia) en tmp/fake/. Control: fichero tmp/ctl_<celda>: 'rc75:N' (N veces 75 y luego ok), 'falla' (rc 1), vacio = ok. Hecho = fichero done_<celda>_<dia> (fast-path 'ya hecho')."""
    (tmp / 'fake').mkdir(exist_ok=True)
    p = tmp / 'fake_runner.sh'
    p.write_text(textwrap.dedent(f'''\
        #!/bin/bash
        C=$1; D=$2; F={tmp}/fake
        echo "$C $D" >> $F/llamadas.txt
        [ -f $F/done_${{C}}_$D ] && {{ echo ya hecho >> $F/verifs.txt; exit 0; }}
        ctl=$(cat {tmp}/ctl_$C 2>/dev/null)
        case "$ctl" in
          rc75:*) n=${{ctl#rc75:}}; c=$(cat $F/c75_$C 2>/dev/null || echo 0); if [ $c -lt $n ]; then echo $((c+1)) > $F/c75_$C; exit 75; fi;;
          falla) echo "$C $D" >> $F/sims_fallidas.txt; exit 1;;
        esac
        echo "$C $D" >> $F/sims.txt; touch $F/done_${{C}}_$D; exit 0
    ''')); p.chmod(p.stat().st_mode | stat.S_IEXEC)
    return p


def _lineas(p):
    return [l for l in open(p).read().split('\n') if l.strip()] if os.path.exists(p) else []


def _orq(tmp, cola_txt, runner, extra=(), plazo='2099-01-01T00:00:00Z', hhmm='1200'):
    (tmp / 'cola.txt').write_text(cola_txt)
    os.environ['F7_HHMM_FAKE'] = hhmm
    return O.main(['--cola', str(tmp / 'cola.txt'), '--estado', str(tmp / 'est'), '--plazo', plazo, '--runner', str(runner), '--pausa75', '0', '--sleep-max-s', '0', *extra])


COLA = f'''# comentario
A {D} 0 F7_KSEM=K6R F4_MODE=pcp
B {D} 0 F7_KSEM=K6R30
B 2026-11-17 0 F7_KSEM=K6R30
'''


def _man(tmp):
    return json.load(open(tmp / 'est/run_manifest.json'))


def test_rc75_no_gasta_intentos(tmp_path):
    (tmp_path / 'ctl_A').write_text('rc75:3'); r = _fake_runner(tmp_path)
    assert _orq(tmp_path, COLA, r, ['--max-intentos', '1']) == 0                  # max_intentos 1: si 75 contase como fallo, A seria FALLIDA
    e = json.load(open(tmp_path / 'est/estado.json'))
    a = e[f'A {D} 0 F7_KSEM=K6R F4_MODE=pcp']
    assert a['status'] == 'HECHA' and a['intentos'] == 0 and a['esperas75'] == 3
    assert _lineas(tmp_path / 'est/fallidas.txt') == [] and _man(tmp_path)['estado'] == 'COMPLETE'


def test_reintento_de_fallidas_en_rondas_y_reanudacion_sin_duplicados(tmp_path):
    (tmp_path / 'ctl_A').write_text('falla'); r = _fake_runner(tmp_path)
    assert _orq(tmp_path, COLA, r, ['--max-intentos', '2', '--rondas', '2']) == 1       # PARTIAL: A fallo en 2 rondas x 2 intentos
    assert len(_lineas(tmp_path / 'fake/sims_fallidas.txt')) == 4 and len(_lineas(tmp_path / 'est/fallidas.txt')) == 1
    m = _man(tmp_path); assert m['estado'] == 'PARTIAL' and m['cobertura']['hechos'] == 2 and m['cobertura']['fallidos'] == 1
    (tmp_path / 'ctl_A').write_text('')                                                  # se arregla la causa y se relanza el MISMO comando
    assert _orq(tmp_path, COLA, r) == 0 and _man(tmp_path)['estado'] == 'COMPLETE'
    sims = _lineas(tmp_path / 'fake/sims.txt')
    assert len(sims) == len(set(sims)) == 3                                              # cada (celda,dia) simulado EXACTAMENTE una vez: sin filas/PnL duplicados
    assert len(_lineas(tmp_path / 'est/hechas.txt')) == 3 and _lineas(tmp_path / 'est/fallidas.txt') == []


def test_idempotente_y_estado_corrupto(tmp_path):
    r = _fake_runner(tmp_path)
    assert _orq(tmp_path, COLA, r) == 0
    h0 = open(tmp_path / 'est/hechas.txt').read()
    assert _orq(tmp_path, COLA, r) == 0
    assert open(tmp_path / 'est/hechas.txt').read() == h0 and len(_lineas(tmp_path / 'fake/sims.txt')) == 3          # 0 sims nuevas, ledger intacto
    assert _man(tmp_path)['cobertura']['omitidos_ya_hechos'] == 3
    (tmp_path / 'est/estado.json').write_text('{corrupto')                                # checkpoint corrupto
    assert _orq(tmp_path, COLA, r) == 0
    assert any('corrupto' in x for x in _man(tmp_path)['excepciones']) and len(_lineas(tmp_path / 'fake/sims.txt')) == 3
    assert [f for f in os.listdir(tmp_path / 'est') if f.startswith('estado.json.corrupto_')]
    (tmp_path / 'est/hechas.txt').write_text(h0 + h0.split('\n')[0] + '\nHUERFANA 2026-11-16 0\n')   # ledger con duplicado y huerfana
    assert _orq(tmp_path, COLA, r) == 0
    c = _man(tmp_path)['cobertura']; assert c['duplicados_ledger'] == 1 and c['huerfanas_ledger'] == 1 and c['hechos'] == 3


def test_estado_dice_hecha_pero_ledger_no(tmp_path):
    r = _fake_runner(tmp_path); assert _orq(tmp_path, COLA, r) == 0
    os.remove(tmp_path / 'est/hechas.txt');
    assert _orq(tmp_path, COLA, r) == 0                                                  # ledger perdido: se reconstruye re-verificando con el runner ('ya hecho'), sin re-simular
    assert len(_lineas(tmp_path / 'fake/sims.txt')) == 3 and len(_lineas(tmp_path / 'est/hechas.txt')) == 3


def test_plazo_vencido_aborta_sin_llamar_al_runner(tmp_path):
    r = _fake_runner(tmp_path)
    assert _orq(tmp_path, COLA, r, plazo='2000-01-01T00:00:00Z') == 1
    assert _lineas(tmp_path / 'fake/llamadas.txt') == [] and _man(tmp_path)['estado'] == 'PARTIAL' and any('PLAZO' in x for x in _man(tmp_path)['excepciones'])


def test_stop_file(tmp_path):
    r = _fake_runner(tmp_path); (tmp_path / 'est').mkdir(); (tmp_path / 'est/STOP').write_text('')
    assert _orq(tmp_path, COLA, r) == 1 and _lineas(tmp_path / 'fake/llamadas.txt') == []


def test_cola_invalida_bloquea(tmp_path):
    r = _fake_runner(tmp_path)
    assert _orq(tmp_path, f'A 2026-11-29 0 F7_KSEM=K6R\n', r) == 3                      # dia ciego >= 29-N
    assert _orq(tmp_path, f'A {D} 0\nA {D} 0 X=1\n', r) == 3                              # (celda,dia) duplicada
    assert _lineas(tmp_path / 'fake/llamadas.txt') == []


def test_ventana_prohibida_no_gasta_intentos_y_queda_bloqueada_no_fallida(tmp_path):
    r = _fake_runner(tmp_path)
    assert _orq(tmp_path, COLA, r, ['--espera-max-s', '1'], hhmm='1503') == 3            # 15:03: no llama al runner; BLOCKED, ningun job FALLIDA
    e = json.load(open(tmp_path / 'est/estado.json'))
    assert all(v['status'] == 'PENDIENTE' and v['intentos'] == 0 for v in e.values()) and _lineas(tmp_path / 'fake/llamadas.txt') == []


def test_un_solo_orquestador(tmp_path):
    import fcntl
    r = _fake_runner(tmp_path); (tmp_path / 'est').mkdir()
    lk = open(tmp_path / 'est/orq.lock', 'w'); fcntl.flock(lk, fcntl.LOCK_EX)
    assert _orq(tmp_path, COLA, r) == 3 and _lineas(tmp_path / 'fake/llamadas.txt') == []


def test_checkpoint_atomico_no_deja_tmp(tmp_path):
    r = _fake_runner(tmp_path); _orq(tmp_path, COLA, r)
    assert not [f for f in os.listdir(tmp_path / 'est') if f.endswith('.tmp')]
    m = _man(tmp_path)
    for k in ('job_id', 'codigo_sha16', 'parametros', 'entradas', 'fechas_previstas', 'inicio', 'fin', 'estado', 'cobertura', 'reproduccion'):
        assert k in m
    assert m['cobertura']['por_dia'][D]['esperados'] == 2 and os.path.exists(tmp_path / 'est/informe_final.md')


def test_ventana_noche_abierta_con_bandera(monkeypatch, tmp_path):
    f = tmp_path / 'NOCHE_ABIERTA'; f.write_text('')
    monkeypatch.setattr(V, 'FLAG_NOCHE', str(f))
    assert V.libre(2300, 6) and V.libre(100, 6) and not V.libre(700, 0) and not V.libre(1503, 0)
