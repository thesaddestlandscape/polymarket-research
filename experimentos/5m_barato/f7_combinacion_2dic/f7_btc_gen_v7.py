#!/usr/bin/env python3
"""f7_btc_gen_v7.py (engineer 3-Dic, G-1 ronda 2: igual que f7_btc_gen.py pero sobre v7 -> f7_frec_k6r_v7_btc.py / f7_runner_v7_btc.py; escribe SUSTITUCIONES_BTC_v7.json, NO toca los ficheros BTC v6 ni su JSON) f7_btc_gen.py [--dry] (engineer 2-Dic noche; F7-BTC) -- genera f7_frec_k6r_v7_btc.py y f7_runner_v7_btc.py por SUSTITUCION DE TEXTO EXACTA sobre f7_frec_k6r_v7.py / f7_runner_v7.py (que NO se tocan: solo se LEEN; sus sellos y mtime no cambian).
Cada sustitucion exige un numero exacto de ocurrencias (si el fuente de B cambia => AssertionError, fail-closed). Mismo patron que exp5bis_27nov/genera_pipe_btc.py (30-Nov) pero sobre la ruta F7 v6 (cupo 8, banda del ejecutor, PCP, K6R30) y con ejes Calma/V6.
Cambios BTC (todos): SA2_OUT=sa_ms2_btc; H=ms2ref/btc_pipe/ (calldata y L2 PROPIOS: si falta calldata.json => error, no {} silencioso); clases causales BTC; set de latencias de la FIRMA BTC; universo ('BTC',); serie Binance BTCUSDT; ConfigK6R con ejes V6/Calma (f7_btc_motor);
escalas de umbral (F7_BTC_SCALE); mezcla de latencia por run en el runner (up y ack de re-arme). Escribe SUSTITUCIONES_BTC.json (sha de origen y destino)."""
import hashlib
import json
import os
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
EXP = '/root/polymarket-research/experimentos/5m_barato/exp5bis_27nov'
sys.path.insert(0, EXP)

FREC_O, RUN_O = 'f7_frec_k6r_v7.py', 'f7_runner_v7.py'
FREC_N, RUN_N = 'f7_frec_k6r_v7_btc.py', 'f7_runner_v7_btc.py'
SA_NEW = '/root/polymarket-research-datalogs/sa_ms2_btc/'
FB_OLD = '($3==\\"ETHUSDT\\"||$3==\\"SOLUSDT\\"||$3==\\"XRPUSDT\\")'
FB_NEW = '$3==\\"BTCUSDT\\"'
ANCLA_ASSERT = "assert ksem in ('K6', 'K6R', 'K6R30') and calma in ('on', 'off') and MODE in ('inf', 'sup')"
ANCLA_IMPORTS = "import cierre_motor_29nov as CM, piloto_m1_m4 as P, engine_v5_ms2 as V5, siml as SL, siml_run as SR\n"
ANCLA_EV = "EV = CM.prepara_motor()\n"

