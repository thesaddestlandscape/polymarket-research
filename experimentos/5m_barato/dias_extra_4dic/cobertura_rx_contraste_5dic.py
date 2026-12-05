#!/usr/bin/env python3
"""cobertura_rx_contraste_5dic.py [COBDIR] [SALIDA.md]: contraste de la cobertura (reloj EXCHANGE) con huecos de RECEPCION (sa_ms2 q_t_rx) y con las
pausas de registro_libro5 por volumen (logs/observadores_fase0.log). Solo lectura. GREEN por dia = todo hueco rx>120 s y toda pausa caen en ventanas excluidas
(o el dia es PARTIAL en la cobertura, excepcion igual para rx y pausas); si no, lista ventanas 5m extra. Uso: ulimit -v 3000000; nice -n 19 ionice -c3 python3 -I ...
Nota: sa_ms2 solo trae ETH/SOL/XRP (manifest.coins) y filas q kept; un hueco rx de TODAS ellas = hueco global."""
import sys, json, re, datetime as dt, numpy as np
L2 = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/l2v3'
DIAS = ['2026-11-16', '2026-11-17', '2026-11-18', '2026-11-24', '2026-11-25']; W = 300000   # umbral de hueco: por dia, de cobertura_DIA.json['umbrales']['MAX_HUECO_S']
def ms(s): return int(dt.datetime.fromisoformat(s.replace('Z', '+00:00')).timestamp() * 1000)
def pausas(lineas):
    """Maquina de estados de pausas de registro_libro5: abre en la 1.a 'registro_libro5 EN PAUSA'/'DESACTIVADO' (otra EN PAUSA con una abierta no la pisa); cierra en 'registro_libro5 REANUDADO'/'reactivado'
    o en el arranque de observadores ('arrancando N observadores': el estado vive en memoria, un reinicio la termina). Instante = ultima marca [ISO] vista (el arranque no lleva marca propia). Abierta al final -> (ini, None)."""
    P = []; ini = ult = None
    for ln in lineas:
        m = re.match(r'\[(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+00:00)\]', ln)
        if m: ult = ms(m.group(1))
        if 'registro_libro5' in ln and ('EN PAUSA' in ln or 'DESACTIVADO' in ln):
            if ini is None: ini = ult
        elif ini is not None and (('registro_libro5' in ln and ('REANUDADO' in ln or 'reactivado' in ln)) or re.search(r'arrancando \d+ observadores', ln)): P.append((ini, ult)); ini = None
    return P + ([(ini, None)] if ini is not None else [])
def main():
    P = pausas(open('/root/polymarket-research/logs/observadores_fase0.log', errors='replace'))
    COB = sys.argv[1] if len(sys.argv) > 1 else L2; OUT = sys.argv[2] if len(sys.argv) > 2 else None
    def vent(a, b, t1): return set(range((a - W) // W * W, min(b, t1 - 1) // W * W + W, W))   # ventana = la de cobertura_dia_v3 (toda 5m que intersecta [ini-300 s, fin]); b cap a t1-1: un hueco que acaba en el borde del dia no cuenta la ventana del dia siguiente
    res = []
    for d in DIAS:
        t0 = ms(d + 'T00:00:00Z'); t1 = t0 + 86400000
        try: cj = json.load(open(f'{COB}/cobertura_{d}.json')); assert cj.get('version') == 'v3.1' and cj.get('dia') == d; G = cj['umbrales']['MAX_HUECO_S'] * 1000
        except Exception as e: res.append(dict(d=d, err=f'sin cobertura v3.1 valida en {COB}')); continue
        exc = set(cj.get('excluir_ventanas_5m', [])); est = cj.get('estado')
        z = np.load(f'/root/polymarket-research-datalogs/sa_ms2/ms2_{d}.npz'); t0m = int(z['t0'])
        rx = np.unique(z['q_t_rx'].astype(np.int64)) + t0m; del z
        rx = rx[(rx >= t0) & (rx < t1)]; rx = np.concatenate([[t0], rx, [t1]])
        k = np.nonzero(np.diff(rx) > G)[0]; hu = [(int(rx[i]), int(rx[i + 1])) for i in k]
        # solo huecos >120 s entre eventos (bordes de dia incluidos: dia sin datos al inicio/fin tambien cuenta)
        extra = sorted({w for a, b in hu for w in vent(a, b, t1)} - exc)
        pa = [(a, min(b or t1, t1)) for a, b in P if a < t1 and (b or t1) > t0]
        pex = sorted({w for a, b in pa for w in vent(max(a, t0), b, t1)} - exc)
        res.append(dict(d=d, estado=est, n_exc=len(exc), hu=hu, extra=extra, pa=pa, pex=pex))
    f = lambda m: dt.datetime.fromtimestamp(m / 1000, dt.timezone.utc).strftime('%H:%M:%S')
    L = [f'cobertura usada: {COB}', '', '| dia | estado cob | huecos rx>120 s | ventanas 5m extra (rx) | pausas libro5 | ventanas extra (pausa) | veredicto |', '|--|--|--|--|--|--|--|']
    for r in res:
        if 'err' in r: L.append(f"| {r['d']} | {r['err']} | | | | | BLOCKED |"); continue
        ok_rx = not r['extra'] or r['estado'] == 'PARTIAL'; ok_p = not r['pex'] or r['estado'] == 'PARTIAL'
        v = 'GREEN' if ok_rx and ok_p else ('AMBER' if ok_rx or ok_p else 'RED')
        L.append(f"| {r['d']} | {r['estado']} | {len(r['hu'])}: " + ', '.join(f'{f(a)}-{f(b)}' for a, b in r['hu'][:6]) + f" | {len(r['extra'])}" + (' (' + ','.join(f(w) for w in r['extra'][:8]) + ')' if r['extra'] else '') +
                 f" | {len(r['pa'])}: " + ', '.join(f"{f(a)}-{f(b)}" for a, b in r['pa'][:4]) + f" | {len(r['pex'])} | {v} |")
    s = '\n'.join(L); print(s)
    if OUT: open(OUT, 'w').write(s + '\n')
if __name__ == '__main__': main()
