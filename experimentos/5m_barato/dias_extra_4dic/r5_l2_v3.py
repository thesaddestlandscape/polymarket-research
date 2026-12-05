#!/usr/bin/env python3
"""r5_l2_v3.py (4-Dic, engineer dias extra: COPIA de r5_l2_v2.py con el L2 leido de R5_L2D (defecto ms2ref/l2v3/, salida de r5b_extrae_v3.sh); sin otro cambio de logica) / r5_l2_v2.py DIA [SUFIJO] -- (30-Nov) MISMA SALIDA que r5_l2.py pero por TROZOS: el L2 del dia se enruta a NB cubos por k%NB (disco, binario compacto) y cada cubo se procesa por separado (pico ~1/NB). SUFIJO opcional se anade a los nombres de salida (prueba de equivalencia).
r5_l2.py DIA -- (a) identidad tx<->libro POR NIVEL con L2 (libro5_ms, t_ms EXCHANGE): cada nivel p del tx (cinta = on-chain, maker BUY) con S_p exacto (±0,015) debe tener UNA fila d (token, B, p) con
prev-new == S_p en [t_ev-W2_hi, t_ev-W2_lo] (W2 = p1..p99 de casados unicos npr1, guardia -50..300) y todos los niveles en el mismo t_ms. 0 filas: lote (suma con otros tx del mismo token/precio a <=100 ms).
Se combina con la identidad top de r1 (sa_ms2): L2 unico; o top unico y compatible con L2 (sin L2 / sin delta / su t entre candidatos L2); discrepancia => 'conflicto' (sin identidad). Nunca 'el mas cercano'.
(b) on-chain por hash: cobertura por moneda (onchain_fills V1 0xe111 + v3 0xe333), tx propias (wallets propias) excluidas, lado/token del tomador.
(c) tabla L2 por (k, precio) con prev para la cola (r6). Solo lee fuentes; escribe ms2ref/r5_*_DIA.pkl/json."""
import sys, json, glob, numpy as np, pandas as pd
import os, shutil; d = sys.argv[1]; SFX = sys.argv[2] if len(sys.argv) > 2 else ''; NB = int(os.environ.get('R5_NB', '8')); H = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/'; CI = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/cierre_29nov/cinta/'
HO = os.environ.get('R5_OUT', H).rstrip('/') + '/'; os.makedirs(HO, exist_ok=True)   # ronda 17: salidas en R5_OUT (directorio propio de la corrida); sin variable = ms2ref como antes
L2D = os.environ.get('R5_L2D', H + 'l2v3/'); DL = '/root/polymarket-research-datalogs/'; TOLP = 0.0049; TOLS = 0.015; PMAX = 0.60; G_LO, G_HI = -50, 300
OWN = {'0x659a40ff9920febc5a66836213040924343d297f', '0xb6ede3a699f73cbe7f8a221c2cdacebfdf02028b'}; EXCH = {'0xe111180000d2663c0091e4f400237545b87b996b', '0xe3333700ca9d93003f00f0f71f8515005f6c00aa'}
E = pd.read_pickle(H + f'r1_ev_{d}.pkl')
T = pd.read_pickle(CI + f'tape_{d}.pkl'); T = T[T.side == 0]; T['p3'] = T.price.round(3); T = T[T.tx.isin(set(E.tx))]
lev = T.groupby(['token_id', 'tx', 'p3']).sh.sum()
# ---- L2 por cubos (k % NB). Pasada 1: enrutar el CSV de deltas a ficheros binarios por cubo (mismo filtro PMAX y mismos casts que r5_l2.py); orden de entrada preservado dentro de cada cubo.
from array import array
T0 = int(pd.Timestamp(d, tz='UTC').timestamp() * 1000) - 3600000
LSET = set(np.round(pd.read_pickle(H + f'r1_ord_{d}.pkl').L.values * 1000).astype(int).tolist())
TMP = HO + f'tmp_r5v2_{d}{SFX}/'; shutil.rmtree(TMP, ignore_errors=True); os.makedirs(TMP)
REC = np.dtype([('f', 'i1'), ('k', 'i2'), ('t', 'i4'), ('seq', 'i4'), ('pk', 'i2'), ('s', 'f4')])
fh = [open(TMP + f'd_{b}.bin', 'wb') for b in range(NB)]
for ch in pd.read_csv(L2D + f'd_{d}.csv', header=None, names=['f', 'k', 't', 'seq', 'p', 's'], dtype={'f': np.int8, 'k': np.int16, 't': np.int64, 'seq': np.int64, 'p': np.float32, 's': np.float32}, chunksize=4000000):
    ch = ch[ch.p <= PMAX]; n_ = len(ch)
    if n_:
        a_ = np.empty(n_, REC); a_['f'] = ch.f.values; a_['k'] = ch.k.values.astype(np.int16); a_['t'] = (ch.t.values - T0).astype(np.int32); a_['seq'] = ch.seq.values.astype(np.int32)
        a_['pk'] = np.round(ch.p.values * 1000).astype(np.int16); a_['s'] = ch.s.values; bk_ = a_['k'].astype(np.int64) % NB
        for b in range(NB):
            m_ = bk_ == b
            if m_.any(): a_[m_].tofile(fh[b])
    del ch
