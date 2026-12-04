#!/usr/bin/env python3
"""f7_frec_k6r_v8_ts.py (engineer T_STOP, 4-Dic) -- f7_frec_k6r_v7_pw.fuente() (que a su vez deriva de f7_frec_k6r_v7.py, G-1, SIN EDITAR) con 5 sustituciones exactas:
(1) etiquetas POR MONEDA (f7_porventana_pc en vez de f7_porventana); (2) import de f7_tstop; (3) T_STOP por moneda: el fuente final del simulador pasa por f7_tstop.parchea (T_STOP -> _TS(m) en run_day);
(4) `_TS` inyectado en el espacio de nombres del simulador; (5) f7_tstop_DIA.json junto a need42_DIA.json. Entorno extra: F7_T_STOP_CFG (json {moneda: segundos}); F7_PW_LABELS admite {moneda: {t_w: bool}}.
Sin F7_T_STOP_CFG todo vale 60 y el codigo parcheado se ejecuta igualmente (identidad J0). Fail-closed si cambia el origen o alguna ancla no aparece exactamente 1 vez. Se ejecuta por f7_runner_v8_ts.py."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import f7_frec_k6r_v7_pw as PW7
S = [("import f7_porventana as F7PW;", "import f7_porventana_pc as F7PW;"),
     ("import f7_porm as F7PM", "import f7_porm as F7PM; import f7_tstop as F7TS"),
     ("    if PMC is not None: s4 = F7PM.parchea_obj(s4)                      # v5: el objetivo H35 usa la banda de la moneda (OBJ)\n",
      "    if PMC is not None: s4 = F7PM.parchea_obj(s4)                      # v5: el objetivo H35 usa la banda de la moneda (OBJ)\n    s4 = F7TS.parchea(s4)                                              # v8: T_STOP por moneda (T_STOP -> _TS(m) en run_day)\n"),
     ("'QD': SL.qd, 'FR': hook}", "'QD': SL.qd, 'FR': hook, '_TS': F7TS.fn_ts()}"),
     ("json.dump(sorted(NEED), open(OUT + f'need42_{dia}.json', 'w'))\n", "json.dump(sorted(NEED), open(OUT + f'need42_{dia}.json', 'w')); F7TS.escribe(OUT, dia)\n")]
def fuente():
    s = PW7.fuente()
    for old, new in S:
        if s.count(old) != 1: raise SystemExit(f'v8_ts: ancla {old[:50]!r} aparece {s.count(old)} veces (se exige 1): fail-closed')
        s = s.replace(old, new)
    return s
