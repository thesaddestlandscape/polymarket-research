#!/usr/bin/env python3
"""combos_exhaustivos_informe_4dic.py (alpha-miner, 4-Dic) -- COMBOS_EXHAUSTIVOS_4dic.json -> COMBOS_EXHAUSTIVOS_4dic.md y cola de sim exacta (regla fija, escrita ANTES de ver
resultados: LODO manda sobre el in-sample). Solo lectura del JSON; 0 sims, 0 ordenes. Nada de lo que escribe es "rentable": es PEGADO por ventana sin sim exacta."""
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import combos_exhaustivos_4dic as CE  # noqa: E402

J = CE.P + '/COMBOS_EXHAUSTIVOS_4dic.json'
MD = CE.P + '/COMBOS_EXHAUSTIVOS_4dic.md'
FAM_SIMPLE = ('F1_estatica', 'F2_US13-21', 'F3_franja')
FAM_TODAS = ('F1_estatica', 'F2_US13-21', 'F3_franja', 'F4_regimen', 'F5_regimenxUS', 'G3x8h', 'G4x6h', 'G6x4h', 'G8x3h', 'G12x2h', 'G24x1h')
DIAS_SIM = ('2026-11-16', '2026-11-17', '2026-11-25')


def f(x, nd=3, sg=True):
    if x is None:
        return '—'
    if isinstance(x, str):
        return x
    s = f'{x:+.{nd}f}' if sg else f'{x:.{nd}f}'
    return s.replace('.', ',')


def combo_txt(b):
    if not b:
        return '—'
    return ' ; '.join(f"{x['bloque']}: {x['opcion']}" for x in b['bloques'])


def lodo_ok(lo, banda):
    return bool(lo and lo.get('oos_as') is not None and lo['oos_as'] >= -banda and lo['oos_delta_pnl_vs_p0c8'] >= 0 and lo.get('pliegues_sin_eleccion', 1) == 0)


def elige(r, uni, fams):
    """regla fija: candidatas = mejor de cada familia a tau=0 con PnL>0; preferir las que pasan LODO (AS OOS >= -banda y Delta PnL OOS vs P0C8 >= 0); dentro, max PnL in-sample."""
    U = r['universos'].get(uni)
    if not U:
        return None
    banda = r['potencia']['banda_error_criba']
    cands = []
    for fam in fams:
        fr = U['familias'].get(fam)
        if not fr:
            continue
        b = fr['frontera'].get('0.0')
        if b and b['pnl'] > 0:
            cands.append(dict(lodo_ok=lodo_ok(fr['lodo'], banda), pnl=b['pnl'], familia=fam, combo=b, lodo=fr['lodo'], maxT=fr.get('maxT'), universo=uni))
    if not cands:
        for fam in fams:                                                     # en el error de la criba (AS >= -banda)
            fr = U['familias'].get(fam)
            if not fr:
                continue
            for t in ('-0.005', '-0.01', '-0.02', '-0.03'):
                b = fr['frontera'].get(t)
                if b and b['pnl'] > 0 and b['as_abs'] is not None and b['as_abs'] >= -banda:
                    cands.append(dict(lodo_ok=False, pnl=b['pnl'], familia=fam, combo=b, lodo=fr['lodo'], maxT=fr.get('maxT'), universo=uni, en_error_criba=True))
                    break
    if not cands:
        return None
    cands.sort(key=lambda x: (x['lodo_ok'], x['pnl']), reverse=True)
    return cands[0]