for x in fh: x.close()
# snapshots: mismas estructuras que r5_l2.py pero por cubo
snb = [dict() for _ in range(NB)]; smk = [dict() for _ in range(NB)]
for f_, k_, t_, q_, b_ in pd.read_csv(L2D + f's_{d}.csv', header=None, names=['f', 'k', 't', 'seq', 'b'], dtype={'b': str}).itertuples(index=False):
    cb = int(k_) % NB; smk[cb].setdefault(int(f_), []).append((k_, t_ - T0, q_))
    if isinstance(b_, str):
        L_ = snb[cb].setdefault(int(f_), [array('h'), array('i'), array('i'), array('h'), array('f')])
        for x in b_.split(';'):
            if x:
                p, s_ = x.split(':'); pk_ = int(round(float(p) * 1000))
                if pk_ <= PMAX * 1000: L_[0].append(k_); L_[1].append(t_ - T0); L_[2].append(q_); L_[3].append(pk_); L_[4].append(float(s_))
BK = {}; OUTR = []; SMOUT = []; NKEY = 0
for cb in range(NB):
    arr = np.fromfile(TMP + f'd_{cb}.bin', REC); os.remove(TMP + f'd_{cb}.bin'); KEY = []; TT = []; DE = []; SS = []
    for f in sorted(set(np.unique(arr['f']).tolist()) | set(snb[cb]) | set(smk[cb])):
        mf = arr['f'] == f; sb = snb[cb].pop(f, None)
        k = np.concatenate([arr['k'][mf]] + ([np.frombuffer(sb[0], np.int16)] if sb else [])).astype(np.int32)
        t = np.concatenate([arr['t'][mf]] + ([np.frombuffer(sb[1], np.int32)] if sb else []))
        q = np.concatenate([arr['seq'][mf]] + ([np.frombuffer(sb[2], np.int32)] if sb else []))
        pk = np.concatenate([arr['pk'][mf]] + ([np.frombuffer(sb[3], np.int16)] if sb else [])).astype(np.int32)
        sz = np.concatenate([arr['s'][mf]] + ([np.frombuffer(sb[4], np.float32)] if sb else []))
        nd = int(mf.sum()); snap = np.zeros(len(k), bool); snap[nd:] = True; del sb, mf
        if len(k) == 0:                                              # f solo con marcadores de snapshot (sin filas de datos en este cubo)
            SM_ = np.array(smk[cb].pop(f, []), dtype=np.int64).reshape(-1, 3); SM_ = SM_[np.lexsort((SM_[:, 2], SM_[:, 0]))] if len(SM_) else SM_
            if len(SM_): SMOUT.append(pd.DataFrame({'f': np.int8(f), 'k': SM_[:, 0].astype(np.int16), 't': SM_[:, 1] + T0, 'seq': SM_[:, 2]}))
            continue
        o = np.lexsort((q, pk, k)); k, t, q, pk, sz, snap = k[o], t[o], q[o], pk[o], sz[o], snap[o]; del o
        g = k * 1000 + pk; same = np.r_[False, g[1:] == g[:-1]]
        prev_s = np.where(same, np.r_[np.float32(np.nan), sz[:-1]], np.nan).astype(np.float32); prev_q = np.where(same, np.r_[-1, q[:-1]], -1).astype(np.int32)
        SM_ = np.array(smk[cb].pop(f, []), dtype=np.int64).reshape(-1, 3); SM_ = SM_[np.lexsort((SM_[:, 2], SM_[:, 0]))] if len(SM_) else SM_
        ks = SM_[:, 0] if len(SM_) else np.zeros(0, np.int64); key_s = ks * 10**10 + (SM_[:, 2] if len(SM_) else 0); key = k.astype(np.int64) * 10**10 + q
        j = np.searchsorted(key_s, key, 'left') - 1; has = (j >= 0) & (ks[np.maximum(j, 0)] == k) if len(ks) else np.zeros(len(k), bool)
        last_snap = np.where(has, SM_[np.maximum(j, 0), 2], -1) if len(ks) else np.full(len(k), -1); del key, j
        prev = np.where(~has, prev_s, np.where(prev_q >= last_snap, np.nan_to_num(prev_s, nan=0.0), 0.0)).astype(np.float32); del prev_s, prev_q, has, last_snap
        m = ~snap; KEY.append(g[m].astype(np.int32)); TT.append(t[m]); DE.append((prev - sz)[m].astype(np.float32)); SS.append(sz[m])
        mo = np.isin(pk, list(LSET))
        OUTR.append(pd.DataFrame({'f': np.int8(f), 'k': k[mo].astype(np.int16), 'pk': pk[mo].astype(np.int16), 't': t[mo].astype(np.int64) + T0, 'seq': q[mo], 's': sz[mo], 'snap': snap[mo]}))
        if len(SM_): SMOUT.append(pd.DataFrame({'f': np.int8(f), 'k': SM_[:, 0].astype(np.int16), 't': SM_[:, 1] + T0, 'seq': SM_[:, 2]}))
        del k, t, q, pk, sz, snap, g, same, prev, m, mo
    del arr
    K_ = np.concatenate(KEY) if KEY else np.zeros(0, np.int32); T_ = np.concatenate(TT) if TT else np.zeros(0, np.int32); D_ = np.concatenate(DE) if DE else np.zeros(0, np.float32); S_ = np.concatenate(SS) if SS else np.zeros(0, np.float32); del KEY, TT, DE, SS
    o = np.lexsort((T_, K_)); BK[cb] = (K_[o], T_[o], D_[o], S_[o]); NKEY += len(K_); del K_, T_, D_, S_, o
