"""5-Dic: cf_lib_v2.fills_dia excluye el taker-exchange de V1 Y de V3 (fixture en tmp). python3 -I -B test_cf_lib_v2_5dic.py"""
import gzip, os, sys, tempfile
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cf_lib_v2 as L
import cadena_norm as CN
H = 'tipo,bloque,ts_est,tx,log_index,order_hash,maker,taker,side,token_id,maker_amt,taker_amt,fee\n'
with tempfile.TemporaryDirectory() as t:
    p = t + '/m5_onchain_%s.csv.gz'
    rows = ['F,1,10.0,0xa,1,h,0xmaker,0xuser,0,111,2.0,10.0,0\n',                       # relleno de maker: entra
            f'F,1,10.0,0xa,2,h,0xuser,{CN.EX_V1},0,111,2.0,10.0,0\n',                 # fila del tomador V1: fuera
            f'F,1,10.0,0xb,1,h,0xuser,{CN.EX_V3},0,111,2.0,10.0,0\n',                 # fila del tomador V3: fuera (antes entraba como 'tomador')
            f'F,1,10.0,0xb,2,h,0xmaker2,0xuser2,0,111,3.0,10.0,0\n']
    with gzip.open(p % '2026-12-04', 'wt') as f: f.write(H + ''.join(rows))
    L.OC = p; L.token_map = lambda d: {'111': ('ETH', 5, 1000, 'YES')}
    F = L.fills_dia('2026-12-04', ({}, {}))
    assert sorted(F.taker) == ['0xuser', '0xuser2'], F.taker.tolist()
print('OK test_cf_lib_v2_5dic')
# fee por mercado y fecha (nunca 0,07 fijo) + caches/salidas propias de v2
assert L.fee_rate('SOL', '5m', '2026-11-19') == 0.07 and L.fee_rate('ETH', '5m', '2026-11-22') == 0.01 and L.fee_rate('SOL', '5m', '2026-11-24') == 0.01 and L.fee_rate('SOL', '5m', '2026-11-23') == 0.01 and L.fee_rate('ETH', '5m', '2026-12-04') == 0.01
assert L.fee_rate('BTC', '5m', '2026-12-04') == 0.05 and L.fee_rate('ETH', '15m', '2026-12-04') == 0.01 and L.fee_rate('SOL', '15m', '2026-12-04') == 0.01 and L.fee_rate is __import__('fee_mercado').fee_rate
assert L.fee_rate('SOL', '5m', '2026-11-20') == 0.07 and L.fee_rate('SOL', '5m', '2026-11-21') is None      # fecha medida on-chain: 20-Nov entero 0,07; 21-Nov mezcla -> fail-closed
for bad in (('PEPE', '5m'), ('SOL', '60m'), ('DOGE', '5m'), ('BNB', '15m')):
    try: L.fee_rate(bad[0], bad[1], '2026-12-04'); raise SystemExit('FALLO: par no medido %s' % (bad,))
    except KeyError: pass
assert L.fee_rate('DOGE', '5m', '2026-11-01') == 0.07 and L.fee_rate('BNB', '15m', '2026-11-01') == 0.07      # antes del corte: 0,07 en cualquier moneda
try: L.fee_rate('SOL', '60m', '2026-11-01'); raise SystemExit('FALLO: 60m')
except KeyError: pass
assert L.CACHE.endswith('contrafactual_v2/')
import pandas as pd
F = pd.DataFrame(dict(coin=['SOL'], sh=[10.0], pc=[0.5], gana=[1], taker=['0xu'], maker=['0xm']))
A = L.taker_stats_dia(F, '2026-12-04'); assert abs(A.fee.iloc[0] - 0.01 * 10 * 0.25) < 1e-12, A
A = L.taker_stats_dia(F, '2026-11-01'); assert abs(A.fee.iloc[0] - 0.07 * 10 * 0.25) < 1e-12, A
assert L.taker_stats_dia(F, '2026-11-21') is None and L.taker_stats_dia(F, '2026-11-20') is not None and L.taker_stats_dia(F, '2026-11-23') is not None
Fe = F.assign(coin=['ETH']); assert L.taker_stats_dia(Fe, '2026-11-22') is not None and L.taker_stats_dia(Fe, '2026-11-21') is None
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cf_diario_v2.py')).read()
assert "'salidas_v2'" in src and "('cf_diario_v2.py', 'cf_lib_v2.py'" in src and 'CN.normaliza_taker(ch[' in src and 'ch.taker.str.lower() != L.EX' in src
print('OK fee/cache v2')
