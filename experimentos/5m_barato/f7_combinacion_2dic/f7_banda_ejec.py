#!/usr/bin/env python3
"""f7_banda_ejec.py (engineer 2-Dic noche, ENMIENDA B/C) -- banda de L del ejecutor REAL en el simulador. En el ejecutor (bk_k6r.ExpBKK6R.k_no_armar, hook [HOOK-K] de experimento_maker_h47.py:1219/1259) la banda es un VETO que se evalua primero:
`if veto_banda(banda, objetivo): return True` => en el alta no se arma y en un repegado con objetivo fuera de banda la orden previa SIGUE VIVA. El simulador historico (k6r_sim.aplica_banda) anulaba el objetivo H35 (None) y la orden viva se CANCELABA ('cancela_banda'): otra dinamica.
Esta funcion parchea la clase del hook del simulador para que haga lo que el ejecutor. Pura: sin red, sin ficheros."""


def instala(HookCls, veto_banda, banda_de):
    """Sustituye HookCls.no_armar por una version que consulta veto_banda(banda_de(m.coin), L) antes que el original. Devuelve una funcion `restaura()` (para tests)."""
    orig = HookCls.no_armar

    def no_armar(self, m, k, t, L):
        if veto_banda(banda_de(getattr(m, 'coin', None)), L):
            return True
        return orig(self, m, k, t, L)
    HookCls.no_armar = no_armar

    def restaura():
        HookCls.no_armar = orig
    return restaura
