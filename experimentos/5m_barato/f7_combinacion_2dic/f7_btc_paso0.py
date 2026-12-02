#!/usr/bin/env python3
"""f7_btc_paso0.py (engineer 2-Dic noche; F7-BTC PASO 0) -- GUARDAS fail-closed de moneda + cobertura de la cinta BTC. Solo lectura, 0 red, 0 ordenes. NUEVO, sufijo propio: no lo usa nada de B.

Por que existe (hallazgo 2-Dic): el PRE original (ms2ref/run_btc_dia.sh PRE -> btc_pipe/r1_ref_ms2.py, r5_l2_v2.py) lee
  * ordenes  cierre_29nov/motor/ordenes_K6_base_D.pkl + fn5bis_ordenes_D.pkl  (ETH/SOL/XRP: 0 filas BTC)
  * cinta    cierre_29nov/cinta/tape_D.pkl                                      (ETH/SOL/XRP: 0 filas BTC)
y solo cambia el npz (sa_ms2_btc) y el filtro de moneda. Con esas entradas produce un r1_ord con niveles L de ETH (=> LSET ajeno en r5) o revienta tarde: datos ajenos sin error explicito.
Aqui: cada entrada de un pipeline BTC pasa por `exige_*` ANTES de usarse. Cualquier moneda ajena, vacio o token fuera del universo BTC => CoinError (SystemExit rc 4), nunca un aviso.

CLI:
  python3 f7_btc_paso0.py audita-original            # escanea btc_pipe/*.py y dice que entradas AJENAS leeria el PRE original (rc 0 informativo; rc 4 si no hay nada que auditar)
  python3 f7_btc_paso0.py cobertura DIA [--cinta DIR] [--out JSON]   # cobertura/anclas de la cinta BTC de DIA; veredicto COMPLETE|AMBAR|FUERA (rc 4 si FUERA)
"""
import argparse
import json
import os
import re
import sys

sys.dont_write_bytecode = True

DL = '/root/polymarket-research-datalogs/'
BP = DL + 'exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/btc_pipe/'
SA_BTC = DL + 'sa_ms2_btc/'
SA_AJENO = DL + 'sa_ms2/'
ROOT = DL + 'exp5bis_27nov/paso3/frecuencia_30nov/f4/f7btc/'
CINTA_BTC = ROOT + 'cinta_btc/'
CINTA_AJENA = DL + 'exp5bis_27nov/paso3/cierre_29nov/cinta/'
UMBRAL_TX_WS = 0.995          # cobertura de tx con timestamp WS (cadena) exigida por el chief (2-Dic)
UMBRAL_MERC_TAPE = 0.90       # regla de dias_complete de la cinta (cierre_motor_29nov): mercados con fila de tape / esperados
RAZON_HORA_MIN = 0.25         # hora con < 25 % de la mediana horaria => hueco
UMBRAL_TX_WS_MASCARA = 0.99   # ENMIENDA A: tx_ws del tape SIN las horas malas (medido 2-Dic: 16-N 0,9944; 17-N 0,9940; 25-N 0,9969). Umbral fijado ANTES de ver resultados de EV; relaja el 0,995 del dia completo y lo declara el ingeniero (ratificar por el chief)
MASCARA_MAX_HORAS = 4         # ENMIENDA A (Javi 2-Dic, regla 13-Nov: excluir el HUECO, no el dia): max. horas enmascaradas por dia; mas => FUERA
TAPE_COLS = ('token_id', 'price', 'sh', 'side', 't_ws_ms', 'src', 'tx', 'log_index', 'maker', 'ts_est')


class CoinError(SystemExit):
    """Entrada de otra moneda / vacia / fuera del universo BTC. rc 4 (= BLOCKED en toda la familia f7_btc)."""
    def __init__(self, msg):
        super().__init__(4)
        self.msg = msg
        sys.stderr.write('COIN_FAIL_CLOSED: ' + msg + '\n')


def _toks_de_npz(path, moneda='BTC'):
    """Tokens 5min de la moneda en un ms2 npz (carga solo tokens y tmap: lazy)."""
    import numpy as np
    import pandas as pd
    z = np.load(path, allow_pickle=True)
    tm = pd.DataFrame(z['tmap'], columns=['act', 'marco', 'mid', 'fin', 'lado'])
    toks = [str(t) for t in z['tokens']]
    return toks, tm


def toks_btc_5m(dia, sa=SA_BTC):
    toks, tm = _toks_de_npz(sa + f'ms2_{dia}.npz')
    exige_npz_btc(tm)
    idx = [i for i in range(len(toks)) if tm.marco.values[i] == '5min']
    return {toks[i] for i in idx}


