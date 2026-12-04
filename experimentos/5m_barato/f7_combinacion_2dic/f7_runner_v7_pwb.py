#!/usr/bin/env python3
"""f7_runner_v7_pwb.py (engineer 3-Dic) -- DERIVADO SIN LANZAR (pendiente /code-review): f7_runner_v7_pw.fuente() apuntando a f7_frec_k6r_v7_pwb."""
import os
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import f7_runner_v7_pw as B
AQUI = os.path.dirname(os.path.abspath(__file__))
OLD, NEW = 'import f7_frec_k6r_v7_pw as _FPW;', 'import f7_frec_k6r_v7_pwb as _FPW;'
def fuente():
    s = B.fuente()
    if s.count(OLD) != 1: raise SystemExit('ancla del runner PW no unica: fail-closed')
    return s.replace(OLD, NEW)
if __name__ == '__main__':
    exec(compile(fuente(), B.ORIG, 'exec'), {'__name__': '__main__', '__file__': B.ORIG})
