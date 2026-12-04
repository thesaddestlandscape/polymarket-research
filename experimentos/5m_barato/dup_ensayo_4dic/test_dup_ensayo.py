"""Tests del ensayo DUP (4-Dic). NINGUN test toca red, claves ni .env: transportes con `http` stub, backend falso, relojes/sleeps inyectados.
Ejecutar:  ulimit -v 3000000; nice -n 19 python3 -m pytest -q test_dup_ensayo.py"""
import collections, hashlib, importlib.util, json, os, sys, threading, time, types

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dup_core as D
import dup_analiza as A
import dup_ensayo_real as E
import dup_medicion_previa as P
C = D.C

TEXTO_REAL_CLOB = "order can't be found - already canceled or matched"          # texto REAL del CLOB (cancel_evid de ensayo_real_B2 / p1b_real_B; 'matched' y 'already canceled' a la vez)
IP_A, IP_B, IP_6 = '104.18.34.205', '172.64.153.51', '2606:4700:4408::ac40:9933'
OK_FIRMA = lambda: (True, 'ok')
ENTORNO_OK = lambda: []
CHRONY_OK = dict(system_time_s=1e-5, last_offset_s=1e-5, stratum=2, ref_id='C0A80001', leap='Normal', root_dispersion_s=0.001, root_delay_s=0.01)


# ------------------------------------------------------------------ stubs
class NS:
    def __init__(self, ip, port):
        self.ip, self.port = ip, port
    def get_extra_info(self, k):
        return (self.ip, 443) if k == 'server_addr' else ('37.27.249.72', self.port)


class Resp:
    def __init__(self, status, cuerpo, ip, port, headers=None):
        self.status_code, self._c, self.headers, self.http_version = status, cuerpo, headers or {}, 'HTTP/2'
        self.text = json.dumps(cuerpo) if not isinstance(cuerpo, str) else cuerpo
        self.extensions = {'network_stream': NS(ip, port)}
    def json(self):
        if isinstance(self._c, str):
            raise ValueError('no json')
        return self._c


class Exchange:
    """Exchange falso: ordenes vivas por oid; un DELETE a un oid vivo lo cancela (limpia), a otro => not found (invalidada)."""
    def __init__(self):
        self.vivas = set(); self.lock = threading.Lock(); self.cancelaciones = {}; self.posts = 0; self.reqs = []

    def delete(self, oid):
        with self.lock:
            if oid in self.vivas:
                self.vivas.discard(oid); self.cancelaciones[oid] = time.time_ns()
                return 200, {'canceled': [oid], 'not_canceled': {}}
            return 200, {'canceled': [], 'not_canceled': {oid: TEXTO_REAL_CLOB}}


class HttpStub:
    def __init__(self, ip, ex, familia='v4', modo=None, port=40000, lat_s=0.0, headers=None):
        self.ip, self.ex, self.modo, self.port, self.lat, self.headers, self.n = ip, ex, modo, port, lat_s, headers or {}, 0
        self.peer = ip
    def request(self, method, url, headers, content, extensions):
        self.n += 1; self.ex.reqs.append((method, url, dict(headers), content, dict(extensions)))
        if self.lat:
            time.sleep(self.lat)
        if self.modo == 'timeout':
            raise TimeoutError('stub timeout')
        if url.endswith('/time'):
            return Resp(200, 1796372703, self.peer, self.port)
        oid = json.loads(content)['orderID']
        if callable(self.modo):
            r = self.modo(oid)
            if r is not None:
                return Resp(r[0], r[1], self.peer, self.port, self.headers)
        st, body = self.ex.delete(oid)
        return Resp(st, body, self.peer, self.port, self.headers)


def transportes(ex, **kw):
    return (D.Transporte('A', 'v4', IP_A, http=HttpStub(IP_A, ex, port=40001, **kw.get('a', {}))), D.Transporte('B', 'v4', IP_B, http=HttpStub(IP_B, ex, port=40002, **kw.get('b', {}))),
            D.Transporte('V6', 'v6', IP_6, http=HttpStub(IP_6, ex, familia='v6', port=40003, **kw.get('v6', {}))))


class BackendFalso:
    real = False

    def __init__(self, ex, cfg, **kw):
        self.ex, self.cfg, self.kw, self.n = ex, cfg, kw, 0
        self.cancel_tries = {}; self.llamadas = collections.Counter(); self.matched = {}; self.saldo_v = kw.get('saldo', 19.59); self.abiertas_ini = kw.get('abiertas_ini', [])
        self.estado_term = kw.get('estado_term', True); self.cancel_ind_ok = kw.get('cancel_ind_ok', True)

    def mercado(self, coin, lado):
        if self.kw.get('sin_mercado'):
            return None
        return dict(slug=f'{coin.lower()}-updown-5m-1', tok=f'tok-{coin}-{lado}', neg_risk=False, fin=time.time() + 250, lado=lado, mejor_bid=0.45, mejor_ask=0.5, libro_ms=5.0)
    def preparar(self, tok): return self.kw.get('preparar_ok', True)
    def colocar(self, tok, precio, size, clave, neg_risk, expira_s):
        self.llamadas['colocar'] += 1
        f = self.kw.get('colocar_exc')
        if f:
            e = f(tok)
            if e:
                raise e
        oid = '0x' + hashlib.sha256(f'{clave}{self.n}'.encode()).hexdigest(); self.n += 1
        return oid, dict(oid=oid)
    def enviar(self, h):
        self.llamadas['enviar'] += 1
        g = self.kw.get('enviar')
        if g:
            r = g(h)
            if r is not None:
                return r
        with self.ex.lock:
            self.ex.vivas.add(h['oid']); self.ex.posts += 1
        return dict(success=True, status='live', orderID=h['oid'], errorMsg='')
    def estado(self, oid):
        self.llamadas['estado'] += 1
        if oid in self.matched:
            return self.matched[oid], 'MATCHED'
        if not self.estado_term:
            return 0.0, 'LIVE'
        return (0.0, 'LIVE') if oid in self.ex.vivas else (0.0, 'CANCELED')
    def abiertas_todas(self):
        self.llamadas['abiertas'] += 1
        return list(self.abiertas_ini) + sorted(self.ex.vivas)
    def saldo(self): return self.saldo_v
    def chrony(self): return self.kw.get('chrony', CHRONY_OK)
    def firmar_delete(self, ruta, cuerpo, ser): return {'POLY_SIGNATURE': 'x'}
    def cancel_try(self, oid, t_pre_ms, t_resp_ms, resp, exc): self.cancel_tries.setdefault(oid, t_pre_ms)
    def cancelar_individual(self, oid):
        self.llamadas['cancelar_individual'] += 1
        if self.kw.get('cancel_ind_err'):
            return None, self.kw['cancel_ind_err']
        if not self.cancel_ind_ok:
            return None, 'boom'
        st, body = self.ex.delete(oid)
        return body, None
    def cancel_all(self, *a): raise AssertionError('cancel-all PROHIBIDO')
    def anclas_leer(self):
        ev = []
        for oid, t in self.cancel_tries.items():
            ex_ms = t + 30 + (int(oid[-2:], 16) % 7)
            ev.append(dict(k='user_order', mine=True, oid=oid, tipo='CANCELLATION', ts_ex_ms=ex_ms, t_recv_ms=ex_ms + 20))
        return ev, []
    def cerrar(self): pass


def cfg_pequena(**kw):
    base = dict(sesiones=1, n_par_total=2, n_doble_total=1, n_ctrl_total=2, slot_s=0.0)
    base.update(kw)
    return D.CfgDup(**base)


def armar(tmp_path, cfg=None, nombre='ses1', backend_kw=None, entorno=ENTORNO_OK, eficiencia=None, previos=None, tkw=None, firma=OK_FIRMA, ex=None, relanzar=False, global_=False):
    cfg = cfg or cfg_pequena(); ex = ex or Exchange(); be = BackendFalso(ex, cfg, **(backend_kw or {}))
    tA, tB, tV6 = transportes(ex, **(tkw or {}))
    cr = D.Corrida(str(tmp_path / nombre), 'job', dict(x=1), dict(y=2), 'sha', stdout=False)
    en = E.Ensayo(cfg, be, tA, tB, tV6, cr, 1, dormir=lambda s: None, entorno_fn=entorno, eficiencia_fn=eficiencia or (lambda: {c: False for c in cfg.coins}), base_out=str(tmp_path),
                  previos=None if global_ else (previos or dict(fills=0, gasto=0.0)), firma_fn=firma)
    return en, be, ex, cr


# ------------------------------------------------------------------ nucleo: configuracion y plan
def test_cfg_invariantes():
    c = D.CfgDup()
    assert c.coste_orden == 0.05 and (c.tope_rellenos_total + 1) * c.coste_orden <= c.peor_caso_total + 1e-9
    with pytest.raises(Exception):
        D.CfgDup(precio=0.5)
    with pytest.raises(Exception):
        D.CfgDup(hold_max_s=3.0)
    with pytest.raises(Exception):
        D.CfgDup(tope_rellenos_total=4)
    with pytest.raises(Exception):
        D.CfgDup(coins=('BTC',))


def test_plan_465_ordenes_cuotas_y_determinismo():
    c = D.CfgDup(); tot = 0; por = collections.Counter()
    for s in (1, 2, 3):
        p = D.plan_sesion(c, s); assert p == D.plan_sesion(c, s)
        tot += sum(x.n_ordenes for x in p)
        for x in p:
            por[(x.coin, x.arm)] += 1
        assert len({x.id for x in p}) == len(p)
    assert tot == 465
    for coin in c.coins:
        assert por[(coin, 'PAR')] == 60 and por[(coin, 'DOBLE')] == 20 and por[(coin, 'CTRL')] == 15
    p = D.plan_sesion(c, 1)
    assert {x.ctrl_leg for x in p if x.arm == 'CTRL'} == {'A', 'B', 'V6'} and all(2.4 <= x.hold_s <= 2.5 for x in p)
    assert {x.ab for x in p if x.arm == 'PAR'} == {0, 1}


def test_plan_ids_estables_al_excluir_moneda():
    c = D.CfgDup(); full = {x.id: x for x in D.plan_sesion(c, 2)}; red = D.plan_sesion(c, 2, excluir=('SOL',))
    assert all(x.coin != 'SOL' for x in red) and all(full[x.id] == x for x in red)


def test_asignacion_ab_distinta_entre_semillas():
    a = [x.ab for x in D.plan_sesion(D.CfgDup(seed=1), 1) if x.arm == 'PAR']; b = [x.ab for x in D.plan_sesion(D.CfgDup(seed=2), 1) if x.arm == 'PAR']
    assert a != b


# ------------------------------------------------------------------ IPs
def test_ips_cloudflare_y_eleccion():
    assert D.ip_cloudflare(IP_A, 'v4') and D.ip_cloudflare(IP_B, 'v4') and D.ip_cloudflare(IP_6, 'v6')
    assert not D.ip_cloudflare('8.8.8.8', 'v4') and not D.ip_cloudflare(IP_6, 'v4') and not D.ip_cloudflare(IP_A, 'v6') and not D.ip_cloudflare('basura', 'v4')
    assert D.elegir_ips([IP_A, IP_B], [IP_6]) == (IP_A, IP_B, IP_6)
    with pytest.raises(Exception):
        D.elegir_ips([IP_A], [IP_6])                       # una sola IP v4: NO se degrada a la misma
    with pytest.raises(Exception):
        D.elegir_ips([IP_A, IP_B], [IP_6], ip_a=IP_A, ip_b=IP_A)
    with pytest.raises(Exception):
        D.elegir_ips([IP_A, '8.8.8.8'], [IP_6])
    with pytest.raises(Exception):
        D.elegir_ips([IP_A, IP_B], [])


def test_resolver_ips_distintas_y_fallo_dns():
    n = iter(range(100))
    gai = lambda h, p, af, t: [(af, t, 0, '', (IP_A if next(n) % 2 else IP_B, 443))]
    assert D.resolver_ips('x', 'v4', getaddrinfo=gai, dormir=lambda s: None) == sorted([IP_A, IP_B])
    def malo(*a): raise OSError('dns')
    assert D.resolver_ips('x', 'v4', getaddrinfo=malo, dormir=lambda s: None) == []


# ------------------------------------------------------------------ transporte
def test_transporte_solo_v4_en_piernas_ab_y_cloudflare():
    ex = Exchange()
    with pytest.raises(Exception):
        D.Transporte('A', 'v4', IP_6, http=HttpStub(IP_6, ex))          # IP v6 en pierna v4
    with pytest.raises(Exception):
        D.Transporte('A', 'v4', '8.8.8.8', http=HttpStub('8.8.8.8', ex))
    with pytest.raises(Exception):
        D.Transporte('V6', 'v6', IP_A, http=HttpStub(IP_A, ex))


@pytest.mark.parametrize('metodo,ruta', [('DELETE', '/orders'), ('DELETE', '/cancel-all'), ('DELETE', '/cancel-market-orders'), ('POST', '/order'), ('POST', '/orders'), ('GET', '/orders'), ('DELETE', '/order/abc')])
def test_transporte_lista_blanca_prohibe_cancel_all_y_post(metodo, ruta):
    ex = Exchange(); t = transportes(ex)[0]
    with pytest.raises(D.Invariante):
        t.preparar(metodo, ruta, {'orderID': '0x1'}, lambda *a: {})
    assert ex.reqs == []


def test_transporte_delete_url_ip_sni_host_y_ratelimit():
    ex = Exchange(); rl = {'Poly-RateLimit-Remaining': '119', 'Poly-RateLimit-Tier': 'standard', 'X-Otro': 'z'}
    t = D.Transporte('A', 'v4', IP_A, http=HttpStub(IP_A, ex, headers=rl)); ex.vivas.add('0xaa')
    r = t.enviar(t.preparar('DELETE', '/order', {'orderID': '0xaa'}, lambda ruta, cuerpo, ser: {'POLY_SIGNATURE': 's'}))
    m, url, h, content, ext = ex.reqs[-1]
    assert m == 'DELETE' and url == f'https://{IP_A}/order' and h['Host'] == D.HOST and ext == {'sni_hostname': D.HOST} and content == b'{"orderID":"0xaa"}'
    assert r['clase'] == 'limpia' and r['peer'] == f'{IP_A}:443' and r['local'].startswith('37.27.249.72:') and r['http_version'] == 'HTTP/2'
    assert r['rl'] == {'poly-ratelimit-remaining': '119', 'poly-ratelimit-tier': 'standard'} and r['rtt_ms'] >= 0 and r['t_resp_ns'] >= r['t_send_ns']
    t6 = D.Transporte('V6', 'v6', IP_6, http=HttpStub(IP_6, ex)); assert t6.base == f'https://[{IP_6}]'


def test_transporte_peer_inesperado_envenena_la_pierna():
    ex = Exchange(); h = HttpStub(IP_A, ex); h.peer = '2606:4700:4408::1'
    t = D.Transporte('A', 'v4', IP_A, http=h); r = t.enviar(t.preparar('DELETE', '/order', {'orderID': '0x1'}, lambda *a: {}))
    assert r['invariante'] and t.envenenada
    with pytest.raises(Exception):
        t.preparar('DELETE', '/order', {'orderID': '0x1'}, lambda *a: {})


def test_transporte_timeout_429_auth_y_clases():
    ex = Exchange(); mk = lambda modo: D.Transporte('A', 'v4', IP_A, http=HttpStub(IP_A, ex, modo=modo))
    prep = lambda t: t.preparar('DELETE', '/order', {'orderID': '0xaa'}, lambda *a: {})
    t = mk('timeout'); r = t.enviar(prep(t)); assert r['clase'] == 'sin_respuesta' and r['exc_tipo'] == 'TimeoutError'
    t = mk(lambda oid: (429, {'error': 'rate'})); assert t.enviar(prep(t))['clase'] == 'http429'
    t = mk(lambda oid: (401, {'error': 'unauthorized'})); assert t.enviar(prep(t))['clase'] == 'auth'
    t = mk(lambda oid: (400, {'error': 'order not found'})); assert t.enviar(prep(t))['clase'] == 'invalidada'
    t = mk(lambda oid: (400, {'error': 'raro'})); assert t.enviar(prep(t))['clase'] == 'otra'
    t = mk(lambda oid: (200, {'canceled': [], 'not_canceled': {'0xaa': 'order is matched'}})); assert t.enviar(prep(t))['clase'] == 'casada_o_terminal'


def test_clasifica_resp_paridad_con_prio_cancel_bk():
    ruta = '/root/polymarket-research-dev-bk-f4-t2/prio_cancel_bk.py'
    if not os.path.exists(ruta):
        pytest.skip('prio_cancel_bk.py no esta en disco')
    spec = importlib.util.spec_from_file_location('pcbk_ref', ruta); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    casos = [None, 'x', {}, {'canceled': ['0xAA'], 'not_canceled': {}}, {'canceled': [], 'not_canceled': {'0xaa': 'order not found'}}, {'canceled': [], 'not_canceled': {'0xaa': 'order is matched'}},
             {'canceled': [], 'not_canceled': {'0xzz': 'already canceled'}}, {'canceled': [], 'not_canceled': {'0xaa': 'otra cosa', '0xbb': 'x'}}, {'canceled': ['0xaa'], 'not_canceled': {'0xbb': 'x'}}]
    for c in casos:
        assert D.clasifica_resp('0xaa', c) == m.clasifica_resp('0xaa', c)


