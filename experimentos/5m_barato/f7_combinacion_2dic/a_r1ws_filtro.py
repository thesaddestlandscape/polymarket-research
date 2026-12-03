#!/usr/bin/env python3
"""a_r1ws_filtro.py (3-Dic, engineer; A_R1ws capturabilidad, contrato MC-AR1WS-CAPT-v1 C2) -- piezas PURAS del filtro A en el simulador de B.
A = (bid del token 15m del MISMO activo y lado, ultimo q con RECEPCION <= t_dec) - L <= TH (0,03). L = nuestro nivel de puja (= precio de relleno pc de la poblacion).
R1ws (solo variante, no discrimina en la poblacion) = vol30ws >= 26 acciones de trades WS del mercado 5m en (t-30 s, t] (recepcion) y hora UTC(t) >= 4.
Causalidad: solo datos con rx <= t (t = instante de decision del simulador = evento + D_DEC); NUNCA se mira el relleno. Faltante (sin 15m, sin bid, bid<=0 invalido) => NO armar (fail-closed) y se cuenta (missing != 0).
Modos (A_R1WS_MODE): off (identidad con f7_runner_v6) | A (veto en alta y en repegado; en un repegado vetado la orden viva SIGUE) | A_alta (solo alta) | AR1 (A y R1ws) .
Solo simulacion: 0 ordenes, 0 red. Los datos vienen de a15_DIA.npz (a_r1ws_prep.py)."""
import os
import numpy as np

PREP = os.environ.get('A_R1WS_PREP', '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/a_r1ws_3dic/prep/')
MODOS = ('off', 'A', 'A_alta', 'AR1')
TH_DEF = 0.03
VOL30_MIN = 26.0
H_MIN = 4


class Prep:
    """Series del dia indexadas por (ACTIVO, fin_15m_s, lado) -> (t ms rx ascendente, bid) y trades 5m por mid -> (t, cumsz)."""

    def __init__(self, z):
        act, marco, lado, mid, fin = z['tok_act'], z['tok_marco'], z['tok_lado'], z['tok_mid'], z['tok_fin']
        bk, bt, bv = z['b_k'].astype(np.int64), z['b_t'], z['b_v']
        self.s15 = {}
        if len(bk):
            ks, st = np.unique(bk, return_index=True); en = np.append(st[1:], len(bk))
            for k, a, b in zip(ks, st, en):
                self.s15[(str(act[k]), int(fin[k]), str(lado[k]))] = (bt[a:b], bv[a:b])
        tk, tt, tz = z['t_k'].astype(np.int64), z['t_t'], z['t_sz']
        self.tr = {}
        if len(tk):
            by = {}
            for k in np.unique(tk):
                by.setdefault(str(mid[k]), []).append(k)
            for m_, ks_ in by.items():
                idx = np.concatenate([np.where(tk == k)[0] for k in ks_])
                o = np.lexsort((np.arange(len(idx)), tt[idx])); idx = idx[o]
                self.tr[m_] = (tt[idx], np.concatenate([[0.0], np.cumsum(tz[idx].astype(np.float64))]))

    @staticmethod
    def desde_dia(d, ruta=None):
        return Prep(np.load((ruta or PREP) + f'a15_{d}.npz', allow_pickle=True))

    def bid15(self, coin, fin5_s, lado, t_ms):
        """-> (bid | None, causa). fin15 = techo a multiplo de 900 s del fin del 5m."""
        fin15 = -(-int(fin5_s) // 900) * 900
        s = self.s15.get((str(coin).upper(), fin15, str(lado)))
        if s is None:
            return None, 'sin_15m'
        j = int(np.searchsorted(s[0], int(t_ms), side='right')) - 1
        if j < 0:
            return None, 'sin_q_previo'
        b = float(s[1][j])
        if not np.isfinite(b) or b <= 0:
            return None, 'bid_invalido'
        return b, None

    def vol30(self, mid, t_ms):
        s = self.tr.get(str(mid))
        if s is None:
            return 0.0
        t, c = s
        i1 = int(np.searchsorted(t, int(t_ms), side='right')); i0 = int(np.searchsorted(t, int(t_ms) - 30000, side='right'))
        return float(c[i1] - c[i0])


def hora_utc(t_ms):
    return int((int(t_ms) // 3600000) % 24)


def evalua(prep, modo, th, coin, mid, fin5_s, lado, L, t_ms):
    """-> dict(veto: bool, b15, lvl, A: bool|None, causa, vol30). veto = True => NO armar. modo 'off' nunca veta."""
    r = dict(veto=False, b15=np.nan, lvl=np.nan, A=None, causa=None, vol30=np.nan)
    if modo == 'off':
        return r
    b, causa = prep.bid15(coin, fin5_s, lado, t_ms)
    if b is None:
        r.update(veto=True, causa=causa); return r
    lvl = round(b - float(L), 6)
    a = bool(lvl <= th + 1e-9)
    r.update(b15=b, lvl=lvl, A=a)
    if not a:
        r['veto'] = True; r['causa'] = 'A_falso'; return r
    if modo == 'AR1':
        v = prep.vol30(mid, t_ms); r['vol30'] = v
        if not (v >= VOL30_MIN and hora_utc(t_ms) >= H_MIN):
            r['veto'] = True; r['causa'] = 'R1ws_falso'
    return r


class Filtro:
    """Estado del filtro en un proceso: prep, modo, th y el LOG de decisiones (una fila por llamada del hook)."""

    def __init__(self, prep, modo, th=TH_DEF):
        assert modo in MODOS, modo
        self.prep, self.modo, self.th = prep, modo, float(th); self.log = []

    def decide(self, m, k, t, L):
        """True = vetar. alta = m.o is None (el hook se llama en el alta con m.o None y en el repegado con la orden viva)."""
        alta = getattr(m, 'o', None) is None
        if self.modo == 'off' or (self.modo == 'A_alta' and not alta):
            return False
        lado = 'YES' if int(k) == int(m.ku) else 'NO'
        r = evalua(self.prep, self.modo, self.th, m.coin, m.mid, m.fin, lado, L, t)
        self.log.append((str(m.mid), int(k), lado, str(m.coin), int(t), float(L), bool(alta), bool(r['veto']), r['b15'], r['lvl'], r['causa'], r['vol30']))
        return bool(r['veto'])

    COLS = ('mid', 'k', 'lado', 'coin', 't', 'L', 'alta', 'veto', 'b15', 'lvl', 'causa', 'vol30')


def instala(F7BE, filtro):
    """Sustituye F7BE.instala (el runner v6 la llama tras cargar el simulador) por una que, tras instalar la banda del ejecutor, anade el veto A DESPUES de la banda (veto de banda = decision previa, como en el ejecutor) y ANTES del resto
    (FSM/Calma/V5/V6: un lado vetado por A no cuenta como rearmado). Devuelve la funcion original para restaurar (tests)."""
    orig = F7BE.instala

    def instala_a(HookCls, veto_banda, banda_de):
        rest = orig(HookCls, veto_banda, banda_de)
        interno = HookCls.no_armar

        def no_armar(self, m, k, t, L):
            if veto_banda(banda_de(getattr(m, 'coin', None)), L):
                return True
            if filtro.decide(m, k, t, L):
                return True
            return interno(self, m, k, t, L)
        HookCls.no_armar = no_armar

        def restaura():
            HookCls.no_armar = interno; rest()
        return restaura
    F7BE.instala = instala_a
    return orig
