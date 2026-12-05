#!/usr/bin/env python3
"""fee_mercado.py (5-Dic, ronda 6): UNICO sitio del fee del TOMADOR cripto por (moneda, marco) y FECHA/HORA, y de su rebate de maker. Lo usan cf_lib_v2 (contrafactual) y mapa_escala/infra/tp1.py (y n4 via tp1).
FUENTE (medicion del chief del 5-Dic): comision efectiva fee/(acciones*p*(1-p)) de los fills on-chain reales del 20 y 21-Nov (n ~ 20 k) por mercado gamma, en BTC, ETH, SOL y XRP de 5m y 15m (8 combinaciones):
  - hasta el 21-Nov 00:00Z todo a 0,07 (el 20-Nov entero es 0,07);
  - el corte es hacia las 21-Nov 00:03Z, identico en las 8 combinaciones: BTC 0,07 -> 0,05; ETH, SOL y XRP 5m y 15m 0,07 -> 0,01;
  - entre las 00:03Z y las 01:15Z hay MEZCLA (los mercados creados antes siguen cobrando 0,07: la fee va por MERCADO, no por hora);
  - desde las 01:15Z solo la tasa nueva. La tasa nueva coincide con el feeSchedule de gamma del 5-Dic (BTC 0,05; ETH/SOL/XRP 0,01; rebateRate 0,2, takerOnly).
Regla `fee_rate(coin, marco, t)`:
  - t con hora (datetime, epoch en segundos o ISO 'YYYY-MM-DDTHH:MM...'): t < 21-Nov 00:00Z -> 0,07; [00:00Z, 01:20Z) -> None (ambiguo); >= 01:20Z -> tasa nueva;
  - t como dia 'YYYY-MM-DD': <= 20-Nov -> 0,07; 21-Nov -> None; >= 22-Nov -> tasa nueva.
  None = el llamador EXCLUYE esa fila/dia (fail-closed), nunca lo cuenta como 0.
ANTES del corte (t < 21-Nov 00:00Z): 0,07 para CUALQUIER moneda cripto en 5m/15m (verificado en gamma desde el 07-Oct). Desde el corte, (moneda, marco) fuera de las 8 combinaciones medidas (BNB, DOGE, HYPE...) -> KeyError. Marcos aceptados: '5m'/'5min' y '15m'/'15min' (60m, 4h... -> KeyError siempre).
Si gamma cambia, vigia_actualizaciones avisa y se edita AQUI (y solo aqui)."""
import datetime as _dt, math as _math, numbers as _numbers, re as _re
import numpy as _np
FEE_ANTES = 0.07
_CORTE_INI = _dt.datetime(2026, 11, 21, 0, 0, tzinfo=_dt.timezone.utc)      # antes: 0,07 seguro
_CORTE_FIN = _dt.datetime(2026, 11, 21, 1, 20, tzinfo=_dt.timezone.utc)     # desde aqui: solo la tasa nueva (mezcla medida hasta 01:15Z)
REBATE_RATE = 0.2       # feeSchedule.rebateRate (gamma, 5-Dic y 07-Oct): el maker recibe el 20 % de la comision del tomador
FEE_DESPUES = {**{(c, m): 0.01 for c in ('ETH', 'SOL', 'XRP') for m in ('5m', '15m')}, ('BTC', '5m'): 0.05, ('BTC', '15m'): 0.05}
_MARCO = {'5m': '5m', '5min': '5m', '15m': '15m', '15min': '15m'}


def _a_utc(t):
    """datetime / epoch en SEGUNDOS (numbers.Real o np.number; ms o NaN -> ValueError) / ISO. Siempre UTC."""
    if isinstance(t, _dt.datetime): return t if t.tzinfo else t.replace(tzinfo=_dt.timezone.utc)
    if isinstance(t, (_numbers.Real, _np.number)) and not isinstance(t, bool):
        x = float(t)
        if not _math.isfinite(x) or abs(x) > 1e11: raise ValueError(f'fee_rate: epoch fuera de rango (segundos esperados, no ms): {t!r}')
        return _dt.datetime.fromtimestamp(x, _dt.timezone.utc)
    x = _dt.datetime.fromisoformat(str(t).replace('Z', '+00:00'))
    return x if x.tzinfo else x.replace(tzinfo=_dt.timezone.utc)


def _es_dia(t):
    """True si t es un str 'YYYY-MM-DD' VALIDO; un str de 10 caracteres con otro formato -> ValueError (no se interpreta como instante)."""
    if not isinstance(t, str) or len(t) != 10: return False
    if not _re.fullmatch(r'\d{4}-\d{2}-\d{2}', t): raise ValueError(f'fee_rate: formato de dia invalido {t!r} (YYYY-MM-DD)')
    _dt.date.fromisoformat(t); return True


def fee_rate(coin, marco, t):
    """Tasa de fee del tomador de (coin, marco) en `t` (dia 'YYYY-MM-DD' o instante): ver regla en el docstring del modulo. None = ambiguo.
    ANTES del corte (t < 21-Nov 00:00Z; dia <= 20-Nov): 0,07 para CUALQUIER moneda cripto en 5m y 15m (verificado en gamma desde el 07-Oct; asi se ha usado siempre).
    KeyError: marco distinto de 5m/15m, o t >= corte con una moneda fuera de BTC/ETH/SOL/XRP (no medida)."""
    mk = _MARCO.get(marco)
    if mk is None: raise KeyError(f'fee_rate: marco no contemplado {marco}')
    if _es_dia(t):
        if t <= '2026-11-20': return FEE_ANTES
        ambiguo = (t == '2026-11-21')
    else:
        u = _a_utc(t)
        if u < _CORTE_INI: return FEE_ANTES
        ambiguo = u < _CORTE_FIN
    k = (coin, mk)
    if k not in FEE_DESPUES: raise KeyError(f'fee_rate: (moneda, marco) no medido tras el corte {(coin, marco)}')
    return None if ambiguo else FEE_DESPUES[k]


def rebate_maker(coin, marco, t, pc, coste):
    """Rebate inferido del maker = fee_rate * REBATE_RATE * (1 - pc) * coste (misma forma que tenia tp1: 0,014*(1-pc)*coste con 0,014 = 0,07*0,2). None si el fee es ambiguo."""
    f = fee_rate(coin, marco, t)
    return None if f is None else f * REBATE_RATE * (1 - pc) * coste
