#!/usr/bin/env python3
"""f7_btc_verifica_datos.py [--out JSON] [--dias d1,d2] (engineer 2-Dic noche; F7-BTC, CONTRATO_DATOS_F7_BTC_2dic §7.2) -- verificacion PREVIA de datos BTC por dia, fail-closed, SOLO LECTURA.
Por dia DEV/EVAL (16,17,25,26,27,28-N): manifest COMPLETE + codigo_sha esperado + sin q_rx_missing/q_rx_lt_ex; huecos del flujo `q_t_rx` a RESOLUCION COMPLETA (no submuestreo x50): n huecos >5/>60/>300 s y los mayores con hora UTC;
ventanas 5m con 0 filas (missing != 0); filas por hora y razon vs la mediana de dias; filas/token (5m BTC) vs mediana (descarta perdida de captura frente a menos actividad); suelo rx-ex (p1/p5/p50) y CLASE lo/hi/mixta por ventana (btc_pipe/clases_btc_v34_DIA.pkl).
Dias >=29-N: SOLO manifest (conteos de captura; NO se abre el npz ni ningun dato de mercado: confirmacion ciega). Regla de elegibilidad (sellada en el prereg): un dia es VALIDO_DEV si manifest OK, 0 huecos >300 s, <=5 % de ventanas 5m sin filas y razon horaria minima >=0,25 de la mediana;
las ventanas 5m que tocan un hueco >30 s (p. ej. los ~45 s de cada reinicio de observadores a las xx:20) quedan FUERA del analisis (missing, no 0); un dia con filas < 0,6x la mediana de dias queda AMBAR_VOLUMEN (valido pero fuera del pooling principal: causa no demostrada = actividad vs perdida de captura). hi => INSUFFICIENT por clase. Estado del fichero: COMPLETE si los 6 dias se evaluaron, PARTIAL si falta alguno, nunca 0 por ausencia."""
import argparse
import datetime
import glob
import hashlib
import json
import os
import pickle
import sys

import numpy as np

SA = '/root/polymarket-research-datalogs/sa_ms2_btc/'
BP = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/btc_pipe/'
COD_ESPERADO = '0529df9345ea38ece298bda6c5765190e752e5de49ed57a6dc706041dbf4bd09'
OUT_DEF = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7btc/datos_verificacion.json'
DIAS = ['2026-11-16', '2026-11-17', '2026-11-25', '2026-11-26', '2026-11-27', '2026-11-28']
CIEGOS = ['2026-11-29', '2026-11-30', '2026-12-01']
MAX_GAP_DIA_S = 300.0; MAX_VENT_VACIAS = 0.05; RAZON_HORA_MIN = 0.25; GAP_FUERA_MS = 30_000; RAZON_DIA_MIN = 0.6


def manifest(d):
    p = SA + f'ms2_{d}.manifest.json'
    if not os.path.exists(p):
        return dict(estado='AUSENTE')
    m = json.load(open(p))
    return dict(estado=m.get('estado'), codigo_ok=m.get('codigo_sha256') == COD_ESPERADO, tokens=m.get('tokens'), q=m.get('q'), t=m.get('t'), q_rx_missing=m['contadores'].get('q_rx_missing'), q_rx_lt_ex=m['contadores'].get('q_rx_lt_ex'),
                bytes_entradas=int(sum(e['bytes'] for e in m.get('entradas', []))), n_entradas=len(m.get('entradas', [])), formato=m.get('formato'))


def clases(d):
    p = BP + f'clases_btc_v34_{d}.pkl'
    if not os.path.exists(p):
        return None
    t = pickle.load(open(p, 'rb'))
    c = {}
    for v in t.values():
        c[v] = c.get(v, 0) + 1
    return dict(n_ventanas=len(t), por_clase=c)


