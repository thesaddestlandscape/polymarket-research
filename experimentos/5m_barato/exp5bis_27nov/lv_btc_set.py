#!/usr/bin/env python3
"""lv_btc_set.py [--fuente latencias_vigentes.json] [--out-dir latencias_versiones] [--dry] -- (30-Nov, engineer; prereg B-DEC-K6V2-30NOV-v3 1bis) FIJA el set de latencias BTC del ensayo 30-N/1-D (acaba ~1-D 15:40Z).
Flujo: (1) el post-run del ensayo ya recalcula `latencias_vigentes.json` (recalcula_latencias_29nov.py --run <run>, automatico); (2) este script lee ese fichero (solo lectura), comprueba que BTC esta MEDIDO (L_alta/L_cancel centrales con rx_ms,
>= N_MIN_ANCLAS anclas, no provisional/usable_central, ack_http_km post/delete p50) y, si pasa, COPIA el fichero INMUTABLE a latencias_versiones/latencias_btc_<sha16>.json y escribe FIRMA_LAT_BTC.json (sha256 del fichero, sha256_contenido, valores BTC, tabla SIM-L de BTC con las MISMAS reglas de redondeo que lv_a_siml.tabla_por_moneda).
Si no pasa: estado DATA_BLOCKED_BTC (rc 3), NO escribe el set. El sha de FIRMA_LAT_BTC.json lo registra el chief en FIRMAS ANTES de simular BTC. Nunca toca el set BASE de ETH/SOL/XRP ni el puntero vigente."""
import argparse, hashlib, json, os, shutil, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
FUENTE_DEF = os.path.join(HERE, 'latencias_vigentes.json'); OUT_DEF = os.path.join(HERE, 'latencias_versiones')
N_MIN_ANCLAS = 100                                    # plan ensayo BTC: >=100 anclas BTC unicas con firma de tamano; censura <=10 % (=> usable_central)


def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def evalua(LV):
    """-> (razones_de_bloqueo, valores BTC). Razones vacias = BTC medido."""
    r = []; v = {}
    for tabla in ('L_alta_central', 'L_cancel_central'):
        x = (LV.get(tabla) or {}).get('BTC') or {}
        if x.get('rx_ms') is None: r.append(f'{tabla}.BTC.rx_ms no medido ({x.get("calidad")})')
        elif x.get('n', 0) < N_MIN_ANCLAS: r.append(f'{tabla}.BTC n={x.get("n")} < {N_MIN_ANCLAS}')
        elif x.get('provisional') or not x.get('usable_central'): r.append(f'{tabla}.BTC provisional/no central ({x.get("calidad")})')
        v[tabla] = dict(rx_ms=x.get('rx_ms'), ex_ms=x.get('ex_ms'), n=x.get('n'))
    km = ((LV.get('por_moneda') or {}).get('BTC') or {}).get('ack_http_km') or {}
    for f in ('post', 'delete'):
        p50 = (km.get(f) or {}).get('p50')
        if p50 is None: r.append(f'ack_http_km.{f}.p50 BTC no medido')
        v[f'ack_http_km_{f}_p50'] = p50
    return r, v


def tabla_btc(LV):
    """Fila SIM-L de BTC (misma regla que lv_a_siml.tabla_por_moneda); exige BTC medido."""
    import lv_a_siml as LVA
    r, _ = evalua(LV)
    if r: raise LVA.LatenciasBase('BTC no medido: ' + '; '.join(r))
    return LVA.tabla_por_moneda(LV, ('BTC',))['BTC']


def main(a):
    LV = json.load(open(a.fuente)); razones, vals = evalua(LV)
    f = dict(measurement_id='B-DEC-K6V2-30NOV-v3', tipo='FIRMA_LAT_BTC', generado_utc=time.strftime('%FT%TZ', time.gmtime()), fuente=a.fuente, fuente_sha256=sha(a.fuente), version_fuente=LV.get('version'), valores_btc=vals, n_min_anclas=N_MIN_ANCLAS)
    if razones:
        f['estado'] = 'DATA_BLOCKED_BTC'; f['razones'] = razones; print('DATA_BLOCKED_BTC', razones); rc = 3
    else:
        dest = os.path.join(a.out_dir, f'latencias_btc_{sha(a.fuente)[:16]}.json'); f['estado'] = 'COMPLETE'; f['set_btc'] = dest; f['tabla_simL_btc'] = tabla_btc(LV)
        if not a.dry:
            os.makedirs(a.out_dir, exist_ok=True)
            if not os.path.exists(dest): shutil.copy2(a.fuente, dest); os.chmod(dest, 0o444)
            f['set_btc_sha256'] = sha(dest)
        print('COMPLETE', f['tabla_simL_btc']); rc = 0
    if not a.dry or rc: json.dump(f, open(os.path.join(a.out_dir if os.path.isdir(a.out_dir) else HERE, 'FIRMA_LAT_BTC.json' if rc == 0 else 'FIRMA_LAT_BTC_BLOQUEADA.json'), 'w'), indent=1, default=str)
    return rc


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--fuente', default=FUENTE_DEF); ap.add_argument('--out-dir', default=OUT_DEF); ap.add_argument('--dry', action='store_true'); sys.exit(main(ap.parse_args()))
