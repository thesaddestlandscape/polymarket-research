#!/usr/bin/env python3
"""f7_porm.py (engineer 2-Dic noche, F7) -- VARIANTE POR MONEDA en el SIMULADOR, como el ejecutor real (bk_por_moneda.PoliticaPorMoneda + bk_f7_config.efectiva).
El simulador (engine_v5_ms2 + SIM-L + K6R + FREC + PCP) tenia UNA variante por proceso repartida en 5 puntos globales: (1) ConfigK6R + POLITICAS_K6 (K_SEM/Calma/F), (2) HookFrec (W del re-arme), (3) modulo PCP (G250/HOLD),
(4) aplica_banda (banda de L), (5) K_DEEP (KMON, ya por moneda). Aqui cada punto se enruta POR MONEDA desde UNA config con el MISMO esquema que `bk_f7_config` (BASE + por_moneda), validada por `bk_f7_config.valida` y leida con
`bk_f7_config.efectiva` (UNA fuente de verdad con el ejecutor). Lo que es COMPARTIDO en el ejecutor lo sigue siendo en el sim: hilo unico (`busy`), cupo de vivas (MAXV), tope por slug (F7_SLUG_CAP) y el motor de libro/cola:
el router decide POR MONEDA pero NO toca ese estado, que vive en el simulador (b_policy_sim) y es global.
Piezas (todo ADITIVO: no edita ni importa-con-efecto lo firmado; con F7_CFG_POR_MONEDA ausente el runner v5 ejecuta el camino v4 sin tocar nada):
  * `desde_env()`            -> PorMoneda | None.  F7_CFG_POR_MONEDA=<json> (esquema bk_f7_config). Fail-closed: fichero ilegible/invalido => SystemExit; BTC rechazado por bk_f7_config.
  * `HookPorMoneda`          -> router sobre sub-hooks COMPLETOS (HookRF5 -> PCP -> K6R) uno por variante distinta (k_sem, calma, f, g250, hold). Despacha por `m.coin`; misma interfaz que el hook del sim. Moneda sin variante => KeyError.
  * `FrecPM`                 -> HookFrec con W por moneda (el resto de flags, comunes).
  * `obj_fn`                 -> objetivo H35 con la banda DE LA MONEDA (mismo criterio que k6r_sim.aplica_banda).
  * `traduce_a_env`          -> config uniforme -> entorno de la ruta v4 (prueba de identidad / cola).
Solo simulacion: 0 ordenes, 0 red."""
import hashlib
import json
import os
import sys

BKE = '/root/polymarket-research-dev-bk-f4/experimentos/5m_barato/b_k_ejecutor'
if BKE not in sys.path:
    sys.path[:0] = [BKE]

ENV_CFG = 'F7_CFG_POR_MONEDA'
ENV_CONFLICTO = ('F7_KSEM', 'F7_CALMA', 'K6R_F', 'K6R_BANDA', 'K6R_KDEEP', 'F4_G250', 'F4_HOLD', 'F4_PL2_SHIFT_S', 'F7_DEEP', 'F7_DEEP_V2', 'K6R_ARM', 'FREC_BANDA')   # UNA sola fuente (como a_argv del ejecutor): si la config manda, estas no pueden venir por entorno
CAMPOS_GRUPO = ('k_sem', 'calma', 'f', 'g250', 'hold_ms')                      # lo que cambia el hook (HookRF5 + PCP + K6R); banda, W y K_DEEP no
NOMBRES_F = {'F1': 'F1', 'F3': 'F3', 'ninguno': None}


class PMError(SystemExit):
    pass


def _falla(msg):
    raise PMError('F7 por-moneda: ' + msg + ' (fail-closed)')


class PorMoneda:
    """Config por moneda ya validada. `ef` = bk_f7_config.efectiva (dict moneda -> variante). Inmutable por convencion."""

    def __init__(self, cfg, sha, ruta, ef):
        self.cfg, self.sha, self.ruta, self.ef = cfg, sha, ruta, ef
        self.coins = tuple(ef)
        g = {}
        for c, e in ef.items():
            g.setdefault(tuple(e[k] for k in CAMPOS_GRUPO), []).append(c)
        self.grupos = g                                                         # {(k_sem, calma, f, g250, hold): [coins]}
        self.bandas = {c: e['banda'] for c, e in ef.items()}
        self.kd = {c: int(e['k_deep']) for c, e in ef.items() if e['k_deep'] is not None}
        self._w = {}

    def w_ms(self, coin):
        """W (ms) de la moneda: la MISMA funcion del ejecutor (bk_f4_rearme.CfgAck.desde_fuente)."""
        if coin not in self._w:
            import bk_f4_rearme as BR
            self._w[coin] = int(BR.CfgAck.desde_fuente(self.ef[coin]['w']).w)
        return self._w[coin]

    @property
    def nombre(self):
        return 'KX_PORMONEDA_' + self.sha[:8]

    def resumen(self):
        return dict(sha=self.sha, ruta=self.ruta, efectiva=self.ef, grupos={'|'.join(map(str, k)): v for k, v in self.grupos.items()}, w_ms={c: self.w_ms(c) for c in self.ef}, bandas=self.bandas, k_deep=self.kd)


