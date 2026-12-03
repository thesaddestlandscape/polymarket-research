#!/usr/bin/env python3
"""a_r1ws_pura_tag.py (3-Dic, engineer; BRIEF_ENG_RA_RC_RD0) -- ETIQUETADOR A POSTERIORI de R-A (PURA) y R-C (COMB) de ALPHA_A_R1WS (REGLAS_A_R1WS_3dic.json sha ed72a180...). 0 simulaciones, 0 red, 0 ordenes.
R-A: A_R1ws (a_r1ws_filtro.evalua, modo AR1, th 0,03) se evalua SOLO en cada INSTANCIA de orden de la tabla de ordenes de un run del base (t_dec, L ya estan: alta, repegado, re-alta). Cierto => instancia real; falso o FALTANTE
(sin 15m / sin q previo / bid invalido: fail-closed, contado por causa; missing != 0) => FANTASMA: la dinamica del base NO cambia (misma tabla bit a bit: ocupa cupo, sigue su ciclo, sin reintento ni reasignacion de cupo).
R-C: el mismo etiquetado sobre CADA celda del conjunto (--celda repetible / --glob), mas fraccion de configs con Delta>0 frente al MISMO placebo aplicado a todas.
Delta (por celda, moneda, dia) = -PnL(unidades cuya orden que rellena es fantasma) / U*  (U* = lados armados en el base); fee real de bk_fee (rebate). Solo con --con-ev (DESCRIPTIVO en dias usados: prohibido elegir config con el).
Por defecto SIN EV (mecanica: nº de instancias/lados etiquetados, fantasmas, causas, cupo retenido). Placebo: n_perm etiquetados al azar con el mismo n por (moneda, dia, bloque 4 h); inversion: fantasma = cierto.
Cupo por orden: reconstruido de la propia tabla (ocupados(t) = ordenes previas con rel > t, igual que b_policy_sim) -> columnas cupo_pre y slug_pre.
Guardas: dias >= 29-N => SystemExit salvo A_R1WS_FREEZE_SELLO existente + sha256(REGLAS_A_R1WS_3dic.json) == su .sha256. Sello G-1 (f7_modulos_g1.registra). Idempotente (manifest con hashes de entradas+codigo; mismo resultado => se salta).
Uso: python3 -I -B a_r1ws_pura_tag.py --celda DIR [--celda DIR ...] --dia 2026-11-16 [--dia ...] --out DIR [--con-ev] [--n-perm 1000] [--seed 20261203]"""
import argparse
import glob
import hashlib
import heapq
import json
import os
import sys
import time
from collections import Counter

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI]
import a_r1ws_filtro as AF  # noqa: E402

ADIR = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/a_r1ws_3dic/'
REGLAS = os.environ.get('A_R1WS_REGLAS', ADIR + 'REGLAS_A_R1WS_3dic.json')
DIAS_F7 = ('2026-11-16', '2026-11-17', '2026-11-25', '2026-11-26', '2026-11-27', '2026-11-28')
PRECINTO = '2026-11-29'
CAUSAS_FALTANTE = ('sin_15m', 'sin_q_previo', 'bid_invalido')
PARTIAL = {('xrp', '2026-11-16'), ('xrp', '2026-11-26'), ('xrp', '2026-11-27')}   # = bk_frec_markout.PARTIAL (se contrasta en main); dia-moneda PARTIAL = MISSING, nunca 0
JOB = 'a_r1ws_pura_tag_v1'