shutil.rmtree(TMP, ignore_errors=True)
OUTc = pd.concat(OUTR, ignore_index=True); del OUTR
OUTc = OUTc.iloc[np.lexsort((OUTc.seq.values, OUTc.pk.values, OUTc.k.values, OUTc.f.values))].reset_index(drop=True); OUTc.to_pickle(HO + f'r5_l2_{d}{SFX}.pkl'); del OUTc
SMc = pd.concat(SMOUT, ignore_index=True); del SMOUT
SMc = SMc.iloc[np.lexsort((SMc.seq.values, SMc.k.values, SMc.f.values))].reset_index(drop=True); SMc.to_pickle(HO + f'r5_snap_{d}{SFX}.pkl')
cov = {}                                                     # cobertura: por token, intervalos [primer, ultimo] t (rel) de cada fichero, a partir de snapshots
for (f_, k_), g_ in SMc.groupby(['f', 'k']): cov.setdefault(int(k_), []).append((int(g_.t.min()) - T0, int(g_.t.max()) - T0 + 600000))
# ---- on-chain por hash
fs = (sorted(glob.glob(DL + f'keep_onchain_re_as_b/onchain_fills_{d}*.csv.gz')) + sorted(glob.glob(DL + f'onchain_fills_{d}*.csv.gz')) + sorted(glob.glob(DL + f'onchain_fills_v3_{d}.csv.gz')) +
      sorted(glob.glob(DL + f'keep_onchain_v3/onchain_fills_v3_{d}.csv.gz')))
