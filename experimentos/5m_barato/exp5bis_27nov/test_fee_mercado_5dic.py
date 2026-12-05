"""5-Dic ronda 6: fee_mercado (UNICO sitio del fee por (moneda, marco) y dia/hora + rebate del maker). python3 test_fee_mercado_5dic.py"""
import os, sys, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fee_mercado as F
OCHO = [(c, m) for c in ('BTC', 'ETH', 'SOL', 'XRP') for m in ('5m', '15m', '5min', '15min')]
NUEVA = lambda c: 0.05 if c == 'BTC' else 0.01
# por dia: <= 20-Nov 0,07 (el 20-Nov entero); 21-Nov None; >= 22-Nov tasa nueva
for c, m in OCHO:
    assert F.fee_rate(c, m, '2026-10-30') == 0.07 and F.fee_rate(c, m, '2026-11-19') == 0.07 and F.fee_rate(c, m, '2026-11-20') == 0.07, (c, m)
    assert F.fee_rate(c, m, '2026-11-21') is None, (c, m)
    assert F.fee_rate(c, m, '2026-11-22') == NUEVA(c) and F.fee_rate(c, m, '2026-12-04') == NUEVA(c), (c, m)
# por instante: < 21-Nov 00:00Z 0,07; [00:00Z, 01:20Z) None; >= 01:20Z tasa nueva (datetime, epoch e ISO)
U = dt.timezone.utc
for c, m in OCHO:
    assert F.fee_rate(c, m, dt.datetime(2026, 11, 20, 23, 59, 59, tzinfo=U)) == 0.07
    assert F.fee_rate(c, m, dt.datetime(2026, 11, 21, 0, 0, tzinfo=U)) is None and F.fee_rate(c, m, dt.datetime(2026, 11, 21, 1, 19, 59, tzinfo=U)) is None
    assert F.fee_rate(c, m, dt.datetime(2026, 11, 21, 1, 20, tzinfo=U)) == NUEVA(c)
assert F.fee_rate('SOL', '5m', dt.datetime(2026, 11, 21, 0, 30, tzinfo=U).timestamp()) is None and F.fee_rate('SOL', '5m', '2026-11-21T00:30:00Z') is None
assert F.fee_rate('XRP', '15m', '2026-11-21T02:00:00+00:00') == 0.01 and F.fee_rate('XRP', '15m', '2026-11-20T12:00:00') == 0.07
# ANTES del corte: 0,07 para cualquier moneda en 5m/15m (dia e instante); desde el corte, moneda no medida -> KeyError; marco no 5m/15m -> KeyError siempre
for c in ('BNB', 'DOGE', 'HYPE', 'PEPE'):
    for m in ('5m', '15min'):
        assert F.fee_rate(c, m, '2026-10-30') == 0.07 and F.fee_rate(c, m, '2026-11-20') == 0.07 and F.fee_rate(c, m, '2026-11-20T23:59:59Z') == 0.07
        for t in ('2026-11-21', '2026-12-04', '2026-11-21T00:30:00Z', '2026-12-04T10:00:00Z'):
            try: F.fee_rate(c, m, t); raise SystemExit(f'FALLO: {c} {m} {t}')
            except KeyError: pass
for bad in (('SOL', '60min'), ('BTC', '4h'), ('DOGE', '60min')):
    for t in ('2026-10-30', '2026-11-20', '2026-11-21', '2026-12-04', '2026-12-04T10:00:00Z'):
        try: F.fee_rate(bad[0], bad[1], t); raise SystemExit(f'FALLO: {bad} {t}')
        except KeyError: pass
assert abs(F.rebate_maker('ETH', '5min', '2026-10-30', 0.05, 10.0) - 0.014 * 0.95 * 10.0) < 1e-12      # identidad con el 0,014 fijo de tp1 en dias previos al cambio
assert abs(F.rebate_maker('ETH', '5min', '2026-11-20', 0.05, 10.0) - 0.014 * 0.95 * 10.0) < 1e-12      # el 20-Nov ya no se excluye
assert abs(F.rebate_maker('SOL', '5m', '2026-12-04', 0.10, 5.0) - 0.01 * 0.2 * 0.9 * 5.0) < 1e-12
assert abs(F.rebate_maker('BTC', '15m', '2026-12-04', 0.10, 5.0) - 0.05 * 0.2 * 0.9 * 5.0) < 1e-12
assert F.rebate_maker('SOL', '5m', '2026-11-21', 0.10, 5.0) is None
import numpy as np
assert F.fee_rate('SOL', '5m', np.float64(dt.datetime(2026, 11, 21, 0, 30, tzinfo=U).timestamp())) is None and F.fee_rate('SOL', '5m', np.int64(dt.datetime(2026, 11, 21, 2, 0, tzinfo=U).timestamp())) == 0.01
assert F.fee_rate('SOL', '5m', int(dt.datetime(2026, 11, 20, 12, 0, tzinfo=U).timestamp())) == 0.07
for malo in (1.79e12, 1_795_000_000_000, float('nan'), float('inf')):      # epoch en ms / NaN / inf
    try: F.fee_rate('SOL', '5m', malo); raise SystemExit(f'FALLO: epoch {malo}')
    except ValueError: pass
for malo in ('2026/11/21', '21-11-2026', '2026-1-21 ', '2026-13-45', 'abcdefghij'):      # 10 caracteres que NO son YYYY-MM-DD valido
    try: F.fee_rate('SOL', '5m', malo); raise SystemExit(f'FALLO: dia {malo!r}')
    except ValueError: pass
print('OK test_fee_mercado_5dic')
