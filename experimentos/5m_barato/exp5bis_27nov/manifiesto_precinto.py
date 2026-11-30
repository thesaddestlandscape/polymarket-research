#!/usr/bin/env python3
"""manifiesto_precinto.py (30-Nov, engineer) -- manifest sha256 por fichero/dia del PRECINTO de dias >=29-N (prereg B-DEC-K6V2-30NOV-v3 §5 / RT 5c).
Uso:  manifiesto_precinto.py escribe DIA [--precinto DIR] [--out DIR]   -> MANIFEST_DIA.json (sha256+bytes+mtime de TODOS los ficheros del dia bajo el precinto; cadena con el manifest previo)
      manifiesto_precinto.py verifica DIA [...]                         -> exit 0 si todos los sha coinciden con el manifest (y la cadena); exit 1 con la lista de diferencias (el evaluador de confirmacion ABORTA)
NO interpreta el contenido de ningun fichero (solo bytes): nadie lee desenlaces. Un fichero pertenece al dia si su nombre contiene _DIA. Escritura atomica (tmp+replace). Un manifest ya escrito NO se reescribe (inmutable): re-escribir exige borrar a mano y queda la cadena rota => verifica falla."""
import hashlib, json, os, re, sys, time
PRECINTO = '/root/polymarket-research-datalogs/precinto_29nov'
OUTDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'precinto_manifests')
PRIMER_DIA = '2026-11-29'


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def ficheros_dia(dia, precinto=PRECINTO):
    out = []
    for r, _, fs in os.walk(precinto):
        for n in sorted(fs):
            if '.tmp' in n or not re.search(r'(?<![0-9])' + re.escape(dia) + r'(?![0-9])', n): continue
            out.append(os.path.join(r, n))
    return sorted(out)


def previo(dia, out=OUTDIR, prefijo='MANIFEST'):
    from datetime import date, timedelta
    d = date.fromisoformat(dia) - timedelta(1); p = os.path.join(out, f'{prefijo}_{d.isoformat()}.json')
    return (p, sha(p)) if os.path.exists(p) else (None, None)


def escribe(dia, precinto=PRECINTO, out=OUTDIR, prefijo='MANIFEST'):
    os.makedirs(out, exist_ok=True); dest = os.path.join(out, f'{prefijo}_{dia}.json')
    if os.path.exists(dest): raise SystemExit(f'BLOCKED: {dest} ya existe (inmutable)')
    fs = ficheros_dia(dia, precinto)
    if not fs: raise SystemExit(f'BLOCKED: sin ficheros del dia {dia} en {precinto}')
    pp, ps = previo(dia, out, prefijo)
    if dia > PRIMER_DIA and pp is None: print(f'AVISO: sin manifest previo ({dia}): cadena con hueco', file=sys.stderr)
    m = dict(job='manifiesto_precinto', prefijo=prefijo, dia=dia, generado_utc=time.strftime('%FT%TZ', time.gmtime()), precinto=precinto, codigo_sha256=sha(os.path.abspath(__file__)),
             manifest_previo=os.path.basename(pp) if pp else None, manifest_previo_sha256=ps,
             ficheros=[dict(f=os.path.relpath(f, precinto), bytes=os.path.getsize(f), sha256=sha(f), mtime=int(os.path.getmtime(f))) for f in fs])
    tmp = dest + '.tmp'; json.dump(m, open(tmp, 'w'), indent=1); os.replace(tmp, dest); print('OK', dest, len(fs), 'ficheros'); return dest


def verifica(dia, precinto=PRECINTO, out=OUTDIR, prefijo='MANIFEST'):
    dest = os.path.join(out, f'{prefijo}_{dia}.json'); dif = []
    if not os.path.exists(dest): return [f'sin manifest {dest}']
    m = json.load(open(dest)); res = {x['f']: x for x in m['ficheros']}
    for f in ficheros_dia(dia, precinto):
        r = os.path.relpath(f, precinto)
        if r not in res: dif.append(f'fichero nuevo no en manifest: {r}'); continue
        if sha(f) != res[r]['sha256']: dif.append(f'sha distinto: {r}')
    for r in res:
        if not os.path.exists(os.path.join(precinto, r)): dif.append(f'falta fichero: {r}')
    pp, ps = previo(dia, out, prefijo)
    if m.get('manifest_previo_sha256') != ps: dif.append('cadena rota: sha del manifest previo distinto')
    return dif


PIPE = '/mnt/HC_Volume_106538179/precinto_pipe_29nov'
RAICES = ((PRECINTO, 'MANIFEST'), (PIPE, 'MANIFEST_PIPE'))      # sa_ms2 (extraccion diaria) y PIPE (cinta, r5, calldata, clases, sims ciegas): cada raiz con su manifest y su cadena


def verifica_raices(dia, raices=RAICES, out=OUTDIR):
    """Verifica TODAS las raices del precinto del dia (cada una contra su manifest). Un manifest/raiz que falte => diferencia (missing != OK). -> lista de diferencias etiquetadas por raiz."""
    dif = []
    for precinto, pref in raices:
        dif += [f'[{pref}] {x}' for x in verifica(dia, precinto, out, pref)]
    return dif


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in ('escribe', 'verifica', 'verifica-todo'): raise SystemExit(__doc__)
    kw = {}
    for i, x in enumerate(a):
        if x == '--precinto': kw['precinto'] = a[i + 1]
        if x == '--out': kw['out'] = a[i + 1]
        if x == '--prefijo': kw['prefijo'] = a[i + 1]
    if a[0] == 'escribe': escribe(a[1], **kw)
    elif a[0] == 'verifica-todo':
        d = verifica_raices(a[1], **({'out': kw['out']} if 'out' in kw else {})); print('\n'.join(d) if d else 'OK verificado (2 raices)'); raise SystemExit(1 if d else 0)
    else:
        d = verifica(a[1], **kw); print('\n'.join(d) if d else 'OK verificado'); raise SystemExit(1 if d else 0)
