#!/usr/bin/env python3
"""f7_camplio.py (engineer 3-Dic ~23Z) -- utilidades de la cola C AMPLIO (lanza_camplio_3dic.sh). Stdlib + f7_bc. Solo simulacion: 0 ordenes, 0 red. No edita nada sellado.
Subcomandos: sella | verifica | cola BLOQUE | canario-compara | s1-pendientes | s1-celdas COIN DIA | lista-ok | estado ESTADO [motivo]
Rutas sustituibles SOLO con F7_CAMPLIO_TEST=1: CA_P (carpeta c_amplio), CA_Z (f4/f7), CA_MOTOR (f4/motor), CA_SELLO."""
import glob
import hashlib
import json
import os
import sys
from datetime import datetime, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
TEST = os.environ.get('F7_CAMPLIO_TEST') == '1'


def _r(k, v):
    return os.environ[k] if TEST and os.environ.get(k) else v


Z = _r('CA_Z', '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7')
P = _r('CA_P', Z + '/c_amplio_3dic')
MOTOR = _r('CA_MOTOR', '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/motor')
SELLO = _r('CA_SELLO', Z + '/SELLO_C_AMPLIO_3dic.json')
RUN = P + '/estado'
COLA = P + '/C_AMPLIO_COLA_3dic.json'
LISTA = P + '/C_AMPLIO_LISTA_FINAL_3dic.json'
COLA_SHA = '1c3c0c52cf4c2c6cc2115e76653724c6e1c14a576b0df1c96b1928ca5d46488a'
DIAS = ('2026-11-16', '2026-11-17', '2026-11-25', '2026-11-26', '2026-11-27', '2026-11-28')
BLOQUES = ('CANARIO', 'S1', 'E1', 'E2', 'INF')
CODIGO = ('f7_camplio.py', 'lanza_camplio_3dic.sh', 'f7_orq_v2.py', 'f7_ventana.py', 'f7_guarda_y_exec.sh', 'run_f7_dia_v3.sh', 'f7_runner_v7.py', 'f7_frec_k6r_v7.py', 'f7_modulos_g1.py',
          'f7_porm.py', 'f7_banda_ejec.py', 'f7_bc.py', 'f7_cribado.py', 'f7_agrega.py', 'f7_agrega_v2.py', 'f7_agrega_moneda.py', 'f7_g1_sello.py')
DATOS = ('C_AMPLIO_COLA_3dic.json', 'c_amplio_genera_3dic.py', 'C_AMPLIO_DISENO_3dic.md')
FIN_SOL = 'B_W1_K6R_on_G250h1000_W0_c8_ninguno_G0_dup0'
CANARIO = 'CANARIO_CAMPLIO_SOL'
COMPARA = ('ordenes_*_base_{d}.pkl', 'status_motor_{d}.pkl', 'hook_eventos_{d}.pkl', 'frec_eventos_{d}.pkl', 'need42_{d}.json')


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def utc():
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def atomico(p, txt):
    open(p + '.tmp', 'w').write(txt)
    os.replace(p + '.tmp', p)


class Falla(SystemExit):
    pass


def falla(m):
    print('C_AMPLIO fail-closed: ' + m, file=sys.stderr)
    raise Falla(3)


def lee_cola():
    if sha(COLA) != COLA_SHA:
        falla('C_AMPLIO_COLA_3dic.json no tiene el sha256 del preregistro')
    return json.load(open(COLA))


def hashes():
    j = lee_cola()
    fu = {p: h for k in ('agg_DISENO', 'aggB_DISENO') for p, h in j['fuentes'][k].items()}
    for p, h in fu.items():
        if sha(p) != h:
            falla(f'fuente DISENO cambiada respecto al preregistro: {p}')
    if sha(P + '/c_amplio_genera_3dic.py') != j['fuentes']['generador']:
        falla('generador distinto del que escribio la cola')
    return dict(codigo={n: sha(os.path.join(AQUI, n)) for n in CODIGO}, datos={n: sha(os.path.join(P, n)) for n in DATOS}, fuentes=fu)


