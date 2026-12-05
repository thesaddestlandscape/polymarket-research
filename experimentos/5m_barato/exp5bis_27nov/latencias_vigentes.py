#!/usr/bin/env python3
"""latencias_vigentes.py -- FUENTE UNICA de las latencias vigentes del paso 3 (28-Nov, ANEXO5 / REDTEAM F). Genera y valida `latencias_vigentes.json`; el adaptador 5a, FN12 y el kill P1b SOLO leen de aqui (`carga()`), nunca de cifras copiadas en los anexos.
Construye desde: (1) las salidas de `ancla_p1b_28nov.py` (ancla de MERCADO leida de libro5_ms, con censura) de los runs P1b B y A del 28-Nov, (2) los ledger.jsonl de esos runs (ack HTTP POST/DELETE crudos, decision->envio, disparo->DELETE),
(3) los informes_final de paquete_l 13-Nov (ensayo_real_B2/B3/B5, canal de USUARIO; solo referencia y origen de los brazos heredados 74/111/147). Cada fuente lleva su sha256. Nada se inventa: lo no medido es `null` / 'no_medido'.
Reloj: t_envio/t_ack = reloj local (chrony); ex = sello de mercado (exchange) del libro5_ms; rx = recepcion local. rx-ex del suelo: clase lo/hi/mixta/indet por ANCLA (suelo_causal; ver ancla_p1b_28nov).
Uso: python3 -I latencias_vigentes.py --ancla J [--ancla J ...] --out latencias_vigentes.json   |   from latencias_vigentes import carga"""
import argparse
import collections
import datetime as dt
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
JSON_VIGENTE = os.path.join(HERE, 'latencias_vigentes.json')
PAQUETE_L_DIR = '/root/polymarket-research-datalogs/paquete_l'
INFORMES_13NOV = ('ensayo_real_B2', 'ensayo_real_B3', 'ensayo_real_B5')
ANEXOS = ('CONTRATO_5BIS_EXP5B_27nov.ANEXO3_28nov.md', 'CONTRATO_5BIS_EXP5B_27nov.ANEXO4_28nov.md')
DOCS = '/root/polymarket-research/misiones/5m_barato/docs/'
MONEDAS = ('BTC', 'ETH', 'SOL', 'XRP')
VERSION = 'latencias_vigentes_5dic_v5'
VERSIONES_ACEPTADAS = ('latencias_vigentes_28nov_v1', 'latencias_vigentes_29nov_v2', 'latencias_vigentes_29nov_v3', 'latencias_vigentes_29nov_v4', VERSION)      # v1-v4 solo se LEEN (archivadas e intocables); la VIGENTE/escrita es VERSION = v5 (5-Dic: camino_envio_ref + sha_camino_envio por run + guardas de firmador)
SELLO_MOTOR = 'passT_v4'                                              # motor/sello vigente (CLAUDE.md 17-Nov): se registra en la salida; fuentes sin run_manifest/version de envio vigente se rechazan
EDAD_MAX_DIAS = 14                                                    # ANEXO6 §4: run > 14 d => rechazado (latencia solo de datos reales vigentes, Javi 16-Nov)
CHRONY_MAX_MS = 5.0
VERSIONES_DIR = os.path.join(HERE, 'latencias_versiones')
SECO_BK = '/root/polymarket-research-datalogs/experimento_h47_seco_BK_ledger.jsonl'
BRAZOS_NUNCA_CENTRAL = (74.0, 111.0, 119.0, 147.0, 202.0, 1320.0)   # ANEXO6 §4: jamas el central
# Brazos de L_cancel: CENTRAL = medido por moneda (se rellena); el resto con su ORIGEN verificado en el codigo/informes (ANEXO5 §A). Decision de Javi 28-Nov.
BRAZOS_HEREDADOS = {
    '74': dict(rol='intermedio_heredado_fuera_como_central', origen='p90 del pool 13-Nov n=313 de cancel_ex_menos_envio (comentario passT_v5.py:19 "sens. 74 = p90"); NO recomputable desde los informes por run (min/max por run 41-111)', canal='usuario'),
    '111': dict(rol='heredado', origen='p90 de cancel_ex_menos_envio de ensayo_real_B2 (111,4 ms, n=105; informe_final.json anclas_detalle)', canal='usuario'),
    '119': dict(rol='no_medido', origen='p90 "mercado todas" del ANEXO4 A (P1b B 28-Nov) REFUTADO por el validador: mezcla + primer salto contaminado; unicas p90 global 58-59. Se conserva como brazo de trazabilidad, rotulado no medido', canal='mercado'),
    '147': dict(rol='heredado', origen='p90 de ALTA (alta_ex_menos_envio) de ensayo_real_B2 (146,6 ms, n=107) -- NO es una cancelacion (ADENDA p3_agrega_v12.py:68); se mantiene como brazo de estres de cola', canal='usuario'),
    '202': dict(rol='estres_informativo', origen='cancel_ex_menos_envio p50 del canal de USUARIO en P1b B 28-Nov (ANEXO3 §0); una franja nocturna; no es sello de mercado', canal='usuario'),
    '1320': dict(rol='estres_informativo', origen='cancel_ex_menos_envio p90 del canal de USUARIO en P1b B 28-Nov (ANEXO3 §0)', canal='usuario'),
}