txs = set(E.tx); oc = []
for f_ in fs:
    for ch in pd.read_csv(f_, dtype={'tx': str, 'maker': str, 'taker': str, 'token_id': str}, chunksize=1000000):
        oc.append(ch[ch.tx.isin(txs)])
OC = pd.concat(oc, ignore_index=True).drop_duplicates(['tx', 'log_index']) if oc else pd.DataFrame(columns=['tx'])
OC['maker'] = OC.maker.str.lower(); OC['taker'] = OC.taker.str.lower()
own_tx = set(OC[OC.maker.isin(OWN) | OC.taker.isin(OWN)].tx)
tk = OC[OC.taker.isin(EXCH)].drop_duplicates('tx').set_index('tx')                  # fila de la orden TOMADORA (taker = exchange)
E['oc'] = E.tx.isin(set(OC.tx)); E['propia'] = E.tx.isin(own_tx); E['tk_wallet'] = E.tx.map(tk.maker); E['tk_side'] = E.tx.map(tk.side); E['tk_token'] = E.tx.map(tk.token_id)
# ---- casado L2
def cands(k, pk, lo_, hi_, S_):
    KEY, TT, DE, SS = BK[int(k) % NB]
    kk = np.int32(int(k) * 1000 + int(pk)); i0 = np.searchsorted(KEY, kk, 'left'); i1 = np.searchsorted(KEY, kk, 'right')   # escalar int32: sin copiar KEY
    if i1 <= i0: return None
    t = TT[i0:i1]; j0 = np.searchsorted(t, np.int32(lo_ - T0), 'left'); j1 = np.searchsorted(t, np.int32(hi_ - T0), 'right'); m = np.abs(DE[i0 + j0:i0 + j1] - S_) <= TOLS
    return (t[j0:j1][m].astype(np.int64) + T0), SS[i0 + j0:i0 + j1][m]
def cubierto(k, t_):
    return any(a_ <= t_ - T0 <= b_ for a_, b_ in cov.get(int(k), []))
tok_of = {}
for l in open(L2D + f'tok_{d}.txt'): a_, b_ = l.split(); tok_of[int(b_)] = a_
def niveles(i):
    r = E.loc[i]; x = lev.loc[(tok_of[r.k], r.tx)] if (tok_of.get(r.k), r.tx) in lev.index.droplevel(2) else None
    return {int(round(p * 1000)): float(s) for p, s in x.items()} if x is not None else {}
LV = {}
levd = {}
for (tok, tx, p), s in lev.items(): levd.setdefault((tok, tx), {})[int(round(p * 1000))] = float(s)
def match(i, wl, wh):
    r = E.loc[i]; L_ = levd.get((tok_of[r.k], r.tx), {})
    if r.t_ev < 0: return 'sinev', None, None
    if not cubierto(r.k, r.t_ev): return 'sin_L2', None, None
    ts = []; vac = None
    for pk, S_ in L_.items():
        c = cands(r.k, pk, r.t_ev - wh, r.t_ev - wl, S_)
        u = set() if c is None else set(c[0].tolist())
        ts.append(u)
        if pk == int(round(r.pmin * 1000)) and c is not None and len(u) == 1: vac = bool(c[1][c[0] == list(u)[0]].min() <= 1e-6)
    if not ts: return 'sin_niveles', None, None
    if all(len(u) == 1 for u in ts) and len(set.union(*ts)) == 1: return 'id', int(list(ts[0])[0]), vac
    if any(len(u) == 0 for u in ts): return 'sin_delta', set.union(*ts), None
    return 'amb', set.union(*ts), None
# pasada guardia -> W2
dex = []
for i in E.index[(E.npr == 1) & (E.t_ev >= 0)]:
    st, t_, _ = match(i, G_LO, G_HI)
    if st == 'id': dex.append(E.at[i, 't_ev'] - t_)
W2 = (int(np.floor(np.percentile(dex, 1))), int(np.ceil(np.percentile(dex, 99)))) if len(dex) >= 200 else (G_LO, G_HI)
st2 = []; t2 = []; v2 = []; cs = []
for i in E.index:
    s_, t_, v_ = match(i, *W2); st2.append(s_); t2.append(t_ if s_ == 'id' else -1); v2.append(v_); cs.append(t_ if isinstance(t_, set) else None)
