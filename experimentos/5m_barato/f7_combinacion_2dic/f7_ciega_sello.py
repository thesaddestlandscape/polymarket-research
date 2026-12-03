#!/usr/bin/env python3
"""f7_ciega_sello.py [sella|verifica] (engineer 3-Dic, review ciega item 3) -- SELLO_CIEGA_3dic.json: sha256 de TODO el codigo de la ciega + CONTROL de los ficheros sellados de los que derivan (no deben cambiar). Patron SELLO_PW.
`verifica` rc 0/3 (fail-closed): lo ejecutan el preflight y run_f7_dia_ciega.sh antes de CADA job. `sella` rehusa sobrescribir; lo ejecuta el chief tras el /code-review (F7_CIEGA_Z solo para pruebas)."""
import hashlib, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); Z = os.environ.get('F7_CIEGA_Z', '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/'); SELLO = Z + 'SELLO_CIEGA_3dic.json'
NUEVOS = ('f7_ciega_guardas.py', 'f7_ciega_cola.py', 'f7_ciega_pares.py', 'f7_k_sin_signo.py', 'f7_runner_v7_ciega.py', 'f7_frec_k6r_v7_ciega.py', 'f7_orq_ciega.py', 'run_f7_dia_ciega.sh', 'lanza_ciega_3dic.sh',
          'f7_ciega_sello.py', 'f7_bc_vivo.sh', 'test_f7_ciega.py')
CONTROL = ('f7_runner_v7.py', 'f7_frec_k6r_v7.py', 'f7_orq_v2.py', 'run_f7_dia_v3.sh', 'f7_modulos_g1.py', 'f7_ventana.py', 'f7_guarda_y_exec.sh', 'f7_porm.py')
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def hashes(): return dict(nuevos={n: sha(os.path.join(AQUI, n)) for n in NUEVOS}, control_no_cambian={n: sha(os.path.join(AQUI, n)) for n in CONTROL})
def sella():
    if os.path.exists(SELLO): raise SystemExit('ya existe el sello (re-sellar exige decision del chief y borrar el anterior a mano)')
    d = dict(tipo='SELLO_CIEGA_3dic', **hashes()); tmp = SELLO + '.tmp'; json.dump(d, open(tmp, 'w'), indent=1); os.replace(tmp, SELLO)
    open(SELLO + '.sha256', 'w').write(sha(SELLO) + '  ' + os.path.basename(SELLO) + '\n'); return d
def verifica():
    try:
        if open(SELLO + '.sha256').read().split()[0] != sha(SELLO): return False, 'SELLO_CIEGA cambiado tras sellarse'
        d = json.load(open(SELLO))
        for k in ('nuevos', 'control_no_cambian'):
            for n, h in d[k].items():
                if sha(os.path.join(AQUI, n)) != h: return False, f'{k}: {n} cambio tras el sello'
        if set(d['nuevos']) != set(NUEVOS) or set(d['control_no_cambian']) != set(CONTROL): return False, 'lista de ficheros sellados distinta de la del codigo'
    except Exception as e: return False, f'{type(e).__name__}: {e}'
    return True, 'SELLO_CIEGA OK'
if __name__ == '__main__':
    a = sys.argv[1:] or ['verifica']
    if a[0] == 'sella': print(list(sella()['nuevos'])); sys.exit(0)
    ok, m = verifica(); print(m); sys.exit(0 if ok else 3)