def test_cabeceras_y_firma_error():
    assert D.cabeceras_ratelimit({'Retry-After': '1', 'Poly-RateLimit-Warning': 'x', 'Content-Type': 'a'}) == {'retry-after': '1', 'poly-ratelimit-warning': 'x'} and D.cabeceras_ratelimit(None) == {}
    assert D.firma_error_v1_v2('PolyApiException[status_code=400, error_message={"error":"invalid POLY_1271 signature"}]') and not D.firma_error_v1_v2('not enough balance')


def test_lanzar_par_simultaneo_barrera_y_fallos():
    ts = []
    f = lambda: (ts.append(time.time_ns()), dict(t_send_ns=time.time_ns(), clase='limpia'))[1]
    ra, rb = D.lanzar_par(f, f)
    assert D.skew_ms(ra, rb) < 20 and ra['clase'] == rb['clase'] == 'limpia'
    def boom(): raise RuntimeError('x')
    ra, rb = D.lanzar_par(f, boom); assert rb['clase'] == 'sin_respuesta' and rb['exc_tipo'] == 'RuntimeError'
    ra, rb = D.lanzar_par(f, lambda: time.sleep(0.5) or dict(clase='limpia'), join_s=0.05); assert rb.get('hilo_colgado') and rb['clase'] == 'sin_respuesta'
    assert D.skew_ms(dict(), dict(t_send_ns=1)) is None


def test_limitador_respeta_tasa():
    t = [0.0]; dormido = []
    def mono(): return t[0]
    def dormir(s): dormido.append(s); t[0] += s
    L = D.Limitador(5.0, mono=mono, dormir=dormir); L.esperar(6)
    assert abs(t[0] - 1.0) < 1e-9 and L.n == 6


# ------------------------------------------------------------------ firma, entorno, estadistica
def test_verificar_firma(tmp_path, monkeypatch):
    ficha = tmp_path / 'ficha.md'; ficha.write_text('ficha'); firma = tmp_path / 'firma.md'
    monkeypatch.setattr(D, 'FICHA_SHA256', D.sha256_fichero(str(ficha)))
    firma.write_text(f'FIRMADA {D.FICHA_SHA256}'); (tmp_path / 'firma.md.sha256').write_text(D.sha256_fichero(str(firma)) + '  firma.md\n')
    assert D.verificar_firma(str(firma), str(ficha)) == (True, 'ok')
    ficha.write_text('ficha cambiada'); assert not D.verificar_firma(str(firma), str(ficha))[0]
    ficha.write_text('ficha'); firma.write_text('otra'); assert not D.verificar_firma(str(firma), str(ficha))[0]
    assert not D.verificar_firma(str(tmp_path / 'no'), str(ficha))[0]


def test_estado_entorno():
    c = D.CfgDup(); du = lambda gb: types.SimpleNamespace(free=int(gb * 1e9))
    assert D.estado_entorno(c, carga=(2.0, 8), hc=du(20), raiz=du(5)) == []
    assert len(D.estado_entorno(c, carga=(30.0, 8), hc=du(5), raiz=du(0.1))) == 3


def test_estadistica():
    assert D.spearman([1, 2, 3, 4], [1, 2, 3, 4]) == pytest.approx(1.0) and D.spearman([1, 2, 3, 4], [4, 3, 2, 1]) == pytest.approx(-1.0) and D.spearman([1, 1, 1], [1, 2, 3]) is None and D.spearman([1, 2], [1, 2]) is None
    assert D.percentil([1, 2, 3, 4, 5], 50) == 3 and D.percentil([], 50) is None
    w = D.wilson(0, 40); assert abs(w['lo']) < 1e-9 and 0 < w['hi'] < 0.1 and D.wilson(0, 0) is None
    d, p = D.ks_2samp(list(range(100)), list(range(100))); assert d == 0 and p == 1.0
    d, p = D.ks_2samp(list(range(100)), [x + 1000 for x in range(100)]); assert d == 1.0 and p < 1e-6
    assert D.ic90_por_grupos({1: [1.0]})['ic90'] is None
    g = D.ic90_por_grupos({1: [5.0, 5.0], 2: [6.0], 3: [7.0]}); assert g['n_grupos'] == 3 and g['ic90'][0] >= 5.0 <= g['ic90'][1]


# ------------------------------------------------------------------ Corrida: manifiesto y reinicio
def test_corrida_manifiesto_y_reinicio(tmp_path):
    d = str(tmp_path / 'r'); cr = D.Corrida(d, 'j', dict(a=1), dict(h=2), 'sha', stdout=False)
    m = json.load(open(d + '/run_manifest.json')); assert m['status'] == 'RUNNING' and m['codigo_sha'] == 'sha' and m['entradas'] == dict(h=2) and m['fin_utc'] is None
    cr.led.add('x', 'a'); cr.cerrar()
    m['pid'] = 2 ** 22 + 12345; json.dump(m, open(d + '/run_manifest.json', 'w'))          # pid inexistente = murio sin informe
    cr2 = D.Corrida(d, 'j', dict(a=1), dict(h=2), 'sha', stdout=False)
    assert len(cr2.reinicios) == 1 and 'PARTIAL' in cr2.reinicios[0]['estado_previo'] and len(cr2.led.filas) == 1
    cr2.manifiesto('COMPLETE'); m = json.load(open(d + '/run_manifest.json')); assert m['status'] == 'COMPLETE' and m['fin_utc'] and len(m['reinicios']) == 1
    cr2.cerrar()


def test_corrida_instancia_viva_bloquea(tmp_path):
    d = str(tmp_path / 'r'); D.Corrida(d, 'j', {}, {}, 's', stdout=False).cerrar()
    m = json.load(open(d + '/run_manifest.json')); m['pid'] = os.getppid(); json.dump(m, open(d + '/run_manifest.json', 'w'))
    with pytest.raises(Exception):
        D.Corrida(d, 'j', {}, {}, 's', stdout=False)


def test_ledger_corrupto_se_repara_y_cuenta(tmp_path):
    d = str(tmp_path / 'r'); cr = D.Corrida(d, 'j', {}, {}, 's', stdout=False); cr.led.add('a', 'x'); cr.led.add('a', 'y'); cr.cerrar()
    with open(d + '/ledger.jsonl', 'a') as f:
        f.write('{"eid": "a|z|0", "k": "a", "clave": "z"\n')            # cola truncada por SIGKILL
        f.write('{"eid": "a|x|0", "k": "a", "clave": "x"}\n')           # duplicado
    cr2 = D.Corrida(d, 'j', {}, {}, 's', stdout=False)
    assert len(cr2.led.filas) == 2 and cr2.led.corruptas == 1 and cr2.led.duplicadas == 1 and cr2.led.add('a', 'x') is None


# ------------------------------------------------------------------ analisis
def fila(k, clave, **kw): return dict(k=k, clave=clave, eid=f'{k}|{clave}|{kw.get("n", 0)}', **kw)


def sintetico(n, f_a, f_b, coin='ETH', sesion=1, skew=0.5, ex_neg=False):
    filas, ev = [], []
    for i in range(n):
        sid = f's{sesion}-{i:03d}'; t0 = 1_700_000_000_000 + i * 10_000; ua, ub = f_a(i), f_b(i)
        for k, (leg, up) in enumerate((('A', ua), ('B', ub))):
            clave = f'{sid}:{k}'; oid = f'0x{sesion}{i:04d}{k}'
            filas += [fila('intencion', clave, slot=sid, orden=k, coin=coin, arm='PAR', oid_local=oid),
                      fila('delete', clave, leg=leg, modo='par', clase='limpia', t_send_ns=(t0 + (skew if k else 0)) * 1_000_000, rtt_ms=up + 20, skew_ms=skew, oid=oid)]
            ev.append(dict(k='user_order', mine=True, oid=oid, tipo='CANCELLATION', ts_ex_ms=t0 + up if not (ex_neg and i == 0) else t0 - 5, t_recv_ms=t0 + up + 20))
        filas.append(fila('slot_cerrado', sid, ok=True))
    return filas, ev


def test_analiza_independiente_vs_correlacionado():
    import random
    r = random.Random(1)
    base = [30 + r.random() * 10 for _ in range(80)]
    f, e = sintetico(80, lambda i: base[i], lambda i: base[i] + 0.01 * i % 1)            # casi identicos
    s = A.resumen_run(A.construir(f, e))['por_moneda']['ETH']['par_ex']
    assert s['n'] == 80 and s['spearman'] > 0.95 and s['G_simetrica']['media'] < 0.5
    ind = [30 + r.random() * 10 for _ in range(80)]; ind2 = [30 + r.random() * 10 for _ in range(80)]
    f, e = sintetico(80, lambda i: ind[i], lambda i: ind2[i])
    s = A.resumen_run(A.construir(f, e))['por_moneda']['ETH']['par_ex']
    assert abs(s['spearman']) < 0.4 and s['G_simetrica']['media'] > 1.0 and s['reduccion_p90_min_vs_a'] > 0 and s['up_a']['n'] == 80 and s['cola_100ms']['min']['k'] == 0


def test_analiza_descartes_no_silenciosos():
    f, e = sintetico(5, lambda i: 30, lambda i: 40, ex_neg=True)
    f.append(fila('intencion', 'sX:0', slot='s1-099', orden=0, coin='ETH', arm='PAR', oid_local='0xzz')); f.append(fila('slot_cerrado', 's1-099', ok=False, motivo='reinicio_quemado'))
    p = A.construir(f, e); assert len(p['par']) == 5 and p['descartes'] == {'reinicio_quemado': 1}
    s = A.resumen_run(p)['por_moneda']['ETH']
    assert s['par_ex']['n'] == 4 and s['par_rx']['n'] == 5                      # la ancla ex negativa se excluye de ex, no se corrige
    f2, e2 = sintetico(3, lambda i: 30, lambda i: 40, skew=9.0); assert A.construir(f2, e2)['descartes'] == {'par_skew': 3}


def test_analiza_doble_y_ctrl():
    f, e = sintetico(40, lambda i: 30 + i % 5, lambda i: 40 + i % 7)
    for i in range(20):
        sid = f's1-d{i:02d}'; oid = f'0xd{i:04d}'; t0 = 1_800_000_000_000 + i * 10_000
        f += [fila('intencion', sid + ':0', slot=sid, orden=0, coin='ETH', arm='DOBLE', oid_local=oid),
              fila('delete', sid + ':0', n=0, leg='A', modo='doble', clase='limpia', t_send_ns=t0 * 1_000_000, rtt_ms=50, oid=oid), fila('delete', sid + ':0', n=1, leg='B', modo='doble_b', clase='invalidada', t_send_ns=(t0 + 1) * 1_000_000, rtt_ms=51, oid=oid),
              fila('slot_cerrado', sid, ok=True)]
        e.append(dict(k='user_order', mine=True, oid=oid, tipo='CANCELLATION', ts_ex_ms=t0 + 31, t_recv_ms=t0 + 51))
    for i in range(10):
        sid = f's1-c{i:02d}'; oid = f'0xc{i:04d}'; t0 = 1_900_000_000_000 + i * 10_000; leg = 'V6' if i % 2 else 'A'
        f += [fila('intencion', sid + ':0', slot=sid, orden=0, coin='ETH', arm='CTRL', oid_local=oid), fila('delete', sid + ':0', leg=leg, modo='ctrl_' + leg.lower(), clase='limpia', t_send_ns=t0 * 1_000_000, rtt_ms=60 if leg == 'V6' else 50, oid=oid),
              fila('slot_cerrado', sid, ok=True)]
        e.append(dict(k='user_order', mine=True, oid=oid, tipo='CANCELLATION', ts_ex_ms=t0 + (60 if leg == 'V6' else 31), t_recv_ms=t0 + 80))
    r = A.resumen_run(A.construir(f, e))['por_moneda']['ETH']
    assert r['doble_ex']['n'] == 20 and r['doble_ex']['ganadora'] == {'A': 20} and r['doble_ex']['clases'] == {'invalidada|limpia': 20}
    assert r['ctrl_ex']['n_v4'] == 5 and r['ctrl_ex']['n_v6'] == 5 and r['ctrl_ex']['delta_p50_v4_menos_v6'] == pytest.approx(-29, abs=1) and r['ctrl_ex']['exploratorio']


def test_acumulado_global_y_corte_eficiencia(tmp_path):
    c = D.CfgDup()
    for nombre, nfill in (('ses1_a', 1), ('ses2_b', 1)):
        cr = D.Corrida(str(tmp_path / nombre), 'j', {}, {}, 's', stdout=False)
        for k in range(nfill):
            cr.led.add('fill', f'x{k}', coste=0.05, matched=5.0)
        cr.cerrar()
    assert A.acumulado_global(str(tmp_path)) == dict(fills=2, gasto=0.1) and A.acumulado_global(str(tmp_path), excluir_dir=str(tmp_path / 'ses1_a'))['fills'] == 1
    assert A.corte_eficiencia(str(tmp_path), c) == {k: False for k in c.coins}
    # 45 pares ETH casi identicos en una sesion previa => A8 para ETH solamente
    d = tmp_path / 'ses3_z'; os.makedirs(d / 'cancel_evid'); f, e = sintetico(45, lambda i: 30 + i % 9, lambda i: 30 + i % 9, coin='ETH')
    with open(d / 'ledger.jsonl', 'w') as fh:
        for r in f:
            fh.write(json.dumps(r) + '\n')
    with open(d / 'cancel_evid' / 'cancel_evid_2026-12-05.jsonl', 'w') as fh:
        for r in e:
            fh.write(json.dumps(r) + '\n')
    assert A.corte_eficiencia(str(tmp_path), c) == {'ETH': True, 'SOL': False, 'XRP': False}


# ------------------------------------------------------------------ ensayo (b): camino feliz
def test_ensayo_camino_feliz_completo(tmp_path):
    en, be, ex, cr = armar(tmp_path)
    inf = en.ejecutar(dict(a=IP_A, b=IP_B, v6=IP_6))
    assert inf['status'] == 'COMPLETE', inf['motivo']
    cob = inf['cobertura']; assert not any(cob['missing_por_celda'].values()) and cob['vivas_al_final'] == 0 and cob['fills'] == 0 and cob['duplicados_ledger'] == 0 and cob['http429'] == 0
    assert ex.vivas == set() and be.llamadas['colocar'] == 3 * (2 * 2 + 1 + 2) and ex.posts == be.llamadas['colocar']
    assert inf['barrido_final']['vivas_nuestras'] == [] and inf['rellenos_total'] == 0 and inf['gasto_global'] == 0
    assert inf['analisis']['por_moneda']['ETH']['n_par'] == 2 and inf['analisis']['por_moneda']['ETH']['par_ex']['n'] == 2
    m = json.load(open(cr.dir + '/run_manifest.json')); assert m['status'] == 'COMPLETE' and os.path.exists(cr.dir + '/checkpoint.json') and os.path.exists(cr.dir + '/resumen_parcial.json') and os.path.exists(cr.dir + '/informe_final.json')
    # dos piernas = IPs distintas; ninguna a v6 salvo el brazo control; nunca cancel-all ni POST por el transporte
    urls = [u for (_m, u, _h, _c, _e) in ex.reqs if _m == 'DELETE']; assert all(u.endswith('/order') for u in urls) and not any(m_ == 'POST' for (m_, *_r) in ex.reqs)
    filas = [r for r in en.led.filas if r.get('k') == 'delete']
    assert {r['familia'] for r in filas if r['modo'] in ('par', 'doble', 'doble_b')} == {'v4'} and {r['ip'] for r in filas if r['modo'] in ('par', 'doble', 'doble_b')} == {IP_A, IP_B}
    for r in filas:
        if r['modo'] == 'par':
            assert r['skew_ms'] is not None
    for sid in {r['slot'] for r in en.led.filas if r.get('k') == 'intencion' and r['arm'] == 'PAR'}:
        legs = [r['leg'] for r in filas if r['slot'] == sid]; assert sorted(legs) == ['A', 'B']


def test_ensayo_idempotente_al_repetir_misma_corrida(tmp_path):
    en, be, ex, cr = armar(tmp_path); en.ejecutar({}); n_ledger = len(en.led.filas); cr.cerrar()
    en2, be2, ex2, cr2 = armar(tmp_path, ex=ex)
    inf2 = en2.ejecutar({})
    assert be2.llamadas['colocar'] == 0 and len(en2.led.filas) == n_ledger + 1 and sum(1 for r in en2.led.filas if r.get('k') == 'sesion_inicio') == 2          # solo la fila sesion_inicio NUMERADA del nuevo arranque; ningun slot se repite
    assert inf2['status'] == 'COMPLETE'


# ------------------------------------------------------------------ abortos
def abort_de(inf, codigo):
    assert inf['codigo_abort'] == codigo, (inf['codigo_abort'], inf['motivo'])
    assert inf['barrido_final']['vivas_nuestras'] == []


def test_A1_429_en_delete(tmp_path):
    en, be, ex, cr = armar(tmp_path, tkw=dict(a=dict(modo=lambda oid: (429, {'error': 'x'})), b=dict(modo=lambda oid: (429, {'error': 'x'}))))
    inf = en.ejecutar({}); abort_de(inf, 'A1'); assert inf['status'] == 'FAILED' and ex.vivas == set()                # barrido: la orden se cancela por ruta individual


