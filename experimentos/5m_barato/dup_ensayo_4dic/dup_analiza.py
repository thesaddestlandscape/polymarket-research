#!/usr/bin/env python3
"""dup_analiza.py -- analisis PURO (sin red, sin clave) del ensayo DUP: une el ledger del run con los eventos del canal de usuario (cancel_evid_*) y construye los PARES (up_a, up_b) por moneda, el brazo DOBLE y el CONTROL.
Metricas MECANICAS de la ficha (FICHA_ENSAYO_DUP_PAREADO_4dic.md sec.0/1/5); NO es un veredicto (lo dan el validador estadistico y el red team).
Relojes: `up_ex_ms` = ts_ex(CANCELLATION del canal de usuario) - t_send local del DELETE de ESA pierna (reloj local time_ns alineado a chrony); es la ancla de la ficha (como `cancel_ex_menos_envio` de B5) y hereda la trampa del sello de lote
(puede salir negativo: se marca `ex_negativa` y se excluye de las estadisticas ex, nunca se corrige). `up_rx_ms` = t_recv(CANCELLATION) - t_send: incluye el retorno del WS (~19 ms) pero ordena por RECEPCION (validacion).
CLASE DE SUELO (lo/hi): NO se inventa aqui; se expone `t_cancel_rx_ms` + moneda para el join con `suelo_causal.clase_de_ventanas` (sellado) sobre libro5_ms; hasta entonces todo es `suelo=indet`."""
import collections, glob, json, os, sys, time

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import dup_core as D
C = D.C

UMBRAL_COLA_MS = 100.0


def _l(x): return str(x or '').lower()


def indice_evid(evid):
    """{oid_minusculas: dict(cancel_ex_ms, cancel_rx_ms, place_ex_ms, place_rx_ms)} de NUESTRAS ordenes (user_order mine). Si un oid trae varias CANCELLATION se conserva la PRIMERA por recepcion."""
    out = collections.defaultdict(dict)
    for e in evid or []:
        if e.get('k') != 'user_order' or not e.get('mine') or not e.get('oid'):
            continue
        d = out[_l(e['oid'])]; tipo = e.get('tipo')
        if tipo == 'CANCELLATION':
            if 'cancel_rx_ms' not in d or (e.get('t_recv_ms') or 1e30) < d['cancel_rx_ms']:
                d['cancel_ex_ms'], d['cancel_rx_ms'] = e.get('ts_ex_ms'), e.get('t_recv_ms')
        elif tipo == 'PLACEMENT':
            d.setdefault('place_ex_ms', e.get('ts_ex_ms')); d.setdefault('place_rx_ms', e.get('t_recv_ms'))
    return out


def _ups(t_send_ns, ev):
    """(up_ex_ms, up_rx_ms, flags) de una pierna: None donde falte el ancla."""
    if t_send_ns is None or not ev:
        return None, None, ['sin_ancla']
    ts = t_send_ns / 1e6; flags = []
    ex = (ev['cancel_ex_ms'] - ts) if ev.get('cancel_ex_ms') is not None else None
    rx = (ev['cancel_rx_ms'] - ts) if ev.get('cancel_rx_ms') is not None else None
    if ex is None and rx is None:
        flags.append('sin_cancelacion_ws')
    if ex is not None and ex < 0:
        flags.append('ex_negativa'); ex = None
    return ex, rx, flags


