#!/usr/bin/env python3
"""eval_prereg_b_k6v2.py (30-Nov, engineer) -- evaluador del prereg B-DEC-K6V2-30NOV-v3 (sha d1e25794..., OK Javi 30-Nov 09:24Z). Biblioteca + CLI (`dev` | `confirma`); `eval_dev_b.py` es el envoltorio de desarrollo.
Fuente de verdad de cada regla = prereg: §2 metricas, §3 desarrollo (elegible, max-T acumulado, ganadora), §3bis oleadas, §4 congelacion, §5 confirmacion (precinto, mirada UNICA, alpha propio por familia), D-7 = B.
NO decide nada por su cuenta: aplica criterios fijos. Nunca imprime ni calcula EV de dias >=29-N salvo `confirma`, que ABORTA (rc 3) si el precinto no verifica o FREEZE no precede a la primera apertura.

ENTRADA de una simulacion (dict variante -> dict(fills=DataFrame, bloq=DataFrame)), una fila por UNIDAD (1.er relleno mercado-lado):
  fills: dia, coin, mid, lado, cierre (id del cierre de 5 min = fin del mercado), t_ex, L, q, gana (0/1 desenlace TWAP60; NaN = sin desenlace => excluida y contada, 'missing' != 0), f5_0, m5 (mid L2 EX en [t+3,t+5] s; NaN si no hay),
         caida (bool), rearmada (bool), dt_adverso_ms, wallet
  bloq : dia, coin, mid, lado, f5_0, t_elegible_ms, t_bloq_ms   (tiempo de lado sin orden por V5/V6/Calma / tiempo elegible; 1.a alta intentada -> min(relleno, T_STOP))
Variantes simuladas (§7.2): K6R_CALMA, K6R_SINCALMA, K6R30_CALMA, K6R30_SINCALMA con F=ninguno y banda vigente; K6V2_F3_CALMA = K6 v2 de la cadena. F y banda se aplican A POSTERIORI (veto de lado exacto por f5_0; L del relleno)."""
import hashlib
import itertools
import json
import os
import subprocess
import sys
import time
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from tdist import t95  # noqa: E402

PREREG_SHA = 'd1e25794bdc5f12b1166fb043e050e5c2c6028d9a7322f92d51c87c84c9cb04a'
SEMILLA = 20261130
B_BOOT = 10_000
FEE = 0.07                       # D-1: fee maker conservador 0,07*L*(1-L)*q PRINCIPAL; 0 y rebate 0,2 = sensibilidades
REBATE = 0.2
UMBRAL_RE = -0.10                # §3 condicion RE (D-7 = B: sobre ΔRS5)
N_MIN_UNIDADES = 40
N_MIN_SUBGRUPO = 15
TOP_MAX = 0.30
FBLOQ_MAX = 0.5
COB_M5_MIN = 0.90
BANDAS = {'vigente': (0.0, 1.0), 'L030': (0.0, 0.30), 'G0': (0.10, 0.19)}
FS = ('F3', 'F1', 'ninguno')
BASES_K6R = ('K6R_CALMA', 'K6R_SINCALMA', 'K6R30_CALMA', 'K6R30_SINCALMA')
BASE_K6V2 = 'K6V2_F3_CALMA'


