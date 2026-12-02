#!/usr/bin/env python3
"""f7_orq_v2.py (E-6, F7 tanda2, engineer 2-Dic) -- ORQUESTADOR de dias-simulacion F7. Sustituye al parche a mano (run_f7_dia.sh con espera 10:58-11:31 / 14:58-15:31 + reintento unico de FALLIDAS + f7_tanda1.sh).
Garantias (contrato de jobs largos): (1) NUNCA gasta intentos por ventana/puerta prohibida (f7_ventana.py = unica fuente; rc 75 del runner = no cuenta); (2) reintenta FALLIDAS en rondas (--rondas) con --max-intentos reales por ronda;
(3) idempotente: estado.json (checkpoint atomico tmp+fsync+rename) + hechas.txt (ledger append-only, clave unica = linea normalizada; clave de unicidad CELDA+DIA) y re-verificacion de cada HECHA con el runner (fast-path 'ya hecho' = fichero fresco, nunca re-simula
ni duplica filas: el resultado de un dia-sim es el MISMO directorio motor/CELDA/*_inf/frec_DIA.json); estado.json corrupto => se aparta y se reconstruye desde hechas.txt; (4) aborta por --plazo (PARTIAL) o por STOP; (5) un solo orquestador por estado (flock);
(6) run_manifest.json (job_id, hashes de codigo, parametros, hash de la cola, fechas previstas, inicio/fin, estado) tras CADA job + orq.log con marcas UTC + cobertura (esperados/hechos/fallidos/pendientes/omitidos/invalidos/duplicados, por dia y por celda) + informe_final.md.
Estado final: COMPLETE (rc 0) / PARTIAL (1) / FAILED (2) / BLOCKED (3). Solo dias DEV/EVAL (16/17/25-28 Nov); >=29-N rechazado en la cola (BLOCKED). Solo simulacion: 0 ordenes, 0 red.
Uso: python3 -I -B f7_orq_v2.py --cola COLA.txt --estado DIR --plazo 2026-12-04T10:00:00Z [--rondas 3] [--max-intentos 3] [--est-min 6]"""
import argparse
import fcntl
import hashlib
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import f7_ventana as V  # noqa: E402

DIAS_OK = ('2026-11-16', '2026-11-17', '2026-11-25', '2026-11-26', '2026-11-27', '2026-11-28')
EXIT = dict(COMPLETE=0, PARTIAL=1, FAILED=2, BLOCKED=3)


def utc():
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16] if os.path.exists(p) else None


def atomico(path, obj, texto=False):
    tmp = path + '.tmp'
    with open(tmp, 'w') as f:
        f.write(obj if texto else json.dumps(obj, indent=1, sort_keys=True))
        f.flush(); os.fsync(f.fileno())
    os.replace(tmp, path)


def lee_cola(path):
    """-> (jobs[list de dict(clave, celda, dia, w, env, linea)], invalidos[list de str]). Unicidad por (celda, dia)."""
    jobs, inval, vistos = [], [], {}
    for n, l in enumerate(open(path), 1):
        s = ' '.join(l.split())
        if not s or s.startswith('#'):
            continue
        t = s.split()
        if len(t) < 3 or t[1] not in DIAS_OK or not t[2].lstrip('-').isdigit() or any('=' not in x for x in t[3:]):
            inval.append(f'l{n}: {s}'); continue
        k = (t[0], t[1])
        if k in vistos:
            inval.append(f'l{n}: duplicada (celda,dia)={k} con la de l{vistos[k]}: {s}'); continue
        vistos[k] = n
        jobs.append(dict(clave=s, celda=t[0], dia=t[1], w=t[2], env=t[3:]))
    return jobs, inval


