#!/usr/bin/env python3
"""f7_ciega_guardas.py (engineer 3-Dic) -- preflight de la confirmacion CIEGA 29-N/30-N/1-Dic (ENMIENDA2 firmada, FIRMA_JAVI_ENMIENDA2_3dic.md). rc 0 / 3 (fail-closed); escribe preflight.json.
Comprueba: (1) hora >= 4-Dic 12Z; (2) ENMIENDA2 + FIRMA presentes y sha256 de la enmienda == 99c1fc08... ; (3) cartera FREEZE X (JSON esquema bk_f7_config, por moneda) cuyo sha256 == el FIJADO FUERA del fichero en CARTERA_FREEZE_4dic.sha_esperado (sellado aparte, chmod 444, lo crea el chief en el FREEZE) y valida con f7_porm.valida_cfg;
(4) sello G-1 (f7_g1_sello.verifica) y SELLO_CIEGA (f7_ciega_sello.verifica: todo el codigo de la ciega); (5) por moneda-dia: cinta_manifest (tape >= 0,995 y estado COMPLETE) + ms2 del precinto + clases_causales: un moneda-dia que no cumple queda INVALIDO (missing != 0). DECISION (5): si algun dia tiene monedas invalidas, ese dia se simula SOLO con las validas (F7_COINS) y queda marcado NO BIT A BIT (el motor tiene hilo/cupo compartidos entre monedas: sin la moneda invalida el resultado de las otras puede diferir de una corrida completa); un dia sin ninguna moneda valida se omite. Solo lee METADATOS de cobertura de los dias ciegos (nunca precios/PnL)."""
import os, sys, json, hashlib, datetime
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
Z = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/'
DL = '/root/polymarket-research-datalogs/'
DIAS = ('2026-11-29', '2026-11-30', '2026-12-01'); MONEDAS = ('eth', 'sol', 'xrp'); TAPE_MIN = 0.995
ENM2_SHA = '99c1fc0854220ae1a1fd73d3710ec23bb1afcb28bdff06f50e1eb1ab02be8b3a'
ESPERADO_CARTERA = os.environ.get('F7_CIEGA_Z', Z) + 'CARTERA_FREEZE_4dic.sha_esperado'      # sha256 fijado FUERA de la cartera (chmod 444, creado por el chief en el FREEZE)
FREEZE_T = '2026-12-04T12:00:00Z'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def hora_ok(now=None, t=FREEZE_T):
    now = now or datetime.datetime.now(datetime.timezone.utc); return now >= datetime.datetime.strptime(t, '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=datetime.timezone.utc)
def enmienda_ok(md=Z + 'a_r1ws_3dic/PREREG_ESTRES_F7_3dic_ENMIENDA2.md', firma=Z + 'a_r1ws_3dic/FIRMA_JAVI_ENMIENDA2_3dic.md', esperado=ENM2_SHA):
    if not (os.path.isfile(md) and os.path.isfile(firma)): return False, 'falta ENMIENDA2 o su FIRMA'
    return (sha(md) == esperado, 'sha ENMIENDA2 ' + ('OK' if sha(md) == esperado else 'NO cuadra'))
def cartera_ok(ruta, esperado=None):
    """-> (ok, motivo, sha). sha256(ruta) debe == el contenido (64 hex) de `esperado` (fichero aparte, SOLO LECTURA: sin bits de escritura). Valida el esquema con bk_f7_config via f7_porm.valida_cfg."""
    esperado = esperado or ESPERADO_CARTERA
    try:
        if not os.path.isfile(ruta): return False, 'falta cartera FREEZE', None
        if not os.path.isfile(esperado): return False, 'falta CARTERA_FREEZE_4dic.sha_esperado', None
        if os.stat(esperado).st_mode & 0o222: return False, 'sha_esperado no es de solo lectura (chmod 444)', None
        esp = open(esperado).read().split()[0].lower(); h = sha(ruta)
        if len(esp) != 64 or esp != h: return False, 'sha256 de la cartera != sha esperado fijado aparte', h
        import f7_porm as P; c, ef = P.valida_cfg(json.load(open(ruta)))
        falt = [m for m in MONEDAS if m not in ef]
        if falt: return False, f'cartera sin variante efectiva para {falt}', h
        return True, 'cartera OK', h
    except BaseException as e: return False, f'{type(e).__name__}: {e}', None
def sha_job(linea):
    """sha256 de la linea de job normalizada (celda, dia, W y env incluido F7_COINS: tokens separados por 1 espacio)."""
    return hashlib.sha256(' '.join(linea.split()).encode()).hexdigest()
def frec_cartera_ok(frec_json, sha_cartera, codigo=None, job=None):
    """clave de HECHO: frec_DIA.json lleva ciega.cartera_sha == la cartera vigente Y el sha de la linea de job (`job`; obligatorio en produccion, ver sha_job) Y los sha del codigo ACTUAL (wrapper, runner y frec modificados; `codigo` por defecto = f7_runner_v7_ciega.hashes_codigo())."""
    try:
        if codigo is None:
            import f7_runner_v7_ciega as RC; codigo = RC.hashes_codigo()
        b = json.load(open(frec_json)).get('ciega', {})
        return b.get('cartera_sha') == sha_cartera and (job is None or b.get('job_sha256') == job) and all(b.get(k) == v for k, v in codigo.items())
    except BaseException: return False
def estado_final(rc_orq, n_pares_ok, n_dias):
    """Estado del lanzador: los pares fallidos degradan COMPLETE (PARTIAL si algun dia salio, FAILED si ninguno). -> (estado, rc)."""
    if rc_orq == 0:
        if n_dias == 0 or n_pares_ok == 0: return 'FAILED', 2
        return ('COMPLETE', 0) if n_pares_ok == n_dias else ('PARTIAL', 1)
    return {1: ('PARTIAL', 1), 3: ('BLOCKED', 3)}.get(rc_orq, ('FAILED', rc_orq if rc_orq else 2))
def cobertura_dia(dia, cinta=DL + 'exp5bis_27nov/paso3/cierre_29nov/cinta/', precinto=DL + 'precinto_29nov/', clases=DL + 'exp5bis_27nov/paso3/cierre_29nov/motor/'):
    """-> {moneda: (ok, motivo)} a partir de cinta_manifest_DIA.json (por_moneda.<c>.frac_mercados_tape, estado_cadena_v2v3.<c>.estado), ms2 del precinto y clases causales."""
    r = {m: (False, '') for m in MONEDAS}
    pm = {}
    mf = cinta + f'cinta_manifest_{dia}.json'
    if os.path.isfile(mf):
        try: pm = json.load(open(mf))
        except ValueError: pm = {}
    gen = []
    if not os.path.isfile(precinto + f'sa_ms2/ms2_{dia}.npz'): gen.append('sin ms2 del precinto')
    if not os.path.isfile(clases + f'clases_causales_v34_{dia}.pkl'): gen.append('sin clases_causales')
    if not pm: gen.append('sin cinta_manifest')
    for m in MONEDAS:
        mot = list(gen)
        if pm:
            fr = ((pm.get('por_moneda') or {}).get(m) or {}).get('frac_mercados_tape'); es = ((pm.get('estado_cadena_v2v3') or {}).get(m) or {}).get('estado')
            if fr is None: mot.append('frac_mercados_tape ausente')
            elif fr < TAPE_MIN: mot.append(f'tape {fr} < {TAPE_MIN}')
            if es != 'COMPLETE': mot.append(f'estado_cadena {es}')
        r[m] = (not mot, '; '.join(mot))
    return r
def preflight(cartera, now=None, salida=None, esperado=None, sello=True, **kw):
    inf = dict(ts=datetime.datetime.now(datetime.timezone.utc).strftime('%FT%TZ'), motivos=[], dias={}, cartera=None)
    if not hora_ok(now): inf['motivos'].append(f'hora < {FREEZE_T}')
    ok, m = enmienda_ok(); 
    if not ok: inf['motivos'].append('ENMIENDA2: ' + m)
    ok, m, h = cartera_ok(cartera, esperado); inf['cartera'] = dict(ruta=cartera, sha256=h, ok=ok, motivo=m)
    if not ok: inf['motivos'].append('cartera: ' + m)
    try:
        import f7_g1_sello as G
        ok, m = G.verifica()
    except SystemExit as e: ok, m = False, str(e)
    except Exception as e: ok, m = False, f'{type(e).__name__}: {e}'
    if not ok: inf['motivos'].append(f'sello G-1: {m}')
    if sello:
        try:
            import f7_ciega_sello as SC; ok, m = SC.verifica()
        except Exception as e: ok, m = False, f'{type(e).__name__}: {e}'
        if not ok: inf['motivos'].append(f'SELLO_CIEGA: {m}')
    inf['coins_dia'] = {}
    for d in DIAS:
        c = cobertura_dia(d, **kw); inf['dias'][d] = {k: dict(ok=v[0], motivo=v[1]) for k, v in c.items()}; inf['coins_dia'][d] = [k for k in MONEDAS if c[k][0]]
    inf['dias_simulables'] = [d for d in DIAS if inf['coins_dia'][d]]
    inf['no_bit_a_bit'] = [d for d in inf['dias_simulables'] if len(inf['coins_dia'][d]) < len(MONEDAS)]      # decision (5)
    if not inf['dias_simulables']: inf['motivos'].append('ningun dia con alguna moneda valida')
    inf['estado'] = 'OK' if not inf['motivos'] else 'BLOCKED'
    if salida: tmp = salida + '.tmp'; json.dump(inf, open(tmp, 'w'), indent=1); os.replace(tmp, salida)
    return inf
if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'cartera':           # cartera RUTA -> imprime el sha si OK (rc 0) ; rc 3 si no
        ok, m, h = cartera_ok(a[1]); print(h if ok else m, file=(sys.stdout if ok else sys.stderr)); sys.exit(0 if ok else 3)
    if a and a[0] == 'estado':            # estado RC_ORQ N_OK N_DIAS -> 'ESTADO RC'
        e, r = estado_final(int(a[1]), int(a[2]), int(a[3])); print(e, r); sys.exit(0)
    if a and a[0] == 'hecho':             # hecho FREC_JSON SHA_CARTERA SHA_JOB -> rc 0 si el frec lleva esa cartera, esa linea de job y el codigo actual
        sys.exit(0 if len(a) == 4 and frec_cartera_ok(a[1], a[2], job=a[3]) else 3)
    cart = a[0] if a else Z + 'CARTERA_FREEZE_4dic.json'; out = a[1] if len(a) > 1 else None
    i = preflight(cart, salida=out); print(i['estado'], i['motivos']); sys.exit(0 if i['estado'] == 'OK' else 3)
