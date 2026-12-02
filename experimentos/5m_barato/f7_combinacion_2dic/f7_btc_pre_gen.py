#!/usr/bin/env python3
"""f7_btc_pre_gen.py [--dry] (engineer 2-Dic noche; F7-BTC PASO 0) -- genera el PRE BTC PROPIO (r1/r5) con ENTRADAS SOLO-BTC y guardas de moneda fail-closed, por SUSTITUCION EXACTA (con conteo; si un conteo no es el esperado => error)
sobre las variantes BTC ya existentes de btc_pipe/ (r1_ref_ms2.py, r5_l2_v2.py; sus sha se comprueban). No modifica ni escribe en btc_pipe/ ni en nada de B. Salida: f7btc/pre/code/{r1_ref_ms2_btc.py, r5_l2_v2_btc.py, SUSTITUCIONES_PRE_BTC.json}.
Cambios (todos): cinta -> f7btc/cinta_btc/tape_btc_D.pkl (reconstruida aqui, no la de cierre_29nov); ordenes -> f7btc/pre/ordenes/{ordenes_K6_base,fn5bis_ordenes}_D.pkl (contrato: las produce el PASO 0-ORDENES; si faltan => rc 4, nunca las de ETH/SOL/XRP);
clases -> btc_pipe/clases_btc_v34_D.pkl; placebo de moneda cruzada ETH/SOL desactivado (cross_k=-1); y guardas exige_* (npz/ordenes/clases/tape/eventos solo BTC) antes de usar cada entrada. r6/r7 (btc_pipe/, ya BTC: leen r1_ord/r5_*) no se regeneran."""
import hashlib
import json
import os
import sys

sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import f7_btc_paso0 as G0  # noqa: E402

BP = G0.BP
PRE = G0.ROOT + 'pre/'
OUTC = PRE + 'code/'
ORD = PRE + 'ordenes/'
CI_AJ = "'/root/polymarket-research-datalogs/exp5bis_27nov/paso3/cierre_29nov/cinta/'"
M_AJ = "'/root/polymarket-research-datalogs/exp5bis_27nov/paso3/cierre_29nov/motor/'"
HDR = f"import sys as _s; _s.path.insert(0, {AQUI!r}); import f7_btc_paso0 as G0   # F7-BTC PASO 0: guardas de moneda\n"

R1 = [
    ("import sys, json, glob, numpy as np, pandas as pd\n", "import sys, json, glob, numpy as np, pandas as pd\n" + HDR, 1),
    (f"M = {M_AJ}; CI = {CI_AJ}", f"M = {ORD!r}; CI = {G0.CINTA_BTC!r}; BPD = {BP!r}", 1),
    ("R = pd.read_pickle(M + f'ordenes_K6_base_{d}.pkl')", "G0.exige_ruta_btc(M + f'ordenes_K6_base_{d}.pkl'); R = pd.read_pickle(M + f'ordenes_K6_base_{d}.pkl')", 1),
    ("CLS = pd.read_pickle(M + f'clases_causales_v34_{d}.pkl')", "CLS = pd.read_pickle(BPD + f'clases_btc_v34_{d}.pkl'); G0.exige_clases_btc(CLS)", 1),
    ("k5 = np.where((tm.marco == '5min') & tm.act.isin(['BTC']))[0]; tokidx = {t: i for i, t in enumerate(toks)}",
     "G0.exige_npz_btc(tm); k5 = np.where((tm.marco == '5min') & tm.act.isin(['BTC']))[0]; tokidx = {t: i for i, t in enumerate(toks)}; TOKS_BTC = {toks[i] for i in k5}; AJ = G0.toks_ajenos_5m(d); G0.exige_ordenes_btc(R, TOKS_BTC)", 1),
    ("T = pd.read_pickle(CI + f'tape_{d}.pkl'); T = T[T.side == 0].copy();", "T = pd.read_pickle(CI + f'tape_btc_{d}.pkl'); G0.exige_tape_btc(T, TOKS_BTC, AJ); T = T[T.side == 0].copy();", 1),
    ("cross_k[i] = key.get(('ETH' if a_ != 'ETH' else 'SOL', f_, l_), -1)", "cross_k[i] = -1   # BTC: sin moneda cruzada (placebo ref_x no aplica)", 1),
    ("E['t_ev'] = E.tx.map(tev).fillna(-1).astype(np.int64); E['coin'] = tm.act.values[E.k.values]", "E['t_ev'] = E.tx.map(tev).fillna(-1).astype(np.int64); E['coin'] = tm.act.values[E.k.values]; G0.exige_eventos_btc(E)", 1),
]
R5 = [
    ("import os, shutil; d = sys.argv[1];", HDR + "import os, shutil; d = sys.argv[1];", 1),
    (f"CI = {CI_AJ}", f"CI = {G0.CINTA_BTC!r}", 1),
    ("E = pd.read_pickle(H + f'r1_ev_{d}.pkl')\n", "E = pd.read_pickle(H + f'r1_ev_{d}.pkl'); G0.exige_eventos_btc(E)\n", 1),
    ("T = pd.read_pickle(CI + f'tape_{d}.pkl'); T = T[T.side == 0];", "T = pd.read_pickle(CI + f'tape_btc_{d}.pkl'); G0.exige_tape_btc(T, G0.toks_btc_5m(d), G0.toks_ajenos_5m(d)); T = T[T.side == 0];", 1),
]
JOBS = (('r1_ref_ms2.py', 'r1_ref_ms2_btc.py', R1), ('r5_l2_v2.py', 'r5_l2_v2_btc.py', R5))


def sha(b):
    return hashlib.sha256(b).hexdigest()


def genera(dry=False, bp=BP, out=OUTC):
    rep = {}
    for orig, nuevo, subs in JOBS:
        src = open(bp + orig).read(); s = src; det = []
        for viejo, nv, n in subs:
            c = s.count(viejo)
            if c != n:
                raise SystemExit(f'GEN_FAIL {orig}: patron {viejo[:60]!r} aparece {c} veces (esperado {n}): btc_pipe cambio; no se genera nada')
            s = s.replace(viejo, nv); det.append(dict(viejo=viejo[:90], n=n))
        for prohibido in ("'ETH', 'SOL', 'XRP'", "cierre_29nov/motor/", "cierre_29nov/cinta/", "f'tape_{d}.pkl'"):
            if prohibido in s.replace(M_AJ, '').replace(CI_AJ, ''):
                raise SystemExit(f'GEN_FAIL {orig}: queda referencia ajena {prohibido!r} tras sustituir')
        rep[nuevo] = dict(origen=orig, sha_origen=sha(src.encode()), sha_generado=sha(s.encode()), sustituciones=det)
        if not dry:
            os.makedirs(out, exist_ok=True); open(out + nuevo + '.tmp', 'w').write(s); os.replace(out + nuevo + '.tmp', out + nuevo)
    if not dry:
        json.dump(dict(job='f7_btc_pre_gen', ficheros=rep), open(out + 'SUSTITUCIONES_PRE_BTC.json', 'w'), indent=1)
    return rep


if __name__ == '__main__':
    r = genera('--dry' in sys.argv)
    print(json.dumps({k: (v['sha_origen'][:12], v['sha_generado'][:12]) for k, v in r.items()}))
