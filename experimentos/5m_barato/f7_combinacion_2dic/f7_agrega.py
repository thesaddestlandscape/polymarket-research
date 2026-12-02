#!/usr/bin/env python3
"""f7_agrega.py (F7, 2-Dic, alpha-miner) -- agregador de TODAS las combinaciones F7 sobre DISENO 16/17/25-N y EVAL 26/27/28-N (nunca >= 29-N).
Reutiliza SIN editar las funciones del engineer (dev-bk-f4): bk_f4_agrega (carga de unidades, fee real por mercado/fecha, ic_dias, delta_dia, max_stat), bk_f4_agrega_v (metricas por lados armados, AS sin tick,
contraste placebo, dedup), bk_ev_inc (EV incondicional), bk_lat_manifest (lat vigente). Fee PRINCIPAL = maker real (rebate 0,2*fee tomador); D-1 = sensibilidad.
Variantes a posteriori (como el ranking K6R): F {ninguno, F1, F3} por f5_0 del lado (hook_eventos, clave (mid,k)) x banda {vigente, L030, G0} por L; un lado cuenta como armado si alguna de sus ordenes pasa el filtro.
Regimen (PREREG_F7 sha f6056e2b): R1 = tasa de cancelaciones por regla por orden-min de la moneda en los 15 min previos (umbral = mediana de DISENO por moneda); R2 = franja 13-21Z.
Uso: python3 -I -B f7_agrega.py --out RUTA.json [--celdas a,b] [--sin-posthoc]"""
import argparse
import glob
import hashlib
import json
import os
import pickle
import re
import sys

import numpy as np
import pandas as pd

BKE = '/root/polymarket-research-dev-bk-f4/experimentos/5m_barato/b_k_ejecutor'
sys.path[:0] = [BKE]
import bk_f4_agrega as AG  # noqa: E402
import bk_f4_agrega_v as AV  # noqa: E402
import bk_ev_inc as EI  # noqa: E402

F4 = AG.F4
Z = F4 + 'f7/'
AG.F4 = Z                                   # cache de unidades F7 en f4/f7/units (no se mezcla con la del engineer)
DISENO = ['2026-11-16', '2026-11-17', '2026-11-25']
EVAL = ['2026-11-26', '2026-11-27', '2026-11-28']
DIAS = DISENO + EVAL
MON = ('eth', 'sol', 'xrp')
CORTES = json.load(open('/root/polymarket-research/misiones/5m_barato/alpha_miner_B_F5_15nov/f5_v4_17nov/b_real_sim/ver_todos_17nov/re_f5_23nov/rf5_cortes.json'))
BANDAS = {'vigente': (0.0, 1.0), 'L030': (0.0, 0.30), 'G0': (0.10, 0.19)}
FS = ('ninguno', 'F1', 'F3')
VENT_R1_MS = 15 * 60_000


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def registra():
    """P0 = E3 (F3, 6 dias), celdas del engineer (DEV), celdas F7_* (6 dias). -> {celda: dir}."""
    out = {'P0': AG.F3 + 'motor/ack_f0_w25_h21_inf/'}
    for c in ('P1vW0H_sup', 'P1vW0H250_sup'):
        s = sorted(glob.glob(F4 + f'motor/{c}/ack_f0_w*_h21_inf'))
        if len(s) == 1:
            out['ENG_' + c] = s[0] + '/'
    for d in sorted(glob.glob(F4 + 'motor/F7_*')):
        s = sorted(glob.glob(d + '/*_inf'))
        if len(s) == 1:
            out[os.path.basename(d)] = s[0] + '/'
    return out


def veta_f(f, coin, f5):
    if f == 'ninguno':
        return False
    if f5 is None or not np.isfinite(f5):
        return True
    if f == 'F1':
        return f5 >= CORTES['C1']
    if f == 'F3':
        return f5 >= CORTES['F3_p80'][coin]
    raise ValueError(f)


