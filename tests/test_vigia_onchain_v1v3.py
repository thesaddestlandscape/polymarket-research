"""5-Dic: vigia_onchain_v1v3 con fixture (sin red, sin tocar datalogs). python3 -m pytest tests/test_vigia_onchain_v1v3.py"""
import gzip, os, sys, tempfile
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ + '/scripts'); sys.path.insert(0, RAIZ + '/experimentos/5m_barato/exp5bis_27nov')
import cadena_v2v3 as CV, cadena_norm as CN
import vigia_onchain_v1v3 as V

H = 'tipo,bloque,ts_est,tx,log_index,order_hash,maker,taker,side,token_id,maker_amt,taker_amt,fee\n'
def w(p, nF, taker=CN.EX_V1, nM=0):
    rows = ''.join(f'F,1,1.0,0x{i},1,h,0xm,{taker if i % 3 == 0 else "0xu" + str(i)},0,1,1,1,0\n' for i in range(nF)) + ''.join('M,1,1.0,0x,1,h,0xm,0xt,0,1,1,1,0\n' for _ in range(nM))
    with gzip.open(p, 'wt') as f: f.write(H + rows)

class FakeResp:
    def __init__(s, j): s.j = j
    def json(s): return s.j
def fake_get(version='v2', neg=False):
    return lambda url, params=None, timeout=0: FakeResp([{'version': version, 'negRisk': neg}])

def montar(t, hoy='2026-12-10', v1=300, v3=1200, bajo=None, taker_desc=None):
    CV.V2_DIRS = (t + '/',); CV.V3_DIRS = (t + '/',); CN.KEEP_V1 = (t + '/keep/',)
    import datetime as dt
    for k in range(1, 9):
        d = (dt.date.fromisoformat(hoy) - dt.timedelta(days=k)).isoformat()
        if bajo and k == 1: w(t + f'/onchain_fills_{d}.csv.gz', 30); w(t + f'/onchain_fills_v3_{d}.csv.gz', 100); continue
        w(t + f'/onchain_fills_{d}.csv.gz', v1); w(t + f'/onchain_fills_v3_{d}.csv.gz', v3, taker=taker_desc or CN.EX_V3)

def test_sano_sin_alertas():
    old = (CV.V2_DIRS, CV.V3_DIRS)
    with tempfile.TemporaryDirectory() as t:
        montar(t); a, est = V.evalua('2026-12-10', {}, get=fake_get())
        assert a == {}, a
        a2, est = V.evalua('2026-12-10', est, get=fake_get('v2'))
        assert a2 == {}
    CV.V2_DIRS, CV.V3_DIRS = old

def test_filas_bajas_falta_v3_version_y_taker():
    old = (CV.V2_DIRS, CV.V3_DIRS)
    with tempfile.TemporaryDirectory() as t:
        montar(t, bajo=True); a, est = V.evalua('2026-12-10', {}, get=None)
        assert 'filas_bajas:2026-12-09' in a, a
        os.remove(t + '/onchain_fills_v3_2026-12-09.csv.gz'); a, _ = V.evalua('2026-12-10', {}, get=None)
        assert 'falta_v3:2026-12-09' in a
    with tempfile.TemporaryDirectory() as t:
        montar(t, taker_desc='0xnuevoexchange'); a, est = V.evalua('2026-12-10', {}, get=None)
        assert any(k.startswith('taker_desconocido:0xnuevoexchange') for k in a), a
    with tempfile.TemporaryDirectory() as t:
        montar(t); _, est = V.evalua('2026-12-10', {}, get=fake_get('v1'))           # primera lectura: siembra, sin aviso por cambio
        a, _ = V.evalua('2026-12-10', est, get=fake_get('v2')); assert any(k.startswith('version_gamma:btc:5m:v2') for k in a), a
        a, _ = V.evalua('2026-12-10', est, get=fake_get('v3')); assert any('v3' in k for k in a)
        a, _ = V.evalua('2026-12-10', est, get=fake_get('v1', neg=True)); assert 'negrisk_gamma:btc:5m' in a
    with tempfile.TemporaryDirectory() as t:
        montar(t); open(t + '/onchain_fills_v3_2026-12-09.csv.gz', 'wb').write(b'\x1f\x8b\x08\x00trunc')
        a, _ = V.evalua('2026-12-10', {}, get=None); assert 'gz_corrupto:2026-12-09:v3' in a, a
    CV.V2_DIRS, CV.V3_DIRS = old

