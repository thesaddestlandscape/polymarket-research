#!/usr/bin/env python3
"""f7_orq_ciega.py (engineer 3-Dic) -- f7_orq_v2.py (SELLADO, sin editar) con DIAS_OK sustituido por los 3 dias ciegos (sustitucion exacta; fail-closed si cambia el sha o la linea). Mismos argumentos/estado/hechas/manifest que f7_orq_v2.py; pasar --runner run_f7_dia_ciega.sh."""
import os, sys, hashlib
AQUI = os.path.dirname(os.path.abspath(__file__)); ORIG = os.path.join(AQUI, 'f7_orq_v2.py'); SHA16 = '5b98105e6bb61035'
OLD = "DIAS_OK = ('2026-11-16', '2026-11-17', '2026-11-25', '2026-11-26', '2026-11-27', '2026-11-28')"; NEW = "DIAS_OK = ('2026-11-29', '2026-11-30', '2026-12-01')"
def fuente():
    raw = open(ORIG, 'rb').read()
    if hashlib.sha256(raw).hexdigest()[:16] != SHA16: raise SystemExit('f7_orq_v2.py cambio (sha): fail-closed')
    s = raw.decode()
    if s.count(OLD) != 1: raise SystemExit('DIAS_OK de f7_orq_v2.py no aparece exactamente 1 vez: fail-closed')
    return s.replace(OLD, NEW)
if __name__ == '__main__':
    exec(compile(fuente(), ORIG, 'exec'), {'__name__': '__main__', '__file__': ORIG})
