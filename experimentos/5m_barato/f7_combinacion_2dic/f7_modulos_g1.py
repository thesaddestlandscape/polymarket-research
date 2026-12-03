"""f7_modulos_g1.py (engineer 3-Dic, BRIEF G-1): proveniencia de los modulos del EJECUTOR que carga la sim de F7.
Regla: todo bk_* (y k6r_sim/siml/siml_run, que viven en el mismo directorio) debe resolver DENTRO de dev-bk-f4; cualquier modulo cargado desde dev-bk (otra rama) => SystemExit (fail-closed).
[G-1b, 3-Dic] Ademas se REGISTRAN y COMPARAN con su sha sellado engine_v5_ms2, lv_a_siml, engine_v4, passT_v4 y los modulos del motor congelados (engine, capt, engine_v3, engine_clock, relojes) y cualquier modulo cargado desde /root/polymarket-research-dev/ (otra rama, fuera de G-1 de dev-bk): si un sellado cargado no coincide => SystemExit (fail-closed).
`registra(out, dia)` escribe f7_modulos_DIA.json (module_file + sha256 de cada modulo cargado y de los bk_* nombrados por el brief aunque no se hayan cargado). Solo stdlib; no altera ninguna salida existente."""
import os, sys, json, hashlib
F4 = '/root/polymarket-research-dev-bk-f4/'
F4_BKE = F4 + 'experimentos/5m_barato/b_k_ejecutor/'
DEVBK = '/root/polymarket-research-dev-bk/'                  # termina en '/': NO casa con '/root/polymarket-research-dev-bk-f4/'
DEVR = '/root/polymarket-research-dev/'                      # termina en '/': NO casa con dev-bk ni dev-bk-f4
EJECUTOR_EXTRA = ('k6r_sim', 'siml', 'siml_run')
# sha sellados vigentes (nombre -> (prefijo/sha256 esperado, ruta canonica, fuente del sello)). Prefijos de 16 hex cuando la fuente solo da 16.
_X = '/root/polymarket-research/experimentos/5m_barato/'
SELLADOS = {
    'engine_v5_ms2': ('f04272575e1c2e93', DEVR + 'misiones/5m_barato/sonda1/p2/escalera_B/engine_v5_ms2.py', 'PREREG_B_DECISION_K6V2_30nov_v2.md (passT_v6 = f04272575e1c2e93) + etapa1_sello motor_v2_*'),
    'lv_a_siml': ('2466a2f83b46cd6b', _X + 'exp5bis_27nov/lv_a_siml.py', 'FIRMA_PREREG_B_K6V2_30nov.md'),
    'engine_v4': ('269482d193c43d04dad5ffc6f3a510bc6b963f97582275008c6964b0f11f8d1d', _X + 'l2_carrera_10nov/engine_v4.py', 'l2_carrera_10nov/V4_SHA256.txt'),
    'passT_v4': ('85256bcc7872afdfdc7d18f9bf4cd3e27e46c0d4176aceb263d6821045bbf535', _X + 'l2_carrera_10nov/passT_v4.py', 'l2_carrera_10nov/V4_SHA256.txt'),
    'engine': ('a7b8431a73952524917ffd90e65b2dcf2779fabd3c452bc0407d36e34b1e8feb', DEVR + 'misiones/5m_barato/sonda1/p2/escalera_B/engine.py', 'l2_carrera_10nov/dryrun/HASHES_CONGELADOS.json'),
    'capt': ('3fe09524fa21b2d0478003ea4bcc6d120879758bb5d3ac2e0f2a16471716e51c', DEVR + 'misiones/5m_barato/sonda1/p2/capturabilidad_A_R1ws/capt.py', 'l2_carrera_10nov/dryrun/HASHES_CONGELADOS.json'),
    'engine_v3': ('b1bf34a16e7fb94a5a245da95aa40528ff33b78c0cc70902521a44f2f496b9a1', _X + 'l2_carrera_10nov/engine_v3.py', 'l2_carrera_10nov/dryrun/HASHES_CONGELADOS.json'),
    'engine_clock': ('4196fbf6df9dfa58f3cf167b6ca17752ebae2587250c41d592c031ebffb41d4e', _X + 'l2_carrera_10nov/engine_clock.py', 'l2_carrera_10nov/dryrun/HASHES_CONGELADOS.json'),
    'relojes': ('6c89b85327333377fe5fbf9a11d3ae04b8928922699d3e9f8d2f8ae291c27190', _X + 'l2_carrera_10nov/relojes.py', 'l2_carrera_10nov/dryrun/HASHES_CONGELADOS.json'),
}
NOMBRADOS = ('bk_k6r', 'bk_frec_markout', 'bk_frecuencia_motor', 'k6r_sim', 'bk_fee', 'bk_ejecutor_piezas', 'bk_f4_pcp_motor')

