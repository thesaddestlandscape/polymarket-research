"""test_f7_camplio.py (engineer 3-Dic) -- lanzador de la cola C AMPLIO en fixture AISLADO: cron_pesado, runner, generador y sello G-1 son STUBS (el cron_pesado real FALLA si se invoca: nunca se llama), motor y estado en tmp. 0 sims, 0 red.
Uso: ulimit -v 2000000; python3 -m pytest -q test_f7_camplio.py"""
import json, os, shutil, subprocess, sys
from pathlib import Path
import pytest

AQUI = Path(__file__).resolve().parent
REALP = Path('/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/c_amplio_3dic')
REALZ = REALP.parent
D = ('2026-11-16', '2026-11-17', '2026-11-25', '2026-11-26', '2026-11-27', '2026-11-28')


def w(p, t, x=False):
    p.parent.mkdir(parents=True, exist_ok=True); p.write_text(t)
    if x: p.chmod(0o755)


@pytest.fixture
def fx(tmp_path):
    P, Z, M = tmp_path / 'p', tmp_path / 'z', tmp_path / 'motor'
    P.mkdir(); (Z / 'tanda2/TOTAL/B').mkdir(parents=True); M.mkdir()
    for n in ('C_AMPLIO_COLA_3dic.json', 'c_amplio_genera_3dic.py', 'C_AMPLIO_DISENO_3dic.md'):
        shutil.copy(REALP / n, P / n)
    shutil.copy(REALZ / 'tanda2/TOTAL/B/cola_B.txt', Z / 'tanda2/TOTAL/B/cola_B.txt')
    (Z / 'tanda2/TOTAL/FIN_BC').touch()
    fin = M / 'B_W1_K6R_on_G250h1000_W0_c8_ninguno_G0_dup0/t_inf'
    for n in ('ordenes_X_base_{}.pkl', 'status_motor_{}.pkl', 'hook_eventos_{}.pkl', 'frec_eventos_{}.pkl', 'need42_{}.json', 'frec_{}.json'):
        w(fin / n.format(D[0]), 'dato ' + n)
    runner = tmp_path / 'runner.sh'
    w(runner, f'''#!/bin/bash
C=$1; D=$2; O={M}/$C/t_inf; mkdir -p $O; echo "$C $D" >> {tmp_path}/llamadas.txt
for n in ordenes_X_base_ status_motor_ hook_eventos_ frec_eventos_; do printf 'dato %s{{}}.pkl' $n > $O/$n$D.pkl; done
printf 'dato need42_{{}}.json' > $O/need42_$D.json; [ -f {tmp_path}/rompe ] && echo X >> $O/status_motor_$D.pkl
echo x > $O/frec_$D.json; echo x > $O/f7_modulos_$D.json
''', True)
    cp = tmp_path / 'cp.sh'                      # stub de cron_pesado: escribe el --out pedido, no ejecuta nada
    w(cp, f'''#!/bin/bash
echo "$*" >> {tmp_path}/cp.txt; o=$(echo "$*" | sed -n 's/.*--out \\([^ ]*\\).*/\\1/p'); echo '{{}}' > $o
''', True)
    gen = tmp_path / 'gen.py'
    w(gen, f'''import hashlib, json
L = dict(cola_sellada_sha256=hashlib.sha256(open({str(P / "C_AMPLIO_COLA_3dic.json")!r},"rb").read()).hexdigest(),
         cola=dict(E1_EVAL=["Q1 {D[3]} 0 A=1"], E2_EVAL=["Q2 {D[4]} 0 A=1", "VIEJA {D[5]} 0 A=1"], INF=["Q1_INF {D[0]} 0 A=1"]))
p = {str(P / "C_AMPLIO_LISTA_FINAL_3dic.json")!r}; open(p, "w").write(json.dumps(L)); open(p + ".sha256", "w").write(hashlib.sha256(open(p, "rb").read()).hexdigest() + "  x\\n")
open({str(tmp_path / "gen.txt")!r}, "a").write("1\\n")
''')
    w(M / f'VIEJA/t_inf/frec_{D[5]}.json', 'v6')                       # hecho por v6 (sin f7_modulos): no se debe re-simular
    w(tmp_path / 'disco', '50')
    env = dict(os.environ, F7_CAMPLIO_TEST='1', CA_P=str(P), CA_Z=str(Z), CA_MOTOR=str(M), CA_SELLO=str(tmp_path / 'sello.json'), CA_CP=str(cp), CA_RUNNER=str(runner), CA_GEN=str(gen),
               CA_G1='true', CA_P2=str(tmp_path / 'no_p2'), CA_NO_TG='1', CA_VENTANA='1', CA_DISCO=str(tmp_path / 'disco'), CA_PAUSA='1')
    return dict(t=tmp_path, P=P, Z=Z, M=M, env=env)


def corre(fx, plazo='2099-01-01T00:00:00Z'):
    return subprocess.run(['bash', str(AQUI / 'lanza_camplio_3dic.sh'), plazo], env=fx['env'], capture_output=True, text=True, timeout=300)


