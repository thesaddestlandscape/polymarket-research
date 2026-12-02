#!/usr/bin/env python3
"""f7_cobertura.py (tarea 2, F7 tanda2, engineer 2-Dic) -- COBERTURA TOTAL de las 5.184 combinaciones (feedback de Javi: «sacarlas TODAS, no solo la mejor»). Enumera, colapsa, clasifica por separabilidad causal, dimensiona (dia-sims, horas, RAM) y genera las colas.
Hechos del motor en que se apoya (cada uno con su fuente/verificacion):
 H1. Las monedas son INDEPENDIENTES en el motor (un HookK6R por mercado; sin solape de mercados entre monedas): una misma dia-sim da 3 evaluaciones (ETH/SOL/XRP). K_DEEP es un parametro POR MONEDA (K6R_KDEEP=eth=a,sol=b,xrp=c):
     una dia-sim con una asignacion distinta por moneda evalua 3 de las 27 combinaciones de K a la vez (EMPAQUETADO: 3 rotaciones cubren los 3 valores de cada moneda). [supuesto verificable: E5T_KD; independencia por moneda se re-verifica comparando ETH de dos corridas que solo difieren en K de SOL]
 H2. Colapsos de celdas equivalentes: HOLD solo actua con gatillo tipo G250 (sin G: 3 HOLD = 1); W (re-arme) solo existe si hay re-arme (K6 no re-arma: 2 W = 1). 5.184 nominales -> 3.600 DISTINTAS por moneda (10/12 x 5/6).
 H3. K6 (tau=None: FIN tras la 1.a cancelacion por regla) = prefijo EXACTO de K6R por (mercado, lado) hasta su 1.a cancelacion 'regla' cuando F=ninguno y banda vigente; con F/banda/DUP es aproximacion. [derivable de FSMLado.regla; no corrido]
 H4. F (F1/F3) y banda (G0) se aplican AL COLOCAR: un veto cambia el calendario de ordenes posteriores (el lado queda libre y re-evalua), asi que filtrar las ordenes de la base es una APROXIMACION (no incluye las ordenes de reemplazo): SEPARABLE APROX. Se CALIBRA contra las re-simulaciones exactas (W1-a/b/c) y no se usa para decidir.
 H5. DUP (min de 2 muestras de `up`) solo cambia t_end de las ordenes canceladas por PCP: SEPARABLE APROX (cota optimista, ya declarada).
 H6. Coste medido (16-N, 52 dia-sims de tanda1 + E2T_ID): t_seg mediana 90 s (69-109), carga del motor (build) 18,6 s (21 %), arranque ~1,2 s => NO hay ahorro grande por amortizar la carga (max ~20 %); la dia-sim cuesta ~1,65 min con el cerrojo libre.
     RAM: pico RSS ~3,1 GB por dia-sim (cap de cron_pesado 2,5-5,5 GB, ulimit 8 GB); una a la vez (cron_pesado); el agregador <3,5 GB con ulimit (INSUFFICIENT para 80+ celdas: si pasa, por moneda).
NO SEPARABLE (exige re-simulacion de la FAMILIA): KSEM_sim (K6R/K6R30), Calma, gatillo, HOLD, W, y K_DEEP (cambia el nivel L). => FAMILIAS DE MOTOR = 2 x 2 x 10 x 2 = 80 (K6 se deriva de K6R, H3).
Las piezas que SOLO filtran/ordenan despues (R1, R2, DEEPC, M30-X/R, banda 0,16-0,19, tasa 429) = 0 dia-sims (post-pasos dentro de la misma dia-sim o en el agregador)."""
import itertools
import json
import os
import sys
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f7_ventana as V  # noqa: E402

AXES = dict(ksem=('K6R', 'K6R30', 'K6'), calma=('on', 'off'), gatillo=('sinG', 'G250', 'PA', 'G3'), hold=(0, 250, 1000), w=('W0', 'W25'), kdeep=(1, 2, 3), dup=(0, 1), f=('ninguno', 'F1', 'F3'), banda=('vigente', 'G0'))
KD_DEFECTO = dict(eth=2, sol=1, xrp=1)                                            # firmado (cabecera de f7_frec_k6r: eth 2, sol 1, xrp 1)
KD_ROT = (dict(eth=1, sol=2, xrp=2), dict(eth=3, sol=3, xrp=3))                  # 2 rotaciones: cubren los 2 valores NO por defecto de cada moneda
MONEDAS = ('eth', 'sol', 'xrp')
SEPARABILIDAD = dict(ksem='NO (K6R/K6R30 = 2 familias); K6 = prefijo exacto de K6R con F=ninguno, banda vigente (H3)', calma='NO', gatillo='NO', hold='NO (solo con gatillo G250/PA/G3)', w='NO (solo con re-arme)',
                     kdeep='NO (cambia L) pero EMPAQUETABLE por moneda (H1): 3 rotaciones = 27 combinaciones', dup='APROX (post-paso sobre t_end, cota optimista) / exacto = re-sim', f='APROX (filtro al colocar; no incluye ordenes de reemplazo) / exacto = re-sim', banda='APROX (idem) / exacto = re-sim')


