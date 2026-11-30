#!/usr/bin/env python3
"""genera_pipe_btc.py [--out DIR] [--dry] -- (30-Nov, engineer; prereg B-DEC-K6V2-30NOV-v3 §5 Ruta B / §7.8) genera las VARIANTES BTC de las etapas del pipeline FIRMADAS (r5a_tokens, r5b_extrae, r1_ref_ms2, r5_l2_v2, r6_v2, r7_calldata) y de la simulacion (k6r_v2 -> k6r_btc_v2)
por SUSTITUCION DE TEXTO EXACTA (cada sustitucion exige un numero exacto de ocurrencias; si el fuente cambio => AssertionError, fail-closed). Los originales NO se tocan. Cambian SOLO: moneda (['ETH','SOL','XRP'] -> ['BTC']), origen ms2 (sa_ms2 -> sa_ms2_btc) y directorio de trabajo
(ms2ref/ -> ms2ref/btc_pipe/, con su propio calldata.json: NO muta el calldata.json de ETH/SOL/XRP, cuyo sha esta en el sello de las sims de B). Escribe SUSTITUCIONES.json (sha256 de cada original y de cada variante + lista de sustituciones) para que el chief registre los sha en FIRMAS.
k6r_btc_v2.py = k6r_v2.py + PREAMBULO (gate FIRMA_LAT_BTC fail-closed ANTES de importar nada pesado; SA2_OUT=sa_ms2_btc; K6R_F=F1 y K6R_KDEEP=btc=2 por defecto) + parches en carga (set de latencias BTC firmado, ConfigK6RBTC V5-solo, universo ('BTC',), serie Binance BTCUSDT para V5/F1, L2Day en btc_pipe)."""
import argparse, hashlib, json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
MS = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/'
H_OLD = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/'; H_NEW = H_OLD + 'btc_pipe/'
SA_OLD = "/root/polymarket-research-datalogs/sa_ms2/"; SA_NEW = "/root/polymarket-research-datalogs/sa_ms2_btc/"
MON_OLD = "['ETH', 'SOL', 'XRP']"; MON_NEW = "['BTC']"
# (fichero, [(viejo, nuevo, n_exacto)])
SUST = {
    'r5a_tokens.py': [("/root/polymarket-research-datalogs/sa_ms2/ms2_", "/root/polymarket-research-datalogs/sa_ms2_btc/ms2_", 1), (MON_OLD, MON_NEW, 1)],
    'r5b_extrae.sh': [("cd " + H_OLD.rstrip('/'), "cd " + H_NEW.rstrip('/'), 1)],
    'r1_ref_ms2.py': [("SA2 = '" + SA_OLD + "'", "SA2 = '" + SA_NEW + "'", 1), ("OUT = '" + H_OLD + "'", "OUT = '" + H_NEW + "'", 1), ("isin(" + MON_OLD + ")", "isin(" + MON_NEW + ")", 1)],
    'r5_l2_v2.py': [("H = '" + H_OLD + "'", "H = '" + H_NEW + "'", 1)],
    'r6_v2.py': [("H = '" + H_OLD + "'", "H = '" + H_NEW + "'", 1), ("f'" + SA_OLD + "ms2_{d}.npz'", "f'" + SA_NEW + "ms2_{d}.npz'", 1)],
    'r7_calldata.py': [("H = '" + H_OLD + "'", "H = '" + H_NEW + "'", 1)],
}
FB_OLD = '($3==\\"ETHUSDT\\"||$3==\\"SOLUSDT\\"||$3==\\"XRPUSDT\\")'; FB_NEW = '$3==\\"BTCUSDT\\"'      # texto LITERAL del awk de fase_b_run.carga_binance (con las comillas escapadas del f-string)
K6R_SUST = [("H = BASE + 'ms2ref/'", "H = BASE + 'ms2ref/btc_pipe/'", 1),
            ("'/root/polymarket-research-datalogs/exp5bis_27nov/paso3/cierre_29nov/motor/' + f'clases_causales_v34_{dia}.pkl'", "H + f'clases_btc_v34_{dia}.pkl'", 1)]
