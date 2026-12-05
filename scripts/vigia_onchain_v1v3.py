#!/usr/bin/env python3
"""vigia_onchain_v1v3.py (5-Dic; OK Javi 'solucionarlo integro'). Cron diario ~11:05Z. Solo lectura (datalogs + GET publicos de gamma/clob-markets); 0 ordenes.
Evita el ciego V1-only de 23-Nov..5-Dic (lectores que solo leian onchain_fills V1 y daban SOL/XRP/ETH vacios en silencio). Avisos Telegram (latch por CLAVE estable, sin valores recalculados):
  A) filas_bajas:D        filas F+M de V1+V3 del dia D-1 < 50 % de la mediana de los 7 dias previos (>=3 dias con dato).
  B) falta_v3:D / falta_v1:D / gz_corrupto:D:v  V3 ausente desde 23-Nov; V1 ausente CUALQUIER dia (la version no se fija por fecha, ronda 5); fichero gz truncado.
  C) version_gamma:coin:marco:v   la version de gamma (`version`) de un mercado updown cambia respecto a la ultima lectura (p.ej. BTC 15m v1->v2: exige V3 en sus lectores) o es distinta de v1/v2, o negRisk=True.
  D) taker_desconocido:0x..       direccion que es `taker` en >=10 % de las filas F del dia D-1 (los exchanges V1/V3 son ~37 %; los bots, <=3 %) y no es un exchange conocido (otro contrato que ningun lector conoce).
Estado fuera de git: datalogs/vigia_onchain_v1v3_estado.json; log: logs/vigia_onchain_v1v3.log. Uso: vigia_onchain_v1v3.py [--sin-telegram] [--hoy YYYY-MM-DD]"""
import sys, os, json, gzip, time, zlib, statistics, datetime as dt
sys.dont_write_bytecode = True
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ); sys.path.insert(0, RAIZ + '/experimentos/5m_barato/exp5bis_27nov')
import cadena_v2v3 as CV
import cadena_norm as CN
EST = '/root/polymarket-research-datalogs/vigia_onchain_v1v3_estado.json'
CONOCIDOS = {CN.EX_V1, CN.EX_V3}
UMBRAL_BAJO = 0.5; VENT = 8; TAKER_FRAC = 0.10
MONEDAS = ('btc', 'eth', 'sol', 'xrp', 'bnb', 'doge', 'hype'); MARCOS = {'5m': 300, '15m': 900}
GAMMA = 'https://gamma-api.polymarket.com/markets'


def log(m): print(f"{dt.datetime.now(dt.timezone.utc).strftime('%FT%TZ')} {m}", flush=True)


def cuenta(path):
    """(filas, filas_F, {taker: n en filas F}) en streaming; None si el gz esta truncado/corrupto."""
    n = nf = 0; tk = {}
    try:
        with gzip.open(path, 'rt') as f:
            f.readline()
            for l in f:
                n += 1
                if l[0] == 'F':
                    nf += 1; t = l.split(',', 9)[7].lower(); tk[t] = tk.get(t, 0) + 1
    except (EOFError, OSError, gzip.BadGzipFile, zlib.error, IndexError, UnicodeDecodeError) as e:   # IndexError/Unicode: cuerpo danado que descomprime a basura
        log(f'gz corrupto {path}: {e}'); return None
    return n, nf, tk


def completo(d, r):
    """Un dia cacheado solo se reutiliza si tiene datos de TODAS las versiones exigidas ese dia (V3 desde 23-Nov, V1 SIEMPRE): un None (fichero que aun no estaba) se vuelve a leer."""
    return (not CN.v3_requerida(d) or r['v3'] is not None) and (not CN.v1_requerida(d) or r['v1'] is not None)


def dia_datos(d, est, reusar):
    """-> dict(v1=n|None, v3=n|None, f=nF, taker_top={dir: frac}, invalidos=[v]) con cache de dias cerrados."""
    if reusar and d in est.get('dias', {}): return est['dias'][d]
    r = dict(v1=None, v3=None, f=0, taker_top={}, invalidos=[]); tk = {}; rutas = dict(CN.rutas(d, estricto=False))      # UNICO resolvedor (CN.rutas): version -> ruta de lo que exista
    for v, ver in (('v1', 'v2'), ('v3', 'v3')):
        p = rutas.get(ver)
        if not p: continue
        c = cuenta(p)
        if c is None: r['invalidos'].append(v); continue
        r[v], nf, t = c; r['f'] += nf
        for a, k in t.items(): tk[a] = tk.get(a, 0) + k
    if r['f']: r['taker_top'] = {a: round(k / r['f'], 4) for a, k in sorted(tk.items(), key=lambda x: -x[1])[:5]}
    return r


def consulta_gamma(coin, marco, seg, get):
    e = int(time.time()) // seg * seg
    try: j = get(GAMMA, params={'slug': f'{coin}-updown-{marco}-{e}'}, timeout=10).json()
    except Exception as ex: log(f'gamma {coin} {marco}: {type(ex).__name__}'); return None
    if not j: return None                        # missing != cambio
    m = j[0]; return dict(version=str(m.get('version')), neg=bool(m.get('negRisk')))


