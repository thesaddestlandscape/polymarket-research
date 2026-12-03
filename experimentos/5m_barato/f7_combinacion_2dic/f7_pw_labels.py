"""f7_pw_labels.py (engineer 3-Dic, cola 5.7) -- etiquetas CAUSALES por ventana 5m para R-T1/R-T3 (REGLAS_TIPICIDAD_3dic.json, sha b8550342...). Solo lectura de data/prices; 0 red, 0 ordenes.
rv60_pool(t_w) = media ETH/SOL/XRP de rv(a, t_w-3600, t_w) (formula tip2.py/r.py), solo muestras con t < t_w. Si alguna moneda tiene <5 muestras => NaN => c CIERTA (fail-closed hacia F).
etiquetas(): {t_w: True(c cierta -> F) | False(usar X)}. t_w = inicio de la ventana = fin - 300."""
import numpy as np, pandas as pd
UMBRAL = {'R-T1': 122.0, 'R-T3': 155.15}
def carga_precios(prices_dir, dias, coins=('ETH', 'SOL', 'XRP')):
    pr = []
    for d in dias:
        x = pd.read_csv(f'{prices_dir}/{d}.csv', usecols=['timestamp_utc', 'asset', 'price_usd']); pr.append(x[x.asset.isin(coins)])
    pr = pd.concat(pr); pr['t'] = pd.to_datetime(pr.timestamp_utc, utc=True, format='ISO8601').dt.tz_localize(None).values.astype('datetime64[s]').astype('int64')
    return {a: g.sort_values('t')[['t', 'price_usd']].drop_duplicates('t').values for a, g in pr.groupby('asset')}
def rv(PX, a, t0, t1):
    if a not in PX: return np.nan
    v = PX[a]; i0, i1 = np.searchsorted(v[:, 0], [t0, t1]); x = v[i0:i1, 1]       # [t0, t1): estrictamente < t1 (causal)
    if len(x) < 5: return np.nan
    return float(np.diff(np.log(x)).std() * np.sqrt(3600 / max(1, (t1 - t0) / len(x))) * 1e4)
def rv60_pool(PX, t_w, coins=('ETH', 'SOL', 'XRP')):
    r = [rv(PX, a, t_w - 3600, t_w) for a in coins]
    return float('nan') if any(np.isnan(r)) else float(np.mean(r))
def etiquetas(PX, tws, regla='R-T1', umbral=None):
    u = UMBRAL[regla] if umbral is None else umbral
    out = {}
    for t in tws:
        v = rv60_pool(PX, int(t)); out[int(t)] = True if np.isnan(v) else bool(v > u)
    return out
def ventanas_dia(dia):
    t0 = int(pd.Timestamp(dia, tz='UTC').timestamp()); return list(range(t0, t0 + 86400, 300))
if __name__ == '__main__':       # python3 -I f7_pw_labels.py DIA REGLA(R-T1|R-T3) OUT.json  -> {t_w: c}
    import sys, json; d, regla, out = sys.argv[1:4]
    PX = carga_precios('/root/polymarket-research/data/prices', [(pd.Timestamp(d) - pd.Timedelta(days=1)).strftime('%Y-%m-%d'), d])
    lab = etiquetas(PX, ventanas_dia(d), regla); json.dump({str(k): v for k, v in lab.items()}, open(out, 'w')); print(d, regla, 'ventanas', len(lab), 'c cierta', sum(lab.values()))