def cola(res):
    mon = list(res['por_moneda'])
    Q = {}
    for c in mon:
        r = res['por_moneda'][c]
        Q[c] = dict(J1_HOY=elige(r, 'HOY', FAM_SIMPLE), J2_PIEZAS=elige(r, 'PIEZAS', FAM_SIMPLE), J3_REGIMEN=elige(r, 'HOY', ('F4_regimen',)),
                    J4_AMPLIO_exploratorio=elige(r, 'AMPLIO', FAM_TODAS))
    jobs = []
    prio = {'J1_HOY': 1, 'J2_PIEZAS': 2, 'J3_REGIMEN': 3, 'J4_AMPLIO_exploratorio': 4}
    for jn in prio:
        conf, labs, respaldo = {}, set(), {}
        for c in mon:
            q = Q[c][jn]
            if q is None:
                conf[c] = 'P0C8 (sin candidata EV>0 y AS>=0 en este universo: hueco, no se rellena)'
                respaldo[c] = 'ninguno'
                continue
            conf[c] = f"{q['familia']} | {combo_txt(q['combo'])}"
            labs |= {x for x in q['combo']['expresable'] if not x.startswith('SIM_PW_ETIQUETA')}
            respaldo[c] = ('LODO_OK' if q['lodo_ok'] else 'SIN_RESPALDO_LODO') + (' EN_ERROR_CRIBA' if q.get('en_error_criba') else '')
        franjas = {c: (Q[c][jn]['combo']['particion'] if Q[c][jn] else None) for c in mon}
        fr_mult = {v for v in franjas.values() if v and '|' in v}
        if len(fr_mult) > 1:
            labs.add('SIM_PW_ETIQUETA_POR_MONEDA(franjas distintas entre monedas: hace falta en f7_porventana)')
        jobs.append(dict(job=jn, prioridad=prio[jn], config_por_moneda=conf, respaldo=respaldo, necesita=sorted(labs), dia_sims=len(DIAS_SIM), dias=list(DIAS_SIM),
                         nota=('las 3 monedas en UNA sim por dia (cupo 8/slug e hilo compartidos: CLAUDE.md, monedas no independientes); XRP sin metrica el 16-N (PARTIAL)')))
    extra = dict(job='J0_identidad_T_STOP', prioridad=0, dia_sims=1, dias=['2026-11-16'], nota='solo si J2 entra: F7_T_STOP=60 bit a bit igual a la base antes de cualquier T120/150/180 (PIEZAS P-T150)')
    return Q, [extra] + jobs


def corto(labs):
    m = {'EXPRESABLE_HOY': 'HOY', 'EXPRESABLE_HOY(conmuta 0db2029deed pendiente /code-review)': 'HOY*', 'NECESITA_T_STOP': 'TSTOP', 'NECESITA_ASENTAR(emulacion=cota)': 'ASENT',
         'NECESITA_CODIGO_W': 'W', 'NECESITA_CODIGO_BANDA': 'BANDA', 'NECESITA_CODIGO_OFF': 'OFF', 'NECESITA_CODIGO_MULTI(>2 franjas)': 'MULTI',
         'NECESITA_CODIGO_REGIMEN(ejecutor; sim PW si)': 'REGIMEN', 'NECESITA_CODIGO_P0C8_EN_CONMUTA': 'P0C8conm', 'NECESITA_PIEZA_POR_FRANJA': 'PIEZAxFR',
         'NO_DESPLEGABLE_GATILLO(PA/G3)': 'GATILLO', 'REQUIERE_DUP': 'DUP'}
    return ','.join(m[x] for x in labs if x in m) or '—'


def tabla_frontera(r, uni, fams=None):
    U = r['universos'].get(uni)
    if not U:
        return ['(universo no calculado)']
    L = ['| tau | familia | combinacion | expr. | PnL DEV € (/día) | AS abs (se) | EV/€ | días PnL+ | PnL sin mejor día | Δ vs P0C8 € | IC90 Δ (boot horas) |',
         '|---|---|---|---|---|---|---|---|---|---|---|']
    taus = sorted({t for fr in U['familias'].values() for t in fr['frontera']}, key=float)
    for t in taus:
        best = None
        for fam, fr in U['familias'].items():
            if fams and fam not in fams:
                continue
            b = fr['frontera'].get(t)
            if b and (best is None or b['pnl'] > best[1]['pnl']):
                best = (fam, b)
        if not best:
            L.append(f'| {t} | sin combinacion factible | | | | | | | | | |')
            continue
        fam, b = best
        L.append(f"| {t} | {fam} | {combo_txt(b)[:170]} | {corto(b['expresable'])} | {f(b['pnl'], 2)} ({f(b['pnl_dia_medio'], 2)}) | {f(b['as_abs'], 4)} ({f(b.get('se_as'), 3, False)}) | "
                 f"{f(b['ev_eur'], 3)} | {b['dias_pnl_pos']}/{b['n_dias']} | {f(b.get('pnl_sin_mejor_dia'), 2)} | {f(b['delta_pnl_vs_p0c8'], 2)} | {b.get('ic90_delta_pnl_boot_horas')} |")
    return L


