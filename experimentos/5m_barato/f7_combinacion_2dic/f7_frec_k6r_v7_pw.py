#!/usr/bin/env python3
"""f7_frec_k6r_v7_pw.py (engineer 3-Dic, cola 5.7) -- f7_frec_k6r_v7.py (G-1, SIN EDITAR) con 3 sustituciones exactas para la config POR VENTANA (f7_porventana): (1) PMC = union de X y F (+ etiquetas) en vez de desde_env(); (2) FR = frec_por_ventana (W por (moneda, variante));
(3) construye_router = construye_router_pw (un sub-hook por (variante, moneda), despacho por etiqueta de la ventana del mercado). Todo lo demas (motor, parches, banda de ejecutor, K_DEEP, salidas) identico. Fail-closed si cambia el sha del origen o alguna ancla no aparece exactamente 1 vez.
Entorno: F7_PW_X_CFG, F7_PW_F_CFG (JSON bk_f7_config), F7_PW_LABELS (json {t_w: true=c cierta -> F}); NO F7_CFG_POR_MONEDA. Se ejecuta por f7_runner_v7_pw.py."""
import os, hashlib
AQUI = os.path.dirname(os.path.abspath(__file__)); ORIG = os.path.join(AQUI, 'f7_frec_k6r_v7.py'); SHA16 = 'e0d3e77733150183'
S = [("PMC = F7PM.desde_env()  ",
      "import f7_porventana as F7PW; PMX, PMF, PMC, LABELS = F7PW.carga_pw()  "),
     ("    FR = F7PM.frec_por_moneda(FM, FLAGS, PMC, LVA.ms_reloj(LVA.carga()['D_det_a_DELETE']['p50']), dia)",
      "    FR = F7PW.frec_por_ventana(FM, FLAGS, PMX, PMF, LABELS, LVA.ms_reloj(LVA.carga()['D_det_a_DELETE']['p50']), dia)"),
     ("        r, subs = F7PM.construye_router(K5, KS, BKR, PMC, {cl: (_CT[cl], CFGS[cl], CFGS[cl].nombre_politica) for cl in PMC.grupos}, a, k); _hooks.extend(subs); return r",
      "        _cx = {cl: (_CT[cl], CFGS[cl], CFGS[cl].nombre_politica) for cl in PMX.grupos}; _cf = {cl: (_CT[cl], CFGS[cl], CFGS[cl].nombre_politica) for cl in PMF.grupos}\n"
      "        r, subs = F7PW.construye_router_pw(K5, KS, BKR, _cx, _cf, PMX, PMF, LABELS, a, k); _hooks.extend(subs); return r")]
def fuente():
    raw = open(ORIG, 'rb').read()
    if hashlib.sha256(raw).hexdigest()[:16] != SHA16: raise SystemExit('f7_frec_k6r_v7.py cambio (sha): fail-closed')
    s = raw.decode()
    for old, new in S:
        if s.count(old) != 1: raise SystemExit(f'ancla {old[:40]!r} aparece {s.count(old)} veces (se exige 1): fail-closed')
        s = s.replace(old, new)
    return s