def test_A1_429_en_post(tmp_path):
    class E429(Exception):
        status_code = 429
    def enviar(h): raise E429('too many')
    en, be, ex, cr = armar(tmp_path, backend_kw=dict(enviar=enviar)); inf = en.ejecutar({}); abort_de(inf, 'A1')


def test_A1_cabecera_warning(tmp_path):
    en, be, ex, cr = armar(tmp_path, tkw=dict(a=dict(headers={'Poly-RateLimit-Warning': 'near'}), b=dict(headers={'Poly-RateLimit-Warning': 'near'}), v6=dict(headers={'Poly-RateLimit-Warning': 'near'})))
    inf = en.ejecutar({}); abort_de(inf, 'A1')


def test_A2_rellenos_por_sesion_y_total(tmp_path):
    en, be, ex, cr = armar(tmp_path)
    orig = be.estado; cuenta = [0]
    def estado(oid):
        if cuenta[0] < 2 and oid not in be.matched and oid in ex.cancelaciones:
            be.matched[oid] = 5.0; cuenta[0] += 1
        return orig(oid)
    be.estado = estado
    inf = en.ejecutar({}); abort_de(inf, 'A2'); assert inf['rellenos_sesion'] == 2 and inf['gasto_sesion'] == pytest.approx(0.10)
    en2, be2, ex2, cr2 = armar(tmp_path, nombre='ses2', previos=dict(fills=2, gasto=0.10))
    o2 = be2.estado; c2 = [0]
    def estado2(oid):
        if c2[0] < 1 and oid in ex2.cancelaciones:
            be2.matched[oid] = 5.0; c2[0] += 1
        return o2(oid)
    be2.estado = estado2
    inf2 = en2.ejecutar({}); abort_de(inf2, 'A2'); assert inf2['rellenos_total'] == 3


def test_A2_peor_caso_bloquea_envio_antes_de_enviar(tmp_path):
    en, be, ex, cr = armar(tmp_path, cfg=cfg_pequena(n_par_total=2, n_doble_total=0, n_ctrl_total=0), previos=dict(fills=2, gasto=0.15))
    assert en.puede_enviar(1) and not en.puede_enviar(2)              # 0,15 + 2 x 0,05 > 0,20: un PAR no puede salir; una sola orden si (peor caso 4 rellenos)
    inf = en.ejecutar({}); abort_de(inf, 'A2'); assert ex.posts <= 1 and inf['status'] == 'FAILED' and ex.vivas == set()


def test_A3_firma_por_moneda_y_total(tmp_path):
    class Err(Exception):
        pass
    en, be, ex, cr = armar(tmp_path, backend_kw=dict(colocar_exc=lambda tok: Err('400 invalid POLY_1271') if 'SOL' in tok else None))
    inf = en.ejecutar({}); assert inf['status'] == 'PARTIAL' and inf['excluidas'] == ['SOL'] and inf['cobertura']['procesado'].get('ETH:PAR') == 2 and 'SOL:PAR' not in inf['cobertura']['procesado']
    en, be, ex, cr = armar(tmp_path, nombre='ses2', backend_kw=dict(colocar_exc=lambda tok: Err('400 invalid POLY_1271')))
    inf = en.ejecutar({}); abort_de(inf, 'A3')


def test_A4_invalidadas_en_par(tmp_path):
    en, be, ex, cr = armar(tmp_path, tkw=dict(a=dict(modo=lambda oid: (200, {'canceled': [], 'not_canceled': {oid: 'order not found'}})), b=dict(modo=lambda oid: (200, {'canceled': [], 'not_canceled': {oid: 'order not found'}}))))
    inf = en.ejecutar({}); abort_de(inf, 'A4')


def test_A4_loser_invalidada_en_doble_es_esperado(tmp_path):
    en, be, ex, cr = armar(tmp_path, cfg=cfg_pequena(n_par_total=0, n_doble_total=6, n_ctrl_total=0)); inf = en.ejecutar({}); assert inf['status'] == 'COMPLETE'
    assert en.cont['doble_ninguna_limpia'] == 0 and en.cont['invalidada_par_ctrl'] == 0
    assert collections.Counter(r['clase'] for r in en.led.filas if r.get('k') == 'delete') == {'limpia': 18, 'invalidada': 18}      # 6 DOBLE x 3 monedas: exactamente una ganadora y un perdedor 'invalidada' por orden


def test_A5_sin_respuesta_y_orden_indeterminada(tmp_path):
    en, be, ex, cr = armar(tmp_path, tkw=dict(a=dict(modo='timeout'), b=dict(modo='timeout')))
    # los transportes con timeout fallan ya en el calentamiento (GET /time) => BLOCKED sin enviar nada
    inf = en.ejecutar({}); assert inf['codigo_abort'] == 'A7' and be.llamadas['colocar'] == 0
    en, be, ex, cr = armar(tmp_path, nombre='ses2', backend_kw=dict(estado_term=False, cancel_ind_ok=False))
    inf = en.ejecutar({})
    assert inf['codigo_abort'] == 'A5' and inf['status'] == 'FAILED' and en.cont['indeterminadas'] >= 1 and 'viva_al_final' in (inf['motivo'] or '')


def test_A5_tasa_sin_respuesta_durante_run(tmp_path):
    n = [0]
    def modo(oid):
        n[0] += 1
        return None
    en, be, ex, cr = armar(tmp_path)
    for t in (en.tA, en.tB):
        def envuelve(orig):
            def req(method, url, headers, content, extensions):
                if url.endswith('/order'):
                    raise TimeoutError('t')
                return orig(method, url, headers, content, extensions)
            return req
        t.http.request = envuelve(t.http.request)
    inf = en.ejecutar({}); abort_de(inf, 'A5'); assert ex.vivas == set()


def test_A6_rechazo_post_y_clase_no_clasificada(tmp_path):
    class Rech(Exception):
        status_code = 400
    def enviar(h): raise Rech('invalid price')
    en, be, ex, cr = armar(tmp_path, backend_kw=dict(enviar=enviar)); inf = en.ejecutar({}); abort_de(inf, 'A6')
    en, be, ex, cr = armar(tmp_path, nombre='ses2', backend_kw=dict(enviar=lambda h: dict(success=True, status='matched', orderID=h['oid']) if not ex.vivas.add(h['oid']) else None))
    inf = en.ejecutar({}); abort_de(inf, 'A6')                                    # 'matched' en un post-only a 0,01 = anomalia
    en, be, ex, cr = armar(tmp_path, nombre='ses3', tkw=dict(a=dict(modo=lambda oid: (500, 'boom')), b=dict(modo=lambda oid: (500, 'boom'))))
    inf = en.ejecutar({}); abort_de(inf, 'A6')


def test_A6_oid_servidor_distinto_del_hash_local(tmp_path):
    en, be, ex, cr = armar(tmp_path, backend_kw=dict(enviar=lambda h: (ex.vivas.add(h['oid']), dict(success=True, status='live', orderID='0xotro'))[1]))
    inf = en.ejecutar({}); abort_de(inf, 'A6')


def test_A7_entorno_reloj_saldo_abiertas_firma_y_escrituras(tmp_path):
    cases = [
        dict(entorno=lambda: ['carga 30/8']), dict(backend_kw=dict(chrony=dict(CHRONY_OK, system_time_s=0.02))), dict(backend_kw=dict(chrony=None)), dict(backend_kw=dict(saldo=None)),
        dict(backend_kw=dict(abiertas_ini=['0xajena'])), dict(firma=lambda: (False, 'ficha cambio')),
    ]
    for i, kw in enumerate(cases):
        en, be, ex, cr = armar(tmp_path, nombre=f'x{i}', **kw); inf = en.ejecutar({})
        assert inf['codigo_abort'] == 'A7' and inf['status'] == 'BLOCKED' and be.llamadas['colocar'] == 0 and ex.posts == 0, (i, inf['motivo'])
    en, be, ex, cr = armar(tmp_path, nombre='w')
    en.led.fallos_escritura = 1
    inf = en.ejecutar({}); assert inf['codigo_abort'] == 'A7' and ex.posts == 0


def test_A7_saldo_cae_mas_que_el_ledger(tmp_path):
    en, be, ex, cr = armar(tmp_path)
    s = [19.59]; be.saldo = lambda: s[0]
    en.chequea_saldo(inicio=True); s[0] = 19.49
    with pytest.raises(D.Abort) as e:
        en.chequea_saldo()
    assert e.value.codigo == 'A7'


def test_A7_ajena_no_se_toca_y_nunca_cancel_all(tmp_path):
    en, be, ex, cr = armar(tmp_path); inf = en.ejecutar({})
    assert inf['status'] == 'COMPLETE' and inf['barrido_final']['ajenas'] == []
    # una orden AJENA que aparece durante el run se reporta y NO se cancela (solo se cancelan los oids del ledger); el backend falso revienta si alguien llama a cancel_all
    en, be, ex, cr = armar(tmp_path, nombre='b'); en.arranque({}); be.abiertas_ini = ['0xajena']
    fin = en.barrido(); assert fin['ajenas'] == ['0xajena'] and be.llamadas['cancelar_individual'] == 0


def test_A8_corte_de_eficiencia_sin_gasto(tmp_path):
    en, be, ex, cr = armar(tmp_path, eficiencia=lambda: {'ETH': True, 'SOL': True, 'XRP': True}); inf = en.ejecutar({})
    assert inf['codigo_abort'] == 'A8' and inf['status'] == 'PARTIAL' and ex.posts == 0 and be.llamadas['colocar'] == 0


def test_sin_mercado_salta_y_bloquea(tmp_path):
    en, be, ex, cr = armar(tmp_path, backend_kw=dict(sin_mercado=True)); inf = en.ejecutar({})
    assert inf['codigo_abort'] == 'A7' and inf['status'] == 'BLOCKED' and ex.posts == 0 and en.cont['saltados'] >= 6


def test_salto_de_reloj(tmp_path):
    en, be, ex, cr = armar(tmp_path); en.chequea_salto_reloj(); en.now = lambda: time.time_ns() + 50_000_000
    with pytest.raises(D.Abort):
        en.chequea_salto_reloj()


def test_skew_malo_repetido_para(tmp_path):
    en, be, ex, cr = armar(tmp_path)
    en.par = lambda fa, fb, j: (fa(), (time.sleep(0.02), fb())[1])        # envios secuenciales: skew >= 20 ms
    inf = en.ejecutar({}); assert inf['codigo_abort'] == 'A7' and 'skew' in (inf['motivo'] or '')


# ------------------------------------------------------------------ reinicio: reconciliacion sin duplicar rellenos ni ordenes
def test_reinicio_reconcilia_quema_y_no_duplica_pnl(tmp_path):
    en, be, ex, cr = armar(tmp_path)
    slots = D.plan_sesion(en.cfg, 1)
    en.arranque({}); en.slot(slots[0]); en.slot(slots[1])
    # simula SIGKILL a mitad del slot 2: orden enviada (viva en el exchange y con relleno parcial visible), sin cierre
    s = slots[2]; mk = be.mercado(s.coin, 0); oid, t_ack = en.coloca(s, 0, mk)
    be.matched[oid] = 5.0
    cerr_antes = {r['clave'] for r in en.led.filas if r.get('k') == 'slot_cerrado'}; filas_antes = len(en.led.filas); cr.cerrar()
    m = json.load(open(cr.dir + '/run_manifest.json')); m['pid'] = 2 ** 22 + 777; json.dump(m, open(cr.dir + '/run_manifest.json', 'w'))
    en2, be2, ex2, cr2 = armar(tmp_path, ex=ex, backend_kw=dict()); be2.matched = be.matched
    assert len(cr2.reinicios) == 1 and en2.cerradas == cerr_antes and slots[2].id not in en2.cerradas
    inf = en2.ejecutar({})
    assert inf['status'] == 'PARTIAL' and inf['cobertura']['quemados'] == 1 and inf['cobertura']['invalidos'].get('reinicio_quemado') == 1
    fills = [r for r in en2.led.filas if r.get('k') == 'fill']; assert len(fills) == 1 and fills[0]['clave'] == f'{s.id}:0' and inf['rellenos_sesion'] == 1 and inf['gasto_sesion'] == pytest.approx(0.05)
    assert ex.vivas == set() and not inf['barrido_final']['vivas_nuestras']
    intents = [r['clave'] for r in en2.led.filas if r.get('k') == 'intencion']; assert len(intents) == len(set(intents))        # ninguna orden se reenvio con la misma clave
    # segundo reinicio: ni nuevas ordenes, ni nuevos rellenos, ni filas duplicadas
    n_filas = len(en2.led.filas); cr2.cerrar(); m = json.load(open(cr2.dir + '/run_manifest.json')); assert m['status'] == 'PARTIAL'
    en3, be3, ex3, cr3 = armar(tmp_path, ex=ex); be3.matched = be.matched
    inf3 = en3.ejecutar({})
    assert be3.llamadas['colocar'] == 0 and len([r for r in en3.led.filas if r.get('k') == 'fill']) == 1 and inf3['rellenos_sesion'] == 1 and inf3['gasto_sesion'] == pytest.approx(0.05)


# ------------------------------------------------------------------ medicion previa (a): 0 ordenes
class PreHttp(HttpStub):
    pass


def previa(tmp_path, nombre='prev', cfg=None, tkw=None, entorno=ENTORNO_OK):
    cfg = cfg or P.CfgPrevia(n_par=4, n_ctrl=8, slot_s=0.0); ex = Exchange(); tA, tB, tV6 = transportes(ex, **(tkw or {}))
    cr = D.Corrida(str(tmp_path / nombre), 'prev', dict(run_id='R1'), {}, 'sha', stdout=False)
    return P.Previa(cfg, lambda ruta, cuerpo, ser: {'S': 'x'}, tA, tB, tV6, cr, 'R1', dormir=lambda s: None, entorno_fn=entorno), ex, cr


def test_previa_plan_hash_y_camino_feliz(tmp_path):
    cfg = P.CfgPrevia(); pl = P.plan(cfg, 'R1'); assert pl == P.plan(cfg, 'R1') and pl != P.plan(cfg, 'R2') and len(pl) == 120
    assert collections.Counter(l for _s, a, l in pl if a == 'CTRL') == {'A': 20, 'V6': 40, 'B': 20}
    h = P.hash_inexistente(cfg, 'R1', 'p000'); assert h == P.hash_inexistente(cfg, 'R1', 'p000') and len(h) == 66 and h != P.hash_inexistente(cfg, 'R1', 'p001')
    pv, ex, cr = previa(tmp_path); inf = pv.ejecutar({})
    assert inf['status'] == 'COMPLETE' and inf['ordenes_reales'] == 0 and ex.posts == 0 and ex.vivas == set()
    a = inf['analisis']; assert a['par']['n'] == 4 and a['ctrl']['n_v4'] + a['ctrl']['n_v6'] == 8 and a['clases'] == {'invalidada': 16} and a['cabeceras_ratelimit_vistas'] == []
    # el MISMO hash por las dos piernas del par, IPs distintas, y el v6 jamas en un par
    pares = [r for r in pv.led.filas if r.get('k') == 'delete' and r['modo'] == 'par']
    assert {r['ip'] for r in pares} == {IP_A, IP_B} and all(r['familia'] == 'v4' for r in pares)
    for sid in {r['clave'] for r in pares}:
        assert len({r['oid'] for r in pares if r['clave'] == sid}) == 1


@pytest.mark.parametrize('modo,codigo', [(lambda oid: (429, {'e': 1}), 'P1'), (lambda oid: (401, {'e': 1}), 'P2'), (lambda oid: (200, {'canceled': [oid], 'not_canceled': {}}), 'P3'), (lambda oid: (400, {'e': 'raro'}), 'P3')])
def test_previa_abortos(tmp_path, modo, codigo):
    pv, ex, cr = previa(tmp_path, tkw=dict(a=dict(modo=modo), b=dict(modo=modo), v6=dict(modo=modo))); inf = pv.ejecutar({})
    assert inf['codigo_abort'] == codigo and inf['status'] == 'FAILED'


def test_previa_sin_respuesta_y_warning_y_entorno(tmp_path):
    pv, ex, cr = previa(tmp_path); orig = pv.tA.http.request
    pv.tA.http.request = lambda method, url, headers, content, extensions: (_ for _ in ()).throw(TimeoutError('t')) if url.endswith('/order') else orig(method, url, headers, content, extensions)
    inf = pv.ejecutar({}); assert inf['codigo_abort'] == 'P4'
    pv, ex, cr = previa(tmp_path, nombre='w', tkw=dict(a=dict(headers={'Poly-RateLimit-Warning': 'x'}), b=dict(headers={'Poly-RateLimit-Warning': 'x'}), v6=dict(headers={'Poly-RateLimit-Warning': 'x'}))); assert pv.ejecutar({})['codigo_abort'] == 'P1'
    pv, ex, cr = previa(tmp_path, nombre='e', entorno=lambda: ['carga']); inf = pv.ejecutar({}); assert inf['codigo_abort'] == 'P6' and inf['status'] == 'BLOCKED' and ex.reqs == []


