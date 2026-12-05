"""compara_comun_4dic.py -- piezas comunes de los comparadores de regresion (ronda 8, code-review): dif() de JSON con lista EXPLICITA de claves ignoradas (sin coincidencia por subcadena), conjuntos de ficheros simetricos A/B, y exigencia de >=1 ordenes_* y >=1 frec_DIA.json comparados (una raiz vacia no pasa por vacuidad)."""
import os, glob, re
# QUE SE COMPARA: todo el contenido de los ficheros *DIA* (ordenes_/deep_/status/hook/etc por sha o DataFrame.equals; *.json clave a clave, incluidos shas de CONTENIDO como pkl_sha16 y configuraciones de resultado).
# QUE SE IGNORA (procedencia, no resultado; lista EXPLICITA, sin subcadenas): (1) JSON, por nombre exacto de clave: tiempos de ejecucion (t_seg, segundos), fecha de generacion (fecha) y huellas del CODIGO que
# produjo la salida (sha_modulo, sha_fuente, muestras_sha, git_dev_bk*, sello_rf5_actual/sello_coincide/sello_paridad_lib_SELLO_FIRMADO), que difieren por diseno entre A y B (runner/modulo distinto); y, por RUTA exacta
# (indices de lista como [*]), huellas anidadas: sims/{origen,rapido,siml} y latencia_fuente[*]/sha16. NO se ignoran shas de CONTENIDO (pkl_sha16, clases_pkl_sha16). (2) ficheros enteros de procedencia por prefijo (marcadores de exclusion, f4_cfg_, f7_modulos_: rutas y shas de modulos).
IGNORAR_JSON = frozenset({'t_seg', 'segundos', 'fecha', 'sha_modulo', 'sha_fuente', 'muestras_sha', 'git_dev_bk', 'git_dev_bk_ficheros_rastreados_modificados', 'sello_rf5_actual', 'sello_coincide', 'sello_paridad_lib_SELLO_FIRMADO'})
IGNORAR_RUTAS = frozenset({'/sims/origen', '/sims/rapido', '/sims/siml', '/latencia_fuente[*]/sha16'})
IGNORAR_FICHEROS_PREFIJO = ('excl_modo_', 'f4_cfg_', 'f7_modulos_')
def dif(x, y, p='', ign=IGNORAR_JSON):
    if isinstance(x, dict) and isinstance(y, dict):
        for k in sorted(set(x) | set(y)):
            if k in ign or re.sub(r'\[\d+\]', '[*]', p + '/' + k) in IGNORAR_RUTAS: continue
            yield from dif(x.get(k), y.get(k), p + '/' + k, ign)
    elif isinstance(x, list) and isinstance(y, list) and len(x) == len(y):
        for i, (a, b) in enumerate(zip(x, y)): yield from dif(a, b, f'{p}[{i}]', ign)
    elif x != y: yield p
def conjunto(raiz, pats):
    raiz = raiz.rstrip('/') + '/'
    return {os.path.relpath(p, raiz) for q in pats for p in glob.glob(raiz + q) if not os.path.basename(p).startswith(IGNORAR_FICHEROS_PREFIJO)}
def valida_conjuntos(A, B, pats, ok, bad):
    """conjunto simetrico de ficheros A/B (sobre pats) y al menos un ordenes_* y un frec_* comparados OK; añade a bad."""
    sa, sb = conjunto(A, pats), conjunto(B, pats)
    if sa != sb: bad.append('conjuntos de ficheros distintos A-B: solo A %s; solo B %s' % (sorted(sa - sb)[:4], sorted(sb - sa)[:4]))
    if not any(x.startswith('ordenes_') for x in ok): bad.append('ningun ordenes_* comparado')
    if not any(x.startswith('frec_') for x in ok): bad.append('ningun frec_DIA.json comparado')
