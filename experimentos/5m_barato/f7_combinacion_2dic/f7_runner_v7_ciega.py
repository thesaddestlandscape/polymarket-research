#!/usr/bin/env python3
"""f7_runner_v7_ciega.py (engineer 3-Dic, cola ciega ENMIENDA2) -- ejecuta f7_runner_v7.py (G-1, SIN EDITAR) con 2 sustituciones exactas: (1) su guarda de dias >= 29-N pasa a admitir SOLO 29-N/30-N/1-Dic con FREC_PRECINTO=1 + K6R_SIN_DESENLACE=1 + FREC_FREEZE_V4_FILE existente + FREC_OUT_ROOT bajo precinto_29nov
+ sin F7_DEEP/F7_DEEP_V2; (2) en vez de f7_frec_k6r_v7.py ejecuta f7_frec_k6r_v7_ciega.py (m5 = NaN). Tras la sim anade a frec_DIA.json y f4_cfg_DIA.json el bloque `ciega` (sha256 de la cartera FREEZE, del wrapper, de la fuente modificada del runner y del frec, y de los originales) = clave de HECHO.
Fail-closed si cambia el sha del runner origen, si las anclas no aparecen exactamente 1 vez o si F7_CARTERA_SHA (del lanzador) != sha256 real de la cartera. Reproduccion: via run_f7_dia_ciega.sh (no se invoca suelto)."""
import os, sys, hashlib, glob, json, time
AQUI = os.path.dirname(os.path.abspath(__file__)); ORIG = os.path.join(AQUI, 'f7_runner_v7.py'); SHA16 = '65775941b33fa36e'; sys.path.insert(0, AQUI)
GUARDA = "if sys.argv[1] >= '2026-11-29':\n    raise SystemExit('F7: dias >= 29-N CIEGOS (prereg): rechazado')\n"
NUEVA = ("if sys.argv[1] not in ('2026-11-29', '2026-11-30', '2026-12-01') or os.environ.get('FREC_PRECINTO') != '1' or os.environ.get('K6R_SIN_DESENLACE') != '1' or os.environ.get('F7_DEEP') or os.environ.get('F7_DEEP_V2') "
         "or not os.path.isfile(os.environ.get('FREC_FREEZE_V4_FILE', '/nonexistente')) or not os.environ.get('FREC_OUT_ROOT', '').startswith('/root/polymarket-research-datalogs/precinto_29nov/'):\n"
         "    raise SystemExit('F7-CIEGA: solo 29-N/30-N/1-Dic con precinto + sin desenlace + FREEZE + salida en precinto (sin F7_DEEP): rechazado')\n")
RUNPY = "runpy.run_path(os.path.join(AQUI, 'f7_frec_k6r_v7.py'), run_name='__main__')"
RUNPY_NUEVO = "import f7_frec_k6r_v7_ciega as _FC; exec(compile(_FC.fuente(), os.path.join(AQUI, 'f7_frec_k6r_v7.py'), 'exec'), {'__name__': '__main__', '__file__': os.path.join(AQUI, 'f7_frec_k6r_v7.py')})"
def sha(b): return hashlib.sha256(b).hexdigest()
def fuente():
    raw = open(ORIG, 'rb').read()
    if sha(raw)[:16] != SHA16: raise SystemExit('f7_runner_v7.py cambio (sha): fail-closed')
    s = raw.decode()
    for old, new in ((GUARDA, NUEVA), (RUNPY, RUNPY_NUEVO)):
        if s.count(old) != 1: raise SystemExit(f'ancla {old[:40]!r} aparece {s.count(old)} veces (se exige 1): fail-closed')
        s = s.replace(old, new)
    return s
def hashes_codigo():
    """sha256 del codigo ACTUAL que ejecuta la ciega: wrapper, runner modificado, frec modificado (comparables con el bloque `ciega` de un frec ya escrito)."""
    import f7_frec_k6r_v7_ciega as _FC
    return dict(wrapper_sha256=sha(open(os.path.abspath(__file__), 'rb').read()), runner_modificado_sha256=sha(fuente().encode()), frec_modificado_sha256=sha(_FC.fuente().encode()))
def bloque(cartera_file, src_runner, src_frec):
    ch = sha(open(cartera_file, 'rb').read()); esp = os.environ.get('F7_CARTERA_SHA')
    if not esp: raise SystemExit('F7-CIEGA: falta F7_CARTERA_SHA (la fija el lanzador/run script): fail-closed')
    if esp != ch: raise SystemExit('F7-CIEGA: sha de la cartera != F7_CARTERA_SHA del lanzador: fail-closed')
    js = os.environ.get('F7_JOB_SHA')
    if not js: raise SystemExit('F7-CIEGA: falta F7_JOB_SHA (sha de la linea de job normalizada, la fija run_f7_dia_ciega.sh): fail-closed')
    return dict(cartera_sha=ch, job_sha256=js, **hashes_codigo(), runner_origen_sha256=sha(open(ORIG, 'rb').read()), frec_origen_sha256=sha(open(os.path.join(AQUI, 'f7_frec_k6r_v7.py'), 'rb').read()), m5='NaN (forzado)')
def anota(dia, modo, b, t0):
    """Estampa SOLO las carpetas escritas por ESTA corrida (frec_DIA.json con mtime >= t0): una carpeta vieja de otra corrida no recibe el bloque de la actual."""
    n = 0
    for d in glob.glob(os.path.join(os.environ['FREC_OUT_ROOT'], '*_' + modo)):
        pf = os.path.join(d, f'frec_{dia}.json')
        if not os.path.isfile(pf) or os.path.getmtime(pf) < t0: continue
        for fn in (f'frec_{dia}.json', f'f4_cfg_{dia}.json'):
            p = os.path.join(d, fn)
            if not os.path.isfile(p): continue
            j = json.load(open(p)); j['ciega'] = b; tmp = p + '.tmp'; json.dump(j, open(tmp, 'w'), indent=1, default=str); os.replace(tmp, p); n += 1
    if n < 2: raise SystemExit(f'F7-CIEGA: no se pudo anotar la cartera en frec/f4_cfg de esta corrida ({n}/2): fail-closed')
if __name__ == '__main__':
    src = fuente(); import f7_frec_k6r_v7_ciega as _FC; b = bloque(os.environ['FREC_FREEZE_V4_FILE'], src, _FC.fuente()); t0 = time.time() - 1.0
    exec(compile(src, ORIG, 'exec'), {'__name__': '__main__', '__file__': ORIG})
    anota(sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else 'inf'), b, t0)