PREAMBULO = '''# ===== PREAMBULO BTC F7 (generado por f7_btc_gen.py; NO editar) =====
os.environ['SA2_OUT'] = %(SA_NEW)r                                    # relojes.Day2 (motor) lee ms2 de BTC: ANTES de importar relojes
os.environ.setdefault('K6R_KDEEP', 'btc=2')                          # k DEEP_PEG BTC = 2 SUPUESTO declarado (K6R_KDEEP=btc=N lo cambia por celda)
import f7_btc_motor as F7B
_INFO = F7B.guardas_runner(dia)                                       # firma BTC sha d7ea23d5 + set 2e0ade9b + dia DEV/EVAL + sin POR_MONEDA/F3: fail-closed (SystemExit)
# =====
'''
BLOQUE_IMPORTS = '''# ===== parches en carga BTC F7 (tras importar los modulos, antes de usarlos) =====
_c0, _p0, _s0 = LVA.carga, LVA.parchea_siml, LVA.sello
LVA.BASE_PATH, LVA.BASE_SHA = _INFO['set_btc'], _INFO['set_btc_sha256']
LVA.carga = lambda path=_INFO['set_btc'], sha=_INFO['set_btc_sha256']: _c0(path, sha)          # set de latencias FIRMADO de BTC (no el de ETH/SOL/XRP)
LVA.parchea_siml = lambda SL_, SR_, coins=('BTC',), por_moneda=True: _p0(SL_, SR_, coins, por_moneda)
LVA.sello = lambda coins=('BTC',), por_moneda=True: _s0(coins, por_moneda)
assert LVA.tabla_por_moneda(coins=('BTC',))['BTC'] == _INFO['tabla'], 'tabla SIM-L BTC != la de FIRMA_LAT_BTC'
BKR.ConfigK6R = F7B.config_btc(BKR)                                                              # ejes Calma on/off y V6 off/on; F3 => ValueError
V5.L2Day.__init__.__defaults__ = (H,)                                                            # L2 de BTC (btc_pipe/l2)
import inspect as _insp
sys.path.insert(0, str(SL.D_RF5)); import rf5_run as _RR
_fb = _insp.getsource(_RR.FB.carga_binance); assert _fb.count(%(FB_OLD)r) == 1, 'awk de carga_binance cambio'
exec(_fb.replace(%(FB_OLD)r, %(FB_NEW)r), _RR.FB.__dict__)                                       # serie Binance BTCUSDT para V5/V6/Calma/G250/F1
import variantes_b as _VB, calma_gate as _CG
_ESC = F7B.escalas(); _ESCAP = F7B.aplica_escalas(_ESC, _VB, _CG)                                # sensibilidad de umbrales (x0,5/x1/x2); sin variable = ETH primario
# =====
'''
BLOQUE_EV = '''# ===== universo BTC del motor =====
_i0 = EV.E4.DayEngV4.__init__
def _i1(self, d, tape_mode, chain=None, bad_hours=None, universe=('BTC',), **kw): _i0(self, d, tape_mode, chain, bad_hours, universe, **kw)
EV.E4.DayEngV4.__init__ = _i1
MCINTA = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7btc/' + ('motor_cinta_sinmasc/' if os.environ.get('F7_BTC_MASCARA') == 'off' else 'motor_cinta/')   # CINTA DE BTC: CM.prepara_motor() apunta EV.PB a la cinta de ETH/SOL/XRP (sin prints BTC => 0 rellenos en silencio): fail-closed
EV.PB = MCINTA; SR.PB_CINTA = MCINTA
_tp = os.path.realpath(MCINTA + f'tape_{dia}.pkl'); assert os.path.basename(_tp) == f'tape_btc_{dia}.pkl' and os.path.isfile(_tp), f'F7-BTC: la cinta del motor no es la de BTC ({_tp}): fail-closed'
# =====
'''
FREC_REGLAS = [
    ("H = BASE + 'ms2ref/'", "H = BASE + 'ms2ref/btc_pipe/'", 1),
    ("os.symlink('/root/polymarket-research-datalogs/exp5bis_27nov/paso3/cierre_29nov/motor/' + f'clases_causales_v34_{dia}.pkl', cls)",
     "(os.path.exists(H + f'clases_btc_v34_{dia}.pkl') or sys.exit(f'F7-BTC: falta {H}clases_btc_v34_{dia}.pkl (genera_clases_btc.py): fail-closed')); os.symlink(H + f'clases_btc_v34_{dia}.pkl', cls)", 1),
    ("    EV.G.capt_outcome = lambda E, k: float('nan')\nEV.G.Tape = V5.TapeTx",
     "    EV.G.capt_outcome = lambda E, k: float('nan')\nelse:                                                                           # DEV: gmap (sa_r1) NO trae mercados BTC -> desenlace OFICIAL de maker_ms_desenlaces_cache.json (clave mid; coincide con gmap en 25-N y 16-N: 0 discrepancias); sin dato = NaN (missing != 0)\n    _GMO = json.load(open('/root/polymarket-research-datalogs/maker_ms_desenlaces_cache.json'))\n    EV.G.capt_outcome = lambda E, k: (float('nan') if _GMO.get(str(E.D.mid[k])) is None else float(_GMO[str(E.D.mid[k])] == E.D.lado[k]))\nEV.G.Tape = V5.TapeTx", 1),
    ("CD = json.load(open(H + 'calldata.json')) if os.path.exists(H + 'calldata.json') else {}", "CD = json.load(open(H + 'calldata.json'))          # BTC: calldata PROPIO obligatorio (r7); ausente => error, nunca {} silencioso", 1),
]
RUN_REGLAS = [
    ("runpy.run_path(os.path.join(AQUI, 'f7_frec_k6r_v7.py'), run_name='__main__')", "runpy.run_path(os.path.join(AQUI, 'f7_frec_k6r_v7_btc.py'), run_name='__main__')", 1),
    ("open(os.path.join(AQUI, 'f7_frec_k6r_v7.py'), 'rb')", "open(os.path.join(AQUI, 'f7_frec_k6r_v7_btc.py'), 'rb')", 1),
    ("os.environ.setdefault('F4_RESUMEN', '1')", "import f7_btc_motor as F7B\n_BTC_LAT = F7B.instala_latencia_btc(cfg, PV, FM, ANCLAS)                       # mezcla BTC por run: up (PCP) y ack de re-arme\nos.environ.setdefault('F4_RESUMEN', '1')", 1),
    ("if sys.argv[1] >= '2026-11-29':", "F7B_ = __import__('f7_btc_motor'); F7B_.guardas_runner(sys.argv[1])\nif sys.argv[1] >= '2026-11-29':", 1),
]
RUN_FINAL = '''
for d in glob.glob(os.path.join(out, '*_' + mode)):                                   # F7-BTC: registro de la mezcla de latencia, firma, set, escalas y V6 (f4_btc_DIA.json) junto a f4_cfg
    json.dump(dict(dia=dia, ruta='F7_BTC', mezcla=_BTC_LAT, firma_sha256=_INFO_BTC['firma_sha256'], set_btc_sha256=_INFO_BTC['set_btc_sha256'], tabla_simL_btc=_INFO_BTC['tabla'], escalas=F7B.escalas(), v6=os.environ.get('F7_BTC_V6', 'off'), kdeep=os.environ.get('K6R_KDEEP', 'btc=2'),
                   f=os.environ.get('K6R_F', 'ninguno'), btc_run=os.environ.get('F7_BTC_RUN', ''), runner_btc_sha=hashlib.sha256(open(__file__, 'rb').read()).hexdigest(), motor_btc_sha=hashlib.sha256(open(os.path.join(AQUI, 'f7_btc_motor.py'), 'rb').read()).hexdigest(),
                   etiqueta='EXPLORATORIO, mezcla por run (4 runs: central inestable), EVAL BTC no independiente, hi INSUFFICIENT'), open(os.path.join(d, f'f4_btc_{dia}.json'), 'w'), indent=1)
'''


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode()).hexdigest()


