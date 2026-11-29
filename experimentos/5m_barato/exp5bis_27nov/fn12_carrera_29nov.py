#!/usr/bin/env python3
"""fn12_carrera_29nov.py [--lv RUTA] [--B 1000] [--out DIR]   (29-Nov, ANEXO6 punto 3). Carrera simulada de los 12 FN dudosos con la distribucion EMPIRICA COMPLETA de L_cancel (Kaplan-Meier con censura) del canal MERCADO, por moneda, en
reloj rx, de las anclas de los runs ACEPTADOS de latencias_vigentes (P1b 28-Nov; 13-Nov B2/B3/B5 SOLO como control, no mezclado). Modelo ANEXO6 §3: t_end_rx = t_trig_rx + D_det + L_cancel_rx (D_det REAL de latencias_vigentes);
flip (el print habria rellenado nuestra orden) si casado_rx < t_end_rx  <=>  D + L > base + casado_X (X = lo/hi: cota baja/alta del casado en rx, clase de suelo), base = t_end - t_cancel_dec del replay.
P(flip) = E_D[ S_L(c0 - D) ] con S_L = supervivencia KM; si la censura deja cola sin resolver, P se acota: P_lo (cola cancelada ya) y P_hi (cola nunca cancelada). Bootstrap de anclas (B remuestreos, semilla fija) => p5/p95 de P_lo y P_hi.
Brazos deterministas: L=35 (ex central, +offset rx de la moneda) y L=59 (fallback paquete_l) con D=p50. Cierre de un caso: todas las P(flip) >= 0,9 ('flip') o <= 0,1 ('no_flip') en AMBAS clases (lo y hi) y bajo los 3 brazos (35, 59, rx-KM, con sus cotas y p5/p95);
si no, 'dudoso_residual' con su rango de P. Ancla de orden en el mismo reloj: los 12 son ORDENES VIRTUALES del motor (sin sello propio, sin log_index/seq de nuestra orden) => 'no_identificable' (nunca se asume); cierre solo por P.
Clase 'hi': 0 anclas de L en clase hi (todas lo): se usa la MISMA distribucion con la cota casado_hi; sensibilidad adicional con desplazamiento +21 ms (hi-lo del suelo rx-ex) de L y casado (declarado, no medido).
Salida: DIR/fn12_carrera_<sha8 LV>.json + .csv. Determinista (semilla 20261129). 0 red, 0 ordenes."""
import argparse, json, os, sys, hashlib
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, pandas as pd
import latencias_vigentes as LV
FN = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/fn12_formulaC.csv'
OUT = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/cierre_29nov/'
SEED = 20261129; SHIFT_HI = 21.0; ARMS_DET = (('L35_ex', None), ('L59', 59.0))


def km(obs):
    """obs [(t, evento)] -> (tiempos de evento ordenados, S tras cada evento, tiempo max observado). Eventos antes que censuras en el mismo t."""
    obs = sorted(obs, key=lambda z: (z[0], not z[1])); n = len(obs); S = 1.0; ts, ss = [], []; i = 0; riesgo = n
    while i < n:
        t = obs[i][0]; d = c = 0
        while i < n and obs[i][0] == t:
            d += 1 if obs[i][1] else 0; c += 0 if obs[i][1] else 1; i += 1
        if d:
            S *= 1.0 - d / riesgo; ts.append(t); ss.append(S)
        riesgo -= d + c
    return np.array(ts), np.array(ss), (max(o[0] for o in obs) if obs else 0.0)


def surv(kmr, t, cota):
    """P(L > t) con la cola: cota='lo' (cola ya cancelada: 0 tras el ultimo evento) / 'hi' (cola nunca cancelada: S_ultimo)."""
    ts, ss, _ = kmr; t = np.asarray(t, float)
    if not len(ts): return np.ones_like(t)
    j = np.searchsorted(ts, t, side='right') - 1                      # eventos con tiempo <= t
    s = np.where(j < 0, 1.0, ss[np.clip(j, 0, len(ss) - 1)])
    if cota == 'lo': s = np.where(t >= ts[-1], 0.0, s)
    return s


def cuantil_d(DD, u):
    """Funcion cuantil piecewise-lineal de D_det REAL (libro): u=0 -> 0 (cota inferior no medida), .5 p50, .9 p90, .99 p99, 1 max."""
    L = DD['libro']; xs = [0.0, 0.5, 0.9, 0.99, 1.0]; ys = [0.0, L['p50'], L['p90'], L['p99'], L['max']]
    return np.interp(u, xs, ys)