def analiza_dia(d):
    z = np.load(SA + f'ms2_{d}.npz', allow_pickle=True)
    t0 = int(z['t0']); rx = np.sort(z['q_t_rx']).astype(np.int64); ex = z['q_t_ex'].astype(np.int64)
    k = z['q_k']; tm = z['tmap']; ntok = len(tm)
    fl = np.asarray(z['q_t_rx'], np.int64) - ex
    ini, fin = 3_600_000, 90_000_000                              # el dia UTC D = [t0+1 h, t0+25 h) (t0 = D-1 23:00Z)
    r = rx[(rx >= ini) & (rx < fin)]
    gaps = np.diff(r); ig = np.argsort(gaps)[::-1][:8]
    hz = lambda ms: datetime.datetime.fromtimestamp((t0 + int(ms)) / 1000, datetime.UTC).strftime('%H:%M:%SZ')
    por_hora = np.bincount(((r - ini) // 3_600_000).astype(int), minlength=24)[:24]
    cnt = np.bincount(k, minlength=ntok)
    is5 = np.array([(a == 'BTC' and m == '5min') for a, m in zip(tm[:, 0], tm[:, 1])])
    fins = np.array([datetime.datetime.fromisoformat(str(x)).timestamp() * 1000 for x in tm[:, 3]]) if len(tm) else np.array([])
    w0 = ((fins - 300_000) - t0).astype(np.int64)                    # inicio de ventana (ms desde t0)
    en_dia = is5 & (w0 >= ini) & (w0 + 300_000 <= fin)
    vent = {}
    for i in np.where(en_dia)[0]:
        vent[int(w0[i])] = vent.get(int(w0[i]), 0) + int(cnt[i])
    vacias = sorted(w for w, n in vent.items() if n == 0)
    gm = gaps > GAP_FUERA_MS
    fuera = set()
    for g_i in np.where(gm)[0]:
        a, b = int(r[g_i]), int(r[g_i + 1])
        for w in vent:
            if w < b and w + 300_000 > a:
                fuera.add(w)
    c5 = cnt[en_dia]
    return dict(t0_utc=datetime.datetime.fromtimestamp(t0 / 1000, datetime.UTC).isoformat(), filas_dia=int(len(r)), orden_rx=bool(np.all(np.diff(z['q_t_rx']) >= 0)),
                huecos=dict(gt5s=int((gaps > 5000).sum()), gt60s=int(gm.sum()), gt300s=int((gaps > 300_000).sum()), mayores=[(round(float(gaps[i]) / 1000, 1), hz(r[i]), hz(r[i + 1])) for i in ig[:5]]),
                ventanas_5m=dict(n=len(vent), vacias=len(vacias), frac_vacias=round(len(vacias) / max(len(vent), 1), 4), fuera_por_hueco30=len(fuera), w0_fuera=sorted(fuera)[:20]),
                filas_por_hora=por_hora.tolist(), tokens_5m_btc=int(en_dia.sum()), filas_por_token_5m=dict(p10=float(np.percentile(c5, 10)), p50=float(np.percentile(c5, 50)), p90=float(np.percentile(c5, 90))) if len(c5) else None,
                suelo_rx_ex_ms=dict(p1=float(np.percentile(fl, 1)), p5=float(np.percentile(fl, 5)), p50=float(np.percentile(fl, 50)), p99=float(np.percentile(fl, 99))))


def evalua(res):
    """Regla sellada: VALIDO_DEV / INSUFFICIENT / BLOCKED por dia (razones explicitas)."""
    meds = [v['analisis']['filas_dia'] for v in res.values() if v.get('analisis')]
    med = float(np.median(meds)) if meds else None
    ph = [np.array(v['analisis']['filas_por_hora'], float) for v in res.values() if v.get('analisis')]
    medh = np.median(np.vstack(ph), axis=0) if ph else None
    for d, v in res.items():
        m, a, rz = v['manifest'], v.get('analisis'), []
        if m['estado'] != 'COMPLETE':
            rz.append(f"manifest {m['estado']}")
        if m.get('estado') == 'COMPLETE' and not m.get('codigo_ok'):
            rz.append('codigo_sha del extractor distinto del esperado')
        if m.get('q_rx_missing') or m.get('q_rx_lt_ex'):
            rz.append('q_rx_missing/q_rx_lt_ex > 0')
        if a:
            if a['huecos']['gt300s'] > 0:
                rz.append(f"{a['huecos']['gt300s']} hueco(s) > {MAX_GAP_DIA_S:.0f} s en q_t_rx (mayor {a['huecos']['mayores'][0]})")
            if a['ventanas_5m']['frac_vacias'] > MAX_VENT_VACIAS:
                rz.append(f"{a['ventanas_5m']['frac_vacias']:.1%} de ventanas 5m sin filas")
            rh = a['filas_por_hora'] and (np.array(a['filas_por_hora'], float) / np.maximum(medh, 1)).min()
            a['razon_horaria_min_vs_mediana'] = round(float(rh), 3)
            if rh < RAZON_HORA_MIN:
                rz.append(f'hora con {rh:.2f}x la mediana de dias (< {RAZON_HORA_MIN})')
            a['razon_filas_dia_vs_mediana'] = round(a['filas_dia'] / med, 3) if med else None
        v['clases'] = clases(d)
        amb = bool(a and a.get('razon_filas_dia_vs_mediana') is not None and a['razon_filas_dia_vs_mediana'] < RAZON_DIA_MIN)
        v['veredicto'] = ('BLOCKED' if m['estado'] != 'COMPLETE' else 'INSUFFICIENT') if rz else ('AMBAR_VOLUMEN' if amb else 'VALIDO_DEV')
        v['razones'] = rz + ([f"filas del dia {a['razon_filas_dia_vs_mediana']}x la mediana (< {RAZON_DIA_MIN}): actividad vs perdida de captura NO demostrada"] if amb else [])
        if v['clases']:
            v['clases']['hi_insufficient'] = bool(v['clases']['por_clase'].get('hi', 0) > 0)
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument('--out', default=OUT_DEF); ap.add_argument('--dias', default=','.join(DIAS)); ap.add_argument('--sin-npz', action='store_true')
    a = ap.parse_args(argv)
    dias = [x for x in a.dias.split(',') if x]
    assert all(d in DIAS for d in dias), 'solo dias DEV/EVAL (>=29-N: nunca se abre el npz)'
    res = {}
    for d in dias:
        res[d] = dict(manifest=manifest(d))
        if res[d]['manifest']['estado'] == 'COMPLETE' and not a.sin_npz:
            res[d]['analisis'] = analiza_dia(d)
    evalua(res)
    ciegos = {d: manifest(d) for d in CIEGOS}                        # solo conteos de captura (metadata), jamas datos de mercado
    estado = 'COMPLETE' if len(res) == len(DIAS) and all(v['manifest']['estado'] == 'COMPLETE' for v in res.values()) else 'PARTIAL'
    out = dict(job='f7_btc_verifica_datos', estado=estado, generado_utc=datetime.datetime.now(datetime.UTC).strftime('%FT%TZ'), codigo_sha256=hashlib.sha256(open(__file__, 'rb').read()).hexdigest(), dias=res, ciegos_solo_manifest=ciegos,
               validos_dev=[d for d, v in res.items() if v['veredicto'] == 'VALIDO_DEV'], ambar_volumen=[d for d, v in res.items() if v['veredicto'] == 'AMBAR_VOLUMEN'],
               excluidos={d: v['razones'] for d, v in res.items() if v['veredicto'] not in ('VALIDO_DEV',)},
               reglas=dict(max_gap_dia_s=MAX_GAP_DIA_S, max_ventanas_vacias=MAX_VENT_VACIAS, razon_horaria_min=RAZON_HORA_MIN))
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    tmp = a.out + '.tmp'; json.dump(out, open(tmp, 'w'), indent=1, default=str); os.replace(tmp, a.out)
    print(json.dumps(dict(estado=estado, validos_dev=out['validos_dev'], ambar_volumen=out['ambar_volumen'], excluidos=out['excluidos']), indent=1))
    return 0 if estado == 'COMPLETE' else 3


if __name__ == '__main__':
    sys.exit(main())