def sella(fx):
    r = subprocess.run([sys.executable, '-I', '-B', str(AQUI / 'f7_camplio.py'), 'sella'], env=fx['env'], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr


@pytest.fixture
def libre(monkeypatch):
    sys.path.insert(0, str(AQUI)); import f7_ventana as V
    if not V.libre(None, 6): pytest.skip('ventana prohibida real: el orquestador esperaria')


def llamadas(fx):
    p = fx['t'] / 'llamadas.txt'
    return p.read_text().split('\n')[:-1] if p.exists() else []


def test_override_sin_flag_bloqueado(fx):
    e = dict(fx['env']); e.pop('F7_CAMPLIO_TEST')
    r = subprocess.run(['bash', str(AQUI / 'lanza_camplio_3dic.sh')], env=e, capture_output=True, text=True, timeout=30)
    assert r.returncode == 3 and 'BLOCKED' in r.stdout


def test_sin_sello_falla_y_no_simula(fx):
    r = corre(fx)
    assert r.returncode == 3 and not llamadas(fx) and (fx['P'] / 'FIN_C_AMPLIO').read_text().startswith('FAILED')


def test_sin_fin_bc_no_arranca(fx):
    sella(fx); (fx['Z'] / 'tanda2/TOTAL/FIN_BC').unlink()
    assert corre(fx).returncode == 4 and not llamadas(fx)


def test_cola_alterada_fail_closed(fx):
    sella(fx); p = fx['P'] / 'C_AMPLIO_COLA_3dic.json'; p.write_text(p.read_text() + ' ')
    assert corre(fx).returncode == 3 and not llamadas(fx)


def test_canario_distinto_para(fx, libre):
    sella(fx); (fx['t'] / 'rompe').touch()
    r = corre(fx)
    assert r.returncode == 3 and len(llamadas(fx)) == 1 and 'canario' in (fx['P'] / 'FALLO').read_text()


def test_completa_idempotente_y_orden(fx, libre):
    sella(fx); r = corre(fx); assert r.returncode == 0, (fx['P'] / 'camplio.log').read_text()[-3000:]
    L = llamadas(fx); S1 = json.load(open(fx['P'] / 'C_AMPLIO_COLA_3dic.json'))['cola']['S1_DEV']
    assert L[0].startswith('CANARIO_CAMPLIO_SOL ') and L[1:len(S1) + 1] == [' '.join(l.split()[:2]) for l in S1]
    assert L[len(S1) + 1:] == [f'Q1 {D[3]}', f'Q2 {D[4]}', f'Q1_INF {D[0]}']          # VIEJA (v6) no se re-simula
    m = json.load(open(fx['P'] / 'run_manifest.json')); assert m['estado'] == 'PARTIAL' and m['bloques']['E2']['ya_hechas_v6'] == 1 and all(v['estado'] == 'COMPLETE' for v in m['bloques'].values())
    cp = (fx['t'] / 'cp.txt').read_text().split('\n')[:-1]; assert len(cp) == 8 and all('--dias 2026-11-2' in x or '--dias 2026-11-1' in x for x in cp)
    assert not any('xrp' in x and '2026-11-16' in x.split('--dias')[1] for x in cp)
    r = corre(fx); assert r.returncode == 0
    L2 = llamadas(fx)[len(L):]                                                             # relanzar solo re-verifica (el runner real hace 'ya hecho'); no repite canario, agregados ni generador
    assert not any(x.startswith('CANARIO') for x in L2) and len((fx['t'] / 'gen.txt').read_text().split()) == 1 and len((fx['t'] / 'cp.txt').read_text().split('\n')) - 1 == 8
    for b in ('S1', 'E1'):
        h = (fx['P'] / f'estado/{b}/hechas.txt').read_text().split('\n')[:-1]; assert len(h) == len(set(h))


def test_plazo_vencido_partial(fx):
    sella(fx); assert corre(fx, '2000-01-01T00:00:00Z').returncode == 0
    assert not llamadas(fx) and (fx['P'] / 'FIN_C_AMPLIO').read_text().startswith('PARTIAL') and (fx['P'] / 'PARTIAL').exists()


def test_stop_sin_fin(fx):
    sella(fx); w(fx['P'] / 'estado/STOP', '')
    assert corre(fx).returncode == 0 and not llamadas(fx) and not (fx['P'] / 'FIN_C_AMPLIO').exists()


def test_disco_bajo_espera_hasta_stop(fx):
    sella(fx); (fx['t'] / 'disco').write_text('5')
    p = subprocess.Popen(['bash', str(AQUI / 'lanza_camplio_3dic.sh'), '2099-01-01T00:00:00Z'], env=fx['env'])
    import time; time.sleep(4); assert p.poll() is None and not llamadas(fx)
    w(fx['P'] / 'estado/STOP', ''); assert p.wait(30) == 0
