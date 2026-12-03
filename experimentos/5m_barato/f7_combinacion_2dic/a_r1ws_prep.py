#!/usr/bin/env python3
"""a_r1ws_prep.py DIA [DIA...] -- A_R1ws capturabilidad (3-Dic, engineer). Extrae de sa_ms2/ms2_DIA.npz (solo lectura) lo minimo para evaluar el filtro A EN EL INSTANTE DE DECISION del simulador:
 (1) bid del token 15m (ETH/SOL/XRP) por RECEPCION (q_t_rx; filas sin rx se descartan, nunca se rellenan), comprimido a CAMBIOS de bid (A solo depende del ultimo bid <= t);
 (2) trades WS de los mercados 5m por recepcion (t_t_rx) para R1ws (vol30ws, solo variante).
Salida: a_r1ws_3dic/prep/a15_DIA.npz + a15_DIA.json (manifiesto: sha del npz de entrada, conteos). Idempotente (si el .npz y el .json existen y el sha coincide, no rehace). PESADO ligero: cron_pesado + ulimit -v.
Solo lectura de datos; 0 ordenes, 0 red."""
import hashlib, json, os, sys, time
import numpy as np

SA2 = os.environ.get('SA2_OUT', '/root/polymarket-research-datalogs/sa_ms2/')
OUT = os.environ.get('A_R1WS_PREP', '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/a_r1ws_3dic/prep/')
COINS = ('ETH', 'SOL', 'XRP')


def sha_f(p, n=1 << 24):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        h.update(f.read(n))
    return h.hexdigest()[:16] + f'_{os.path.getsize(p)}'


def comprime_cambios(k, t, b):
    """k,t,b ordenados por (k,t). Conserva la primera fila de cada token y las filas donde cambia el bid (NaN==NaN cuenta como igual)."""
    if len(k) == 0:
        return k, t, b
    ch = np.ones(len(k), bool)
    same_k = k[1:] == k[:-1]
    eq = (b[1:] == b[:-1]) | (np.isnan(b[1:]) & np.isnan(b[:-1]))
    ch[1:] = ~(same_k & eq)
    return k[ch], t[ch], b[ch]


def dia(d):
    src = SA2 + f'ms2_{d}.npz'
    of = OUT + f'a15_{d}.npz'; mf = OUT + f'a15_{d}.json'
    sh = sha_f(src)
    if os.path.exists(of) and os.path.exists(mf):
        try:
            if json.load(open(mf)).get('sha_entrada') == sh:
                print(d, 'ya'); return 0
        except Exception:
            pass
    t0w = time.time()
    z = np.load(src, allow_pickle=True)
    toks = list(z['tokens']); tm = z['tmap']; t0 = int(z['t0'])
    n = len(toks)
    marco = np.array([r[1] for r in tm]); act = np.array([r[0] for r in tm]); lado = np.array([r[4] for r in tm]); mid = np.array([r[2] for r in tm])
    fin = np.array([int(np.datetime64(r[3].replace(' ', 'T').replace('+00:00', '')).astype('datetime64[s]').astype(np.int64)) for r in tm])
    es15 = (marco == '15min') & np.isin(act, COINS)
    qk = z['q_k']; rx = z['q_t_rx']
    m = es15[qk] & (rx >= 0)
    n_sin_rx = int((es15[qk] & (rx < 0)).sum())
    k = qk[m].astype(np.int64); t = rx[m].astype(np.int64) + t0; b = z['q_v0'][m].astype(np.float32)
    o = np.lexsort((np.arange(len(k)), t, k)); k, t, b = k[o], t[o], b[o]
    n_q15 = len(k)
    k, t, b = comprime_cambios(k, t, b)
    # trades 5m por recepcion
    es5 = (marco == '5min') & np.isin(act, COINS)
    tk = z['t_k']; trx = z['t_t_rx']
    mt = es5[tk] & (trx >= 0)
    tk_ = tk[mt].astype(np.int64); tt_ = trx[mt].astype(np.int64) + t0; ts_ = z['t_sz'][mt].astype(np.float32)
    o = np.lexsort((np.arange(len(tk_)), tt_, tk_)); tk_, tt_, ts_ = tk_[o], tt_[o], ts_[o]
    os.makedirs(OUT, exist_ok=True)
    tmp = of + '.tmp.npz'
    np.savez_compressed(tmp, tok_act=act, tok_marco=marco, tok_lado=lado, tok_mid=mid, tok_fin=fin, b_k=k.astype(np.int32), b_t=t, b_v=b, t_k=tk_.astype(np.int32), t_t=tt_, t_sz=ts_)
    os.replace(tmp, of)
    man = dict(dia=d, sha_entrada=sh, entrada=src, n_tokens=n, n_q15_con_rx=n_q15, n_q15_sin_rx_descartadas=n_sin_rx, n_bid_cambios=int(len(k)), n_trades5_con_rx=int(len(tk_)), seg=round(time.time() - t0w, 1), reloj='rx (q_t_rx / t_t_rx) absoluto ms', codigo_sha=hashlib.sha256(open(__file__, 'rb').read()).hexdigest()[:16])
    json.dump(man, open(mf + '.tmp', 'w'), indent=1); os.replace(mf + '.tmp', mf)
    print(d, json.dumps(man)); return 0


if __name__ == '__main__':
    rc = 0
    for d in sys.argv[1:]:
        rc = max(rc, dia(d))
    sys.exit(rc)
