"""f7_modulos_g1.py (engineer 3-Dic, BRIEF G-1): proveniencia de los modulos del EJECUTOR que carga la sim de F7.
Regla: todo bk_* (y k6r_sim/siml/siml_run, que viven en el mismo directorio) debe resolver DENTRO de dev-bk-f4; cualquier modulo cargado desde dev-bk (otra rama) => SystemExit (fail-closed).
`registra(out, dia)` escribe f7_modulos_DIA.json (module_file + sha256 de cada modulo cargado y de los bk_* nombrados por el brief aunque no se hayan cargado). Solo stdlib; no altera ninguna salida existente."""
import os, sys, json, hashlib
F4 = '/root/polymarket-research-dev-bk-f4/'
F4_BKE = F4 + 'experimentos/5m_barato/b_k_ejecutor/'
DEVBK = '/root/polymarket-research-dev-bk/'                  # termina en '/': NO casa con '/root/polymarket-research-dev-bk-f4/'
EJECUTOR_EXTRA = ('k6r_sim', 'siml', 'siml_run')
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
        if n.startswith('bk_') or n in EJECUTOR_EXTRA or f.startswith(DEVBK) or f.startswith(F4):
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
    if mal:
        raise SystemExit('G-1 FAIL-CLOSED: modulos del ejecutor fuera de dev-bk-f4: ' + json.dumps(mal))
    return rel

def manifiesto(mods=None):
    rel = verifica(mods); m = {n: dict(module_file=f, sha256=_sha(f), cargado=True) for n, f in sorted(rel.items())}
    for n in NOMBRADOS:
        if n not in m:
            p = F4_BKE + n + '.py'
            m[n] = dict(module_file=p, sha256=(_sha(p) if os.path.isfile(p) else None), cargado=False)
    return m

def registra(out, dia, mods=None):
    m = manifiesto(mods)
    json.dump(dict(dia=dia, regla='G-1: bk_*/k6r_sim/siml/siml_run solo de dev-bk-f4', modulos=m), open(os.path.join(out, f'f7_modulos_{dia}.json'), 'w'), indent=1, sort_keys=True)
    return m