def test_previa_reinicio_repite_slot_con_intento_nuevo_y_no_duplica(tmp_path):
    pv, ex, cr = previa(tmp_path); sid, arm, leg = pv.plan[0]
    pv._ledger('slot_intento', sid, 0, arm=arm, leg=leg, oid='x'); pv._ledger('delete', sid, 0, intento=0, leg='A', modo='par', clase='invalidada', rtt_ms=50.0, skew_ms=0.1, oid='x')      # murio tras la pierna A
    cr.cerrar(); m = json.load(open(cr.dir + '/run_manifest.json')); m['pid'] = 2 ** 22 + 5; json.dump(m, open(cr.dir + '/run_manifest.json', 'w'))
    cr2 = D.Corrida(cr.dir, 'prev', dict(run_id='R1'), {}, 'sha', stdout=False)
    pv2 = P.Previa(P.CfgPrevia(n_par=4, n_ctrl=8, slot_s=0.0), lambda *a: {}, *transportes(ex), cr2, 'R1', dormir=lambda s: None, entorno_fn=ENTORNO_OK); inf = pv2.ejecutar({})
    assert inf['status'] == 'COMPLETE' and inf['cobertura']['reintentos_de_slot'] == 1 and inf['analisis']['par']['n'] == 4
    r = [x for x in pv2.led.filas if x.get('k') == 'slot_cerrado' and x['clave'] == sid][0]; assert r['intento'] == 1
    assert len([x for x in pv2.led.filas if x.get('k') == 'delete' and x['clave'] == sid and x.get('intento') == 1]) == (2 if arm == 'PAR' else 1)
    n = len(pv2.led.filas); cr2.cerrar()
    cr3 = D.Corrida(cr.dir, 'prev', dict(run_id='R1'), {}, 'sha', stdout=False); pv3 = P.Previa(P.CfgPrevia(n_par=4, n_ctrl=8, slot_s=0.0), lambda *a: {}, *transportes(ex), cr3, 'R1', dormir=lambda s: None, entorno_fn=ENTORNO_OK)
    nreq = len(ex.reqs); pv3.ejecutar({}); assert len([x for x in pv3.led.filas if x.get('k') == 'delete']) == len([x for x in pv2.led.filas if x.get('k') == 'delete']) and len([r for r in ex.reqs[nreq:] if r[0] == 'DELETE']) == 0


def test_previa_tope_de_delete(tmp_path):
    pv, ex, cr = previa(tmp_path, cfg=P.CfgPrevia(n_par=4, n_ctrl=8, slot_s=0.0, max_delete=5)); inf = pv.ejecutar({}); assert inf['codigo_abort'] == 'LIM' and inf['status'] == 'PARTIAL' and pv.cont['delete_total'] <= 5


# ------------------------------------------------------------------ seguridad estatica / backend real sin red
def test_fuentes_sin_cancel_all_ni_post_en_ruta_dup():
    base = os.path.dirname(os.path.abspath(__file__)) + '/'
    for f in ('dup_core.py', 'dup_ensayo_real.py', 'dup_medicion_previa.py', 'dup_analiza.py', 'dup_backend_real.py'):
        src = open(base + f).read()
        for prohibido in ('cancel_all(', 'cancel_market_orders(', 'cancel_orders(', '.cancel_all', 'DELETE /orders"', "'/cancel-all'", "'/cancel-market-orders'"):
            code = '\n'.join(l for l in src.splitlines() if not l.strip().startswith('#'))
            assert prohibido not in code.replace("'/cancel-all'", '').replace("'/cancel-market-orders'", '') or f == 'dup_core.py' or prohibido in ("DELETE /orders\"",), (f, prohibido)
    prev = open(base + 'dup_medicion_previa.py').read()
    for p in ('post_order', 'colocar(', 'enviar(handle', 'BackendReal'):
        assert p not in prev.replace("neutraliza post_order", ''), p
    assert D.PERMITIDOS == frozenset({('DELETE', '/order'), ('GET', '/time')})


def test_firmador_real_neutraliza_posts_sin_red(monkeypatch):
    import dup_backend_real as B
    class Cli:
        def _l2_headers(self, m, ruta, body=None, serialized_body=None): return {'POLY_SIG': 's'}
        def post_order(self, *a): return 'ENVIADO'
    env = types.SimpleNamespace(cli=Cli(), enviar=lambda *a: 'ENVIADO')
    monkeypatch.setattr(B.R, 'cargar_env', lambda pcfg: (env, None))
    helpers = types.ModuleType('py_clob_client_v2.http_helpers.helpers'); helpers._overload_headers = lambda m, h: dict(h, ov='1')
    for n in ('py_clob_client_v2', 'py_clob_client_v2.http_helpers'):
        monkeypatch.setitem(sys.modules, n, types.ModuleType(n))
    monkeypatch.setitem(sys.modules, 'py_clob_client_v2.http_helpers.helpers', helpers)
    f = B.FirmadorReal(D.CfgDup())
    with pytest.raises(AssertionError):
        env.cli.post_order(1)
    with pytest.raises(AssertionError):
        env.enviar(1)
    assert f.firmar_delete('/order', {'orderID': '0x1'}, '{"orderID":"0x1"}') == {'POLY_SIG': 's', 'ov': '1'}
    with pytest.raises(D.Invariante):
        f.firmar_delete('/orders', [], '[]')


def test_exigir_aislamiento_falla_sin_dash_I():
    with pytest.raises(SystemExit):
        D.exigir_aislamiento()                      # pytest no corre con -I


def test_delete_no_limpio_en_par_se_recupera_por_ruta_individual_y_slot_invalido(tmp_path):
    cfg = cfg_pequena(n_par_total=1, n_doble_total=0, n_ctrl_total=0); n = [0]
    def modo(oid):
        n[0] += 1
        return (200, {'canceled': [], 'not_canceled': {oid: 'order not found'}}) if n[0] == 1 else None        # la 1.a pierna A/B responde 'invalidada' sin cancelar
    en, be, ex, cr = armar(tmp_path, cfg=cfg, tkw=dict(a=dict(modo=modo), b=dict(modo=modo)))
    inf = en.ejecutar({})
    assert inf['status'] == 'PARTIAL' and ex.vivas == set() and be.llamadas['cancelar_individual'] >= 1 and inf['cobertura']['invalidos'] == {'delete_no_limpio': 1} and inf['codigo_abort'] is None
    assert A.construir(en.led.filas, be.anclas_leer()[0])['descartes'] == {'delete_no_limpio': 1}


# ================================================================== RE-REVIEW 4-Dic: arreglos de /code-review medium (cada uno con su test; texto REAL del CLOB)
def reabrir(cr):
    """Cierra la corrida y la marca como muerta por SIGKILL (pid inexistente) para que Corrida la reanude."""
    cr.cerrar(); m = json.load(open(cr.dir + '/run_manifest.json')); m['pid'] = 2 ** 22 + 4242; json.dump(m, open(cr.dir + '/run_manifest.json', 'w'))


# ---- (1) clasificacion: "order can't be found - already canceled or matched" es INVALIDADA, no casada
def test_clasificacion_texto_real_clob_es_invalidada():
    oid = '0xabc'
    cuerpo = {'canceled': [], 'not_canceled': {oid: TEXTO_REAL_CLOB}}
    assert D.clasifica_resp(oid, cuerpo) == 'invalidada' and D.clase_delete(oid, 200, cuerpo, '', False) == 'invalidada'
    assert D.clase_delete(oid, 400, None, f"{{'error': '{TEXTO_REAL_CLOB}'}}", False) == 'invalidada'
    assert D.clase_delete(oid, 400, None, f"order {oid} is invalid. Already canceled.", False) == 'invalidada'          # texto real del POST de la FOK (medir_cancelacion_delay_ledger)
    assert D.clase_delete(oid, 200, {'canceled': [oid], 'not_canceled': {}}, '', False) == 'limpia'
    assert D.clase_delete(oid, 400, None, 'order was matched', False) == 'casada_o_terminal'                           # solo 'matched' (sin 'can't be found'/'already canceled') sigue siendo casada
    assert D.clase_delete(oid, 429, None, '', False) == 'http429' and D.clase_delete(oid, 401, None, '', False) == 'auth' and D.clase_delete(oid, None, None, '', True) == 'sin_respuesta'


def test_previa_con_texto_real_no_aborta_en_P3(tmp_path):
    pv, ex, cr = previa(tmp_path)                            # el Exchange falso devuelve ya el texto real
    inf = pv.ejecutar({}); assert inf['status'] == 'COMPLETE' and inf['codigo_abort'] is None and inf['analisis']['clases'] == {'invalidada': 16}
    assert TEXTO_REAL_CLOB in json.dumps([r.get('cuerpo') for r in pv.led.filas if r.get('k') == 'delete'])


# ---- (2) A2 al arrancar/reanudar y antes de CADA alta
def test_A2_al_reanudar_con_rellenos_en_el_tope_no_envia_nada(tmp_path):
    en, be, ex, cr = armar(tmp_path); en.arranque({})
    for i in (0, 1):                                         # el run anterior murio con 2 rellenos registrados (tope por sesion)
        en.led.add('fill', f's1-00{i}:0', 0, oid=f'0xf{i}', matched=5.0, coste=0.05, slot=f's1-00{i}', t_ns=1, seq=0)
    reabrir(cr)
    en2, be2, ex2, cr2 = armar(tmp_path, ex=ex)
    assert en2.fills_ses == 2
    inf = en2.ejecutar({})
    assert inf['codigo_abort'] == 'A2' and inf['status'] == 'FAILED' and be2.llamadas['colocar'] == 0 and ex.posts == 0


def test_A2_tope_global_agotado_se_comprueba_en_arranque_y_en_coloca(tmp_path):
    en, be, ex, cr = armar(tmp_path, previos=dict(fills=3, gasto=0.15))
    inf = en.ejecutar({}); assert inf['codigo_abort'] == 'A2' and be.llamadas['colocar'] == 0
    en, be, ex, cr = armar(tmp_path, nombre='ses2', previos=dict(fills=3, gasto=0.15))
    s = D.plan_sesion(en.cfg, 1)[0]
    with pytest.raises(D.Abort) as e:
        en.coloca(s, 0, be.mercado(s.coin, 0))
    assert e.value.codigo == 'A2' and be.llamadas['colocar'] == 0 and ex.posts == 0


# ---- (3) registro global de runs y confinamiento del --out
def test_out_fuera_de_base_out_es_fail_closed(tmp_path):
    base = str(tmp_path / 'base'); os.makedirs(base)
    assert D.exigir_out_en_base(os.path.join(base, 'ses1_x'), ('ses',), base=base) == os.path.realpath(os.path.join(base, 'ses1_x'))
    for malo in (str(tmp_path / 'fuera'), os.path.join(base, 'otro_nombre'), os.path.join(base, 'ses1_x', 'sub'), os.path.join(base, '..', 'ses1_x')):
        with pytest.raises(D.Invariante):
            D.exigir_out_en_base(malo, ('ses',), base=base)


def test_main_real_con_out_fuera_de_base_sale_antes_de_tocar_nada(tmp_path, monkeypatch):
    monkeypatch.setattr(D, 'verificar_firma', OK_FIRMA); monkeypatch.setattr(D, 'resolver_ips', lambda h, f: [IP_A, IP_B] if f == 'v4' else [IP_6])
    monkeypatch.setattr(D, 'exigir_aislamiento', lambda: (_ for _ in ()).throw(AssertionError('no debe llegar')))
    with pytest.raises(SystemExit) as e:
        E.main(['--sesion', '1', '--confirmo-dinero-real', '--out', str(tmp_path / 'evasion')])
    assert '--out' in str(e.value)
    with pytest.raises(SystemExit) as e:
        P.main(['--ejecuta', '--out', str(tmp_path / 'evasion')])
    assert '--out' in str(e.value)


def test_acumulado_global_ve_runs_registrados_con_cualquier_nombre(tmp_path):
    base = str(tmp_path)
    cr = D.Corrida(str(tmp_path / 'otro_nombre'), 'j', {}, {}, 's', stdout=False)
    cr.led.add('fill', 's1-000:0', 0, oid='0x1', matched=5.0, coste=0.05, slot='s1-000', t_ns=1, seq=0); cr.cerrar()
    assert A.acumulado_global(base) == dict(fills=0, gasto=0.0)                          # sin registro: invisible (el hueco que cerraba el review)
    assert A.registrar_run(base, cr.dir, 1) is True and A.registrar_run(base, cr.dir, 1) is False      # idempotente
    assert A.acumulado_global(base) == dict(fills=1, gasto=0.05)
    assert A.acumulado_global(base, excluir_dir=cr.dir) == dict(fills=0, gasto=0.0)
    # registrado pero sin ledger => fail-closed (no se sabe cuanto gasto tuvo)
    with pytest.raises(D.Invariante):
        A.registrar_run(base, str(tmp_path / 'desaparecido'), 2)                              # NO se registra un run sin ledger (el hueco que bloqueaba para siempre todas las sesiones)
    open(os.path.join(base, A.REGISTRO), 'a').write(json.dumps(dict(dir=str(tmp_path / 'desaparecido'), sesion=2)) + '\n')           # registro huerfano escrito a mano => fail-closed
    with pytest.raises(D.Invariante):
        A.acumulado_global(base)


def test_ids_de_slot_repetidos_entre_runs_no_se_pisan(tmp_path):
    def run(nombre, pref):
        f, _e = sintetico(1, lambda i: 30, lambda i: 40)                                     # ambos runs usan el slot 's1-000'
        for r in f:
            for k in ('oid', 'oid_local'):
                if k in r:
                    r[k] = pref + r[k]
        os.makedirs(str(tmp_path / nombre)); open(str(tmp_path / nombre / 'ledger.jsonl'), 'w').write(''.join(json.dumps(r) + '\n' for r in f))
        return str(tmp_path / nombre)
    d1, d2 = run('ses1_a', '0xa'), run('ses1_b', '0xb')
    filas, evid = A._cargar([d1, d2]); p = A.construir(filas, evid)
    assert len(p['par']) == 2 and len({x['slot'] for x in p['par']}) == 2 and p['descartes'] == {}
    assert sorted(x['slot'].split('/')[-1] for x in p['par']) == ['s1-000', 's1-000']


# ---- (4) un 429 en el DELETE de reintento dispara A1
def test_A1_429_en_delete_de_reintento(tmp_path):
    err = "PolyApiException: status=429 {'error': 'Too Many Requests'}"
    en, be, ex, cr = armar(tmp_path, backend_kw=dict(estado_term=False, cancel_ind_err=err))       # DELETE limpio pero estado no terminal => reintento individual => 429
    inf = en.ejecutar({})
    assert inf['codigo_abort'] == 'A1' and inf['status'] == 'FAILED' and en.cont['http429'] >= 1 and en.sin_delete is True
    assert any(r.get('k') == 'delete' and r.get('modo') == 'retry' and '429' in str(r.get('err')) for r in en.led.filas)
    assert be.llamadas['cancelar_individual'] <= 3                      # tras el 429 no se martillea: a lo sumo 1 DELETE por orden en el barrido
    assert D.es_429_texto("PolyApiException[status_code=429, error_message=x]") and D.es_429_texto('status=429') and not D.es_429_texto('status=400 429 ordenes') and not D.es_429_texto(None)


# ---- (5) contadores de aborto reconstruidos del ledger al reanudar
def test_contadores_se_reconstruyen_del_ledger_en_ensayo(tmp_path):
    en, be, ex, cr = armar(tmp_path)
    for i in range(2):
        en.led.add('delete', f's1-00{i}:0', 0, modo='ctrl_a', clase='sin_respuesta', slot=f's1-00{i}', leg='A', t_ns=1, seq=0)
    for i in range(3):
        en.led.add('delete', f's1-01{i}:0', 0, modo='par', clase='limpia', skew_ms=9.0, slot=f's1-01{i}', leg='A', t_ns=1, seq=0)
        en.led.add('delete', f's1-01{i}:1', 0, modo='par', clase='limpia', skew_ms=9.0, slot=f's1-01{i}', leg='B', t_ns=1, seq=0)
    en.led.add('delete', 's1-020:0', 0, modo='doble', clase='invalidada', skew_ms=0.1, slot='s1-020', t_ns=1, seq=0); en.led.add('delete', 's1-020:0', 1, modo='doble_b', clase='invalidada', skew_ms=0.1, slot='s1-020', t_ns=1, seq=1)
    en.led.add('delete', 's1-030:0', 0, modo='ctrl_b', clase='http429', status=429, slot='s1-030', t_ns=1, seq=0)
    en.led.add('slot_cerrado', 's1-040', 0, ok=False, motivo='sin_mercado', coin='ETH', t_ns=1, seq=0); en.led.add('slot_cerrado', 's1-041', 0, ok=False, motivo='sin_mercado', coin='ETH', t_ns=1, seq=0)
    reabrir(cr)
    en2, be2, ex2, cr2 = armar(tmp_path, ex=ex)
    c = en2.cont
    assert c['sin_respuesta'] == 2 and c['http429'] == 1 and c['pares_skew_malos'] == 3 and c['delete_total'] == 2 + 6 + 2 + 1 and c['delete_par_ctrl'] == 2 + 6 + 1
    assert c['delete_doble'] == 2 and c['doble_ninguna_limpia'] == 1 and c['saltados'] == 2 and en2.saltos_seguidos == 2
    en2.led.add('delete', 's1-005:0', 0, modo='ctrl_a', clase='sin_respuesta', slot='s1-005', leg='A', t_ns=1, seq=0)     # 4-Dic: A5 por SLOT; el 3.o (abs_min) tras el reinicio dispara A5 aunque este proceso solo haya visto 1
    with pytest.raises(D.Abort) as e:
        en2.chequea_tasas()
    assert e.value.codigo == 'A5'


