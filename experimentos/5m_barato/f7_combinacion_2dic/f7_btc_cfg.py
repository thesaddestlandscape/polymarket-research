#!/usr/bin/env python3
"""f7_btc_cfg.py (engineer 2-Dic noche; F7-BTC, contrato B-DATA-F7BTC-2DIC-v1) -- DEFINICION UNICA de la familia de combinaciones BTC, aplicabilidad por pieza (con motivo), dias, fee, colas por tier y coste.
Solo logica pura (stdlib, sin red, 0 ordenes, 0 simulaciones). NO importa ni edita nada de B (f7_cobertura se LEE por importacion para reutilizar AXES/canon: no se modifica).
Ejes = los 9 de B (f7_cobertura.AXES) + eje V6 {off,on} propio de BTC (en B V6/E1b S1 va SIEMPRE dentro; BTC real = V6 OFF, sin contrato firmado)."""
import itertools
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import f7_cobertura as CO  # noqa: E402  (solo lectura: AXES/canon/familias de B)

DEV = ('2026-11-16', '2026-11-17', '2026-11-25')            # DISENO (exploratorio, contaminado: nunca confirma)
EVAL = ('2026-11-26', '2026-11-27', '2026-11-28')           # EVAL BTC = consumida / no independiente (CERT_BTC)
DIAS_SIM = DEV + EVAL
FIRMA_SHA8 = 'd7ea23d5'                                      # FIRMA_LAT_BTC.json (sha registrado)
SET_BTC_SHA8 = '2e0ade9b'                                    # latencias_btc_2e0ade9b91bdd57d.json
ANCLAS_SHA8 = 'b5d666a0'                                     # set de anclas congelado (4 runs BTC con firma de tamano)
ANCLAS_GLOB = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/anclas_congeladas_b5d666a0/ancla_p1b_real_*.json'
F4_BTC_ROOT = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7btc'     # raiz propia de salidas/logs BTC (motor/<celda>/..., f7/logs)
PARIDAD_ENV = ['F7_MAX_VIVAS=8', 'F7_SLUG_CAP=1', 'F7_BANDA_EJEC=1']                                  # = f7_bc.PARIDAD_ENV (cupo 8, tope por slug, banda del ejecutor): A6 de B exige el mismo cupo
KD_BTC_SUPUESTO = 2                                          # k DEEP_PEG BTC = 2: SUPUESTO declarado (bk_k6r_btc.py:20)
FEE_BTC_5M = ((None, '2026-11-21T00:00:00Z', 0.07), ('2026-11-21T00:00:00Z', None, 0.05))   # (desde, hasta, rate): fee_cambio_verificado.json (on-chain 21-N 00:00Z). Fuente real: bk_fee (por mercado y fecha); esto es solo la tabla de verificacion
REBATE = 0.2