def nominales():
    return list(itertools.product(*AXES.values()))


def canon(c):
    k = dict(zip(AXES, c))
    if k['gatillo'] == 'sinG':
        k['hold'] = 0
    if k['ksem'] == 'K6':
        k['w'] = 'W0'
    return tuple(k[a] for a in AXES)


def efectivas():
    return sorted({canon(c) for c in nominales()})


def familia(c):
    k = dict(zip(AXES, canon(c)))
    return ('K6R' if k['ksem'] == 'K6' else k['ksem'], k['calma'], k['gatillo'], k['hold'], 'W0' if k['ksem'] == 'K6' else k['w'])


def familias():
    return sorted({familia(c) for c in efectivas()}, key=_orden_prior)


def _orden_prior(f):
    ks, ca, g, h, w = f
    return (w != 'W0', ca != 'on', ks != 'K6R30', ['G250', 'PA', 'G3', 'sinG'].index(g), -h, f)


def nombre(fam, kd='', dia=None):
    ks, ca, g, h, w = fam
    return f'W1_{ks}_{ca}_{g}{("h" + str(h)) if h else ""}_{w}' + (f'_kd{kd}' if kd else '')


def env_familia(fam):
    ks, ca, g, h, w = fam
    e = ['F7_KSEM=' + ks, 'F4_MODE=pcp', 'F4_UP=vigente_sup']
    if ca == 'off':
        e.append('F7_CALMA=off')
    if g != 'sinG':
        e.append('F4_G250=1')
        if h:
            e.append(f'F4_HOLD={h}')
        if g == 'PA':
            e += ['F4V_G_THR=0.7', 'F4V_G_W=100']                                    # precursor anticipado (PA_sup del engineer: 0,7 bps / 100 ms)
        if g == 'G3':
            e.append('F4V_G_THR=3.0')
    return e, ('25' if w == 'W25' else '0')


EXISTENTES = {('K6R30', 'on', 'G250', 1000, 'W0'): 'F7_K30_P1vW0H', ('K6R', 'on', 'G250', 1000, 'W0'): 'F7_K0_P1vW0H', ('K6R30', 'on', 'sinG', 0, 'W0'): 'F7_K30_P1vW0'}   # celdas de tanda1 (6 dias) que ya son familias


def kd_env(rot):
    return 'K6R_KDEEP=' + ','.join(f'{c}={v}' for c, v in rot.items())


def cola_familias(fams, dias, kd_rot=None, sufijo=''):
    """Lineas 'CELDA DIA W ENV...' para las familias dadas (se saltan las ya existentes en tanda1 cuando kd_rot es None)."""
    L, saltadas = [], []
    for f in fams:
        if kd_rot is None and f in EXISTENTES:
            saltadas.append((f, EXISTENTES[f])); continue
        env, w = env_familia(f)
        for d in dias:
            L.append(' '.join([nombre(f, sufijo), d, w] + env + ([kd_env(kd_rot)] if kd_rot else [])))
    return L, saltadas


def cubiertas(n2, rot=KD_ROT):
    """ADVERTENCIA (red-team F-2, 2-Dic): esto cuenta lo PLANIFICADO (celdas con sim prevista), NO lo que tiene metrica: K6 (sin derivar), DUP=1 (cota), F3 (supuesto) y K_DEEP no simulados figuran como cubiertos. La cobertura REAL es f7_bc.cobertura_real / `f7_bc.py cobertura` (solo cuenta combinaciones con metrica).
    Cuenta de celdas distintas por moneda cubiertas por el plan: L1 (cribada: familia simulada con ese K_DEEP + F/banda/DUP a posteriori) y L2 (exacta: la config literal F=ninguno, banda vigente, DUP=0).
    S2 = las n2 primeras familias por prioridad (W0, Calma on, K6R30, G250...)."""
    S2 = set(familias()[:n2]); fams = set(familias())
    out = {}
    for coin in MONEDAS:
        L1 = L2 = 0; tot = 0
        for c in efectivas():
            k = dict(zip(AXES, c)); tot += 1
            fam = familia(c); simulada = fam in fams and (k['kdeep'] == KD_DEFECTO[coin] or fam in S2)
            if simulada:
                L1 += 1
                if k['dup'] == 0 and k['f'] == 'ninguno' and k['banda'] == 'vigente' and k['ksem'] != 'K6':
                    L2 += 1
        out[coin] = dict(efectivas=tot, L1_cribadas=L1, L2_exactas=L2, sin_cubrir=tot - L1)
    return out


def dia_sims(n2, n_top_b=3, n_fin=4):
    fams = familias(); nuevas = [f for f in fams if f not in EXISTENTES]
    a1 = len(nuevas) * 3
    a2 = n2 * len(KD_ROT) * 3
    b = 3 * n_top_b * 6                                                                  # <=3 monedas x top-N configs x 6 dias (F/banda/DUP exactos)
    c = n_fin * 3 + n_fin * 6                                                            # finalistas: EVAL 3 dias + gemela INF 6 dias
    return dict(A1_cribado_familias=a1, A2_rotaciones_K=a2, B_exactas_topN=b, C_finalistas_EVAL_INF=c, total=a1 + a2 + b + c)


