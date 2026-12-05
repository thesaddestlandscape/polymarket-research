#!/usr/bin/env python3
"""partial_de_cobertura_4dic.py DIA[@sellado|@extra] [...] -- imprime 'moneda:dia,...' (formato BUSC_PARTIAL / --partial): la UNICA fuente de PARTIAL por moneda-dia para carteras, zonas y am_zonas (cadena_dias_extra_5dic.sh).
DIA@sellado (ronda 12, 5-Dic): el dia usa units SELLADAS (extraccion v1/COMBOS_EXHAUSTIVOS), asi que su PARTIAL sale del SELLO de esa extraccion (`partial` de combos_exhaustivos_4dic/manifest_tabla.json, filtrado a ese dia;
  para 16/17/25-N = {xrp:2026-11-16}, identico al CE.PARTIAL historico) y NO de l2v3 (otra extraccion, no la que genero esas units). Dia ausente de `dias` del manifest sellado -> rc 3 (missing != 0).
DIA o DIA@extra: PARTIAL por la regla de abajo (extraccion v3 en l2v3 + cinta).
PARTIAL = UNION de (a) libro5_ms: estado_por_moneda != COMPLETE en ms2ref/l2v3/cobertura_DIA.json (version v3.1, cobertura_dia_v3.py) y
          (b) CINTA on-chain: en cierre_29nov/cinta/cinta_manifest_DIA.json, estado_cadena_v2v3[moneda].estado != COMPLETE o por_moneda[moneda].frac_mercados_tape < 0,995 (CINTA_MIN; CONTRATO_F4_1dic l.24/34).
Monedas ESPERADAS = union(eth,sol,xrp, claves de estado_por_moneda de libro5, claves de por_moneda de la cinta) (ronda 12: NO las de estado_cadena_v2v3, que trae un 'btc' espurio de otra cadena): una esperada AUSENTE de cualquiera de las dos fuentes, o sin frac_mercados_tape, es PARTIAL (nunca 'no consta = 0 problemas').
Cubre cualquier dia pedido (DEV y 26/27-N EVAL): sin fichero valido de ese dia -> rc 3.
Env solo para tests: COB_DIR, CINTA_DIR, SELLADO_MANIFEST. Json ausente, corrupto, de otra version o sin los campos -> stderr y rc 3 (fail-closed: missing != 0).
Override explicito y unico: PARTIAL_EXCLUYE='moneda:dia,...' quita esos pares de la union (p. ej. xrp:2026-11-25, dia sellado: decision de Javi PENDIENTE; por defecto vacio = no se excluye nada)."""
import sys, json, os
COB = os.environ.get('COB_DIR', '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/l2v3')
CINTA = os.environ.get('CINTA_DIR', '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/cierre_29nov/cinta'); CINTA_MIN = 0.995
SELLADO = os.environ.get('SELLADO_MANIFEST', '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/c_amplio_3dic/combos_exhaustivos_4dic/manifest_tabla.json')
EXCLUYE = {x for x in os.environ.get('PARTIAL_EXCLUYE', '').split(',') if x}
ESPERADAS = {'eth', 'sol', 'xrp'}   # lista esperada fija; se une con las monedas de ambas fuentes
out, rc = set(), 0
for tok in sys.argv[1:]:
    d, _, raiz = tok.partition('@')
    try:
        if raiz == 'sellado':   # sello de la extraccion sellada: solo sus monedas-dia PARTIAL registradas, del dia pedido
            ms = json.load(open(SELLADO)); assert d in ms['dias'], f'{d} no esta en los dias del manifest sellado {ms["dias"]}'
            out |= {f'{c}:{dd}' for c, dd in ms['partial'] if dd == d}; continue
        assert raiz in ('', 'extra'), f'raiz {raiz!r} desconocida'
        j = json.load(open(f'{COB}/cobertura_{d}.json')); assert j.get('version') == 'v3.1' and j.get('dia') == d
        m = json.load(open(f'{CINTA}/cinta_manifest_{d}.json')); assert m.get('dia') == d
        L5, PM, EC = j['estado_por_moneda'], m['por_moneda'], m['estado_cadena_v2v3']
        for c in sorted(ESPERADAS | set(L5) | set(PM)):
            mal = (c not in L5 or (L5[c] or {}).get('estado') != 'COMPLETE'                       # libro5 v3.1
                   or c not in PM or c not in EC or (EC[c] or {}).get('estado') != 'COMPLETE'     # cinta: cadena v2/v3
                   or ((PM[c] or {}).get('frac_mercados_tape') or 0) < CINTA_MIN)                 # sin frac (None/ausente) = PARTIAL
            if mal: out.add(f'{c}:{d}')
    except Exception as ex: print(f'{tok}: cobertura v3.1 o manifest de cinta no validos ({type(ex).__name__}: {ex})', file=sys.stderr); rc = 3
print(','.join(sorted(out - EXCLUYE))); sys.exit(rc)