def obs_coin(LVd, coin, rx=True, clases=None):
    runs_ok = {r['run'] for r in LVd['runs'] if r.get('estado') == 'COMPLETE'}; obs = []; n_runs = set()
    for f in LVd['fuentes']:
        if f['tipo'] != 'ancla_p1b_28nov': continue
        if LV.sha256_fichero(f['fichero']) != f['sha256']:                  # la fuente de las anclas debe ser EXACTAMENTE la sellada en latencias_vigentes (fail-closed ante un JSON tocado o regenerado)
            raise SystemExit(f"BLOCKED: {f['fichero']} no coincide con el sha256 sellado en latencias_vigentes")
        A = json.load(open(f['fichero']))
        for r in A['runs']:
            if r['run'] not in runs_ok: continue
            for a in r['anclas']:
                if a['coin'] != coin or a['tipo'] != 'cancel': continue
                n_runs.add(r['run'])
                if clases is not None and a['estado'] == 'ancla': clases[a.get('clase')] = clases.get(a.get('clase'), 0) + 1
                obs.append(((a['lat_rx_ms'] if rx else a['lat_ex_ms']), True) if a['estado'] == 'ancla' else (LV.censura_de(a, 'rx' if rx else 'ex'), False))
    return obs, sorted(n_runs)


def prob_flip(kmr, D, c0, cota, shift=0.0):
    return float(surv(kmr, c0 - D - shift, cota).mean())


