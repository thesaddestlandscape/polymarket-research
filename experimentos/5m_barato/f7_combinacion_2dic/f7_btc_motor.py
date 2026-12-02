#!/usr/bin/env python3
"""f7_btc_motor.py (engineer 2-Dic noche; F7-BTC) -- parches de CARGA/EJECUCION BTC que importan los ficheros GENERADOS f7_frec_k6r_v6_btc.py y f7_runner_v6_btc.py (f7_btc_gen.py). Todo aditivo: no edita bk_*, rf5_*, k6r_sim, siml ni los runners/frec de B.
Contenido: (1) config de politica BTC con ejes Calma y V6 (B tiene V6 siempre ON; BTC real = V6 OFF) con nombre unico por combinacion; (2) latencia BTC `up` y ack de re-arme = MEZCLA EMPIRICA POR RUN (bk_lat_btc_mezcla; cada run pesa igual: se remuestrea cada run a M cuantiles
y se concatena) con cota sup/inf y, opcionalmente, UN solo run (F7_BTC_RUN=i) para el rango por run; (3) escalas de sensibilidad de umbrales Calma/V5/V6 (F7_BTC_SCALE='calma=2,v6=0.5,...'); (4) guardas fail-closed (firma sha, set BTC, anclas congeladas, dia fuera de DEV/EVAL, F3).
Limites DECLARADOS: (a) la SIM-L de COLOCACION (l1/LA/LC/PB/CB) sale de la tabla FIRMADA (central unico por construccion de la firma); el modelo por run solo aplica a `up` (cancelacion PCP) y al ack de re-arme; (b) `lag` de visibilidad de relleno (canal usuario) = el de tvis ETH/SOL/XRP (p99 9,25 ms): BTC tiene ack/canal usuario mas lentos -> sesgo optimista no medido."""
import hashlib
import os
import sys

import numpy as np

BKE_F4 = '/root/polymarket-research-dev-bk-f4/experimentos/5m_barato/b_k_ejecutor'
M_CUANTILES = 400
NOMBRES_ESCALA = ('calma', 'v5', 'v6')


class F7BtcError(SystemExit):
    pass


def _asegura_path():
    if BKE_F4 not in sys.path:
        sys.path.append(BKE_F4)


def escalas(env=os.environ):
    """F7_BTC_SCALE='calma=2,v6=0.5' -> {calma: 2.0, v5: 1.0, v6: 0.5}; solo {0.5, 1, 2}; claves desconocidas => error (fail-closed). G250 se escala con F4V_G_THR (global del motor, ya existente)."""
    out = {k: 1.0 for k in NOMBRES_ESCALA}
    for kv in (env.get('F7_BTC_SCALE') or '').split(','):
        if not kv.strip():
            continue
        k, v = kv.split('=')
        k, v = k.strip().lower(), float(v)
        if k not in out or v not in (0.5, 1.0, 2.0):
            raise F7BtcError(f'F7_BTC_SCALE {kv!r}: claves {NOMBRES_ESCALA}, factores 0.5/1/2')
        out[k] = v
    return out


def aplica_escalas(esc, VB, CG):
    """Escala IN-PROCESS los umbrales (bps) de V5/V6 (variantes_b) y Calma (calma_gate); devuelve lo aplicado. Solo en el proceso de la sim (no toca ficheros)."""
    VB.V5['thr_bps'] = 3.0 * esc['v5']
    VB.V6['thr_bps'] = 2.0 * esc['v6']
    CG.TH_BPS = 1.0 * esc['calma']
    return dict(v5_thr_bps=VB.V5['thr_bps'], v6_thr_bps=VB.V6['thr_bps'], calma_th_bps=CG.TH_BPS)


def config_btc(BKR, env=os.environ):
    """Factoria sustituta de bk_k6r.ConfigK6R para BTC. Calma on/off por la sim (F7_CALMA), V6 por F7_BTC_V6 (off|on), F in {ninguno, F1} (F3 NO existe: ValueError), banda vigente|G0. k_deep BTC por K6R_KDEEP (el frec ya lo aplica a KMON)."""
    class ConfigK6RBTCF7(BKR.ConfigK6R):
        def __init__(self, k_sem, calma, f, banda):
            if f == 'F3':
                raise ValueError('F3 no existe para BTC (F3b BTC = None)')
            super().__init__(k_sem, bool(calma), f, banda)
            v6 = (env.get('F7_BTC_V6') or 'off')
            if v6 not in ('on', 'off'):
                raise ValueError(f'F7_BTC_V6 {v6!r}')
            self.v6 = v6 == 'on'

        @property
        def nombre_politica(self):
            return f"KXB_{self.f}_V5{'V6' if self.v6 else ''}{'_CALMA' if self.calma else ''}"

        def fila_tabla(self):
            regla = {'F1': 'F1', 'ninguno': None}[self.f]
            fila = (regla, True, self.v6, 74, False)
            return fila + (300,) if self.calma else fila

        def resumen(self):
            return dict(super().resumen(), ruta='B_BTC_F7', v5=True, v6=self.v6, calma=self.calma)
    return ConfigK6RBTCF7


