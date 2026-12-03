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
        self.traza[int(m.mid)] = k[1]; return h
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