def f5_mapa(d0, dias):
    m = {}
    for d in dias:
        p = d0 + f'hook_eventos_{d}.pkl'
        if os.path.exists(p):
            for (mid, k), v in pickle.load(open(p, 'rb')).get('f5_0', {}).items():
                m[(d, str(mid), int(k))] = v.get('f5_0')
    return m


def regimen_r1(R):
    """-> {(dia, coin): (t0_min, tasa_por_minuto_trailing15)}: cancelaciones por regla / orden-min en los 15 min previos (bins de 1 min, solo bins COMPLETOS anteriores)."""
    out = {}
    if not len(R):
        return out
    for (d, c), g in R.groupby(['dia', R.coin.astype(str).str.lower()]):
        ta = g.t_arr.values.astype(np.int64); te = np.maximum(g.t_end.values.astype(np.int64), ta)
        t0 = int(ta.min() // 60000); t1 = int(te.max() // 60000) + 2; n = t1 - t0
        om = np.zeros(n)
        for a, b in zip(ta, te):                                                 # orden-ms por bin
            ia, ib = a // 60000 - t0, b // 60000 - t0
            if ia == ib:
                om[ia] += b - a
            else:
                om[ia] += (ia + t0 + 1) * 60000 - a; om[ib] += b - (ib + t0) * 60000
                if ib > ia + 1:
                    om[ia + 1:ib] += 60000
        reg = np.zeros(n)
        tc = g.t_cancel_dec.values[(g.motivo_fin.values == 'regla')]
        tc = tc[np.isfinite(tc.astype(float))].astype(np.int64)
        np.add.at(reg, np.clip(tc // 60000 - t0, 0, n - 1), 1)
        cs_om = np.concatenate([[0], np.cumsum(om)]); cs_r = np.concatenate([[0], np.cumsum(reg)])
        tasa = np.full(n, np.nan)
        for i in range(n):                                                       # bins [i-15, i) completos anteriores al bin i
            a = max(0, i - 15); omw = cs_om[i] - cs_om[a]
            if omw > 0:
                tasa[i] = (cs_r[i] - cs_r[a]) / (omw / 60000.0)
        out[(d, c)] = (t0, tasa)
    return out


def r1_en(mapa, d, c, t_ms):
    x = mapa.get((d, c))
    if x is None or t_ms != t_ms:
        return np.nan
    i = int(t_ms // 60000) - x[0]
    return float(x[1][i]) if 0 <= i < len(x[1]) else np.nan


def filtra(U, R, f, banda, f5m, reg=None):
    """-> (U filtrado, set de lados armados). reg = None | ('R1', umbral_por_moneda, mapa_r1, 'calma'|'toxico') | ('R2', 'us'|'resto')."""
    lo, hi = BANDAS[banda]
    if not len(R):
        return U, set()
    Rc = R.assign(coin_l=R.coin.astype(str).str.lower())
    ok = (Rc.L.values >= lo - 1e-9) & (Rc.L.values <= hi + 1e-9)
    vf = np.array([veta_f(f, c, f5m.get((d, str(m), int(k)), np.nan)) for d, c, m, k in zip(Rc.dia, Rc.coin_l, Rc.mid, Rc.k)]) if f != 'ninguno' else np.zeros(len(Rc), bool)
    ok &= ~vf
    if reg is not None:
        if reg[0] == 'R1':
            _, thr, mapa, cual = reg
            v = np.array([r1_en(mapa, d, c, t) for d, c, t in zip(Rc.dia, Rc.coin_l, Rc.t_arr.astype(float))])
            okr = np.array([(x <= thr.get(c, np.nan)) if cual == 'calma' else (x > thr.get(c, np.nan)) for x, c in zip(v, Rc.coin_l)])
            ok &= okr & np.isfinite(v)
        else:
            h = ((Rc.t_arr.values // 1000) % 86400) // 3600
            us = (h >= 13) & (h < 21)
            ok &= us if reg[1] == 'us' else ~us
    S = set(zip(Rc.dia[ok], Rc.coin_l[ok], Rc.mid[ok], Rc.lado[ok]))
    if not len(U):
        return U, S
    Uc = U.assign(coin_l=U.coin.astype(str).str.lower())
    oku = (Uc.L.values >= lo - 1e-9) & (Uc.L.values <= hi + 1e-9)
    if f != 'ninguno':
        oku &= ~np.array([veta_f(f, c, f5m.get((d, str(m), int(k)), np.nan)) for d, c, m, k in zip(Uc.dia, Uc.coin_l, Uc.mid, Uc.k)])
    if reg is not None:
        if reg[0] == 'R1':
            _, thr, mapa, cual = reg
            v = np.array([r1_en(mapa, d, c, t) for d, c, t in zip(Uc.dia, Uc.coin_l, Uc.tf.astype(float))])
            oku &= np.array([(x <= thr.get(c, np.nan)) if cual == 'calma' else (x > thr.get(c, np.nan)) for x, c in zip(v, Uc.coin_l)]) & np.isfinite(v)
        else:
            h = ((Uc.tf.values // 1000) % 86400) // 3600
            us = (h >= 13) & (h < 21)
            oku &= us if reg[1] == 'us' else ~us
    keep = oku & np.array([(d, c, m, la) in S for d, c, m, la in zip(Uc.dia, Uc.coin_l, Uc.mid, Uc.lado)])
    return U[keep], S


def mk_ev(U, S, c, dias, col):
    """(2-Dic, agente de datos CONTRATO_DATOS §Validacion m30: markout = DIAGNOSTICO de ranking/varianza, NO EV) EV de markout contra L por relleno EUR-ponderado: sum[q*mk + rebate]/sum(q*L), junto al EV de DESENLACE de las mismas filas.
    Missing (fuera de mercado, libro invalido/cruzado, sin libro) => IMPUTADO con el desenlace (gana - L), nunca descartado; sensibilidad ev_rell_mid0 (invalido/sin libro => mid 0). Por dia: ev_rell, ev_res, gap = res - mk; t del gap por dias."""
    Sd = {k for k in S if k[0] in dias and k[1] == c}
    if not Sd or not len(U) or col not in U.columns:
        return None
    Uc = AV.sub_u(U[U.dia.isin(dias)], Sd, c)
    Uc = Uc[Uc.gana.notna()] if len(Uc) else Uc
    nl = len(Sd)
    if not len(Uc):
        return dict(ev_inc=0.0, ev_rell=None, ev_rell_mid0=None, pnl=0.0, n=0, n_imp=0, por_dia={}, ic90=None, dias_pos=0, n_dias=0, gap_media=None, gap_t=None)
    v = Uc[col].astype(float).values.copy(); res = (Uc.gana.values - Uc.L.values).astype(float)
    imp = ~np.isfinite(v)
    cz = Uc['causa_' + col].astype(str).values if ('causa_' + col) in Uc.columns else np.array([''] * len(Uc))
    v0 = v.copy(); v0[imp] = np.where(np.isin(cz, ('invalido', 'sin_libro')), -Uc.L.values, res)[imp]
    v[imp] = res[imp]
    pres = AG.pnl_u(Uc, 'principal').values
    reb = pres - AG.pnl_u(Uc, 'sin_fee').values
    cost = (Uc.q * Uc.L).values; q = Uc.q.values
    pm = q * v + reb; pm0 = q * v0 + reb; C = cost.sum()
    ev_rell = float(pm.sum() / C) if C > 0 else None
    pd_ = {}; dd = Uc.dia.values
    for d in sorted({k[0] for k in Sd}):
        md = dd == d; nd = sum(1 for k in Sd if k[0] == d); cd = cost[md].sum()
        e = float(pm[md].sum() / cd) if cd > 0 else 0.0; er = float(pres[md].sum() / cd) if cd > 0 else 0.0
        pd_[d] = dict(ev_inc=(e * cd / nd) if nd else None, ev_rell=e, ev_res=er, gap=er - e, pnl=float(pm[md].sum()), pnl_res=float(pres[md].sum()), n=int(md.sum()), n_imp=int((md & imp).sum()))
    vals = [x['ev_inc'] for x in pd_.values() if x['ev_inc'] is not None]
    ic = AG.ic_dias(vals)
    g = np.array([x['gap'] for x in pd_.values() if x['n'] > 0], float)
    gt = float(g.mean() / (g.std(ddof=1) / np.sqrt(len(g)))) if len(g) >= 2 and g.std(ddof=1) > 0 else None
    return dict(ev_inc=(ev_rell * C / nl if ev_rell is not None else None), ev_rell=ev_rell, ev_rell_mid0=(float(pm0.sum() / C) if C > 0 else None), pnl=float(pm.sum()), n=int(len(Uc)), n_imp=int(imp.sum()),
                por_dia=pd_, ic90=[ic[1], ic[2]], dias_pos=sum(1 for x in vals if x > 0), n_dias=len(vals), gap_media=(float(g.mean()) if len(g) else None), gap_t=gt)


def m30(U, S, c, dias):
    """m30 (diagnostico) = mk_ev sobre mkm30, con alias de claves antiguas (ev_inc_m30, ev_rell_m30, pnl_m30)."""
    r = mk_ev(U, S, c, dias, 'mkm30')
    if r is not None:
        r.update(ev_inc_m30=r['ev_inc'], ev_rell_m30=r['ev_rell'], pnl_m30=r['pnl'])
    return r


def tramo(U, S, c, dias):
    Sd = {k for k in S if k[0] in dias and k[1] == c}
    Ud = U[U.dia.isin(dias)] if len(U) else U
    if not Sd:
        return dict(estado='MISSING')
    m = AV.metricas(Ud, Sd, c); m['m30'] = m30(U, S, c, dias); m['m120'] = mk_ev(U, S, c, dias, 'mkm120'); m['mcie'] = mk_ev(U, S, c, dias, 'mkmcie')
    return m


def resumen(m):
    if not m or m.get('estado') == 'MISSING':
        return None
    inc = m.get('ev_incondicional') or {}
    ic = m.get('ev_lado_por_dia')
    return dict(ev_inc_lado=m['ev_lado'], ev_rell_eur=inc.get('ev_relleno_eur'), pnl=m['pnl_total'], pnl_d1=m['pnl_total_d1'], rell=m['rellenos'], rell_dia=m['rellenos_dia'], lados=m['lados'], p_rell=m['p_relleno'],
                ic90_dias=(None if ic is None else [ic[1], ic[2]]), n_dias=m['n_dias'], sin2=m['ev_lado_sin_2_mejores_dias'], as_mkb1_st=m['as_mkb1_sin_tick'], as_mkm1_st=m['as_mkm1_sin_tick'],
                ev_rell_eur_sin2=inc.get('ev_relleno_eur_sin_2_mejores_dias'), m30=m.get('m30'), m120=m.get('m120'), mcie=m.get('mcie'))


def por_dia(U, S, c):
    out = {}
    for d in DIAS:
        m = tramo(U, S, c, [d])
        if m.get('estado') != 'MISSING':
            out[d] = dict(ev_lado=m['ev_lado'], pnl=m['pnl_total'], rell=m['rellenos'], lados=m['lados'])
    return out


def carga_deep(d0, dias):
    out = []
    for d in dias:
        p = d0 + f'deep_{d}.pkl'
        if os.path.exists(p):
            out.append(pd.read_pickle(p).assign(dia=d))
    return pd.concat(out, ignore_index=True) if out else pd.DataFrame()


def unidades_deep(U, D, H):
    """P1v-DEEP: el 1.er relleno del lado pasa a ser el de la orden profunda (L-1 tick) si llega ANTES que el relleno real (o si el lado no tenia relleno). Markouts con el mismo top MK (rx)."""
    import bk_frec_markout as MK
    if not len(D):
        return U, 0
    Dh = D[(D.hold == H) & (D.q > 1e-3) & D.tf.notna()].copy()
    Dh['coin'] = Dh.coin.astype(str).str.lower()
    Dh = Dh[~np.array([(c, d) in MK.PARTIAL for c, d in zip(Dh.coin, Dh.dia)], bool)] if len(Dh) else Dh
    if not len(Dh):
        return U, 0
    first = Dh.sort_values('tf', kind='stable').groupby(['dia', 'mid', 'lado'], sort=False).head(1)
    rows = []
    for d, g in first.groupby('dia'):
        top = MK.carga_top(d, set(g.k.astype(int)))
        for r in g.itertuples():
            t_rx = float(r.tf) + MK.RX_EX_MS
            x = dict(dia=d, coin=r.coin, mid=r.mid, lado=r.lado, k=int(r.k), n_ord=int(r.n_ord), L=float(r.Ld), q=float(r.q), fin=int(r.fin), gana=r.gana, tf=float(r.tf), cat_id='deep', deep=True)
            for h in MK.HORIZONTES:
                th = t_rx + h; nb, nm = f'mkb{h // 1000}', f'mkm{h // 1000}'
                if th >= r.fin * 1000.0:
                    x[nb] = x[nm] = np.nan; x['causa_' + nb] = x['causa_' + nm] = 'fuera_mercado'; continue
                bh, cb = MK.bid_en(top.get(int(r.k)), th); mh, cm = MK.mid_en(top.get(int(r.k)), th)
                x[nb] = bh - x['L'] if bh == bh else np.nan; x['causa_' + nb] = cb
                x[nm] = mh - x['L'] if mh == mh else np.nan; x['causa_' + nm] = cm
            rows.append(x)
        del top
    Ud = pd.DataFrame(rows)
    key = lambda df: list(zip(df.dia, df.mid.astype(str), df.lado))
    tf_real = dict(zip(key(U), U.tf.astype(float))) if len(U) else {}
    rep = set()
    for kk, t in zip(key(Ud), Ud.tf.astype(float)):
        tr = tf_real.get(kk)
        if tr is None or not (tr == tr) or t < tr:
            rep.add(kk)
    keepU = U[[k not in rep for k in key(U)]] if len(U) else U
    addD = Ud[[k in rep for k in key(Ud)]]
    return pd.concat([keepU.assign(deep=False), addD], ignore_index=True), len(addD)


def anade_mk_extra(datos):
    """(2-Dic, agente de datos) markouts extra contra L con el top sa_ms2 por RECEPCION (t_rx = tf + MK.RX_EX_MS): mkm120 = mid(t_rx + 120 s) - L; mkmcie = mid(fin - 2 s) - L (cierre).
    Fuera de mercado / libro invalido / sin libro => NaN con causa (mk_ev los imputa con el desenlace). Un solo cargado de top por dia para todas las celdas."""
    import bk_frec_markout as MK
    cols = {}
    for c0, x in datos.items():
        n = len(x['U']); cols[c0] = dict(mkm120=np.full(n, np.nan), mkmcie=np.full(n, np.nan), causa_mkm120=np.full(n, None, object), causa_mkmcie=np.full(n, None, object))
    dias = sorted({d for x in datos.values() if len(x['U']) for d in x['U'].dia.astype(str).unique()})
    for d in dias:
        ks = set()
        for x in datos.values():
            U = x['U']
            if len(U):
                ks |= {int(k) for k in U.loc[U.dia.astype(str) == d, 'k'].dropna()}
        if not ks:
            continue
        top = MK.carga_top(d, ks)
        for c0, x in datos.items():
            U = x['U']
            if not len(U):
                continue
            for i in np.flatnonzero(U.dia.astype(str).values == d):
                r = U.iloc[i]; k = r['k']; L = float(r['L']); fin_ms = float(r['fin']) * 1000.0; tf = float(r['tf']) if r['tf'] == r['tf'] else np.nan
                tp = top.get(int(k)) if k == k else None
                for col, th in (('mkm120', tf + MK.RX_EX_MS + 120000.0), ('mkmcie', max(fin_ms - 2000.0, tf + MK.RX_EX_MS) if tf == tf else fin_ms - 2000.0)):
                    if not (th == th) or th >= fin_ms:
                        cols[c0]['causa_' + col][i] = 'fuera_mercado'; continue
                    mh, cz = MK.mid_en(tp, th)
                    if mh == mh:
                        cols[c0][col][i] = mh - L
                    else:
                        cols[c0]['causa_' + col][i] = cz
        del top
    for c0, x in datos.items():
        if len(x['U']):
            x['U'] = x['U'].assign(**cols[c0])


def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); ap.add_argument('--celdas', default=''); ap.add_argument('--sin-posthoc', action='store_true'); a = ap.parse_args(argv)
    os.makedirs(Z + 'units', exist_ok=True)
    cel = registra()
    if a.celdas:
        keep = set(a.celdas.split(',')) | {'P0'}
        cel = {k: v for k, v in cel.items() if k in keep}
    AG.CELDAS.update(cel)
    datos = {}
    for c0, d0 in cel.items():
        U, O, R, faltan = AG.carga(c0, DIAS)
        datos[c0] = dict(U=U, O=O, R=R, faltan=faltan, f5=f5_mapa(d0, DIAS), K=AV.claves(R))
    for c0 in [k for k in list(datos) if k.startswith('F7_')]:                 # P1v-DEEP como pseudo-celdas (mismos lados armados)
        D = carga_deep(cel[c0], DIAS)
        if len(D):
            for H in sorted(set(D.hold.astype(int))):
                Ud, nrep = unidades_deep(datos[c0]['U'], D, H)
                x = dict(datos[c0]); x['U'] = Ud; x['n_deep_reemplazos'] = nrep; x['deep_dias'] = sorted(D.dia.unique().tolist()); datos[f'{c0}+DEEP{H}'] = x
    anade_mk_extra(datos)
    U0, K0 = datos['P0']['U'], datos['P0']['K']
    res = dict(job='F7_agrega', prereg_sha='f6056e2b632f9741f4d698e615895c6c3151df2721900bb563e68b292ca2dc3d', dias_diseno=DISENO, dias_eval=EVAL, celdas={}, posthoc={}, regimen={}, emparejado_P0={}, max_stat={},
               manifiesto=dict(f7_agrega=sha(__file__), agrega=sha(AG.__file__), agrega_v=sha(AV.__file__), bk_fee=sha(AG.BKFEE.__file__), fee_fecha=AG.BKFEE.fuente_fecha()), faltan={k: v['faltan'] for k, v in datos.items()})
    # sha de anclas por celda (un unico set exigido para las celdas PCP)
    sa = {}
    for c0, d0 in cel.items():
        s = set()
        for f in glob.glob(d0 + 'f4_cfg_*.json'):
            j = json.load(open(f)); s.add((j['cfg'].get('sha_anclas') or 'sin_sha')[:8])
        sa[c0] = sorted(s)
    res['sha_anclas_por_celda'] = sa
    # 1) metricas por celda x moneda x tramo + por dia
    for c0, x in datos.items():
        r = {}
        for c in MON:
            S = {k for k in x['K'] if k[1] == c}
            r[c] = dict(diseno=resumen(tramo(x['U'], S, c, DISENO)), eval=resumen(tramo(x['U'], S, c, EVAL)), todos=resumen(tramo(x['U'], S, c, DIAS)), por_dia=por_dia(x['U'], S, c))
        res['celdas'][c0] = r
    # 2) emparejado vs P0 (mismos lados) + deltas por dia para max-stat
    deltas = {}
    for c0, x in datos.items():
        if c0 == 'P0':
            continue
        e = {}
        for c in MON:
            Sb = {k for k in x['K'] if k[1] == c} & {k for k in K0 if k[1] == c}
            if not Sb:
                continue
            rr = AV.metricas(x['U'], Sb, c); bb = AV.metricas(U0, Sb, c)
            e[c] = {k: AV.delta(rr, bb, k) for k in ('ev_lado', 'as_mkb1_sin_tick', 'as_mkm1_sin_tick', 'pnl_total')}
            e[c]['lados_comunes'] = len(Sb)
            dd = []
            for d in DIAS:
                Sd = {k for k in Sb if k[0] == d}
                if Sd:
                    m1 = AV.metricas(x['U'], Sd, c); m0 = AV.metricas(U0, Sd, c); dd.append(m1['ev_lado'] - m0['ev_lado'])
            e[c]['d_ev_lado_por_dia'] = dd
            if len(dd) >= 2:
                deltas[(c0, c)] = dd
        res['emparejado_P0'][c0] = e
    ded, dup = AV.dedup_deltas(deltas)
    res['max_stat'] = AG.max_stat(ded); res['max_stat_familia'] = dict(antes=len(deltas), efectivas=len(ded), duplicadas=dup)
    # 3) a posteriori F x banda (todas las celdas)
    if not a.sin_posthoc:
        for c0, x in datos.items():
            if '+DEEP' in c0:
                continue
            r = {}
            for f in FS:
                for b in BANDAS:
                    if f == 'ninguno' and b == 'vigente':
                        continue
                    Uf, Sf = filtra(x['U'], x['R'], f, b, x['f5'])
                    r[f'{f}|{b}'] = {c: dict(diseno=resumen(tramo(Uf, Sf, c, DISENO)), eval=resumen(tramo(Uf, Sf, c, EVAL)), todos=resumen(tramo(Uf, Sf, c, DIAS))) for c in MON}
            res['posthoc'][c0] = r
    # 4) regimen R1/R2 (todas las celdas; umbral R1 = mediana de DISENO de la propia celda y moneda, en los minutos con orden viva)
    for c0, x in datos.items():
        if not len(x['R']) or '+DEEP' in c0:
            continue
        mapa = regimen_r1(x['R'])
        thr = {}
        for c in MON:
            v = np.concatenate([mapa[(d, c)][1] for d in DISENO if (d, c) in mapa]) if any((d, c) in mapa for d in DISENO) else np.array([])
            v = v[np.isfinite(v)]
            thr[c] = float(np.median(v)) if len(v) else np.nan
        r = dict(umbral_r1_diseno=thr)
        for nom, reg in (('R1_calma', ('R1', thr, mapa, 'calma')), ('R1_toxico', ('R1', thr, mapa, 'toxico')), ('R2_us', ('R2', 'us')), ('R2_resto', ('R2', 'resto'))):
            Uf, Sf = filtra(x['U'], x['R'], 'ninguno', 'vigente', x['f5'], reg)
            r[nom] = {c: dict(diseno=resumen(tramo(Uf, Sf, c, DISENO)), eval=resumen(tramo(Uf, Sf, c, EVAL)), todos=resumen(tramo(Uf, Sf, c, DIAS)), por_dia=por_dia(Uf, Sf, c)) for c in MON}
        res['regimen'][c0] = r
    res['deep'] = {k: dict(reemplazos=v.get('n_deep_reemplazos'), dias=v.get('deep_dias')) for k, v in datos.items() if '+DEEP' in k}
    json.dump(res, open(a.out + '.tmp', 'w'), indent=1, default=lambda o: None if o != o else str(o)); os.replace(a.out + '.tmp', a.out)
    print('OK', a.out, 'celdas', len(datos))


if __name__ == '__main__':
    main()
