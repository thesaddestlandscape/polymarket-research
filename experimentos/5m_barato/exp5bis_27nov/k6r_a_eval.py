#!/usr/bin/env python3
"""k6r_a_eval.py OUTDIR -- (30-Nov, engineer) convierte las salidas de k6r_v2.py (motor v2, cota inf, F=ninguno, banda vigente) al esquema del evaluador eval_prereg_b_k6v2.py: OUTDIR/<BASE>/{fills,bloq}.pkl + OUTDIR/meta.json.
Solo dias de DESARROLLO (16, 17, 25-28 N; rechaza >=29-N). Une el desenlace `gana` que ya trae la orden (TWAP60 oficial de la cadena); gana NaN se deja NaN (el evaluador lo cuenta: missing != 0).
Declarado: XRP 16/26/27 PARTIAL (r8_v2) se excluyen de fills y bloq; wallet = taker on-chain por tx del print que rellena (onchain_fills v1+v3; sin fila => NaN, cobertura publicada, NO se inventa);
rearmada = orden con t_dec > primera cancelacion por regla de su (mercado, k); dt_adverso = tf - ultima cancelacion por regla <= tf; m5/caida los calcula k6r_v2.py (m5 = mid del ultimo estado <= tf+5 s; := gana si la ventana acaba antes).
NO calcula EV ni ranking."""
import sys, os, json, glob, gzip, pickle
sys.dont_write_bytecode = True
import numpy as np, pandas as pd
BASE = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/'; DATALOGS = '/root/polymarket-research-datalogs/'
EXP = '/root/polymarket-research/experimentos/5m_barato/exp5bis_27nov'; BKE = '/root/polymarket-research-dev-bk/experimentos/5m_barato/b_k_ejecutor'
sys.path[:0] = [BKE, '/root/polymarket-research-dev-bk', EXP]
DIAS_DEV = ['2026-11-16', '2026-11-17', '2026-11-25', '2026-11-26', '2026-11-27', '2026-11-28']
PARTIAL = {('xrp', '2026-11-16'), ('xrp', '2026-11-26'), ('xrp', '2026-11-27')}
VARIANTES = {'K6R_CALMA': ('K6R', 'on', 'K6R_CALMA'), 'K6R_SINCALMA': ('K6R', 'off', 'KX_ninguno_SINCALMA'), 'K6R30_CALMA': ('K6R30', 'on', None), 'K6R30_SINCALMA': ('K6R30', 'off', None), 'K6V2_F3_CALMA': ('K6', 'on', 'K6')}


def nombre_pol(ksem, calma, suf=''):
    """Nombre de politica del hook (= prefijo del fichero de ordenes). suf = sufijo del brazo (l1_47 | <F> | <banda> unidos por _): si trae una F de la lista, esa F manda."""
    import bk_k6r as BKR
    f = next((x for x in suf.split('_') if x in ('F3', 'F1', 'ninguno')), 'ninguno' if ksem != 'K6' else 'F3')
    return BKR.ConfigK6R(ksem, calma == 'on', f, 'vigente').nombre_politica


def carga_taker(dia, txs):
    out = {}
    d0 = pd.Timestamp(dia)
    for dd in [(d0 + pd.Timedelta(days=i)).strftime('%Y-%m-%d') for i in (-1, 0, 1)]:
        for pre in ('onchain_fills_', 'onchain_fills_v3_'):
            f = DATALOGS + f'{pre}{dd}.csv.gz'
            if not os.path.exists(f): continue
            for ch in pd.read_csv(f, usecols=['tx', 'taker'], dtype=str, chunksize=1_000_000):
                ch = ch[ch.tx.isin(txs)]
                for t, k in zip(ch.tx, ch.taker): out[t] = k
    return out