def test_contadores_se_reconstruyen_en_previa_y_no_se_resetean_umbrales(tmp_path):
    pv, ex, cr = previa(tmp_path)
    for i in range(3):
        pv._ledger('delete', f'p{i:03d}', 0, intento=0, leg='A', modo='ctrl_a', clase='sin_respuesta', t_send_ns=None, sin_envio=False)
    reabrir(cr)
    cr2 = D.Corrida(cr.dir, 'prev', dict(run_id='R1'), {}, 'sha', stdout=False)
    pv2 = P.Previa(P.CfgPrevia(n_par=4, n_ctrl=8, slot_s=0.0), lambda *a: {}, *transportes(ex), cr2, 'R1', dormir=lambda s: None, entorno_fn=ENTORNO_OK)
    assert pv2.cont['sin_respuesta'] == 3 and pv2.cont['delete_total'] == 3
    inf = pv2.ejecutar({}); assert inf['codigo_abort'] == 'P4'          # el umbral de 3 sin_respuesta NO empieza de cero tras el reinicio
    # skew: 4 pares malos previos => el siguiente par aborta P5 en vez de empezar la cuenta de nuevo
    pv3, ex3, cr3 = previa(tmp_path, nombre='sk')
    for i in range(4):
        pv3._ledger('delete', f'q{i:03d}', 0, intento=0, leg='A', modo='par', clase='invalidada', skew_ms=9.0)
    assert P.contadores_desde_ledger(pv3.led.filas, 5.0)['pares_skew_malos'] == 4 and P.contadores_desde_ledger(pv3.led.filas, 5.0)['http429'] == 0


# ---- (6) analisis robusto: DOBLE sin t_send, informe siempre escrito
def test_construir_doble_sin_t_send_se_descarta_y_se_cuenta():
    f = [fila('intencion', 's1-000:0', slot='s1-000', orden=0, coin='ETH', arm='DOBLE', oid_local='0xd'),
         fila('delete', 's1-000:0', leg='A', modo='doble', clase='invalidada', t_send_ns=None, oid='0xd'),
         fila('delete', 's1-000:0', leg='B', modo='doble_b', clase='invalidada', t_send_ns=None, oid='0xd', n=1),
         fila('slot_cerrado', 's1-000', ok=True)]
    p = A.construir(f, []); assert p['doble'] == [] and p['descartes'] == {'doble_sin_t_send': 1}
    assert A.resumen_run(p, D.CfgDup()) is not None


def test_informe_final_se_escribe_aunque_falle_el_analisis(tmp_path, monkeypatch):
    en, be, ex, cr = armar(tmp_path)
    monkeypatch.setattr(A, 'resumen_run', lambda *a, **k: (_ for _ in ()).throw(RuntimeError('boom')))
    inf = en.ejecutar({})
    assert 'error_analisis' in inf['analisis'] and os.path.exists(cr.dir + '/informe_final.json') and json.load(open(cr.dir + '/run_manifest.json'))['status'] in ('COMPLETE', 'PARTIAL')


def test_corte_eficiencia_que_falla_es_A8_bloqueado_y_escribe_informe(tmp_path):
    def mal(): raise RuntimeError('ledger ilegible')
    en, be, ex, cr = armar(tmp_path, eficiencia=mal)
    inf = en.ejecutar({}); assert inf['codigo_abort'] == 'A8' and inf['status'] == 'BLOCKED' and be.llamadas['colocar'] == 0 and os.path.exists(cr.dir + '/informe_final.json')


# ---- (7) peer: fail-open -> fail-closed
class SinNetworkStream(HttpStub):
    def request(self, method, url, headers, content, extensions):
        r = super().request(method, url, headers, content, extensions); r.extensions = {}; return r


def test_peer_no_observable_envenena_la_pierna(tmp_path):
    ex = Exchange(); t = D.Transporte('A', 'v4', IP_A, http=SinNetworkStream(IP_A, ex))
    r = t.enviar(t.preparar('DELETE', '/order', {'orderID': '0x1'}, lambda *a: {'S': 'x'}))
    assert r['invariante'] and 'no observable' in r['invariante'] and t.envenenada and r['peer'] is None
    with pytest.raises(Exception):
        t.preparar('DELETE', '/order', {'orderID': '0x2'}, lambda *a: {})            # una pierna envenenada ya no prepara nada
    pv, ex2, cr = previa(tmp_path); pv.tA.http = SinNetworkStream(IP_A, ex2)
    inf = pv.ejecutar({}); assert inf['status'] == 'BLOCKED' and inf['codigo_abort'] == 'P6' and ex2.posts == 0
    # peer con IP distinta (v6 en pierna v4) sigue envenenando
    class Otra(HttpStub):
        def request(self, *a, **k):
            r = super().request(*a, **k); r.extensions = {'network_stream': NS(IP_6, 40009)}; return r
    t2 = D.Transporte('A', 'v4', IP_A, http=Otra(IP_A, Exchange())); r2 = t2.enviar(t2.preparar('GET', '/time')); assert r2['invariante'] and t2.envenenada


# ---- NITS
def test_A3_persistente_se_lee_del_ledger_global(tmp_path):
    cr0 = D.Corrida(str(tmp_path / 'ses0_prev'), 'j', {}, {}, 's', stdout=False)
    cr0.led.add('slot_cerrado', 's1-005', 0, ok=False, motivo='A3_firma', coin='SOL', arm='PAR', t_ns=1, seq=0); cr0.cerrar()
    assert A.monedas_a3(str(tmp_path)) == {'SOL'}
    en, be, ex, cr = armar(tmp_path, global_=True)
    assert en.excluir == {'SOL'}
    inf = en.ejecutar({}); assert all(s.coin != 'SOL' for s in D.plan_sesion(en.cfg, 1, excluir=en.excluir)) and 'SOL:PAR' not in inf['cobertura']['procesado'] and inf['excluidas'] == ['SOL']
    assert not any(r.get('coin') == 'SOL' and r.get('k') == 'intencion' for r in en.led.filas)


def test_saldo_al_reanudar_resta_el_gasto_previo(tmp_path):
    en, be, ex, cr = armar(tmp_path); en.arranque({}); assert en.saldo0 == 19.59
    en.led.add('fill', 's1-000:0', 0, oid='0xf', matched=5.0, coste=0.05, slot='s1-000', t_ns=1, seq=0)
    reabrir(cr)
    en2, be2, ex2, cr2 = armar(tmp_path, ex=ex, backend_kw=dict(saldo=19.54))            # 19,59 - 0,05 = 19,54: coherente con el ledger
    en2.arranque({}); assert en2.saldo0 == 19.59 and en2.gasto_ses == pytest.approx(0.05)
    reabrir(cr2)
    en3, be3, ex3, cr3 = armar(tmp_path, ex=ex, backend_kw=dict(saldo=19.30))            # cayo 0,29 desde el primer arranque con solo 0,05 en el ledger: relleno no visto
    with pytest.raises(D.Abort) as e:
        en3.arranque({})
    assert e.value.codigo == 'A7' and e.value.status == 'BLOCKED'


def test_exclusion_mutua_procesos_y_locks(tmp_path):
    lista = lambda: [(10, 1, ['python3', '/x/experimento_maker_bk_f4.py', '--real']), (11, 1, ['python3', '-m', 'pytest', 'test_experimento_maker_bk.py']), (12, 1, ['bash', 'p1b_paquete.py'])]
    assert D.procesos_conflictivos(lista, propio=999) == [(10, 'experimento_maker_bk_f4.py'), (12, 'p1b_paquete.py')]        # basename exacto: el test de pytest NO cuenta
    # el propio proceso y sus ANCESTROS (nice/timeout/bash) se excluyen aunque lleven el nombre
    assert D.procesos_conflictivos(lambda: [(500, 1, ['timeout', 'dup_ensayo_real.py']), (501, 500, ['python3', 'dup_ensayo_real.py'])], propio=501) == []
    assert D.procesos_conflictivos(lambda: [(600, 1, ['python3', 'dup_ensayo_real.py'])], propio=999) == [(600, 'dup_ensayo_real.py')]        # otro DUP vivo
    assert D.procesos_conflictivos(lambda: None, propio=1) == [(-1, '__proc_ilegible__')]                                                 # /proc ilegible = fail-closed
    r1, r2 = str(tmp_path / 'p1b_lanza.lock'), str(tmp_path / 'p1b_paquete.lock')
    fds, mot = D.exclusion_mutua(lambda: [], rutas=(r1, r2)); assert mot == [] and len(fds) == 2
    fds2, mot2 = D.exclusion_mutua(lambda: [], rutas=(r1, r2)); assert fds2 is None and 'tomado por otro proceso' in mot2[0]            # P1b real tiene el lock => no se empieza
    C.liberar_locks(fds)
    fds3, mot3 = D.exclusion_mutua(lista, rutas=(r1, r2)); assert fds3 is None and len(mot3) == 2 and any('experimento_maker_bk_f4' in m for m in mot3)
    fds4, mot4 = D.tomar_locks_ajenos((str(tmp_path / 'no' / 'existe.lock'),)); assert fds4 is None and 'no se puede abrir' in mot4[0]
    fds5, mot5 = D.exclusion_mutua(lambda: [], rutas=(r1, r2)); assert mot5 == []; C.liberar_locks(fds5)                                   # liberados => de nuevo tomables
    assert D.LOCKS_AJENOS == ('/tmp/p1b_lanza.lock', '/tmp/p1b_paquete.lock', '/tmp/siml_vivo.lock')


def test_main_real_se_niega_con_proceso_conflictivo(tmp_path, monkeypatch):
    base = str(tmp_path / 'b'); os.makedirs(base); monkeypatch.setattr(D, 'BASE_OUT', base)
    monkeypatch.setattr(D, 'verificar_firma', OK_FIRMA); monkeypatch.setattr(D, 'resolver_ips', lambda h, f: [IP_A, IP_B] if f == 'v4' else [IP_6])
    for n in ('exigir_aislamiento',):
        monkeypatch.setattr(D, n, lambda *a, **k: None)
    monkeypatch.setattr(D, 'estado_entorno', lambda cfg: [])
    monkeypatch.setattr(D, 'exclusion_mutua', lambda *a, **k: (None, ['proceso conflictivo vivo: pid 1 experimento_maker_bk_f4.py']))
    monkeypatch.setattr(C, 'tomar_locks', lambda *a, **k: [])
    with pytest.raises(SystemExit) as e:
        E.main(['--sesion', '1', '--confirmo-dinero-real', '--out', os.path.join(base, 'ses1_t')])
    assert 'exclusion mutua' in str(e.value) and not os.path.exists(os.path.join(base, 'registro_runs.jsonl'))          # sale ANTES de registrar/enviar


# ================================================================== RE-REVIEW 2 (4-Dic): 4 IMPORTANT + 6 nits
def cfg_par(**kw): return cfg_pequena(n_par_total=2, n_doble_total=0, n_ctrl_total=0, **kw)


# ---- (I1) no se reanuda un run abortado por seguridad
def test_no_reanuda_run_con_429(tmp_path):
    en, be, ex, cr = armar(tmp_path, tkw=dict(a=dict(modo=lambda oid: (429, {'error': 'x'})), b=dict(modo=lambda oid: (429, {'error': 'x'}))))
    inf = en.ejecutar({}); assert inf['codigo_abort'] == 'A1' and any(r.get('k') == 'abort' and r['codigo'] == 'A1' for r in en.led.filas); cr.cerrar()
    en2, be2, ex2, cr2 = armar(tmp_path, ex=ex)
    assert en2.cont['http429'] >= 1 and en2.sin_delete is True                          # sin_delete desde el ledger
    inf2 = en2.ejecutar({})
    assert inf2['status'] == 'BLOCKED' and inf2['codigo_abort'] == 'A1' and be2.llamadas['colocar'] == 0 and be2.llamadas['enviar'] == 0
    assert 'run abortado por seguridad' in inf2['motivo']


def test_no_reanuda_tras_A5_ni_con_manifiesto_FAILED_previo(tmp_path):
    en, be, ex, cr = armar(tmp_path, backend_kw=dict(estado_term=False, cancel_ind_ok=False))      # la orden no se puede cerrar => A5
    inf = en.ejecutar({}); assert inf['codigo_abort'] == 'A5'; cr.cerrar()
    en2, be2, ex2, cr2 = armar(tmp_path, ex=ex, backend_kw=dict(estado_term=False, cancel_ind_ok=False)); inf2 = en2.ejecutar({})
    assert inf2['status'] in ('BLOCKED', 'FAILED') and inf2['codigo_abort'] == 'A5' and be2.llamadas['colocar'] == 0 and ex.posts == be.llamadas['enviar']
    # solo el manifiesto (sin fila abort): FAILED con A6 => bloqueado
    cr3 = D.Corrida(str(tmp_path / 'ses_m'), 'job', dict(x=1), dict(y=2), 'sha', stdout=False); cr3.manifiesto('FAILED', dict(codigo_abort='A6')); cr3.cerrar()
    en3, be3, ex3, cr3b = armar(tmp_path, nombre='ses_m'); inf3 = en3.ejecutar({}); assert inf3['status'] == 'BLOCKED' and inf3['codigo_abort'] == 'A6' and be3.llamadas['colocar'] == 0
    assert en3.cr.prev_manifest['status'] == 'FAILED'


def test_no_reanuda_si_las_tasas_ya_estan_incumplidas(tmp_path):
    en, be, ex, cr = armar(tmp_path)
    for i in range(3):
        en.led.add('delete', f's1-00{i}:0', 0, modo='ctrl_a', clase='sin_respuesta', slot=f's1-00{i}', leg='A', t_ns=1, seq=0)
    reabrir(cr); en2, be2, ex2, cr2 = armar(tmp_path, ex=ex); inf = en2.ejecutar({})
    assert inf['codigo_abort'] == 'A5' and be2.llamadas['colocar'] == 0


def test_si_se_reanuda_tras_abortos_benignos(tmp_path):
    en, be, ex, cr = armar(tmp_path, entorno=lambda: ['carga alta']); inf = en.ejecutar({}); assert inf['status'] == 'BLOCKED' and inf['codigo_abort'] == 'A7'; cr.cerrar()
    en2, be2, ex2, cr2 = armar(tmp_path, ex=ex); inf2 = en2.ejecutar({}); assert inf2['status'] == 'COMPLETE' and be2.llamadas['colocar'] > 0


# ---- (I2) registro DESPUES de crear el ledger
def test_registrar_run_exige_ledger_y_main_no_registra_si_armar_envio_falla(tmp_path, monkeypatch):
    with pytest.raises(D.Invariante):
        A.registrar_run(str(tmp_path), str(tmp_path / 'sin_ledger'), 1)
    base = str(tmp_path / 'b'); os.makedirs(base); monkeypatch.setattr(D, 'BASE_OUT', base)
    monkeypatch.setattr(D, 'verificar_firma', OK_FIRMA); monkeypatch.setattr(D, 'resolver_ips', lambda h, f: [IP_A, IP_B] if f == 'v4' else [IP_6])
    monkeypatch.setattr(D, 'exigir_aislamiento', lambda *a, **k: None); monkeypatch.setattr(D, 'estado_entorno', lambda cfg: []); monkeypatch.setattr(D, 'exclusion_mutua', lambda *a, **k: ([], []))
    monkeypatch.setattr(C, 'tomar_locks', lambda *a, **k: [])
    falso = types.ModuleType('dup_backend_real')
    def boom(*a, **k): raise SystemExit('armar_envio: wallet no dedicada')                  # lo que hace armar_envio ante vendor alterado / wallet distinta
    falso.BackendReal = boom; monkeypatch.setitem(sys.modules, 'dup_backend_real', falso)
    with pytest.raises(SystemExit):
        E.main(['--sesion', '1', '--confirmo-dinero-real', '--out', os.path.join(base, 'ses1_t')])
    assert not os.path.exists(os.path.join(base, A.REGISTRO)) and A.acumulado_global(base) == dict(fills=0, gasto=0.0)            # nada bloqueado para siempre


# ---- (I3) orderID del servidor distinto del hash local
def test_oid_servidor_distinto_se_cancela_y_cuenta_como_nuestro(tmp_path):
    SRV = '0x' + 'ab' * 32
    def enviar(h):
        with be.ex.lock:
            be.ex.vivas.add(SRV)
        return dict(success=True, status='live', orderID=SRV, errorMsg='')
    en, be, ex, cr = armar(tmp_path, backend_kw=dict(enviar=enviar))
    inf = en.ejecutar({})
    assert inf['codigo_abort'] == 'A6' and SRV not in ex.vivas and inf['barrido_final']['vivas_nuestras'] == [] and inf['barrido_final']['ajenas'] == []
    assert any(r.get('k') == 'post' and r.get('oid_servidor') == SRV for r in en.led.filas)
    # si no se pudiera cancelar: sigue siendo NUESTRA (viva_al_final), no "ajena"
    en2, be2, ex2, cr2 = armar(tmp_path, nombre='ses2', backend_kw=dict(enviar=lambda h: (ex2.vivas.add(SRV), dict(success=True, status='live', orderID=SRV, errorMsg=''))[1], estado_term=False, cancel_ind_ok=False))
    inf2 = en2.ejecutar({}); assert SRV in inf2['barrido_final']['vivas_nuestras'] and SRV not in inf2['barrido_final']['ajenas'] and inf2['status'] == 'FAILED'


