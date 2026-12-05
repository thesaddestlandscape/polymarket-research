#!/usr/bin/env python3
"""cadena_manifest_5dic.py (5-Dic, ronda 19). Tres subcomandos; el manifest es REGISTRO, no puerta (no hay reanudacion).
  camplio DIR       la cadena C AMPLIO esta COMPLETA por CONTENIDO (DIR/run_manifest.json estado COMPLETE, aditivas_P2 COMPLETE, cada bloque con hechos==esperados>0 y sin fallidos, FIN_C_AMPLIO empieza por COMPLETE):
                    rc 0 si si; rc 1 si aun no; rc 3 SOLO si el contenido dice explicitamente FAILED (ilegible/ausente = rc 1: se sigue esperando). La marca FIN_CADENA (un touch) NO cuenta.
  compara-huellas A B   imprime los ficheros cuyo sha256 difiere entre dos listas `sha256sum` (o que estan en una sola); rc 0 iguales, 1 difieren, 2 ilegibles.
  run-manifest OUT --paso-tsv F ...   escribe el run_manifest.json del orquestador (job, parametros, fechas, estado, motivo, pasos, cobertura, huellas inicio/fin y ficheros cambiados).
                    Con --registro (al final): sello de latencias LVA.sello() (si da ERROR se registra el ERROR) y sha de --calldata. Solo registro."""
import sys, os, json, hashlib, time, argparse, subprocess

VERSION = 'cadena5dic-3'
X = '/root/polymarket-research/experimentos/5m_barato'
BKE = '/root/polymarket-research-dev-bk-f4/experimentos/5m_barato/b_k_ejecutor'; BKE0 = '/root/polymarket-research-dev-bk/experimentos/5m_barato/b_k_ejecutor'
# rutas de import para LVA.sello() (las mismas que ponen los runners con sys.path)
RUTAS = [X + '/exp5bis_27nov', X + '/capacidad_b_27nov', BKE, BKE0, '/root/polymarket-research-dev/misiones/5m_barato/sonda1/p2/escalera_B', '/root/polymarket-research-dev-bk', '/root/polymarket-research-dev-bk-f4']


def sig(p):
    try:
        return hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]
    except OSError:
        return 'MISSING'


def sello_latencias(rutas):
    """LVA.sello() en un subproceso aislado (-I); 'ERROR: ...' si no se puede (solo registro)."""
    cod = 'import sys; sys.path[:0] = %r; import lv_a_siml as L; print(L.sello())' % (rutas,)
    try:
        r = subprocess.run([sys.executable, '-I', '-B', '-c', cod], capture_output=True, text=True, timeout=300)
        return r.stdout.strip().splitlines()[-1] if r.returncode == 0 and r.stdout.strip() else 'ERROR: ' + (r.stderr.strip().splitlines() or ['sin salida'])[-1][:200]
    except Exception as ex:
        return f'ERROR: {type(ex).__name__}'


def leer_huella(p):
    try:
        d = {}
        for ln in open(p):
            if ln.strip():
                h, _, f = ln.rstrip('\n').partition('  '); d[f] = h
        return d
    except OSError:
        return None


def compara_huellas(argv):
    a, b = leer_huella(argv[0]), leer_huella(argv[1])
    if a is None or b is None:
        print('huella ilegible', file=sys.stderr); return 2
    dif = sorted(f for f in set(a) | set(b) if a.get(f) != b.get(f))
    for f in dif:
        print(f)
    return 1 if dif else 0