E['l2_st'] = st2; E['l2_t'] = t2; E['l2_vac'] = v2
# lote: niveles sin delta exacto => suma con otros tx del mismo token y precio a <=100 ms
ev_by = {k: g_ for k, g_ in E[E.t_ev >= 0].groupby('k')}
for i in E.index[E.l2_st == 'sin_delta']:
    r = E.loc[i]; L_ = levd.get((tok_of[r.k], r.tx), {})
    if len(L_) != 1: continue
    pk, S_ = list(L_.items())[0]; g_ = ev_by[r.k]; pr = g_[(g_.index != i) & ((g_.t_ev - r.t_ev).abs() <= 100) & ((g_.pmin * 1000).round() == pk) & (g_.npr == 1)]
    if not len(pr): continue
    pr = pr.assign(dt=(pr.t_ev - r.t_ev).abs()).sort_values('dt'); acc = S_; ok = None
    for m_ in range(min(3, len(pr))):
        acc += float(levd.get((tok_of[r.k], pr.tx.values[m_]), {}).get(pk, 0)); c = cands(r.k, pk, r.t_ev - W2[1], r.t_ev - W2[0], acc)
        if c is not None and len(set(c[0].tolist())) == 1: ok = (int(c[0][0]), bool(c[1].min() <= 1e-6)); break
    if ok: E.at[i, 'l2_st'] = 'id_lote'; E.at[i, 'l2_t'] = ok[0]; E.at[i, 'l2_vac'] = ok[1]
# combinacion top (r1) + L2
fin = []; tlf = []; vf = []
for i, r in enumerate(E.itertuples()):
    top = r.idn == 'id'; l2 = r.l2_st in ('id', 'id_lote')
    if r.propia: fin.append('propia'); tlf.append(-1); vf.append(False); continue
    if l2 and top and r.l2_t != r.tl_ex: fin.append('conflicto'); tlf.append(-1); vf.append(False)
    elif l2: fin.append('id_l2' if r.l2_st == 'id' else 'id_lote'); tlf.append(r.l2_t); vf.append(bool(r.l2_vac) if r.l2_vac is not None else bool(r.V))
    elif top and (r.l2_st in ('sin_L2', 'sin_delta', 'sin_niveles') or (cs[i] is not None and r.tl_ex in cs[i])):
        fin.append('id_top'); tlf.append(r.tl_ex); vf.append(bool(r.V))
    elif top: fin.append('conflicto'); tlf.append(-1); vf.append(False)
    else: fin.append('sin:' + (r.l2_st if r.l2_st != 'id' else r.idn) + '|top_' + r.idn); tlf.append(-1); vf.append(False)
E['idn2'] = fin; E['tl2'] = tlf; E['V2'] = vf; isid = E.idn2.str.startswith('id')
wl, wh = W2; lo = np.where(isid, E.tl2, np.where(E.t_ev >= 0, E.t_ev - wh, E.lo)); hi = np.where(isid, E.tl2, np.where(E.t_ev >= 0, E.t_ev - wl, E.hi))
E['lo2'] = lo; E['hi2'] = hi
E.to_pickle(HO + f'r5_ev_{d}{SFX}.pkl')
res = dict(dia=d, W2=list(W2), n_dex=len(dex), L2_filas=int(NKEY), por_moneda={})
for c, g_ in E.groupby('coin'):
    res['por_moneda'][c] = dict(n_tx=int(len(g_)), oc_cobertura=round(float(g_.oc.mean()), 4), propias=int(g_.propia.sum()), id_antes=round(float((g_.idn == 'id').mean()), 4), id_despues=round(float(g_.idn2.str.startswith('id').mean()), 4),
                                idn2={k_: int(v) for k_, v in g_.idn2.value_counts().items()})
json.dump(res, open(HO + f'r5_dia_{d}{SFX}.json', 'w'), indent=1)
print(d, 'W2', W2, {c: (v['n_tx'], v['oc_cobertura'], v['id_antes'], v['id_despues']) for c, v in res['por_moneda'].items()}, flush=True)
