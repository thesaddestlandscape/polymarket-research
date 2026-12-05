"""cf_lib_v2.py (5-Dic): VERSION NUEVA de cf_lib.py (que esta en HASHES_CODIGO.txt, no se edita) con normalizacion V1+V3 del taker. Pendiente: firma de HASHES_CODIGO v2 y apuntar cf_diario_v2.py (cron 10:25) a esta.
NOTA DORMIDO: fee_rate / taker_stats_dia / cached_stats de ESTE modulo no los llama nadie: los usa build_set.py, que importa cf_lib (v1) y cuyos sets I/V estan CONGELADOS con v1 (no se migra). Quedan dormidos hasta un prereg nuevo de build_set v2 (PENDIENTE de la lista).
--
cf_lib.py -- utilidades del CONTRAFACTUAL SHADOW 'tomadores informados' sobre B (solo lectura de produccion).
Semantica de lado/precio copiada de verificacion/vlib.py (side==1: el maker VENDE el token => compra el lado opuesto a 1-pc).
"""
import gzip, json, os, subprocess, sys, datetime as dt
sys.path.insert(0, '/root/polymarket-research/experimentos/5m_barato/exp5bis_27nov')   # helper UNICO V1+V3 (5-Dic)
import cadena_norm as CN
import fee_mercado as FM
import numpy as np, pandas as pd

EX = CN.EX_V1     # contrato exchange (taker de las filas del lado 'orden maker'); V3 se normaliza a EX_V1 con CN.normaliza_taker
US = '0x659a40ff9920febc5a66836213040924343d297f'     # wallet dedicada (B)
RG = '/mnt/HC_Volume_106538179/m5_registro/m5_registro_%s.csv.gz'
OC = '/mnt/HC_Volume_106538179/m5_onchain/m5_onchain_%s.csv.gz'
DES_PATH = '/root/polymarket-research-datalogs/maker_ms_desenlaces_cache.json'
CACHE = '/mnt/HC_Volume_106538179/agentes_datos/as_tomador/contrafactual_v2/'   # fuera de git; PROPIA de v2 (la de v1 no se toca: sus taker_stats pueden ser pre-V3 / fee 0,07 fijo)
COINS = ('ETH', 'SOL', 'XRP')


def dday(d, k):
    return (dt.date.fromisoformat(d) + dt.timedelta(days=k)).isoformat()


def token_map(d):
    """token_id -> (coin, mid, fin_epoch, lado) de las filas 'k' de m5_registro D-1, D, D+1 (5min ETH/SOL/XRP)."""
    tok = {}
    for k in (-1, 0, 1):
        try:
            p = subprocess.Popen("gzip -dc '%s' 2>/dev/null | grep -a '^k,'" % (RG % dday(d, k)), shell=True, stdout=subprocess.PIPE)
        except Exception:
            continue
        for ln in p.stdout:
            c = ln.decode().rstrip('\n').split(',')
            if len(c) >= 8 and c[4] == '5min' and c[3] in COINS:
                tok[c[2]] = (c[3], int(c[5]), int(dt.datetime.fromisoformat(c[6]).timestamp()), c[7])
        p.wait()
    return tok


PRE_PATH = '/root/polymarket-research-datalogs/precierre_desenlaces_cache.json'   # slug -> 'Up'/'Down' (oficial; cobertura completa, 0 discrepancias vs DES en 1.772 mercados del 22-Oct)


def load_des():
    """Devuelve (DES mid->'YES'/'NO', PRE slug->'Up'/'Down'). DES manda; PRE rellena los mercados que DES aun no tiene (Up==YES)."""
    return json.load(open(DES_PATH)), json.load(open(PRE_PATH))


