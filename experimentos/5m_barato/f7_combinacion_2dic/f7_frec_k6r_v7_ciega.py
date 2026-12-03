#!/usr/bin/env python3
"""f7_frec_k6r_v7_ciega.py (engineer 3-Dic, review ciega item 7) -- f7_frec_k6r_v7.py (G-1, SIN EDITAR) con UNA sustitucion exacta: en `extras()` la columna m5 (mid L2 a +5 s del relleno, o el desenlace `gana` si la ventana acaba antes) sale SIEMPRE NaN.
Motivo: K6R_SIN_DESENLACE solo anula `gana`; el mid a tf+5 s de un relleno cercano al cierre converge a 0/1 y filtraria el desenlace dentro del precinto antes de la mirada unica. Revision del resto de salidas por relleno (tf, tx, px_print, caida, bid/ask_arr, status): usan libro/prints hasta el instante del relleno (causales), no posteriores.
F7_DEEP/F7_DEEP_V2 (post-paso que usa gana) NO se admiten en la ciega (lo comprueba f7_runner_v7_ciega). Fail-closed si cambia el sha del origen o el ancla no aparece exactamente 1 vez."""
import os, hashlib
AQUI = os.path.dirname(os.path.abspath(__file__)); ORIG = os.path.join(AQUI, 'f7_frec_k6r_v7.py'); SHA16 = 'e0d3e77733150183'
S = [("    return (float(tf) if tf is not None else np.nan, tx, px, cae, m5)", "    return (float(tf) if tf is not None else np.nan, tx, px, cae, float('nan'))      # CIEGA: m5 = NaN siempre (no filtrar el desenlace)")]
def fuente():
    raw = open(ORIG, 'rb').read()
    if hashlib.sha256(raw).hexdigest()[:16] != SHA16: raise SystemExit('f7_frec_k6r_v7.py cambio (sha): fail-closed')
    s = raw.decode()
    for old, new in S:
        if s.count(old) != 1: raise SystemExit(f'ancla {old[:40]!r} aparece {s.count(old)} veces (se exige 1): fail-closed')
        s = s.replace(old, new)
    return s