def tabla_familias(r, uni):
    U = r['universos'].get(uni)
    if not U:
        return []
    L = [f'| familia | combinaciones | PnL>0 y AS>=0 (todos los días PnL>0) | idem AS >= -banda | mejor tau=0: PnL € / AS | LODO OOS PnL € (P0C8) / AS OOS | max-T p fam / p global (bloques día-hora) | p por días (mín) |',
         '|---|---|---|---|---|---|---|---|']
    for fam, fr in U['familias'].items():
        b = fr['frontera'].get('0.0')
        cn = fr.get('conteos') or {}
        k0 = [k for k in cn if k == 'tau=0.0']
        kb = [k for k in cn if k != 'tau=0.0']
        c0 = f"{cn[k0[0]]['pnl_pos_y_as_ge_tau']} ({cn[k0[0]]['ademas_pnl_pos_todos_los_dias']})" if k0 else 'PD (no enumerable)'
        cb = f"{cn[kb[0]]['pnl_pos_y_as_ge_tau']} ({cn[kb[0]]['ademas_pnl_pos_todos_los_dias']})" if kb else '—'
        lo = fr['lodo']
        mt = fr.get('maxT') or {}
        L.append(f"| {fam} | {fr['n_combinaciones']} | {c0} | {cb} | {f(b['pnl'], 2) if b else '—'} / {f(b['as_abs'], 4) if b else '—'} | "
                 f"{f(lo['oos_pnl'], 2)} ({f(lo['p0c8_pnl'], 2)}) / {f(lo['oos_as'], 4)} | {mt.get('p_familia_bloques_dia_hora', '—')} / {mt.get('p_global_universo_bloques_dia_hora', '—')} | "
                 f"{mt.get('p_familia_por_dias', '—')} ({mt.get('p_min_por_dias', '—')}) |")
    return L


def verificacion(res):
    """legitimidad de la corrida (encargo chief 4-Dic 09:34Z): cobertura celdas x monedas x dias reales, valida 118/118, cache de la prueba."""
    L = ['## Verificación de la corrida (legitimidad de los ~4 min)', '']
    try:
        man = json.load(open(CE.OUT + '/manifest_tabla.json'))
        val = json.load(open(CE.OUT + '/valida_tabla.json'))
        caches = sorted(os.listdir(CE.OUT + '/cache'))
        pordia = {}
        for n in caches:
            if n.endswith('.npz'):
                d = n[:-4].rsplit('_', 1)[-1]
                pordia[d] = pordia.get(d, 0) + 1
        L.append(f"- extrae: {len(man['entradas'])} entradas celda×día = {len(man['celdas'])} celdas × {len(man['dias'])} días ({', '.join(f'{d} {k}' for d, k in sorted(pordia.items()))}); "
                 f"fuera_rango {man.get('fuera_rango')}; tabla sha256 script {man['script_sha256'][:16]}.")
        for c in ('xrp', 'eth', 'sol'):
            t = man.get(f'tabla_{c}', {})
            v = val['por_moneda'].get(c, {})
            L.append(f"- {c.upper()}: días {', '.join(t.get('dias', []))}; |U*| {t.get('ustar_total')}; unidades sin tf {t.get('unidades_sin_tf')}; valida T60 vs agg/aggB (pnl, rellenos, AS, lados): "
                     f"{v.get('identicas')}/{v.get('comparadas')} idénticas.")
        L.append(f"- valida: discrepancias {len(val.get('discrepancias', []))}. Las 6 entradas de la prueba de 2 celdas (anteriores a 09:31Z) se recalcularon en fresco y son idénticas (112/112 arrays): la caché era legítima.")
    except Exception as e:                                                     # fail loud: no se oculta
        L.append(f"- ERROR leyendo manifest/valida/cache: {e!r}")
    L += ["- Arreglo 4-Dic 09:40Z en `prepara` (busca): el representante de cada grupo de duplicados exactos pasa a ser SIEMPRE el más desplegable "
          "(antes un grupo {G3, sinG} quedaba representado por G3 y la celda desplegable desaparecía de HOY/PIEZAS: XRP HOY 36→41 opciones, ETH 46→48, SOL →53). "
          "Busca e informe re-ejecutados tras el arreglo; la tabla (extrae/valida) no cambia. Grupos de duplicados: `grupos_duplicados_exactos_t60` en el JSON.", '']
    return L