def fills_dia(d, des, chunk=60000):
    """Filas F (relleno de una orden maker; taker != contrato) 5m ETH/SOL/XRP del archivo on-chain del dia d, con derivados.
    Devuelve DataFrame compacto: ts,coin,mid,fin,yes,sh,pc,maker,taker,gana(-1 sin desenlace),tx,li. Solo resueltos NO se filtran aqui."""
    tok = token_map(d)
    parts = []
    with gzip.open(OC % d, 'rt') as fh:
        for x in pd.read_csv(fh, chunksize=chunk, dtype={'token_id': str, 'tx': str, 'maker': str, 'taker': str},
                             usecols=['tipo', 'ts_est', 'tx', 'log_index', 'maker', 'taker', 'side', 'token_id', 'maker_amt', 'taker_amt']):
            x = x[(x.tipo == 'F') & x.token_id.isin(tok)]
            x = CN.normaliza_taker(x)      # 5-Dic: m5_onchain trae V1+V3; el taker-exchange de V3 es EX_V3 (sin normalizar entraba como 'tomador')
            x = x[x.taker.str.lower() != EX]
            if not len(x):
                continue
            t = x.token_id.map(tok)
            venta = x.side.values == 1
            sh = np.where(venta, x.maker_amt.values, x.taker_amt.values)
            usd = np.where(venta, x.taker_amt.values, x.maker_amt.values)
            lado = t.str[3].values
            yes = np.where(venta, lado == 'NO', lado == 'YES')
            with np.errstate(divide='ignore', invalid='ignore'):
                pc = np.where(venta, 1 - usd / sh, usd / sh)
            mid = t.str[1].astype('int64').values
            D, PRE = des
            dd = pd.Series(mid).astype(str).map(D)
            if dd.isna().any():
                fin_ = t.str[2].astype('int64').values; co_ = t.str[0].str.lower().values
                pre = pd.Series([PRE.get('%s-updown-5m-%d' % (c_, f_ - 300)) for c_, f_ in zip(co_, fin_)]).map({'Up': 'YES', 'Down': 'NO'})
                dd = dd.fillna(pre)
            dv = np.where(dd.isna(), -1, np.where(dd == 'YES', 1, 0)).astype(np.int8)
            gana = np.where(dv < 0, -1, (dv == yes.astype(np.int8))).astype(np.int8)
            parts.append(pd.DataFrame({'ts': x.ts_est.values, 'coin': t.str[0].values, 'mid': mid, 'fin': t.str[2].astype('int64').values,
                                       'yes': yes, 'sh': sh.astype('float64'), 'pc': pc.astype('float64'),
                                       'maker': x.maker.str.lower().values, 'taker': x.taker.str.lower().values,
                                       'gana': gana, 'tx': x.tx.values, 'li': x.log_index.values}))
    if not parts:
        return pd.DataFrame()
    F = pd.concat(parts, ignore_index=True)
    ok = (F.sh > 0) & (F.pc > 0) & (F.pc < 1)
    return F[ok].reset_index(drop=True)


# FEE por (moneda, marco) y fecha: UNICO sitio = exp5bis_27nov/fee_mercado.py (fee_rate; 21-Nov = None -> se excluye; par no medido (fuera de BTC/ETH/SOL/XRP 5m/15m) = KeyError).
fee_rate = FM.fee_rate


def taker_stats_dia(F, d):
    """Por tomador (perspectiva del TOMADOR, solo mercados resueltos, excluye la wallet propia como tomador) de los fills 5m de F:
    n fills, coste = sh*(1-pc), pnl_bruto = -(pnl del maker) = -(sh*gana - sh*pc), fee = fee_rate(coin, '5m', d)*sh*pc*(1-pc) (tasa por mercado y fecha, NO 0,07 fijo).
    Devuelve None si `d` tiene fee ambiguo para alguna moneda de F (21-Nov): el llamador lo excluye (fail-closed). DORMIDO: ver nota del modulo."""
    mal = sorted({c for c in F.coin.values if fee_rate(c, '5m', d) is None}) if len(F) else []
    if mal or fee_rate('ETH', '5m', d) is None:
        print('taker_stats_dia: %s excluido (fee del tomador ambiguo: monedas %s; 21-Nov)' % (d, mal or 'todas'), flush=True); return None
    if not len(F):
        return pd.DataFrame(columns=['taker', 'n', 'coste', 'pnl_bruto', 'fee'])
    G = F[(F.gana >= 0) & (F.taker != US)]
    pm = np.where(G.gana.values == 1, G.sh.values, 0.0) - G.sh.values * G.pc.values
    D = pd.DataFrame({'taker': G.taker.values, 'c': G.sh.values * (1 - G.pc.values), 'p': -pm, 'f': np.array([fee_rate(c, '5m', d) for c in G.coin.values]) * G.sh.values * G.pc.values * (1 - G.pc.values)})
    A = D.groupby('taker').agg(n=('c', 'size'), coste=('c', 'sum'), pnl_bruto=('p', 'sum'), fee=('f', 'sum')).reset_index()
    return A


def cached_stats(d, des):
    """taker_stats del dia d, cacheado en CACHE (fuera de git). Idempotente: si existe se reutiliza. None = dia excluido (fee ambiguo)."""
    import os
    os.makedirs(CACHE, exist_ok=True)
    p = CACHE + 'taker_stats_%s.csv' % d
    if os.path.exists(p):
        return pd.read_csv(p)
    F = fills_dia(d, des)
    A = taker_stats_dia(F, d)
    if A is None: return None       # dia de fee ambiguo: no se cachea ni se usa
    A.to_csv(p + '.tmp', index=False)
    os.replace(p + '.tmp', p)
    return A


def sha256_lines(items):
    import hashlib
    return hashlib.sha256(('\n'.join(sorted(items)) + '\n').encode()).hexdigest()
