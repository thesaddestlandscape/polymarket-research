#!/usr/bin/env python3
"""f7_deepc.py (E-2, F7 tanda2, engineer 2-Dic) -- logica PURA (numpy/pandas, sin motor) del P1v-DEEP CONDICIONADO + E1b S1 (spec F7_INVENTARIO_Y_PLAN_TANDA2_2dic 3.1 E-2 y CONTRATO_DATOS C.1).
Para cada orden cancelada por regla SIN relleno (motivo_fin=='regla', q~0):
  quien == 'CALMA' (disparo mas temprano SOLO Calma, 1-2 bps)  => modo DEEPC: orden nueva de `size` acciones a Ld = L-1 tick que
        - se DECIDE en tau + D_DEC y LLEGA en t_arr' = tau + D_DEC + LA(moneda)  (LA de las latencias vigentes declaradas de la SIM-L, NO t_end),
        - vive hasta min(t_arr'+H, t_arr de la siguiente orden del lado, fin*1000 - T_STOP, 1.er disparo adverso de V5|V6|G250 desde t_arr' + D_DEC) y se cancela con cola LC
          (t_end' = min(decision de cancelacion + LC, fin*1000): rellenos posibles durante el vuelo de la cancelacion); la orden SIGUE SUJETA A LAS REGLAS (quien solo registra el disparo mas temprano),
        - y NO se arma si V5|V6|G250 tienen no_armar activo en la decision (regla del ejecutor para alta/repegado: E1b S1 tambien impide repegar tras 2 bps),
        - el relleno lo da run_segment(k, Ld, t_arr', t_end', size, 'BASE') del MOTOR (cola/profundidad), no el precio.
  quien incluye V5, V6 o G250 (>=2 bps)                       => modo RETIRA (E1b S1 = V6): fila con q = 0, no se repega.
  sin `tau`/`quien` para la orden                              => modo 'SIN_TAU' (cuenta aparte: nunca se imputa).
Columnas de salida = las de deep_DIA.pkl + t_dec, modo, trigger, corte. DEEPC + RETIRA + SIN_TAU = ordenes por regla sin relleno (identidad comprobable).
Deviation declarada del literal de la spec: el no_armar en la decision (arriba) y `corte` configurable (F7_DEEPC_CORTE; por defecto V5,V6,G250 = spec literal; incluir CALMA lo hace mas conservador)."""
import numpy as np
import pandas as pd

D_DEC = 3
COLS = ['mid', 'lado', 'k', 'coin', 'n_ord', 'L', 'Ld', 'hold', 't_arr', 't_end', 'q', 'tf', 'gana', 'fin', 'size', 'status', 't_dec', 'modo', 'trigger', 'corte']
DISPAROS_RETIRA = ('V5', 'V6', 'G250')
MIN_ACC = 5.0


def clasifica(quien):
    """'CALMA' -> DEEPC; cualquier combinacion con V5/V6/G250 -> RETIRA; vacio/None -> SIN_TAU."""
    if not quien:
        return 'SIN_TAU'
    partes = set(str(quien).split('+'))
    if partes & set(DISPAROS_RETIRA):
        return 'RETIRA'
    return 'DEEPC' if partes == {'CALMA'} else 'SIN_TAU'


def tick_prev(L0):
    """Ld = L - 1 tick (0,01 si L>0,04; si no 0,001), como f7_frec_k6r._f7_deep."""
    return round(L0 - 0.01, 2) if L0 > 0.04 + 1e-9 else round(L0 - 0.001, 3)


def primer_disparo(jadv, t0, t1):
    """Primer tick adverso con t0 <= tau <= t1 (misma semantica que variantes_b.primer_disparo). None si no hay."""
    j = np.asarray(jadv, np.int64)
    i = np.searchsorted(j, t0, side='left')
    return int(j[i]) if i < len(j) and j[i] <= t1 else None


