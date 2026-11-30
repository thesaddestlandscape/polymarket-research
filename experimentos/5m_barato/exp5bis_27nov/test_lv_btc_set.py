import json, os, sys, copy
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import pytest, lv_btc_set as B, lv_a_siml as LVA
BASE = json.load(open(LVA.BASE_PATH))


def con_btc(n=120, prov=False):
    x = copy.deepcopy(BASE)
    for t, rx in (('L_alta_central', 68.0), ('L_cancel_central', 61.0)): x[t]['BTC'] = dict(rx_ms=rx, ex_ms=rx - 22, n=n, provisional=prov, usable_central=not prov, calidad='ok')
    x['por_moneda']['BTC']['ack_http_km'] = dict(post=dict(p50=70.0), delete=dict(p50=60.0)); return x


def test_base_sin_btc_bloquea(tmp_path):
    f = tmp_path / 'lv.json'; f.write_text(json.dumps(BASE))
    class A: fuente = str(f); out_dir = str(tmp_path / 'o'); dry = False
    os.makedirs(A.out_dir); assert B.main(A) == 3
    assert any(p.startswith('FIRMA_LAT_BTC_BLOQUEADA') for p in os.listdir(A.out_dir)) and not any(p.startswith('latencias_btc_') for p in os.listdir(A.out_dir))


def test_btc_medido_fija_set_inmutable_y_tabla(tmp_path):
    f = tmp_path / 'lv.json'; f.write_text(json.dumps(con_btc()))
    class A: fuente = str(f); out_dir = str(tmp_path / 'o'); dry = False
    os.makedirs(A.out_dir); assert B.main(A) == 0
    firma = json.load(open(os.path.join(A.out_dir, 'FIRMA_LAT_BTC.json'))); assert firma['estado'] == 'COMPLETE' and os.path.exists(firma['set_btc']) and not os.access(firma['set_btc'], os.W_OK) or os.geteuid() == 0
    tb = firma['tabla_simL_btc']; assert tb['l1'] == 68 and tb['CB'] == 60 and tb['LC'] == LVA.ms_reloj(LVA._vals(json.loads(f.read_text()), ('BTC',))['d_det']) + 61


def test_pocas_anclas_o_provisional_bloquea():
    assert B.evalua(con_btc(n=50))[0] and B.evalua(con_btc(prov=True))[0] and not B.evalua(con_btc())[0]