def valida_cfg(d):
    """dict -> (config validada por bk_f7_config, efectiva). Cualquier ConfigError => PMError."""
    import bk_f7_config as C
    try:
        c = C.valida(d)
    except C.ConfigError as e:
        _falla(f'config invalida: {e}')
    return c, C.efectiva(c)


def desde_env(env=None):
    """-> PorMoneda | None (ruta v4). Con la config presente: sin variables conflictivas y ack obligatorio (REARM_MODE=ack, igual que el ejecutor F4)."""
    env = os.environ if env is None else env
    ruta = env.get(ENV_CFG, '').strip()
    if not ruta:
        return None
    mal = [k for k in ENV_CONFLICTO if str(env.get(k, '')).strip() not in ('', '0')]
    if mal:
        _falla(f'{ENV_CFG} y {mal} a la vez: una sola fuente de configuracion')
    if env.get('REARM_MODE') != 'ack':
        _falla('exige REARM_MODE=ack (la config del ejecutor monta el re-arme por ack)')
    try:
        raw = open(ruta, 'rb').read()
        d = json.loads(raw)
    except (OSError, ValueError) as e:
        _falla(f'{ruta}: no se puede leer/parsear ({type(e).__name__})')
    c, ef = valida_cfg(d)
    return PorMoneda(c, hashlib.sha256(raw).hexdigest(), ruta, ef)


def traduce_a_env(pm):
    """Config con UNA sola variante efectiva => dict de entorno de la ruta v4 (K_DEEP por moneda aparte). Si hay variantes distintas => None (solo el router las simula)."""
    if len(pm.grupos) != 1 or len(set(pm.bandas.values())) != 1 or len({pm.w_ms(c) for c in pm.coins}) != 1:
        return None
    (ks, ca, f, g, h), = pm.grupos
    e = {'F7_KSEM': ks, 'F4_MODE': 'pcp'}
    if ca == 'off':
        e['F7_CALMA'] = 'off'
    if f != 'ninguno':
        e['K6R_F'] = f
    b = next(iter(pm.bandas.values()))
    if b != 'vigente':
        e['K6R_BANDA'] = b
    if g:
        e['F4_G250'] = '1'
        if h:
            e['F4_HOLD'] = str(h)
    if pm.kd:
        e['K6R_KDEEP'] = ','.join(f'{c}={v}' for c, v in sorted(pm.kd.items()))
    e['FREC_W'] = str(pm.w_ms(pm.coins[0]))
    return e


class HookPorMoneda:
    """Router del hook del simulador. `por` = {coin: sub-hook completo}; cada sub-hook ya lleva HookRF5 + PCP + K6R de SU variante. Estado de decision SOLO en los sub-hooks (por (mercado,lado)); el estado compartido del
    ejecutor (hilo, cupo, tope por slug) esta en el simulador y no pasa por aqui."""

    def __init__(self, por, subs):
        object.__setattr__(self, 'por', {str(c).lower(): h for c, h in por.items()})
        object.__setattr__(self, 'subs', list(subs))

    def _s(self, m):
        try:
            return self.por[str(m.coin).lower()]
        except KeyError:
            raise KeyError(f'moneda {m.coin!r} sin variante efectiva (monedas: {tuple(self.por)}): fail-closed')

    # --- interfaz del simulador (replay_variantes / siml / k6r_sim)
    def extra_events(self, m, DEC):
        return self._s(m).extra_events(m, DEC)

    def no_armar(self, m, k, t, L):
        return self._s(m).no_armar(m, k, t, L)

    def cancela(self, m, o, trx):
        return self._s(m).cancela(m, o, trx)

    def t_end(self, m, o, trx):
        return self._s(m).t_end(m, o, trx)

    def registra(self, m, o, trx):
        return self._s(m).registra(m, o, trx)

    def k6_cierra(self, m, o, t):
        return self._s(m).k6_cierra(m, o, t)

    def f5_primera(self, m, k, t):
        return self._s(m).f5_primera(m, k, t)

    def key(self, m, o):
        return self._s(m).key(m, o)

    @property
    def comps(self):                                                            # SIM-L dec='R' ancla los despertares en los saltos de TODAS las monedas de TODOS los componentes: no definido por moneda => no soportado
        raise NotImplementedError('dec=R (A-reinicio) no esta soportado por moneda (anclas_binance): fail-closed')

    @property
    def quien(self):
        return {k: v for h in self.subs for k, v in h.quien.items()}

    @property
    def tau(self):
        return {k: v for h in self.subs for k, v in h.tau.items()}