def construir(filas, evid, skew_max_ms=5.0):
    """-> dict(par=[...], doble=[...], ctrl=[...], descartes=Counter). Un registro por slot con las dos/una pierna(s). Solo slots `slot_cerrado` con ok=True entran; el resto va a `descartes` con su motivo (nada se descarta en silencio)."""
    ev = indice_evid(evid); intent = {}; dele = collections.defaultdict(list); cerr = {}; desc = collections.Counter()
    for r in filas:
        k = r.get('k')
        if k == 'intencion':
            intent[r['clave']] = r
        elif k == 'delete' and r.get('modo') in ('par', 'doble', 'doble_b', 'ctrl_a', 'ctrl_b', 'ctrl_v6'):
            dele[r['clave']].append(r)
        elif k == 'slot_cerrado':
            cerr[r['clave']] = r
    out = dict(par=[], doble=[], ctrl=[]); por_slot = collections.defaultdict(list)
    for clave, r in intent.items():
        por_slot[r['slot']].append(r)
    for sid, ords in sorted(por_slot.items()):
        c = cerr.get(sid)
        if not c or not c.get('ok'):
            desc[(c or {}).get('motivo') or 'slot_sin_cierre'] += 1; continue
        ords.sort(key=lambda r: r['orden']); arm = ords[0]['arm']; coin = ords[0]['coin']; ses = int(sid.split('/')[-1][1:].split('-')[0])
        legs = []
        for o in ords:
            for d in dele.get(o['clave'], []):
                e = ev.get(_l(d.get('oid') or o['oid_local']), {})
                ex, rx, fl = _ups(d.get('t_send_ns'), e)
                legs.append(dict(clave=o['clave'], oid=o['oid_local'], leg=d.get('leg'), modo=d.get('modo'), clase=d.get('clase'), t_send_ns=d.get('t_send_ns'), rtt_ms=d.get('rtt_ms'), up_ex_ms=ex, up_rx_ms=rx, flags=fl,
                                 t_cancel_rx_ms=e.get('cancel_rx_ms'), place_ex_ms=e.get('place_ex_ms'), place_rx_ms=e.get('place_rx_ms'), skew_ms=d.get('skew_ms')))
        base = dict(slot=sid, sesion=ses, coin=coin, arm=arm, suelo='indet')
        if arm == 'PAR':
            a = next((x for x in legs if x['leg'] == 'A'), None); b = next((x for x in legs if x['leg'] == 'B'), None)
            if not a or not b:
                desc['par_sin_pierna'] += 1; continue
            sk = a.get('skew_ms')
            if sk is None or sk > skew_max_ms:
                desc['par_skew'] += 1; continue
            if a['clase'] != 'limpia' or b['clase'] != 'limpia':
                desc['par_delete_no_limpio'] += 1; continue
            out['par'].append(dict(base, a=a, b=b, skew_ms=sk, ex_ok=a['up_ex_ms'] is not None and b['up_ex_ms'] is not None, rx_ok=a['up_rx_ms'] is not None and b['up_rx_ms'] is not None))
        elif arm == 'DOBLE':
            if len(legs) != 2:
                desc['doble_incompleto'] += 1; continue
            ts_ = [x['t_send_ns'] for x in legs if x['t_send_ns'] is not None]
            if not ts_:
                desc['doble_sin_t_send'] += 1; continue                      # ninguna pierna llego a enviarse: se cuenta, no revienta
            t0 = min(ts_); e = ev.get(_l(legs[0]['oid']), {})
            ex = (e['cancel_ex_ms'] - t0 / 1e6) if e.get('cancel_ex_ms') is not None else None; rx = (e['cancel_rx_ms'] - t0 / 1e6) if e.get('cancel_rx_ms') is not None else None
            fl = []
            if ex is not None and ex < 0:
                fl.append('ex_negativa'); ex = None
            gan = [x['leg'] for x in legs if x['clase'] == 'limpia']
            out['doble'].append(dict(base, legs=legs, up_ex_ms=ex, up_rx_ms=rx, flags=fl, ganadora=gan[0] if len(gan) == 1 else ('ambas' if gan else 'ninguna'), clases=sorted(x['clase'] for x in legs)))
        else:
            if len(legs) != 1:
                desc['ctrl_incompleto'] += 1; continue
            x = legs[0]; out['ctrl'].append(dict(base, familia='v6' if x['leg'] == 'V6' else 'v4', **{k: x[k] for k in ('leg', 'clase', 'up_ex_ms', 'up_rx_ms', 'rtt_ms', 't_cancel_rx_ms', 'flags')}))
    out['descartes'] = dict(desc)
    return out


