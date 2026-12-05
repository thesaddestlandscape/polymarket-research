#!/usr/bin/env python3
"""extrae_onchain_ext.py - re-extraccion/extension diaria de rellenos on-chain por marco (5min,15min,60min,240min,24h) REUTILIZANDO
extraer_onchain_15m.extraer() del repo (no se reescribe: se importa y se le inyecta un mapa de tokens robusto, ver tokmap.py).
Causa raiz del hueco 22-Oct: el mapa de tokens salia del m15_registro del dia, que quedo en .tmp truncado (extraer_registro_15m no captura
zlib.error en un maker_ms corrupto) -> 3.550 de ~7.000 tokens 5m -> m5_onchain_22 de 2 MB en vez de ~125 MB.
Uso: extrae_onchain_ext.py DIA [DIA ...] [--marcos 5min,15min,...] [--forzar]   (idempotente: solo rehace lo que falta o esta truncado)
Salida: volumen/{m5,m15}_onchain (existentes, 60 d por archivo_volumen), volumen/agentes_datos/mapa_infra/{m60,m240,m24h}_onchain (nuevos, retencion propia 60 d).
Manifest: datalogs/mapa_infra/runs/extract_<DIA>.json. Codigos de salida: 0 todo COMPLETE/ya existia; 3 algun PARTIAL/BLOCKED; 1 fallo."""
import sys, io, re, os, json, contextlib, statistics, argparse, datetime as dt
sys.path.insert(0, '/root/polymarket-research')
sys.path.insert(0, '/root/polymarket-research/experimentos/5m_barato/exp5bis_27nov')   # helper UNICO V1+V3 (5-Dic)
import cadena_norm as CN
from pathlib import Path
import infra_lib as L, tokmap as T
MARCOS = ['5min', '15min', '60min', '240min', '24h']
ESPERADO = {'5min': 6500, '15min': 2200, '24h': 48}   # tokens/dia observados 6.986-7.022 y 2.348-2.364 (18..21-Oct)  # 24h: 6 monedas x 2 tokens x 4 dias (k=-1..2); <48 = slug de gamma roto (17..22-Nov-2026 pasó en silencio)
FRAC_TRUNC = 0.6        # fichero 5m/15m < 60 % de la mediana de los 7 dias previos = truncado
def carpeta(m): return L.VOL / f'{L.PREF[m]}_onchain' if m in ('5min', '15min') else L.AGENT / 'mapa_infra' / f'{L.PREF[m]}_onchain'   # 5m/15m: carpetas existentes del volumen
LOCK_DIR = os.environ.get('EXTRAE_LOCK_DIR', '/tmp')      # solo tests
ESPERA_LOCK_S = 3600
def _lock_marco(m, espera=None):
    """Context manager: toma el MISMO flock que el cron de extraer_onchain_15m.py (/tmp/extraer_onchain_15m.lock, _5m.lock; los demas marcos, su propio fichero) con espera acotada (el cron usa flock -n y se salta si esta ocupado).
    Devuelve True si lo tiene, False si se agota la espera (el marco queda FAILED, sin tocar fichero ni evidencia)."""
    import fcntl, time
    @contextlib.contextmanager
    def cm():
        nombre = {'5min': '5m', '15min': '15m'}.get(m, m)
        f = open(os.path.join(LOCK_DIR, f'extraer_onchain_{nombre}.lock'), 'a')
        t0 = time.time(); got = False
        try:
            while True:
                try: fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB); got = True; break
                except OSError:
                    if time.time() - t0 >= (ESPERA_LOCK_S if espera is None else espera): break
                    time.sleep(2)
            yield got
        finally:
            if got: fcntl.flock(f, fcntl.LOCK_UN)
            f.close()
    return cm()

def destino(m, d): return carpeta(m) / f'{L.PREF[m]}_onchain_{d}.csv.gz'
def manifest_dia(d): return L.read_json(L.INFRA / 'runs' / f'extract_{d}.json', {})
def evidencia_v1v3(m, d):
    """True si el fichero extraido de (m, d) tiene su sidecar de evidencia (CN.evidencia_v1v3) con fuentes V1 Y V3 y tamano coincidente. Solo extrae_onchain_ext ESCRIBE el sidecar, y solo con el marco COMPLETE tras todas
    sus comprobaciones; extraer() (tambien el cron 03:55/04:10) solo lo BORRA justo antes de reescribir el fichero. Por eso el fichero que deja el cron no tiene evidencia y mapa_infra lo reextrae: esa DOBLE extraccion
    diaria es INTENCIONADA (mas simple y correcta). Sin sidecar = False."""
    return CN.evidencia_v1v3(destino(m, d))