def sella():
    if os.path.exists(SELLO):
        falla('ya existe SELLO_C_AMPLIO (re-sellar: borrar a mano con motivo)')
    d = dict(tipo='SELLO_C_AMPLIO_3dic', sellado=utc(), **hashes())
    atomico(SELLO, json.dumps(d, indent=1))
    atomico(SELLO + '.sha256', sha(SELLO) + '  ' + os.path.basename(SELLO) + '\n')


def verifica():
    try:
        if open(SELLO + '.sha256').read().split()[0] != sha(SELLO):
            falla('sello cambiado tras sellarse')
        d = json.load(open(SELLO))
        h = hashes()
    except (OSError, ValueError, KeyError) as e:
        falla(f'sello no verificable ({type(e).__name__}: {e})')
    for k in ('codigo', 'datos', 'fuentes'):
        if d[k] != h[k]:
            falla(f'{k} cambio tras el sello: {sorted(n for n in set(d[k]) | set(h[k]) if d[k].get(n) != h[k].get(n))}')


def salidas(celda, dia, nombre):
    return glob.glob(f'{MOTOR}/{celda}/*_inf/' + nombre.format(d=dia))


def previa_sin_modulos(celda, dia):
    """Dia-sim ya hecho por un runner <= v6 (frec sin f7_modulos): relanzarlo con v3/v7 lo SOBRESCRIBIRIA. Se excluye de la cola (G-1: v6 == v7 en bytes)."""
    return any(os.path.getsize(f) > 0 and not os.path.exists(os.path.join(os.path.dirname(f), f'f7_modulos_{dia}.json')) for f in salidas(celda, dia, 'frec_{d}.json'))


def lista():
    if open(LISTA + '.sha256').read().split()[0] != sha(LISTA):
        falla('LISTA_FINAL no coincide con su sha256')
    j = json.load(open(LISTA))
    if j['cola_sellada_sha256'] != COLA_SHA:
        falla('LISTA_FINAL generada sobre otra cola')
    return j


def lineas_bloque(b):
    if b == 'CANARIO':
        base = [l for l in lineas_ref_b() if l.split()[0] == FIN_SOL and l.split()[1] == DIAS[0]]
        if len(base) != 1:
            falla('no encuentro la linea DISENO unica del finalista SOL 16-N para el canario')
        return [' '.join([CANARIO] + base[0].split()[1:])]
    if b == 'S1':
        return lee_cola()['cola']['S1_DEV']
    return lista()['cola'][{'E1': 'E1_EVAL', 'E2': 'E2_EVAL', 'INF': 'INF'}[b]]


def lineas_ref_b():
    return [' '.join(l.split()) for l in open(Z + '/tanda2/TOTAL/B/cola_B.txt') if l.strip() and not l.startswith('#')]


def cola(b):
    """Escribe estado/cola_<b>.txt (determinista; si existe y difiere => fail-closed). Excluye y declara lo ya hecho sin modulos."""
    os.makedirs(RUN, exist_ok=True)
    L, ya, vistos = [], [], set()
    for l in lineas_bloque(b):
        t = l.split()
        if t[1] not in DIAS:
            falla(f'dia fuera de DEV/EVAL (precinto): {l}')
        if (t[0], t[1]) in vistos:
            falla(f'(celda,dia) duplicado en {b}: {t[0]} {t[1]}')
        vistos.add((t[0], t[1]))
        (ya if previa_sin_modulos(t[0], t[1]) else L).append(l)
    p, txt = f'{RUN}/cola_{b}.txt', ''.join(x + '\n' for x in L)
    if os.path.exists(p) and open(p).read() != txt:
        falla(f'{p} existe y difiere de la cola derivada ahora (no se mezcla)')
    atomico(p, txt)
    atomico(f'{RUN}/ya_hechas_v6_{b}.txt', ''.join(x + '\n' for x in ya))
    print(len(L))


def canario_compara():
    d, res, ok = DIAS[0], {}, True
    for pat in COMPARA:
        a, c = salidas(FIN_SOL, d, pat), salidas(CANARIO, d, pat)
        r = dict(ref=[sha(x) for x in a], canario=[sha(x) for x in c])
        r['igual'] = len(a) == 1 and len(c) == 1 and r['ref'] == r['canario']
        ok &= r['igual']
        res[pat.format(d=d)] = r
    atomico(RUN + '/canario.json', json.dumps(dict(ok=ok, t=utc(), ficheros=res), indent=1))
    if not ok:
        falla('CANARIO: v7 no reproduce en bytes la celda ya hecha (no se mezclan motores)')
    print('CANARIO OK')