def _stats_par(ps, key):
    """Metricas del brazo PAR sobre la base `key` ('up_ex_ms'|'up_rx_ms'): correlacion, G, percentiles, cola. `ps` = pares con ambas piernas en esa base."""
    v = [(p['a'][key], p['b'][key], p['sesion']) for p in ps if p['a'].get(key) is not None and p['b'].get(key) is not None]
    if not v:
        return dict(n=0)
    A_, B_ = [x[0] for x in v], [x[1] for x in v]; M = [min(x[0], x[1]) for x in v]
    ga = [x[0] - min(x[0], x[1]) for x in v]; gb = [x[1] - min(x[0], x[1]) for x in v]; gs = [(a + b) / 2 for a, b in zip(ga, gb)]
    grupos = collections.defaultdict(list)
    for x, g in zip(v, gs):
        grupos[x[2]].append(g)
    colaA, colaB, colaM = sum(a > UMBRAL_COLA_MS for a in A_), sum(b > UMBRAL_COLA_MS for b in B_), sum(m > UMBRAL_COLA_MS for m in M)
    return dict(n=len(v), spearman=D.spearman(A_, B_), up_a=D.resumen(A_), up_b=D.resumen(B_), min_ab=D.resumen(M), G_a=D.resumen(ga), G_b=D.resumen(gb), G_simetrica=D.resumen(gs),
                G_ic90_por_sesion=D.ic90_por_grupos(grupos), cola_100ms=dict(a=D.wilson(colaA, len(v)), b=D.wilson(colaB, len(v)), min=D.wilson(colaM, len(v))), p99='no identificable con este n (ficha 2.3): se reporta max',
                reduccion_p90_min_vs_a=(1 - D.percentil(M, 90) / D.percentil(A_, 90)) if D.percentil(A_, 90) else None)


def resumen_run(pares, cfg=None):
    """Resumen por moneda y pooled + DOBLE (KS vs min del PAR) + CONTROL (v4 vs v6; penalizacion de duplicar) + criterios mecanicos de la ficha (sec.5, None si no evaluable)."""
    res = dict(descartes=pares.get('descartes', {}), por_moneda={}, nota='mecanico; sin clase de suelo (indet): ver docstring')
    coins = sorted({p['coin'] for p in pares['par']} | {p['coin'] for p in pares['doble']} | {p['coin'] for p in pares['ctrl']})
    for coin in coins + ['POOLED']:
        sel = (lambda L: [x for x in L if coin == 'POOLED' or x['coin'] == coin])
        par, dob, ctl = sel(pares['par']), sel(pares['doble']), sel(pares['ctrl'])
        r = dict(n_par=len(par), n_doble=len(dob), n_ctrl=len(ctl), par_ex=_stats_par(par, 'up_ex_ms'), par_rx=_stats_par(par, 'up_rx_ms'))
        for base in ('ex', 'rx'):
            k = f'up_{base}_ms'
            m = [min(p['a'][k], p['b'][k]) for p in par if p['a'].get(k) is not None and p['b'].get(k) is not None]
            d = [x[k] for x in dob if x.get(k) is not None]
            ks = D.ks_2samp(d, m)
            r[f'doble_{base}'] = dict(n=len(d), up_efectivo=D.resumen(d), ks_vs_min_par=dict(D=ks[0], p=ks[1]), mediana_dif_ms=(D.percentil(d, 50) - D.percentil(m, 50)) if d and m else None,
                                       clases={'|'.join(k_): n for k_, n in collections.Counter(tuple(x['clases']) for x in dob).items()},
                                       ganadora=dict(collections.Counter(x['ganadora'] for x in dob)))
            c4 = [x[k] for x in ctl if x['familia'] == 'v4' and x.get(k) is not None]; c6 = [x[k] for x in ctl if x['familia'] == 'v6' and x.get(k) is not None]
            legs = [p[s][k] for p in par for s in ('a', 'b') if p[s].get(k) is not None]
            r[f'ctrl_{base}'] = dict(v4=D.resumen(c4), v6=D.resumen(c6), delta_p50_v4_menos_v6=(D.percentil(c4, 50) - D.percentil(c6, 50)) if c4 and c6 else None, n_v4=len(c4), n_v6=len(c6),
                                     penalizacion_par_vs_ctrl_v4_mediana=(D.percentil(legs, 50) - D.percentil(c4, 50)) if legs and c4 else None, exploratorio=(len(c4) < 30 or len(c6) < 30))
        r['rtt_respuesta_ms'] = dict(par=D.resumen([p[s]['rtt_ms'] for p in par for s in ('a', 'b')]), ctrl=D.resumen([x['rtt_ms'] for x in ctl]))
        res['por_moneda'][coin] = r
    res['criterios_mecanicos_ficha'] = criterios(res)
    return res