ANCLA_IMPORTS = "import cierre_motor_29nov as CM, piloto_m1_m4 as P, engine_v5_ms2 as V5, siml as SL, siml_run as SR\n"
ANCLA_EV = "EV = CM.prepara_motor()\n"
ANCLA_ASSERT = "assert ksem in ('K6', 'K6R', 'K6R30')"

PREAMBULO = '''# ===== PREAMBULO BTC Ruta B (generado por genera_pipe_btc.py; NO editar; prereg B-DEC-K6V2-30NOV-v3 §5) =====
import os as _os, sys as _sys
_sys.dont_write_bytecode = True
_os.environ['SA2_OUT'] = '%(SA_NEW)s'                                   # relojes.Day2 (motor) lee ms2 de BTC (debe fijarse ANTES de importar relojes)
_os.environ.setdefault('K6R_F', 'F1')                                     # F3 -> F1 (F3b BTC = None)
_os.environ.setdefault('K6R_KDEEP', 'btc=2')                              # k DEEP_PEG BTC = 2: SUPUESTO declarado (como ETH)
_sys.path[:0] = ['/root/polymarket-research-dev-bk', '/root/polymarket-research-dev-bk/experimentos/5m_barato/b_k_ejecutor', '%(EXP)s']
import bk_k6r_btc as _BB
_INFO = _BB.lee_firma_lat_btc(_os.environ.get('FIRMA_LAT_BTC'), _os.environ.get('FIRMA_LAT_BTC_SHA'))   # DataBlockedBTC (rc 3) ANTES de importar el motor: sin set de latencias BTC firmado y registrado NO se simula
assert _os.environ['K6R_F'] in ('F1', 'ninguno') and _os.environ['K6R_KDEEP'].replace(' ', '').startswith('btc='), 'ruta BTC: F1|ninguno y K6R_KDEEP=btc=N'
# =====
'''
BLOQUE_IMPORTS = '''# ===== parches en carga BTC (tras importar los modulos, antes de usarlos) =====
_c0, _p0, _s0 = LVA.carga, LVA.parchea_siml, LVA.sello
LVA.BASE_PATH, LVA.BASE_SHA = _INFO['set_btc'], _INFO['set_btc_sha256']
LVA.carga = lambda path=_INFO['set_btc'], sha=_INFO['set_btc_sha256']: _c0(path, sha)          # el set del ensayo BTC FIRMADO (no el base de ETH/SOL/XRP)
LVA.parchea_siml = lambda SL_, SR_, coins=('BTC',), por_moneda=True: _p0(SL_, SR_, coins, por_moneda)
LVA.sello = lambda coins=('BTC',), por_moneda=True: _s0(coins, por_moneda)
assert LVA.tabla_por_moneda(coins=('BTC',))['BTC'] == _INFO['tabla'], 'tabla SIM-L BTC != la de FIRMA_LAT_BTC'
BKR.ConfigK6R = lambda k, calma, f, b: (_ for _ in ()).throw(AssertionError('BTC Ruta B: Calma OFF')) if calma else _BB.ConfigK6RBTC(k, f, b)   # V5 solo, F1|ninguno, Calma/V6 OFF
V5.L2Day.__init__.__defaults__ = ('%(H_NEW)s',)                                                  # L2 de BTC (r5_l2_v2 btc_pipe)
import inspect as _insp
_sys.path.insert(0, str(SL.D_RF5)); import rf5_run as _RR
_fb = _insp.getsource(_RR.FB.carga_binance); assert _fb.count(%(FB_OLD)r) == 1, 'awk de carga_binance cambio'
exec(_fb.replace(%(FB_OLD)r, %(FB_NEW)r), _RR.FB.__dict__)                                       # serie Binance BTCUSDT para V5/F1
# =====
'''
BLOQUE_EV = '''# ===== universo BTC del motor =====
_i0 = EV.E4.DayEngV4.__init__
def _i1(self, d, tape_mode, chain=None, bad_hours=None, universe=('BTC',), **kw): _i0(self, d, tape_mode, chain, bad_hours, universe, **kw)
EV.E4.DayEngV4.__init__ = _i1
# =====
'''