def evalua(hoy, est, get=None):
    """-> (alertas {clave: texto}, estado nuevo). Pura salvo red (get) y lectura de datalogs."""
    alertas = {}; D1 = (dt.date.fromisoformat(hoy) - dt.timedelta(days=1)).isoformat()
    dias = [(dt.date.fromisoformat(hoy) - dt.timedelta(days=k)).isoformat() for k in range(1, VENT + 1)]
    est.setdefault('dias', {})
    for d in dias:
        est['dias'][d] = dia_datos(d, est, reusar=(d not in dias[:2] and d in est['dias'] and not est['dias'][d]['invalidos'] and completo(d, est['dias'][d])))
    for d in list(est['dias']):
        if d not in dias: del est['dias'][d]
    r = est['dias'][D1]
    for v in r['invalidos']: alertas[f'gz_corrupto:{D1}:{v}'] = f'{D1}: fichero on-chain {v} truncado/corrupto'
    if CN.v3_requerida(D1) and r['v3'] is None and 'v3' not in r['invalidos']: alertas[f'falta_v3:{D1}'] = f'{D1}: falta onchain_fills_v3 (V3 obligatoria desde 2026-11-23); todo lector V1-only da SOL/XRP/ETH/BTC vacios'
    if CN.v1_requerida(D1) and r['v1'] is None and 'v1' not in r['invalidos']: alertas[f'falta_v1:{D1}'] = f'{D1}: falta onchain_fills V1'
    tot = lambda x: (x['v1'] or 0) + (x['v3'] or 0)
    prev = [tot(est['dias'][d]) for d in dias[1:] if tot(est['dias'][d]) > 0]
    if len(prev) >= 3 and tot(r) < UMBRAL_BAJO * statistics.median(prev):
        alertas[f'filas_bajas:{D1}'] = f'{D1}: filas V1+V3 = {tot(r):,} (V1 {r["v1"]}, V3 {r["v3"]}) < {UMBRAL_BAJO:.0%} de la mediana de {len(prev)} dias previos ({int(statistics.median(prev)):,})'
    for a, fr in r['taker_top'].items():
        if fr >= TAKER_FRAC and a not in CONOCIDOS: alertas[f'taker_desconocido:{a}'] = f'{D1}: la direccion {a} es taker en {fr:.0%} de las filas F (exchange V1/V3 conocidos: {sorted(CONOCIDOS)}); posible exchange/contrato nuevo que ningun lector conoce'
    if get is not None:
        vers = est.setdefault('versiones', {}); primera = not vers; cand = est['_cand_versiones'] = {}   # cambios de version: se confirman en main() SOLO tras enviar el aviso (si falla el envio, manana se vuelve a avisar)
        for c in MONEDAS:
            for mc, seg in MARCOS.items():
                g = consulta_gamma(c, mc, seg, get)
                if g is None: continue
                k = f'{c}:{mc}'; antes = vers.get(k, {}).get('version')
                if g['version'] not in ('v1', 'v2'): alertas[f'version_gamma:{k}:{g["version"]}'] = f'gamma {k}: version {g["version"]!r} desconocida (solo se conocen v1/v2)'
                elif antes and antes != g['version'] and not primera: alertas[f'version_gamma:{k}:{g["version"]}'] = f'gamma {k}: version {antes} -> {g["version"]} (los lectores deben leer V3 para ese mercado)'
                if g['neg']: alertas[f'negrisk_gamma:{k}'] = f'gamma {k}: negRisk=True (exchange neg-risk distinto al conocido)'
                if antes is None: vers[k] = dict(version=g['version'], visto=hoy)      # primera lectura: siembra
                elif antes == g['version']: vers[k]['visto'] = hoy
                else: cand[k] = dict(version=g['version'], visto=hoy)
    return alertas, est


def main():
    a = sys.argv[1:]; hoy = a[a.index('--hoy') + 1] if '--hoy' in a else dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d')
    try: est = json.load(open(EST))
    except (OSError, ValueError): est = {}
    import requests
    alertas, est = evalua(hoy, est, get=requests.get)
    cand = est.pop('_cand_versiones', {}); enviados = est.setdefault('enviados', {})
    for k in [k for k in enviados if k not in alertas]: del enviados[k]       # condicion resuelta: si vuelve, se avisa de nuevo
    nuevas = [k for k in alertas if k not in enviados]
    log(f'dias={ {d: (v["v1"], v["v3"]) for d, v in sorted(est["dias"].items())} } alertas={sorted(alertas)} nuevas={nuevas}')
    if nuevas and '--sin-telegram' not in a:
        try:
            from shadow_digest import enviar_telegram
            enviar_telegram('ON-CHAIN V1/V3 vigia:\n' + '\n'.join(alertas[k] for k in nuevas)); enviados.update({k: hoy for k in nuevas})
            est['versiones'].update(cand)                                          # aviso enviado: el cambio de version queda registrado
        except Exception as e: log(f'telegram FALLO {type(e).__name__}: {e} (se reintenta manana)')
    if not nuevas: est['versiones'].update(cand)                              # sin avisos pendientes (p.ej. ya enviado antes): confirmar
    est['ultima_ejecucion'] = hoy; tmp = EST + '.tmp'; json.dump(est, open(tmp, 'w'), indent=1); os.replace(tmp, EST)


if __name__ == '__main__': main()