def sha256_fichero(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def _sha_o_missing(p):
    try:
        return sha256_fichero(p)
    except OSError:
        return 'missing'


def cuantil(x, p):
    x = sorted(x)
    return None if not x else round(float(x[min(len(x) - 1, int(p * len(x)))]), 3)


def resumen(x):
    return dict(n=len(x), p10=cuantil(x, .1), p50=cuantil(x, .5), p90=cuantil(x, .9))


def _rechazo_limpio_texto(err):
    """Texto 'Tipo: msg' de una excepcion del ledger: 4xx con status_code (excepto 408/425) = respuesta limpia del CLOB (excluida, no censurada)."""
    m = re.search(r'status_code\W+(\d{3})', str(err))
    return bool(m and 400 <= int(m.group(1)) < 500 and int(m.group(1)) not in (408, 425))


def _fin_ns(run_dir, visto_ns):
    """Fin del run en ns epoch (`fin_utc` del manifest); si falta o no se parsea, el ultimo instante visto en el ledger (cota inferior mas conservadora)."""
    try:
        f = (json.load(open(os.path.join(run_dir, 'run_manifest.json'))) or {}).get('fin_utc')
        return max(int(visto_ns), int(dt.datetime.fromisoformat(str(f).replace('Z', '+00:00')).timestamp() * 1e9))
    except (OSError, ValueError, TypeError, AttributeError):
        return int(visto_ns)


def _ledger_ack(run_dir):
    """-> {coin: dict(post_http[], delete_http[], d_post[], d_det_delete[])} del ledger crudo (reloj local). Un cancel con reintentos aporta SOLO su intento 1 a delete_http y d_det_delete (como el kill)."""
    I, P, C, PX, PN = {}, {}, collections.defaultdict(list), {}, {}
    visto = 0
    with open(os.path.join(run_dir, 'ledger.jsonl')) as f:
        for ln in f:
            try:
                r = json.loads(ln)
            except ValueError:
                continue
            k = r.get('k')
            for kk in ('t_send_ns', 't_ack_ns'):
                if isinstance(r.get(kk), (int, float)) and not isinstance(r.get(kk), bool):
                    visto = max(visto, int(r[kk]))
            if k == 'intencion':
                I[r['oid_local']] = r
            elif k == 'post' and r.get('t_send_ns') and not r.get('t_ack_ns'):
                PN[r['oid_local']] = r                                                            # review 3 (imp 3): envio SIN t_ack_ns = pendiente al cierre del run => cota inferior censurada (fin - t_send)
            elif k == 'post' and r.get('t_send_ns') and r.get('t_ack_ns') and r.get('clase') == 'ok':
                P[r['oid_local']] = r
            elif k == 'post' and r.get('t_send_ns') and r.get('t_ack_ns') and r.get('clase') not in ('ok', 'rechazo', '429'):
                PX[r['oid_local']] = r                                                            # review conf 1: 'ambiguo' (excepcion/timeout/ilegible) = cota inferior CENSURADA (ms transcurridos), no se descarta
            elif k == 'cancel' and r.get('t_send_ns'):
                C[r['oid']].append(r)
    out = collections.defaultdict(lambda: collections.defaultdict(list))
    fin_ns = _fin_ns(run_dir, visto)
    for oid, p in PN.items():
        i = I.get(oid)
        if i:
            for c in (i['coin'], 'TODAS'):
                out[c]['post_cens'].append(max(0.0, (fin_ns - p['t_send_ns']) / 1e6))
    for oid, p in PX.items():
        i = I.get(oid)
        if i:
            for c in (i['coin'], 'TODAS'):
                out[c]['post_cens'].append((p['t_ack_ns'] - p['t_send_ns']) / 1e6)
    for oid, p in P.items():
        i = I.get(oid)
        if not i:
            continue
        for c in (i['coin'], 'TODAS'):
            out[c]['post_http'].append((p['t_ack_ns'] - p['t_send_ns']) / 1e6)
            if i.get('t_decision_ns'):
                out[c]['d_post'].append((p['t_send_ns'] - i['t_decision_ns']) / 1e6)
        cs = sorted(C.get(oid, []), key=lambda r: r.get('intento') or 0)
        if cs and cs[0].get('t_ack_ns') and cs[0].get('ok'):
            for c in (i['coin'], 'TODAS'):
                out[c]['delete_http'].append((cs[0]['t_ack_ns'] - cs[0]['t_send_ns']) / 1e6)
                if cs[0].get('t_trig_rx_ns'):
                    out[c]['d_det_delete'].append((cs[0]['t_send_ns'] - cs[0]['t_trig_rx_ns']) / 1e6)
    for oid, cs in C.items():                                                                  # review conf 1: DELETE del 1.er intento con excepcion/timeout (no 4xx limpio) = cota inferior censurada
        i = I.get(oid); cs = sorted(cs, key=lambda r: r.get('intento') or 0)
        if i and cs and not cs[0].get('t_ack_ns'):
            for c in (i['coin'], 'TODAS'):
                out[c]['delete_cens'].append(max(0.0, (fin_ns - cs[0]['t_send_ns']) / 1e6))             # DELETE sin t_ack_ns: pendiente al cierre
        elif i and cs and cs[0].get('t_ack_ns') and not cs[0].get('ok') and cs[0].get('error') and not _rechazo_limpio_texto(cs[0].get('error')):
            for c in (i['coin'], 'TODAS'):
                out[c]['delete_cens'].append((cs[0]['t_ack_ns'] - cs[0]['t_send_ns']) / 1e6)
    return out


def _km(obs, p):
    sys.path.insert(0, HERE)
    import ancla_p1b_28nov as A
    return A.km_cuantil(obs, p)


def informe_13nov(base=PAQUETE_L_DIR):
    out = []
    for r in INFORMES_13NOV:
        p = os.path.join(base, r, 'informe_final.json')
        try:
            d = json.load(open(p))
            ad = d['anclas_detalle']
            out.append(dict(run=r, fichero=p, sha256=sha256_fichero(p), status=d.get('status'), canal='usuario', reloj='ex(usuario)-envio',
                            alta_ex_menos_envio={k: ad['alta_ex_menos_envio'].get(k) for k in ('n', 'p50', 'p90')}, cancel_ex_menos_envio={k: ad['cancel_ex_menos_envio'].get(k) for k in ('n', 'p50', 'p90')}))
        except (OSError, KeyError, ValueError):
            out.append(dict(run=r, fichero=p, sha256='missing'))
    return out



def censura_de(f, reloj):
    """Cota inferior censurada de una fila no anclada en el reloj 'ex' o 'rx'. Anclas viejas (solo `censura_ms`, en ex) => se usa esa (cota valida y laxa en rx)."""
    v = f.get(f'censura_{reloj}_ms')
    return f['censura_ms'] if v is None else v


# 5-Dic (rondas 6-12, red-team M3): el CAMINO DE ENVIO se firma por contenido (`pl_core.sha_camino_envio`: todos los .py de paquete_l, vendor_main, cancel_evidencia, envio_real, mercado_version y los hashes del SDK sdk122); va en el manifiesto de cada run (`sha_camino_envio`).
# Un run solo es central si su sha esta en el REGISTRO `latencias_versiones/caminos_validados.json` (primera entrada = REFERENCIA v24: los 4 runs v24 comparten codigo_sha CODIGO_SHA_V24 y no llevan el campo; sha de los ficheros del commit 13d9499d802). Si no esta (o no se puede determinar) => 'requiere_ab':
# bloqueante salvo permite_previo (entonces aviso y PROVISIONAL). Alta de entradas: `ab_camino_envio.py --registrar --aprobado-por NOMBRE`.
CAMINO_ENVIO_REF_V24 = '480279a13736a615cbe6f25d7f065ba6405c8ca904107b353ad31efb22cc68ca'   # RECALCULADO (ronda 11) con `pl_core.sha_camino_envio` (TODOS los .py de paquete_l: pl_core, pl_sender, pl_sender_real, paquete_l + 4 vendor + hashes del SDK sdk122) sobre los ficheros del commit 13d9499d802 (v24). Nota: el codigo_sha de los 4 runs v24 (CODIGO_SHA_V24) no coincide con ninguna combinacion de blobs de git de paquete_l: la referencia es la del commit, no una prueba byte a byte de lo que corrio.
NOTA_REF_V24 = ('ACEPTACION EXPLICITA (review #10, 5-Dic): la referencia de camino de envio v24 = sha de los ficheros del commit 13d9499d802 (`pl_core.sha_camino_envio` sobre ese commit: todos los .py de paquete_l + 4 vendor + hashes del SDK; ronda 11). Los runs v24 (30-Nov y 1-Dic) caen entre ese commit y el parche de vendor del 2-Dic; '
                'verificado por el review #10; suposicion aceptada: arbol limpio en esos runs (su codigo_sha 3f54e3a2... no coincide con ninguna combinacion de blobs de git de paquete_l). Los runs v24 sin campo `sha_camino_envio` heredan esta referencia y llevan el aviso `camino_envio_heredado`; NO pasan a PROVISIONAL.')
CODIGO_SHA_V24 = '3f54e3a248731f506b63592c562370080f18052eab6ea68b64da10be8a5ae729'


CAMINOS_VALIDADOS = os.path.join(VERSIONES_DIR, 'caminos_validados.json')
_HEX64 = re.compile(r'^[0-9a-f]{64}$')


def carga_caminos_validados(path=None):
    """Entradas VALIDAS del registro de caminos de envio con A/B aprobado ({sha_camino_envio, validado_utc, informe_ab, dp50_ms, aprobado_por, ...}). Fail-closed: fichero ausente/corrupto => []; una entrada sin sha hex64 o sin `aprobado_por` no vacio se ignora."""
    try:
        d = json.load(open(path or CAMINOS_VALIDADOS))
        return [e for e in d.get('entradas', []) if isinstance(e, dict) and _HEX64.match(str(e.get('sha_camino_envio', ''))) and str(e.get('aprobado_por') or '').strip()]
    except (OSError, ValueError, AttributeError, TypeError):
        return []


def sha_camino_efectivo(meta):
    """sha del camino de envio de un run: el del manifiesto; sin campo, solo los runs con codigo_sha v24 (conocido) heredan la referencia v24; cualquier otro (v23, v25 sin campo...) => None (indeterminado, fail-closed)."""
    return meta.get('sha_camino_envio') or (CAMINO_ENVIO_REF_V24 if meta.get('codigo_sha') == CODIGO_SHA_V24 else None)


def _ledger_tiene_alerta_firmador(run_dir):
    """True si el ledger.jsonl del run tiene alguna fila `alerta_firmador_fase_b`. OSError si no se puede leer (el llamante falla cerrado)."""
    with open(os.path.join(run_dir, 'ledger.jsonl'), 'rb') as f:
        return any(b'"alerta_firmador_fase_b"' in ln for ln in f)


def meta_run(run_dir):
    """run_manifest.json del run (paquete_l/p1b) -> dict minimo o None si falta/ilegible (fail-closed: el run se rechaza)."""
    try:
        m = json.load(open(os.path.join(run_dir, 'run_manifest.json')))
        ch = ((m.get('reloj') or {}).get('chrony') or {})
        try:
            inf_ = json.load(open(os.path.join(run_dir, 'informe_final.json'))) or {}
            motivo = inf_.get('motivo')                                                                  # motivo de parada del run (p. ej. ack_lento_seguidos_1261ms): solo vive en informe_final.json
            roto_inf = inf_.get('firmador_roto_en_fase_b') is True                                      # ronda 11: el firmador fallo en fase B (no pisa el COMPLETE de la A): el run queda PROVISIONAL
        except (OSError, ValueError, AttributeError):
            motivo = None; roto_inf = False
        try: roto_led = _ledger_tiene_alerta_firmador(run_dir)                                           # ronda 13: SIEMPRE se mira tambien el ledger; roto = informe O ledger
        except OSError: roto_led = True                                                                  # ledger ilegible: FALLA CERRADO (se asume roto)
        roto_b = roto_inf or roto_led
        return dict(motivo_final=motivo, firmador_roto_en_fase_b=roto_b, run_id=m.get('run_id'), version=m.get('version'), inicio_utc=m.get('inicio_utc'), fin_utc=m.get('fin_utc'), config_sha=m.get('config_sha'), codigo_sha=m.get('codigo_sha'), sha_camino_envio=m.get('sha_camino_envio'),
                    chrony_offset_s=ch.get('last_offset_s'), chrony_system_time_s=ch.get('system_time_s'), chrony_ref=ch.get('ref_id'), status_final=m.get('status_final'))
    except (OSError, ValueError, AttributeError):
        return None


def evalua_guardas(meta, firma_tamano, hoy, permite_previo=False, validados=None):
    """-> (bloqueantes, avisos). BLOQUEANTES (run fuera, fail-closed): sin run_manifest, run COMPLETE no confirmado, > EDAD_MAX_DIAS, chrony fuera de +-5 ms/sin dato, sha del camino de envio que NO esta en `caminos_validados.json` SALVO permite_previo
    (entonces aviso 'requiere_ab': el run entra como PROVISIONAL, nunca como central usable; ronda 12: la VERSION_ENVIO manual ya no se usa). status_final (29-Nov review 2): COMPLETE/FINALIZADO entran; PARTIAL entra (aviso); BLOCKED con motivo `ack_lento*` ENTRA con aviso (es la cola lenta: excluirlo sesga a la baja); BLOCKED por `firmador_incoherente`/`importes_firma_incorrectos` ENTRA con aviso `bloqueado_por_firmador` y queda PROVISIONAL (nunca central);
    cualquier otro status (BLOCKED por rechazos/firma/reloj, FAILED, ausente) es BLOQUEANTE. AVISO: sin firma de tamano (BTC se excluye aparte)."""
    b, a = [], []
    if meta is None:
        return ['sin_run_manifest'], a
    try:
        t0 = dt.datetime.fromisoformat(str(meta['inicio_utc']).replace('Z', '+00:00'))
        edad = (hoy - t0).total_seconds() / 86400.0
        if edad > EDAD_MAX_DIAS or edad < -0.01:
            b.append(f'edad_{edad:.1f}d_fuera_de_0..{EDAD_MAX_DIAS}d')
    except (KeyError, ValueError, TypeError):
        b.append('inicio_utc_ilegible')
    st = meta.get('status_final'); mot = str(meta.get('motivo_final') or '')
    if st in ('COMPLETE', 'FINALIZADO'):
        pass
    elif st == 'PARTIAL':
        a.append('run_parcial_objetivo_no_alcanzado')                                        # menos anclas, no sesgo: entra
    elif st == 'BLOCKED' and mot.startswith('ack_lento'):
        a.append(f'bloqueado_por_cola_lenta({mot})')                                          # el run paro PORQUE los acks eran lentos: es cola, no ruido; excluirlo sesga a la baja (ANEXO6 H3: los p50 observados ya son rapidos). Sus anclas ENTRAN y las pendientes cuentan como censuradas
    elif st == 'BLOCKED' and mot.startswith(('firmador_incoherente', 'importes_firma_incorrectos')):
        a.append(f'bloqueado_por_firmador({mot[:60]})')                                        # ronda 10: el firmador paro el run: entra con aviso pero PROVISIONAL (run_previo en `construye`: usable_central=False), NUNCA como central
    else:
        b.append(f'status_final_{st}({mot[:60]})')                                           # BLOCKED por rechazos/firma/reloj/saldo, FAILED, None-desconocido...: el run no mide latencia de mercado fiable => fuera (fail-closed)
    off = meta.get('chrony_system_time_s')                                                 # review conf 4: `System time` con signo (como pl_core.reloj_sincronizado y chrony_ms_de_informe); abs solo para la guarda. `last_offset_s` es otra cosa (ultimo ajuste)
    try:
        off_ok = off is not None and not isinstance(off, bool) and abs(float(off)) * 1000.0 <= CHRONY_MAX_MS     # NaN => comparacion False => fuera
    except (TypeError, ValueError):
        off_ok = False
    if not off_ok:
        b.append('chrony_fuera_o_sin_dato')
    if meta.get('firmador_roto_en_fase_b'): a.append('firmador_roto_en_fase_b')                  # ronda 11: PROVISIONAL (run_previo en `construye`), nunca central
    sc = sha_camino_efectivo(meta)
    if not meta.get('sha_camino_envio') and sc == CAMINO_ENVIO_REF_V24: a.append('camino_envio_heredado')   # ronda 9: run v24 SIN campo en el manifiesto: hereda la referencia (por su codigo_sha), no la midio
    validados = {e['sha_camino_envio'] for e in carga_caminos_validados()} if validados is None else set(validados)          # ronda 12: registro de huellas validadas (A/B aprobado); la referencia v24 es la 1.a entrada
    if sc not in validados:
        (a if permite_previo else b).append(f"requiere_ab(camino_envio {str(sc)[:12]} no esta en caminos_validados.json: A/B con ab_camino_envio.py y --registrar)")       # camino de envio NO validado: A/B antes de mezclar (red-team M3)
    if not firma_tamano:
        a.append('sin_firma_de_tamano')
    return b, a


def d_det_real(seco=SECO_BK, hold=None):
    """D de DETECCION real (ANEXO6 punto 6, sustituye al hold programado p50 0,01 ms): del ledger del executor B EN SECO con feeds REALES (experimento_h47_seco_BK_ledger.jsonl, k_resumen.lags_ms, run 25-Nov 13:00-13:40Z):
    trig_a_dec_libro = evento de libro recibido -> decision (n=20000, p50 3,00 p90 5,12 p99 12,03 ms) y trig_a_dec_binance (n=1164). Se suma el costo de envio del hilo (decision -> DELETE) del ledger P1b (hold: t_send - t_trig_rx, p50 0,01 ms) = SOLO su parte de hilo.
    Reloj: hora local monotona del propio proceso (sin cruce de relojes). NO incluye red (L_cancel lo cubre). Es una cota de CODIGO, no de ordenes reales (el seco no firma ni envia)."""
    try:
        rs = [json.loads(l) for l in open(seco) if '"k_resumen"' in l]
        r = rs[-1]; lg = r['lags_ms']['trig_a_dec_libro']; lb = r['lags_ms']['trig_a_dec_binance']
        sha = sha256_fichero(seco)
    except (OSError, ValueError, KeyError, IndexError):
        return dict(estado='no_medido', p50=None, p90=None, n=0, origen='ledger seco BK ilegible')
    proc = (hold or {})
    return dict(estado='medido_codigo_real_en_seco', n=lg['n'], p50=round(lg['p50'] + (proc.get('p50') or 0.0), 3), p90=round(lg['p90'] + (proc.get('p90') or 0.0), 3), p99=round(lg['p99'] + (proc.get('p99') or proc.get('p90') or 0.0), 3),
                libro=dict(n=lg['n'], p50=lg['p50'], p90=lg['p90'], p99=lg['p99'], max=lg['max']), binance=dict(n=lb['n'], p50=lb['p50'], p90=lb['p90'], p99=lb['p99'], max=lb['max']), proc_hilo_envio=proc,
                origen=f'{seco} k_resumen.lags_ms (trig_a_dec_libro + hilo de envio del ledger P1b)', sha256_ledger=sha, ts_resumen=r.get('ts'),
                reloj='local monotono del propio proceso (rx del WS -> decision); sin red', limite='run en seco 25-Nov 13:00-13:40Z, sin ordenes reales; no cubre carga de envio real')


def construye(ancla_jsons, paquete_dir=PAQUETE_L_DIR, hoy=None, permite_previo=False, seco=SECO_BK, validados=None):
    """ancla_jsons: lista de rutas de salida de ancla_p1b_28nov. -> dict latencias_vigentes (sin sha propio). v2 (29-Nov): guardas fail-closed por run (evalua_guardas), BTC solo con firma de tamano, censuradas contadas (no excluidas),
    `usable_central` = ACEPTADA (censura<=10 %) y sin envio previo; D_det REAL; run_id/fechas/config_sha/chrony por run."""
    hoy = hoy or dt.datetime.now(dt.timezone.utc)
    validados = {e['sha_camino_envio'] for e in carga_caminos_validados()} if validados is None else set(validados)
    anclas_por = collections.defaultdict(lambda: collections.defaultdict(list))        # (provisional, tipo, coin)->filas. Ronda 12: las anclas de runs PROVISIONALES van a su pool aparte (provisional=True), nunca al de runs validados
    fuentes, runs, esp = [], [], collections.defaultdict(int)
    ack = collections.defaultdict(lambda: collections.defaultdict(list))
    clases = collections.defaultdict(lambda: collections.Counter())
    hold_proc = None; previo_motivo = {}; btc_firma = False; ack_excluidos = []
    for j in ancla_jsons:
        A = json.load(open(j))
        fuentes.append(dict(tipo='ancla_p1b_28nov', fichero=j, sha256=sha256_fichero(j), codigo_sha256=A['codigo']['ancla_p1b_28nov_sha256'], sha256_resultado=A['sha256_resultado']))
        for r in A['runs']:
            if r.get('estado') != 'COMPLETE':
                runs.append(dict(run=r.get('run'), estado=r.get('estado'), motivo=r.get('motivo')))
                continue
            rd = os.path.join(paquete_dir, r['run']); meta = meta_run(rd); firma = bool(r['cobertura'].get('firma_tamano'))
            bloq, avisos = evalua_guardas(meta, firma, hoy, permite_previo, validados)
            info = dict(run=r['run'], run_id=(meta or {}).get('run_id'), version=(meta or {}).get('version'), inicio_utc=(meta or {}).get('inicio_utc'), fin_utc=(meta or {}).get('fin_utc'), config_sha=(meta or {}).get('config_sha'),
                        codigo_sha=(meta or {}).get('codigo_sha'), sha_camino_envio=(meta or {}).get('sha_camino_envio'), chrony_offset_s=(meta or {}).get('chrony_offset_s'), chrony_system_time_s=(meta or {}).get('chrony_system_time_s'), chrony_ref=(meta or {}).get('chrony_ref'), firma_tamano=firma, sello_motor=SELLO_MOTOR,
                        intenciones=r['cobertura']['intenciones'], avisos=avisos)
            if bloq:
                runs.append(dict(info, estado='RECHAZADO_POR_GUARDA', motivos=bloq)); continue
            motivo_prov = next((x.split('(')[0] for x in avisos if x.startswith(('requiere_ab', 'bloqueado_por_firmador', 'firmador_roto_en_fase_b'))), None)
            run_previo = motivo_prov is not None
            fuentes.append(dict(tipo='ledger_p1b', fichero=os.path.join(rd, 'ledger.jsonl'), sha256=r['entradas']['ledger_sha256']))
            nuse = 0
            for f in r['anclas']:
                if f['coin'] == 'BTC' and not firma:                  # BTC por Delta 0,01 sin firma de tamano: nunca (ANEXO6 §4)
                    esp[('excl_btc_sin_firma', f['tipo'])] += 1; continue
                nuse += 1; esp[(f['tipo'], f['coin'])] += 1
                if run_previo: previo_motivo.setdefault((f['tipo'], f['coin']), motivo_prov)
                btc_firma = btc_firma or (f['coin'] == 'BTC' and firma)
                anclas_por[(run_previo, f['tipo'], f['coin'])]['filas'].append(f)
                clases[(run_previo, f['tipo'], f['coin'])][f.get('clase') if f['estado'] == 'ancla' else 'censurada'] += 1
            runs.append(dict(info, estado='COMPLETE', anclas_filas_usadas=nuse, libro=[dict(fichero=x['fichero'], sha256_prefijo_leido=x['sha256_prefijo_leido'], bytes_leidos=x['bytes_leidos']) for x in r['entradas']['libro']['ficheros']]))
            if run_previo: ack_excluidos.append(r['run']); continue                  # ronda 11: un run PROVISIONAL (requiere_ab / envio previo / bloqueado o roto por firmador) NO alimenta D_post, ack_http, ack_http_km ni d_post_decision_a_envio
            for c, d in _ledger_ack(rd).items():
                for k, v in d.items():
                    ack[c][k] += v
    por_moneda = {}
    for coin in MONEDAS:
        m = {}
        for tipo in ('alta', 'cancel'):
            pv = not anclas_por.get((False, tipo, coin))                                      # ronda 12: si hay anclas de runs validados se usan SOLO esas; si no, las provisionales (aparte, marcadas)
            F = anclas_por.get((pv, tipo, coin), {}).get('filas', [])
            if not F:
                m[tipo] = None
                continue
            A_ = [f for f in F if f['estado'] == 'ancla']
            lo = [f for f in A_ if f.get('clase') == 'lo']
            hi = [f for f in A_ if f.get('clase') == 'hi']
            obs = [(f['lat_ex_ms'], True) for f in A_] + [(censura_de(f, 'ex'), False) for f in F if f['estado'] != 'ancla']
            obs_rx = [(f['lat_rx_ms'], True) for f in A_] + [(censura_de(f, 'rx'), False) for f in F if f['estado'] != 'ancla']       # review conf 8: cada KM con la censura de SU reloj
            cens = (len(F) - len(A_)) / len(F)
            previo = pv
            prov = cens > 0.10 or previo
            m[tipo] = dict(esperado=len(F), n_enviadas=len(F), anclas=len(A_), n_ancladas=len(A_), n_censuradas=len(F) - len(A_), tasa_censura=round(cens, 4), clases=dict(sorted(clases[(pv, tipo, coin)].items())),
                           lo=dict(ex=resumen([f['lat_ex_ms'] for f in lo]), rx=resumen([f['lat_rx_ms'] for f in lo])),
                           hi=(dict(ex=resumen([f['lat_ex_ms'] for f in hi]), rx=resumen([f['lat_rx_ms'] for f in hi])) if hi else None),
                           todas_las_anclas=dict(ex=resumen([f['lat_ex_ms'] for f in A_]), rx=resumen([f['lat_rx_ms'] for f in A_])),
                           km_ex=dict(p50=_km(obs, .5), p90=_km(obs, .9)), km_rx=dict(p50=_km(obs_rx, .5), p90=_km(obs_rx, .9)),
                           provisional=bool(prov), usable_central=bool(not prov),
                           calidad=('ACEPTADA' if not prov else (f'PROVISIONAL (censura {cens:.0%} > 10 %: ancla no unica; el p50 observado esta sesgado hacia casos rapidos, usar KM/brazos)' if cens > 0.10 else f'PROVISIONAL (run provisional: {previo_motivo.get((tipo, coin), "?")})')))
        m['ack_http'] = {k: resumen(v) for k, v in sorted(ack.get(coin, {}).items()) if k in ('post_http', 'delete_http', 'post_cens', 'delete_cens')}
        akm = {}
        for nom, kv, kc in (('post', 'post_http', 'post_cens'), ('delete', 'delete_http', 'delete_cens')):
            v, c_ = ack.get(coin, {}).get(kv, []), ack.get(coin, {}).get(kc, [])
            akm[nom] = dict(n_validas=len(v), n_censuradas=len(c_), p50=(_km([(x, True) for x in v] + [(x, False) for x in c_], .5) if v else None), p90=(_km([(x, True) for x in v] + [(x, False) for x in c_], .9) if v else None))
        m['ack_http_km'] = akm                                                               # review 3 (imp 3): p50/p90 por Kaplan-Meier CON las censuradas, junto al resumen de las validas (`ack_http`)
        m['d_post_decision_a_envio'] = resumen(ack.get(coin, {}).get('d_post', []))
        m['d_det_a_delete_hold_contaminado'] = resumen(ack.get(coin, {}).get('d_det_delete', []))
        por_moneda[coin] = m
    todas = {k: resumen(v) for k, v in sorted(ack.get('TODAS', {}).items())}
    def central_de(tipo):
        out_ = {}
        for coin in MONEDAS:
            c = por_moneda[coin].get(tipo)
            ok = c is not None and c['lo']['ex']['n'] >= 10 and (coin != 'BTC' or btc_firma)         # review 5: BTC solo si SUS anclas vienen de runs con firma de tamano (las sin firma ya no entran en anclas_por)
            if coin == 'BTC' and not ok:
                cal = 'no_medido (BTC sin firma de tamano o sin ancla unica; esperar al ensayo con firma de tamano)'
            elif not ok:
                cal = 'n<10 o sin anclas (run rechazado por guarda o sin datos)'
            else:
                cal = c['calidad']
            out_[coin] = dict(ex_ms=(c['lo']['ex']['p50'] if ok else None), rx_ms=(c['lo']['rx']['p50'] if ok else None), n=(c['lo']['ex']['n'] if c else 0), calidad=cal,
                              usable_central=bool(ok and c['usable_central']), provisional=bool(ok and c['provisional']), origen='p50 medido de las anclas lo del run (NUNCA 74/111/119/147/202/1320)')
        return out_
    central, alta_central = central_de('cancel'), central_de('alta')
    dp = todas.get('d_post') or {}
    hold = todas.get('d_det_delete') or {}
    dd = d_det_real(seco, hold)
    out = dict(version=VERSION, sello_motor=SELLO_MOTOR, generado_utc=hoy.strftime('%Y-%m-%dT%H:%M:%SZ'), caminos_validados=sorted(validados), permite_previo=bool(permite_previo),
               reloj='t_envio/t_ack=local (chrony); ex=sello mercado libro5_ms; rx=recepcion local; formula C: t_arr_rx = t_dec_rx + D_post + L_alta_rx ; t_end_rx = t_trig_rx + D_det + L_cancel_rx',
               guardas=dict(camino_envio_ref=CAMINO_ENVIO_REF_V24, camino_envio_ref_nota=NOTA_REF_V24, caminos_validados=sorted(validados), edad_max_dias=EDAD_MAX_DIAS, chrony_max_ms=CHRONY_MAX_MS, btc_sin_firma_excluido=True, censura_max=0.10, nunca_central=list(BRAZOS_NUNCA_CENTRAL)),
               excluidos_btc_sin_firma=dict((k[1], v) for k, v in esp.items() if k[0] == 'excl_btc_sin_firma'),
               runs=runs, fuentes=sorted(fuentes, key=lambda z: (z['tipo'], z['fichero'])), por_moneda=por_moneda, todas_monedas_ledger=todas,
               D_post=dict(p50=dp.get('p50'), p90=dp.get('p90'), n=dp.get('n'), origen='ledger P1b: t_send - t_decision (decision -> envio del POST), todas las monedas, SOLO runs no provisionales', ack_runs_provisionales_excluidos=ack_excluidos),
               D_det_a_DELETE=dd,
               D_hold_programado_CONTAMINADO=dict(p50=hold.get('p50'), p90=hold.get('p90'), n=hold.get('n'), estado='NO_USAR_COMO_D: es el disparo programado del hold (t_send - t_trig_rx), no deteccion (ANEXO6 H2)'),
               L_alta_central=alta_central, L_cancel_central=central, brazos_L_cancel=BRAZOS_HEREDADOS,
               referencia_13nov_paquete_l=dict(informes=informe_13nov(paquete_dir), L1_principal_ms=34, L1_robusto_ms=47, L3a_ms=57, L3b_fallback_ms=59, origen='ANEXO_V2 §3 / ANEXO3 §0; canal de USUARIO, reloj ex(usuario); referencia/control de invarianza, NO se mezcla'),
               anexos=[dict(fichero=a, sha256=_sha_o_missing(DOCS + a)) for a in ANEXOS],
               codigo=dict(latencias_vigentes_py_sha256=sha256_fichero(os.path.abspath(__file__))))
    return out


def sello(d):
    x = dict(d)
    x.pop('sha256_contenido', None)
    return hashlib.sha256(json.dumps(x, sort_keys=True).encode()).hexdigest()


def escribe(d, out):
    d = dict(d)
    d['sha256_contenido'] = sello(d)
    tmp = out + '.tmp'
    with open(tmp, 'w') as f:
        json.dump(d, f, indent=1, sort_keys=True)
    os.replace(tmp, out)
    return d


class LatenciasInvalidas(RuntimeError):
    pass


def carga(path=JSON_VIGENTE):
    """Carga y VALIDA latencias_vigentes.json (sha del contenido; version). Fail-closed: LatenciasInvalidas si falta o no coincide."""
    try:
        d = json.load(open(path))
    except (OSError, ValueError) as e:
        raise LatenciasInvalidas(f'latencias_vigentes ilegible: {e}')
    if d.get('version') not in VERSIONES_ACEPTADAS or d.get('sha256_contenido') != sello(d):
        raise LatenciasInvalidas('latencias_vigentes: version o sha256_contenido no validos (fichero editado a mano?)')
    for tabla in ('L_cancel_central', 'L_alta_central'):                 # ANEXO6 §4: 74/111/119/147/202/1320 jamas son el central
        for coin, c in (d.get(tabla) or {}).items():
            for k in ('ex_ms', 'rx_ms'):
                if c.get(k) is not None and any(abs(float(c[k]) - x) < 0.5 for x in BRAZOS_NUNCA_CENTRAL):
                    raise LatenciasInvalidas(f'{tabla}[{coin}].{k}={c[k]} coincide con un brazo heredado/estres (nunca central)')
    return d


def _central(d, tabla, coin, solo_usable):
    c = d[tabla].get(coin) or {}
    if solo_usable and not c.get('usable_central', False):                # v1 (sin campo) => no usable: fail-closed
        return None
    return c.get('rx_ms')


def l_cancel_rx(d, coin, solo_usable=False):
    """L_cancel_rx central de `coin` (ms) o None si no medido (el consumidor decide: brazo 'no medido', nunca 0). solo_usable=True => None si PROVISIONAL (censura>10 % o envio previo): ANEXO6 §4 'inusable como central'."""
    return _central(d, 'L_cancel_central', coin, solo_usable)


def l_alta_rx(d, coin, solo_usable=False):
    return _central(d, 'L_alta_central', coin, solo_usable)


def escribe_version(d, directorio=VERSIONES_DIR, puntero=JSON_VIGENTE):
    """Versionado (ANEXO6 §4): `latencias_vigentes_<sha16>.json` escribe-una-vez (un fichero existente NO se toca; si el contenido difiere con el mismo nombre => error), archiva el puntero anterior por su sha
    y actualiza el puntero `latencias_vigentes.json` de forma atomica. Los consumidores citan `sha256_contenido`. -> (ruta_version, d_sellado)."""
    os.makedirs(directorio, exist_ok=True)
    try:                                                                  # archivar el vigente anterior (intocable) antes de sustituir el puntero
        ant = json.load(open(puntero)); nom = os.path.join(directorio, f"latencias_vigentes_{ant.get('sha256_contenido', 'sinsha')[:16]}.json")
        if not os.path.exists(nom):
            with open(nom + '.tmp', 'w') as f:
                json.dump(ant, f, indent=1, sort_keys=True)
            os.replace(nom + '.tmp', nom)
    except (OSError, ValueError):
        pass
    d = dict(d); d['sha256_contenido'] = sello(d)
    ruta = os.path.join(directorio, f"latencias_vigentes_{d['sha256_contenido'][:16]}.json")
    nuevo = json.dumps(d, indent=1, sort_keys=True)
    if os.path.exists(ruta):
        if open(ruta).read() != nuevo:
            raise LatenciasInvalidas(f'{ruta} ya existe con otro contenido (versiones intocables)')
    else:
        with open(ruta + '.tmp', 'w') as f:
            f.write(nuevo)
        os.replace(ruta + '.tmp', ruta)
    with open(puntero + '.tmp', 'w') as f:
        f.write(nuevo)
    os.replace(puntero + '.tmp', puntero)
    return ruta, d


def main(argv=None):
    ap = argparse.ArgumentParser(allow_abbrev=False)
    ap.add_argument('--ancla', action='append', required=True)
    ap.add_argument('--out', default=JSON_VIGENTE)
    ns = ap.parse_args(argv)
    d = escribe(construye(ns.ancla), ns.out)
    print('latencias_vigentes', ns.out, d['sha256_contenido'][:16])
    for c in MONEDAS:
        print(c, 'L_alta_rx', d['L_alta_central'][c], '| L_cancel', d['L_cancel_central'][c])
    print('D_post', d['D_post'], '| D_det_a_DELETE', d['D_det_a_DELETE'])
    return 0


if __name__ == '__main__':
    sys.exit(main())
