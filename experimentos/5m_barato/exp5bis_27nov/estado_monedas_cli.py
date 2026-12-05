#!/usr/bin/env python3
"""estado_monedas_cli.py DIA1 DIA2: aplica cadena_v2v3.estado_dia_moneda (definicion UNICA §2) a cada dia con el mapa sa_ms + cache gamma (onchain_v3_token_mapa.json). manifest_complete: de suelo_p5/manifest_suelo_D.json::estado.
Escribe datalogs/exp5bis_27nov/estado_monedas_<D>.json. Pesado (~1 GB, minutos): por cron_pesado."""
import sys, os, json, datetime as dt
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cadena_v2v3 as CV
SU = '/root/polymarket-research-dev-bk/experimentos/5m_barato/b_k_ejecutor/suelo_p5/manifest_suelo_%s.json'
# 2-Dic (AUDITORIA_V2 ambar 3): `onchain_v3_token_mapa.json` esta STALE (ultimo cambio 27-Nov; 6 tokens btc, 0 eth) y no mapea BTC/ETH v2. El mapa extra de BTC sale de gamma_slug_cache (rejilla 5m del dia, registro valido con endDate exacto, via btc_mapa_gamma_28nov.mapa_extra_btc); ETH/SOL/XRP vienen del
# npz (ms2/v1). El fichero stale solo se conserva para bnb/doge/hype (no estan en la cache gamma; fuera de B) y se declara en la salida.
import btc_mapa_gamma_28nov as BG
cache = json.load(open(CV.BASE + 'onchain_v3_token_mapa.json')) if os.path.exists(CV.BASE + 'onchain_v3_token_mapa.json') else {}
extra_legacy = {t: v[0] for t, v in cache.items() if v[0] in ('bnb', 'doge', 'hype') and v[1] in ('5m',)}      # solo 5m (el motor y las ordenes de B son 5m)
d, d1 = dt.date.fromisoformat(sys.argv[1]), dt.date.fromisoformat(sys.argv[2])
while d <= d1:
    ds = d.isoformat()
    try: mc = json.load(open(SU % ds)).get('estado') == 'COMPLETE'
    except Exception: mc = False
    extra = dict(extra_legacy); extra_btc = BG.mapa_extra_btc(ds); extra.update(extra_btc)
    try: r = CV.estado_dia_moneda(ds, mc, extra_mapa=extra)
    except Exception as e: r = dict(error=f'{type(e).__name__}: {e}')
    r['_fuente_mapa'] = dict(btc='gamma_slug_cache (rejilla 5m)', tokens_btc=len(extra_btc), bnb_doge_hype='onchain_v3_token_mapa.json (STALE, solo legacy)', tokens_legacy=len(extra_legacy), eth_sol_xrp=os.path.basename(CV.ruta_mapa(ds)) if 'error' not in r else None)
    _f = CV.BASE + f'exp5bis_27nov/estado_monedas_{ds}.json'      # 5-Dic: escritura atomica (un kill a medias no deja un JSON truncado que el vigia lea)
    with open(_f + '.tmp', 'w') as _fh: json.dump(r, _fh, indent=1)
    os.replace(_f + '.tmp', _f)
    print(ds, 'manifest', mc, {c: (v['estado'], v['filas_F_v2'], v['filas_F_v3'], None if v['join'] is None else round(v['join'], 3), None if v['join_cadena_a_prints'] is None else round(v['join_cadena_a_prints'], 3)) for c, v in r.items() if c != '_global' and 'estado' in v} if 'error' not in r else r, flush=True)
    d += dt.timedelta(days=1)
