#!/usr/bin/env python3
"""cobertura_dia_v3.py DIA OUTDIR  (env MAX_HUECO_S obligatorio: lo fija r5b_extrae_v3.sh, unico sitio del umbral; mawk usa el mismo)
Lee de OUTDIR cob_DIA.tsv (f, tallo, n, tmin, tmax de eventos d/T por fichero, ms EXCHANGE), gaps_DIA.tsv (f, ALL|moneda, ini, fin: huecos > MAX_HUECO_S DENTRO de un fichero)
y opcionalmente cobc_DIA.tsv (f, moneda, n, tmin, tmax) + tokcoin_DIA.txt (monedas esperadas); escribe cobertura_DIA.json (version v3.1).
UN solo calculo (cubre()) para global y para cada moneda: el tramo cubierto de cada fichero = [tmin,tmax] menos SUS huecos intra-fichero; se UNEN los tramos de todos los ficheros
(un hueco de un fichero que otro fichero cubre no cuenta) y los agujeros de la union son los huecos: 'inicio_dia'/'fin_dia' si el borde > MAX_BORDE_S, 'hueco' si > MAX_HUECO_S,
'reinicio_corto' si > 1 s. Son GRANDES (-> PARTIAL) inicio_dia, fin_dia y hueco. Moneda esperada sin eventos (ausente en cobc) = PARTIAL 'sin eventos' (missing != 0).
excluir_ventanas_5m (global) / excluir_por_moneda: toda ventana 5m que intersecta [ini-300 s, fin] de cualquier hueco (de esa moneda). Solo informa: los consumidores deben aplicarlo."""
import sys, os, json, datetime as dt
d, out = sys.argv[1], sys.argv[2]; MAX_HUECO_S = int(os.environ['MAX_HUECO_S']); MAX_BORDE_S = 300; ESPERADAS = ('eth', 'sol', 'xrp')
t0 = int(dt.datetime.strptime(d, '%Y-%m-%d').replace(tzinfo=dt.timezone.utc).timestamp() * 1000); t1 = t0 + 86400000
def leer(p, sep='\t'):
    return [ln.rstrip('\n').split(sep) for ln in open(p) if ln.strip()] if os.path.exists(p) else []
F = [dict(f=int(f), tallo=st, filas=int(n or 0), tmin=int(a) if a else None, tmax=int(b) if b else None) for f, st, n, a, b in leer(f'{out}/cob_{d}.tsv')]
gaps = {}   # clave 'all' o moneda -> {fichero: [(ini, fin)]}
for f, c, a, b in leer(f'{out}/gaps_{d}.tsv'): gaps.setdefault(c.lower() if c != 'ALL' else 'all', {}).setdefault(int(f), []).append((int(a), int(b)))
def cubre(spans, gp):
    """spans: [(f, tmin, tmax)]; gp: {f: [(ini, fin)]} -> (estado, huecos[(ini, fin, tipo)], motivo)"""
    seg = []
    for f, a, b in spans:
        cur = a
        for g0, g1 in sorted(gp.get(f, [])): seg.append((cur, g0)); cur = g1
        seg.append((cur, b))
    seg.sort(); hh = []
    if not seg: return 'PARTIAL', [], 'sin eventos'
    if seg[0][0] - t0 > MAX_BORDE_S * 1000: hh.append((t0, seg[0][0], 'inicio_dia'))
    cu = seg[0][1]
    for a, b in seg[1:]:
        if a - cu > MAX_HUECO_S * 1000: hh.append((cu, a, 'hueco'))
        elif a - cu > 1000: hh.append((cu, a, 'reinicio_corto'))
        cu = max(cu, b)
    if t1 - cu > MAX_BORDE_S * 1000: hh.append((cu, t1, 'fin_dia'))
    return ('PARTIAL' if any(h[2] != 'reinicio_corto' for h in hh) else 'COMPLETE'), hh, ''
ven = lambda hh: sorted({w * 300000 for h in hh for w in range(int((h[0] - 300000) // 300000), int(h[1] // 300000) + 1)})
iso = lambda ms: dt.datetime.fromtimestamp(ms / 1000, dt.timezone.utc).strftime('%H:%M:%S.%f')[:-3]
fh = lambda hh: [dict(ini=h[0], fin=h[1], tipo=h[2], ini_utc=iso(h[0]), fin_utc=iso(h[1]), dur_s=round((h[1] - h[0]) / 1000, 1)) for h in hh]
vacios = [x['tallo'] for x in F if x['tmin'] is None]
est, hh, mot = cubre([(x['f'], x['tmin'], x['tmax']) for x in F if x['tmin'] is not None], gaps.get('all', {}))
res = dict(dia=d, estado=est, ficheros=F, ficheros_sin_eventos=vacios, huecos=fh(hh), motivo=mot, excluir_ventanas_5m=ven(hh),
           umbrales=dict(MAX_HUECO_S=MAX_HUECO_S, MAX_BORDE_S=MAX_BORDE_S), version='v3.1'); res['n_excluir'] = len(res['excluir_ventanas_5m'])
# EVIDENCIA para NO reabrir (5-Dic, ronda 12; chief): el criterio PARTIAL POR MONEDA es PERDIDA REAL, no silencio ni artefacto. Caso XRP 25-N: en l2v3 sale PARTIAL y el mercado
# xrp-updown-5m-1795608000 esta AUSENTE de libro5_ms (no hay filas del libro de ese 5m en los ficheros del dia). Un hueco que otro fichero cubre no cuenta (union de tramos en cubre()),
# asi que lo que queda como hueco no lo cubre NINGUN fichero. No se relaja este criterio: un dia-moneda PARTIAL se excluye de las tablas (missing != 0), nunca se rellena.
rows = leer(f'{out}/cobc_{d}.tsv')
if rows:
    monedas = sorted(set(ESPERADAS) | {r[1].lower() for r in rows} | {r[1].lower() for r in leer(f'{out}/tokcoin_{d}.txt', ' ') if len(r) > 1})   # esperadas = ETH/SOL/XRP + las del mapa token->moneda + las vistas
    epm, exc = {}, {}
    for c in monedas:
        e, h, m = cubre([(int(f), int(a), int(b)) for f, c_, n, a, b in rows if c_.lower() == c and a], gaps.get(c, {}))
        epm[c] = dict(estado=e, n_huecos_grandes=sum(x[2] != 'reinicio_corto' for x in h), huecos=fh(h)[:20], motivo=m); exc[c] = ven(h)
    res['estado_por_moneda'] = epm; res['excluir_por_moneda'] = exc
json.dump(res, open(f'{out}/cobertura_{d}.json.tmp', 'w'), indent=1); os.replace(f'{out}/cobertura_{d}.json.tmp', f'{out}/cobertura_{d}.json')
print(d, res['estado'], 'huecos:', [(h['tipo'], h['ini_utc'], h['dur_s']) for h in res['huecos']], res['motivo'], 'por_moneda:', {c: e['estado'] for c, e in res.get('estado_por_moneda', {}).items()})
