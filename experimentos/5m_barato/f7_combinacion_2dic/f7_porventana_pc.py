"""f7_porventana_pc.py (engineer T_STOP, 4-Dic) -- config por ventana con ETIQUETA POR MONEDA (SIM_PW_ETIQUETA_POR_MONEDA). f7_porventana.py (sellado, SELLO_PW) usa UNA etiqueta por ventana comun a las monedas;
las franjas de J1/J2 difieren por moneda (XRP [2,13), ETH [12,22), SOL [13,21)). Aqui, mismas clases y misma interfaz (carga_pw / frec_por_ventana / construye_router_pw) pero `labels` = {moneda: {t_w: bool}}
y la variante de cada mercado = ('F' si labels[moneda][fin-300] else 'X'). Un fichero PLANO {t_w: bool} (formato de f7_porventana) se replica a todas las monedas: con el, el comportamiento es IDENTICO al sellado.
Etiqueta ausente => 'F' (fail-closed, como el original); moneda sin mapa de etiquetas => error. NO edita f7_porventana.py: lo importa y deriva. Solo simulacion: 0 ordenes, 0 red."""
import hashlib
import json
import os

import f7_porm as P
import f7_porventana as PW0


def variante(labels, m):
    fin = getattr(m, 'fin', None)
    if fin is None:
        raise KeyError('mercado sin fin: fail-closed')
    c = str(m.coin).lower()
    try:
        lab = labels[c]
    except KeyError:
        raise KeyError(f'moneda {c!r} sin etiquetas por ventana: fail-closed')
    return 'F' if lab.get(int(fin) - 300, True) else 'X'


class HookPorVentanaPC(PW0.HookPorVentana):
    def _s(self, m):
        k = (str(m.coin).lower(), variante(self.labels, m))
        try:
            h = self.por[k]
        except KeyError:
            raise KeyError(f'(moneda, variante) {k} sin sub-hook: fail-closed')
        self.traza[m.mid] = k[1]
        return h


def construye_router_pw(K5, KS, BKR, ctorsX, ctorsF, pmX, pmF, labels, a, k):
    subs, por = [], {}
    for v, ctors, pm in (('X', ctorsX, pmX), ('F', ctorsF, pmF)):
        for clave, (ctor, cfg_k6r, nombre) in ctors.items():
            aa = list(a)
            aa[0] = nombre
            h = KS.HookK6R(ctor(*aa, **k), cfg_k6r)
            subs.append(h)
            for c in pm.grupos[clave]:
                por[(c, v)] = h
    return HookPorVentanaPC(por, subs, labels), subs


def frec_por_ventana(FM, flags_base, pmX, pmF, labels, d_env_ms, dia):
    class FrecPW(FM.HookFrec):
        def __init__(self, *a, **k):
            super().__init__(*a, **k)
            d = flags_base.resumen()
            mk = lambda pm, c: FM.FlagsFrec(rearm=d['rearm'], tvis_floor_ms=d['tvis_floor_ms'], w_ms=pm.w_ms(c), hyst_up=d['hyst_up'], hyst_down=d['hyst_down'], banda=d['banda'], clase=d['clase'], seed=d['seed'])
            self.fl = {(c, v): mk(pm, c) for v, pm in (('X', pmX), ('F', pmF)) for c in pm.coins}
            self.f0 = self.f

        def ctx(self, m, o, t, motivo, lc, asentar_total):
            f = self.fl.get((str(m.coin).lower(), variante(labels, m)))
            if f is None:
                raise KeyError(f'moneda {m.coin!r} sin W efectivo: fail-closed')
            self.f = f
            try:
                return super().ctx(m, o, t, motivo, lc, asentar_total)
            finally:
                self.f = self.f0
    return FrecPW(flags_base, d_env_ms=d_env_ms, dia=dia)


StubPW = PW0.StubPW
PMUnion = PW0.PMUnion


def _normaliza(obj, coins):
    """Plano {t_w: bool} -> replicado a cada moneda; anidado {moneda: {t_w: bool}} -> exige TODAS las monedas del brazo."""
    if obj and all(isinstance(v, dict) for v in obj.values()):
        falta = sorted(set(coins) - set(obj))
        if falta:
            P._falla(f'PW-PC: etiquetas sin las monedas {falta}')
        return {str(c).lower(): {int(t): bool(b) for t, b in v.items()} for c, v in obj.items()}
    plano = {int(t): bool(b) for t, b in obj.items()}
    return {str(c).lower(): dict(plano) for c in coins}


def carga_pw(env=None):
    """Igual que f7_porventana.carga_pw pero F7_PW_LABELS admite el formato por moneda. -> (PMX, PMF, PMUnion, labels{moneda: {t_w: bool}})."""
    env = dict(os.environ if env is None else env)
    if env.get(P.ENV_CFG, '').strip():
        P._falla(f'PW: {P.ENV_CFG} y F7_PW_* a la vez')
    for k in ('F7_PW_X_CFG', 'F7_PW_F_CFG', 'F7_PW_LABELS'):
        if not (env.get(k) and os.path.isfile(env[k])):
            P._falla(f'PW: falta {k}')
    px = P.desde_env(dict(env, **{P.ENV_CFG: env['F7_PW_X_CFG']}))
    pf = P.desde_env(dict(env, **{P.ENV_CFG: env['F7_PW_F_CFG']}))
    raw = open(env['F7_PW_LABELS'], 'rb').read()
    lab = _normaliza(json.loads(raw), px.coins)
    return px, pf, PW0.PMUnion(px, pf, hashlib.sha256(raw).hexdigest()), lab
