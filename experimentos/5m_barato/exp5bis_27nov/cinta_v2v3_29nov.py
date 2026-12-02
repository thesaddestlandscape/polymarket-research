#!/usr/bin/env python3
"""cinta_v2v3_29nov.py DIA [--out DIR] [--sin-estado]  (29-Nov, ronda de cierre, punto 2/ANEXO6 §1). Reconstruye la CINTA del motor (tape_DIA.pkl de precursores_barrido: fills de MAKER BUY side0, reloj = print libro5_tx (recv) de la tx,
horas sanas) con la cadena V2 (ExchangeV2 0xe1111800) Y V3 (ExchangeV3 0xe3333700, mercados Protocol V2 de gamma `version=v2`). SOLO LECTURA de datalogs/libro5_tx/gamma-cache; 0 red, 0 ordenes. Pesado: por scripts/cron_pesado.sh + ulimit -v.
Diferencias respecto a precursores_barrido/prep_day.py (que solo leia keep_onchain_re_as_b = V2):
  (1) segunda cadena: onchain_fills_v3_DIA.csv.gz (via cadena_v2v3.rutas_cadena) filtrada a tokens 5m de sa_ms; (2) el taker-exchange de V3 es 0xe3333700 (EX de fills_makers es el de V2): se normaliza ANTES de fills_makers,
  si no las filas propias del tomador entrarian como fills de maker; (3) version POR MERCADO: una fila V3 solo entra si el token es 'v2' en gamma (o no esta en la cache: contado); filas V2 de tokens 'v2' se cuentan (no se quitan: invariancia);
  (4) sanidad horaria: V2 = regla ORIGINAL sin cambios (mezcla de monedas de esa cadena) => ETH y dias <=22-Nov bit a bit; V3 = por MONEDA (COMPLETE por moneda); (5) BTC aparte (tape_btc_DIA.pkl, tokens gamma 5m): cinta SIN libro => motor BTC sigue BLOCKED (sa_ms sin BTC);
  (6) manifest con hash de codigo/entradas, cobertura join en AMBAS direcciones y mercados esperados por moneda (gamma 288/dia)."""
import sys, os, json, glob, gzip, time, hashlib, collections
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, pandas as pd
import cadena_v2v3 as CV
import sin_mapar_A_28nov as SM
import cinta_baseline_29nov as BL
CP = '/root/polymarket-research-dev/misiones/5m_barato/sonda1/p2/captura_prints'; sys.path.insert(0, CP)
import reconstructor_relleno as RR
DL = '/root/polymarket-research-datalogs/'; TXD = '/mnt/HC_Volume_106538179/libro5_tx/'
EX3 = '0xe3333700ca9d93003f00f0f71f8515005f6c00aa'
OUTD = DL + 'exp5bis_27nov/paso3/cierre_29nov/cinta/'
COLS = ['tipo', 'ts_est', 'tx', 'log_index', 'maker', 'taker', 'side', 'token_id', 'maker_amt', 'taker_amt']
SLCOLS = ['token_id', 'price', 'sh', 'side', 't_ws_ms', 'src', 'tx', 'log_index', 'maker', 'ts_est']
UMBRAL = 0.95; NMIN = 50


def sha16f(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''): h.update(b)
    return h.hexdigest()[:16]


def tokens_gamma(dia, cache):
    """token -> (moneda, version gamma) de la rejilla 5m del dia (4 monedas). Solo registros validados (endDate exacto). + slug por token."""
    tv = {}; slug = {}; esperados = {}; con_gamma = {}
    for c in ('eth', 'sol', 'xrp', 'btc'):
        n = 0; g = 0
        for s, _, _ in SM.rejilla(dia, c, '5m'):
            n += 1; r = cache.get(s)
            if r:
                g += 1
                for t in r['tokens']: tv[t] = (c, r['version']); slug[t] = s
        esperados[c] = n; con_gamma[c] = g
    return tv, slug, esperados, con_gamma


def lee_cadena(rutas, tokens):
    out = []
    for p in rutas:
        for c in pd.read_csv(p, usecols=COLS, dtype={'token_id': str, 'maker': str, 'taker': str, 'tx': str}, chunksize=400000):
            out.append(c[c.token_id.isin(tokens)])
    return pd.concat(out) if out else pd.DataFrame(columns=COLS)


