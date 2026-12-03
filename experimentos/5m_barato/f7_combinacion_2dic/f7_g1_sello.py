#!/usr/bin/env python3
"""f7_g1_sello.py [sella|verifica] (engineer 3-Dic, G-1 ronda 2) -- sello SEPARADO de los ficheros v7/v7_btc (no toca f7_bc.py CODIGO_SELLADO, ni REGLA_BC_ENMIENDA1, ni REGLA_F7_BTC, que siguen sellando v6/v6_btc).
`sella` escribe Z/SELLO_G1_v7_3dic.json (+ .sha256) con sha256 de cada fichero v7, de la copia sellada suelo_p5 (SHA256SUMS) y, como control, de los v6 que NO deben cambiar; `verifica` rc 0/3 (fail-closed). Sin --force no sobrescribe un sello existente."""
import hashlib, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
Z = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/'
SELLO = Z + 'SELLO_G1_v7_3dic.json'
SUELO = Z + 'g1_suelo_p5_sellado/SHA256SUMS'
V7 = ('f7_frec_k6r_v7.py', 'f7_runner_v7.py', 'f7_modulos_g1.py', 'f7_frec_k6r_v7_btc.py', 'f7_runner_v7_btc.py', 'f7_btc_gen_v7.py', 'f7_btc_ordenes_seed_v7.py', 'f7_btc_margenes_v7.py',
      'run_f7_dia_v3.sh', 'run_f7_btc_dia_v7.sh', 'lanza_f7_btc_v7.sh', 'test_f7_g1.py', 'SUSTITUCIONES_BTC_v7.json')
V6_CONTROL = ('f7_frec_k6r_v6.py', 'f7_runner_v6.py', 'f7_frec_k6r_v6_btc.py', 'f7_runner_v6_btc.py', 'run_f7_dia_v2.sh', 'run_f7_btc_dia.sh', 'f7_bc.py', 'f7_btc_gen.py', 'SUSTITUCIONES_BTC.json')   # lanza_f7_btc.sh: en marcha, tambien control
V6_CONTROL += ('lanza_f7_btc.sh',)
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def sella(force=False):
    if os.path.exists(SELLO) and not force: raise SystemExit('ya existe el sello (usa --force con motivo)')
    d = dict(tipo='SELLO_G1_v7', autor='engineer 3-Dic G-1 ronda 2', codigo_v7={n: sha(os.path.join(AQUI, n)) for n in V7}, control_v6_no_cambian={n: sha(os.path.join(AQUI, n)) for n in V6_CONTROL}, suelo_p5_sums_sha256=sha(SUELO))
    tmp = SELLO + '.tmp'; json.dump(d, open(tmp, 'w'), indent=1); os.replace(tmp, SELLO); open(SELLO + '.sha256', 'w').write(sha(SELLO) + '  ' + os.path.basename(SELLO) + '\n'); return d
def verifica():
    try:
        if open(SELLO + '.sha256').read().split()[0] != sha(SELLO): return False, 'SELLO_G1 cambiado tras sellarse'
        d = json.load(open(SELLO))
        for k in ('codigo_v7', 'control_v6_no_cambian'):
            for n, h in d[k].items():
                if sha(os.path.join(AQUI, n)) != h: return False, f'{k}: {n} cambio tras el sello'
        if sha(SUELO) != d['suelo_p5_sums_sha256']: return False, 'SHA256SUMS de suelo_p5 sellado cambio'
        for l in open(SUELO).read().splitlines():
            h, n = l.split()
            if sha(os.path.dirname(SUELO) + '/' + n) != h: return False, f'suelo_p5 sellado: {n} no coincide'
        return True, 'OK'
    except Exception as e:
        return False, f'error: {e}'
if __name__ == '__main__':
    a = sys.argv[1] if len(sys.argv) > 1 else 'verifica'
    if a == 'sella': sella('--force' in sys.argv); print('sellado', SELLO)
    else:
        ok, m = verifica(); print('G1 sello', m); sys.exit(0 if ok else 3)