def test_gz_danado_zlib_error():
    old = (CV.V2_DIRS, CV.V3_DIRS)
    with tempfile.TemporaryDirectory() as t:
        montar(t); p = t + '/onchain_fills_v3_2026-12-09.csv.gz'; w(p, 5000)
        b = bytearray(open(p, 'rb').read()); mid = len(b) // 2
        for i in range(mid, mid + 40): b[i] ^= 0xFF                                  # dano en el cuerpo: zlib.error (no EOFError)
        open(p, 'wb').write(bytes(b))
        assert V.cuenta(p) is None
        a, _ = V.evalua('2026-12-10', {}, get=None); assert 'gz_corrupto:2026-12-09:v3' in a, a
    CV.V2_DIRS, CV.V3_DIRS = old

def test_version_solo_se_guarda_tras_envio_ok(monkeypatch=None):
    import json, types
    old = (CV.V2_DIRS, CV.V3_DIRS, V.EST)
    with tempfile.TemporaryDirectory() as t:
        montar(t); V.EST = t + '/estado.json'
        fake_req = types.ModuleType('requests'); fake_req.get = fake_get('v1'); sys.modules['requests'] = fake_req
        sent = []; fake_sd = types.ModuleType('shadow_digest'); sys.modules['shadow_digest'] = fake_sd
        sys.argv = ['v', '--hoy', '2026-12-10']
        def ok(m): sent.append(m)
        def fallo(m): raise RuntimeError('telegram caido')
        fake_sd.enviar_telegram = ok; V.main()                                       # siembra v1
        assert json.load(open(V.EST))['versiones']['btc:5m']['version'] == 'v1' and not sent
        fake_req.get = fake_get('v2'); fake_sd.enviar_telegram = fallo; V.main()     # cambio v1->v2, envio FALLA
        e = json.load(open(V.EST)); assert e['versiones']['btc:5m']['version'] == 'v1' and not e['enviados'], e
        fake_sd.enviar_telegram = ok; V.main()                                       # reintento OK -> se confirma
        e = json.load(open(V.EST)); assert e['versiones']['btc:5m']['version'] == 'v2' and sent, e
        n = len(sent); V.main(); assert len(sent) == n                               # sin spam
    CV.V2_DIRS, CV.V3_DIRS, V.EST = old
    sys.modules.pop('requests', None); sys.modules.pop('shadow_digest', None)


def test_dia_cacheado_incompleto_se_relee():
    old = (CV.V2_DIRS, CV.V3_DIRS)
    with tempfile.TemporaryDirectory() as t:
        montar(t); os.rename(t + '/onchain_fills_v3_2026-12-07.csv.gz', t + '/v3_aparte')
        a, est = V.evalua('2026-12-10', {}, get=None)
        assert est['dias']['2026-12-07']['v3'] is None
        os.rename(t + '/v3_aparte', t + '/onchain_fills_v3_2026-12-07.csv.gz')            # el fichero llega despues
        a, est = V.evalua('2026-12-10', est, get=None)
        assert est['dias']['2026-12-07']['v3'] == 1200 + 0 or est['dias']['2026-12-07']['v3'] > 0, est['dias']['2026-12-07']
    CV.V2_DIRS, CV.V3_DIRS = old


def test_falta_v1_cualquier_dia_tras_3dic_y_completo_no_da_v1_none():
    old = (CV.V2_DIRS, CV.V3_DIRS, CN.KEEP_V1)
    with tempfile.TemporaryDirectory() as t:
        montar(t); os.remove(t + '/onchain_fills_2026-12-09.csv.gz')      # dia posterior al 3-Dic sin V1: ALERTA (la version no se fija por fecha)
        a, _ = V.evalua('2026-12-10', {}, get=None)
        assert 'falta_v1:2026-12-09' in a, a
    assert not V.completo('2026-12-09', dict(v1=None, v3=100)) and V.completo('2026-12-09', dict(v1=10, v3=100))
    CV.V2_DIRS, CV.V3_DIRS, CN.KEEP_V1 = old