def aplica(txt, reglas, nombre):
    for viejo, nuevo, n in reglas:
        c = txt.count(viejo)
        assert c == n, f'{nombre}: «{viejo[:70]}» aparece {c} veces (esperado {n}): el fuente de B cambio => fail-closed'
        txt = txt.replace(viejo, nuevo)
    return txt


def genera(aqui=AQUI, escribe=True):
    f = open(os.path.join(aqui, FREC_O), encoding='utf-8').read()
    r = open(os.path.join(aqui, RUN_O), encoding='utf-8').read()
    nf = aplica(f, FREC_REGLAS, FREC_O)
    for anc, bloque in ((ANCLA_ASSERT, PREAMBULO % dict(SA_NEW=SA_NEW)), ):
        assert nf.count(anc) == 1, f'{FREC_O}: ancla del assert {nf.count(anc)} veces'
        nf = nf.replace(anc, bloque + anc, 1)
    assert nf.count(ANCLA_IMPORTS) == 1 and nf.count(ANCLA_EV) == 1, 'anclas de imports/EV'
    nf = nf.replace(ANCLA_IMPORTS, ANCLA_IMPORTS + BLOQUE_IMPORTS % dict(FB_OLD=FB_OLD, FB_NEW=FB_NEW), 1).replace(ANCLA_EV, ANCLA_EV + BLOQUE_EV, 1)
    nf = nf.replace('"""f7_frec_k6r_v7.py', '"""[VARIANTE BTC F7 generada por f7_btc_gen.py] f7_frec_k6r_v7.py', 1)
    nr = aplica(r, RUN_REGLAS, RUN_O)
    nr = nr.replace('"""f7_runner_v7.py', '"""[VARIANTE BTC F7 generada por f7_btc_gen.py] f7_runner_v7.py', 1)
    nr = nr.replace('F7B.instala_latencia_btc', 'F7B.instala_latencia_btc', 1) + RUN_FINAL.replace("_INFO_BTC", "_INFO_BTC")
    nr = nr.replace("F7B_ = __import__('f7_btc_motor'); F7B_.guardas_runner(sys.argv[1])", "F7B_ = __import__('f7_btc_motor'); _INFO_BTC = F7B_.guardas_runner(sys.argv[1])", 1)
    compile(nf, FREC_N, 'exec'); compile(nr, RUN_N, 'exec')
    meta = dict(job='f7_btc_gen', generado_utc=time.strftime('%FT%TZ', time.gmtime()), gen_sha256=sha(open(__file__, 'rb').read()),
                ficheros={FREC_N: dict(origen=FREC_O, sha_origen=sha(f), sha_destino=sha(nf)), RUN_N: dict(origen=RUN_O, sha_origen=sha(r), sha_destino=sha(nr))})
    if escribe:
        for nom, txt in ((FREC_N, nf), (RUN_N, nr)):
            p = os.path.join(aqui, nom); tmp = p + '.tmp'; open(tmp, 'w', encoding='utf-8').write(txt); os.replace(tmp, p)
        tmp = os.path.join(aqui, 'SUSTITUCIONES_BTC_v7.json.tmp'); json.dump(meta, open(tmp, 'w'), indent=1); os.replace(tmp, os.path.join(aqui, 'SUSTITUCIONES_BTC_v7.json'))
    return meta, {FREC_N: nf, RUN_N: nr}


if __name__ == '__main__':
    m, _ = genera(escribe='--dry' not in sys.argv)
    for k, v in m['ficheros'].items():
        print(k, v['sha_destino'][:16], 'desde', v['sha_origen'][:16])
