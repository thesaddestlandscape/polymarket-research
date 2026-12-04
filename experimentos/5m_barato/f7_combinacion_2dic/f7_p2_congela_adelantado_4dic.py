#!/usr/bin/env python3
"""f7_p2_congela_adelantado_4dic.py (engineer F7 4-Dic, OK Javi «dale caña», criterio AS ABSOLUTA) -- congela C_AMPLIO_P2_PARES.json SIN esperar a S1/INF.
NO esta sellado y NO toca codigo sellado: importa f7_camplio_p2 (sello verificado) y usa su `elige` (enmienda AS absoluta) y su `mitades` con los agregados DISENO YA existentes (tanda2/TOTAL/B/agg: 3 dias ETH/SOL, XRP 2 dias; falta XRP 16-N).
Formato de salida == pares() de f7_camplio_p2 (+ campos informativos): lo consume `lineas()` del lanzador sellado sin cambios. Solo simulacion. Idempotente: si ya existen pares congelados, NO hace nada.
Cuotas por moneda (criterio declarado): ETH 7 (todos los pares con as_abs>=0 y misma banda; la fusion de mitades DISENO-identicas puede dejar 6 => se anade el 7.o sin fusionar), SOL 10 (top por pnl_dia con as_abs>=0),
XRP: NINGUN par cumple (0 mitades resto con pnl>0 y as_abs<0 en todas): 3 candidatos EXPLORATORIOS (2 de maxima as_abs del par + 1 de maxima pnl_dia, misma banda) solo para MEDIR la AS exacta de cartera; NO cumplen el criterio y no pueden ser la aditiva final salvo que la sim les de as>=0."""
import glob
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import f7_camplio as CA  # noqa: E402
import f7_camplio_p2 as P2  # noqa: E402

CUOTA = dict(eth=7, sol=10)
N_XRP_EXPLORA = 3


def main(dry=False):
    P2.verifica()
    if os.path.exists(P2.PARES):
        P2.carga_pares(); print('P2_PARES ya congelados: nada que hacer'); return
    agg = CA.Z + '/tanda2/TOTAL/B/agg'
    M = P2.mitades(agg)                     # mismo dir como 'cribado' y 'exacto' (el segundo pisa al primero con datos identicos)
    cola = CA.lee_cola()
    out = {}
    for c in P2.MON:
        H = M[c]
        if c in CUOTA:
            sel, no = P2.elige(H, cola['pares_franja'][c]['forzados'], n_pnl=CUOTA[c])
            if c == 'eth' and len(sel) < CUOTA[c]:           # completar con pares NO fusionados (mismo pnl/AS DISENO) hasta la cuota declarada
                vistos = {(tuple(p['us']), tuple(p['resto'])) for p in sel}
                todos = sorted((P2.par(H, a, b) for a in H['us'] for b in H['resto'] if a != b and a[2] == b[2] and H['us'][a]['pnl'] > 0 and H['resto'][b]['pnl'] > 0
                                and P2.par(H, a, b)['as_abs'] is not None and P2.par(H, a, b)['as_abs'] >= 0), key=lambda p: (-p['pnl_dia'], str(p['us']), str(p['resto'])))
                for p in todos:
                    if len(sel) >= CUOTA[c]:
                        break
                    if (tuple(p['us']), tuple(p['resto'])) not in vistos:
                        p = dict(p); p['motivo'] = 'top_pnl_asabs_sin_fusion'; p['estado'] = 'SIMULABLE'; sel.append(p); vistos.add((tuple(p['us']), tuple(p['resto'])))
        else:                                                       # XRP: exploratorio declarado
            sel, no = P2.elige(H, cola['pares_franja'][c]['forzados'], n_pnl=0)
            cand = [P2.par(H, a, b) for a in H['us'] for b in H['resto'] if a != b and a[2] == b[2] and P2.par(H, a, b)['as_abs'] is not None]
            firmas, uni = set(), []
            for p in sorted(cand, key=lambda p: (-p['as_abs'], -p['pnl_dia'], str(p['us']), str(p['resto']))):
                f = (round(H['us'][tuple(p['us'])]['pnl'], 3), round(H['resto'][tuple(p['resto'])]['pnl'], 3), round(p['as_abs'], 5))
                if f not in firmas:
                    firmas.add(f); uni.append(p)
            esc = uni[:2]
            mx = max(uni, key=lambda p: (p['pnl_dia'], p['as_abs']))
            if all((tuple(mx['us']), tuple(mx['resto'])) != (tuple(e['us']), tuple(e['resto'])) for e in esc):
                esc.append(mx)
            for k, p in enumerate(esc[:N_XRP_EXPLORA]):
                p = dict(p); p['motivo'] = 'explora_xrp_max_as_abs' if k < 2 else 'explora_xrp_max_pnl'; p['estado'] = 'SIMULABLE'; sel.append(p)
            no.append(dict(motivo='XRP: 0 pares cumplen as_abs>=0 y pnl>0 en ambas mitades (DISENO 2 dias); candidatos EXPLORATORIOS solo para medir AS exacta; el criterio absoluto los excluye de la aditiva final si as<0'))
        out[c] = dict(pares=sel, no_simulables=no)
    fin = json.load(open(CA.Z + '/tanda2/TOTAL/C/finalistas_C.json'))['finalistas']
    d = dict(tipo='C_AMPLIO_P2_PARES', congelado=CA.utc(), X0={c: list(P2.partes(fin[c]['celda'])) for c in P2.MON}, por_moneda=out,
             criterio='ENMIENDA AS ABSOLUTA 4-Dic (OK Javi): aditiva final por moneda exige as_mkb1_st>=0 y EV maximo; dAS vs P0 solo ordena/elige piezas; congelado ADELANTADO (sin esperar S1/INF) con los agregados DISENO de TOTAL/B/agg (no S1 exactas); dup1 FUERA',
             cuotas=dict(CUOTA, xrp_explora=N_XRP_EXPLORA),
             agg_p0={os.path.basename(p): CA.sha(p) for p in sorted(glob.glob(agg + '/*.json'))})
    n = {c: len([p for p in out[c]['pares'] if p['estado'] == 'SIMULABLE']) for c in P2.MON}
    print('pares simulables:', n, '-> ranuras', max(n.values()), 'x', len(CA.DIAS), 'dias =', max(n.values()) * len(CA.DIAS), 'dia-sims')
    for c in P2.MON:
        for i, p in enumerate(out[c]['pares']):
            print(f"  {c} #{i} {p['motivo']:<26} pnl_dia {p['pnl_dia']:+7.2f} as_abs {p['as_abs'] if p['as_abs'] is None else round(p['as_abs'], 4)} US={p['us'][0]} | RESTO={p['resto'][0]} banda={p['us'][2]}")
    if dry:
        return
    CA.atomico(P2.PARES, json.dumps(d, indent=1))
    CA.atomico(P2.PARES + '.sha256', CA.sha(P2.PARES) + '  ' + os.path.basename(P2.PARES) + '\n')
    print('congelado', P2.PARES)


if __name__ == '__main__':
    main(dry='--dry' in sys.argv)