def sha_f(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for ch in iter(lambda: f.read(1 << 20), b''):
            h.update(ch)
    return h.hexdigest()


def guarda_dias(dias, reglas=None, env=None):
    """Fail-closed: dias >= 29-N exigen el sello del FREEZE de B (A_R1WS_FREEZE_SELLO, fichero existente) y que el sha256 de REGLAS coincida con su .sha256."""
    env = os.environ if env is None else env; reglas = reglas or REGLAS
    if not any(d >= PRECINTO for d in dias):
        return
    s = env.get('A_R1WS_FREEZE_SELLO', '')
    if not s or not os.path.isfile(s):
        raise SystemExit('PRECINTO: dias >= 29-N prohibidos sin sello del FREEZE (A_R1WS_FREEZE_SELLO inexistente)')
    if not os.path.isfile(reglas) or not os.path.isfile(reglas + '.sha256') or sha_f(reglas) != open(reglas + '.sha256').read().split()[0]:
        raise SystemExit('PRECINTO: sha256 de REGLAS_A_R1WS_3dic.json no coincide con su .sha256')


# ------------------------------------------------------------------ piezas puras (testeadas sin datos reales)
def motivo_alta(R):
    """alta | repegado | re-arme por instancia. n_ord==0 => alta; si la orden previa del MISMO (mid,k) acabo en 'repega' => repegado; si no (regla, cancela_banda, libro_invalido, relleno...) => re-arme."""
    idx0 = R.index; R = R.sort_values(['mid', 'k', 'n_ord'], kind='stable')
    prev = R.groupby(['mid', 'k'], sort=False).motivo_fin.shift(1)
    out = np.where(R.n_ord.values == 0, 'alta', np.where(prev.values == 'repega', 'repegado', 're-arme'))
    return pd.Series(out, index=R.index).reindex(idx0)      # alineado con el ORDEN ORIGINAL de R


def cupo_reconstruido(R):
    """-> (cupo_pre, slug_pre) alineados con R.index. cupo_pre = ordenes de TODAS las monedas ya creadas con rel > t_dec (= ocupados(t) de b_policy_sim justo antes de crear la orden); slug_pre = mercados DISTINTOS (≠ el propio) con alguna orden activa.
    Requiere t_dec no decreciente en el orden de creacion (indice del DataFrame = orden de creacion); si no lo es => ValueError (fail-closed)."""
    t = R.t_dec.values.astype(np.int64); rel = R.rel.values.astype(np.int64); mid = R.mid.astype(str).values
    if len(t) > 1 and (np.diff(t) < 0).any():
        raise ValueError('t_dec no monotono en el orden de creacion: no se reconstruye el cupo')
    heap = []; act = Counter(); cp = np.zeros(len(t), np.int64); sp = np.zeros(len(t), np.int64)
    for i in range(len(t)):
        while heap and heap[0][0] <= t[i]:
            _, m_ = heapq.heappop(heap); act[m_] -= 1
            if act[m_] == 0:
                del act[m_]
        cp[i] = len(heap); sp[i] = len(act) - (1 if mid[i] in act else 0)
        heapq.heappush(heap, (int(rel[i]), mid[i])); act[mid[i]] += 1
    return pd.Series(cp, index=R.index), pd.Series(sp, index=R.index)


def etiqueta(R, P, th=AF.TH_DEF):
    """Una fila por INSTANCIA de orden. cierto = A_R1ws cierto; falso o faltante => fantasma. Solo datos con rx <= t_dec (a_r1ws_filtro)."""
    R = R.reset_index(drop=True)
    dup = int(R.duplicated(['mid', 'k', 'n_ord']).sum())
    if dup:
        raise ValueError(f'{dup} instancias duplicadas (mid,k,n_ord): tabla invalida')
    cp, sp = cupo_reconstruido(R); mot = motivo_alta(R)
    rows = []
    for i, r in enumerate(R.itertuples()):
        e = AF.evalua(P, 'AR1', th, r.coin, r.mid, r.fin, r.lado, r.L, int(r.t_dec))
        rows.append((bool(not e['veto']), e['A'], e['causa'], e['b15'], e['lvl'], e['vol30']))
    T = pd.DataFrame(rows, columns=['cierto', 'A', 'causa', 'b15', 'lvl15', 'vol30'])
    T.insert(0, 'dia', R.dia.values); T.insert(1, 'coin', R.coin.values); T.insert(2, 'mid', R.mid.astype(str).values); T.insert(3, 'k', R.k.values); T.insert(4, 'lado', R.lado.values)
    T.insert(5, 'n_ord', R.n_ord.values); T.insert(6, 't_dec', R.t_dec.values); T.insert(7, 'L', R.L.values); T.insert(8, 'motivo_alta', mot.values); T.insert(9, 'motivo_fin', R.motivo_fin.values)
    T['cupo_pre'] = cp.values; T['slug_pre'] = sp.values
    T['fantasma'] = ~T.cierto; T['faltante'] = T.causa.isin(CAUSAS_FALTANTE); T['bloque4h'] = ((T.t_dec // 3600000) % 24 // 4).astype(int)
    return T


def cupo_de_tabla_completa(T, Rfull):
    """Sustituye cupo_pre/slug_pre por los de la tabla COMPLETA del run (todas las monedas, incl. dia-moneda PARTIAL que carga_celda excluye: el cupo es compartido entre monedas). Une por (mid,k,n_ord)."""
    Rfull = Rfull.reset_index(drop=True); cp, sp = cupo_reconstruido(Rfull)
    m = pd.DataFrame(dict(mid=Rfull.mid.astype(str).values, k=Rfull.k.values, n_ord=Rfull.n_ord.values, cupo_pre=cp.values, slug_pre=sp.values))
    T = T.drop(columns=['cupo_pre', 'slug_pre']).merge(m, on=['mid', 'k', 'n_ord'], how='left', validate='one_to_one')
    if T.cupo_pre.isna().any():
        raise ValueError('instancias sin cupo en la tabla completa')
    return T


def une_unidades(T, U):
    """Une las unidades (1.er relleno mercado-lado) con la etiqueta de la instancia que RELLENA (mid, lado, n_ord). Una unidad sin instancia etiquetada => ValueError."""
    u = U.copy(); u['mid'] = u.mid.astype(str)
    X = u.merge(T[['mid', 'lado', 'n_ord', 'cierto', 'causa', 'motivo_alta', 'cupo_pre']], on=['mid', 'lado', 'n_ord'], how='left', validate='one_to_one')
    if X.cierto.isna().any():
        raise ValueError(f'{int(X.cierto.isna().sum())} unidades sin instancia etiquetada')
    X['cierto'] = X.cierto.astype(bool)
    return X


def pnl_unidades(X, bkfee):
    """PnL con fee (rebate) por unidad; NaN si gana no es finito (dia sin desenlace/precinto): nunca 0."""
    p = np.full(len(X), np.nan)
    ok = np.isfinite(X.gana.values.astype(float))
    if ok.any():
        p[ok] = bkfee.pnl_unidad(X[ok][['coin', 'dia', 'L', 'q', 'gana', 'tf']].reset_index(drop=True), 'principal', '5m', 'tf').values
    return p


def delta_obs(X, n_lados):
    """-> dict(delta_usd, delta_por_lado, ev_cierto, ev_falso, n_*). EV ponderado por EUR (sum pnl / sum coste). NaN pnl no cuenta (se informa n_sin_desenlace)."""
    v = X[np.isfinite(X.pnl)] if 'pnl' in X else X.iloc[0:0]
    f = v[~v.cierto]; c = v[v.cierto]
    ev = lambda d: (float(d.pnl.sum() / (d.q * d.L).sum()) if len(d) and (d.q * d.L).sum() > 0 else None)
    d = -float(f.pnl.sum())
    return dict(delta_usd=d, delta_por_lado=(d / n_lados if n_lados else None), ev_rell_cierto=ev(c), ev_rell_falso=ev(f), n_rell_cierto=int(len(c)), n_rell_falso=int(len(f)),
                n_sin_desenlace=int(len(X) - len(v)), delta_inversion_usd=-float(c.pnl.sum()))


def placebo(T, pnl_inst, n_perm=1000, seed=20261203):
    """Delta de n_perm etiquetados al azar con el MISMO n de fantasmas por estrato (moneda, dia, bloque 4 h). pnl_inst = pnl de la unidad que rellena cada instancia (0 si no rellena; NaN no debe aparecer).
    Devuelve (array Delta_usd[n_perm], array Delta_inversion[n_perm]) con Delta = -suma(pnl de las instancias elegidas)."""
    rng = np.random.default_rng(seed); out = np.zeros(n_perm); inv = np.zeros(n_perm)
    key = T.coin.astype(str) + '|' + T.dia.astype(str) + '|' + T.bloque4h.astype(str)
    p = np.asarray(pnl_inst, float)
    for _, idx in T.groupby(key, sort=True).indices.items():
        idx = np.asarray(idx); n = len(idx); k = int(T.fantasma.values[idx].sum())
        if k == 0 or k == n:
            out += -p[idx[T.fantasma.values[idx]]].sum(); inv += -p[idx[~T.fantasma.values[idx]]].sum(); continue
        M = rng.random((n_perm, n)); pick = np.argpartition(M, k - 1, axis=1)[:, :k]
        s = p[idx][pick].sum(axis=1); out += -s; inv += -(p[idx].sum() - s)
    return out, inv


def p_perm(obs, dist):
    return float((1 + (np.asarray(dist) >= obs).sum()) / (1 + len(dist)))


def pnl_por_instancia(T, X):
    """pnl de la unidad que rellena colocado en la fila de su instancia (0 en el resto)."""
    ix = {(m, l, n): i for i, (m, l, n) in enumerate(zip(T.mid.values, T.lado.values, T.n_ord.values))}
    v = np.zeros(len(T))
    for m, l, n, p in zip(X.mid.values, X.lado.values, X.n_ord.values, X.pnl.values):
        v[ix[(m, l, n)]] = 0.0 if not np.isfinite(p) else p
    return v


def rc_resumen(deltas_obs, deltas_placebo):
    """R-C: fraccion de configs con Delta>0 frente a la fraccion bajo el mismo placebo en todas (draw b aplicado a cada config: dist[b]). deltas_obs {cfg: Delta}, deltas_placebo {cfg: array n_perm}.
    -> dict(n_configs, frac_obs_pos, frac_placebo_media, frac_placebo_p95, p_perm_frac)."""
    cf = sorted(deltas_obs)
    if not cf:
        return dict(n_configs=0)
    D = np.stack([np.asarray(deltas_placebo[c]) for c in cf]); fo = float(np.mean([deltas_obs[c] > 0 for c in cf])); fp = (D > 0).mean(axis=0)
    return dict(n_configs=len(cf), frac_obs_pos=fo, frac_placebo_media=float(fp.mean()), frac_placebo_p95=float(np.quantile(fp, 0.95)), p_perm_frac=float((1 + (fp >= fo).sum()) / (1 + len(fp))))


# ------------------------------------------------------------------ ejecucion sobre celdas
def resumen_celda(T, X, S_n, con_ev, bkfee, n_perm, seed):
    res = {}
    for coin, g in T.groupby('coin'):
        d = g.dia.iloc[0]
        r = dict(instancias=int(len(g)), fantasmas=int(g.fantasma.sum()), cierto=int(g.cierto.sum()), faltantes=int(g.faltante.sum()), causas={str(k): int(v) for k, v in g.causa.value_counts(dropna=True).items()},
                 por_motivo={m: dict(n=int(len(h)), fantasmas=int(h.fantasma.sum())) for m, h in g.groupby('motivo_alta')}, lados_armados=int(S_n.get(coin, 0)),
                 cupo_pre_max=int(g.cupo_pre.max()), cupo_pre_p99=float(g.cupo_pre.quantile(0.99)), slug_pre_max=int(g.slug_pre.max()))
        x = X[X.coin == coin]; r['rellenos'] = int(len(x)); r['rellenos_cierto'] = int(x.cierto.sum()); r['rellenos_fantasma'] = int((~x.cierto).sum())
        if (coin, d) in PARTIAL:
            r = dict(estado='MISSING (PARTIAL: dia-moneda sin cobertura completa)', instancias=r['instancias']); res[coin] = r; continue
        if con_ev:
            xp = x.copy(); xp['pnl'] = pnl_unidades(xp, bkfee); r.update(delta_obs(xp, S_n.get(coin, 0)))
            if np.isfinite(xp.pnl).all() and len(xp):
                pl, inv = placebo(g.reset_index(drop=True), pnl_por_instancia(g.reset_index(drop=True), xp), n_perm, seed)
                r['p_perm'] = p_perm(r['delta_usd'], pl); r['placebo_mediana'] = float(np.median(pl))
        res[coin] = r
    return res


def procesa(celda, d, out, con_ev, n_perm, seed, th):
    import a_r1ws_agrega as AG  # lazy: importa bk_* de dev-bk-f4 (G-1)
    nom = celda.rstrip('/').replace('/', '_')[-110:]; od = os.path.join(out, nom); os.makedirs(od, exist_ok=True)
    mf = os.path.join(od, f'manifest_{d}.json')
    ord_f = glob.glob(os.path.join(celda, f'ordenes_*_base_{d}.pkl')); prep_f = AF.PREP + f'a15_{d}.npz'
    if len(ord_f) != 1 or not os.path.isfile(prep_f):
        json.dump(dict(job=JOB, celda=celda, dia=d, status='BLOCKED', razon=f'ordenes {len(ord_f)} (se exige 1) / prep {os.path.isfile(prep_f)}'), open(mf, 'w')); return None
    ins = dict(ordenes=sha_f(ord_f[0]), prep=sha_f(prep_f), codigo=sha_f(__file__), filtro=sha_f(AF.__file__), th=th, con_ev=bool(con_ev), n_perm=n_perm, seed=seed)
    if os.path.isfile(mf):
        try:
            m0 = json.load(open(mf))
            if m0.get('status') == 'COMPLETE' and m0.get('inputs') == ins and os.path.isfile(os.path.join(od, f'tag_{d}.pkl')) and sha_f(os.path.join(od, f'tag_{d}.pkl')) == m0.get('sha_salida'):
                return m0['resumen']                                           # idempotente: mismas entradas+codigo => mismo resultado, no se recalcula (sin filas duplicadas)
        except (ValueError, OSError):
            pass                                                               # manifest corrupto => se recalcula
    json.dump(dict(job=JOB, celda=celda, dia=d, status='RUNNING', inputs=ins, t_ini=time.time()), open(mf + '.tmp', 'w')); os.replace(mf + '.tmp', mf)
    c = AG.carga_celda(celda, d)
    if c is None:
        json.dump(dict(job=JOB, celda=celda, dia=d, status='BLOCKED', razon='sin frec_DIA.json'), open(mf, 'w')); return None
    U, R, S = c
    import bk_fee as BKFEE
    P = AF.Prep.desde_dia(d); T = cupo_de_tabla_completa(etiqueta(R, P, th), pd.read_pickle(ord_f[0])); X = une_unidades(T, U)
    S_n = Counter(coin for coin, _, _ in S)
    resumen = resumen_celda(T, X, S_n, con_ev, BKFEE, n_perm, seed)
    fo = os.path.join(od, f'tag_{d}.pkl'); T.to_pickle(fo + '.tmp'); os.replace(fo + '.tmp', fo)
    cob = dict(instancias_recibidas=int(len(R)), instancias_etiquetadas=int(len(T)), duplicadas=0, invalidas=0, unidades=int(len(U)), faltantes=int(T.faltante.sum()))
    json.dump(dict(job=JOB, celda=celda, dia=d, status='COMPLETE', inputs=ins, sha_salida=sha_f(fo), cobertura=cob, resumen=resumen, t_fin=time.time()), open(mf + '.tmp', 'w'), indent=1, default=str); os.replace(mf + '.tmp', mf)
    return resumen


def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument('--celda', action='append', default=[]); ap.add_argument('--glob', default=None); ap.add_argument('--dia', action='append', required=True)
    ap.add_argument('--out', required=True); ap.add_argument('--con-ev', action='store_true'); ap.add_argument('--n-perm', type=int, default=1000); ap.add_argument('--seed', type=int, default=20261203); ap.add_argument('--th', type=float, default=AF.TH_DEF)
    a = ap.parse_args(argv)
    guarda_dias(a.dia)
    celdas = list(a.celda) + (sorted(glob.glob(a.glob)) if a.glob else [])
    if not celdas:
        raise SystemExit('sin celdas')
    os.makedirs(a.out, exist_ok=True)
    import f7_modulos_g1 as G1
    import a_r1ws_agrega  # noqa: F401  (carga los bk_* antes del sello)
    G1.registra(a.out, 'pura_tag')
    parcial = {}
    for c in celdas:
        for d in a.dia:
            parcial[f'{os.path.basename(c.rstrip("/"))}|{d}'] = procesa(c, d, a.out, a.con_ev, a.n_perm, a.seed, a.th)
            json.dump(dict(job=JOB, parcial=parcial, repro=' '.join(sys.argv)), open(os.path.join(a.out, 'resumen_parcial.json.tmp'), 'w'), indent=1, default=str)
            os.replace(os.path.join(a.out, 'resumen_parcial.json.tmp'), os.path.join(a.out, 'resumen_parcial.json'))
    ok = sum(1 for v in parcial.values() if v is not None)
    print('COMPLETE' if ok == len(parcial) else 'PARTIAL', ok, '/', len(parcial))
    return 0 if ok == len(parcial) else 1


if __name__ == '__main__':
    sys.exit(main())
