#!/usr/bin/env python3
"""cobertura_dia_v3.py DIA OUTDIR -- lee cob_DIA.tsv (por fichero: f, tallo, n filas, t min/max de eventos d/T en ms EXCHANGE) y escribe cobertura_DIA.json:
 estado COMPLETE si los ficheros cubren [00:00, 24:00) UTC con huecos <= MAX_HUECO_S entre ficheros consecutivos y extremos a <= MAX_BORDE_S; si no PARTIAL (con motivo). 'missing' != 0: no se rellena nada.
 excluir_ventanas_5m: toda ventana 5m que intersecta [inicio_hueco-300 s, fin_hueco] (incluye la 10:15-10:20 y la 10:20-10:25 en el hueco del reinicio de 10:20Z). Solo informa: los consumidores deben aplicarlo."""
import sys, json, datetime as dt
d, out = sys.argv[1], sys.argv[2]; MAX_HUECO_S = 120; MAX_BORDE_S = 300
t0 = int(dt.datetime.strptime(d, '%Y-%m-%d').replace(tzinfo=dt.timezone.utc).timestamp() * 1000); t1 = t0 + 86400000
F = []
for ln in open(f'{out}/cob_{d}.tsv'):
    f, st, n, a, b = ln.rstrip('\n').split('\t'); F.append(dict(f=int(f), tallo=st, filas=int(n or 0), tmin=int(a) if a else None, tmax=int(b) if b else None))
vacios = [x['tallo'] for x in F if x['tmin'] is None]
V = sorted([x for x in F if x['tmin'] is not None], key=lambda x: x['tmin']); huecos = []; motivo = []
if not V: motivo.append('sin eventos')
else:
    if (V[0]['tmin'] - t0) / 1000 > MAX_BORDE_S: huecos.append(dict(ini=t0, fin=V[0]['tmin'], tipo='inicio_dia'))
    cur = V[0]['tmax']
    for x in V[1:]:
        if x['tmin'] - cur > MAX_HUECO_S * 1000: huecos.append(dict(ini=cur, fin=x['tmin'], tipo='entre_ficheros'))
        elif x['tmin'] - cur > 1000: huecos.append(dict(ini=cur, fin=x['tmin'], tipo='reinicio_corto'))
        cur = max(cur, x['tmax'])
    if (t1 - cur) / 1000 > MAX_BORDE_S: huecos.append(dict(ini=cur, fin=t1, tipo='fin_dia'))
grandes = [h for h in huecos if h['tipo'] in ('inicio_dia', 'entre_ficheros', 'fin_dia')]
excl = set()
for h in huecos:
    for w in range(int((h['ini'] - 300000) // 300000), int(h['fin'] // 300000) + 1): excl.add(w * 300000)
iso = lambda ms: dt.datetime.fromtimestamp(ms / 1000, dt.timezone.utc).strftime('%H:%M:%S.%f')[:-3]
res = dict(dia=d, estado='COMPLETE' if V and not grandes else 'PARTIAL', ficheros=F, ficheros_sin_eventos=vacios, huecos=[dict(h, ini_utc=iso(h['ini']), fin_utc=iso(h['fin']), dur_s=round((h['fin'] - h['ini']) / 1000, 1)) for h in huecos],
           excluir_ventanas_5m=sorted(excl), n_excluir=len(excl), umbrales=dict(MAX_HUECO_S=MAX_HUECO_S, MAX_BORDE_S=MAX_BORDE_S))
json.dump(res, open(f'{out}/cobertura_{d}.json', 'w'), indent=1)
print(d, res['estado'], 'huecos:', [(h['tipo'], h['ini_utc'], h['dur_s']) for h in res['huecos']])