def estado_previo(m, d):
    """None si falta; 'sin_v3' si dia >= 23-Nov y no hay sidecar de evidencia V1+V3 valido (ronda 6: V1 y V3 SIEMPRE obligatorias desde el 23-Nov, para detectar fallos del indexador); 'ok' si existe y plausible (un marco PARTIAL NO deja evidencia: se reintenta sin mas; diario.py solo recorre D-1..D-3, asi que como mucho son 3 intentos); 'truncado' si es <60 % de la mediana de los 7 dias previos (solo 5m/15m)."""
    f = destino(m, d)
    if not f.exists(): return None
    if CN.v3_requerida(d) and not evidencia_v1v3(m, d): return 'sin_v3'
    if m not in ('5min', '15min'): return 'ok'
    d0 = dt.date.fromisoformat(d); prev = []
    for k in range(1, 8):
        g = destino(m, (d0 - dt.timedelta(days=k)).isoformat())
        if g.exists(): prev.append(g.stat().st_size)
    if len(prev) >= 3 and f.stat().st_size < FRAC_TRUNC * statistics.median(prev): return 'truncado'
    return 'ok'
def retencion(m, dias=60):
    lim = (dt.date.today() - dt.timedelta(days=dias)).isoformat()
    if m in ('5min', '15min'): return           # las gestiona archivo_volumen.py
    for f in carpeta(m).glob('*.csv.gz'):
        r = re.search(r'(\d{4}-\d{2}-\d{2})', f.name)
        if r and r.group(1) < lim: f.unlink(); CN.borra_evidencia(f)      # el sidecar se va con su .csv.gz
    for sc in carpeta(m).glob('*' + CN.SIDECAR_SUFIJO):      # sidecars huerfanos (sin su .csv.gz) o mas viejos que lim
        r = re.search(r'(\d{4}-\d{2}-\d{2})', sc.name); base = sc.with_name(sc.name[:-len(CN.SIDECAR_SUFIJO)] + '.csv.gz')
        if not base.exists() or (r and r.group(1) < lim): sc.unlink()
BASE_CHAIN = None     # SOLO tests (apunta al ROOT del fixture). Produccion: None = resolvedor estandar de CN (datalogs, datalogs_auto, keep_onchain_v3, protegido, keep_ historico)
def fuentes_onchain(d):
    """[] si falta alguna version EXIGIDA (V1 siempre y V3 desde el 23-Nov: sin extraccion parcial marcada COMPLETE); si no, [V1 y V3] via CN.rutas(estricto=True), el UNICO resolvedor. Motivo de exigir ambas: detectar fallos del indexador (un fichero que falta es una alerta); NO es que algo siga en V1 (gamma da version v2 en todo)."""
    try: return [Path(p) for _, p in CN.rutas(d, base=BASE_CHAIN)]
    except FileNotFoundError: return []
