"""f7_porventana.py (engineer 3-Dic, cola 5.7) -- HOOK «config por ventana» (R-T1/R-T3): router que despacha cada MERCADO (= ventana 5m) al sub-hook de la variante X o F segun la etiqueta causal de su ventana.
Extiende f7_porm.HookPorMoneda (misma interfaz del simulador). Clave de despacho = (moneda, 'F' si etiqueta[t_w] else 'X'); t_w = m.fin - 300. Etiqueta ausente => 'F' (fail-closed, c cierta). Cartera completa: la etiqueta es de la ventana, no de la moneda.
Estado de decision solo en los sub-hooks (por mercado,lado): un mercado nunca cambia de variante a mitad de su vida (B arma solo con T en [60,300] s del 5m vigente). NO resuelve el estado compartido del simulador (hilo, cupo): eso es lo que certifica f7_cert_pegado.py.
FrecPorVentana: W (espera tras confirmacion de cancelacion) por (moneda, variante). Sin cableado en ningun runner todavia (ver f7_cert_pegado / lanza_cert_pegado.sh: BLOCKED hasta f7_runner_v7_pw.py)."""
import f7_porm as P
OFF = 'OFF'
def variante(labels, m):
    fin = getattr(m, 'fin', None)
    if fin is None: raise KeyError('mercado sin fin: fail-closed')
    return 'F' if labels.get(int(fin) - 300, True) else 'X'
class HookPorVentana(P.HookPorMoneda):
    def __init__(self, por_xf, subs, labels):
        """por_xf = {(coin, 'X'|'F'): sub-hook}; subs = lista de sub-hooks; labels = {t_w: bool c}."""
        object.__setattr__(self, 'por', {(str(c).lower(), v): h for (c, v), h in por_xf.items()})
        object.__setattr__(self, 'subs', list(subs)); object.__setattr__(self, 'labels', dict(labels))
        object.__setattr__(self, 'traza', {})
    def _s(self, m):
        k = (str(m.coin).lower(), variante(self.labels, m))
        try: h = self.por[k]
        except KeyError: raise KeyError(f'(moneda, variante) {k} sin sub-hook: fail-closed')
        self.traza[m.mid] = k[1]; return h
def construye_router_pw(K5, KS, BKR, ctorsX, ctorsF, pmX, pmF, labels, a, k):
    """ctors{X,F} = {clave_variante: (ctor, cfg_k6r, nombre)} como f7_porm.construye_router; pm{X,F} = PorMoneda de cada brazo. -> (router, subs)."""
    subs, por = [], {}
    for v, ctors, pm in (('X', ctorsX, pmX), ('F', ctorsF, pmF)):
        for clave, (ctor, cfg_k6r, nombre) in ctors.items():
            aa = list(a); aa[0] = nombre; h = KS.HookK6R(ctor(*aa, **k), cfg_k6r); subs.append(h)
            for c in pm.grupos[clave]: por[(c, v)] = h
    return HookPorVentana(por, subs, labels), subs
def frec_por_ventana(FM, flags_base, pmX, pmF, labels, d_env_ms, dia):
    class FrecPW(FM.HookFrec):
        def __init__(self, *a, **k):
            super().__init__(*a, **k); d = flags_base.resumen()
            mk = lambda pm, c: FM.FlagsFrec(rearm=d['rearm'], tvis_floor_ms=d['tvis_floor_ms'], w_ms=pm.w_ms(c), hyst_up=d['hyst_up'], hyst_down=d['hyst_down'], banda=d['banda'], clase=d['clase'], seed=d['seed'])
            self.fl = {(c, v): mk(pm, c) for v, pm in (('X', pmX), ('F', pmF)) for c in pm.coins}; self.f0 = self.f
        def ctx(self, m, o, t, motivo, lc, asentar_total):
            f = self.fl.get((str(m.coin).lower(), variante(labels, m)))
            if f is None: raise KeyError(f'moneda {m.coin!r} sin W efectivo: fail-closed')
            self.f = f
            try: return super().ctx(m, o, t, motivo, lc, asentar_total)
            finally: self.f = self.f0
    return FrecPW(flags_base, d_env_ms=d_env_ms, dia=dia)

# ------------------------------------------------------------------ carga del modo PW (env) -- usado por f7_frec_k6r_v7_pw.py / f7_runner_v7_pw.py
import json, os, hashlib
class StubPW:
    """Sustituye al PorMoneda del runner en modo PW (solo informa por resumen())."""
    def __init__(self, resumen): self._r = resumen
    def resumen(self): return self._r
class PMUnion:
    """Union de las configs X y F (misma interfaz que PorMoneda para lo que usa f7_frec_k6r_v7): grupos = union de variantes; bandas/kd EXIGIDOS iguales en X y F (el veto de banda del ejecutor y K_DEEP son por moneda, no por ventana: fail-closed)."""
    def __init__(self, x, f, sha_labels):
        if x.bandas != f.bandas: P._falla(f'PW: bandas distintas entre X y F {x.bandas} vs {f.bandas}: no soportado (veto de banda por moneda)')
        if x.kd != f.kd: P._falla(f'PW: k_deep distinto entre X y F {x.kd} vs {f.kd}: no soportado (K_DEEP por moneda)')
        if x.coins != f.coins: P._falla('PW: monedas distintas entre X y F')
        self.x, self.f, self.coins, self.bandas, self.kd, self.sha_labels = x, f, x.coins, dict(x.bandas), dict(x.kd), sha_labels
        g = {}
        for pm in (x, f):
            for k, cs in pm.grupos.items(): g.setdefault(k, [])
        self.grupos = {k: sorted({c for pm in (x, f) for c in pm.grupos.get(k, [])}) for k in g}
        self.sha = hashlib.sha256((x.sha + f.sha + sha_labels).encode()).hexdigest()
    @property
    def nombre(self): return 'KX_PW_' + self.sha[:8]
    def w_ms(self, coin): return self.x.w_ms(coin)
    def resumen(self): return dict(modo='PW', sha=self.sha, X=self.x.resumen(), F=self.f.resumen(), sha_labels=self.sha_labels)
def carga_pw(env=None):
    """F7_PW_X_CFG / F7_PW_F_CFG (JSON esquema bk_f7_config) + F7_PW_LABELS ({t_w: bool c}) -> (PMX, PMF, PMUnion, labels). Fail-closed si falta alguno. F7_CFG_POR_MONEDA no debe estar fijada."""
    env = dict(os.environ if env is None else env)
    if env.get(P.ENV_CFG, '').strip(): P._falla(f'PW: {P.ENV_CFG} y F7_PW_* a la vez')
    for k in ('F7_PW_X_CFG', 'F7_PW_F_CFG', 'F7_PW_LABELS'):
        if not (env.get(k) and os.path.isfile(env[k])): P._falla(f'PW: falta {k}')
    px = P.desde_env(dict(env, **{P.ENV_CFG: env['F7_PW_X_CFG']})); pf = P.desde_env(dict(env, **{P.ENV_CFG: env['F7_PW_F_CFG']}))
    raw = open(env['F7_PW_LABELS'], 'rb').read(); lab = {int(k): bool(v) for k, v in json.loads(raw).items()}
    return px, pf, PMUnion(px, pf, hashlib.sha256(raw).hexdigest()), lab