def instala_pcp_por_variante(K5, PV, env_base, grupos):
    """Para cada variante: envuelve el construye_hook LIMPIO en HookPCPV con SU Cfg (F4_G250/F4_HOLD de la variante; resto del entorno global: F4_MODE=pcp, F4_UP, F4_SEED, F4_DDEC...). -> {clave_grupo: constructor}.
    Restaura K5.construye_hook al limpio. Las variantes sin G250 tambien llevan PCP (cancela por V5/V6/Calma con la latencia de cancelacion prioritaria), como el ejecutor (PCP es global; G250/HOLD son por moneda)."""
    limpio = K5.construye_hook
    out = {}
    try:
        for clave in grupos:
            ks, ca, f, g, h = clave
            env = dict(env_base)
            env['F4_G250'] = '1' if g else '0'
            env['F4_HOLD'] = str(int(h))
            K5.construye_hook = limpio
            PV.instala(K5, PV.CfgV(env))
            out[clave] = K5.construye_hook
    finally:
        K5.construye_hook = limpio
    return out


def construye_router(K5, KS, BKR, PM_, ctors, a, k):
    """Construye UN sub-hook por variante con los argumentos de construye_hook de la llamada del simulador (`a`, `k` ya con el nombre de politica de SU variante) y los envuelve en HookK6R. -> (router, [sub-hooks K6R])."""
    subs, por = [], {}
    for clave, (ctor, cfg_k6r, nombre) in ctors.items():
        aa = list(a)
        aa[0] = nombre
        hk = ctor(*aa, **k)
        h = KS.HookK6R(hk, cfg_k6r)
        subs.append(h)
        for c in PM_.grupos[clave]:
            por[c] = h
    return HookPorMoneda(por, subs), subs


def frec_por_moneda(FM, flags_base, pm, d_env_ms, dia):
    """HookFrec cuyo W (espera tras la confirmacion de cancelacion) es el de cada moneda; floor/histeresis/semilla comunes."""
    class FrecPM(FM.HookFrec):
        def __init__(self, *a, **k):
            super().__init__(*a, **k)
            d = flags_base.resumen()
            self.fl = {c: FM.FlagsFrec(rearm=d['rearm'], tvis_floor_ms=d['tvis_floor_ms'], w_ms=pm.w_ms(c), hyst_up=d['hyst_up'], hyst_down=d['hyst_down'], banda=d['banda'], clase=d['clase'], seed=d['seed']) for c in pm.coins}
            self.f0 = self.f

        def ctx(self, m, o, t, motivo, lc, asentar_total):
            f = self.fl.get(str(m.coin).lower())
            if f is None:
                raise KeyError(f'moneda {m.coin!r} sin W efectivo: fail-closed')
            self.f = f
            try:
                return super().ctx(m, o, t, motivo, lc, asentar_total)
            finally:
                self.f = self.f0
    return FrecPM(flags_base, d_env_ms=d_env_ms, dia=dia)


def obj_fn(ns, bandas, BANDAS):
    """OBJ(m, b, a) = objetivo H35 con la banda de la moneda de `m` (None => vigente, sin cambio). Misma condicion que k6r_sim.aplica_banda. `ns` = espacio del simulador (late-binding de `objetivo_h35`)."""
    rang = {str(c).lower(): BANDAS[b] for c, b in bandas.items()}

    def OBJ(m, b, a):
        o = ns['objetivo_h35'](b, a, m.kx)
        r = rang.get(str(m.coin).lower())
        if r is None:
            return o
        lo, hi = r
        return o if (o is not None and lo - 1e-9 <= o <= hi + 1e-9) else None
    return OBJ


ANCLA_OBJ = 'objetivo_h35(b, a, m.kx)'


def parchea_obj(src):
    """b_policy_sim parcheado: el unico sitio que calcula el objetivo pasa a `OBJ(m, b, a)` (ancla UNICA o fail-closed)."""
    if src.count(ANCLA_OBJ) != 1:
        _falla(f'ancla {ANCLA_OBJ!r} aparece {src.count(ANCLA_OBJ)} veces (se exige 1)')
    return src.replace(ANCLA_OBJ, 'OBJ(m, b, a)')


def sha_modulo():
    return hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest()