# 34 piezas del INVENTARIO F7 -> aplicabilidad BTC (CONTRATO_DATOS_F7_BTC_2dic §1). estado: SI | DEF (aplica con definicion BTC sellada en el prereg) | DIAG (solo diagnostico) | NO (con motivo)
PIEZAS = {
    1: ('K6R / K6R30 (sin la Calma de B)', 'SI', ''), 2: ('P1vW0H (G250+HOLD+W0)', 'SI', 'PCP por Binance spot BTC; carreras BTC a medir ANTES (stop rule)'),
    3: ('separador G250', 'SI', ''), 4: ('HOLD 250/1000', 'SI', ''), 5: ('re-arme ack W0/W25', 'SI', ''), 6: ('K6R vs K6R30', 'SI', ''),
    7: ('Calma-T1', 'DEF', 'BTC sin contrato: primario = parametros de ETH (1 bps/100 ms), sensibilidad x0,5 / x1 / x2 sobre el umbral'),
    8: ('E1b S1 = V6', 'DEF', 'BTC sin contrato: primario = ETH (2 bps/2 s); eje V6 off/on; sensibilidad x0,5 / x1 / x2'),
    9: ('F5 (F1 C1 / F3 p80)', 'SI', 'solo F1 (C1 global); F3 NO existe para BTC (F3b BTC = None, rf5_cortes.json)'),
    10: ('banda/niveles L (vigente, G0)', 'SI', ''), 11: ('regimen R1', 'DEF', 'umbral = mediana BTC de DISENO (no la de ETH)'), 12: ('franja R2 13-21Z', 'SI', 'post-paso'),
    13: ('PA 0,7 bps/100 ms', 'SI', 'cribable, NO finalista (sin codigo en el ejecutor; igual que B); contrato: muy probable sin valor'),
    14: ('m30 diagnostico', 'DIAG', 'RED como EV (CANON 2-Dic)'), 15: ('placebo PC respeta Calma', 'SI', 'BTC Calma OFF: desplaza solo G250; >=8 semillas; p_min 1/9 sin potencia'),
    16: ('REPEG tras cualquier regla', 'SI', 'aproximado y optimista: NO finalista'), 17: ('P3 DELAY 0', 'SI', 'baja prioridad, solo si entra en la familia'), 18: ('INV control', 'SI', 'opcional, 3 dia-sims'),
    19: ('K_DEEP {1,2,3}', 'SI', 'BTC es UNA moneda: sin empaquetado por rotacion (1 dia-sim por valor); kd=2 supuesto'),
    20: ('K6 v2 + PCP', 'NO', 'cerrado (capacidad 1,9 %); K6 solo como prefijo derivado de K6R (H3), no se simula'),
    21: ('DUP (2 conexiones)', 'SI', 'cota optimista, nunca finalista'), 22: ('G250 umbral alto (3 bps)', 'SI', ''), 23: ('P1v-DEEP condicionado (DEEPC)', 'DEF', 'post-paso con latencia de alta/cola LC de la mezcla BTC; no finalista'),
    24: ('m30 como pieza X/R/T', 'SI', 'X/R a posteriori; T exige TTL (no)'), 25: ('E7/E8 HOLD/L2 solo en Calma', 'NO', 'sin portar al motor v2 (igual que B) y BTC sin Calma validada'),
    26: ('E9 sin histeresis', 'SI', 'HYST 0/0'), 27: ('E5 franja 0,16-0,19', 'SI', 'post-paso'), 28: ('tasa 429', 'SI', 'post-paso, guarda del ejecutor'), 29: ('celda vigente_inf', 'SI', 'cota inferior de latencia BTC (mezcla INF)'),
    30: ('filtro margen corto SOL/XRP', 'NO', 'N/A en BTC: spot de BTC no es ralo (el problema de SOL/XRP)'), 31: ('otros makers como aviso', 'NO', 'baja; sin precedente BTC'),
    32: ('precursor perp Bybit', 'NO', 'DATA_BLOCKED: sin historico DEV; fstream bloqueado por IP'), 33: ('CXB60 literal', 'NO', 'sin hook en motor v2; H2_BTC dry-run 16-28N ya VISTO (CERT_BTC)'),
    34: ('BTC mercados', 'SI', 'esta misma tanda'),
}

AXES_BTC = dict(ksem=('K6R', 'K6R30', 'K6'), calma=('on', 'off'), v6=('off', 'on'), gatillo=('sinG', 'G250', 'PA', 'G3'), hold=(0, 250, 1000), w=('W0', 'W25'), kdeep=(1, 2, 3), dup=(0, 1), f=('ninguno', 'F1', 'F3'), banda=('vigente', 'G0'))


def nominales():
    """Producto de ejes BTC (9 de B + V6). B nominal = 5.184; BTC nominal = 10.368."""
    return [dict(zip(AXES_BTC, c)) for c in itertools.product(*AXES_BTC.values())]


def aplicable(k):
    """(bool, motivo). F3 NO existe para BTC (F3b BTC = None). El resto de ejes aplica (con definicion BTC sellada para Calma/V6; PA/G3 cribables y no finalistas)."""
    if k['f'] == 'F3':
        return False, 'F3 no existe para BTC (F3b BTC = None): F3 -> F1 en la ruta B'
    return True, ''


def canon(k):
    """Colapsos de B (H2): sin gatillo => HOLD no actua; K6 no re-arma => un solo W. Mismos que f7_cobertura.canon."""
    k = dict(k)
    if k['gatillo'] == 'sinG':
        k['hold'] = 0
    if k['ksem'] == 'K6':
        k['w'] = 'W0'
    return tuple(k[a] for a in AXES_BTC)