def _sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()

def modulos_relevantes(mods=None):
    """{nombre: ruta} de bk_*, de EJECUTOR_EXTRA y de cualquier modulo cuyo fichero cuelgue de dev-bk o de dev-bk-f4."""
    mods = sys.modules if mods is None else mods; out = {}
    for n, m in list(mods.items()):
        f = getattr(m, '__file__', None)
        if not f:
            continue
        f = os.path.abspath(f)
        if n.startswith('bk_') or n in EJECUTOR_EXTRA or n in SELLADOS or f.startswith(DEVBK) or f.startswith(F4) or f.startswith(DEVR):
            out[n] = f
    return out

def verifica(mods=None):
    """Fail-closed: ningun modulo desde dev-bk; todo bk_*/EJECUTOR_EXTRA bajo dev-bk-f4. Devuelve el dict de modulos relevantes."""
    rel = modulos_relevantes(mods); mal = []
    for n, f in rel.items():
        if f.startswith(DEVBK):
            mal.append((n, f, 'desde dev-bk'))
        elif (n.startswith('bk_') or n in EJECUTOR_EXTRA) and not f.startswith(F4):
            mal.append((n, f, 'fuera de dev-bk-f4'))
    for n, f in rel.items():                                  # G-1b: sellados cargados deben coincidir con su sha vigente
        if n in SELLADOS and not _sha(f).startswith(SELLADOS[n][0]):
            mal.append((n, f, 'sha256 != sellado ' + SELLADOS[n][0][:16] + ' (' + SELLADOS[n][2] + ')'))
    if mal:
        raise SystemExit('G-1 FAIL-CLOSED: modulos del ejecutor fuera de dev-bk-f4 o sellados que no coinciden: ' + json.dumps(mal))
    return rel

def manifiesto(mods=None):
    rel = verifica(mods); m = {n: dict(module_file=f, sha256=_sha(f), cargado=True) for n, f in sorted(rel.items())}
    for n, (esp, ruta, fuente) in SELLADOS.items():           # G-1b: sello esperado y coincidencia (los no cargados se comparan por su ruta canonica; informativo)
        if n not in m:
            m[n] = dict(module_file=ruta, sha256=(_sha(ruta) if os.path.isfile(ruta) else None), cargado=False)
        m[n].update(sello_esperado=esp, sello_fuente=fuente, sello_coincide=bool(m[n]['sha256'] and m[n]['sha256'].startswith(esp)))
    for n in NOMBRADOS:
        if n not in m:
            p = F4_BKE + n + '.py'
            m[n] = dict(module_file=p, sha256=(_sha(p) if os.path.isfile(p) else None), cargado=False)
    return m

def registra(out, dia, mods=None):
    m = manifiesto(mods)
    json.dump(dict(dia=dia, regla='G-1: bk_*/k6r_sim/siml/siml_run solo de dev-bk-f4', modulos=m), open(os.path.join(out, f'f7_modulos_{dia}.json'), 'w'), indent=1, sort_keys=True)
    return m