def convierte(base, ksem, calma, dias, mode='inf', suf=''):
    import k6r_sim as KS
    d_ = BASE + f'motor_v2_k6r_{ksem}_{calma}_{mode}' + (('_' + suf) if suf else '') + '/'; pol = nombre_pol(ksem, calma, suf); F, B, cob, sellos = [], [], [], set()
    for dia in dias:
        fR = d_ + f'ordenes_{pol}_base_{dia}.pkl'; fS = d_ + f'status_motor_{dia}.pkl'; fH = d_ + f'hook_eventos_{dia}.pkl'
        if not all(os.path.exists(x) for x in (fR, fS, fH)): raise SystemExit(f'FALTA {base} {dia}: {[x for x in (fR, fS, fH) if not os.path.exists(x)]}')
        R = pd.read_pickle(fR).reset_index(drop=True); S = pd.read_pickle(fS).reset_index(drop=True); H = pickle.load(open(fH, 'rb'))
        assert len(R) == len(S), (base, dia, len(R), len(S))
        sellos.add(open(d_ + f'etapa1_sello_{dia}.txt').read().rsplit('|', 3)[0])
        R['coin'] = R.coin.astype(str).str.lower(); R = pd.concat([R, S[['tf_motor', 'tx_fill', 'px_print', 'caida', 'm5']]], axis=1)
        reglas = {}; ev = H['eventos']
        for tipo, mid, k, t, r in ev:
            if tipo == 'regla': reglas.setdefault((mid, int(k)), []).append(int(t))
        f5 = H['f5_0']; t_stop = float(H['t_stop_s'])
        ult = {}
        U = []
        for (mid, lado), g in R.sort_values('n_ord', kind='stable').groupby(['mid', 'lado'], sort=False):
            f = g[g.q > 1e-3]
            if not len(f): continue
            r = f.iloc[0]; kk = (r.mid, int(r.k)); rg = sorted(reglas.get(kk, [])); tf = float(r.tf_motor)
            prev = [x for x in rg if x <= tf]
            U.append(dict(dia=dia, coin=r.coin, mid=r.mid, lado=r.lado, cierre=int(r.fin), t_ex=tf, L=float(r.L), q=float(r.q), gana=(float(r.gana) if r.gana == r.gana else np.nan), f5_0=float(f5.get(kk, {}).get('f5_0', np.nan)),
                          m5=float(r.m5) if r.m5 == r.m5 else np.nan, caida=bool(r.caida), rearmada=bool(rg and int(r.t_dec) > rg[0]), dt_adverso_ms=(tf - max(prev) if prev else np.nan), tx=r.tx_fill))
            ult[kk] = min(tf, r.fin * 1000 - t_stop * 1000)
        U = pd.DataFrame(U)
        if len(U):
            tk = carga_taker(dia, set(U.tx.dropna())); U['wallet'] = [tk.get(t) if t else None for t in U.tx]
        else: U['wallet'] = []
        for kk, v in f5.items():                                                                  # lados intentados sin relleno: ultimo instante elegible = T_STOP
            if kk not in ult:
                mfin = R[(R.mid == kk[0])].fin
                if len(mfin): ult[kk] = mfin.iloc[0] * 1000 - t_stop * 1000
        bq = KS.tabla_bloqueo(ev, ult); lados = {kk: (v['coin'], v['lado']) for kk, v in f5.items()}
        Bd = pd.DataFrame([dict(dia=dia, coin=str(lados[kk][0]).lower(), mid=kk[0], lado=lados[kk][1], f5_0=float(f5[kk]['f5_0']), t_elegible_ms=a, t_bloq_ms=b) for kk, (a, b) in bq.items() if kk in lados])
        U = U[~np.array([(c, dia) in PARTIAL for c in U.coin], dtype=bool)] if len(U) else U; Bd = Bd[~np.array([(c, dia) in PARTIAL for c in Bd.coin])] if len(Bd) else Bd
        cob.append(dict(dia=dia, unidades=int(len(U)), con_wallet=int(U.wallet.notna().sum()) if len(U) else 0, con_m5=int(U.m5.notna().sum()) if len(U) else 0, sin_gana=int(U.gana.isna().sum()) if len(U) else 0, lados_bloq=int(len(Bd))))
        F.append(U); B.append(Bd)
    if len(sellos) != 1: raise SystemExit(f'SELLOS distintos entre dias de {base}: {sellos}')
    return pd.concat(F, ignore_index=True), pd.concat(B, ignore_index=True), cob, sellos.pop()