class MezclaPorRun:
    """Wrapper determinista sobre bk_lat_btc_mezcla.MezclaBTC: arrays `up` (cancel_ex) y `ack` (cancel_ack) con el MISMO peso por run (remuestreo a M cuantiles por run)."""

    def __init__(self, cota, glob_, run=None, min_runs=4):
        _asegura_path()
        import bk_lat_btc_mezcla as ML
        self.m = ML.MezclaBTC(cota, glob_)
        if self.m.n_runs < min_runs:
            raise F7BtcError(f'BTC: {self.m.n_runs} runs < {min_runs} (fail-closed)')
        self.cota, self.run = cota, run
        runs = self.m.runs if run is None else [self.m.runs[int(run)]]
        q = (np.arange(M_CUANTILES) + 0.5) / M_CUANTILES
        self.up = np.concatenate([np.quantile(r['cancel_ex'], q) for r in runs])
        self.ack = np.concatenate([np.quantile(r['cancel_ack'], q) for r in runs])
        self.runs = [r['run'] for r in runs]

    def resumen(self):
        return dict(cota=self.cota, runs_usados=self.runs, n_runs_total=self.m.n_runs, up_p50_p90=np.percentile(self.up, [50, 90]).round(1).tolist(), ack_p50_p90=np.percentile(self.ack, [50, 90]).round(1).tolist(),
                    sha_anclas=self.m.sha_anclas, rango_central_cancel_ack=self.m.rango_central('cancel_ack'), confirmatorio=bool(self.m.n_runs >= 8), M=M_CUANTILES)


def instala_latencia_btc(cfg, PV, FM, glob_, env=os.environ):
    """Anade 'btc' al `up` por moneda del PCP (HookPCPV._up lee cfg.up_por_moneda[coin]) y sustituye la confirmacion de re-arme (MuestrasVigente.ev) por el ack BTC. Devuelve el resumen de la mezcla o None si F4_MODE=off."""
    if getattr(cfg, 'up_por_moneda', None) is None:
        return None
    cota = 'inf' if env.get('F4_UP', '') == 'vigente_inf' else 'sup'
    run = env.get('F7_BTC_RUN')
    mz = MezclaPorRun(cota, glob_, run=(int(run) if run not in (None, '') else None))
    cfg.up_por_moneda['btc'] = mz.up
    base = FM.Muestras                                              # = PV.MuestrasVigente tras PV.instala

    class MuestrasBTC(base):
        def __init__(self, *a, **k):
            super().__init__(*a, **k)
            self.ev = [[float(x), float(x), 0.0, 0.0] for x in mz.ack]       # [rtt, first, up, down]: ack BTC (cancel ack_http) por run
            self.sha = self.sha + '|BTC:' + hashlib.sha256(mz.ack.tobytes()).hexdigest()[:16]
    FM.Muestras = MuestrasBTC
    return mz.resumen()


def guardas_runner(dia, env=os.environ):
    """Fail-closed ANTES de importar el motor: dia en DEV/EVAL (no >=29-N), sin F7_CFG_POR_MONEDA, F in {ninguno,F1}, firma de latencia BTC y anclas congeladas."""
    import f7_btc_cfg as C
    if dia not in C.DIAS_SIM:
        raise F7BtcError(f'F7-BTC: dia {dia} fuera de DEV/EVAL {C.DIAS_SIM} (>=29-N CIEGOS; 18/24 sin cobertura): fail-closed')
    if env.get('F7_CFG_POR_MONEDA'):
        raise F7BtcError('F7-BTC: F7_CFG_POR_MONEDA no soportado (una sola moneda)')
    if env.get('K6R_F', 'ninguno') not in ('ninguno', 'F1'):
        raise F7BtcError('F7-BTC: K6R_F debe ser ninguno|F1 (F3 no existe para BTC)')
    if env.get('F7_COINS'):
        raise F7BtcError('F7-BTC: F7_COINS no aplica (el universo ya es BTC)')
    _asegura_path()
    import bk_k6r_btc as B
    info = B.lee_firma_lat_btc()
    if not info['firma_sha256'].startswith(C.FIRMA_SHA8):
        raise F7BtcError(f"FIRMA_LAT_BTC sha {info['firma_sha256'][:8]} != {C.FIRMA_SHA8}: fail-closed")
    if not info['set_btc_sha256'].startswith(C.SET_BTC_SHA8):
        raise F7BtcError(f"set_btc sha {info['set_btc_sha256'][:8]} != {C.SET_BTC_SHA8}: fail-closed")
    return info
