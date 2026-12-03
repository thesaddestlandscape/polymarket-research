#!/usr/bin/env python3
"""f7_runner_v7_pw.py (engineer 3-Dic, cola 5.7) -- f7_runner_v7.py (G-1, SIN EDITAR) con 3 sustituciones exactas: modo por ventana (F7_PW_*): `_PMC` = StubPW (cfg global PV.CfgV como el camino por moneda) y ejecuta f7_frec_k6r_v7_pw (derivado de v7) en vez de v7.
Mantiene la guarda de dias >= 29-N (los dias ciegos NO pasan por aqui). Para certificar el pegado con dos dias/celdas ya existentes de F7. Fail-closed si cambia el sha del origen o alguna ancla."""
import os, sys, hashlib
AQUI = os.path.dirname(os.path.abspath(__file__)); ORIG = os.path.join(AQUI, 'f7_runner_v7.py'); SHA16 = '65775941b33fa36e'
sys.path.insert(0, AQUI)
S = [("_PMC = F7PM.desde_env()  ", "import f7_porventana as F7PW; _PMC = F7PW.StubPW({'modo': 'PW'}) if os.environ.get('F7_PW_LABELS') else F7PM.desde_env()  "),
     ("runpy.run_path(os.path.join(AQUI, 'f7_frec_k6r_v7.py'), run_name='__main__')",
      "import f7_frec_k6r_v7_pw as _FPW; exec(compile(_FPW.fuente(), os.path.join(AQUI, 'f7_frec_k6r_v7.py'), 'exec'), {'__name__': '__main__', '__file__': os.path.join(AQUI, 'f7_frec_k6r_v7.py')})")]
def fuente():
    raw = open(ORIG, 'rb').read()
    if hashlib.sha256(raw).hexdigest()[:16] != SHA16: raise SystemExit('f7_runner_v7.py cambio (sha): fail-closed')
    s = raw.decode()
    for old, new in S:
        if s.count(old) != 1: raise SystemExit(f'ancla {old[:40]!r} aparece {s.count(old)} veces (se exige 1): fail-closed')
        s = s.replace(old, new)
    return s
if __name__ == '__main__':
    exec(compile(fuente(), ORIG, 'exec'), {'__name__': '__main__', '__file__': ORIG})