def main(out):
    assert not any(d >= '2026-11-29' for d in DIAS_DEV)
    meta = dict(dias=DIAS_DEV, monedas_validas=['eth', 'sol', 'xrp'], cortes='/root/polymarket-research/misiones/5m_barato/alpha_miner_B_F5_15nov/f5_v4_17nov/b_real_sim/ver_todos_17nov/re_f5_23nov/rf5_cortes.json', cobertura={}, sellos={}, excluidos_partial=sorted(map(list, PARTIAL)))
    for base, (ksem, calma, _) in VARIANTES.items():
        F, B, cob, sello = convierte(base, ksem, calma, DIAS_DEV); d = os.path.join(out, base); os.makedirs(d, exist_ok=True)
        F.to_pickle(d + '/fills.pkl'); B.to_pickle(d + '/bloq.pkl'); meta['cobertura'][base] = cob; meta['sellos'][base] = sello
    s = set(meta['sellos'].values())
    if len(s) != 1: raise SystemExit(f'SELLOS motor|calldata|LV distintos entre variantes: {meta["sellos"]}')
    meta['sello'] = s.pop(); json.dump(meta, open(os.path.join(out, 'meta.json'), 'w'), indent=1, default=str); print('conversion OK', meta['sello'])


def tag_kd(kdn):
    """Etiqueta de directorio de una oleada W2 con K_DEEP UNIFORME kdn (catalogo cerrado {1,2,3}; = k6r_v2: 'kd' + coin+valor ordenados): K6R_KDEEP='eth=n,sol=n,xrp=n'."""
    kdn = int(kdn)
    if kdn not in (1, 3): raise SystemExit(f'ABORT: oleada W2 admite K_DEEP uniforme 1 o 3 (OLEADA_2_BORRADOR); recibido {kdn}')
    return f'kdeth{kdn}sol{kdn}xrp{kdn}', f'eth={kdn},sol={kdn},xrp={kdn}'


def main_oleada(out, kdn):
    """Conversion de la OLEADA W2 (bases `<BASE>_kd<n>`, 4 bases K6R/K6R30 x Calma; sin K6 v2: no depende de k DEEP) al mismo esquema fills/bloq; escribe out/<BASE>_kd<n>/ y meta_kd<n>.json (misma cobertura/sellos que W1)."""
    assert not any(d >= '2026-11-29' for d in DIAS_DEV)
    tag, _ = tag_kd(kdn); meta = dict(dias=DIAS_DEV, oleada='W2', kd=int(kdn), tag=tag, monedas_validas=['eth', 'sol', 'xrp'], cobertura={}, sellos={})
    for base, (ksem, calma, _) in VARIANTES.items():
        if ksem == 'K6': continue
        F, B, cob, sello = convierte(base, ksem, calma, DIAS_DEV, suf=tag); nom = f'{base}_kd{int(kdn)}'; d = os.path.join(out, nom); os.makedirs(d, exist_ok=True)
        F.to_pickle(d + '/fills.pkl'); B.to_pickle(d + '/bloq.pkl'); meta['cobertura'][nom] = cob; meta['sellos'][nom] = sello
    s = set(meta['sellos'].values())
    if len(s) != 1: raise SystemExit(f'SELLOS motor|calldata|LV distintos entre bases W2: {meta["sellos"]}')
    meta['sello'] = s.pop(); json.dump(meta, open(os.path.join(out, f'meta_kd{int(kdn)}.json'), 'w'), indent=1, default=str); print('conversion W2 OK', kdn, meta['sello'])


if __name__ == '__main__':
    if len(sys.argv) > 3 and sys.argv[2] == '--oleada': main_oleada(sys.argv[1], sys.argv[3])
    else: main(sys.argv[1])