def anexos(res):
    """LODO estricto, anexo T_STOP x ASENTAR (tvar_4dic.json) y lo que debe ver el validador."""
    L = ['## LODO estricto (regla de Javi: AS absoluta OOS >= 0 y PnL OOS > P0C8 en los mismos días; sin pliegues vacíos)', '',
         '| moneda | universo | familia | PnL OOS € | P0C8 € | AS OOS | elección por pliegue (prueba: PnL) |', '|---|---|---|---|---|---|---|']
    nok = 0
    for c, r in res['por_moneda'].items():
        for uni, U in r['universos'].items():
            for fam, fr in U['familias'].items():
                lo = fr['lodo']
                if lo.get('pliegues_sin_eleccion', 1) == 0 and lo.get('oos_as') is not None and lo['oos_as'] >= 0 and lo['oos_pnl'] > lo['p0c8_pnl']:
                    nok += 1
                    el = ' ‖ '.join(f"{p['test'][5:]}: {f(p['test_pnl'], 1)} ({p['eleccion'][:70]})" for p in lo['pliegues'])
                    L.append(f"| {c.upper()} | {uni} | {fam} | {f(lo['oos_pnl'], 2)} | {f(lo['p0c8_pnl'], 2)} | {f(lo['oos_as'], 4)} | {el} |")
    L += ['', f'- {nok} (moneda, universo, familia) pasan el LODO estricto. XRP: solo HOY F4_régimen con 2 pliegues (uno peor que P0C8). ETH: solo HOY_OFF US/resto OFF (celda US distinta en cada pliegue). '
          'SOL: la estática T120 (W1_K6R_on_G250(h250)_W0_c8 banda G0) gana en los 3 pliegues; las familias finas (F3, rejillas) caen fuera de muestra.', '']
    tv = None
    try:
        tv = json.load(open(CE.OUT + '/tvar_4dic.json'))
    except Exception as e:
        L += [f'- Anexo T_STOP×ASENTAR no disponible: {e!r}', '']
    if tv:
        L += ['## Anexo T_STOP × ASENTAR (estáticas DESPLEGABLE+P0C8, variante FIJA; `combos_exhaustivos_tvar_4dic.py` → `combos_exhaustivos_4dic/tvar_4dic.json`)', '',
              '- Emulación por filtro de unidades (no es sim exacta). "únicas" = sin duplicados exactos. LODO = elegir la celda con AS>=0 en los días de entrenamiento y medir el día de prueba.', '']
        for c, r in tv['por_moneda'].items():
            L += [f"### {c.upper()} (días {', '.join(r['dias'])}; P0C8 {f(r['p0c8']['pnl'], 2)} €, AS {f(r['p0c8']['as_abs'], 4)})", '',
                  '| variante | celdas PnL>0 y AS>=0 (únicas; todos los días PnL>0) | mejor con AS>=0 | PnL € | AS | EV/€ | rellenos | PnL por día | LODO OOS € (P0C8) | AS OOS |', '|---|---|---|---|---|---|---|---|---|---|']
            for k, x in r['variantes'].items():
                b = x.get('mejor_as_ge0') or {}
                lo = x['lodo']
                L.append(f"| {k} | {x['n_unicas_pnl_pos_as_ge0']} ({x['n_unicas_ademas_todos_dias_pos']}) | {b.get('celda', '—')} | {f(b.get('pnl'), 2)} | {f(b.get('as_abs'), 4)} | {f(b.get('ev_eur'), 3)} | "
                         f"{b.get('rell', '—')} | {b.get('pnl_por_dia', '—')} | {f(lo['oos_pnl'], 2)} ({f(lo['p0c8_pnl'], 2)}) | {f(lo['oos_as'], 4)} |")
            lo = r['lodo_celda_x_variante_libres']
            L += ['', f"- LODO con celda×variante libres: {f(lo['oos_pnl'], 2)} €, AS OOS {f(lo['oos_as'], 4)} (control: coincide con PIEZAS F1_estática del JSON principal).",
                  '', 'Mecanismo — PnL de los rellenos de cada tramo final, por día (rellenos), y AS del tramo:', '', '| celda | [T-120,T-60) | AS | [T-150,T-120) | [T-180,T-150) |', '|---|---|---|---|---|']
            for t in r.get('tramos_tardios', []):
                g = lambda z: ' / '.join(f"{f(p, 1)} ({n})" for p, n in zip(z['pnl_por_dia'], z['rell_por_dia']))
                L.append(f"| {t['celda']} | {g(t['T60_T120'])} | {f(t['T60_T120']['as_abs'], 4)} | {g(t['T120_T150'])} | {g(t['T150_T180'])} |")
            L.append('')
        L += ['- Lectura: en SOL el tramo [T-120,T-60) pierde los 3 días en las 3 celdas (AS −0,03/−0,04): T120 es mitigación casi gratis. En ETH y XRP ese tramo tiene la PEOR AS (−0,02/−0,09) '
              'pero PnL positivo 2/3 y 2/2 días: allí T_STOP compra AS con EV (el markout corto y el PnL a resolución divergen en los rellenos tardíos). '
              'El perfil de PnL por T no es monótono (en SOL [T-150,T-120) gana +27 € con 19 rellenos): ruido binario de ~±2,4 €/relleno; T150 como sensibilidad obligatoria.', '',
              '- Discrepancia con PIEZAS_MITIGACION: su fila SOL "T150" (+0,007, 9→25 €) coincide con nuestra T120 (+0,0074, +25,3 €), no con T150 (+0,0089, +15,1 €); XRP y ETH sí cuadran con T150. A revisar por el validador.', '']
    L += ['## Adenda POST-HOC a la cola (elegida DESPUÉS de ver el LODO; no sustituye a la regla fija de arriba)', '',
          '- **J2b_SOL_T120_estatica** (3 día-sims 16/17/25-N): SOL = B_W1_K6R_on_G250h250_W0_c8_ninguno_G0_dup0 con T_STOP=120 todo el día; ETH y XRP como en J1. Necesita T_STOP por moneda + J0.',
          '- **J2c_SOL_T150_sensibilidad** (3 día-sims): la MISMA celda con T_STOP=150 (si J2b solo se sostiene en T120 exacto, es ruido).',
          '- ASENTAR: fuera de la primera ola (emulación = cota; LODO de toda variante fija con ASENTAR negativo o < P0C8 en las 3 monedas).',
          '- Primera ola recomendada: J0 + J1 + J2b = 7 día-sims; luego J2c/J2/J3 según resultado. J4 (rejillas) solo exploratoria. XRP: el cuello es la potencia (2 días), no la búsqueda.', '',
          '## Qué debe comprobar el validador / red-team (esto NO está autocertificado)', '',
          '1. Recalcular 3-4 celdas×variantes desde las unidades crudas (incl. la estática SOL T120 y P0C8) y comparar con tabla_{c}.npz; confirmar que T_STOP filtra por T_fill = fin − tf/1000 > t_stop.',
          '2. Que la emulación T_STOP ≈ sim exacta: J0 bit a bit con T60 y J2b vs la tabla (cupo liberado por cortar antes NO está modelado).',
          '3. Multiplicidad: max-T por familia (ninguna p < 0,05; mín 0,17 SOL AMPLIO F5; SOL estática T120 p familia 0,30, p individual 0,0475 sin corregir); BH 0 descubrimientos en las 3 monedas. Revisar que el nulo por bloques día-hora no es anticonservador.',
          '4. LODO: 3 pliegues (2 en XRP); que la elección del pliegue no usa el día de prueba (umbrales de régimen poblacionales 22-Oct..28-N incluyen los días DEV: comprobar fuga).',
          '5. Potencia de la AS: se por bootstrap de horas 0,011-0,025 (cota inferior); distinguir AS 0 de −0,02 con 90 % de potencia exige ~8 días en ETH, ~23 en XRP y ~29 en SOL.',
          '6. Que el arreglo del representante (09:40Z) no cambia la tabla y solo añade opciones desplegables; reejecutar busca y comparar sha.',
          '7. Discrepancia SOL T150/T120 con PIEZAS_MITIGACION y la divergencia markout-vs-PnL de los rellenos tardíos en ETH/XRP (implicaciones para la regla AS>=0).', '']
    return L