def criterios(res):
    """Criterio de exito (ficha sec.5) evaluado MECANICAMENTE por moneda con lo que haya; None = no evaluable. NO sustituye al validador."""
    out = {}
    for coin, r in res['por_moneda'].items():
        if coin == 'POOLED':
            continue
        e = r['par_ex']; n = e.get('n', 0); ic = (e.get('G_ic90_por_sesion') or {}).get('ic90'); g = (e.get('G_simetrica') or {}).get('media')
        p90_red = e.get('reduccion_p90_min_vs_a'); dob = r['doble_ex']; ks_p = (dob['ks_vs_min_par'] or {}).get('p'); md = dob.get('mediana_dif_ms'); pen = r['ctrl_ex'].get('penalizacion_par_vs_ctrl_v4_mediana')
        out[coin] = dict(pares_validos_ex=n, c2_pares_ge_60=(n >= 60), c3_G_ge_3ms=(g >= 3.0 if g is not None else None), c3_ic90_sesiones_mayor_0=(ic[0] > 0 if ic else None), c3_p90_red_ge_20pct=(p90_red >= 0.20 if p90_red is not None else None),
                         c4_doble_ks_p_gt_005=(ks_p > 0.05 if ks_p is not None else None), c4_doble_mediana_dif_le_3ms=(abs(md) <= 3.0 if md is not None else None), c4_penalizacion_le_3ms=(pen <= 3.0 if pen is not None else None),
                         nota='c1 (0x429/0 fallos de firma/0 vivas/coste<=0,20$) y c5 (tasa) salen del informe_final/ledger; MECANICO, no veredicto')
    return out


# ------------------------------------------------------------------------------------------------ lectura de otros runs (A2 global, A8)
REGISTRO = 'registro_runs.jsonl'


def registrar_run(base_out, run_dir, sesion):
    """Registro GLOBAL de runs (append + fsync, idempotente por directorio): lo lee `acumulado_global` ademas del glob `ses*`, asi un run no puede escapar al tope global A2."""
    ruta = os.path.join(base_out, REGISTRO); real = os.path.realpath(run_dir)
    D.exigir(os.path.exists(os.path.join(real, 'ledger.jsonl')), f'registrar_run: {real} no tiene ledger.jsonl (se registra DESPUES de crear la Corrida)')
    for r in _leer_registro(base_out):
        if r.get('dir') == real:
            return False
    os.makedirs(base_out, exist_ok=True)
    fd = os.open(ruta, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600)
    try:
        os.write(fd, (json.dumps(dict(dir=real, sesion=sesion, t_utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))) + '\n').encode()); os.fsync(fd)
    finally:
        os.close(fd)
    return True


def _leer_registro(base_out):
    out = []
    try:
        for ln in open(os.path.join(base_out, REGISTRO)):
            try:
                r = json.loads(ln)
            except ValueError:
                continue
            if isinstance(r, dict) and r.get('dir'):
                out.append(r)
    except OSError:
        pass
    return out


def _dirs_sesion(base_out, excluir_dir=None):
    """Directorios de runs REALES (b): glob `ses*` de BASE_OUT UNIDO al registro global. FAIL-CLOSED: un run registrado cuyo ledger ya no existe => Invariante (no se sabe cuanto gasto/rellenos tuvo)."""
    ex = os.path.realpath(excluir_dir) if excluir_dir else None
    dirs = {os.path.realpath(d) for d in glob.glob(os.path.join(base_out, 'ses*')) if os.path.isdir(d)}
    reg = {r['dir'] for r in _leer_registro(base_out)}
    for d in sorted(reg):
        D.exigir(os.path.exists(os.path.join(d, 'ledger.jsonl')) or d == ex, f'run registrado sin ledger: {d}: no se puede garantizar el tope global A2')
    return [d for d in sorted(dirs | reg) if d != ex and os.path.exists(os.path.join(d, 'ledger.jsonl'))]


