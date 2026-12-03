"""Tests del arreglo del incidente RTDS -> PolyBolt (02-Dic): escritura de ticks Chainlink
de PolyBolt en chainlink_*.csv (sin Pyth, sin duplicados), rechazo 400 de RTDS y vigía."""
import asyncio
import csv
import json
from datetime import datetime, timedelta, timezone

import pytest

import fetch_chainlink_prices as fcp
import fetch_polybolt_prices as fpp
import vigia_chainlink_fuente_real as vig


@pytest.fixture
def dir_tmp(tmp_path, monkeypatch):
    monkeypatch.setattr(fcp, "DIR_PRICES", tmp_path)
    monkeypatch.setattr(fcp, "_ULTIMO_WS_TS", None)
    return tmp_path


def _filas_csv(d):
    f = d / f"chainlink_{datetime.now(timezone.utc):%Y-%m-%d}.csv"
    with open(f) as fh:
        return list(csv.reader(fh))


def test_escribir_tick_dedup_y_orden(dir_tmp):
    assert fcp._escribir_tick("BTC", 100.0, 1000)
    assert not fcp._escribir_tick("BTC", 100.0, 1000)       # mismo ws_ts: duplicado
    assert not fcp._escribir_tick("BTC", 99.0, 999)         # más antiguo
    assert fcp._escribir_tick("ETH", 5.0, 1000)             # otro activo, independiente
    assert fcp._escribir_tick("BTC", 101.0, "2000")         # ws_ts como str
    assert not fcp._escribir_tick("BTC", 1.0, None)         # ws_ts inválido: fail-closed
    filas = _filas_csv(dir_tmp)
    assert filas[0] == ["timestamp_utc", "asset", "price_usd", "ws_timestamp_ms", "source"]
    assert [r[1:] for r in filas[1:]] == [["BTC", "100.0", "1000", "chainlink"],
                                          ["ETH", "5.0", "1000", "chainlink"],
                                          ["BTC", "101.0", "2000", "chainlink"]]


def test_reinicio_recupera_ultimo_ws_de_la_cola_e_ignora_pyth(dir_tmp, monkeypatch):
    f = dir_tmp / f"chainlink_{datetime.now(timezone.utc):%Y-%m-%d}.csv"
    f.write_text("timestamp_utc,asset,price_usd,ws_timestamp_ms,source\n"
                 "2026-12-02T00:00:00+00:00,BTC,1,5000,chainlink\n"
                 "2026-12-02T00:00:01+00:00,BTC,1,9000,polybolt_fallback\n")
    monkeypatch.setattr(fcp, "_ULTIMO_WS_TS", None)        # "reinicio"
    assert not fcp._escribir_tick("BTC", 1.0, 5000)          # ya estaba (snapshot tras reinicio)
    assert fcp._escribir_tick("BTC", 1.0, 6000)              # la fila pyth no bloquea
    assert fcp._escribir_tick("SOL", 1.0, 1)


def test_filas_de_update_y_snapshot():
    upd = {"channel": "price.crypto", "payload": {"symbol": "btcusd", "value": 1.0,
           "full_accuracy_value": "1.23456789", "timestamp": 1796209425000, "source": "chainlink"}}
    f = fpp._filas_de(upd)
    assert f[0][1:] == ["BTC", "spot", 1.23456789, 1796209425000, 0, "chainlink"]
    snap = {"channel": "price.crypto", "snapshot": True, "payload": {"symbol": "ethusd", "source": "chainlink",
            "data": [{"value": 2.0, "timestamp": 2000}, {"value": 1.0, "timestamp": 1000}]}}
    f = fpp._filas_de(snap)
    assert [(r[1], r[4], r[5], r[6]) for r in f] == [("ETH", 2000, 1, "chainlink"), ("ETH", 1000, 1, "chainlink")]


def test_failover_solo_chainlink_spot_sin_pyth_ni_twap(dir_tmp):
    ahora = "2026-12-02T00:00:00.000+00:00"
    filas = [[ahora, "BTC", "spot", 10.0, 3000, 1, "chainlink"],
             [ahora, "BTC", "spot", 9.0, 2000, 1, "chainlink"],     # snapshot desordenado: se ordena
             [ahora, "BTC", "spot", 11.0, 4000, 0, "pyth"],          # pyth: NUNCA
             [ahora, "BTC", "twap60", 12.0, 5000, 0, "chainlink"],   # twap: NUNCA
             [ahora, "BTC", "spot", 13.0, 6000, 0, ""]]              # proveedor desconocido: NUNCA
    assert fpp._failover_chainlink(filas) == 2
    assert fpp._failover_chainlink(filas) == 0                      # repetido (snapshot tras reconexión)
    filas_csv = _filas_csv(dir_tmp)
    assert [(r[2], r[3], r[4]) for r in filas_csv[1:]] == [("9.0", "2000", "chainlink"), ("10.0", "3000", "chainlink")]


class _WSFalso:
    def __init__(self, mensajes):
        self.m = list(mensajes)

    async def send(self, _):
        pass

    async def recv(self):
        return self.m.pop(0)

    async def __aenter__(self):
        return self

    async def __aexit__(self, *a):
        return False


