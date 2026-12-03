#!/usr/bin/env python3
"""f7_btc_sello.py [sella|verifica] (engineer 2-Dic noche; F7-BTC) -- sello del prereg BTC y del codigo de la tanda BTC. `sella` escribe REGLA_F7_BTC_2dic.json (sha256 del PREREG_F7_BTC_2dic.md y de cada fichero de codigo BTC) + su .sha256; `verifica` (rc 0/3) lo comprueba. fail-closed: cualquier fichero ausente o cambiado => rc 3.
No sella ni toca nada de B (f7_bc/ENMIENDA 1 tienen su propio sello)."""
import hashlib
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
Z = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/'
PREREG = Z + 'PREREG_F7_BTC_2dic.md'
ENMIENDA_A = Z + 'PREREG_F7_BTC_ENMIENDA_A_2dic.md'
ENMIENDA_A5 = Z + 'PREREG_F7_BTC_ENMIENDA_A5_3dic.md'
REGLA = Z + 'REGLA_F7_BTC_2dic.json'
CODIGO = ('f7_btc_cfg.py', 'f7_btc_motor.py', 'f7_btc_gen.py', 'f7_frec_k6r_v6_btc.py', 'f7_runner_v6_btc.py', 'f7_btc_verifica_datos.py', 'f7_btc_prereq.py', 'f7_btc_sello.py', 'run_f7_btc_dia.sh', 'lanza_f7_btc.sh', 'f7_btc_paso0.py', 'f7_btc_pre_gen.py', 'run_btc_pre_f7.sh', 'lanza_f7_btc_paso0.sh', 'r5b_extrae_btc.sh', 'f7_btc_adapt_v1.py', 'f7_btc_ordenes_seed.py', 'run_btc_cinta_f7.sh', 'run_btc_ordenes_f7.sh', 'run_btc_validacion_f7.sh', 'f7_btc_margenes.py', 'f7_btc_stoprule.py', 'f7_btc_vigilante.sh', 'f7_latido_btc.py')


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def sella(prereg=PREREG, regla=REGLA, base=AQUI, enmienda=None):
    enmienda = enmienda or (ENMIENDA_A if prereg == PREREG else None)
    d = dict(tipo='REGLA_F7_BTC', prereg=dict(ruta=prereg, sha256=sha(prereg)), enmienda_a=(dict(ruta=enmienda, sha256=sha(enmienda)) if enmienda else None), enmienda_a5=(dict(ruta=ENMIENDA_A5, sha256=sha(ENMIENDA_A5)) if (enmienda and os.path.exists(ENMIENDA_A5)) else None), codigo={n: sha(os.path.join(base, n)) for n in CODIGO})
    tmp = regla + '.tmp'; json.dump(d, open(tmp, 'w'), indent=1); os.replace(tmp, regla)
    open(regla + '.sha256', 'w').write(sha(regla) + '  ' + os.path.basename(regla) + '\n')
    return d


def verifica(prereg=PREREG, regla=REGLA, base=AQUI):
    try:
        if open(regla + '.sha256').read().split()[0] != sha(regla):
            return False, 'REGLA_F7_BTC cambiada tras sellarse'
        d = json.load(open(regla))
        if d['prereg']['sha256'] != sha(prereg):
            return False, 'PREREG_F7_BTC cambiado tras sellarse'
        e5 = d.get('enmienda_a5')
        if e5 and sha(e5['ruta']) != e5['sha256']:
            return False, 'ENMIENDA A5 cambiada tras sellarse'
        ea = d.get('enmienda_a')
        if ea and sha(ea['ruta']) != ea['sha256']:
            return False, 'ENMIENDA A cambiada tras sellarse'
        mal = [n for n, h in d['codigo'].items() if not os.path.exists(os.path.join(base, n)) or sha(os.path.join(base, n)) != h]
        return (not mal), ('OK' if not mal else 'codigo BTC cambiado/ausente: ' + ','.join(mal))
    except Exception as e:
        return False, f'sello no verificable ({type(e).__name__}: {e})'


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'sella':
        print(json.dumps(sella(), indent=1)); sys.exit(0)
    ok, m = verifica(); print(('SELLO_OK ' if ok else 'SELLO_FALLO ') + m); sys.exit(0 if ok else 3)