def run_manifest(argv):
    rp = argparse.ArgumentParser()
    rp.add_argument('out'); rp.add_argument('--paso-tsv'); rp.add_argument('--estado'); rp.add_argument('--inicio'); rp.add_argument('--fin', default='')
    rp.add_argument('--job'); rp.add_argument('--dias', default=''); rp.add_argument('--params', default=''); rp.add_argument('--repro', default=''); rp.add_argument('--pid', default='')
    rp.add_argument('--registro', action='store_true'); rp.add_argument('--calldata', default=''); rp.add_argument('--huellas', default=''); rp.add_argument('--motivo', default='')
    r = rp.parse_args(argv)
    pasos = []
    if r.paso_tsv and os.path.exists(r.paso_tsv):
        for ln in open(r.paso_tsv):
            x = ln.rstrip('\n').split('\t')
            if len(x) >= 2:
                pasos.append(dict(paso=x[0], estado=x[1], detalle=x[2] if len(x) > 2 else ''))
    cnt = {}
    for p_ in pasos:
        cnt[p_['estado']] = cnt.get(p_['estado'], 0) + 1
    j = dict(version=VERSION, job=r.job, estado=r.estado, motivo=r.motivo, inicio=r.inicio, fin=r.fin, pid=r.pid, dias_previstos=r.dias.split(), parametros=r.params,
             pasos=pasos, cobertura_pasos=cnt, reproducir=r.repro, t=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
    if r.huellas:
        hu = {}
        for k in ('entradas', 'codigo'):
            ini, fin, cam = (leer_huella(f'{r.huellas}/{k}_inicio.sha256'), leer_huella(f'{r.huellas}/{k}_fin.sha256'), f'{r.huellas}/{k}_cambiados.txt')
            hu[k] = dict(n_ficheros_inicio=None if ini is None else len(ini), n_ficheros_fin=None if fin is None else len(fin), cambiados=[l.strip() for l in open(cam) if l.strip()] if os.path.exists(cam) else None)
        j['huellas'] = hu
    if r.registro:
        j['sello_latencias_LVA'] = sello_latencias(RUTAS); j['calldata_json_sha256'] = sig(r.calldata)
    os.makedirs(os.path.dirname(os.path.abspath(r.out)), exist_ok=True)
    tmp = f'{r.out}.tmp{os.getpid()}'
    json.dump(j, open(tmp, 'w'), indent=1, sort_keys=True)
    os.replace(tmp, r.out)
    return 0


def camplio(P):
    j, fin, err = None, [], []
    try:
        j = json.load(open(f'{P}/run_manifest.json'))
        assert isinstance(j, dict) and j.get('job') == 'C_AMPLIO'
    except Exception as ex:
        j = None; err.append(f'run_manifest.json ausente/ilegible ({type(ex).__name__})')
    try:
        fin = open(f'{P}/FIN_C_AMPLIO').read().split()
    except Exception as ex:
        err.append(f'FIN_C_AMPLIO ausente/ilegible ({type(ex).__name__})')
    if (j is not None and j.get('estado') == 'FAILED') or (fin and fin[0] == 'FAILED'):
        print('C AMPLIO FAILED (el contenido lo dice explicitamente)'); return 3
    if j is None or err:
        print('; '.join(err) + ' -> sigo esperando'); return 1       # error de lectura/parseo NO es FAILED
    mal = []
    if j.get('estado') != 'COMPLETE':
        mal.append(f"estado {j.get('estado')}")
    if not fin or fin[0] != 'COMPLETE':
        mal.append(f"FIN_C_AMPLIO {fin[:1]}")
    if j.get('aditivas_P2') != 'COMPLETE':
        mal.append(f"aditivas_P2 {j.get('aditivas_P2')}")
    nb = 0
    for b, v in (j.get('bloques') or {}).items():
        if 'esperados' not in v:
            continue                       # bloque no generado (p. ej. INF: NO_GENERADO)
        nb += 1
        if not (v['esperados'] > 0 and v.get('hechos') == v['esperados'] and not v.get('fallidos')):
            mal.append(f"bloque {b}: {v.get('hechos')}/{v.get('esperados')} fallidos={len(v.get('fallidos') or [])}")
    if nb == 0:
        mal.append('ningun bloque con esperados')
    if mal:
        print('; '.join(mal)); return 1
    return 0


def main(argv):
    if argv and argv[0] == 'run-manifest':
        return run_manifest(argv[1:])
    if len(argv) == 2 and argv[0] == 'camplio':
        return camplio(argv[1])
    if len(argv) == 3 and argv[0] == 'compara-huellas':
        return compara_huellas(argv[1:])
    print('uso: camplio DIR | compara-huellas A B | run-manifest OUT ...'); return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
