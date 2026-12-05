#!/usr/bin/env python3
"""cadena_norm.py (5-Dic, OK Javi 'solucionarlo integro'). UNICO punto para LEER filas on-chain V1+V3 YA NORMALIZADAS. Complementa cadena_v2v3.py (que esta en HASHES_rf5_adenda_v2v3.txt: NO se edita).
Normalizacion: en V3 (ExchangeV3 0xe3333700...) el taker de la fila del TOMADOR es el exchange V3; se reescribe al EX de V1 (0xe1111800...) para que todo lector que filtre `taker==EX` / `taker!=EX` (b2.py, fills_makers, A3...) funcione igual en V1 y V3. Misma regla que cinta_v2v3_29nov.py / forward_a3_cancel.py.
V1 y V3 no solapan por tx (medido 04-Dic: 0 tx comunes), asi que concatenar no duplica. Solo ficheros del dia EXACTO (`onchain_fills_D.csv.gz`, nunca `_parcial`).
Uso python: import cadena_norm as CN;  for ch in CN.iter_chunks(d, usecols=[...]): ...   |  df = CN.leer(d, usecols=[...], filtro=lambda c: c[c.tipo == 'F'])
Uso shell:  python3 cadena_norm.py xok FICHERO_x  -> exit 0 si x_D.csv.gz tiene >=1000 filas (criterio unico), 1 si no
Uso shell:  python3 -I cadena_norm.py rutas DIA   -> una ruta por linea (V1 luego V3; exit 2 si falta alguna obligatoria)
Fail-loud: dia >= 23-Nov sin V3 -> FileNotFoundError (cadena_v2v3.rutas_cadena). Dias antiguos: fallback a keep_onchain_re_as_b/ (V1 historica)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cadena_v2v3 as CV

EX_V1 = '0xe111180000d2663c0091e4f400237545b87b996b'
EX_V3 = '0xe3333700ca9d93003f00f0f71f8515005f6c00aa'
KEEP_V1 = (CV.BASE + 'keep_onchain_re_as_b/', '/mnt/HC_Volume_106538179/mover_09nov/keep_onchain_re_as_b/')
DTYPES = {'token_id': str, 'maker': str, 'taker': str, 'tx': str, 'order_hash': str}


X_MIN_FILAS = 1000


def x_con_filas(path, n=X_MIN_FILAS):
    """UNICO criterio de 'x_D.csv.gz (filas x de Binance) valido': existe, es gzip legible y tiene >= n filas (un gz vacio pesa 20 bytes y pasa `[ -s ]`: x_2026-12-03, 5-Dic).
    Lo usan forward_a3_prep.sh (publicar/regenerar), forward_a3_cancel.find_x y backfill_dec2.sh (via CLI `xok`). Cualquier error de lectura -> False."""
    import gzip, zlib
    try:
        k = 0
        with gzip.open(path, 'rb') as f:      # lectura COMPLETA (un x pesa ~20-90 MB gz, ~1 s): valida tambien el CRC final, no solo las primeras n filas
            for _ in f: k += 1
        return k >= n
    except (OSError, EOFError, zlib.error):      # gz truncado/corrupto: OSError (BadGzipFile), EOFError o zlib.error segun el punto del daño
        return False
    return False


SIDECAR_SUFIJO = '.fuentes.json'


def ruta_evidencia(dst):
    """Sidecar de evidencia junto al fichero extraido (m5/m15/m60/m240/m24h_onchain_D.csv.gz -> ..._D.fuentes.json)."""
    n = os.path.basename(str(dst)); n = n[:-len('.csv.gz')] if n.endswith('.csv.gz') else n
    return os.path.join(os.path.dirname(str(dst)), n + SIDECAR_SUFIJO)


def escribe_evidencia(dst, srcs, marco=None, n_out=None, bytes_validados=None):
    """UNICO formato de evidencia 'este fichero se extrajo con estas fuentes'. SOLO extrae_onchain_ext (mapa_infra) la ESCRIBE, y solo cuando el marco termina COMPLETE tras todas sus comprobaciones; extraer() solo la
    BORRA justo antes de reescribir el fichero (la doble extraccion diaria, cron + mapa_infra, es INTENCIONADA). Atomico; guarda los NOMBRES de las fuentes y el tamano del fichero (si lo reescribe otro proceso,
    el tamano deja de coincidir y la evidencia caduca). `bytes_validados` = tamano del fichero que el llamador comprobo: si el de disco difiere (otro proceso lo reescribio) NO escribe y
    devuelve False (fail-closed); None = solo para tests/compatibilidad. Devuelve True si escribio."""
    import json, datetime as dt
    p = ruta_evidencia(dst); tmp = p + '.tmp'
    n = os.stat(str(dst)).st_size
    if bytes_validados is not None and n != bytes_validados: return False
    with open(tmp, 'w') as f:
        json.dump(dict(fuentes=[os.path.basename(str(x)) for x in srcs], bytes=n, marco=marco, n_out=n_out, escrito=dt.datetime.now(dt.timezone.utc).isoformat()), f)
    os.replace(tmp, p)
    return True


def borra_evidencia(dst):
    try: os.unlink(ruta_evidencia(dst))
    except FileNotFoundError: pass


def evidencia_v1v3(dst):
    """True si el sidecar de `dst` existe, es valido, coincide en tamano con el fichero y lista fuentes V1 (onchain_fills_D) Y V3 (onchain_fills_v3_D). Cualquier otra cosa = False (fail-closed)."""
    import json
    try:
        e = json.load(open(ruta_evidencia(dst))); fu = e['fuentes']
        return e['bytes'] == os.stat(str(dst)).st_size and any('_v3_' in x for x in fu) and any('_v3_' not in x for x in fu)
    except (OSError, ValueError, KeyError, TypeError):
        return False


def _buscar(dia, base):
    """Solo `.csv.gz`: los unicos productores (fetch_polymarket_fills_onchain.py y _v3.py) escriben gzip, y no existe ningun onchain_fills*.csv sin comprimir en datalogs/volumen/protegido (verificado 5-Dic). Si algun productor nuevo escribe .csv, anadirlo AQUI."""
    if base is None: d1, d3 = CV.V2_DIRS + tuple(x for x in KEEP_V1 if x not in CV.V2_DIRS), CV.V3_DIRS
    else: d1 = d3 = (str(base).rstrip('/') + '/',)
    return CV._primero(d1, f'onchain_fills_{dia}.csv.gz'), CV._primero(d3, f'onchain_fills_v3_{dia}.csv.gz')


def rutas(dia, base=None, estricto=True):
    """-> [('v2'|'v3', ruta)] (v2 = V1 del contrato 0xe111..., nombre historico de cadena_v2v3). UNICO resolvedor de ficheros on-chain crudos.
    base=None: rutas estandar (datalogs, volumen, protegido, keep_ para V1 historica); base=DIR: solo ese directorio (tests/reprocesos). Solo el nombre EXACTO del dia (nunca `_parcial`).
    estricto=True: FileNotFoundError si falta la V3 (dia >= 23-Nov), la V1 (SIEMPRE obligatoria, ronda 5) o no hay ninguna. estricto=False: lo que exista (p.ej. dia+1 aun incompleto)."""
    p1, p3 = _buscar(dia, base); r = []
    if p1: r.append(('v2', p1))
    if p3: r.append(('v3', p3))
    if estricto:
        if v3_requerida(dia) and not p3: raise FileNotFoundError(f'sin onchain_fills_v3_{dia} (dia >= {min(CV.V3_DESDE.values())}: la cadena V3 es obligatoria; V1 {"presente" if p1 else "ausente"})')
        if v1_requerida(dia) and not p1: raise FileNotFoundError(f'sin onchain_fills_{dia}')
        if not r: raise FileNotFoundError(f'sin onchain_fills ni onchain_fills_v3 de {dia}')
    return r


def normaliza_taker(df):
    """V3: taker==EX_V3 -> EX_V1 (case-insensitive). No-op si no hay filas V3 / columna taker."""
    if 'taker' not in df.columns or not len(df): return df
    t = df.taker
    return df.assign(taker=t.where(t.str.lower() != EX_V3, EX_V1))


def norm_taker_str(t):
    """Version escalar (lectores csv.DictReader): taker V3 -> EX_V1; el resto igual (conserva el tipo/capitalizacion recibidos)."""
    return EX_V1 if isinstance(t, str) and t.lower() == EX_V3 else t


def v3_requerida(dia):
    """True si la cadena V3 es obligatoria para `dia` (misma regla que cadena_v2v3.rutas_cadena)."""
    return dia >= min(CV.V3_DESDE.values())


def v1_requerida(dia):
    """SIEMPRE True: V1 y V3 son obligatorias desde el 23-Nov (V1 tambien antes, como siempre). El motivo es DETECTAR FALLOS DEL INDEXADOR (un fichero que falta es una alerta, FileNotFoundError / falta_v1
    del vigia), no que algo siga en V1: gamma da version v2 en todos los mercados 5m/15m (5-Dic) y V1 no trae filas F de sus tokens. Ignora CV.V1_OPCIONAL_DESDE."""
    return True


def iter_chunks(dia, usecols=None, chunksize=300000, con_ver=False, rutas_=None):
    """Chunks (DataFrame) de V1 y V3 con taker normalizado. `usecols` debe incluir 'taker' si se quiere normalizar (si no, se devuelven tal cual). con_ver=True anade columna 'ver' ('v2'=V1,'v3')."""
    import pandas as pd
    for ver, p in (rutas_ if rutas_ is not None else rutas(dia)):
        dt = {k: v for k, v in DTYPES.items() if usecols is None or k in usecols}
        for ch in pd.read_csv(p, usecols=usecols, dtype=dt, chunksize=chunksize):
            ch = normaliza_taker(ch)
            yield ch.assign(ver=ver) if con_ver else ch


def leer(dia, usecols=None, filtro=None, **kw):
    import pandas as pd
    out = []
    for ch in iter_chunks(dia, usecols=usecols, **kw):
        if filtro is not None: ch = filtro(ch)
        if len(ch): out.append(ch)
    return pd.concat(out, ignore_index=True) if out else pd.DataFrame(columns=usecols or [])


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == 'rutas':
        try:
            for v, p in rutas(sys.argv[2]): print(p)
        except FileNotFoundError as e:
            print(f'BLOCKED: {e}', file=sys.stderr); sys.exit(2)
    elif len(sys.argv) == 3 and sys.argv[1] == 'xok':
        sys.exit(0 if x_con_filas(sys.argv[2]) else 1)
    else:
        print(__doc__); sys.exit(1)
