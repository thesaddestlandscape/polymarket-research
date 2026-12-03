#!/usr/bin/env python3
"""f7_pw_sello.py [sella|verifica] (engineer 3-Dic, cola 5.7) -- re-sello G-1 de la certificacion por ventana: sha256 de los ficheros PW nuevos + CONTROL de los G-1 v7 de los que derivan (no deben cambiar). Escribe Z/SELLO_PW_3dic.json (+ .sha256). NO sellado todavia: lo sella el chief tras /code-review (`sella` rehusa sobrescribir). verifica rc 0/3 (fail-closed)."""
import hashlib, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); Z = os.environ.get('F7_PW_Z', '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/'); SELLO = Z + 'SELLO_PW_3dic.json'
NUEVOS = ('f7_pw_labels.py', 'f7_porventana.py', 'f7_cert_pegado.py', 'f7_frec_k6r_v7_pw.py', 'f7_runner_v7_pw.py', 'lanza_cert_pegado.sh', 'f7_bc_vivo.sh', 'test_f7_porventana.py', 'test_f7_pw_motor.py', 'f7_pw_sello.py')
CONTROL = ('f7_frec_k6r_v7.py', 'f7_runner_v7.py', 'f7_modulos_g1.py', 'run_f7_dia_v3.sh', 'f7_porm.py')
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def sella():
    if os.path.exists(SELLO): raise SystemExit('ya existe el sello (re-sellar exige decision del chief y borrar el anterior a mano)')
    import f7_g1_sello as G
    ok, m = G.verifica()
    if not ok: raise SystemExit('sello G-1 base no verifica: ' + m)
    d = dict(tipo='SELLO_PW_3dic', nuevos={n: sha(os.path.join(AQUI, n)) for n in NUEVOS}, control_no_cambian={n: sha(os.path.join(AQUI, n)) for n in CONTROL})
    tmp = SELLO + '.tmp'; json.dump(d, open(tmp, 'w'), indent=1); os.replace(tmp, SELLO); open(SELLO + '.sha256', 'w').write(sha(SELLO) + '  ' + os.path.basename(SELLO) + '\n'); return d
def verifica():
    try:
        if open(SELLO + '.sha256').read().split()[0] != sha(SELLO): return False, 'SELLO_PW cambiado tras sellarse'
        d = json.load(open(SELLO))
        for k in ('nuevos', 'control_no_cambian'):
            for n, h in d[k].items():
                if sha(os.path.join(AQUI, n)) != h: return False, f'{k}: {n} cambio tras el sello'
    except Exception as e: return False, f'{type(e).__name__}: {e}'
    return True, 'SELLO_PW OK'
if __name__ == '__main__':
    sys.path.insert(0, AQUI); a = sys.argv[1:] or ['verifica']
    if a[0] == 'sella': print(list(sella()['nuevos'])); sys.exit(0)
    ok, m = verifica(); print(m); sys.exit(0 if ok else 3)
