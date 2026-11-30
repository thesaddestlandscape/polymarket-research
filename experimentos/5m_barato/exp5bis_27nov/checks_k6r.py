#!/usr/bin/env python3
"""checks_k6r.py plan RANKING [N=3] | eval RANKING META OUT -- (30-Nov, engineer) checks de la GANADORA (prereg 3 i-ii): sup, l1_47 y re-simulacion exacta con F y banda REALES en la sim, para los N elegibles de mayor S.
plan: imprime `ID ksem calma F banda` por elegible (la cadena run_k6r_checks.sh simula los brazos). eval: convierte los brazos (k6r_a_eval.convierte) y aplica el MISMO evaluador (evalua_variante) => checks.json {id: {ev_sup_pos, ev_l1_47_pos, resim_exacta_elegible, detalle}}.
Brazos: sup = mode sup; l1_47 = K6R_ARM=l1_47; exacta = K6R_F=<F> K6R_BANDA=<banda> (F/banda DENTRO de la sim; se evalua con f=ninguno, banda=vigente). Falta un brazo => check None (nunca True por defecto)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
SEL = {'K6R_CALMA': ('K6R', 'on'), 'K6R_SINCALMA': ('K6R', 'off'), 'K6R30_CALMA': ('K6R30', 'on'), 'K6R30_SINCALMA': ('K6R30', 'off'), 'K6V2_F3_CALMA': ('K6', 'on')}
def elegibles(ranking, n):
    r = json.load(open(ranking)); idx = {x['id']: x for x in r['ranking']}
    return [i for i in sorted(r['elegibles'], key=lambda i: -(idx[i].get('S') or -1e9))][:n]
import re
def desarma_kd(base):
    """'K6R_CALMA_kd1' -> ('K6R_CALMA', 1) ; base W1 -> (base, None). K_DEEP UNIFORME 1|3 (catalogo cerrado, OLEADA_2_BORRADOR)."""
    m = re.fullmatch(r'(.+)_kd([13])', base); return (m.group(1), int(m.group(2))) if m else (base, None)
def partes(i):
    base, F, banda = i.split('|'); k, c = SEL[desarma_kd(base)[0]]; return base, k, c, F, banda
def kd_tag(kdn): return (f'kdeth{kdn}sol{kdn}xrp{kdn}', f'eth={kdn},sol={kdn},xrp={kdn}') if kdn else ('', '')
def main(a):
    if a[0] == 'plan':
        for i in elegibles(a[1], int(a[2]) if len(a) > 2 else 3): b, k, c, F, bd = partes(i); print(i, k, c, F, bd)
        return
    if a[0] == 'plan-w2':      # ID K C F BD KDN KDENV  (para run_k6r_checks_w2.sh; el plan de W1 NO cambia de formato)
        for i in elegibles(a[1], int(a[2]) if len(a) > 2 else 3):
            b, k, c, F, bd = partes(i); kdn = desarma_kd(b)[1]
            if kdn is None: raise SystemExit(f'ABORT plan-w2: {i} no es una base W2 (_kd1/_kd3)')
            print(i, k, c, F, bd, kdn, kd_tag(kdn)[1])
        return
    import numpy as np, eval_prereg_b_k6v2 as E, k6r_a_eval as K
    meta = json.load(open(a[2])); cortes = json.load(open(meta['cortes'])); dias = meta['dias']; out = {}
    for i in elegibles(a[1], 3):
        base, k, c, F, bd = partes(i); v = dict(id=i, base=base, f=F, banda=bd); det = {}; tag = kd_tag(desarma_kd(base)[1])[0]
        def ev_de(mode, suf, vv):
            suf = '_'.join(x for x in (suf, tag) if x)      # orden de k6r_v2: ARM, F, banda, kd...
            try: Fl, Bq, _, _ = K.convierte(base, k, c, dias, mode=mode, suf=suf)
            except SystemExit as e: return None, str(e)[:160]
            Fl = Fl[Fl.coin.isin(meta['monedas_validas'])]; Bq = Bq[Bq.coin.isin(meta['monedas_validas'])]
            sims = {base: dict(fills=Fl, bloq=Bq)}
            # el evaluador necesita TODAS las bases solo en desarrollo(); evalua_variante usa sims[v['base']]
            return E.evalua_variante(vv, sims, dias, cortes, np.random.default_rng(E.SEMILLA + 3)), None
        suf_exacta = '_'.join(x for x in (F, bd if bd != 'vigente' else '') if x and not (x == 'F3' and k == 'K6' and False))
        r_sup, e1 = ev_de('sup', '', v); r_l1, e2 = ev_de('inf', 'l1_47', v)
        exacta_trivial = (F == 'ninguno' and bd == 'vigente' and k != 'K6') or (k == 'K6' and F == 'F3' and bd == 'vigente')
        r_ex, e3 = ev_de('inf', '', dict(v, f=('F3' if k == 'K6' else 'ninguno'), banda='vigente')) if exacta_trivial else ev_de('inf', suf_exacta, dict(v, f=('F3' if k == 'K6' else 'ninguno'), banda='vigente'))
        out[i] = dict(ev_sup_pos=(None if r_sup is None else bool(r_sup['ev'] > 0)), ev_l1_47_pos=(None if r_l1 is None else bool(r_l1['ev'] > 0)), resim_exacta_elegible=(None if r_ex is None else bool(r_ex['estado'] == 'ELEGIBLE')),
                      detalle=dict(ev_sup=(r_sup or {}).get('ev'), ev_l1_47=(r_l1 or {}).get('ev'), ev_exacta=(r_ex or {}).get('ev'), estado_exacta=(r_ex or {}).get('estado'), faltan=[e for e in (e1, e2, e3) if e]))
    json.dump(out, open(a[3] + '.tmp', 'w'), indent=1, default=str); os.replace(a[3] + '.tmp', a[3]); print('checks OK', list(out))
if __name__ == '__main__':
    main(sys.argv[1:])