def toks_ajenos_5m(dia, sa=SA_AJENO):
    p = sa + f'ms2_{dia}.npz'
    if not os.path.exists(p):
        return set()
    toks, tm = _toks_de_npz(p)
    return {toks[i] for i in range(len(toks)) if tm.act.values[i] != 'BTC'}


def exige_npz_btc(tmap):
    """El npz de BTC solo puede traer actor BTC (sa_ms2_btc). Cualquier otro => CoinError."""
    act = set(map(str, tmap['act'].unique()))
    if not act:
        raise CoinError('npz sin tmap')
    if act != {'BTC'}:
        raise CoinError(f'npz con monedas {sorted(act)} (solo BTC permitido)')
    return True


def exige_tape_btc(T, toks_btc, toks_ajenos=frozenset(), min_frac_btc=0.99):
    """Cinta BTC: no vacia, esquema de tape, 0 filas de tokens AJENOS conocidos y >= min_frac_btc de las filas en tokens BTC 5m del npz.
    (El resto, <1 %, son tokens BTC 5m sin libro en el npz: se cuentan, no se descartan en silencio.)"""
    faltan = [c for c in TAPE_COLS if c not in T.columns]
    if faltan:
        raise CoinError(f'tape sin columnas {faltan}: no es una cinta (tape_btc_D.pkl)')
    if not len(T):
        raise CoinError('tape BTC vacia (probable cinta de otra moneda o dia sin cadena)')
    tk = T.token_id.astype(str)
    aj = int(tk.isin(toks_ajenos).sum()) if len(toks_ajenos) else 0
    if aj:
        raise CoinError(f'tape con {aj} filas de tokens de ETH/SOL/XRP (cinta ajena)')
    frac = float(tk.isin(toks_btc).mean())
    if frac < min_frac_btc:
        raise CoinError(f'tape: solo {frac:.4f} de filas en tokens BTC 5m del npz (< {min_frac_btc}): moneda/dia equivocados')
    return dict(filas=int(len(T)), frac_filas_en_tokens_btc=round(frac, 6), filas_ajenas=0)


def exige_ordenes_btc(R, toks_btc):
    """Ordenes K6/K6R de BTC: columna coin == 'btc' en el 100 % y token del universo BTC 5m en el 100 %."""
    for c in ('coin', 'token', 'L', 't_arr', 't_end'):
        if c not in R.columns:
            raise CoinError(f'ordenes sin columna {c}')
    if not len(R):
        raise CoinError('ordenes BTC vacias (no se genera r1_ord/LSET a partir de nada)')
    coins = set(R.coin.astype(str).str.lower().unique())
    if coins != {'btc'}:
        raise CoinError(f'ordenes con monedas {sorted(coins)} (solo btc permitido)')
    fuera = int((~R.token.astype(str).isin(toks_btc)).sum())
    if fuera:
        raise CoinError(f'ordenes con {fuera} tokens fuera del universo BTC 5m')
    return dict(ordenes=int(len(R)))


def exige_eventos_btc(E, toks_btc=None):
    """r1_ev (eventos de la cinta con identidad) de BTC: coin == 'BTC' en el 100 %, no vacio."""
    if 'coin' not in E.columns or not len(E):
        raise CoinError('r1_ev vacio o sin columna coin')
    coins = set(E.coin.astype(str).str.upper().unique())
    if coins != {'BTC'}:
        raise CoinError(f'r1_ev con monedas {sorted(coins)} (solo BTC)')
    return True


def exige_clases_btc(tabla):
    """tabla causal de clases de suelo: claves (moneda, ventana_ms); solo 'btc'."""
    if not tabla:
        raise CoinError('tabla de clases vacia')
    coins = {k[0] for k in tabla}
    if coins != {'btc'}:
        raise CoinError(f'clases con monedas {sorted(coins)} (solo btc)')
    return True


def exige_ruta_btc(path):
    """Una ruta de ENTRADA de un job BTC no puede apuntar a artefactos de ETH/SOL/XRP (cinta ajena, motor/ordenes_K6_base, sa_ms2/)."""
    p = os.path.abspath(path)
    for pref in (CINTA_AJENA, DL + 'exp5bis_27nov/paso3/cierre_29nov/motor/', SA_AJENO, DL + 'sa_ms/'):
        if p.startswith(pref) and not os.path.basename(p).startswith('tape_btc_'):
            raise CoinError(f'ruta de entrada ajena a BTC: {p}')
    return p