def build(dia, out=OUTD, con_estado=True, con_btc=True):
    os.makedirs(out, exist_ok=True); t0 = time.time()
    mapa = CV.mapa_token_moneda(dia); tok5 = set(mapa)                     # sa_ms 5min: ETH/SOL/XRP (universo del motor)
    cache = SM.carga_cache(); tv, slug, esperados, con_gamma = tokens_gamma(dia, cache)
    tok_btc = {t for t, (c, v) in tv.items() if c == 'btc'} if con_btc else set()
    v2 = sorted(glob.glob(DL + f'keep_onchain_re_as_b/onchain_fills_{dia}*.csv.gz'))                      # IGUAL que prep_day.py
    v3 = [p for v, p in CV.rutas_cadena(dia, exigir_v3=False) if v == 'v3']
    ent = dict(v2=[(os.path.basename(p), os.path.getsize(p), sha16f(p)) for p in v2], v3=[(os.path.basename(p), os.path.getsize(p), sha16f(p)) for p in v3],
               sa_ms=sha16f(CV.ruta_mapa(dia)), sa_ms_fichero=os.path.basename(CV.ruta_mapa(dia)), gamma_cache=sha16f(SM.CACHE), codigo=sha16f(__file__), reconstructor=sha16f(CP + '/reconstructor_relleno.py'))
    ch2 = lee_cadena(v2, tok5 | tok_btc); ch3 = lee_cadena(v3, tok5 | tok_btc) if v3 else pd.DataFrame(columns=COLS)
    anom = dict(v2_filas_token_gamma_v2=int(ch2.token_id.map(lambda t: tv.get(t, ('', ''))[1] == 'v2').sum()) if len(ch2) else 0,
                v3_filas_token_gamma_v1=int(ch3.token_id.map(lambda t: tv.get(t, ('', ''))[1] == 'v1').sum()) if len(ch3) else 0,
                v3_filas_token_sin_gamma=int((~ch3.token_id.isin(tv)).sum()) if len(ch3) else 0)
    if len(ch3):                                                           # version por mercado: V3 solo para tokens gamma 'v2' (o sin gamma, contado)
        okv = ch3.token_id.map(lambda t: tv.get(t, ('', 'v2'))[1] == 'v2'); ch3 = ch3[okv.values]
        ch3 = ch3.assign(taker=ch3.taker.where(ch3.taker.str.lower() != EX3, RR.EX))   # normaliza el taker-exchange de V3 al EX que espera fills_makers
    dd = pd.Timestamp(dia); fr = []
    for dday in [(dd + pd.Timedelta(days=i)).strftime('%Y-%m-%d') for i in (-1, 0, 1)]:
        for f in sorted(glob.glob(TXD + f'libro5_tx_{dday}_*.csv.gz')):
            fr.append(pd.read_csv(f, header=None, names=['t_ev', 'token', 'tx', 'recv'], dtype={'token': str, 'tx': str}))
    ent['libro5_tx_ficheros'] = len(fr)
    tws, _ = RR.tx_ws(fr, con_tokens=False); del fr
    def cadena(df, toks):
        d = df[df.token_id.isin(toks)] if len(df) else df
        return RR.reconstruir(RR.fills_makers(d), tws) if len(d) else None
    def sl_de(chain, keep): return chain[keep & (chain.side.values == 0)][SLCOLS].copy()
    partes = []; bad_v2 = []; bad_v3 = {}; stats = {}
    c2 = cadena(ch2, tok5)                                                 # ---- V2: regla ORIGINAL (invariancia)
    if c2 is not None:
        ok = RR.horas_sanas(c2, UMBRAL); t = pd.to_datetime(c2.ts_est, unit='s', utc=True)
        keep = np.array([(a, b) in ok for a, b in zip(t.dt.strftime('%Y-%m-%d'), t.dt.hour)]); partes.append(sl_de(c2, keep))
        bad_v2 = sorted([dia, h] for h in range(24) if (dia, h) not in ok); stats['v2'] = dict(fills=int(len(c2)), cob_tx_ws=float((c2.src == 'tx_ws').mean()))
    c3 = cadena(ch3, tok5)                                                 # ---- V3: sanidad POR MONEDA
    if c3 is not None:
        cm = c3.token_id.map(mapa); frames = []
        for c in sorted(set(cm.dropna())):
            sub = c3[(cm == c).values]; ok = RR.horas_sanas(sub, UMBRAL); t = pd.to_datetime(sub.ts_est, unit='s', utc=True)
            keep = np.array([(a, b) in ok for a, b in zip(t.dt.strftime('%Y-%m-%d'), t.dt.hour)]); frames.append(sl_de(sub, keep))
            bad_v3[c] = sorted([dia, h] for h in range(24) if (dia, h) not in ok)
            stats['v3_' + c] = dict(fills=int(len(sub)), cob_tx_ws=float((sub.src == 'tx_ws').mean()), horas_malas=len(bad_v3[c]))
        partes += frames
    sl = pd.concat(partes) if partes else pd.DataFrame(columns=SLCOLS)
    sl = sl.sort_values(['t_ws_ms', 'tx', 'log_index'], kind='stable')
    sl.to_pickle(out + f'tape_{dia}.pkl.tmp'); os.replace(out + f'tape_{dia}.pkl.tmp', out + f'tape_{dia}.pkl')
    # ---- BTC aparte (misma regla V3 por moneda para BTC; V2 por su cadena)
    btc_info = {}
    if tok_btc:
        b2 = ch2[ch2.token_id.isin(tok_btc)] if len(ch2) else ch2
        b3 = ch3[ch3.token_id.isin(tok_btc)] if len(ch3) else ch3
        fb = []
        for nombre, b in (('v2', b2), ('v3', b3)):
            if not len(b): continue
            c = cadena(b, tok_btc)
            if c is None: continue
            ok = RR.horas_sanas(c, UMBRAL); t = pd.to_datetime(c.ts_est, unit='s', utc=True)
            keep = np.array([(a, b_) in ok for a, b_ in zip(t.dt.strftime('%Y-%m-%d'), t.dt.hour)]); fb.append(sl_de(c, keep))
            btc_info[nombre] = dict(fills=int(len(c)), cob_tx_ws=float((c.src == 'tx_ws').mean()), horas_malas=24 - len({h for _, h in ok}), filas_tape=int(len(fb[-1])))
        sb = pd.concat(fb).sort_values(['t_ws_ms', 'tx', 'log_index'], kind='stable') if fb else pd.DataFrame(columns=SLCOLS)
        sb.to_pickle(out + f'tape_btc_{dia}.pkl.tmp'); os.replace(out + f'tape_btc_{dia}.pkl.tmp', out + f'tape_btc_{dia}.pkl')
        btc_info['filas_tape'] = int(len(sb)); btc_info['hash_btc'] = BL.hash_df(sb) if len(sb) else None
    # ---- cobertura por moneda y hashes
    cm_tape = sl.token_id.map(mapa).fillna('sin_mapa'); por = {}
    for c in ('eth', 'sol', 'xrp'):
        g = sl[(cm_tape == c).values]
        mk_tape = {slug.get(t) for t in g.token_id.unique() if slug.get(t)}
        chs = pd.concat([x for x in (ch2, ch3) if len(x)]) if (len(ch2) or len(ch3)) else ch2
        chs_c = chs[chs.token_id.map(mapa).values == c] if len(chs) else chs
        mk_chain = {slug.get(t) for t in chs_c[chs_c.tipo == 'F'].token_id.unique() if slug.get(t)} if len(chs_c) else set()
        por[c] = dict(filas_tape=int(len(g)), sha256=(BL.hash_df(g) if len(g) else None), mercados_esperados=esperados[c], mercados_gamma_valido=con_gamma[c],
                      mercados_con_fila_cadena=len(mk_chain), mercados_con_fila_tape=len(mk_tape), frac_mercados_cadena=round(len(mk_chain) / esperados[c], 4), frac_mercados_tape=round(len(mk_tape) / esperados[c], 4))
    est = None
    if con_estado:
        ext = {}
        for c in ('btc',): ext.update({t: 'btc' for t, (cc, v) in tv.items() if cc == 'btc'})
        est = CV.estado_dia_moneda(dia, True, ext)
        est = {k: v for k, v in est.items() if k in ('eth', 'sol', 'xrp', 'btc')}
    man = dict(job='cinta_v2v3_29nov', dia=dia, generado=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), segundos=round(time.time() - t0, 1), entradas=ent, anomalias_version=anom,
               por_moneda=por, stats_cadena=stats, btc=btc_info, estado_cadena_v2v3=est, bad_v2_legacy=bad_v2, bad_v3_por_moneda=bad_v3, nota='tape_DIA.pkl = ETH/SOL/XRP 5m; BTC en tape_btc_DIA.pkl (sin libro en sa_ms)')
    json.dump(dict(bad=bad_v2, bad_v3_por_moneda=bad_v3, fills=stats.get('v2', {}).get('fills', 0), cob_tx_ws=stats.get('v2', {}).get('cob_tx_ws'), side0_sanas=int(len(sl))), open(out + f'bad_{dia}.json', 'w'))
    json.dump(man, open(out + f'cinta_manifest_{dia}.json.tmp', 'w'), indent=1, default=str); os.replace(out + f'cinta_manifest_{dia}.json.tmp', out + f'cinta_manifest_{dia}.json')
    return man


if __name__ == '__main__':
    a = sys.argv[1:]; out = OUTD
    if '--out' in a: out = a[a.index('--out') + 1]; 
    dias = [x for x in a if x.startswith('20')]
    for d in dias:
        m = build(d, out, con_estado='--sin-estado' not in a, con_btc='--sin-btc' not in a)
        print(d, {c: (v['filas_tape'], v['frac_mercados_cadena']) for c, v in m['por_moneda'].items()}, 'btc', m['btc'].get('filas_tape'), 'anom', m['anomalias_version'], m['segundos'], 's', flush=True)