def efectivas(solo_aplicables=True):
    out = set()
    for k in nominales():
        if solo_aplicables and not aplicable(k)[0]:
            continue
        out.add(canon(k))
    return sorted(out)


def familia(c):
    """Familia de MOTOR (exige re-simulacion): K6 se deriva de K6R (prefijo exacto con F=ninguno y banda vigente, H3). (ksem, calma, v6, gatillo, hold, w, kdeep)."""
    k = dict(zip(AXES_BTC, c))
    return ('K6R' if k['ksem'] == 'K6' else k['ksem'], k['calma'], k['v6'], k['gatillo'], k['hold'], 'W0' if k['ksem'] == 'K6' else k['w'], k['kdeep'])


def familias():
    return sorted({familia(c) for c in efectivas()}, key=_orden)


def _orden(f):
    ks, ca, v6, g, h, w, kd = f
    return (kd != KD_BTC_SUPUESTO, ca != 'off', w != 'W0' and g != 'sinG', ks != 'K6R30', v6 != 'off', ['G250', 'sinG', 'PA', 'G3'].index(g), -h, f)


def nombre(f):
    ks, ca, v6, g, h, w, kd = f
    return f'BTC_{ks}_{ca}_v6{v6}_{g}{("h" + str(h)) if h else ""}_{w}' + (f'_kd{kd}' if kd != KD_BTC_SUPUESTO else '')


def env_familia(f):
    """-> (lista ENV, W). Mismas variables que f7_cobertura.env_familia + F7_BTC_V6 + K6R_KDEEP (solo si kd != 2: el runner BTC fija btc=2 por defecto) + PARIDAD_ENV."""
    ks, ca, v6, g, h, w, kd = f
    e = ['F7_KSEM=' + ks, 'F4_MODE=pcp', 'F4_UP=vigente_sup']
    if ca == 'off':
        e.append('F7_CALMA=off')
    e.append('F7_BTC_V6=' + v6)
    if g != 'sinG':
        e.append('F4_G250=1')
        if h:
            e.append(f'F4_HOLD={h}')
        if g == 'PA':
            e += ['F4V_G_THR=0.7', 'F4V_G_W=100']
        if g == 'G3':
            e.append('F4V_G_THR=3.0')
    if kd != KD_BTC_SUPUESTO:
        e.append(f'K6R_KDEEP=btc={kd}')
    return e + PARIDAD_ENV, ('25' if w == 'W25' else '0')


def linea_p0(dia):
    """P0B: SIN PCP (no F4_MODE/F4_UP), igual que f7_bc.cola_p0 (P0C8): K6R + W25 + HYST 2/1 (los pone run_f7_dia_v2.sh) + cupo/banda de paridad."""
    return ' '.join([P0_NOMBRE, dia, '25', 'F7_KSEM=K6R', 'F7_CALMA=off', 'F7_BTC_V6=off'] + PARIDAD_ENV)


def linea(f, dia, sufijo='', extra=()):
    if f == P0B and sufijo == 'P0':
        return linea_p0(dia)
    e, w = env_familia(f)
    return ' '.join([nombre(f) + sufijo, dia, w] + e + list(extra))


# --- tiers (barato primero). Todas las familias son de MOTOR; K6/F/banda/DUP/R1/R2/DEEPC/E5/E9... = post-pasos sin dia-sim (ver cobertura).
def _f(ks, ca, v6, g, h, w, kd=KD_BTC_SUPUESTO):
    return (ks, ca, v6, g, h, w, kd)


P0B = _f('K6R', 'off', 'off', 'sinG', 0, 'W25')               # P0 BTC = ruta B real SIN PCP (como P0C8 de B: sin F4_MODE; V5 solo, Calma/V6 OFF, K6R, W25, kd 2). OJO: la familia (K6R,off,off,sinG,W25) de T1 SI lleva PCP con disparos V5 (F4_MODE=pcp): es otra celda.
P1B = _f('K6R30', 'off', 'off', 'G250', 1000, 'W0')           # P1vW0H BTC (la de B: K6R30 + G250 + HOLD 1000 + W0)
P0_NOMBRE = 'P0B_BTC'
T0 = [P0B, P1B]
T1 = [_f(ks, 'off', v6, g, h, w) for ks in ('K6R', 'K6R30') for v6 in ('off', 'on') for (g, h, w) in (('sinG', 0, 'W25'), ('sinG', 0, 'W0'), ('G250', 250, 'W0'), ('G250', 1000, 'W0'))]   # nucleo: 16 familias (T0 incluido)