# ---- (I4) orden que nunca llego al exchange: cierre verificado (invalidada + NO_EXISTE + ausente de abiertas, >= 2 s)
def _intencion_sin_post(en, clave='s1-000:0', t_ns=1, oid='0xnever'):
    en.led.add('intencion', clave, 0, slot='s1-000', orden=0, coin='ETH', arm='PAR', oid_local=oid, t_ns=t_ns, seq=0)


def test_orden_que_nunca_llego_se_cierra_verificada_en_el_reinicio(tmp_path):
    en, be, ex, cr = armar(tmp_path); _intencion_sin_post(en); reabrir(cr)
    en2, be2, ex2, cr2 = armar(tmp_path, ex=ex); be2.estado = lambda oid: (None, 'NO_EXISTE')
    en2.arranque({})                                                      # el mensaje del review: antes quedaba atascado en A5 para siempre
    cerr = [r for r in en2.led.filas if r.get('k') == 'cerrada' and r['clave'] == 's1-000:0']
    assert en2.vivas == {} and cerr and cerr[0]['cerrada'] and cerr[0]['motivo'] == 'inexistente_nunca_llego' and en2.cont['quemados'] == 1
    assert be2.llamadas['cancelar_individual'] >= 1                      # se intento cancelar por oid (individual) antes de dar el cierre por bueno


def test_NO_EXISTE_exige_2s_desde_la_alta_y_ausencia_de_abiertas(tmp_path):
    en, be, ex, cr = armar(tmp_path); _intencion_sin_post(en, t_ns=en.now()); reabrir(cr)                        # alta hace 0 s
    en2, be2, ex2, cr2 = armar(tmp_path, ex=ex); be2.estado = lambda oid: (None, 'NO_EXISTE')
    with pytest.raises(D.Abort) as e:
        en2.arranque({})
    assert e.value.codigo == 'A5'                                         # demasiado pronto: get_order devuelve null los primeros ~1,4 s => NO es cierre
    en3, be3, ex3, cr3 = armar(tmp_path, nombre='ses3'); _intencion_sin_post(en3); reabrir(cr3)
    en4, be4, ex4, cr4 = armar(tmp_path, nombre='ses3', ex=ex3); be4.estado = lambda oid: (None, 'NO_EXISTE'); be4.abiertas_ini = ['0xnever']        # sigue en abiertas => no cerrada
    with pytest.raises(D.Abort) as e:
        en4.arranque({})
    assert e.value.codigo == 'A5'


# ---- (N1) Warning en la 1.a pierna: la 2.a tambien se registra
def test_warning_en_primera_pierna_registra_ambas(tmp_path):
    en, be, ex, cr = armar(tmp_path, cfg=cfg_par(), tkw=dict(a=dict(headers={'Poly-RateLimit-Warning': 'near'}), b=dict(headers={'Poly-RateLimit-Warning': 'near'})))
    inf = en.ejecutar({}); assert inf['codigo_abort'] == 'A1'
    d = [r for r in en.led.filas if r.get('k') == 'delete' and r.get('modo') == 'par']
    assert len(d) == 2 and {r['leg'] for r in d} == {'A', 'B'} and {r['slot'] for r in d} == {d[0]['slot']}
    en, be, ex, cr = armar(tmp_path, nombre='ses2', cfg=cfg_par(), tkw=dict(a=dict(headers={'Poly-RateLimit-Warning': 'near'})))
    inf = en.ejecutar({}); d = [r for r in en.led.filas if r.get('k') == 'delete' and r.get('modo') == 'par']; assert inf['codigo_abort'] == 'A1' and len(d) == 2


# ---- (N2) 2.o cierre de la misma orden: no pierde filas; fill mayor suma la diferencia
def test_segundo_cierre_no_pierde_filas_y_fill_mayor_suma_diferencia(tmp_path):
    en, be, ex, cr = armar(tmp_path); en.arranque({}); s = D.plan_sesion(en.cfg, 1)[0]; mk = be.mercado(s.coin, 0); oid, _t = en.coloca(s, 0, mk); clave = f'{s.id}:0'
    be.matched[oid] = 2.0; en.cierra_orden(oid, clave, s.id, None, topes=False)
    assert en.fills_ses == 1 and en.gasto_ses == pytest.approx(0.02)
    n1 = len([r for r in en.led.filas if r.get('k') == 'estado'])
    be.matched[oid] = 5.0; en.vivas[oid] = dict(clave=clave, slot=s.id, coin=s.coin); en.cierra_orden(oid, clave, s.id, 'limpia', topes=False)
    assert len([r for r in en.led.filas if r.get('k') == 'estado']) > n1 and sorted({r['pasada'] for r in en.led.filas if r.get('k') == 'cerrada'}) == [1, 2]
    assert en.fills_ses == 1 and en.gasto_ses == pytest.approx(0.05) and len([r for r in en.led.filas if r.get('k') == 'fill']) == 2
    en.vivas[oid] = dict(clave=clave, slot=s.id, coin=s.coin); en.cierra_orden(oid, clave, s.id, 'limpia', topes=False)         # mismo matched: ni fila nueva ni suma
    assert en.fills_ses == 1 and en.gasto_ses == pytest.approx(0.05) and len([r for r in en.led.filas if r.get('k') == 'fill']) == 2
    assert A.acumulado_global(str(tmp_path)) == dict(fills=1, gasto=0.05) and A.acumulado_global(str(tmp_path), excluir_dir=cr.dir) == dict(fills=0, gasto=0.0)        # por orden: max, no suma de filas
    reabrir(cr); en2, be2, ex2, cr2 = armar(tmp_path, ex=ex); assert en2.fills_ses == 1 and en2.gasto_ses == pytest.approx(0.05) and en2.pasada[clave] == 3


# ---- (N3) 429 del POST por texto o por respuesta
def test_A1_429_en_post_por_texto_y_por_respuesta(tmp_path):
    def enviar(h): raise RuntimeError('PolyApiException[status_code=429, error_message={"error": "Too Many Requests"}]')           # sin atributo status_code entero
    en, be, ex, cr = armar(tmp_path, backend_kw=dict(enviar=enviar)); inf = en.ejecutar({}); abort_de(inf, 'A1'); assert en.cont['http429'] == 1
    en, be, ex, cr = armar(tmp_path, nombre='ses2', backend_kw=dict(enviar=lambda h: dict(success=False, errorMsg='429 Too Many Requests', status='')))
    inf = en.ejecutar({}); assert inf['codigo_abort'] == 'A1' and en.sin_delete


# ---- (N4) lecturas se recalculan al pasar a limpia
def test_lecturas_se_recalculan_al_pasar_a_limpia(tmp_path):
    en, be, ex, cr = armar(tmp_path, backend_kw=dict(estado_term=False)); en.arranque({}); s = D.plan_sesion(en.cfg, 1)[0]; mk = be.mercado(s.coin, 0); oid, _t = en.coloca(s, 0, mk)
    n0 = be.llamadas['estado']
    with pytest.raises(D.Abort):
        en.cierra_orden(oid, f'{s.id}:0', s.id, 'invalidada', topes=False)
    assert be.llamadas['estado'] - n0 == 2 + 8 * 3                           # intento 0 (invalidada: 2 lecturas) + 3 reintentos ya como limpia (8 lecturas); antes: 2 x 4


# ---- (N5) SIM-L/KS
def test_exclusion_mutua_con_simil_vivo(tmp_path):
    import fcntl
    r = [str(tmp_path / n) for n in ('p1b_lanza.lock', 'p1b_paquete.lock', 'siml_vivo.lock')]
    fd = os.open(r[2], os.O_RDWR | os.O_CREAT, 0o600); fcntl.flock(fd, fcntl.LOCK_SH | fcntl.LOCK_NB)                 # SIM-L toma el lock COMPARTIDO
    fds, mot = D.exclusion_mutua(lambda: [], rutas=tuple(r)); assert fds is None and any('siml_vivo' in m for m in mot)
    os.close(fd); fds, mot = D.exclusion_mutua(lambda: [], rutas=tuple(r)); assert mot == [] and len(fds) == 3
    fd2 = os.open(r[2], os.O_RDWR); 
    with pytest.raises(OSError):
        fcntl.flock(fd2, fcntl.LOCK_SH | fcntl.LOCK_NB)                      # mientras corremos, SIM-L/P1b NO pueden marcarse vivos
    os.close(fd2); C.liberar_locks(fds)


# ---- (N6) saldo al reanudar suma el gasto de OTRAS sesiones desde el primer arranque
def test_saldo_suma_gasto_de_otras_sesiones_desde_el_primer_arranque(tmp_path):
    en, be, ex, cr = armar(tmp_path); en.arranque({}); assert en.saldo0 == 19.59; reabrir(cr)
    en2, be2, ex2, cr2 = armar(tmp_path, ex=ex, previos=dict(fills=1, gasto=0.05), backend_kw=dict(saldo=19.54))          # otra sesion gasto 0,05 DESPUES del primer arranque
    en2.arranque({}); assert en2.saldo0 == 19.59 and en2.chequea_saldo() == 19.54                    # periodico: tampoco falla (antes: esperado solo contaba esta sesion)
    reabrir(cr2)
    en3, be3, ex3, cr3 = armar(tmp_path, ex=ex, previos=dict(fills=1, gasto=0.05), backend_kw=dict(saldo=19.45))
    with pytest.raises(D.Abort) as e:
        en3.arranque({})
    assert e.value.codigo == 'A7'


# ================================================================== RE-REVIEW 3 (4-Dic): 4 IMPORTANT + 3 nits
def secuencial(fa, fb, join_s=3.0):
    ra = fa(); time.sleep(0.02); return ra, fb()                              # skew >= 20 ms entre piernas


# ---- (I1) tras A1 por Warning o 429 de reintento, el reinicio no reintenta DELETE ni se reanuda
def test_tras_A1_por_warning_el_reinicio_usa_sin_delete_y_no_reanuda(tmp_path):
    hdr = {'Poly-RateLimit-Warning': 'near'}
    en, be, ex, cr = armar(tmp_path, cfg=cfg_par(), backend_kw=dict(estado_term=False, cancel_ind_ok=False), tkw=dict(a=dict(headers=hdr), b=dict(headers=hdr)))
    inf = en.ejecutar({}); assert inf['codigo_abort'] == 'A1' and en.cont['http429'] == 0; cr.cerrar()
    en2, be2, ex2, cr2 = armar(tmp_path, cfg=cfg_par(), ex=ex, backend_kw=dict(estado_term=False, cancel_ind_ok=False))
    assert en2.cont['rl_warning'] >= 2 and en2.sin_delete is True                       # derivado del ledger (Warning + fila abort A1), no solo de http429
    inf2 = en2.ejecutar({})
    assert be2.llamadas['colocar'] == 0 and be2.llamadas['cancelar_individual'] <= 3 and inf2['status'] in ('BLOCKED', 'FAILED')       # 1 DELETE por orden y pasada (reconciliacion + barrido: 3; sin sin_delete serian 9)


def test_retry_429_guarda_status_y_se_reconstruye(tmp_path):
    err = "PolyApiException: status=429 {'error': 'Too Many Requests'}"
    en, be, ex, cr = armar(tmp_path, backend_kw=dict(estado_term=False, cancel_ind_err=err)); en.ejecutar({})
    rr = [r for r in en.led.filas if r.get('k') == 'delete' and r.get('modo') == 'retry']; assert rr and all(r['status'] == 429 for r in rr)
    c, _s = E.contadores_desde_ledger(en.led.filas, 5.0); assert c['http429'] >= 1 and c['retry_delete'] == len(rr)
    c2, _s = E.contadores_desde_ledger([dict(k='delete', modo='retry', err=err, clave='x'), dict(k='delete', modo='retry', err='boom', clave='y')], 5.0); assert c2['http429'] == 1       # tambien filas antiguas sin status


# ---- (I2) 429 / invariante antes del chequeo de skew
def test_429_con_skew_malo_sale_como_A1_y_con_sin_delete(tmp_path):
    f429 = lambda oid: (429, {'error': 'x'})
    en, be, ex, cr = armar(tmp_path, cfg=cfg_par(pares_skew_malos_max=0), tkw=dict(a=dict(modo=f429), b=dict(modo=f429))); en.par = secuencial
    inf = en.ejecutar({}); assert inf['codigo_abort'] == 'A1' and en.sin_delete is True and en.cont['pares_skew_malos'] == 0
    pv, ex2, cr2 = previa(tmp_path, cfg=P.CfgPrevia(n_par=4, n_ctrl=0, slot_s=0.0, pares_skew_malos_max=0), tkw=dict(a=dict(modo=f429), b=dict(modo=f429))); pv.par = secuencial
    assert pv.ejecutar({})['codigo_abort'] == 'P1'                                       # no P5
    # sin 429, el skew malo sigue abortando (A7 / P5)
    en, be, ex, cr = armar(tmp_path, nombre='ses2', cfg=cfg_par(pares_skew_malos_max=0)); en.par = secuencial; assert en.ejecutar({})['codigo_abort'] == 'A7'
    pv, ex3, cr3 = previa(tmp_path, nombre='p2', cfg=P.CfgPrevia(n_par=4, n_ctrl=0, slot_s=0.0, pares_skew_malos_max=0)); pv.par = secuencial; assert pv.ejecutar({})['codigo_abort'] == 'P5'


# ---- (I3) abiertas_todas ilegible al final
def test_abiertas_ilegibles_al_final_es_FAILED_A5(tmp_path):
    en, be, ex, cr = armar(tmp_path); orig = be.abiertas_todas; ev = []; ol = en.lim.esperar
    def ab():
        ev.append('ab')
        return None if be.llamadas['abiertas'] >= 2 else orig()
    be.abiertas_todas = ab; en.lim.esperar = lambda *a, **k: (ev.append('lim'), ol(*a, **k))[1]
    inf = en.ejecutar({})
    assert inf['status'] == 'FAILED' and inf['codigo_abort'] == 'A5' and inf['barrido_final']['abiertas_legibles'] is False and 'NO verificadas' in inf['motivo']
    assert ev[-2:] == ['lim', 'ab'] and any(r.get('k') == 'abort' and r['codigo'] == 'A5' for r in en.led.filas)


# ---- (I4) 'inexistente_nunca_llego' exige saldo coherente y compara ids sin mayusculas
def test_nunca_llego_exige_saldo_coherente(tmp_path):
    en, be, ex, cr = armar(tmp_path); en.arranque({}); _intencion_sin_post(en); reabrir(cr)
    en2, be2, ex2, cr2 = armar(tmp_path, ex=ex, backend_kw=dict(saldo=19.54)); be2.estado = lambda oid: (None, 'NO_EXISTE')              # el saldo cayo 0,05 sin fill en el ledger: pudo rellenarse
    with pytest.raises(D.Abort) as e:
        en2.arranque({})
    assert e.value.codigo == 'A5'
    reabrir(cr2)
    en3, be3, ex3, cr3 = armar(tmp_path, ex=ex, backend_kw=dict(saldo=19.59)); be3.estado = lambda oid: (None, 'NO_EXISTE'); en3.arranque({})         # saldo intacto => cierre verificado
    assert en3.vivas == {} and any(r.get('motivo') == 'inexistente_nunca_llego' for r in en3.led.filas if r.get('k') == 'cerrada')


def test_ids_se_comparan_sin_mayusculas(tmp_path):
    oid = '0xabcdef0123'
    en, be, ex, cr = armar(tmp_path); _intencion_sin_post(en, oid=oid); reabrir(cr)
    en2, be2, ex2, cr2 = armar(tmp_path, ex=ex, backend_kw=dict(abiertas_ini=['0XABCDEF0123'])); be2.estado = lambda o: (None, 'NO_EXISTE')       # sigue abierta (otra capitalizacion) => NO cerrada
    with pytest.raises(D.Abort) as e:
        en2.arranque({})
    assert e.value.codigo == 'A5'
    en3, be3, ex3, cr3 = armar(tmp_path, nombre='ses3', backend_kw=dict(abiertas_ini=['0XABCDEF0123'])); _intencion_sin_post(en3, oid=oid)
    en3.vivas[oid] = dict(clave='s1-000:0', slot='s1-000', coin='ETH'); fin = en3.barrido()
    assert fin['vivas_nuestras'] == ['0XABCDEF0123'] and fin['ajenas'] == []                                                                  # nuestra aunque cambie la capitalizacion


# ---- nits
def test_slots_cerrados_no_duermen_y_max_minutos_cuenta_desde_el_primer_arranque(tmp_path):
    cfg = cfg_pequena(slot_s=5.0)
    en, be, ex, cr = armar(tmp_path, cfg=cfg); en.ejecutar({}); cr.cerrar()
    en2, be2, ex2, cr2 = armar(tmp_path, cfg=cfg, ex=ex); dorm = []; en2.dormir = lambda s_: dorm.append(s_); en2.lim.dormir = lambda s_: None; inf2 = en2.ejecutar({})
    assert be2.llamadas['colocar'] == 0 and not [d for d in dorm if d >= 4.0]                  # ningun slot cerrado consume su slot_s
    en3, be3, ex3, cr3 = armar(tmp_path, nombre='ses3', cfg=cfg); en3.arranque({}); en3.slot(D.plan_sesion(cfg, 1)[0]); reabrir(cr3)
    en4, be4, ex4, cr4 = armar(tmp_path, nombre='ses3', cfg=cfg, ex=ex3); real = en4.now; en4.now = lambda: real() + int((cfg.max_minutos + 1) * 60e9)      # han pasado > max_minutos desde el PRIMER arranque
    inf4 = en4.ejecutar({}); assert inf4['codigo_abort'] == 'LIM' and inf4['status'] == 'PARTIAL'