def minutos_usables(ini, fin, utilizacion=1.0):
    """Minutos de [ini, fin) fuera de ventanas prohibidas (f7_ventana.PROHIBIDAS), por minutos."""
    m, t = 0, ini
    while t < fin:
        if V.libre(int(t.strftime('%H%M')), 0):
            m += 1
        t += timedelta(minutes=1)
    return m * utilizacion


def calendario(planes, t_ds_min, competencia, inicio, freeze):
    """Reparte las etapas en orden consumiendo minutos usables; devuelve fin de cada etapa."""
    t, res = inicio, {}
    for nom, nds in planes:
        necesarios = nds * t_ds_min * competencia
        while necesarios > 0 and t < freeze + timedelta(days=3):
            if V.libre(int(t.strftime('%H%M')), 0):
                necesarios -= 1
            t += timedelta(minutes=1)
        res[nom] = dict(fin=t.strftime('%Y-%m-%dT%H:%MZ'), antes_del_freeze=t <= freeze, dia_sims=nds)
    return res


def informe(n2=16, t_ds=1.65, competencia=1.5, inicio='2026-12-03T02:30:00Z', freeze='2026-12-04T12:00:00Z', n_top_b=3, n_fin=4):
    ini = datetime.strptime(inicio, '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc); fr = datetime.strptime(freeze, '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc)
    nom, ef, fam = nominales(), efectivas(), familias()
    assert len(nom) == 5184
    res = dict(nominales=len(nom), efectivas_por_moneda=len(ef), familias_de_motor=len(fam), existentes_tanda1=len(EXISTENTES), separabilidad=SEPARABILIDAD, parametros=dict(n2=n2, t_ds_min=t_ds, competencia=competencia, inicio=inicio, freeze=freeze, n_top_b=n_top_b, n_fin=n_fin))
    ds = dia_sims(n2, n_top_b, n_fin); res['dia_sims'] = ds
    res['cobertura_recomendado'] = cubiertas(n2); res['cobertura_completo'] = cubiertas(len(fam))
    ds_full = dia_sims(len(fam), n_top_b, n_fin)
    uso = minutos_usables(ini, fr)
    res['ventana_usable_h'] = round(uso / 60, 1)
    for nombre_, d in (('recomendado', ds), ('completo', ds_full)):
        res['coste_' + nombre_] = dict(dia_sims=d['total'], horas_cerrojo_exclusivo=round(d['total'] * t_ds / 60, 1), horas_con_competencia=round(d['total'] * t_ds * competencia / 60, 1), cabe_en_ventana=(d['total'] * t_ds * competencia <= uso))
        res['calendario_' + nombre_] = calendario([('A1', d['A1_cribado_familias']), ('A2', d['A2_rotaciones_K']), ('B', d['B_exactas_topN']), ('C', d['C_finalistas_EVAL_INF'])], t_ds, competencia, ini, fr)
    res['advertencia_cobertura'] = 'cobertura_recomendado/completo = PLAN (cubiertas()), no metrica: usar f7_bc.cobertura_real (K6, DUP=1, F3 y K_DEEP sin simular NO tienen metrica)'
    res['ram'] = 'pico RSS ~3,1 GB por dia-sim (1 a la vez, cron_pesado cap 2,5-5,5 GB, ulimit 8 GB); agregador explora: INSUFFICIENT para >=80 celdas (estimar con ulimit 3,5 GB; si falla, un agregado por moneda con U* comun)'
    return res


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--n2', type=int, default=16); ap.add_argument('--t-ds', type=float, default=1.65); ap.add_argument('--competencia', type=float, default=1.5)
    ap.add_argument('--escribe-cola', default=None); ap.add_argument('--json', default=None)
    a = ap.parse_args()
    r = informe(a.n2, a.t_ds, a.competencia)
    if a.escribe_cola:
        os.makedirs(a.escribe_cola, exist_ok=True)
        L, sk = cola_familias(familias(), ['2026-11-17', '2026-11-25', '2026-11-16'])
        open(os.path.join(a.escribe_cola, 'cola_A1.txt'), 'w').write('# A1: 80 familias de motor (K6R/K6R30 x Calma x gatillo/HOLD x W), 3 dias de DISENO, kd firmado. Las existentes de tanda1 se saltan: ' + '; '.join(f'{nombre(f)}={n}' for f, n in sk) + '\n' + '\n'.join(L) + '\n')
        r['cola_A1'] = dict(lineas=len(L), saltadas=[(list(f), n) for f, n in sk])
    if a.json:
        json.dump(r, open(a.json, 'w'), indent=1, default=str)
    print(json.dumps({k: v for k, v in r.items() if k != 'separabilidad'}, indent=1, default=str))