class Orq:
    def __init__(self, a):
        self.a = a; self.dir = a.estado; os.makedirs(self.dir, exist_ok=True)
        self.p = lambda n: os.path.join(self.dir, n)
        self.log_f = open(self.p('orq.log'), 'a')
        self.t0 = utc(); self.job_id = a.job_id or f'F7ORQ-{self.t0}'
        self.est = {}; self.excepciones = []; self.omitidos = 0; self.dup_hechas = 0; self.huerfanas = 0

    def log(self, m):
        self.log_f.write(f'{utc()} {m}\n'); self.log_f.flush()

    # ------------------------------------------------ estado / checkpoint
    def carga_estado(self, jobs):
        claves = {j['clave'] for j in jobs}
        hechas = []
        if os.path.exists(self.p('hechas.txt')):
            hechas = [' '.join(l.split()) for l in open(self.p('hechas.txt')) if l.strip()]
        hs = set(hechas); self.dup_hechas = len(hechas) - len(hs); self.huerfanas = len(hs - claves)
        est = None
        if os.path.exists(self.p('estado.json')):
            try:
                est = json.load(open(self.p('estado.json')))
                assert isinstance(est, dict) and all(isinstance(v, dict) and 'status' in v for v in est.values())
            except Exception as e:
                dst = self.p(f'estado.json.corrupto_{utc()}'); os.replace(self.p('estado.json'), dst)
                self.excepciones.append(f'estado.json corrupto ({type(e).__name__}); apartado en {os.path.basename(dst)}; reconstruido desde hechas.txt'); self.log(self.excepciones[-1]); est = None
        est = est or {}
        self.est = {}
        for j in jobs:
            e = est.get(j['clave'], {})
            e = dict(status=e.get('status', 'PENDIENTE'), intentos=int(e.get('intentos', 0)), esperas75=int(e.get('esperas75', 0)), rondas=int(e.get('rondas', 0)), ultimo_rc=e.get('ultimo_rc'), t=e.get('t'))
            if j['clave'] in hs:
                e['status'] = 'HECHA'            # hechas.txt (append-only) es la verdad; el runner lo re-verifica abajo
            elif e['status'] == 'HECHA':
                e['status'] = 'PENDIENTE'        # estado.json dice HECHA pero no esta en el ledger: no se cree
            self.est[j['clave']] = e
        self.guarda(jobs)

    def guarda(self, jobs, estado_global='PARTIAL', final=False):
        atomico(self.p('estado.json'), self.est)
        atomico(self.p('fallidas.txt'), ''.join(j['clave'] + '\n' for j in jobs if self.est[j['clave']]['status'] == 'FALLIDA'), texto=True)
        self.manifiesto(jobs, estado_global, final)

    # ------------------------------------------------ cobertura y manifiesto
    def cobertura(self, jobs):
        c = dict(esperados=len(jobs), hechos=0, fallidos=0, pendientes=0, omitidos_ya_hechos=self.omitidos, invalidos=len(self.invalidos), duplicados_ledger=self.dup_hechas, huerfanas_ledger=self.huerfanas, por_dia={}, por_celda={})
        for j in jobs:
            s = self.est[j['clave']]['status']
            k = {'HECHA': 'hechos', 'FALLIDA': 'fallidos'}.get(s, 'pendientes'); c[k] += 1
            for g, nom in ((c['por_dia'], j['dia']), (c['por_celda'], j['celda'])):
                x = g.setdefault(nom, dict(esperados=0, hechos=0, fallidos=0, pendientes=0)); x['esperados'] += 1; x[k] += 1
        return c

    def manifiesto(self, jobs, estado, final):
        a = self.a
        codigo = {n: sha(os.path.join(AQUI, n)) for n in ('f7_orq_v2.py', 'f7_ventana.py', 'run_f7_dia_v2.sh', 'f7_guarda_y_exec.sh', 'f7_runner.py', 'f7_frec_k6r.py')}
        atomico(self.p('run_manifest.json'), dict(job_id=self.job_id, estado=estado, inicio=self.t0, fin=(utc() if final else None), actualizado=utc(), codigo_sha16=codigo,
                 parametros=dict(rondas=a.rondas, max_intentos=a.max_intentos, est_min=a.est_min, plazo=a.plazo, runner=a.runner, pausa75_s=a.pausa75, espera_max_s=a.espera_max_s, max_rc75=a.max_rc75),
                 entradas=dict(cola=os.path.abspath(a.cola), cola_sha16=sha(a.cola)), fechas_previstas=sorted({j['dia'] for j in jobs}), cobertura=self.cobertura(jobs), excepciones=self.excepciones,
                 reproduccion=f'python3 -I -B {os.path.join(AQUI, "f7_orq_v2.py")} --cola {os.path.abspath(a.cola)} --estado {os.path.abspath(self.dir)} --plazo {a.plazo} --rondas {a.rondas} --max-intentos {a.max_intentos} --est-min {a.est_min}'))

    # ------------------------------------------------ ejecucion
    def plazo_vencido(self):
        return datetime.now(timezone.utc) >= self.plazo_dt

    def espera_ventana(self):
        """Espera (sin gastar intentos) a que sea valido ARRANCAR un job. -> 'OK'|'STOP'|'PLAZO'|'BLOQUEADA'."""
        gastado = 0.0
        while not V.libre(None, self.a.est_min):
            if os.path.exists(self.p('STOP')):
                return 'STOP'
            if self.plazo_vencido():
                return 'PLAZO'
            w = min(V.espera_s(None, self.a.est_min) or 1, self.a.sleep_max_s)
            if gastado + max(w, 1.0) > self.a.espera_max_s:
                return 'BLOQUEADA'
            self.log(f'ventana prohibida (hhmm={V.ahora_hhmm()}): espero {w:.0f} s (no gasta intento)'); time.sleep(w); gastado += max(w, 1.0)
        return 'OK'

    def corre(self, j):
        e = self.est[j['clave']]
        while True:
            if os.path.exists(self.p('STOP')):
                return 'STOP'
            if self.plazo_vencido():
                return 'PLAZO'
            r = self.espera_ventana()
            if r != 'OK':
                return r
            self.log(f'INICIO {j["clave"]} (intentos={e["intentos"]} esperas75={e["esperas75"]})')
            p = subprocess.run([self.a.runner, j['celda'], j['dia'], j['w'], *j['env']], capture_output=True, text=True)
            for l in (p.stdout + p.stderr).splitlines()[-12:]:
                self.log('  | ' + l)
            e['ultimo_rc'] = p.returncode; e['t'] = utc()
            if p.returncode == 0:
                e['status'] = 'HECHA'; return 'HECHA'
            if p.returncode == V.EX_TEMPFAIL:
                e['esperas75'] += 1
                if e['esperas75'] > self.a.max_rc75:
                    return 'BLOQUEADA'
                self.guarda(self.jobs); time.sleep(self.a.pausa75); continue
            e['intentos'] += 1
            if p.returncode == 4 or e['intentos'] >= self.a.max_intentos:
                e['status'] = 'FALLIDA'; return 'FALLIDA'
            self.guarda(self.jobs)

    def ejecuta(self):
        a = self.a
        self.plazo_dt = datetime.strptime(a.plazo, '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc)
        jobs, self.invalidos = lee_cola(a.cola); self.jobs = jobs
        if self.invalidos or not jobs:
            self.excepciones += [f'cola invalida: {x}' for x in self.invalidos] or ['cola vacia']
            self.est = {j['clave']: dict(status='PENDIENTE', intentos=0, esperas75=0, rondas=0, ultimo_rc=None, t=None) for j in jobs}
            self.guarda(jobs, 'BLOCKED', True); return 'BLOCKED'
        self.carga_estado(jobs)
        self.log(f'ARRANQUE {self.job_id}: {len(jobs)} jobs, plazo {a.plazo}, rondas {a.rondas}')
        hechas = set(k for k, v in self.est.items() if v['status'] == 'HECHA')
        hs_ledger = set(hechas)
        parada = None
        for ronda in range(1, a.rondas + 1):
            if ronda > 1:
                fall = [j for j in jobs if self.est[j['clave']]['status'] == 'FALLIDA']
                if not fall:
                    break
                for j in fall:
                    self.est[j['clave']].update(status='PENDIENTE', intentos=0, esperas75=0)
                self.log(f'RONDA {ronda}: reintento de {len(fall)} FALLIDAS')
            for j in jobs:
                e = self.est[j['clave']]
                if e['status'] == 'FALLIDA':
                    continue
                verif = e['status'] == 'HECHA'
                if verif and e.get('verificada'):
                    continue
                r = self.corre(j)
                e['rondas'] = ronda
                if r == 'HECHA':
                    e['verificada'] = True
                    if verif:
                        self.omitidos += 1
                    elif j['clave'] not in hs_ledger:
                        with open(self.p('hechas.txt'), 'a') as f:
                            f.write(j['clave'] + '\n'); f.flush(); os.fsync(f.fileno())
                        hs_ledger.add(j['clave']); self.log(f'HECHA {j["clave"]}')
                elif r in ('STOP', 'PLAZO', 'BLOQUEADA'):
                    if verif:
                        e['status'] = 'HECHA'
                    parada = r; self.log(f'PARADA {r} en {j["clave"]}'); self.guarda(jobs); break
                else:
                    self.log(f'FALLIDA {j["clave"]}')
                    if verif:
                        self.excepciones.append(f'HECHA del ledger NO re-verificada y fallo al rehacerla: {j["clave"]}')
                self.guarda(jobs)
            if parada:
                break
        nh = sum(1 for j in jobs if self.est[j['clave']]['status'] == 'HECHA' and self.est[j['clave']].get('verificada'))
        nf = sum(1 for j in jobs if self.est[j['clave']]['status'] == 'FALLIDA')
        if nh == len(jobs):
            fin = 'COMPLETE'
        elif parada == 'BLOQUEADA' and nh == 0:
            fin = 'BLOCKED'
        elif nh == 0 and nf > 0:
            fin = 'FAILED'
        else:
            fin = 'PARTIAL'
        if parada:
            self.excepciones.append(f'parada: {parada}')
        self.guarda(jobs, fin, True); self.informe(jobs, fin); self.log(f'FIN {fin}')
        return fin

    def informe(self, jobs, fin):
        c = self.cobertura(jobs)
        L = [f'# {self.job_id}: {fin}', f'Inicio {self.t0}  fin {utc()}', f'Cobertura: esperados {c["esperados"]}, hechos {c["hechos"]}, fallidos {c["fallidos"]}, pendientes {c["pendientes"]}, omitidos (ya hechos y re-verificados) {c["omitidos_ya_hechos"]}, invalidos {c["invalidos"]}, duplicados ledger {c["duplicados_ledger"]}', '',
             'Por dia: ' + '; '.join(f'{d}: {x["hechos"]}/{x["esperados"]}' for d, x in sorted(c['por_dia'].items())), 'Por celda: ' + '; '.join(f'{d}: {x["hechos"]}/{x["esperados"]}' for d, x in sorted(c['por_celda'].items()))]
        if c['fallidos'] or c['pendientes']:
            L += ['', 'NO completados: ' + '; '.join(f'{j["clave"]} [{self.est[j["clave"]]["status"]}]' for j in jobs if self.est[j['clave']]['status'] != 'HECHA')]
        L += ['', 'Excepciones: ' + (' | '.join(self.excepciones) or 'ninguna'), '', 'Reproducir: ver run_manifest.json::reproduccion (idempotente: relanzar el mismo comando retoma donde quedo).']
        atomico(self.p('informe_final.md'), '\n'.join(L) + '\n', texto=True)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--cola', required=True); ap.add_argument('--estado', required=True); ap.add_argument('--plazo', required=True)
    ap.add_argument('--rondas', type=int, default=3); ap.add_argument('--max-intentos', dest='max_intentos', type=int, default=3); ap.add_argument('--est-min', dest='est_min', type=float, default=6.0)
    ap.add_argument('--runner', default=os.path.join(AQUI, 'run_f7_dia_v2.sh')); ap.add_argument('--job-id', dest='job_id', default=None)
    ap.add_argument('--pausa75', type=float, default=60.0); ap.add_argument('--sleep-max-s', dest='sleep_max_s', type=float, default=120.0)
    ap.add_argument('--espera-max-s', dest='espera_max_s', type=float, default=86400.0); ap.add_argument('--max-rc75', dest='max_rc75', type=int, default=300)
    a = ap.parse_args(argv)
    os.makedirs(a.estado, exist_ok=True)
    lk = open(os.path.join(a.estado, 'orq.lock'), 'w')
    try:
        fcntl.flock(lk, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        print('BLOCKED: otro orquestador vivo sobre este estado', file=sys.stderr); return EXIT['BLOCKED']
    o = Orq(a); fin = o.ejecuta(); print(fin); return EXIT[fin]


if __name__ == '__main__':
    sys.exit(main())
