#!/usr/bin/env python3
"""f7_runner_v8_ts.py (engineer T_STOP, 4-Dic) -- f7_runner_v7_pw.fuente() (G-1, SIN EDITAR) con 1 sustitucion exacta: ejecuta f7_frec_k6r_v8_ts (T_STOP por moneda + etiquetas por moneda) en vez de f7_frec_k6r_v7_pw.
Misma guarda de dias que v7 (>= 29-N prohibido). Uso: run_f7_dia_v3.sh con F7_RUNNER=este fichero y F7_FREC=f7_frec_k6r_v8_ts.py. Fail-closed si el origen cambia o la ancla no aparece exactamente 1 vez."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import f7_runner_v7_pw as RPW
A, B = "import f7_frec_k6r_v7_pw as _FPW", "import f7_frec_k6r_v8_ts as _FPW"
def fuente():
    s = RPW.fuente()
    if s.count(A) != 1: raise SystemExit(f'v8_ts runner: ancla aparece {s.count(A)} veces (se exige 1): fail-closed')
    return s.replace(A, B)
if __name__ == '__main__':
    exec(compile(fuente(), RPW.ORIG, 'exec'), {'__name__': '__main__', '__file__': RPW.ORIG})
