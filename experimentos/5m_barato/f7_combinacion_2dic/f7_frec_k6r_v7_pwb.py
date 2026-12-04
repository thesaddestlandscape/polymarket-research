"""f7_frec_k6r_v7_pwb.py (engineer 3-Dic) -- DERIVADO SIN LANZAR (pendiente /code-review): f7_frec_k6r_v7_pw.fuente() (sellado, sin editar) + 2 sustituciones exactas para bandas distintas entre X y F (f7_porventana_banda)."""
import f7_frec_k6r_v7_pw as B
S = [("PMX, PMF, PMC, LABELS = F7PW.carga_pw()  ", "import f7_porventana_banda as F7PWB; PMX, PMF, PMC, LABELS = F7PWB.carga_pw()  "),
     ("    F7BE.instala(KS.HookK6R, BKR.veto_banda, (lambda coin: PMC.bandas.get(str(coin).lower(), 'vigente')) if PMC is not None else (lambda coin: BD))",
      "    F7PWB.instala_banda(KS.HookK6R, BKR.veto_banda, PMX, PMF, LABELS)")]
def fuente():
    s = B.fuente()
    for old, new in S:
        if s.count(old) != 1: raise SystemExit(f'ancla {old[:40]!r} aparece {s.count(old)} veces (se exige 1): fail-closed')
        s = s.replace(old, new)
    return s
