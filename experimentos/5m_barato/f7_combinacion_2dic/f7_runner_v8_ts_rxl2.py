#!/usr/bin/env python3
"""f7_runner_v8_ts_rxl2.py (engineer, 4-Dic; gate de integridad C2 'relojes') -- SENSIBILIDAD ex vs rx del AHEAD (cola L2). Ejecuta f7_runner_v8_ts.fuente() (SIN EDITAR) tras parchear EN MEMORIA engine_v5_ms2.L2Day.level (fichero dev, NO se edita):
la cola `s0` y las filas L2 del nivel se buscan con el sello de RECEPCION (t_rx = t_ex + D) en vez del de EXCHANGE: level(ta, te) = level_orig(ta - D, te - D) y las filas se devuelven +D (misma escala temporal que los prints). D = F7_AHEAD_RX_MS (por defecto 20 = suelo 'lo'; sin la variable o <=0 -> SystemExit).
Decision y llegada NO cambian (t_dec por rx, t_arr = t_dec + d_alta); prints, libro de llegada y TWAP idem. Solo cambia el reloj con el que se mide cuanta cola hay delante. Sin ordenes: es simulacion. Uso: run_f7_dia_v3.sh con F7_RUNNER=este fichero (celda propia *_RXL2)."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
D = int(os.environ.get('F7_AHEAD_RX_MS', '0') or 0)
if D <= 0:
    raise SystemExit('rxl2: F7_AHEAD_RX_MS (>0, ms) obligatorio: fail-closed')
sys.path[:0] = ['/root/polymarket-research-dev/misiones/5m_barato/sonda1/p2/escalera_B']      # mismo directorio que usa f7_frec_k6r_v7 para engine_v5_ms2 (SIN editarlo)
import engine_v5_ms2 as V5  # noqa: E402  (mismo modulo que importa el frec por sys.modules)
_orig = V5.L2Day.level
def _level_rx(self, token, L, ta, te):
    s0, rows, why = _orig(self, token, L, ta - D, te - D)
    return s0, [(int(a) + D, b, p) for a, b, p in rows], why
V5.L2Day.level = _level_rx
import f7_runner_v8_ts as RT  # noqa: E402
if __name__ == '__main__':
    import f7_runner_v7_pw as RPW
    exec(compile(RT.fuente(), RPW.ORIG, 'exec'), {'__name__': '__main__', '__file__': RPW.ORIG})