def tiers():
    """-> dict tier -> lista de familias (disjuntos salvo T1 que contiene T0). T2 = resto Calma OFF con kd=2; T3 = Calma ON kd=2; T4 = kd 1 y 3 (320)."""
    fam = familias(); t1 = set(T1)
    t2 = [f for f in fam if f[1] == 'off' and f[6] == KD_BTC_SUPUESTO and f not in t1]
    t3 = [f for f in fam if f[1] == 'on' and f[6] == KD_BTC_SUPUESTO]
    t4 = [f for f in fam if f[6] != KD_BTC_SUPUESTO]
    return dict(T0=list(T0), T1=list(T1), T2=t2, T3=t3, T4=t4)


def cola(fams, dias=DEV, sufijo=''):
    return [linea(f, d, sufijo) for f in fams for d in dias]


def cola_t0(dias=DEV):
    """T0 barato: P0B (sin PCP) + P1B (P1vW0H BTC), 3 dias DEV = 6 dia-sims."""
    return [linea_p0(d) for d in dias] + [linea(P1B, d) for d in dias]


def cuenta():
    """Conteos reproducibles para el prereg."""
    nom = nominales(); app = [k for k in nom if aplicable(k)[0]]; ef = efectivas(); fam = familias(); T = tiers()
    return dict(b_nominal=len(list(itertools.product(*CO.AXES.values()))), b_efectivas=len(CO.efectivas()), b_familias=len(CO.familias()),
                btc_nominal=len(nom), btc_no_aplicables_nominal=len(nom) - len(app), btc_aplicables_nominal=len(app), btc_efectivas_aplicables=len(ef),
                btc_efectivas_no_aplicables=len(efectivas(False)) - len(ef), btc_familias_motor=len(fam), btc_familias_kd2=sum(1 for f in fam if f[6] == KD_BTC_SUPUESTO),
                tiers={t: len(v) for t, v in T.items()}, piezas={e: sum(1 for p in PIEZAS.values() if p[1] == e) for e in ('SI', 'DEF', 'DIAG', 'NO')},
                dia_sims_dev={t: len(v) * len(DEV) for t, v in T.items()})


SENS_DIAS_AMBAR = ('2026-11-28',)                      # ENMIENDA A S2: 28-N (AMBAR_VOLUMEN) como dia extra de sensibilidad (EVAL 26/27-N INTACTO)
SENS_SIN_MASCARA = ('2026-11-16', '2026-11-17')        # ENMIENDA A S1: 16/17-N con las horas malas INCLUIDAS (F7_BTC_MASCARA=off)


def cola_ts():
    """TS (sensibilidad, barato): P0B y P1B con (S1) horas malas incluidas en 16/17-N y (S2) 28-N. Celdas con sufijo para no pisar T0."""
    out = []
    for d in SENS_SIN_MASCARA:
        out.append(linea_p0(d).replace(P0_NOMBRE, P0_NOMBRE + '_SINMASC', 1) + ' F7_BTC_MASCARA=off')
        out.append(linea(P1B, d, '_SINMASC', ('F7_BTC_MASCARA=off',)))
    for d in SENS_DIAS_AMBAR:
        out.append(linea_p0(d) + ' F7_BTC_ACEPTA_AMBAR=1')
        out.append(linea(P1B, d, '', ('F7_BTC_ACEPTA_AMBAR=1',)))
    return out


def cola_tier(t, dias=DEV):
    """Cola de un tier ('CELDA DIA W ENV...'); T0 lleva P0B SIN PCP (linea_p0) y P1B. T1 incluye P1B/P0B-con-PCP pero NO la P0B sin PCP."""
    if t == 'T0':
        return cola_t0(dias)
    if t == 'TS':
        return cola_ts()
    return cola(tiers()[t], dias)


if __name__ == '__main__':
    import json
    if len(sys.argv) >= 3 and sys.argv[1] == 'cola':
        print('\n'.join(cola_tier(sys.argv[2])))
    else:
        print(json.dumps(cuenta(), indent=1))