def run(lv_path=None, B=1000, out=OUT):
    LVd = LV.carga(lv_path) if lv_path else LV.carga(); T = pd.read_csv(FN); rng = np.random.default_rng(SEED)
    if LVd.get('sello_motor') != 'passT_v4': raise SystemExit(f"BLOCKED: sello de motor {LVd.get('sello_motor')} != passT_v4")
    DD = LVd['D_det_a_DELETE']
    if DD.get('p50') is None or 'libro' not in DD: raise SystemExit('BLOCKED: latencias_vigentes sin D_det real')
    D = cuantil_d(DD, rng.random(4000)); Dp50 = float(DD['p50'])
    res = []; kms = {}; boot = {}; clases_L = {}
    for coin in ('ETH', 'SOL', 'XRP'):
        cl = {}; obs, runs = obs_coin(LVd, coin, clases=cl); clases_L[coin] = cl
        if len(obs) < 10: kms[coin] = None; continue
        kms[coin] = dict(km=km(obs), n=len(obs), n_cens=sum(1 for o in obs if not o[1]), runs=runs)
        idx = np.arange(len(obs)); boot[coin] = [km([obs[i] for i in rng.choice(idx, len(idx))]) for _ in range(B)]
    off = {c: ((LVd['L_cancel_central'][c]['rx_ms'] - LVd['L_cancel_central'][c]['ex_ms']) if LVd['L_cancel_central'][c]['rx_ms'] is not None else None) for c in ('ETH', 'SOL', 'XRP')}
    for _, f in T.iterrows():
        coin = f.coin; base = float(f.lc_base); lo, hi = float(f.casado_lo_menos_tend), float(f.casado_hi_menos_tend)
        r = dict(dia=f.dia, coin=coin, mid=int(f.mid), lado=f.lado, causa=f.causa, duro=bool(f.duro), lc_base=base, casado_lo=lo, casado_hi=hi, ancla_orden_mismo_reloj='no_identificable (orden virtual del motor: sin sello propio)')
        if str(f.causa).startswith('offset_arr') or kms.get(coin) is None or off.get(coin) is None:       # sin distribucion o sin offset rx-ex medido => NO se inventa (antes: TypeError con off None)
            r.update(veredicto='ambigua_irreducible' if str(f.causa).startswith('offset_arr') else 'sin_distribucion', P={}); res.append(r); continue
        P = {}
        for cls, cas in (('lo', lo), ('hi', hi)):
            c0 = base + cas
            for arm, L in ARMS_DET:
                Lrx = (35.0 + off[coin]) if arm == 'L35_ex' else L
                P[f'{cls}|{arm}'] = dict(p_lo=float(Dp50 + Lrx > c0), p_hi=float(Dp50 + Lrx > c0))
            kmr = kms[coin]['km']; plo = prob_flip(kmr, D, c0, 'lo'); phi = prob_flip(kmr, D, c0, 'hi')
            bl = np.array([prob_flip(k, D[::8], c0, 'lo') for k in boot[coin]]); bh = np.array([prob_flip(k, D[::8], c0, 'hi') for k in boot[coin]])
            P[f'{cls}|rx_KM'] = dict(p_lo=plo, p_hi=phi, p_lo_boot_p5=float(np.percentile(bl, 5)), p_hi_boot_p95=float(np.percentile(bh, 95)))
            P[f'{cls}|rx_KM_hi+{int(SHIFT_HI)}'] = dict(p_lo=prob_flip(kmr, D, c0, 'lo', SHIFT_HI), p_hi=prob_flip(kmr, D, c0, 'hi', SHIFT_HI))
        # cierre: minimo de las cotas bajas y maximo de las altas (p5/p95 de bootstrap incluidos) sobre TODAS las clases/brazos
        low = min(min(v['p_lo'], v.get('p_lo_boot_p5', v['p_lo'])) for v in P.values()); high = max(max(v['p_hi'], v.get('p_hi_boot_p95', v['p_hi'])) for v in P.values())
        cen_lo = min(v['p_lo'] for k, v in P.items() if 'KM_hi+' not in k); cen_hi = max(v['p_hi'] for k, v in P.items() if 'KM_hi+' not in k)
        r['P'] = P; r['P_min_todas'] = low; r['P_max_todas'] = high; r['P_rango_central_sin_sensibilidad'] = [cen_lo, cen_hi]
        r['veredicto'] = 'flip' if low >= 0.9 else ('no_flip' if high <= 0.1 else 'dudoso_residual')
        r['veredicto_central_sin_sensibilidad'] = 'flip' if cen_lo >= 0.9 else ('no_flip' if cen_hi <= 0.1 else 'dudoso_residual')
        det = {(cls, arm): P[f'{cls}|{arm}']['p_lo'] for cls in ('lo', 'hi') for arm, _ in ARMS_DET}
        r['flip_entre_brazos_deterministas'] = len(set(det.values())) > 1
        res.append(r)
    R = pd.DataFrame(res)
    cnt = R.veredicto.value_counts().to_dict()
    summ = dict(job='fn12_carrera_29nov', latencias_vigentes_sha256=LVd['sha256_contenido'], latencias_vigentes_version=LVd['version'], D_det=dict(estado=DD['estado'], p50=DD['p50'], p90=DD['p90'], libro=DD['libro']), B=B, semilla=SEED,
                clases_de_las_anclas_L=clases_L, aviso_mezcla_clases=[c for c, v in clases_L.items() if v.get('hi')],
                fuentes_L={c: (dict(n=kms[c]['n'], censuradas=kms[c]['n_cens'], runs=kms[c]['runs']) if kms.get(c) else None) for c in ('ETH', 'SOL', 'XRP')}, offset_rx_menos_ex=off,
                denominador=int(len(R)), veredictos=cnt, central_sin_sensibilidad=R.get('veredicto_central_sin_sensibilidad', pd.Series(dtype=str)).value_counts().to_dict(),
                flips_entre_brazos_deterministas=int(R['flip_entre_brazos_deterministas'].fillna(False).sum()), ancla_orden='0/12 con ancla en el mismo reloj (ordenes virtuales)',
                control_13nov_canal_usuario=[dict(run=i.get('run'), cancel_ex_menos_envio=i.get('cancel_ex_menos_envio')) for i in LVd['referencia_13nov_paquete_l']['informes']],
                nota='clase hi sin anclas de L: misma distribucion con cota casado_hi; sensibilidad +21 ms declarada. PASS del contrato = 12/12 con veredicto (flip/no_flip) o residual probado + 0 flips entre brazos centrales.')
    os.makedirs(out, exist_ok=True); tag = LVd['sha256_contenido'][:8]
    R.to_json(out + f'fn12_carrera_{tag}.cases.json', orient='records', indent=1); json.dump(summ, open(out + f'fn12_carrera_{tag}.json', 'w'), indent=1, sort_keys=True, default=float)
    return R, summ


if __name__ == '__main__':
    ap = argparse.ArgumentParser(allow_abbrev=False); ap.add_argument('--lv'); ap.add_argument('--B', type=int, default=1000); ap.add_argument('--out', default=OUT); ns = ap.parse_args()
    R, S = run(ns.lv, ns.B, ns.out)
    pd.set_option('display.width', 250)
    print(R[['dia', 'coin', 'causa', 'duro', 'lc_base', 'casado_lo', 'casado_hi', 'P_min_todas', 'P_max_todas', 'veredicto', 'veredicto_central_sin_sensibilidad']].round(3).to_string())
    print(json.dumps({k: S[k] for k in ('veredictos', 'central_sin_sensibilidad', 'flips_entre_brazos_deterministas')}))