def _estado(b):
    try:
        return json.load(open(f'{RUN}/{b}/estado.json'))
    except (OSError, ValueError):
        return {}


def _cola_escrita(b):
    p = f'{RUN}/cola_{b}.txt'
    return [l.strip() for l in open(p) if l.strip()] if os.path.exists(p) else None


def pendientes(b):
    """Lineas ni HECHA ni FALLIDA (cortadas por plazo/STOP/bloqueo)."""
    L = _cola_escrita(b)
    if L is None:
        return None
    e = _estado(b)
    return [l for l in L if e.get(l, {}).get('status') not in ('HECHA', 'FALLIDA')]


def s1_celdas(coin, dia):
    e = _estado('S1')
    return sorted({l.split()[0] for l, v in e.items() if v.get('status') == 'HECHA' and l.split()[1] == dia})


def resumen():
    out = {}
    for b in BLOQUES:
        L = _cola_escrita(b)
        if L is None:
            out[b] = dict(estado='NO_GENERADO')
            continue
        e = _estado(b)
        n = {s: [l for l in L if e.get(l, {}).get('status') == s] for s in ('HECHA', 'FALLIDA')}
        pen = pendientes(b)
        porm = {}
        for l in L:
            x = porm.setdefault(l.split()[1], [0, 0])
            x[0] += 1; x[1] += l in n['HECHA']
        yp = f'{RUN}/ya_hechas_v6_{b}.txt'
        out[b] = dict(esperados=len(L), hechos=len(n['HECHA']), fallidos=n['FALLIDA'], pendientes=len(pen), ya_hechas_v6=(sum(1 for _ in open(yp)) if os.path.exists(yp) else 0),
                      por_dia={d: f'{h}/{t}' for d, (t, h) in sorted(porm.items())}, estado=('COMPLETE' if len(n['HECHA']) == len(L) else 'PARTIAL'))
    return out


def estado(final, motivo=''):
    """final: PARCIAL (instantanea) | FIN (terminal: escribe FIN_C_AMPLIO). PARTIAL se borra solo si todo COMPLETE."""
    r = resumen()
    comp = all(v['estado'] == 'COMPLETE' for v in r.values())
    p2 = os.path.exists(RUN + '/P2_COMPLETE')
    st = 'FAILED' if os.path.exists(P + '/FALLO') else ('COMPLETE' if comp and p2 else 'PARTIAL')
    d = dict(job='C_AMPLIO', estado=st, t=utc(), motivo=motivo, bloques=r, aditivas_P2=('COMPLETE' if p2 else 'NO_COMPLETAS'),
             reproducir=f'setsid nohup bash {AQUI}/lanza_camplio_3dic.sh <PLAZO_ISO> >/dev/null 2>&1 < /dev/null &')
    atomico(P + '/run_manifest.json', json.dumps(d, indent=1))
    if st == 'COMPLETE':
        if os.path.exists(P + '/PARTIAL'):
            os.remove(P + '/PARTIAL')
    else:
        atomico(P + '/PARTIAL', json.dumps(d, indent=1))
    if final == 'FIN':
        atomico(P + '/FIN_C_AMPLIO', f'{st} {utc()} {motivo}\n')
    print(st)


def main(a):
    c = a[0]
    if c == 'sella':
        sella(); print('sellado', SELLO)
    elif c == 'verifica':
        verifica(); print('SELLO_C_AMPLIO OK')
    elif c == 'cola':
        cola(a[1])
    elif c == 'canario-compara':
        canario_compara()
    elif c == 's1-pendientes':
        x = pendientes('S1'); print(-1 if x is None else len(x))
    elif c == 's1-celdas':
        print(','.join(s1_celdas(a[1], a[2])))
    elif c == 'lista-ok':
        lista(); print('LISTA_FINAL OK')
    elif c == 'estado':
        estado(a[1], ' '.join(a[2:]))
    else:
        falla('subcomando desconocido ' + c)


if __name__ == '__main__':
    main(sys.argv[1:])