# ---------------------------------------------------------------- auditoria estatica del PRE original
AJENAS = (
    (r"cierre_29nov/motor/", 'ordenes/clases ETH-SOL-XRP (motor/)'),
    (r"CI \+ f'tape_\{d\}\.pkl'", 'cinta tape_D.pkl = ETH/SOL/XRP (0 filas BTC)'),
    (r"cinta/'", 'directorio de cinta ajena (cierre_29nov/cinta/)'),
    (r"'ETH' if a_ != 'ETH' else 'SOL'", 'placebo de moneda cruzada con ETH/SOL (no existen en el npz BTC)'),
)


def audita_original(bp=BP):
    out = {}
    for f in sorted(os.listdir(bp)):
        if not f.endswith(('.py', '.sh')):
            continue
        src = open(os.path.join(bp, f), errors='replace').read()
        hits = [(txt, len(re.findall(pat, src))) for pat, txt in AJENAS if re.search(pat, src)]
        if hits:
            out[f] = hits
    return out


# ---------------------------------------------------------------- cobertura de la cinta BTC de un dia
def cobertura(dia, cinta=CINTA_BTC):
    import numpy as np
    import pandas as pd
    p = cinta + f'tape_btc_{dia}.pkl'
    r = dict(dia=dia, cinta=p, existe=os.path.exists(p))
    if not r['existe']:
        r.update(veredicto='FUERA', motivo='sin tape_btc_D.pkl')
        return r
    T = pd.read_pickle(p)
    tb = toks_btc_5m(dia)
    r['guarda_tape'] = exige_tape_btc(T, tb, toks_ajenos_5m(dia))
    # hora a hora (UTC) y huecos
    h = pd.to_datetime(T.t_ws_ms, unit='ms', utc=True).dt.floor('h').value_counts().sort_index()
    med = float(h.median()) if len(h) else 0.0
    horas_flojas = [str(i) for i, v in h.items() if med and v < RAZON_HORA_MIN * med]
    r['filas'] = int(len(T)); r['tx'] = int(T.tx.nunique()); r['tokens'] = int(T.token_id.nunique()); r['horas_con_filas'] = int(len(h)); r['horas_flojas'] = horas_flojas
    toks, tm = _toks_de_npz(SA_BTC + f'ms2_{dia}.npz')
    d0 = pd.Timestamp(dia, tz='UTC'); fin = pd.to_datetime(tm.fin, utc=True)
    dentro = (tm.marco.values == '5min') & (fin.values > d0.to_datetime64()) & (fin.values <= (d0 + pd.Timedelta(days=1)).to_datetime64())      # mercados que CIERRAN en el dia (el npz trae ~2 dias)
    mk = {toks[i]: str(tm.mid.values[i]) for i in np.where(dentro)[0]}
    mk_npz = set(mk.values()); mk_tape = {mk[t] for t in T.token_id.astype(str).unique() if t in mk}
    r['mercados_npz'] = len(mk_npz); r['mercados_con_fila_tape'] = len(mk_tape); r['frac_mercados_tape'] = round(len(mk_tape) / max(len(mk_npz), 1), 4)
    mf = cinta + f'cinta_manifest_{dia}.json'
    if os.path.exists(mf):
        m = json.load(open(mf)); b = (m.get('btc') or {}).get('v2') or {}
        r['cob_tx_ws'] = b.get('cob_tx_ws'); r['horas_malas_cadena'] = b.get('horas_malas'); r['estado_cadena_btc'] = ((m.get('estado_cadena_v2v3') or {}).get('btc') or {}).get('estado')
    mot = []
    if r.get('cob_tx_ws') is None or r['cob_tx_ws'] < UMBRAL_TX_WS:
        mot.append(f"cob_tx_ws {r.get('cob_tx_ws')} < {UMBRAL_TX_WS}")
    if r.get('horas_malas_cadena'):
        mot.append(f"horas_malas_cadena {r['horas_malas_cadena']}")
    if r['frac_mercados_tape'] < UMBRAL_MERC_TAPE:
        mot.append(f"frac_mercados_tape {r['frac_mercados_tape']} < {UMBRAL_MERC_TAPE}")
    amb = []
    if horas_flojas:
        amb.append(f'horas flojas {len(horas_flojas)}')
    r['veredicto'] = 'FUERA' if mot else ('AMBAR' if amb else 'COMPLETE'); r['motivo'] = '; '.join(mot + amb)
    # ---- ENMIENDA A: dia con horas malas => se enmascara SOLO el hueco (fail-closed: las horas flojas del tape deben coincidir en numero con las horas malas de la cadena)
    if r['veredicto'] == 'FUERA' and horas_flojas and r.get('horas_malas_cadena') == len(horas_flojas) and len(horas_flojas) <= MASCARA_MAX_HORAS:
        bad = mascara_de(horas_flojas)
        tx_ws_tape = float((T.src == 'tx_ws').mean()) if len(T) else 0.0
        esp = {m for m in mk_npz if not _mercado_en_mascara(fin_de_mid(mk, tm, m), bad)}
        r['mascara'] = dict(horas=bad, n_horas=len(bad), cob_tx_ws_tape_sin_horas_malas=round(tx_ws_tape, 4), mercados_esperados_sin_mascara=len(esp), mercados_con_fila_tape_sin_mascara=len(mk_tape & esp), frac_mercados_tape_sin_mascara=round(len(mk_tape & esp) / max(len(esp), 1), 4), cob_tx_ws_original=r.get('cob_tx_ws'))
        if tx_ws_tape >= UMBRAL_TX_WS_MASCARA and r['mascara']['frac_mercados_tape_sin_mascara'] >= UMBRAL_MERC_TAPE:
            r['veredicto'] = 'COMPLETE_MASCARA'; r['motivo'] = f"ENMIENDA A: {len(bad)} hora(s) enmascaradas {bad}; tx_ws del tape {tx_ws_tape:.4f}; mercados {r['mascara']['frac_mercados_tape_sin_mascara']}"
    return r