def test_sesion_inicio_numerada_por_arranque(tmp_path):
    en, be, ex, cr = armar(tmp_path); en.arranque({}); reabrir(cr)
    en2, be2, ex2, cr2 = armar(tmp_path, ex=ex); en2.arranque({})
    ini = [r for r in en2.led.filas if r.get('k') == 'sesion_inicio']; assert [r['seq'] for r in ini] == [1, 2] and len({r['eid'] for r in ini}) == 2 and en2.saldo0 == ini[0]['saldo0']


def test_previa_warning_en_primera_pierna_registra_ambas_y_no_se_reanuda(tmp_path):
    hdr = {'Poly-RateLimit-Warning': 'x'}
    pv, ex, cr = previa(tmp_path, cfg=P.CfgPrevia(n_par=4, n_ctrl=0, slot_s=0.0), tkw=dict(a=dict(headers=hdr))); inf = pv.ejecutar({})
    d = [r for r in pv.led.filas if r.get('k') == 'delete']; assert inf['codigo_abort'] == 'P1' and len(d) == 2 and {r['leg'] for r in d} == {'A', 'B'}
    assert any(r.get('k') == 'abort' and r['codigo'] == 'P1' for r in pv.led.filas); cr.cerrar()
    cr2 = D.Corrida(cr.dir, 'prev', dict(run_id='R1'), {}, 'sha', stdout=False); ex2 = Exchange()
    pv2 = P.Previa(P.CfgPrevia(n_par=4, n_ctrl=0, slot_s=0.0), lambda *a: {}, *transportes(ex2), cr2, 'R1', dormir=lambda s: None, entorno_fn=ENTORNO_OK)
    assert pv2.cont['rl_warning'] >= 1; inf2 = pv2.ejecutar({})
    assert inf2['status'] == 'BLOCKED' and inf2['codigo_abort'] == 'P1' and ex2.reqs == []              # ni una peticion (ni GET /time)
    # 429 en una run previa => tampoco; sin 429 (p.ej. entorno bloqueado) se reanuda
    pv3, ex3, cr3 = previa(tmp_path, nombre='p3', entorno=lambda: ['carga']); assert pv3.ejecutar({})['status'] == 'BLOCKED'; cr3.cerrar()
    cr4 = D.Corrida(cr3.dir, 'prev', dict(run_id='R1'), {}, 'sha', stdout=False)
    pv4 = P.Previa(P.CfgPrevia(n_par=4, n_ctrl=8, slot_s=0.0), lambda *a: {}, *transportes(ex3), cr4, 'R1', dormir=lambda s: None, entorno_fn=ENTORNO_OK); assert pv4.ejecutar({})['status'] == 'COMPLETE'


def test_sin_delete_se_deriva_solo_del_ledger_sin_manifiesto_fallido(tmp_path):
    en, be, ex, cr = armar(tmp_path); en.led.add('abort', 'run', 1, codigo='A1', motivo='Warning', status='FAILED', t_ns=1, seq=1); reabrir(cr)      # murio sin manifiesto FAILED (RUNNING)
    en2, be2, ex2, cr2 = armar(tmp_path, ex=ex); assert en2.sin_delete is True and (en2.cr.prev_manifest or {}).get('status') == 'RUNNING'
    en3, be3, ex3, cr3 = armar(tmp_path, nombre='ses3'); en3.led.add('delete', 's1-000:0', 0, modo='par', clase='limpia', rl={'poly-ratelimit-warning': 'x'}, slot='s1-000', leg='A', skew_ms=0.1, t_ns=1, seq=0); reabrir(cr3)
    en4, be4, ex4, cr4 = armar(tmp_path, nombre='ses3', ex=ex3); assert en4.cont['rl_warning'] == 1 and en4.sin_delete is True
    en5, be5, ex5, cr5 = armar(tmp_path, nombre='ses5'); assert en5.sin_delete is False


# ================================================================== 4.a REVISION: un 429 en CUALQUIER pierna gana a invariante/auth/otra de la otra
def test_429_en_segunda_pierna_gana_a_503_invariante_o_auth_en_la_primera(tmp_path):
    s503 = dict(leg='A', clase='otra', status=503, cuerpo_txt='bad gateway'); sinv = dict(leg='A', clase='limpia', status=200, invariante='peer raro'); sauth = dict(leg='A', clase='auth', status=401)
    s429 = dict(leg='B', clase='http429', status=429, rl={})
    for primera in (s503, sinv, sauth):
        for orden in ((primera, s429), (s429, primera)):                       # PAR/DOBLE: la 429 puede ser la 1.a o la 2.a pierna
            en, be, ex, cr = armar(tmp_path, nombre=f'e{id(orden)}')
            with pytest.raises(D.Abort) as e:
                en._evalua(None, list(orden))
            assert e.value.codigo == 'A1' and en.sin_delete is True and en.cont['http429'] == 1
            pv, ex2, cr2 = previa(tmp_path, nombre=f'p{id(orden)}')
            with pytest.raises(D.Abort) as e:
                pv._evalua(list(orden))
            assert e.value.codigo == 'P1' and pv.cont['http429'] == 1
    # sin 429 se conserva el orden anterior: invariante > auth > otra
    en, be, ex, cr = armar(tmp_path, nombre='sin429')
    for rs, cod in (([s503], 'A6'), ([sinv, s503], 'INV'), ([sauth], 'A6')):
        with pytest.raises(D.Abort) as e:
            en._evalua(None, rs)
        assert e.value.codigo == cod and en.sin_delete is False


def test_503_y_429_integrado_en_PAR_y_DOBLE(tmp_path):
    f503 = lambda oid: (503, 'bad gateway'); f429 = lambda oid: (429, {'error': 'x'})
    for nombre, kw in (('par', dict(n_par_total=2, n_doble_total=0, n_ctrl_total=0)), ('doble', dict(n_par_total=0, n_doble_total=2, n_ctrl_total=0))):
        for k, (ta, tb) in enumerate(((f503, f429), (f429, f503))):
            en, be, ex, cr = armar(tmp_path, nombre=f'{nombre}{k}', cfg=cfg_pequena(**kw), tkw=dict(a=dict(modo=ta), b=dict(modo=tb)))
            inf = en.ejecutar({}); assert inf['codigo_abort'] == 'A1' and en.sin_delete is True and en.cont['http429'] >= 1, (nombre, k, inf['codigo_abort'])
            assert be.llamadas['cancelar_individual'] <= 2                      # sin_delete activo en el barrido: 1 DELETE por orden (no 3)
    pv, ex, cr = previa(tmp_path, nombre='pp', cfg=P.CfgPrevia(n_par=4, n_ctrl=0, slot_s=0.0), tkw=dict(a=dict(modo=f503), b=dict(modo=f429)))
    assert pv.ejecutar({})['codigo_abort'] == 'P1'


# ================================================================== 4-Dic: sesion 1 real abortada A7 'sin_suscripcion' = interprete sin `websockets` (NO era V1/V2)
def test_dependencias_faltantes_y_aislamiento_exige_interprete_con_websockets(monkeypatch):
    sin_ws = lambda m: None if m == 'websockets' else object()
    assert D.dependencias_faltantes(sin_ws) == ['websockets'] and D.dependencias_faltantes(lambda m: object()) == []
    assert D.dependencias_faltantes(lambda m: (_ for _ in ()).throw(ValueError('x'))) == list(D.DEPENDENCIAS_REAL)          # error al buscar = faltan (fail-closed)
    fl, pa = types.SimpleNamespace(isolated=1, optimize=0), ['/usr/lib/python3']
    with pytest.raises(SystemExit) as e:
        D.exigir_aislamiento(find_spec=sin_ws, flags=fl, path=pa)
    assert 'websockets' in str(e.value) and D.PY_REAL in str(e.value) and 'NO envio' in str(e.value)
    D.exigir_aislamiento(find_spec=lambda m: object(), flags=fl, path=pa)                # con todo presente pasa
    with pytest.raises(SystemExit):
        D.exigir_aislamiento(find_spec=lambda m: object(), flags=types.SimpleNamespace(isolated=0, optimize=0), path=pa)
    assert D.PY_REAL == '/root/polymarket-research/.venv/bin/python' and D.PY_REAL in E.construir_parser().format_help() + D.PY_REAL


def test_gate_sin_suscripcion_aborta_A7_con_motivo_e_interprete(tmp_path):
    en, be, ex, cr = armar(tmp_path, backend_kw=dict(preparar_ok=False)); be.ultimo_motivo_gate = 'sin_suscripcion'
    inf = en.ejecutar({})
    assert inf['codigo_abort'] == 'A7' and 'motivo gate: sin_suscripcion' in inf['motivo'] and sys.executable in inf['motivo'] and be.llamadas['colocar'] == 0 and ex.posts == 0
    assert D.PY_REAL in inf['reproduccion'] and 'python3 -I' not in inf['reproduccion']


def test_coins_subconjunto_solo_ETH(monkeypatch, capsys):
    c = D.CfgDup(coins=('ETH',)); p = D.plan_sesion(c, 1)
    assert {x.coin for x in p} == {'ETH'} and sum(x.n_ordenes for x in p) == sum(x.n_ordenes for x in D.plan_sesion(D.CfgDup(), 1)) // 3 and c.sha() != D.CfgDup().sha()
    monkeypatch.setattr(D, 'verificar_firma', OK_FIRMA); monkeypatch.setattr(D, 'resolver_ips', lambda h, f: [IP_A, IP_B] if f == 'v4' else [IP_6])
    assert E.main(['--sesion', '1', '--coins', 'eth']) == 0
    j = json.loads(capsys.readouterr().out); assert j['modo'] == 'SECO' and j['plan_slots'] == len(p) and j['cfg_sha'] == c.sha()
    with pytest.raises(SystemExit):
        E.main(['--sesion', '1', '--coins', 'BTC'])


# ---- 4-Dic (gate de integridad): A5 por SLOT, lag de CPU/carga por slot, umbral de arranque load5/nproc <= 1,5
def test_A5_cuenta_por_slot_no_por_peticion(tmp_path):
    en, be, ex, cr = armar(tmp_path)
    for i in range(30):                                                 # 30 slots limpios (2 patas) + UN slot con las dos patas en sin_respuesta (stall comun)
        en.led.add('delete', f's1-{i:03d}:0', 0, modo='par', clase='limpia', slot=f's1-{i:03d}', leg='A', skew_ms=0.5, t_ns=1, seq=0)
        en.led.add('delete', f's1-{i:03d}:1', 0, modo='par', clase=('sin_respuesta' if i == 27 else 'limpia'), slot=f's1-{i:03d}', leg='B', skew_ms=0.5, t_ns=1, seq=0)
    en.led.add('delete', 's1-027:0', 1, modo='par', clase='sin_respuesta', slot='s1-027', leg='A', skew_ms=0.5, t_ns=1, seq=1)
    assert D.slots_a5(en.led.filas) == (1, 30)                          # 2 patas del mismo slot = 1 evento; denominador = slots con DELETE
    en.cont['sin_respuesta'] = 2
    with pytest.raises(D.Abort) as e:
        en.chequea_tasas()
    assert e.value.codigo == 'A5' and '1/30 slots' in e.value.motivo   # 1/30 = 3,3 % > 2 % con n >= min_den (umbral sin tocar)
    assert en.cont['a5_slots_sin_respuesta'] == 1 and en.cont['a5_slots_con_delete'] == 30


def test_A5_slots_ignora_retry_pero_cuenta_sin_envio_como_fallo():
    f = [dict(k='delete', modo='retry', clase='sin_respuesta', slot='s1'), dict(k='delete', modo='par', clase='sin_respuesta', slot='s2', sin_envio=True), dict(k='delete', modo='par', clase='limpia', slot='s3'),
         dict(k='slot_cerrado', slot='s3'), dict(k='delete', modo='par', clase='sin_respuesta', slot=None)]
    assert D.slots_a5(f) == (1, 2)                                      # sin_envio + sin_respuesta = fallo del slot s2 (barrera rota); retry y fila sin slot no cuentan


def test_A5_no_es_fail_open_con_la_barrera_rota_en_cada_slot(tmp_path):
    en, be, ex, cr = armar(tmp_path)
    for i in range(3):                                                  # barrera rota en 3 slots (2 patas cada uno): sin_envio=True, clase sin_respuesta
        for leg in 'AB':
            en.led.add('delete', f's1-00{i}:{leg}', 0, modo='par', clase='sin_respuesta', sin_envio=True, slot=f's1-00{i}', leg=leg, t_ns=1, seq=0)
    assert D.slots_a5(en.led.filas) == (3, 3)
    with pytest.raises(D.Abort) as e:
        en.chequea_tasas()
    assert e.value.codigo == 'A5'


def test_A5_abs_min_tambien_por_peticion_dos_patas_de_un_slot_abortan_como_antes(tmp_path):
    en, be, ex, cr = armar(tmp_path)
    en.cont['sin_respuesta'] = 2
    en.chequea_tasas()                                                  # 2 peticiones (< abs_min 3): sigue
    en.cont['sin_respuesta'] = 3                                        # p.ej. 2 patas de un slot + 1 de otro, aunque solo sean 2 slots
    with pytest.raises(D.Abort) as e:
        en.chequea_tasas()
    assert e.value.codigo == 'A5'


def test_sonda_carga_mide_y_no_decide():
    r = D.sonda_carga(dormir_s=0.0, mono=iter([1.0, 1.0042]).__next__, dormir=lambda s: None, loadavg=lambda: (1.0, 2.0, 3.0), nproc=4)
    assert abs(r['lag_ms'] - 4.2) < 1e-6 and r['load5'] == 2.0 and r['load5_por_nucleo'] == 0.5 and r['nproc'] == 4 and 'steal_ticks' in r


def test_slot_registra_carga_pre_post_en_ledger(tmp_path):
    n = [0]
    def sonda():
        n[0] += 1
        return dict(lag_ms=float(n[0]), load5=1.0, nproc=8)
    en, be, ex, cr = armar(tmp_path)
    en.sonda_fn = sonda
    en.ejecutar({})
    filas = [r for r in en.led.filas if r.get('k') == 'slot_carga']
    cerr = [r for r in en.led.filas if r.get('k') == 'slot_cerrado' and r.get('motivo') != 'sin_mercado']
    assert filas and len(filas) == len({r['clave'] for r in filas}) and len(filas) <= len(cerr) + 1
    assert all(r['pre']['lag_ms'] < r['post']['lag_ms'] for r in filas)


def test_sonda_que_falla_no_tumba_el_slot(tmp_path):
    en, be, ex, cr = armar(tmp_path)
    en.sonda_fn = lambda: 1 / 0
    assert en._sonda() == dict(error='ZeroDivisionError')


import datetime as _dt
import subprocess

AQUI_DUP = os.path.dirname(os.path.abspath(__file__))


def test_carga_inicio_ok_instantaneo():
    cfg = D.CfgDup()
    assert D.carga_inicio_ok(cfg, lambda: (12.0, 8)) == (True, None)          # 1,5 exacto = ok
    ok, mot = D.carga_inicio_ok(cfg, lambda: (16.0, 8)); assert not ok and 'carga 16.0/8' in mot
    ok, mot = D.carga_inicio_ok(cfg, lambda: (_ for _ in ()).throw(OSError())); assert not ok and 'ilegible' in mot


def test_franja_prohibida_06_0915():
    cfg = D.CfgDup()
    f = lambda h, m: D.en_franja_prohibida(cfg, _dt.datetime(2026, 12, 4, h, m, tzinfo=_dt.timezone.utc))      # noqa: E731
    assert not f(5, 59) and f(6, 0) and f(9, 14) and not f(9, 15) and not f(12, 0)


def test_puerta_de_carga_va_tras_reconciliar_y_justo_antes_del_bucle_de_slots_y_solo_con_entorno_real(tmp_path):
    en, be, ex, cr = armar(tmp_path)
    orden = []
    orec = en.reconcilia_reinicio
    en.reconcilia_reinicio = lambda ab: (orden.append('reconcilia'), orec(ab))[1]
    oef = en.eficiencia_fn
    en.eficiencia_fn = lambda: (orden.append('eficiencia'), oef())[1]
    def puerta():
        orden.append('puerta')
        raise D.Abort('A7', 'puerta de carga: simulada', 'BLOCKED')
    en.puerta_carga = puerta
    inf = en.ejecutar({})
    assert orden == ['reconcilia', 'eficiencia', 'puerta'] and inf['status'] == 'BLOCKED' and be.llamadas['colocar'] == 0     # reconcilia SIEMPRE antes; la puerta, tras eficiencia/plan y antes de colocar nada
    en2, *_ = armar(tmp_path / 'b')
    assert en2._entorno_real is False
    en2.puerta_carga()                                                    # entorno inyectado: ni mide ni escribe
    assert not [r for r in en2.led.filas if r.get('k') == 'puerta_carga']


