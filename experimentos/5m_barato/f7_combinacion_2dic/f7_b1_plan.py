#!/usr/bin/env python3
"""f7_b1_plan.py (engineer 3-Dic) -- B1 (PREPARADO, NO LANZADO): genera la cola de la re-sim EXACTA pareada de 18-N y 24-N (captura L2 ~0,44; CONTRATO_DATOS_LIMITES_3dic.md L1) SOLO de: finalistas de C + su gemela INF + P0C8.
Entrada (solo lectura): TOTAL/C/finalistas_C.json, TOTAL/C/cola_C.txt (lineas de las celdas finalista/INF ya generadas por el sellado f7_bc), TOTAL/P0C8/cola_P0C8.txt. NO importa ni edita f7_bc/f7_orq_v2.
Genera TOTAL/B1/cola_B1.txt (misma sintaxis: CELDA DIA W ENV=VAL...) cambiando SOLO el dia: el ENV de cada celda se toma de sus lineas de C y se exige IDENTICO en todos sus dias (fail-loud). Verifica insumos de 18/24 (r1_dia, r5_l2, l2/d_) y estima horas.
Estima (NO medido): 1 dia-sim por celda y dia (3 monedas a la vez) = 1,5 min (mediana tanda1, f7_cobertura H6: 69-109 s) a 6 min (est-min del lanzador, con carga/cola); n_celdas x 2 dias.
Uso: python3 -I -B f7_b1_plan.py --w <.../tanda2/TOTAL> [--sin-p0-solo-ya-hecho]   -> escribe TOTAL/B1/{cola_B1.txt, PLAN_B1.json}; rc 0 listo / 3 entrada ausente / 2 inconsistencia."""
import argparse, json, os, sys, time
DIAS_B1 = ('2026-11-18', '2026-11-24')
H = '/mnt/HC_Volume_106538179/datalogs_auto/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/'
EST_MIN = (1.5, 6.0)


def lineas(path):
    out = []
    for n, l in enumerate(open(path), 1):
        s = ' '.join(l.split())
        if s and not s.startswith('#'):
            t = s.split()
            if len(t) >= 3:
                out.append((t[0], t[1], t[2], tuple(t[3:])))
    return out


def plantilla(lins, celdas):
    """{celda: (w, env)} exigiendo w y env identicos en todos los dias de esa celda."""
    r = {}
    for c, d, w, env in lins:
        if c not in celdas:
            continue
        if c in r and r[c] != (w, tuple(sorted(env))):
            raise ValueError(f'ENV/W distinto entre dias para {c}: {r[c]} vs {(w, env)}')
        r[c] = (w, tuple(sorted(env)))
    return r


def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument('--w', required=True); a = ap.parse_args(argv)
    W = a.w.rstrip('/'); pf = W + '/C/finalistas_C.json'
    for p in (pf, W + '/C/cola_C.txt', W + '/P0C8/cola_P0C8.txt'):
        if not os.path.exists(p):
            print(f'FALTA {p}: C no ha terminado (B1 se prepara tras C). Nada generado.', file=sys.stderr); return 3
    fin = (json.load(open(pf)).get('finalistas') or {})
    sup = sorted({v['celda'] for v in fin.values() if v})
    celdas = sup + [c + '_INF' for c in sup] + ['P0C8']
    lins = lineas(W + '/C/cola_C.txt') + lineas(W + '/P0C8/cola_P0C8.txt')
    try:
        tp = plantilla(lins, set(celdas))
    except ValueError as e:
        print('INCONSISTENCIA:', e, file=sys.stderr); return 2
    falta = [c for c in celdas if c not in tp]
    if falta:
        print(f'INCONSISTENCIA: celdas sin linea en las colas de C/P0C8: {falta}', file=sys.stderr); return 2
    ins = {d: {f: os.path.exists(H + f.format(d)) for f in ('r1_dia_{}.json', 'r5_l2_{}.pkl', 'l2/d_{}.csv.zst')} for d in DIAS_B1}
    faltan_insumos = {d: [k for k, v in x.items() if not v] for d, x in ins.items() if not all(x.values())}
    os.makedirs(W + '/B1', exist_ok=True)
    cola = [f'{c} {d} {tp[c][0]} ' + ' '.join(tp[c][1]) for d in DIAS_B1 for c in celdas]
    open(W + '/B1/cola_B1.txt.tmp', 'w').write('\n'.join(cola) + '\n'); os.replace(W + '/B1/cola_B1.txt.tmp', W + '/B1/cola_B1.txt')
    n = len(cola)
    plan = dict(job='F7_B1_PLAN', creado_utc=time.strftime('%FT%TZ', time.gmtime()), celdas=celdas, dias=list(DIAS_B1), dia_sims=n, estimacion_horas=dict(min=round(n * EST_MIN[0] / 60, 2), max=round(n * EST_MIN[1] / 60, 2), nota='ESTIMACION no medida (1 dia-sim por celda y dia = 3 monedas; cron_pesado + carga 9-10 en 2 cores pueden empujar al maximo)'),
                insumos=ins, insumos_faltantes=faltan_insumos, disco_gb_estimado='<= 0,3 (10 MB por dia-sim + unidades en memoria; no escribe cache)', fee='18-N 0,07 / 24-N 0,01 por fecha (bk_fee): SOLO diferencias pareadas, no EV absoluto',
                lanzar=f'bash {os.path.dirname(os.path.abspath(__file__))}/f7_b1_espera.sh   (espera FIN_BC + cola libre + fuera de 06:00-09:15Z; lanzar POR RUTA con PID guardado)',
                medir=f'python3 -I -B {os.path.dirname(os.path.abspath(__file__))}/f7_l123.py --w {W} --out {W}/B1/medida --partes b1')
    json.dump(plan, open(W + '/B1/PLAN_B1.json.tmp', 'w'), indent=1); os.replace(W + '/B1/PLAN_B1.json.tmp', W + '/B1/PLAN_B1.json')
    print(json.dumps(plan, indent=1))
    return 0 if not faltan_insumos else 2


if __name__ == '__main__':
    sys.exit(main())
