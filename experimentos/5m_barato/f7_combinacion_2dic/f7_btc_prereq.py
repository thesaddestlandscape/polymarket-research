#!/usr/bin/env python3
"""f7_btc_prereq.py [--dias d1,..] [--out JSON] (engineer 2-Dic noche; F7-BTC) -- comprueba, fail-closed y SOLO LECTURA, los artefactos AGUAS ARRIBA que el motor v2 (engine_v5_ms2) necesita para simular BTC un dia. rc 0 = todos presentes; rc 4 = BLOCKED (lista exacta de lo que falta).
Hallazgo 2-Dic (engineer): btc_pipe/ solo contiene los SCRIPTS generados el 30-Nov (genera_pipe_btc.py) y la clase causal; NO hay r1/r5/r6/r7 de BTC para ningun dia, y la cadena generada NO es ejecutable tal cual: btc_pipe/r1_ref_ms2.py sigue leyendo ordenes_K6_base_DIA.pkl y tape_DIA.pkl de cierre_29nov
(solo ETH/SOL/XRP; 0 filas/tokens BTC) => produciria un r1_ord BTC con ordenes de ETH/SOL/XRP o vacio, sin error. Ver ENGINEER_F7_BTC_2dic.md (PASO 0 BTC-PRE). Este script existe para que NINGUNA sim BTC arranque sobre artefactos ausentes o ajenos."""
import argparse
import json
import os
import sys

BP = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/btc_pipe/'
CIN = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7btc/cinta_btc/'      # cinta BTC PROPIA (PASO 0; 25..28-N enlazadas de cierre_29nov, 16/17-N reconstruidas)
SA = '/root/polymarket-research-datalogs/sa_ms2_btc/'
DIAS = ['2026-11-16', '2026-11-17', '2026-11-25', '2026-11-26', '2026-11-27', '2026-11-28']
OUT_DEF = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7btc/prereq_btc.json'


def requeridos(d):
    return {'ms2_npz': SA + f'ms2_{d}.npz', 'ms2_manifest': SA + f'ms2_{d}.manifest.json', 'clases_btc_v34': BP + f'clases_btc_v34_{d}.pkl', 'cinta_btc': CIN + f'tape_btc_{d}.pkl',
            'r1_ev': BP + f'r1_ev_{d}.pkl', 'r1_ord': BP + f'r1_ord_{d}.pkl', 'r5_l2': BP + f'r5_l2_{d}.pkl', 'r5_snap': BP + f'r5_snap_{d}.pkl', 'l2_g': BP + f'l2/g_{d}.csv', 'l2_tok': BP + f'l2/tok_{d}.txt'}


def comprueba(dias):
    res = {}
    for d in dias:
        r = requeridos(d)
        res[d] = {k: (os.path.exists(p) and os.path.getsize(p) > 0) for k, p in r.items()}
    glob_ = {'calldata_json': BP + 'calldata.json'}
    gl = {k: (os.path.exists(p) and os.path.getsize(p) > 0) for k, p in glob_.items()}
    faltan = {d: [k for k, v in x.items() if not v] for d, x in res.items()}
    faltan['_global'] = [k for k, v in gl.items() if not v]
    ok = not any(faltan.values())
    return dict(estado='COMPLETE' if ok else 'BLOCKED', dias=res, globales=gl, faltan={k: v for k, v in faltan.items() if v})


def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument('--dias', default=','.join(DIAS)); ap.add_argument('--out', default=OUT_DEF)
    a = ap.parse_args(argv)
    r = comprueba([d for d in a.dias.split(',') if d])
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    tmp = a.out + '.tmp'; json.dump(r, open(tmp, 'w'), indent=1); os.replace(tmp, a.out)
    print(json.dumps(dict(estado=r['estado'], faltan=r['faltan']), indent=1))
    return 0 if r['estado'] == 'COMPLETE' else 4


if __name__ == '__main__':
    sys.exit(main())