def ventana_deepc(tau, LA, LC, H, t_sig, fin_ms, ts_ms, t_corte=None):
    """-> (t_arr', t_dec_cancel, t_end', corte). t_dec_cancel = min(t_arr'+H, t_sig, fin*1000 - T_STOP, t_corte + D_DEC); t_end' = min(t_dec_cancel + LC, fin*1000)."""
    t_arr = int(tau) + D_DEC + int(LA)
    c = {'H': t_arr + int(H), 'T_STOP': fin_ms - ts_ms}
    if t_sig is not None and t_sig == t_sig:
        c['siguiente'] = int(t_sig)
    if t_corte is not None:
        c['regla'] = int(t_corte) + D_DEC
    corte = min(c, key=lambda n: c[n])
    tdc = int(min(c.values()))
    return t_arr, tdc, int(min(tdc + int(LC), fin_ms)), corte


def deepc_filas(R, quien, tau, adv, no_armar, LA_por_coin, LC_por_coin, run_segment, ts_ms, Hs, corte_set=DISPAROS_RETIRA):
    """R: ordenes del motor (columnas del ordenes_*.pkl). quien/tau: {(mid,n_ord): ...}. adv(nom, coin, lado)->array de ticks adversos; no_armar(nom, coin, lado, t)->bool (solo V5/V6/G250);
    run_segment(k, L, t_arr, t_end, size) -> (q, tf, status). Devuelve DataFrame COLS."""
    Rs = R.sort_values(['mid', 'lado', 't_arr'], kind='stable')
    nx = Rs.groupby(['mid', 'lado']).t_arr.shift(-1)
    out = []
    for r, tn in zip(Rs.itertuples(), nx.values):
        if r.motivo_fin != 'regla' or float(r.q) > 1e-3:
            continue
        key = (r.mid, int(r.n_ord)); qn = quien.get(key); ta0 = tau.get(key)
        modo = clasifica(qn) if ta0 is not None else 'SIN_TAU'
        coin = str(r.coin); L0 = float(r.L); Ld = tick_prev(L0); gana = float(r.gana) if r.gana == r.gana else np.nan
        for H in Hs:
            base = (r.mid, r.lado, int(r.k), coin, int(r.n_ord), L0, Ld, int(H))
            fin_t = (int(r.fin), float(r.size))
            if modo != 'DEEPC':
                out.append(base[:8] + (np.nan, np.nan, 0.0, np.nan, gana) + fin_t + (modo.lower(), (int(ta0) + D_DEC if ta0 is not None else np.nan), modo, str(qn or ''), '')); continue
            LA = LA_por_coin[coin.upper()]; LC = LC_por_coin[coin.upper()]
            t_dec = int(ta0) + D_DEC
            if Ld <= 0 or float(r.size) < MIN_ACC - 1e-9:
                out.append(base[:8] + (np.nan, np.nan, 0.0, np.nan, gana) + fin_t + ('sin_orden', t_dec, 'DEEPC', 'CALMA', '')); continue
            if any(no_armar(n, coin, r.lado, t_dec) for n in DISPAROS_RETIRA):
                out.append(base[:8] + (np.nan, np.nan, 0.0, np.nan, gana) + fin_t + ('bloq_no_armar', t_dec, 'DEEPC', 'CALMA', '')); continue
            t_arr0 = t_dec + int(LA)
            cands = [primer_disparo(adv(n, coin, r.lado), t_arr0, t_arr0 + int(H) + int(LC) + 100000) for n in corte_set]       # disparo propio DESPUES de llegar (ventana holgada; ventana_deepc lo acota con min())
            cands = [c for c in cands if c is not None]
            t_arr, tdc, t_end, corte = ventana_deepc(ta0, LA, LC, H, tn, int(r.fin) * 1000, ts_ms, min(cands) if cands else None)
            if tdc <= t_arr:
                out.append(base[:8] + (t_arr, t_end, 0.0, np.nan, gana) + fin_t + ('sin_ventana', t_dec, 'DEEPC', 'CALMA', corte)); continue
            q, tf, st = run_segment(int(r.k), Ld, t_arr, t_end, float(r.size))
            out.append(base[:8] + (t_arr, t_end, float(q), (float(tf) if tf is not None else np.nan), gana) + fin_t + (str(st), t_dec, 'DEEPC', 'CALMA', corte))
    return pd.DataFrame(out, columns=COLS)