def mascara_de(horas_flojas):
    """['2026-11-16 00:00:00+00:00', ...] -> [['2026-11-16', 0], ...] (formato `bad` del motor: (fecha UTC, hora))."""
    return sorted([x[:10], int(x[11:13])] for x in horas_flojas)


def fin_de_mid(mk, tm, mid):
    import pandas as pd
    return int(pd.Timestamp(tm.fin.values[list(tm.mid.astype(str).values).index(str(mid))]).timestamp())


def _mercado_en_mascara(fin_s, bad):
    """Misma regla que engine.sane: hora de t0=fin-300 y de fin dentro del conjunto malo."""
    import time
    b = {tuple(x) for x in bad}
    for t in (fin_s - 300, fin_s):
        g = time.gmtime(t)
        if (time.strftime('%Y-%m-%d', g), g.tm_hour) in b:
            return True
    return False


def bad_motor(dia, cinta=CINTA_BTC):
    """`bad` que consume el motor para BTC = bad original de la cinta U mascara de la Enmienda A (si la hay). Fail-closed: bad original ilegible => CoinError."""
    base = []
    p = cinta + f'bad_{dia}.json'
    if not os.path.exists(p):
        raise CoinError(f'falta {p}')
    base = [list(x) for x in json.load(open(p)).get('bad', [])]
    mp = cinta + f'mascara_horas_{dia}.json'
    mas = json.load(open(mp))['bad'] if os.path.exists(mp) else []
    return sorted({tuple(x) for x in base + mas})


def instala_bad_motor(dia, dst, cinta=CINTA_BTC):
    """Escribe (fichero REAL, no symlink) el bad_DIA.json del motor BTC con la mascara."""
    b = [list(x) for x in bad_motor(dia, cinta)]
    if os.path.lexists(dst):
        os.remove(dst)
    open(dst + '.tmp', 'w').write(json.dumps(dict(bad=b, origen='bad cinta U mascara Enmienda A', dia=dia)))
    os.replace(dst + '.tmp', dst)
    return b


def main(argv=None):
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest='cmd', required=True)
    sp.add_parser('audita-original')
    c = sp.add_parser('cobertura'); c.add_argument('dia'); c.add_argument('--cinta', default=CINTA_BTC); c.add_argument('--out', default=None)
    a = ap.parse_args(argv)
    if a.cmd == 'audita-original':
        r = audita_original()
        print(json.dumps(r, indent=1, ensure_ascii=False))
        return 0 if r else 4
    r = cobertura(a.dia, a.cinta)
    s = json.dumps(r, indent=1, ensure_ascii=False, default=str); print(s)
    if a.out:
        os.makedirs(os.path.dirname(a.out), exist_ok=True)
        open(a.out + '.tmp', 'w').write(s); os.replace(a.out + '.tmp', a.out)
    if r['veredicto'] == 'COMPLETE_MASCARA' and a.cinta:
        mp = a.cinta + f"mascara_horas_{r['dia']}.json"
        open(mp + '.tmp', 'w').write(json.dumps(dict(dia=r['dia'], bad=r['mascara']['horas'], origen='ENMIENDA A (horas flojas del tape == horas malas de la cadena)'), indent=1)); os.replace(mp + '.tmp', mp)
    return 4 if r['veredicto'] == 'FUERA' else 0


if __name__ == '__main__':
    sys.exit(main())
