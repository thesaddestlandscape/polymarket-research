"""f7_porventana_banda.py (engineer 3-Dic) -- DERIVADO SIN LANZAR (pendiente /code-review medium): config por ventana (f7_porventana, sellado, sin editar) permitiendo BANDA distinta entre X y F por moneda (aditivas p. ej. G0 en US + vigente resto).
Unico cambio de motor: el veto de banda del ejecutor (f7_banda_ejec) consulta la banda de la VARIANTE de la ventana del mercado, no la de la moneda. K_DEEP y monedas siguen exigidos iguales. Exige F7_BANDA_EJEC=1."""
import hashlib, json, os
import f7_porm as P
import f7_porventana as PW
class PMUnionBanda(PW.PMUnion):
    def __init__(self, x, f, sha_labels):
        if x.kd != f.kd: P._falla(f'PWB: k_deep distinto entre X y F {x.kd} vs {f.kd}')
        if x.coins != f.coins: P._falla('PWB: monedas distintas entre X y F')
        self.x, self.f, self.coins, self.bandas, self.kd, self.sha_labels = x, f, x.coins, dict(x.bandas), dict(x.kd), sha_labels
        self.grupos = {k: sorted({c for pm in (x, f) for c in pm.grupos.get(k, [])}) for k in {**x.grupos, **f.grupos}}
        self.sha = hashlib.sha256(('PWB' + x.sha + f.sha + sha_labels).encode()).hexdigest()
def carga_pw(env=None):
    env = dict(os.environ if env is None else env)
    if env.get(P.ENV_CFG, '').strip(): P._falla(f'PWB: {P.ENV_CFG} y F7_PW_* a la vez')
    if env.get('F7_BANDA_EJEC') != '1': P._falla('PWB: exige F7_BANDA_EJEC=1 (veto del ejecutor)')
    for k in ('F7_PW_X_CFG', 'F7_PW_F_CFG', 'F7_PW_LABELS'):
        if not (env.get(k) and os.path.isfile(env[k])): P._falla(f'PWB: falta {k}')
    px = P.desde_env(dict(env, **{P.ENV_CFG: env['F7_PW_X_CFG']})); pf = P.desde_env(dict(env, **{P.ENV_CFG: env['F7_PW_F_CFG']}))
    raw = open(env['F7_PW_LABELS'], 'rb').read(); lab = {int(k): bool(v) for k, v in json.loads(raw).items()}
    return px, pf, PMUnionBanda(px, pf, hashlib.sha256(raw).hexdigest()), lab
def instala_banda(HookCls, veto_banda, pmx, pmf, labels):
    """Como f7_banda_ejec.instala pero con la banda de la variante de la ventana del mercado. Devuelve restaura()."""
    orig = HookCls.no_armar
    def no_armar(self, m, k, t, L):
        pm = pmf if PW.variante(labels, m) == 'F' else pmx
        c = str(getattr(m, 'coin', None)).lower()
        if c not in pm.bandas: raise KeyError(f'moneda {c!r} sin banda: fail-closed')
        if veto_banda(pm.bandas[c], L): return True
        return orig(self, m, k, t, L)
    HookCls.no_armar = no_armar
    def restaura(): HookCls.no_armar = orig
    return restaura