def _cargar(dirs):
    """(filas, evid) de varios runs con las claves de slot/orden NAMESPACEADAS por run (`<run>/<clave>`): 's1-000' de dos runs distintos no se pisa. El oid (unico) no cambia."""
    filas, evid = [], []
    for d in dirs:
        run = os.path.basename(os.path.realpath(d))
        for r in C.leer_ledger_solo_lectura(os.path.join(d, 'ledger.jsonl')):
            r = dict(r)
            for k in ('clave', 'slot'):
                if isinstance(r.get(k), str):
                    r[k] = f'{run}/{r[k]}'
            filas.append(r)
        evid += C.leer_evid(os.path.join(d, 'cancel_evid', 'cancel_evid_*.jsonl*'))[0]
    return filas, evid


def acumulado_global(base_out, excluir_dir=None):
    """Rellenos y gasto de las DEMAS sesiones (A2: 3 rellenos / 0,20 $ en total del ensayo), leidos del ledger (la verdad), no de un fichero mutable. Fuente: glob ses* + registro global (fail-closed)."""
    fills, gasto = 0, 0.0
    for d in _dirs_sesion(base_out, excluir_dir):
        vistos = {}
        for r in C.leer_ledger_solo_lectura(os.path.join(d, 'ledger.jsonl')):
            if r.get('k') == 'fill':
                vistos[r.get('clave')] = max(vistos.get(r.get('clave'), 0.0), float(r.get('coste') or 0.0))        # coste ACUMULADO por orden: un 2.o cierre con mas matched sube la cifra, no duplica
        fills += len(vistos); gasto += sum(vistos.values())
    return dict(fills=fills, gasto=round(gasto, 6))


def monedas_a3(base_out, dir_actual=None):
    """Monedas con A3 (error de firma V1/V2) en CUALQUIER run (incluido el actual al reanudar): la ficha dice abortar ESA moneda y no reintentar con otra firma => no se vuelven a medir."""
    dirs = _dirs_sesion(base_out)
    if dir_actual and os.path.realpath(dir_actual) not in dirs and os.path.exists(os.path.join(dir_actual, 'ledger.jsonl')):
        dirs.append(os.path.realpath(dir_actual))
    out = set()
    for d in dirs:
        for r in C.leer_ledger_solo_lectura(os.path.join(d, 'ledger.jsonl')):
            if r.get('k') == 'slot_cerrado' and r.get('motivo') == 'A3_firma' and r.get('coin'):
                out.add(r['coin'])
    return out


def corte_eficiencia(base_out, cfg, excluir_dir=None):
    """A8 (ficha 2.3): {coin: True} si con >= 40 pares validos de ESA moneda en sesiones previas |spearman| > 0,9 y G medio < 1 ms (DUP improductiva: no se gasta mas). Sin datos suficientes => False (se sigue)."""
    out = {c: False for c in cfg.coins}
    filas, evid = _cargar(_dirs_sesion(base_out, excluir_dir))
    if not filas:
        return out
    par = construir(filas, evid, cfg.skew_max_ms)['par']
    for c in cfg.coins:
        e = _stats_par([p for p in par if p['coin'] == c], 'up_ex_ms')
        if e.get('n', 0) >= cfg.corte_eficiencia_pares and e.get('spearman') is not None and abs(e['spearman']) > cfg.corte_eficiencia_corr and (e['G_simetrica']['media'] or 0) < cfg.corte_eficiencia_g_ms:
            out[c] = True
    return out


def main(argv=None):
    """Uso: python3 dup_analiza.py <dir_run>... : informe de pares sobre uno o varios runs (solo lectura)."""
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument('runs', nargs='+')
    a = ap.parse_args(argv); filas, evid = _cargar(a.runs)
    print(json.dumps(resumen_run(construir(filas, evid)), indent=1, sort_keys=True, default=str))


if __name__ == '__main__':
    main()
