#!/usr/bin/env python3
"""a_r1ws_runner.py DIA [inf] -- (3-Dic, engineer; A_R1ws capturabilidad) ENVOLTORIO de f7_runner_v6.py (NO lo edita: esta sellado y hay procesos vivos): mismo motor engine_v5_ms2, passT_v4, anclas congeladas b5d666a0, fee/latencia vigentes y guarda >= 29-N,
mas el filtro A (a_r1ws_filtro.py) instalado COMO VETO DE ARMADO tras la banda del ejecutor (Hook no_armar de k6r_sim.HookK6R, via f7_banda_ejec.instala).
Entorno propio: A_R1WS_MODE = off|A|A_alta|AR1 (defecto off: 0 vetos; la salida es la de f7_runner_v6 bit a bit, se comprueba en test/humo) ; A_R1WS_TH = umbral lvl15 (defecto 0,03).
Requiere F7_BANDA_EJEC=1 (la via por la que el simulador instala el veto de banda: a_r1ws necesita ese punto de enganche; si falta y el modo != off => SystemExit fail-closed).
Salida (junto a frec_DIA.json, en FREC_OUT_ROOT/*_inf/): a_r1ws_veto_DIA.pkl (una fila por llamada del hook con A evaluado: mid,k,lado,coin,t,L,alta,veto,b15,lvl,causa,vol30), a_r1ws_cfg_DIA.json (modo, th, sha de prep/codigo, conteos).
Solo simulacion: 0 ordenes, 0 red, sin cuenta. Uso real: por f7_orq_v2/run_f7_dia_v2.sh con F7_RUNNER=este fichero y F7_F4_ROOT=<raiz propia>."""
import glob
import hashlib
import json
import os
import runpy
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.dont_write_bytecode = True
import a_r1ws_filtro as AF  # noqa: E402

dia = sys.argv[1]
modo = os.environ.get('A_R1WS_MODE', 'off')
th = float(os.environ.get('A_R1WS_TH', AF.TH_DEF))
if modo not in AF.MODOS:
    raise SystemExit(f'A_R1WS_MODE invalido {modo!r} (fail-closed)')
if dia >= '2026-11-29':
    raise SystemExit('A_R1WS: dias >= 29-N CIEGOS (confirmacion ciega): rechazado')
filtro = None
if modo != 'off':
    if os.environ.get('F7_BANDA_EJEC') != '1':
        raise SystemExit('A_R1WS: exige F7_BANDA_EJEC=1 (punto de enganche del veto) (fail-closed)')
    prep = AF.Prep.desde_dia(dia)                                       # falta el prep => FileNotFoundError => el dia FALLA (no se simula sin datos)
    filtro = AF.Filtro(prep, modo, th)
    import f7_banda_ejec as F7BE
    AF.instala(F7BE, filtro)


def vuelca():
    out = os.environ.get('FREC_OUT_ROOT', '')
    ds = glob.glob(os.path.join(out, '*_inf'))
    if filtro is None or len(ds) != 1:
        return
    import pandas as pd
    df = pd.DataFrame(filtro.log, columns=list(AF.Filtro.COLS))
    df.to_pickle(os.path.join(ds[0], f'a_r1ws_veto_{dia}.pkl'))
    cau = df[df.veto].causa.value_counts().to_dict() if len(df) else {}
    json.dump(dict(dia=dia, modo=modo, th=th, llamadas_evaluadas=int(len(df)), vetos=int(df.veto.sum()) if len(df) else 0, vetos_por_causa=cau, altas_evaluadas=int(df.alta.sum()) if len(df) else 0,
                   prep_json=json.load(open(AF.PREP + f'a15_{dia}.json')), codigo_sha16=dict(filtro=hashlib.sha256(open(AF.__file__, 'rb').read()).hexdigest()[:16], runner=hashlib.sha256(open(__file__, 'rb').read()).hexdigest()[:16])),
              open(os.path.join(ds[0], f'a_r1ws_cfg_{dia}.json'), 'w'), indent=1)


try:
    runpy.run_path(os.path.join(AQUI, 'f7_runner_v6.py'), run_name='__main__')
finally:
    vuelca()