def sha(b): return hashlib.sha256(b if isinstance(b, bytes) else b.encode()).hexdigest()


def aplica(txt, reglas, nombre):
    for viejo, nuevo, n in reglas:
        c = txt.count(viejo)
        assert c == n, f'{nombre}: «{viejo[:70]}» aparece {c} veces (esperado {n}): el fuente firmado cambio => fail-closed'
        txt = txt.replace(viejo, nuevo)
    return txt


def genera(ms=MS, out=None, escribe=True):
    out = out or (ms + 'btc_pipe/'); res = {}; salida = {}
    for f, reglas in SUST.items():
        o = open(ms + f, encoding='utf-8').read(); n = aplica(o, reglas, f); salida[f] = n
        res[f] = dict(sha_original=sha(o), sha_variante=sha(n), sustituciones=[dict(viejo=v, nuevo=w, n=c) for v, w, c in reglas])
    o = open(ms + 'motor_v2/k6r_v2.py', encoding='utf-8').read(); n = aplica(o, K6R_SUST, 'k6r_v2.py')
    for anc, bloque in ((ANCLA_IMPORTS, BLOQUE_IMPORTS % dict(H_NEW=H_NEW, FB_OLD=FB_OLD, FB_NEW=FB_NEW)), (ANCLA_EV, BLOQUE_EV)):
        assert n.count(anc) == 1, f'k6r_v2.py: ancla {anc[:50]!r} {n.count(anc)} veces'
        n = n.replace(anc, anc + bloque)
    assert n.count(ANCLA_ASSERT) == 1, 'k6r_v2.py: ancla del assert de ksem'
    # el preambulo va ANTES de `assert ksem ...` y tras `dia, ksem, calma = ...` (las env se leen despues); se inserta justo antes del assert de ksem
    n = n.replace(ANCLA_ASSERT, PREAMBULO % dict(SA_NEW=SA_NEW, EXP=HERE) + ANCLA_ASSERT, 1)
    n = n.replace('"""k6r_v2.py DIA K_SEM', '"""[VARIANTE BTC RUTA B generada por genera_pipe_btc.py] k6r_v2.py DIA K_SEM', 1)
    salida['k6r_btc_v2.py'] = n
    res['k6r_btc_v2.py'] = dict(sha_original=sha(o), sha_variante=sha(n), sustituciones=[dict(viejo=v, nuevo=w, n=c) for v, w, c in K6R_SUST] + ['preambulo', 'bloque_imports', 'bloque_universo'])
    for k, v in salida.items(): compile(v, k, 'exec') if k.endswith('.py') else None
    if escribe:
        os.makedirs(out + 'l2', exist_ok=True)
        for k, v in salida.items():
            p = out + k; tmp = p + '.tmp'; open(tmp, 'w', encoding='utf-8').write(v); os.replace(tmp, p)
            if k.endswith('.sh'): os.chmod(p, 0o755)
        meta = dict(job='genera_pipe_btc', generado_utc=time.strftime('%FT%TZ', time.gmtime()), codigo_sha256=sha(open(__file__, 'rb').read()), ms=ms, out=out, ficheros=res)
        tmp = out + 'SUSTITUCIONES.json.tmp'; json.dump(meta, open(tmp, 'w'), indent=1); os.replace(tmp, out + 'SUSTITUCIONES.json')
    return res, salida


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--out'); ap.add_argument('--dry', action='store_true'); a = ap.parse_args()
    r, _ = genera(out=a.out, escribe=not a.dry)
    for k, v in r.items(): print(k, v['sha_variante'][:16], 'desde', v['sha_original'][:16])