def extrae_dia(d, marcos, forzar=False):
    import extraer_onchain_15m as EO
    srcs = fuentes_onchain(d)
    man = dict(dia=d, inicio=L.now(), marcos={}, fuente_onchain=[x.name for x in srcs], estado='RUNNING')
    previo = manifest_dia(d).get('marcos', {})      # ronda 6: los marcos NO procesados en esta pasada conservan su entrada (con su propia fuente), no se pierden
    if not srcs:
        man['marcos'] = dict(previo)      # ronda 7: BLOCKED conserva las entradas previas de cada marco
        man.update(estado='BLOCKED', motivo='sin onchain_fills V1/V3 (rotado, no generado o V3 obligatoria ausente)'); L.atomic_json(L.INFRA / 'runs' / f'extract_{d}.json', man); return man
    man['fuente_sha16'] = '+'.join(L.sha_file(x) for x in srcs); man['fuente_bytes'] = sum(x.stat().st_size for x in srcs)
    toks, info = T.tokens_dia(d, [m for m in marcos if m in ('5min', '15min', '60min')]); man['tokens_info'] = info
    gam = None
    for m in marcos:
        prev = estado_previo(m, d); r = dict(previo=prev)
        if prev == 'ok' and not forzar: r['estado'] = 'COMPLETE(ya existia)'; r['fuente_onchain'] = (L.read_json(CN.ruta_evidencia(destino(m, d)), {}) or {}).get('fuentes'); man['marcos'][m] = r; continue
        if m in ('240min', '24h'):
            if gam is None:
                try: gam, gmeta = T.gamma_dia(d); man['gamma'] = {k: v for k, v in gmeta.items() if k != 'tokens'}
                except Exception as e: gam = False; man['gamma_error'] = f'{type(e).__name__}: {e}'
            if gam is False: r['estado'] = 'BLOCKED'; r['motivo'] = 'gamma no disponible'; man['marcos'][m] = r; continue
            ids = {t for t, v in gam.items() if v[1] == m}
        else:
            ids = set(toks.get(m, {}))
        r['n_tokens'] = len(ids)
        if not ids: r['estado'] = 'BLOCKED'; r['motivo'] = 'mapa de tokens vacio (fail-closed)'; man['marcos'][m] = r; continue
        with _lock_marco(m) as _got:      # ronda 10: MISMO flock que el cron (extraer + comprobaciones + escribe_evidencia), por marco
            if not _got: r['estado'] = 'FAILED'; r['motivo'] = 'flock del cron ocupado (espera agotada)'; man['marcos'][m] = r; continue
            EO.DL = L.ROOT; EO.MARCO, EO.PREF, EO.OUT = m, L.PREF[m], carpeta(m); EO.tokens_15m = lambda dia, _i=ids: _i      # inyeccion del mapa
            carpeta(m).mkdir(parents=True, exist_ok=True)
            buf = io.StringIO()
            try:
                with contextlib.redirect_stdout(buf): ok_ex = EO.extraer(d, forzar=True, srcs=srcs)      # ronda 5: extraer() devuelve False si no escribe nada
            except Exception as e:
                r['estado'] = 'FAILED'; r['motivo'] = f'{type(e).__name__}: {e}'; man['marcos'][m] = r
                tmp = destino(m, d).with_suffix('.tmp')
                if tmp.exists(): tmp.unlink()
                continue
            out = buf.getvalue().strip(); r['extractor'] = out; mm = re.search(r'([\d,]+) filas -> ([\d,]+)', out)
            if ok_ex is False or not mm or not destino(m, d).exists(): r['estado'] = 'FAILED'; r['motivo'] = 'el extractor no genero fichero'; man['marcos'][m] = r; continue
            n_in, n_out = int(mm.group(1).replace(',', '')), int(mm.group(2).replace(',', ''))
            r.update(n_in=n_in, n_out=n_out, bytes=destino(m, d).stat().st_size, sha16=L.sha_file(destino(m, d)))
            # cobertura: filas leidas del on-chain vs mediana de los dias previos; tokens truncados -> PARTIAL
            hist = [x for x in (L.read_json(L.INFRA / 'runs' / f'extract_{(dt.date.fromisoformat(d) - dt.timedelta(days=k)).isoformat()}.json', {}).get('marcos', {}).get(m, {}).get('n_in') for k in range(1, 8)) if x]
            r['n_in_mediana_previos'] = statistics.median(hist) if len(hist) >= 3 else None
            if r['n_in_mediana_previos'] and n_in < 0.85 * r['n_in_mediana_previos']: r['estado'] = 'PARTIAL'; r['motivo'] = 'on-chain de origen con menos filas que lo habitual'
            elif m in ESPERADO and len(ids) < ESPERADO[m]: r['estado'] = 'PARTIAL'; r['motivo'] = f'mapa de tokens incompleto ({len(ids)} < {ESPERADO[m]} esperados)'
            elif m in toks and info['truncados']: r['estado'] = 'PARTIAL'; r['motivo'] = f"maker_ms corrupto(s) {info['truncados']}: mapa de tokens posiblemente incompleto"
            elif n_out == 0: r['estado'] = 'PARTIAL'; r['motivo'] = '0 filas de salida'
            else: r['estado'] = 'COMPLETE'
            if r['estado'] == 'COMPLETE':      # la evidencia la escribe SOLO esta herramienta, y solo con el marco COMPLETE tras TODAS sus comprobaciones (extraer() solo la BORRA justo antes de reescribir el fichero; PARTIAL no escribe)
                r['fuente_onchain'] = [x.name for x in srcs]
                if not CN.escribe_evidencia(destino(m, d), srcs, marco=m, n_out=n_out, bytes_validados=r['bytes']): r['estado'] = 'FAILED'; r['motivo'] = 'el fichero en disco no coincide con el validado (reescrito por otro proceso); sin evidencia'; r.pop('fuente_onchain', None)
            man['marcos'][m] = r
    for m in marcos: retencion(m)
    for m, e in previo.items(): man['marcos'].setdefault(m, e)      # conserva lo no procesado ahora
    man['fin'] = L.now()
    peor = [r['estado'] for r in man['marcos'].values()]
    man['estado'] = 'FAILED' if 'FAILED' in peor else ('PARTIAL' if any(s in ('PARTIAL', 'BLOCKED') for s in peor) else 'COMPLETE')
    L.atomic_json(L.INFRA / 'runs' / f'extract_{d}.json', man)
    return man
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('dias', nargs='+'); ap.add_argument('--marcos', default=','.join(MARCOS)); ap.add_argument('--forzar', action='store_true')
    a = ap.parse_args(); rc = 0
    for d in a.dias:
        m = extrae_dia(d, a.marcos.split(','), a.forzar)
        L.log(f"{d}: {m['estado']} " + ' '.join(f"{k}={v['estado']}({v.get('n_out','-')})" for k, v in m['marcos'].items()))
        rc = max(rc, {'COMPLETE': 0, 'PARTIAL': 3, 'BLOCKED': 3, 'FAILED': 1}.get(m['estado'], 1))
    sys.exit(rc)