def test_puerta_de_carga_incumplida_es_BLOCKED_instantanea_y_queda_en_ledger(tmp_path, monkeypatch):
    en, be, ex, cr = armar(tmp_path)
    en._entorno_real = True
    monkeypatch.setattr(os, 'getloadavg', lambda: (16.0, 16.0, 16.0))
    en.dormir = lambda s: (_ for _ in ()).throw(AssertionError('no debe esperar dentro del proceso'))
    with pytest.raises(D.Abort) as e:
        en.puerta_carga()
    assert e.value.codigo == 'A7' and e.value.status == 'BLOCKED' and 'puerta de carga' in e.value.motivo
    assert [r for r in en.led.filas if r.get('k') == 'puerta_carga' and r.get('ok') is False]
    monkeypatch.setattr(os, 'getloadavg', lambda: (6.0, 6.0, 6.0)); monkeypatch.setattr(os, 'cpu_count', lambda: 8)
    en.puerta_carga()


def test_slot_no_arranca_en_franja_06_0915_termina_PARTIAL(tmp_path):
    en, be, ex, cr = armar(tmp_path)
    en.now = lambda: int(_dt.datetime(2026, 12, 4, 7, 0, tzinfo=_dt.timezone.utc).timestamp() * 1e9)
    inf = en.ejecutar({})
    assert inf['status'] == 'PARTIAL' and inf['codigo_abort'] == 'LIM' and be.llamadas['colocar'] == 0


def test_A5_conserva_la_proporcion_por_peticion_2_de_12_slots(tmp_path):
    en, be, ex, cr = armar(tmp_path)
    for i in range(12):                                                  # 12 slots x 2 patas = 24 peticiones; 2 slots con UNA pata sin respuesta
        for leg, cl in (('A', 'sin_respuesta' if i in (3, 8) else 'limpia'), ('B', 'limpia')):
            en.led.add('delete', f's1-{i:03d}:{leg}', 0, modo='par', clase=cl, slot=f's1-{i:03d}', leg=leg, skew_ms=0.5, t_ns=1, seq=0)
    assert D.slots_a5(en.led.filas) == (2, 12)                           # por slot: 2 < abs_min y 12 < min_den: NO salta
    en.cont['sin_respuesta'], en.cont['delete_total'] = 2, 24             # por peticion: n >= 20 y 2/24 = 8 % > 2 %: SALTA (antes del cambio ya abortaba)
    with pytest.raises(D.Abort) as e:
        en.chequea_tasas()
    assert e.value.codigo == 'A5' and '2/24 peticiones' in e.value.motivo


def _lanza(tmp_path, ahora_utc, load5, nproc=8, extra=None, sondeo='0.05'):
    la = tmp_path / 'loadavg'; la.write_text(f'{load5} {load5} {load5} 1/100 1\n')
    ep = int(_dt.datetime(2026, 12, 4, *ahora_utc, tzinfo=_dt.timezone.utc).timestamp())
    env = dict(os.environ, DUP_SECO='1', DUP_CONFIRMO_DINERO_REAL='1', DUP_LOADAVG=str(la), DUP_NOW_EPOCH=str(ep), DUP_NPROC=str(nproc), DUP_SONDEO_S=sondeo, DUP_ESPERA_MAX_S='1', **(extra or {}))
    out = tmp_path / 'out'
    return subprocess.run(['bash', os.path.join(AQUI_DUP, 'dup_lanza_espera_carga.sh'), '1', str(out)], env=env, capture_output=True, text=True, timeout=30), out


def test_lanzador_en_seco_hace_exec_con_choom_sin_nice_y_el_pid_es_el_del_proceso(tmp_path):
    r, out = _lanza(tmp_path, (12, 20), 10.0)                             # 1,25 <= 1,5, minuto 20, 12:20+90 min no toca 06-09:15
    assert r.returncode == 0
    linea = (out / 'run.out').read_text()                                 # en seco el exec es de un echo: su salida va a run.out
    assert 'ARRANCARIA' in linea and 'choom -n -500 --' in linea and 'nice' not in linea and '-I dup_ensayo_real.py --sesion 1 --confirmo-dinero-real --out' in linea
    pid = linea.split('pid=')[1].split(':')[0]
    assert (out / 'lanza.pid').read_text().strip() == pid                 # echo $$ ANTES del exec: mismo PID que el proceso lanzado
    assert (out / 'lanza.lock').exists()


def test_lanzador_no_arranca_si_carga_minuto_franja_o_load5_ilegible(tmp_path):
    for ahora, load, txt in (((12, 20), 16.0, 'carga'), ((12, 5), 1.0, 'minuto 5'), ((12, 45), 1.0, 'minuto 45'), ((5, 20), 1.0, '06:00-09:15Z'), ((7, 20), 1.0, '06:00-09:15Z'), ((4, 35), 1.0, '06:00-09:15Z'),
                             ((12, 20), 'abc', 'ilegible'), ((12, 20), '-1', 'ilegible')):
        r, out = _lanza(tmp_path, ahora, load)
        assert r.returncode == 3 and txt in r.stdout and not (out / 'run.out').exists(), (ahora, load, r.stdout)     # tope de espera agotado: no arranca nada
    assert _lanza(tmp_path, (9, 20), 1.0)[0].returncode == 0 and _lanza(tmp_path, (23, 30), 1.0)[0].returncode == 0     # 09:20+90 min y 23:30+90 min (cruza medianoche) quedan fuera de la franja


def test_lanzador_flock_impide_un_segundo_lanzador_sobre_el_mismo_out(tmp_path):
    import fcntl
    (tmp_path / 'out').mkdir()
    with open(tmp_path / 'out' / 'lanza.lock', 'w') as f:
        fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        r, out = _lanza(tmp_path, (12, 20), 1.0)
    assert r.returncode == 6 and 'otro lanzador' in r.stdout


def test_lanzador_exige_confirmacion_de_dinero_real_y_es_minimo(tmp_path):
    env = {k: v for k, v in os.environ.items() if k != 'DUP_CONFIRMO_DINERO_REAL'}
    r = subprocess.run(['bash', os.path.join(AQUI_DUP, 'dup_lanza_espera_carga.sh'), '1', str(tmp_path / 'o')], env=env, capture_output=True, text=True, timeout=30)
    assert r.returncode == 2
    t = [ln for ln in open(os.path.join(AQUI_DUP, 'dup_lanza_espera_carga.sh')).read().splitlines() if not ln.lstrip().startswith('#')]
    c = '\n'.join(t)
    assert 'exec "${CMD[@]}"' in c and 'choom -n -500 --' in c and 'trap' not in c and 'nice' not in c and 'hijo' not in c and 'rm -f' not in c and 'pkill' not in c and 'pgrep' not in c


def test_slot_pre_antes_de_coloca_post_tras_limpieza_con_marca_de_lag_y_tardio(tmp_path):
    import dataclasses
    ev = []
    n = [0]
    def sonda():
        n[0] += 1
        ev.append('sonda')
        return dict(lag_ms=(50.0 if n[0] == 2 else 1.0), load5=1.0, nproc=8)
    en, be, ex, cr = armar(tmp_path)
    en.sonda_fn = sonda
    oc, ob = en.coloca, en.borra
    en.coloca = lambda *a, **k: (ev.append('coloca'), oc(*a, **k))[1]
    en.borra = lambda *a, **k: (ev.append('borra'), ob(*a, **k))[1]
    en.cfg = dataclasses.replace(en.cfg, delete_tardio_tol_ms=-1e9)       # fuerza dele_tardio (el hold simulado no espera de verdad)
    en.ejecutar({})
    assert ev[0] == 'sonda' and ev[1] == 'coloca'                           # la 1.a muestra va ANTES de colocar ninguna orden
    assert ev.index('borra') < len(ev) - 1 and ev[ev.index('borra') + 1:].count('sonda') >= 1 and ev[ev.index('borra') - 1] != 'sonda'     # la 2.a, tras borrar/limpiar; nada entre el hold y borrar
    f = [r for r in en.led.filas if r.get('k') == 'slot_carga'][0]
    assert f['invalido_lag'] is True and f['lag_max_ms'] == 50.0 and f['dele_tardio'] is True and 'tarde_ms' in f      # solo marca; A5 no cambia


import signal as _sg


@pytest.mark.parametrize("senal", [_sg.SIGTERM, _sg.SIGHUP, _sg.SIGINT])
def test_senal_a_mitad_del_hold_hace_barrido_y_deja_0_vivas(tmp_path, senal):
    en, be, ex, cr = armar(tmp_path)
    previos = en.instala_handlers()
    try:
        od = en.dormir
        def dormir(s):
            if ex.vivas and not en._parando:                              # con ordenes vivas (mitad del hold): el handler solo pone la bandera
                os.kill(os.getpid(), senal); time.sleep(0.05)
                assert en._parando                                         # NO lanzo nada dentro del handler
            return od(s)
        en.dormir = dormir
        inf = en.ejecutar({})
    finally:
        for s, h in previos.items():
            _sg.signal(s, h)
    assert inf['codigo_abort'] == 'SIG' and inf['status'] == 'PARTIAL' and 'senal' in (inf['motivo'] or '') and ex.vivas == set()     # parada limpia: barrido 0 vivas, PARTIAL reanudable (no EXC)
    assert os.path.exists(cr.P('informe_final.json'))
    assert 'SIG' not in en.FATALES and [r for r in en.led.filas if r.get('k') == 'abort' and r.get('codigo') == 'SIG' and r.get('status') == 'PARTIAL']
    en.chequea_reanudacion()                                              # no la bloquea: SIG no es fatal


def test_senal_con_vivas_tras_el_barrido_se_vuelve_EXC_fatal(tmp_path):
    en, be, ex, cr = armar(tmp_path)
    previos = en.instala_handlers()
    try:
        od = en.dormir
        def dormir(s):
            if ex.vivas and not en._parando:
                os.kill(os.getpid(), _sg.SIGTERM); time.sleep(0.05)
            return od(s)
        en.dormir = dormir
        en.barrido = lambda: dict(abiertas_legibles=True, vivas_nuestras=['x'], errores=[], abiertas=[])
        inf = en.ejecutar({})
    finally:
        for s, h in previos.items():
            _sg.signal(s, h)
    assert inf['codigo_abort'] == 'EXC' and inf['status'] == 'FAILED'


def test_senal_durante_el_barrido_no_lo_interrumpe_y_el_informe_se_escribe(tmp_path):
    en, be, ex, cr = armar(tmp_path)
    previos = en.instala_handlers()
    try:
        ob = en.barrido
        def barrido():
            os.kill(os.getpid(), _sg.SIGTERM); time.sleep(0.05)            # bloqueada por sigmask: queda pendiente, no interrumpe
            return ob()
        en.barrido = barrido
        inf = en.ejecutar({})
    finally:
        for s, h in previos.items():
            _sg.signal(s, h)
    assert ex.vivas == set() and os.path.exists(cr.P('informe_final.json')) and inf['status'] in ('COMPLETE', 'PARTIAL', 'FAILED')
    assert _sg.pthread_sigmask(_sg.SIG_BLOCK, []) & {_sg.SIGTERM} == set()   # mascara restaurada


def test_handlers_no_pisan_una_senal_heredada_como_SIG_IGN(tmp_path):
    en, be, ex, cr = armar(tmp_path)
    ant = _sg.signal(_sg.SIGHUP, _sg.SIG_IGN)
    try:
        previos = en.instala_handlers()
        assert _sg.SIGHUP not in previos and _sg.getsignal(_sg.SIGHUP) == _sg.SIG_IGN and _sg.SIGTERM in previos
    finally:
        for s, h in previos.items():
            _sg.signal(s, h)
        _sg.signal(_sg.SIGHUP, ant)


def test_puerta_de_carga_usa_la_afinidad_como_nproc():
    t = open(os.path.join(AQUI_DUP, 'dup_ensayo_real.py')).read()
    assert 'len(os.sched_getaffinity(0))' in t and 'os.cpu_count()' not in t.split('def puerta_carga')[1].split('def ')[0]


def test_lanzador_escribe_pid_tras_el_flock_antes_de_esperar_y_usa_ruta_absoluta(tmp_path):
    c = open(os.path.join(AQUI_DUP, 'dup_lanza_espera_carga.sh')).read()
    assert c.index('realpath -m') < c.index('flock -n 9') < c.index('echo $$ > "$OUT/lanza.pid" || exit 4') < c.index('T0=$(date')
    r, out = _lanza(tmp_path, (12, 5), 1.0)                                # minuto 5: espera y agota el tope; el pid ya estaba escrito
    assert r.returncode == 3 and (out / 'lanza.pid').read_text().strip().isdigit()
    env = dict(os.environ, DUP_SECO='1', DUP_CONFIRMO_DINERO_REAL='1', DUP_LOADAVG=str(tmp_path / 'loadavg'), DUP_NOW_EPOCH=str(int(_dt.datetime(2026, 12, 4, 12, 20, tzinfo=_dt.timezone.utc).timestamp())), DUP_NPROC='8')
    r = subprocess.run(['bash', os.path.join(AQUI_DUP, 'dup_lanza_espera_carga.sh'), '1', 'rel_out'], env=env, capture_output=True, text=True, timeout=30, cwd=str(tmp_path))
    assert r.returncode == 0 and (tmp_path / 'rel_out' / 'run.out').exists() and '--out ' + str(tmp_path / 'rel_out') in (tmp_path / 'rel_out' / 'run.out').read_text()


def test_slot_repite_la_franja_justo_antes_de_colocar_PARTIAL_sin_colocar(tmp_path):
    en, be, ex, cr = armar(tmp_path)
    horas = iter([_dt.datetime(2026, 12, 4, 5, 59, tzinfo=_dt.timezone.utc), _dt.datetime(2026, 12, 4, 6, 0, tzinfo=_dt.timezone.utc)])      # bucle de slots: fuera; en slot() tras preparar: dentro
    en.now = lambda: int(next(horas, _dt.datetime(2026, 12, 4, 6, 0, tzinfo=_dt.timezone.utc)).timestamp() * 1e9)
    inf = en.ejecutar({})
    assert inf['status'] == 'PARTIAL' and inf['codigo_abort'] == 'LIM' and be.llamadas['colocar'] == 0


def test_main_de_punta_a_punta_con_mocks_instala_y_restaura_handlers_y_no_da_NameError(tmp_path, monkeypatch):
    """main() REAL (rama de envio) con el entorno externo mockeado: antes `instala_handlers()` suelto daba NameError fuera del try y dejaba el manifiesto en RUNNING."""
    import dup_backend_real as B
    en, be, ex, cr = armar(tmp_path)
    monkeypatch.setattr(D, 'verificar_firma', lambda: (True, 'ok'))
    monkeypatch.setattr(D, 'resolver_ips', lambda h, f: ['1.1.1.1'])
    monkeypatch.setattr(D, 'elegir_ips', lambda *a: ('1.1.1.1', '1.1.1.2', '::1'))
    monkeypatch.setattr(D, 'exigir_out_en_base', lambda out, pref: out)
    monkeypatch.setattr(D, 'exigir_aislamiento', lambda: None)
    monkeypatch.setattr(D, 'estado_entorno', lambda cfg, *a, **k: [])
    monkeypatch.setattr(D, 'exclusion_mutua', lambda: ([], []))
    monkeypatch.setattr(D, 'sha256_fichero', lambda p: 'x'); monkeypatch.setattr(D, 'sha_codigo', lambda **k: 'x')
    monkeypatch.setattr(E.C, 'tomar_locks', lambda *a, **k: []); monkeypatch.setattr(E.C, 'liberar_locks', lambda fds: None)
    monkeypatch.setattr(A, 'registrar_run', lambda *a: None)
    cerrado = []
    monkeypatch.setattr(B, 'BackendReal', lambda cfg, d: types.SimpleNamespace(cerrar=lambda: cerrado.append('be')))
    monkeypatch.setattr(D, 'Transporte', lambda *a, **k: object())
    monkeypatch.setattr(D, 'Corrida', lambda *a, **k: types.SimpleNamespace(cerrar=lambda: cerrado.append('cr')))
    llamadas = {}
    monkeypatch.setattr(E, 'Ensayo', lambda cfg, be_, tA, tB, tV6, cr_, ses: (llamadas.setdefault('ens', en), en)[1])
    h_antes = {s: _sg.getsignal(s) for s in E._SENALES}
    rc = E.main(['--sesion', '1', '--confirmo-dinero-real', '--out', str(tmp_path / 'ses1_x')])
    assert rc in (0, 2) and 'ens' in llamadas and cerrado == ['be', 'cr']
    assert {s: _sg.getsignal(s) for s in E._SENALES} == h_antes           # handlers restaurados en el finally


def test_no_quedan_llamadas_a_nombres_sin_definir_en_dup(tmp_path):
    import ast, builtins
    for fn in ('dup_ensayo_real.py', 'dup_core.py', 'dup_backend_real.py', 'dup_analiza.py', 'dup_medicion_previa.py'):
        tree = ast.parse(open(os.path.join(AQUI_DUP, fn)).read())
        definidos = set(dir(builtins))
        for n in ast.walk(tree):
            if isinstance(n, (ast.FunctionDef, ast.ClassDef, ast.AsyncFunctionDef)):
                definidos.add(n.name)
            elif isinstance(n, (ast.Import, ast.ImportFrom)):
                definidos.update((a.asname or a.name).split('.')[0] for a in n.names)
            elif isinstance(n, ast.Name) and isinstance(n.ctx, (ast.Store, ast.Del)):
                definidos.add(n.id)
            elif isinstance(n, ast.arg):
                definidos.add(n.arg)
            elif isinstance(n, ast.ExceptHandler) and n.name:
                definidos.add(n.name)
        sin = sorted({n.func.id for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id not in definidos})
        assert not sin, (fn, sin)
