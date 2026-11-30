"""Tests W2 (30-Nov): sufijos kd* de checks_k6r / k6r_a_eval coinciden con el SUF de k6r_v2.py; plan W1 sin cambios de formato; plan-w2 con KDENV."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import checks_k6r as C, k6r_a_eval as K


def suf_k6r_v2(kd):                       # copia literal de la formula de k6r_v2.py (SUF)
    KD = {kv.split('=')[0].strip().lower(): int(kv.split('=')[1]) for kv in kd.split(',') if kv.strip()}
    return ('kd' + ''.join(f'{c}{v}' for c, v in sorted(KD.items()))) if KD else ''


def test_tag_coincide_con_motor():
    for n in (1, 3):
        tag, env = K.tag_kd(n); assert tag == suf_k6r_v2(env) == C.kd_tag(n)[0]; assert C.kd_tag(n)[1] == env


def test_kd_fuera_de_catalogo_aborta():
    for n in (2, 0, 4):
        try: K.tag_kd(n); assert False
        except SystemExit: pass


def test_desarma_y_partes():
    assert C.desarma_kd('K6R30_SINCALMA_kd3') == ('K6R30_SINCALMA', 3) and C.desarma_kd('K6R_CALMA') == ('K6R_CALMA', None) and C.desarma_kd('K6R_CALMA_kd2') == ('K6R_CALMA_kd2', None)
    assert C.partes('K6R30_SINCALMA_kd3|F1|G0') == ('K6R30_SINCALMA_kd3', 'K6R30', 'off', 'F1', 'G0')


def test_plan_w1_igual_y_plan_w2(tmp_path):
    r = dict(ranking=[dict(id='K6R_CALMA|ninguno|vigente', S=1.0), dict(id='K6R_CALMA_kd1|F3|L030', S=2.0)], elegibles=['K6R_CALMA|ninguno|vigente', 'K6R_CALMA_kd1|F3|L030'])
    p = tmp_path / 'r.json'; p.write_text(json.dumps(r))
    o = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'checks_k6r.py'), 'plan-w2', str(p), '2'], capture_output=True, text=True)
    assert o.returncode != 0 and 'no es una base W2' in (o.stderr + o.stdout)            # mezclado con W1: aborta, no adivina
    r['elegibles'] = ['K6R_CALMA_kd1|F3|L030']; p.write_text(json.dumps(r))
    o = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'checks_k6r.py'), 'plan-w2', str(p), '2'], capture_output=True, text=True)
    assert o.stdout.split() == ['K6R_CALMA_kd1|F3|L030', 'K6R', 'on', 'F3', 'L030', '1', 'eth=1,sol=1,xrp=1']
    r['elegibles'] = ['K6R_CALMA|ninguno|vigente']; p.write_text(json.dumps(r))
    o = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'checks_k6r.py'), 'plan', str(p), '1'], capture_output=True, text=True)
    assert o.stdout.split() == ['K6R_CALMA|ninguno|vigente', 'K6R', 'on', 'ninguno', 'vigente']      # formato W1 intacto (lo lee run_k6r_checks.sh)