MOVIDO = json.dumps({"body": {"message": "Price topics moved to PolyBolt (wss://ws-live-v2.polymarket.com/ws), "
                              "please visit https://docs.polymarket.com/migrate/rtds-to-polybolt"}, "statusCode": 400})


def test_rtds_400_lanza_rechazo(monkeypatch):
    monkeypatch.setattr(fcp.websockets, "connect", lambda *a, **k: _WSFalso([MOVIDO]))
    with pytest.raises(fcp._RechazoRTDS) as e:
        asyncio.run(fcp._correr_una_conexion())
    assert e.value.causa == "rtds_movido_polybolt" and e.value.status == "400"


def test_rechazo_latch_por_causa(monkeypatch, tmp_path):
    enviados = []
    monkeypatch.setattr(fcp, "_avisar", enviados.append)
    monkeypatch.setattr(fcp, "_latch_causa", None)
    monkeypatch.setattr(fcp, "LATCH_PATH", tmp_path / "latch.json")
    ex = fcp._RechazoRTDS(json.loads(MOVIDO))
    fcp._rechazo(ex)
    fcp._rechazo(fcp._RechazoRTDS(json.loads(MOVIDO)))
    assert len(enviados) == 1
    fcp._rtds_recuperado()
    fcp._rtds_recuperado()
    assert len(enviados) == 2 and enviados[1].startswith("✅")
    fcp._rechazo(ex)
    assert len(enviados) == 3


def test_main_espera_300s_tras_rechazo(monkeypatch):
    esperas = []

    async def corre():
        raise fcp._RechazoRTDS(json.loads(MOVIDO))

    async def duerme(s):
        esperas.append(s)
        raise KeyboardInterrupt

    monkeypatch.setattr(fcp, "_correr_una_conexion", corre)
    monkeypatch.setattr(fcp, "_avisar", lambda t: None)
    monkeypatch.setattr(fcp.asyncio, "sleep", duerme)
    with pytest.raises(KeyboardInterrupt):
        asyncio.run(fcp.main())
    assert esperas == [300]


def test_vigia_evaluar(tmp_path, monkeypatch):
    monkeypatch.setattr(vig, "DIR_PRICES", tmp_path)
    ahora = datetime.now(timezone.utc)
    f = tmp_path / f"chainlink_{ahora:%Y-%m-%d}.csv"
    reciente = (ahora - timedelta(seconds=10)).isoformat()
    viejo = (ahora - timedelta(seconds=900)).isoformat()
    lineas = ["timestamp_utc,asset,price_usd,ws_timestamp_ms,source"]
    lineas += [f"{reciente},{a},1,1,chainlink" for a in ("BTC", "ETH", "SOL", "XRP", "DOGE")]
    lineas += [f"{viejo},BNB,1,1,chainlink", f"{reciente},BNB,1,2,polybolt_fallback"]
    f.write_text("\n".join(lineas) + "\n")
    caidos = vig.evaluar(vig.ultima_recepcion(ahora), ahora)
    assert [a for a, _ in caidos] == ["BNB"]


def test_vigia_semantica_twap(tmp_path, monkeypatch):
    monkeypatch.setattr(vig, "DIR_PRICES", tmp_path)
    ahora = datetime.now(timezone.utc)
    e = 1796209500000
    ticks = {"BTC": {e - 62000 + 1000 * i: 100.0 + i * 0.01 for i in range(60)}}
    media = sum(v for t, v in ticks["BTC"].items() if e - 62000 <= t <= e - 3000) / 60
    f = tmp_path / f"polybolt_{ahora:%Y-%m-%d}.csv"
    f.write_text("timestamp_utc,asset,canal,value,event_ts_ms,snapshot,source\n"
                 f"x,BTC,twap60,{media},{e},0,chainlink\n"
                 f"x,BTC,twap60,{media*1.001},{e},1,chainlink\n"          # snapshot: se ignora
                 f"x,BTC,spot,1,{e},0,pyth\n")
    d = vig.desvio_twap_bps(ticks, ahora)
    assert len(d) == 1 and d[0] < 1e-6


def test_latch_persiste_entre_reinicios(monkeypatch, tmp_path):
    enviados = []
    monkeypatch.setattr(fcp, "_avisar", enviados.append)
    monkeypatch.setattr(fcp, "LATCH_PATH", tmp_path / "latch.json")
    monkeypatch.setattr(fcp, "_latch_causa", None)
    fcp._rechazo(fcp._RechazoRTDS(json.loads(MOVIDO)))
    assert len(enviados) == 1
    monkeypatch.setattr(fcp, "_latch_causa", fcp._leer_latch())   # simula reinicio del proceso
    fcp._rechazo(fcp._RechazoRTDS(json.loads(MOVIDO)))
    assert len(enviados) == 1
    fcp._rtds_recuperado()
    assert fcp._leer_latch() is None and len(enviados) == 2
    assert not list(tmp_path.glob("*.part"))