# ------------------------------------------------------------------------------------------------ utilidades
def sha256_fichero(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def veta_f(f, coin, f5, cortes):
    """True = el lado NO entra. NaN/None => veta en toda regla con F (rf5_core.veta_f5); 'ninguno' nunca veta."""
    if f == 'ninguno':
        return False
    if f5 is None or not np.isfinite(f5):
        return True
    if f == 'F1':
        return f5 >= cortes['C1']
    if f == 'F3':
        return f5 >= cortes['F3_p80'][coin]
    raise ValueError(f)


def aplica_f_banda(df, f, banda, cortes):
    """Filtra unidades a posteriori (F por f5_0 de la unidad; banda por L del relleno)."""
    if not len(df):
        return df
    veto = np.array([veta_f(f, c, x, cortes) for c, x in zip(df.coin.values, df.f5_0.values)])
    lo, hi = BANDAS[banda]
    ok = (~veto) & (df.L.values >= lo - 1e-9) & (df.L.values <= hi + 1e-9)
    return df[ok]


def pnl_unidad(df, modo='principal'):
    """pnl por unidad: q*(gana-L) - fee ('principal'), sin fee ('fee0') o con rebate maker 20 % ('rebate' = +0,2*fee)."""
    fee = FEE * df.L * (1 - df.L) * df.q
    base = df.q * (df.gana - df.L)
    return base - fee if modo == 'principal' else (base if modo == 'fee0' else base + REBATE * fee)


def por_dia(df, dias, modo='principal'):
    """-> (P_d, C_d) arrays alineados con `dias`. Dia sin unidades = 0/0 (cuenta como dia observado sin actividad)."""
    P = np.zeros(len(dias)); C = np.zeros(len(dias))
    if len(df):
        g = pd.DataFrame(dict(dia=df.dia.values, p=pnl_unidad(df, modo).values, c=(df.q * df.L).values)).groupby('dia').sum()
        for i, d in enumerate(dias):
            if d in g.index:
                P[i], C[i] = g.loc[d, 'p'], g.loc[d, 'c']
    return P, C


def ev_y_ee(P, C):
    """EV = ΣP/ΣC y ee por delta: r_d = (P_d - EV*C_d)/C̄, ee = sd(r_d)/sqrt(n_d) (gl n_d-1). NaN si no hay coste."""
    n = len(P)
    if C.sum() <= 0 or n < 2:
        return float('nan'), float('nan')
    ev = P.sum() / C.sum(); r = (P - ev * C) / C.mean()
    return float(ev), float(r.std(ddof=1) / np.sqrt(n))


def sin_mejores(P, C, k=2):
    idx = np.argsort(-P)[k:]
    return float(P[idx].sum() / C[idx].sum()) if len(idx) and C[idx].sum() > 0 else float('nan')


def mitades(P, C):
    h = len(P) // 2
    a = P[:h].sum() / C[:h].sum() if C[:h].sum() > 0 else float('nan'); b = P[h:].sum() / C[h:].sum() if C[h:].sum() > 0 else float('nan')
    return float(a), float(b)


def rs5(df):
    """RS5 = Σq(m5-L)/Σq·L con m5 disponible. -> (rs5, n_con_m5, cobertura)."""
    if not len(df):
        return float('nan'), 0, float('nan')
    ok = df.m5.notna()
    d = df[ok]
    if not len(d):
        return float('nan'), 0, 0.0
    return float((d.q * (d.m5 - d.L)).sum() / (d.q * d.L).sum()), int(ok.sum()), float(ok.mean())


def rs5_ic(df, dias):
    """RS5 con ee por dias (delta) y limite inferior t95 unilateral: -> dict(rs5, ee, inf, n, cobertura)."""
    r, n, cob = rs5(df)
    if n == 0:
        return dict(rs5=float('nan'), ee=float('nan'), inf=float('nan'), n=0, cobertura=cob)
    d = df[df.m5.notna()]
    P = np.array([float((x.q * (x.m5 - x.L)).sum()) for dd in dias for x in [d[d.dia == dd]]]); C = np.array([float((x.q * x.L).sum()) for dd in dias for x in [d[d.dia == dd]]])
    ev, ee = ev_y_ee(P, C)
    return dict(rs5=r, ee=ee, inf=(r - t95(len(dias) - 1) * ee) if np.isfinite(ee) else float('nan'), n=n, cobertura=cob)


def top_wallet(df):
    """Fraccion de Σpnl⁺ de la wallet tomadora top (principal); NaN si Σpnl⁺ = 0."""
    if not len(df):
        return float('nan')
    p = pd.Series(pnl_unidad(df).values, index=df.index).clip(lower=0).groupby(df.wallet.values).sum()
    return float(p.max() / p.sum()) if p.sum() > 0 else float('nan')


def top_dia(df):
    if not len(df):
        return float('nan')
    p = pd.Series(pnl_unidad(df).values).clip(lower=0).groupby(df.dia.values).sum()
    return float(p.max() / p.sum()) if p.sum() > 0 else float('nan')


def f_bloq(bloq, f, cortes):
    """Σ t_bloq / Σ t_elegible sobre los lados NO vetados por F."""
    if bloq is None or not len(bloq):
        return float('nan')
    veto = np.array([veta_f(f, c, x, cortes) for c, x in zip(bloq.coin.values, bloq.f5_0.values)])
    b = bloq[~veto]
    return float(b.t_bloq_ms.sum() / b.t_elegible_ms.sum()) if len(b) and b.t_elegible_ms.sum() > 0 else float('nan')


def delta_re(df, cierres_idx=None):
    """ΔRS5 = RS5(re-armadas) - RS5(primeras). -inf si no hay re-armadas en la muestra (réplica); NaN si no hay primeras."""
    re_ = df[df.rearmada]; pr = df[~df.rearmada]
    if not len(re_):
        return float('-inf')
    a, b = rs5(re_)[0], rs5(pr)[0]
    return float('nan') if not np.isfinite(b) or not np.isfinite(a) else float(a - b)


def boot_cierres_delta_re(df, rng, B=B_BOOT):
    """IC90 bootstrap por cierre de 5 min de ΔRS5 (D-7 = B), vectorizado (sumas por cierre + pesos multinomiales). Una replica sin re-armadas con m5 cuenta -inf (prereg §3). Sin re-armadas en la muestra: la condicion no aplica (K6R == K6 en rellenos)."""
    d = df[df.m5.notna()]
    n_re = int(df.rearmada.sum()) if len(df) else 0
    if n_re == 0 or not len(d[d.rearmada]):
        return dict(aplica=False, punto=None, inf90=None, n_rearmadas=n_re, nota='sin re-armadas (con m5) en la muestra: la condicion RE no aplica (K6R == K6 en rellenos)')
    punto = delta_re(df)
    cs = sorted(d.cierre.unique()); ix = {c: i for i, c in enumerate(cs)}; k = d.cierre.map(ix).values; num = (d.q * (d.m5 - d.L)).values; den = (d.q * d.L).values; re_ = d.rearmada.values
    f = lambda w: np.bincount(k, weights=w, minlength=len(cs))
    A_re, B_re, A_pr, B_pr, N_re = f(num * re_), f(den * re_), f(num * ~re_), f(den * ~re_), f(re_.astype(float))
    W = np.apply_along_axis(lambda i: np.bincount(i, minlength=len(cs)), 1, rng.integers(0, len(cs), size=(B, len(cs)))).astype(float)
    with np.errstate(invalid='ignore', divide='ignore'):
        dl = (W @ A_re) / (W @ B_re) - (W @ A_pr) / (W @ B_pr)
    dl = np.where((W @ N_re) > 0, dl, -np.inf); dl = dl[~np.isnan(dl)]
    return dict(aplica=True, punto=punto, inf90=(float(np.percentile(dl, 5, method='lower')) if len(dl) else float('nan')), n_rearmadas=n_re)


# ------------------------------------------------------------------------------------------------ variantes y elegibilidad
def variantes_w1():
    """Las 39: {K6R, K6R30} x Calma(2) x F(3) x banda(3) + K6 v2 (F3, Calma) x banda(3). -> lista de dict(id, base, f, banda)."""
    out = []
    for base, f, bd in itertools.product(BASES_K6R, FS, BANDAS):
        out.append(dict(id=f'{base}|{f}|{bd}', base=base, f=f, banda=bd))
    for bd in BANDAS:
        out.append(dict(id=f'{BASE_K6V2}|F3|{bd}', base=BASE_K6V2, f='F3', banda=bd))
    return out


def evalua_variante(v, sims, dias, cortes, rng_cierre):
    """Metricas y elegibilidad de UNA variante (§2/§3). `sims[base]` = dict(fills, bloq)."""
    s = sims[v['base']]; fl = s['fills']
    sin_desenlace = int(fl.gana.isna().sum()) if len(fl) else 0
    d = aplica_f_banda(fl[fl.gana.notna()] if len(fl) else fl, v['f'], v['banda'], cortes)
    P, C = por_dia(d, dias); ev, ee = ev_y_ee(P, C); P0, C0 = por_dia(d, dias, 'fee0'); Pr, Cr = por_dia(d, dias, 'rebate')
    a, b = mitades(P, C); r5 = rs5_ic(d, dias); r5c = rs5(d[d.caida]) if len(d) else (float('nan'), 0, float('nan'))
    es_k6r = v['base'] != BASE_K6V2
    re_arm = d[d.rearmada] if len(d) else d; pri = d[~d.rearmada] if len(d) else d
    rs5_re = rs5(re_arm)
    ev_re = ev_y_ee(*por_dia(re_arm, dias))[0] if len(re_arm) else float('nan'); ev_pr = ev_y_ee(*por_dia(pri, dias))[0] if len(pri) else float('nan')
    re_ = boot_cierres_delta_re(d, rng_cierre) if es_k6r and len(d) else dict(aplica=False, punto=None, inf90=None, n_rearmadas=0, nota='K6 v2: sin re-armes')
    re_['delta_ev_publicado'] = (float(ev_re - ev_pr) if np.isfinite(ev_re) and np.isfinite(ev_pr) else None)
    fb = f_bloq(s.get('bloq'), v['f'], cortes)
    tw = top_wallet(d)
    cond = dict(
        n_ok=bool(len(d) >= N_MIN_UNIDADES), ev_pos=bool(ev > 0), mitades_ok=bool(a > 0 and b > 0), sin2mejores_ok=bool(sin_mejores(P, C) > 0),
        rs5_inf_ok=bool(r5['inf'] > 0), cobertura_m5_ok=bool(r5['cobertura'] >= COB_M5_MIN) if np.isfinite(r5['cobertura']) else False,
        rs5_caida_ok=bool(r5c[0] > 0) if r5c[1] >= N_MIN_SUBGRUPO else True,
        rs5_rearmadas_ok=bool(rs5_re[0] > 0) if (es_k6r and rs5_re[1] >= N_MIN_SUBGRUPO) else True,
        re_ok=True if (not es_k6r or not re_['aplica']) else bool(re_['inf90'] is not None and re_['inf90'] > UMBRAL_RE),
        fbloq_ok=bool(fb <= FBLOQ_MAX) if np.isfinite(fb) else False, wallet_ok=bool(tw <= TOP_MAX) if np.isfinite(tw) else False)
    razones = [k for k, ok in cond.items() if not ok]
    estado = 'ELEGIBLE' if not razones else ('NO_ELEGIBLE_RE' if razones == ['re_ok'] and re_['punto'] is not None and re_['punto'] >= UMBRAL_RE else 'NO_ELEGIBLE')
    return dict(id=v['id'], base=v['base'], f=v['f'], banda=v['banda'], n=int(len(d)), n_sin_desenlace_excluidas=sin_desenlace, ev=ev, ee=ee, T=(ev / ee if np.isfinite(ee) and ee > 0 else float('nan')),
                ev_fee0=ev_y_ee(P0, C0)[0], ev_rebate=ev_y_ee(Pr, Cr)[0], ev_mitades=[a, b], ev_sin2mejores=sin_mejores(P, C), rs5=r5, rs5_caida=dict(rs5=r5c[0], n=r5c[1]),
                rs5_rearmadas=dict(rs5=rs5_re[0], n=rs5_re[1]), re=re_, f_bloq=fb, top_wallet=tw, top_dia=top_dia(d), condiciones=cond, razones_no_elegible=razones, estado=estado,
                P_dia=P.tolist(), C_dia=C.tolist())


def max_t(res, dias_n, B=B_BOOT, semilla=SEMILLA):
    """c = p95 del bootstrap conjunto por dias de max_v (EV*_v - EV_v)/ee*_v sobre TODAS las variantes acumuladas (mismos indices: semilla fija, generados una sola vez por (B, n_dias)). -> c, S_v por variante."""
    ok = [r for r in res if np.isfinite(r['ee']) and r['ee'] > 0]
    if not ok:
        return float('nan'), {}
    P = np.array([r['P_dia'] for r in ok]); C = np.array([r['C_dia'] for r in ok]); ev0 = np.array([r['ev'] for r in ok])
    rng = np.random.default_rng(semilla); idx = rng.integers(0, dias_n, size=(B, dias_n)); W = np.apply_along_axis(lambda i: np.bincount(i, minlength=dias_n), 1, idx).astype(float)     # B x D
    Pw = P @ W.T; Cw = C @ W.T; evb = np.where(Cw > 0, Pw / np.where(Cw > 0, Cw, 1), np.nan)            # V x B
    cbar = Cw / dias_n; ee_b = np.full_like(evb, np.nan)
    for j in range(len(ok)):
        r = (P[j][None, :] - evb[j][:, None] * C[j][None, :]) / np.where(cbar[j][:, None] > 0, cbar[j][:, None], np.nan)          # B x D
        m = (W * r).sum(1) / dias_n; var = (W * (r - m[:, None]) ** 2).sum(1) / (dias_n - 1); ee_b[j] = np.sqrt(var / dias_n)
    with np.errstate(invalid='ignore', divide='ignore'):
        T = (evb - ev0[:, None]) / ee_b
    mx = np.nanmax(np.where(np.isfinite(T), T, -np.inf), axis=0); mx = mx[np.isfinite(mx)]
    c = float(np.percentile(mx, 95)) if len(mx) else float('nan')
    return c, {r['id']: float(r['ev'] - c * r['ee']) for r in ok}


def desarrollo(sims, dias, cortes, monedas_validas, oleadas_extra=None, checks_ganadora=None):
    """§3. sims: dict base -> dict(fills, bloq) (las bases de W1; oleadas_extra: lista de (variantes, sims_extra) acumulables). checks_ganadora: dict id -> dict(ev_sup_pos, ev_l1_47_pos, resim_exacta_elegible).
    -> dict con ranking, c, veredicto, ganadora, monedas."""
    rng = np.random.default_rng(SEMILLA + 1)
    # F = monedas validas (r8_v2, precondicion §3): el resto se excluye de TODA metrica
    sims = {b: dict(fills=s['fills'][s['fills'].coin.isin(monedas_validas)] if len(s['fills']) else s['fills'], bloq=(s['bloq'][s['bloq'].coin.isin(monedas_validas)] if s.get('bloq') is not None and len(s['bloq']) else s.get('bloq'))) for b, s in sims.items()}
    res = [evalua_variante(v, sims, dias, cortes, rng) for v in variantes_w1()]
    olas = [dict(ola='W1', n_variantes=len(res))]; sims_todas = dict(sims)
    for k, (vars_extra, sims_extra) in enumerate(oleadas_extra or [], start=2):
        sims_x = {b: dict(fills=s['fills'][s['fills'].coin.isin(monedas_validas)] if len(s['fills']) else s['fills'], bloq=(s['bloq'][s['bloq'].coin.isin(monedas_validas)] if s.get('bloq') is not None and len(s['bloq']) else s.get('bloq'))) for b, s in sims_extra.items()}   # mismas monedas validas (F) que W1
        sims_todas.update(sims_x); res += [evalua_variante(v, {**sims, **sims_x}, dias, cortes, rng) for v in vars_extra]; olas.append(dict(ola=f'W{k}', n_variantes=len(vars_extra)))
    c, S = max_t(res, len(dias))
    for r in res:
        r['S'] = S.get(r['id'])
    elegibles = sorted([r for r in res if r['estado'] == 'ELEGIBLE' and r['S'] is not None and np.isfinite(r['S'])], key=lambda r: -r['S'])
    ganadora, descartadas = None, []
    for r in elegibles:
        ck = (checks_ganadora or {}).get(r['id'])
        if ck is None or not (ck.get('ev_sup_pos') and ck.get('ev_l1_47_pos') and ck.get('resim_exacta_elegible')):
            descartadas.append(dict(id=r['id'], motivo=('sin checks (sup, l1_47, re-simulacion exacta)' if ck is None else 'falla sup/l1_47/re-sim exacta'), checks=ck)); continue
        ganadora = r; break
    ver = 'DEV_SIN_CANDIDATA' if ganadora is None else ('DEV_SIGNIFICATIVO' if ganadora['S'] > 0 else 'DEV_NO_SIGNIFICATIVO')
    monedas = None
    if ganadora is not None:
        v = next(x for x in variantes_w1() + sum([e[0] for e in (oleadas_extra or [])], []) if x['id'] == ganadora['id'])
        monedas = {}
        for c_ in monedas_validas:
            sc = {b: dict(fills=s['fills'][s['fills'].coin == c_] if len(s['fills']) else s['fills'], bloq=(s['bloq'][s['bloq'].coin == c_] if s.get('bloq') is not None and len(s['bloq']) else s.get('bloq'))) for b, s in sims_todas.items()}
            m = evalua_variante(v, sc, dias, cortes, np.random.default_rng(SEMILLA + 2))
            cd = m['condiciones']
            monedas[c_] = dict(pasa=bool(m['ev'] > 0 and cd['sin2mejores_ok'] and cd['mitades_ok'] and m['rs5']['rs5'] > 0 and cd['fbloq_ok'] and m['n'] >= N_MIN_SUBGRUPO), n=m['n'], ev=m['ev'], rs5=m['rs5']['rs5'], f_bloq=m['f_bloq'])
    return dict(job='eval_prereg_b_k6v2 desarrollo', prereg_sha256=PREREG_SHA, dias=list(dias), monedas_validas=list(monedas_validas), oleadas=olas, c_maxT=c, B=B_BOOT, semilla=SEMILLA, veredicto=ver,
                ganadora=(None if ganadora is None else dict(id=ganadora['id'], S=ganadora['S'], ev=ganadora['ev'], ee=ganadora['ee'])), descartadas_de_elegibles=descartadas, monedas_congeladas=monedas,
                ranking=sorted([{k: v for k, v in r.items() if k not in ('P_dia', 'C_dia')} for r in res], key=lambda r: -(r['S'] if r.get('S') is not None and np.isfinite(r['S']) else -1e9)),
                elegibles=[r['id'] for r in elegibles], estados={e: sum(1 for r in res if r['estado'] == e) for e in ('ELEGIBLE', 'NO_ELEGIBLE_RE', 'NO_ELEGIBLE')})


# ------------------------------------------------------------------------------------------------ confirmacion (mirada UNICA)
class PrecintoRoto(SystemExit):
    pass


def verifica_precinto(dias, precinto, manifests_dir, freeze_path, aperturas_log, raices=None):
    """Aborta (PrecintoRoto, rc 3) si: algun sha difiere del manifest (o falta el manifest), la cadena esta rota, FREEZE no esta commiteado o su commit NO precede a la 1.a apertura registrada. Registra esta apertura."""
    import manifiesto_precinto as M
    for d in dias:
        dif = M.verifica_raices(d, raices, manifests_dir) if raices else M.verifica(d, precinto, manifests_dir)      # raices = ((dir, prefijo_manifest), ...): sa_ms2 y PIPE; sin ellas, una sola raiz (compatibilidad)
        if dif:
            raise PrecintoRoto('ABORT precinto: ' + '; '.join(dif[:5]))
    ct = subprocess.run(['git', '-C', os.path.dirname(os.path.abspath(freeze_path)), 'log', '-1', '--format=%ct', '--', os.path.abspath(freeze_path)], capture_output=True, text=True).stdout.strip()
    if not ct:
        raise PrecintoRoto('ABORT: FREEZE sin commit en git (debe preceder a la primera apertura del precinto)')
    t_freeze = int(ct); ap = []
    if os.path.exists(aperturas_log):
        ap = [int(x.split()[0]) for x in open(aperturas_log).read().split('\n') if x.strip()]
    if ap and min(ap) < t_freeze:
        raise PrecintoRoto(f'ABORT: apertura del precinto ({min(ap)}) anterior al commit de FREEZE ({t_freeze})')
    with open(aperturas_log, 'a') as f:
        f.write(f'{int(time.time())} apertura eval_prereg_b_k6v2 sha={sha256_fichero(os.path.abspath(__file__))[:16]}\n')


def dia_mirada(recuentos, dias_validos, minimo_unidades=N_MIN_UNIDADES, k_min=6, k_tope=10):
    """Mirada UNICA: el 1.er dia valido k>=6 en que la familia suma >=40 unidades (acumulado; solo se usan RECUENTOS, nunca EV). -> (dia | None, motivo). Tope: 10.o dia valido => INSUFFICIENT."""
    acum = 0
    for k, d in enumerate(dias_validos, start=1):
        acum += int(recuentos.get(d, 0))
        if k >= k_min and acum >= minimo_unidades:
            return d, f'mirada en el dia valido {k} ({d}) con {acum} unidades'
        if k >= k_tope:
            return None, f'INSUFFICIENT: {acum} unidades en {k} dias validos (tope {k_tope})'
    return None, f'INSUFFICIENT: {acum} unidades en {len(dias_validos)} dias validos (aun no se cumple k>={k_min} y n>={minimo_unidades})'


def p_unilateral_t(x_dia):
    """p de H0: media<=0 por t con gl n-1 sobre una serie diaria (para EV y RS5 en forma de residuo). scipy."""
    from scipy.stats import t as T
    x = np.asarray(x_dia, float); n = len(x)
    if n < 2 or x.std(ddof=1) == 0:
        return float('nan')
    return float(T.sf(x.mean() / (x.std(ddof=1) / np.sqrt(n)), n - 1))


def p_boot(P, C, cierre_ids, df_cierre, B=B_BOOT, semilla=SEMILLA, por='dias'):
    """p unilateral (H0: EV<=0) por bootstrap centrado: proporcion de replicas con EV* >= EV tras restar EV (distribucion bajo H0 desplazada). Por dias o por cierre."""
    rng = np.random.default_rng(semilla)
    if por == 'dias':
        n = len(P); idx = rng.integers(0, n, size=(B, n)); ev = P.sum() / C.sum(); evb = P[idx].sum(1) / C[idx].sum(1)
    else:
        n = len(cierre_ids); idx = rng.integers(0, n, size=(B, n)); Pc, Cc = df_cierre; ev = Pc.sum() / Cc.sum(); evb = Pc[idx].sum(1) / Cc[idx].sum(1)
    return float((np.sum((evb - ev) >= ev) + 1) / (B + 1))


def confirma(freeze, d, dias_validos, recuentos, cortes, sims_conf, checks, alfa=None):
    """Aplica la mirada UNICA (§5) a la variante congelada. sims_conf: dict(fills, bloq) de la variante; checks: dict(ev_sup_pos, ev_l1_47_pos, set_robustez_pos|None). Devuelve dict con veredicto; NO se llama sin verifica_precinto()."""
    dia, motivo = dia_mirada(recuentos, dias_validos)
    if dia is None:
        return dict(veredicto='INSUFFICIENT', motivo=motivo, mirada_unica=True)
    m = int(freeze.get('m', 1)); a = float(alfa if alfa is not None else 0.05 / m)
    v = dict(id=freeze['id'], base='conf', f=freeze['f'], banda=freeze['banda'])
    dias = [x for x in dias_validos if x <= dia]; sims = dict(conf=sims_conf)
    r = evalua_variante(v, sims, dias, cortes, np.random.default_rng(SEMILLA + 3))
    dfc = aplica_f_banda(sims_conf['fills'][sims_conf['fills'].gana.notna()], v['f'], v['banda'], cortes); dfc = dfc[dfc.dia.isin(dias)]
    P, C = por_dia(dfc, dias)
    cs = sorted(dfc.cierre.unique()); gc = dfc.assign(p=pnl_unidad(dfc), c=dfc.q * dfc.L).groupby('cierre')[['p', 'c']].sum().reindex(cs); Pc, Cc = gc.p.values, gc.c.values
    p_ev = max(p_unilateral_t((P / C.mean())), p_boot(P, C, None, None, por='dias'), p_boot(None, None, cs, (Pc, Cc), por='cierre'))
    rs5_ = dfc[dfc.m5.notna()]; Pr = np.array([float((x.q * (x.m5 - x.L)).sum()) for d_ in dias for x in [rs5_[rs5_.dia == d_]]]); Cr = np.array([float((x.q * x.L).sum()) for d_ in dias for x in [rs5_[rs5_.dia == d_]]])
    g5 = rs5_.assign(p=rs5_.q * (rs5_.m5 - rs5_.L), c=rs5_.q * rs5_.L).groupby('cierre')[['p', 'c']].sum().reindex(sorted(rs5_.cierre.unique()));
    p_as = max(p_unilateral_t(Pr / Cr.mean()), p_boot(Pr, Cr, None, None, por='dias'), p_boot(None, None, list(g5.index), (g5.p.values, g5.c.values), por='cierre'))
    p = max(p_ev, p_as); rechaza = bool(p <= a)
    c = r['condiciones']; sup_ok = bool(checks.get('ev_sup_pos')); l1_ok = bool(checks.get('ev_l1_47_pos')); rob = checks.get('set_robustez_pos')
    extra = dict(sup=sup_ok, l1_47=l1_ok, robustez=(True if rob is None else bool(rob)), sin2mejores=c['sin2mejores_ok'], mitades=c['mitades_ok'], f_bloq=c['fbloq_ok'], rs5_caida=c['rs5_caida_ok'], rs5_rearmadas=c['rs5_rearmadas_ok'],
                 wallet_top=c['wallet_ok'], dia_top=bool(r['top_dia'] <= TOP_MAX) if np.isfinite(r['top_dia']) else False)
    if rechaza and all(extra.values()):
        ver = 'ACEPTADA'
    elif rechaza:
        ver = 'AMBER_MONEDA'
    else:
        ic_sup = r['ev'] + t95(len(dias) - 1) * r['ee']
        ver = 'REFUTADA' if ic_sup <= 0 else 'NO_CONFIRMADA'
    return dict(veredicto=ver, mirada_dia=dia, motivo=motivo, alfa_conf=a, p_ev=p_ev, p_as=p_as, p=p, rechaza=rechaza, condiciones_extra=extra, ev=r['ev'], ee=r['ee'], n=r['n'], rs5=r['rs5'], re_publicado=r['re'], mirada_unica=True)


# ------------------------------------------------------------------------------------------------ CLI
def variantes_oleada(bases):
    """Variantes de una oleada W>=2 (catalogo cerrado §3bis): cada base simulada (F=ninguno, banda vigente) x F x banda; id `base|F|banda`."""
    return [dict(id=f'{b}|{f}|{bd}', base=b, f=f, banda=bd) for b, f, bd in itertools.product(bases, FS, BANDAS)]


def carga_oleadas(spec_path):
    """spec JSON = lista de {ola, md (ruta OLEADA_w.md), md_sha256 (el REGISTRADO en FIRMAS), dir (sims/<base>/{fills,bloq}.pkl), bases}. Aborta (SystemExit) si el sha del md no coincide con el registrado o falta una base: una oleada no firmada NO se evalua
    (prereg §3bis: firmada con sha antes de simular). -> lista de (variantes, sims_extra) en el orden de la spec (W2, W3...)."""
    spec = json.load(open(spec_path)); out = []
    for k, o in enumerate(spec, start=2):
        if o.get('ola') != f'W{k}':
            raise SystemExit(f"ABORT: oleadas fuera de orden o repetidas (esperaba W{k}, vino {o.get('ola')}); maximo W3 (§3bis)")
        if k > 3:
            raise SystemExit('ABORT: mas de 3 oleadas (W1+W2+W3 maximo, lectura conservadora §3bis)')
        if not o.get('md_sha256') or sha256_fichero(o['md']) != o['md_sha256']:
            raise SystemExit(f"ABORT: {o.get('ola')} no firmada (sha del md != md_sha256 registrado)")
        sims = {}
        for b in o['bases']:
            pf = os.path.join(o['dir'], b, 'fills.pkl')
            if not os.path.exists(pf):
                raise SystemExit(f"ABORT: {o['ola']} falta simulacion {b} (missing != 0)")
            sims[b] = dict(fills=pd.read_pickle(pf), bloq=(pd.read_pickle(os.path.join(o['dir'], b, 'bloq.pkl')) if os.path.exists(os.path.join(o['dir'], b, 'bloq.pkl')) else None))
        out.append((variantes_oleada(o['bases']), sims))
    return out


def carga_sims(dir_):
    sims = {}
    for b in BASES_K6R + (BASE_K6V2,):
        pf = os.path.join(dir_, b, 'fills.pkl')
        if os.path.exists(pf):
            sims[b] = dict(fills=pd.read_pickle(pf), bloq=(pd.read_pickle(os.path.join(dir_, b, 'bloq.pkl')) if os.path.exists(os.path.join(dir_, b, 'bloq.pkl')) else None))
    return sims


def main_dev(argv):
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument('--sims', required=True); ap.add_argument('--meta', required=True, help='json: dias, monedas_validas, cortes (ruta rf5_cortes.json), sello'); ap.add_argument('--checks'); ap.add_argument('--oleadas', help='spec JSON de oleadas W2/W3 (carga_oleadas); sin ella solo W1'); ap.add_argument('--out', required=True)
    a = ap.parse_args(argv); meta = json.load(open(a.meta)); sims = carga_sims(a.sims)
    faltan = [b for b in BASES_K6R + (BASE_K6V2,) if b not in sims]
    dias = meta['dias']
    if any(d >= '2026-11-29' for d in dias):
        raise SystemExit('ABORT: `dev` no admite dias >=29-N (precinto)')
    res = desarrollo(sims, dias, json.load(open(meta['cortes'])), meta['monedas_validas'], oleadas_extra=(carga_oleadas(a.oleadas) if a.oleadas else None), checks_ganadora=(json.load(open(a.checks)) if a.checks else None)) if not faltan else dict(veredicto='BLOCKED', motivo=f'faltan simulaciones {faltan} (missing != 0: no se evalua nada)')
    res['codigo_sha256'] = sha256_fichero(os.path.abspath(__file__)); res['sello_sims'] = meta.get('sello'); res['generado_utc'] = time.strftime('%FT%TZ', time.gmtime())
    json.dump(res, open(a.out + '.tmp', 'w'), indent=1, default=str); os.replace(a.out + '.tmp', a.out); print(res['veredicto'], 'ganadora', res.get('ganadora'))
    return 0 if res['veredicto'] != 'BLOCKED' else 2


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'dev':
        sys.exit(main_dev(sys.argv[2:]))
    raise SystemExit('uso: eval_prereg_b_k6v2.py dev --sims DIR --meta JSON [--checks JSON] --out JSON   (confirma: via API confirma() tras verifica_precinto())')