def informe(res):
    Q, jobs = cola(res)
    res['cola_sim_exacta'] = jobs
    res['candidatas_por_moneda'] = {c: {k: (None if v is None else dict(familia=v['familia'], universo=v['universo'], lodo_ok=v['lodo_ok'], combo=v['combo'], lodo=v['lodo'], maxT=v['maxT']))
                                        for k, v in q.items()} for c, q in Q.items()}
    n_tot = 0
    for c, r in res['por_moneda'].items():
        for uni, U in r['universos'].items():
            for fam, fr in U['familias'].items():
                if isinstance(fr['n_combinaciones'], int):
                    n_tot += fr['n_combinaciones']
    res['n_combinaciones_enumeradas_total'] = n_tot
    L = ['# COMBOS_EXHAUSTIVOS_4dic — búsqueda exhaustiva de carteras por moneda (EV máx con AS absoluta >= 0)', '',
         f"Generado {CE.utc()} por `combos_exhaustivos_informe_4dic.py` desde `{J}` (busca sha256 {res['script_busca_sha256'][:16]}, tabla sha256 {res['script_tabla_sha256'][:16]}).",
         'Alpha-miner (no autocertifica). **Nada aquí es rentable**: todo es PEGADO por ventana sobre unidades F7 (motor engine_v5_ms2 + passT_v4, latencias 144804a5, fee real por mercado y fecha); '
         'solo la sim exacta conjunta (3 monedas, cupo compartido) puede confirmarlo. DEV 16/17/25-N (XRP 17/25: 16-N PARTIAL). EVAL 26-28 consumido y ciegos >=29-N NO tocados.', '',
         '## Definiciones', '- PnL = Σ pnl_unidad principal (maker sin fee, rebate 0,2·fee tomador por moneda y fecha). Unidad = 1.er relleno mercado-lado.',
         '- AS absoluta = Σ q·(mkb1+tick) / Σ q·L (cociente de SUMAS, ponderado por €), en carteras A_total/C_total. EV/€ = PnL/Σ q·L. EV/lado = PnL/|U*| (U* fijo por moneda-día).',
         '- Variantes emuladas por filtro de unidades: T120/T150/T180 = quitar rellenos con T_fill <= t_stop (casi exacta salvo cupo); ASENTAR = quitar rellenos cuya orden se colocó <1,67 s tras la anterior del lado (COTA: sin re-relleno posterior). D_DEC no es emulable con unidades (necesita sim).',
         f"- Universos: HOY (desplegable hoy; en carteras misma W y banda), HOY_OFF (+ apagar franja), PIEZAS (+ T_STOP/ASENTAR, P0C8 incluido), AMPLIO (+ gatillos PA/G3, dup1, OFF).", '',
         f"Combinaciones enumeradas explícitamente (todas las monedas y universos): **{n_tot:,}**".replace(',', '.') + ' (las rejillas y régimen×US se optimizan exactamente por programación dinámica sobre espacios de 10^6 a 10^70, no enumerables).', '']
    L += verificacion(res)
    for c in res['por_moneda']:
        r = res['por_moneda'][c]
        p0 = r['p0c8']
        L += [f"## {c.upper()} (días {', '.join(r['dias'])})", '',
              f"- P0C8 (B actual, cupo 8): PnL {f(p0['pnl'], 2)} € ({f(p0['pnl_dia_medio'], 2)} €/día), AS {f(p0['as_abs'], 4)} (se {f(p0.get('se_as'), 3, False)}), EV/€ {f(p0['ev_eur'], 3)}, rellenos {p0['rell']}, días PnL+ {p0['dias_pnl_pos']}/{p0['n_dias']}.",
              f"- Opciones: {r['n_opciones_brutas']} brutas (celdas×variantes) → {r['n_opciones_unicas']} únicas ({r['n_alias']} duplicados exactos colapsados). Ventanas régimen alto: {r['frac_ventanas_alto']}.",
              f"- Potencia: error típico de la AS por bootstrap de horas (cota inferior) en estáticas HOY p10/p50/p90 = {r['potencia']['se_as_estaticas_HOY']['p10']}/{r['potencia']['se_as_estaticas_HOY']['p50']}/{r['potencia']['se_as_estaticas_HOY']['p90']}; "
              f"banda de error de la criba = {r['potencia']['banda_error_criba']}. Por días: p mínimo alcanzable {1 / 2 ** len(r['dias']):.3f} (sin potencia).", '']
        for uni in ('HOY', 'HOY_OFF', 'PIEZAS', 'AMPLIO'):
            if uni not in r['universos']:
                continue
            L += [f"### {c.upper()} — universo {uni} ({r['universos'][uni]['n_opciones']} opciones)", '', 'Frontera EV–AS SIMPLE (F1 estática, F2 US, F3 franja; in-sample):', ''] + \
                 tabla_frontera(r, uni, FAM_SIMPLE) + ['', 'Frontera EV–AS envolvente de TODAS las familias (in-sample; rejillas = máximo sobreajuste):', ''] + tabla_frontera(r, uni) + \
                 ['', 'Por familia (tau=0):', ''] + tabla_familias(r, uni) + ['']
            bh = r['universos'][uni].get('BH_estaticas')
            if bh:
                L.append(f"- BH (q=0,10) sobre {bh['n_tests']} estáticas, ΔPnL vs P0C8 por bloques día-hora: {len(bh['descubrimientos_todas'])} descubrimientos; entre las {bh['n_as_ge0']} con AS>=0: "
                         f"{len(bh['descubrimientos_entre_as_ge0'])} ({', '.join(bh['descubrimientos_entre_as_ge0'][:6])}). p mínimo {bh['p_min']} ({bh['opcion_p_min']}).")
                L.append('')
            for fam, fr in r['universos'][uni]['familias'].items():
                if fr.get('lista'):
                    L.append(f"- Lista completa {fam}: `{fr['lista']['fichero']}` ({fr['lista']['filas']} filas con PnL>0 y AS >= -banda; {fr['lista']['as_ge0']} con AS>=0).")
            L.append('')
        cr = r.get('cruces', {})
        if cr.get('P2_pares_recalculados'):
            L += ['### Pares P2 congelados recalculados (AS por € vs AS por lados de P2)', '', '| US | resto | PnL/día P2 | PnL/día aquí | AS P2 (por lados) | AS por € | se | días PnL+ |', '|---|---|---|---|---|---|---|---|']
            for p in cr['P2_pares_recalculados']:
                if 'error' in p:
                    L.append(f"| {p['us']} | {p['resto']} | error: {p['error']} | | | | | |")
                    continue
                L.append(f"| {p['us']} | {p['resto']} | {f(p['p2_pnl_dia'], 2)} | {f(p['pnl_dia'], 2)} | {f(p['p2_as_abs_por_lados'], 4)} | {f(p['as_abs_eur'], 4)} | {f(p.get('se_as'), 3, False)} | {p['dias_pnl_pos']} |")
            L.append('')
        if cr.get('PIEZAS_reproduccion'):
            L += ['### Reproducción de PIEZAS_MITIGACION (T150/ASENTAR por filtro)', '', '| celda | AS base (PIEZAS) | AS T150 (PIEZAS) | T60 PnL/AS | T120 | T150 | T180 | ASENTAR | T150+ASENTAR |', '|---|---|---|---|---|---|---|---|---|']
            for p in cr['PIEZAS_reproduccion']:
                def g(k):
                    v = p.get(k)
                    return '—' if not v else f"{f(v['pnl'], 1)} / {f(v['as_abs'], 4)}"
                L.append(f"| {p['celda']} | {f(p['piezas_as_base'], 4)} | {f(p['piezas_as_t150'], 4)} | {g('T60')} | {g('T120')} | {g('T150')} | {g('T180')} | {g('T60+ASENTAR')} | {g('T150+ASENTAR')} |")
            L.append('')
    L += anexos(res)
    L += ['## Cola propuesta de simulación exacta (regla fija: LODO manda; ver `cola_sim_exacta` en el JSON)', '']
    tot = 0
    for jb in jobs:
        tot += jb['dia_sims']
        L.append(f"- **{jb['job']}** (prioridad {jb['prioridad']}, {jb['dia_sims']} día-sims: {', '.join(jb['dias'])}). {jb.get('nota', '')}")
        for c, v in jb.get('config_por_moneda', {}).items():
            L.append(f"  - {c.upper()}: {v} [{jb['respaldo'][c]}]")
        if jb.get('necesita'):
            L.append(f"  - Necesita: {', '.join(jb['necesita'])}")
    L += ['', f'Total: {tot} día-sims si se lanzan todas (J4 es exploratoria: solo si su LODO lo respalda).', '',
          '## Qué hace falta en el ejecutor/motor para expresarlas', '',
          '- EXPRESABLE_HOY: estática por moneda o 1 franja contigua [h0,h1) por moneda cambiando solo k_sem/calma/F/g250/hold (rama f7-cartera-exacta-4dic 0db2029deed, pendiente /code-review).',
          '- NECESITA_T_STOP: parámetro t_stop por moneda (y por franja si cambia dentro) en motor (hoy KS.carga_k6r().ns["T_STOP"] global) y ejecutor (`t_stop_s` en bk_f7_config.por_moneda) + test de identidad T_STOP=60.',
          '- NECESITA_ASENTAR: temporizador por lado 1,67 s tras repegado/cancelación (config E0_asentar existe; falta instalarla por moneda dentro de F7) — la emulación es una COTA.',
          '- NECESITA_CODIGO_W / BANDA: cambiar rearme.w o banda dentro de la franja (PWB derivado sin /code-review).',
          '- NECESITA_CODIGO_OFF: apagar una moneda en una franja. NECESITA_CODIGO_MULTI: >2 franjas por moneda. NECESITA_CODIGO_REGIMEN: conmutar por rv60_pool en el ejecutor (la sim PW ya lo hace con etiquetas R-T*).',
          '- SIM_PW_ETIQUETA_POR_MONEDA: hoy f7_porventana usa UNA etiqueta por ventana para las 3 monedas; franjas distintas por moneda exigen etiqueta por moneda en la sim.',
          '- P0C8 no es una celda F7: no puede ser una mitad de conmuta (NECESITA_CODIGO_P0C8_EN_CONMUTA).', '',
          '## Incertidumbres que no se esconden', '',
          '- 3 días de DEV (2 en XRP): el in-sample de familias con 276 particiones o 24 bloques está inflado por selección (maldición del ganador); el LODO por días (3 o 2 pliegues) es la única defensa y es MUY ruidoso.',
          '- El max-T por bloques día-hora supone horas intercambiables dentro del día (anticonservador si hay correlación intradía); la versión por días es honesta pero sin potencia (p >= 1/8 ETH/SOL, 1/4 XRP).',
          '- El pegado por ventana solo está certificado para R-T1/R-T3 el 16-N (829/829); el cupo 8 y el hilo son compartidos entre monedas: cualquier cartera exige sim exacta CONJUNTA.',
          '- T_STOP emulado quita rellenos pero no libera cupo para otros mercados (sesgo desconocido); ASENTAR emulado es una cota (no modela el re-relleno tras esperar). D_DEC no emulable.',
          '- Las etiquetas de régimen (rv60_pool, umbrales de población 22-Oct..28-N) son causales; NaN => alto (fail-closed).', '']
    with open(MD + '.tmp', 'w') as fh:
        fh.write('\n'.join(L))
    os.replace(MD + '.tmp', MD)
    CE.atomico_json(J, res)
    print('INFORME', MD, 'dia_sims', tot)
    return 0


if __name__ == '__main__':
    sys.exit(informe(json.load(open(J))))
