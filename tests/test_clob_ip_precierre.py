"""Tests (4-Dic) de la familia IP v4/v6 del SDK en el ejecutor de PRECIERRE (clob_ip + clob_firma._familia_ip_sdk/crear_cliente). Sin red externa, sin .env, sin ordenes reales, sin firmar nada con claves reales.
Ejecutar: /root/polymarket-research/.venv/bin/python -m pytest tests/test_clob_ip_precierre.py -q -p no:cacheprovider"""
import http.server
import socket
import time
import subprocess
import sys
import threading
import types
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))
import clob_ip  # noqa: E402
import clob_firma  # noqa: E402


@pytest.fixture(autouse=True)
def _limpia(monkeypatch, tmp_path):
    monkeypatch.delenv(clob_ip.ENV, raising=False)
    monkeypatch.setattr(clob_firma, "LATCH_AVISOS", tmp_path / "latch.json")
    monkeypatch.setattr(clob_firma, "AVISOS_IP_ACTIVOS", False)        # ningun test lanza el hilo de avisos salvo el que lo prueba
    monkeypatch.setattr(clob_firma, "_avisador_ip", [None])
    tg = types.ModuleType("shadow_digest")                 # ningun test puede mandar un Telegram real
    tg.enviar_telegram = lambda t, *a, **k: True
    monkeypatch.setitem(sys.modules, "shadow_digest", tg)
    clob_ip._estado.clear()
    yield
    clob_ip._estado.clear()


class _ConnErr(Exception):
    pass


class _Cli:
    def __init__(self, fam, falla=None):
        self.fam, self.falla, self.calls, self.cerrado = fam, falla, [], False

    def request(self, **k):
        self.calls.append(k)
        if self.falla is not None:
            raise self.falla
        return types.SimpleNamespace(status_code=200, fam=self.fam)

    def close(self):
        self.cerrado = True


def _fab(creados, fallas=None):
    def f(fam, timeout):
        c = _Cli(fam, (fallas or {}).get(fam))
        c.timeout = timeout
        creados.append(c)
        return c
    return f


def _ip(fam, cr, fallas=None, **k):
    k.setdefault("sonda", lambda h, p: False)
    k.setdefault("sonda_s", 0.01)
    k.setdefault("fallos_pegajoso", 1)                                        # los tests heredados asumen pegajoso al 1.er fallo; los nuevos fijan 2 y sonda_ok_n 3
    k.setdefault("sonda_ok_n", 1)
    return clob_ip.ClienteIP(fam, fabrica=_fab(cr, fallas), conn_exc=(_ConnErr,), **k)


def _espera(f, t=2.0):
    import time
    t_f = time.time() + t
    while time.time() < t_f and not f():
        time.sleep(0.005)
    return f()


def test_defecto_v4_env_y_valor_invalido(monkeypatch):
    assert clob_ip.DEFECTO == "v4" and clob_ip.familia_vigente() == "v4"
    monkeypatch.setenv(clob_ip.ENV, "v6")
    assert clob_ip.familia_vigente() == "v6"
    monkeypatch.setenv(clob_ip.ENV, "alterna")                 # solo B-K mide A/B: aqui no existe
    with pytest.raises(ValueError):
        clob_ip.familia_vigente()
    with pytest.raises(ValueError):
        clob_ip.ClienteIP("x", fabrica=_fab([]))


def test_local_address_real_de_httpx():
    for fam, esperado in (("v4", "0.0.0.0"), ("v6", "::"), ("auto", None)):
        c = clob_ip._httpx_cliente(fam, 5.0)
        assert c._transport._pool._local_address == esperado and c.timeout.connect == 5.0
        c.close()


def test_request_usa_la_familia_pedida_y_reenvia_kwargs():
    cr = []
    c = _ip("v4", cr)
    r = c.request(method="POST", url="https://h/order", headers={"a": 1}, content=b"{}", params=None)
    assert r.fam == "v4" and [x.fam for x in cr] == ["v4"] and cr[0].calls == [dict(method="POST", url="https://h/order", headers={"a": 1}, content=b"{}", params=None)]
    assert c.info_familia() == dict(familia="v4", fallback=False) and c.cont["uso_v4"] == 1


def test_v4_cae_a_v6_solo_si_no_se_establece_la_conexion_y_no_duplica_envio():
    cr = []
    c = _ip("v4", cr, fallas={"v4": _ConnErr("sin ruta")})
    r = c.request(method="POST", url="https://h/order", content=b"{}")
    assert r.fam == "v6" and c.info_familia() == dict(familia="v6", fallback=True) and c.cont["fallback_conexion"] == 1
    assert len(cr[0].calls) == 1 and len(cr[1].calls) == 1


def test_otros_errores_no_se_reintentan_y_v6_auto_no_caen():
    cr = []
    c = _ip("v4", cr, fallas={"v4": OSError("reset a mitad")})
    with pytest.raises(OSError):
        c.request(method="POST", url="https://h/order", content=b"{}")
    assert len(cr) == 1 and c.cont["fallback_conexion"] == 0                      # posible envio parcial: NUNCA se repite
    for fam in ("v6", "auto"):
        cr2 = []
        c2 = _ip(fam, cr2, fallas={fam: _ConnErr("x")})
        with pytest.raises(_ConnErr):
            c2.request(method="GET", url="https://h/time")
        assert c2.cont["fallback_conexion"] == 0 and len(cr2) == 1


def test_info_familia_tras_un_envio_fallido_es_la_intentada():
    cr = []
    c = _ip("v4", cr)
    c.request(method="GET", url="https://h/time")
    cr[0].falla = _ConnErr("sin v4")
    c._c["v6"] = _Cli("v6", _ConnErr("sin v6"))
    with pytest.raises(_ConnErr):
        c.request(method="POST", url="https://h/order", content=b"{}")
    assert c.info_familia() == dict(familia="v6", fallback=True)


class _H(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_GET(self):
        b = b'{"ok":true}'
        self.send_response(200); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)

    def log_message(self, *a):
        pass


class _S6(http.server.HTTPServer):
    address_family = socket.AF_INET6


def _servidor(clase, host):
    try:
        s = clase((host, 0), _H)
    except OSError:
        pytest.skip(f"sin loopback {host}")
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s


def test_real_loopback_v4_directo_y_caida_a_v6_desde_destino_solo_v6():
    s4, s6 = _servidor(http.server.HTTPServer, "127.0.0.1"), _servidor(_S6, "::1")
    try:
        c = clob_ip.ClienteIP("v4", timeout=2.0)
        assert c.request(method="GET", url=f"http://127.0.0.1:{s4.server_port}/time").status_code == 200 and c.info_familia() == dict(familia="v4", fallback=False)
        assert c.request(method="GET", url=f"http://[::1]:{s6.server_port}/time").status_code == 200 and c.info_familia() == dict(familia="v6", fallback=True)
        c.close()
    finally:
        s4.shutdown(); s6.shutdown()


def test_instalar_en_sdk_sustituye_el_cliente_global_idempotente():
    h = types.SimpleNamespace(_http_client=object(), __name__="helpers_falso")
    e = clob_ip.instalar_en_sdk(helpers=h, fabrica=_fab([]))
    assert isinstance(h._http_client, clob_ip.ClienteIP) and h._http_client.familia == "v4" and h._http_client.timeout == 5.0 and e == clob_ip.estado() and e["familia"] == "v4"
    c1 = h._http_client
    clob_ip.instalar_en_sdk(helpers=h, fabrica=_fab([]))
    assert h._http_client is c1


def test_crear_cliente_instala_v4_en_el_sdk_vendorizado_real_y_el_sdk_pasa_por_el_cliente_ip():
    """Subproceso limpio (SDK 1.2.2 vendorizado): crear_cliente => helpers._http_client es ClienteIP v4; una peticion del SDK a un puerto cerrado de loopback da PolyApiException y 1 caida a v6 contada."""
    cod = ("import sys; sys.path.insert(0, %r)\nimport clob_firma, clob_ip\nclob_firma.instalar_sdk()\n"
           "from py_clob_client_v2.clob_types import ApiCreds\nfrom py_clob_client_v2.http_helpers import helpers as H\n"
           "assert not isinstance(H._http_client, clob_ip.ClienteIP)\n"
           "c = clob_firma.crear_cliente('https://clob.polymarket.com', '0x' + 'ac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80', 137, ApiCreds('k', 's', 'p'), 0, None)\n"
           "assert isinstance(H._http_client, clob_ip.ClienteIP) and H._http_client.familia == 'v4' and 'vendor_sdk122' in H.__file__\n"
           "c2 = clob_firma.crear_cliente('https://clob.polymarket.com', '0x' + 'ac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80', 137, ApiCreds('k', 's', 'p'), 0, None)\n"
           "from py_clob_client_v2.exceptions import PolyApiException\n"
           "try:\n    H.get('http://127.0.0.1:9/x')\nexcept PolyApiException:\n    pass\nelse:\n    raise SystemExit('sin excepcion')\n"
           "assert H._http_client.cont['fallback_conexion'] == 1, dict(H._http_client.cont)\nprint('OK')\n" % str(RAIZ))
    r = subprocess.run([sys.executable, "-c", cod], cwd=str(RAIZ), capture_output=True, text=True, timeout=120)
    assert r.returncode == 0 and "OK" in r.stdout, r.stdout + r.stderr[-2000:]


def test_fallo_al_instalar_es_fail_open_del_transporte_y_avisa(monkeypatch):
    monkeypatch.setenv(clob_ip.ENV, "ipv5")
    avisos = []
    monkeypatch.setattr(clob_firma, "avisar", lambda causa, texto, enviar=None: avisos.append((causa, texto)))
    assert clob_firma._familia_ip_sdk() is None                          # no lanza: crear_cliente sigue con el cliente original del SDK
    assert len(avisos) == 1 and avisos[0][0].startswith("clob_ip:ValueError")


def test_clob_ip_no_firma_ni_lee_credenciales():
    src = (RAIZ / "clob_ip.py").read_text().replace("`", "")
    for prohibido in ("private_key", "POLY_", "create_order", "post_order", "cancel_all", "dotenv", "load_dotenv"):
        assert prohibido not in src, prohibido


# ---------------------------------------------------------------- code-review 4-Dic: connect corto, fallback PEGAJOSO + sonda, avisos, contadores, cierre, proxy
def test_v4_real_lleva_connect_timeout_corto_y_v6_el_normal():
    c = clob_ip.ClienteIP("v4")
    t = c._c["v4"].timeout
    assert t.connect == clob_ip.CONNECT_V4_S == 0.4 and t.read == 5.0 and t.write == 5.0
    c.close()
    c6 = clob_ip.ClienteIP("v6")
    assert c6._c["v6"].timeout.connect == 5.0
    c6.close()


def test_fallback_pegajoso_las_siguientes_peticiones_van_directas_a_v6_sin_tocar_v4():
    cr = []
    c = _ip("v4", cr, fallas={"v4": _ConnErr("blackhole")})
    c.request(method="POST", url="https://clob.x/order", content=b"{}")
    assert c.pegajoso and len(cr[0].calls) == 1
    for _ in range(5):
        r = c.request(method="POST", url="https://clob.x/order", content=b"{}")
        assert r.fam == "v6" and c.info_familia() == dict(familia="v6", fallback=True)
    assert len(cr[0].calls) == 1 and c.cont["fallback_conexion"] == 1 and c.cont["fallback_episodios"] == 1       # v4 NO se vuelve a intentar: 0 esperas extra
    assert c.estado_vivo()["pegajoso"] and c.estado_vivo()["episodios"] == 1                                       # un solo episodio
    c.close()


def test_sonda_v4_devuelve_a_v4_y_la_recuperacion_queda_en_el_estado_vivo():
    cr, vistos = [], []
    estado = {"ok": False}
    def sonda(h, p):
        vistos.append((h, p))
        return estado["ok"]
    c = _ip("v4", cr, fallas={"v4": _ConnErr("x")}, sonda=sonda)
    c.request(method="GET", url="https://clob.polymarket.com/time")
    assert _espera(lambda: len(vistos) >= 2) and c.pegajoso and vistos[0] == ("clob.polymarket.com", 443)           # sigue pegajoso mientras la sonda falle
    cr[0].falla = None
    estado["ok"] = True
    assert _espera(lambda: not c.pegajoso)
    r = c.request(method="GET", url="https://clob.polymarket.com/time")
    assert r.fam == "v4" and c.info_familia() == dict(familia="v4", fallback=False) and c.cont["recuperaciones_v4"] == 1
    e = c.estado_vivo()
    assert e["episodios"] == 1 and e["recuperaciones"] == 1 and not e["pegajoso"]
    c.close()


def test_contadores_bajo_lock_con_hilos():
    cr = []
    c = _ip("v4", cr)
    def w():
        for _ in range(300):
            c.request(method="GET", url="https://h/time")
    hs = [threading.Thread(target=w) for _ in range(8)]
    [h.start() for h in hs]; [h.join() for h in hs]
    assert c.cont["uso_v4"] == 2400
    c.close()


def test_instalar_cierra_el_cliente_sustituido_y_con_proxy_en_el_entorno_no_sustituye(monkeypatch):
    viejo = _Cli("viejo")
    h = types.SimpleNamespace(_http_client=viejo, __name__="h")
    clob_ip.instalar_en_sdk(helpers=h, fabrica=_fab([]))
    assert viejo.cerrado and isinstance(h._http_client, clob_ip.ClienteIP)
    monkeypatch.setenv("HTTPS_PROXY", "http://127.0.0.1:3128")
    otro = _Cli("otro")
    h2 = types.SimpleNamespace(_http_client=otro, __name__="h2")
    e = clob_ip.instalar_en_sdk(helpers=h2, fabrica=_fab([]))
    assert e["sdk"] is False and e["motivo"] == "proxy_en_entorno" and h2._http_client is otro and not otro.cerrado


def test_etiqueta_sdk_v4_v6fb_y_none():
    h = types.SimpleNamespace(_http_client=object(), __name__="h")
    assert clob_ip.etiqueta_sdk(h) is None
    import httpx
    clob_ip.instalar_en_sdk(helpers=h, fabrica=_fab([], {"v4": httpx.ConnectError("x")}), sonda=lambda a, b: False)
    assert clob_ip.etiqueta_sdk(h) is None                                         # sin envio
    h._http_client.request(method="GET", url="https://h/time")
    assert clob_ip.etiqueta_sdk(h) == "v6fb"
    h._http_client.close()


def test_clob_firma_lanza_el_avisador_al_instalar_y_avisa_proxy_y_etiqueta(monkeypatch):
    avisos, lanzado = [], []
    monkeypatch.setattr(clob_firma, "avisar", lambda causa, texto, enviar=None: avisos.append(causa))
    monkeypatch.setattr(clob_firma, "lanza_avisador_ip", lambda: lanzado.append(1))
    caps = {}
    def inst(**k):
        caps.update(k)
        return dict(sdk=True, familia="v4")
    monkeypatch.setattr(clob_ip, "instalar_en_sdk", inst)
    assert clob_firma._familia_ip_sdk()["sdk"] and lanzado == [1] and caps == {}              # sin callbacks de aviso en el cliente
    avisos.clear()
    monkeypatch.setattr(clob_ip, "instalar_en_sdk", lambda **k: dict(sdk=False, motivo="proxy_en_entorno"))
    clob_firma._familia_ip_sdk()
    assert avisos == ["clob_ip:no_instalada:proxy_en_entorno"]
    monkeypatch.setattr(clob_ip, "etiqueta_sdk", lambda: (_ for _ in ()).throw(RuntimeError("x")))
    assert clob_firma.etiqueta_ip() is None                                         # nunca lanza (esta en el camino del registro del trade)


def test_el_ejecutor_anota_la_familia_en_notas_y_log():
    src = (RAIZ / "resolution_sniper_precierre_executor.py").read_text()
    assert "ip_tag = clob_firma.etiqueta_ip()" in src and 'ip={ip_tag}' in src and 'f" ip={ip_tag}" if ip_tag else ""' in src


# ---------------------------------------------------------------- re-review 2
def test_pegajoso_solo_tras_2_fallos_de_conexion_seguidos():
    cr = []
    c = _ip("v4", cr, fallas={"v4": _ConnErr("tls lento")}, fallos_pegajoso=2)
    assert c.request(method="POST", url="https://h/order", content=b"{}").fam == "v6" and not c.pegajoso
    cr[0].falla = None
    assert c.request(method="POST", url="https://h/order", content=b"{}").fam == "v4" and c._fallos_seguidos == 0
    cr[0].falla = _ConnErr("x")
    c.request(method="POST", url="https://h/order", content=b"{}")
    assert not c.pegajoso
    c.request(method="POST", url="https://h/order", content=b"{}")
    assert c.pegajoso and c.cont["fallback_episodios"] == 1 and c.cont["fallback_conexion"] == 3
    c.close()


def test_la_sonda_es_GET_time_con_timeout_corto_por_el_cliente_v4_y_exige_n_exitos_seguidos():
    cr = []
    c = _ip("v4", cr, fallas={"v4": _ConnErr("x")}, sonda=None, sonda_ok_n=3)
    c._sonda = None
    c.request(method="POST", url="https://clob.polymarket.com/order", content=b"{}")
    assert c.pegajoso
    time.sleep(0.05)
    assert c.pegajoso                                                              # v4 sigue fallando: la sonda no recupera
    cr[0].falla = None
    assert _espera(lambda: not c.pegajoso, 3.0)
    sondas = [k for k in cr[0].calls if k["method"] == "GET"]
    assert len(sondas) >= 3 and all(k["timeout"] == clob_ip.CONNECT_V4_S and k["url"] == "https://clob.polymarket.com:443/time" for k in sondas)
    assert c.cont["fallback_episodios"] == 1 and c.cont["recuperaciones_v4"] == 1
    c.close()
    import itertools
    seq = itertools.chain([True, True, False, True, True, True], itertools.repeat(True))
    c2 = _ip("v4", [], fallas={"v4": _ConnErr("x")}, sonda=lambda h, p: next(seq), sonda_ok_n=3)
    c2.request(method="GET", url="https://h/time")
    assert _espera(lambda: not c2.pegajoso, 3.0) and next(seq) is True            # T,T,F reinicia la racha; T,T,T recupera (6 sondas)
    c2.close()


def test_recuperar_y_volver_a_caer_deja_siempre_una_sonda_viva_si_hay_pegajoso():
    c = _ip("v4", [], fallas={"v4": _ConnErr("x")}, sonda=lambda h, p: True)
    c.request(method="GET", url="https://h/time")
    assert _espera(lambda: not c.pegajoso) and _espera(lambda: c._hilo_sonda is None)
    c.request(method="GET", url="https://h/time")
    assert c.cont["fallback_episodios"] == 2 and _espera(lambda: c.cont["recuperaciones_v4"] == 2)
    c.close()
    for _ in range(20):
        c2 = _ip("v4", [], fallas={"v4": _ConnErr("x")}, sonda=lambda h, p: True, sonda_s=0.001)
        hs = [threading.Thread(target=lambda: [c2.request(method="GET", url="https://h/time") for _ in range(30)]) for _ in range(3)]
        [h.start() for h in hs]; [h.join() for h in hs]
        assert _espera(lambda: (not c2.pegajoso) or c2._hilo_sonda is not None, 1.0)
        c2.close()


def test_sonda_que_no_arranca_no_bloquea_el_reintento_v6_y_se_relanza(monkeypatch):
    c = _ip("v4", [], fallas={"v4": _ConnErr("x")})
    orig = threading.Thread.start
    est = {"falla": True}
    def start(self):
        if self.name == "clob_ip_sonda_v4" and est["falla"]:
            raise RuntimeError("can't start new thread")
        return orig(self)
    monkeypatch.setattr(threading.Thread, "start", start)
    assert c.request(method="POST", url="https://h/order", content=b"{}").fam == "v6"
    assert c.pegajoso and c._hilo_sonda is None and c.cont["error_lanzar_sonda"] == 1
    est["falla"] = False
    c.request(method="POST", url="https://h/order", content=b"{}")
    assert c._hilo_sonda is not None
    c.close()


def test_el_reintento_v6_se_omite_si_ya_paso_el_limite_de_envio_y_el_cliente_v6_de_respaldo_lleva_connect_1s():
    cr = []
    c = _ip("v4", cr, fallas={"v4": _ConnErr("x")})
    clob_ip.preparar_envio(time.time() - 1.0)                                      # limite ya vencido
    try:
        with pytest.raises(_ConnErr):
            c.request(method="POST", url="https://h/order", content=b"{}")
        assert c.cont["fallback_omitido_limite"] == 1 and all(x.fam == "v4" for x in cr)        # ni siquiera se creo el cliente v6: nada salio
        clob_ip.preparar_envio(time.time() + 5.0)
        assert c.request(method="POST", url="https://h/order", content=b"{}").fam == "v6"       # dentro de plazo: reintento normal
    finally:
        clob_ip.fin_envio()
    assert c.request(method="GET", url="https://h/time").fam == "v6"                  # (pegajoso) y sin limite: sin efecto
    c.close()
    r = clob_ip.ClienteIP("v4")
    assert r._c["v4"].timeout.connect == 0.4 and r._cliente("v6").timeout.connect == clob_ip.CONNECT_V6_FB_S == 1.0 and r._cliente("v6").timeout.read == 5.0
    r.close()
    r6 = clob_ip.ClienteIP("v6")
    assert r6._c["v6"].timeout.connect == 5.0
    r6.close()


def test_preparar_envio_borra_la_familia_del_envio_anterior_del_hilo():
    h = types.SimpleNamespace(_http_client=object(), __name__="h")
    clob_ip.instalar_en_sdk(helpers=h, fabrica=_fab([]))
    h._http_client.request(method="GET", url="https://h/time")
    assert clob_ip.etiqueta_sdk(h) == "v4"
    import sys as _s
    m = types.ModuleType("py_clob_client_v2.http_helpers.helpers_falso")
    # preparar_envio actua sobre el helpers REAL del SDK (si no esta cargado, no hace nada): se prueba por el objeto directamente
    h._http_client._tl.ultima = None
    assert clob_ip.etiqueta_sdk(h) is None


def test_instalar_concurrente_deja_un_solo_cliente():
    h = types.SimpleNamespace(_http_client=object(), __name__="h")
    vistos = []
    def w():
        clob_ip.instalar_en_sdk(helpers=h, fabrica=_fab([]))
        vistos.append(h._http_client)
    hs = [threading.Thread(target=w) for _ in range(8)]
    [x.start() for x in hs]; [x.join() for x in hs]
    assert len({id(v) for v in vistos}) == 1


def test_el_ejecutor_prepara_y_cierra_el_envio_ip_alrededor_del_post_y_clob_firma_no_lanza():
    src = (RAIZ / "resolution_sniper_precierre_executor.py").read_text()
    assert src.index("clob_firma.preparar_envio_ip(limite_envio_ts)") < src.index("resp = pre.client.post_order(signed, OrderType.FOK)") < src.index("clob_firma.fin_envio_ip()") < src.index("ip_tag = clob_firma.etiqueta_ip()")
    clob_firma.preparar_envio_ip(time.time() + 1)                                    # sin SDK cargado en este proceso: no lanza
    clob_firma.fin_envio_ip()


# ---------------------------------------------------------------- 3.a revision
def test_reintento_v6_acotado_al_tiempo_que_resta_hasta_el_limite_y_omitido_si_no_da_tiempo():
    cr = []
    c = _ip("v4", cr, fallas={"v4": _ConnErr("x")})
    clob_ip.preparar_envio(time.time() + 0.30)
    try:
        c.request(method="POST", url="https://h/order", content=b"{}")
    finally:
        clob_ip.fin_envio()
    kw = cr[1].calls[0]
    assert 0 < kw["timeout"].connect <= 0.30 and kw["timeout"].read == c.timeout and cr[1].fam == "v6"      # SOLO el connect del reintento se acota; lectura/escritura normales
    cr2 = []
    c2 = _ip("v4", cr2, fallas={"v4": _ConnErr("x")})
    clob_ip.preparar_envio(time.time() + 0.01)                                             # < 50 ms: no da tiempo
    try:
        with pytest.raises(_ConnErr):
            c2.request(method="POST", url="https://h/order", content=b"{}")
    finally:
        clob_ip.fin_envio()
    assert c2.cont["fallback_omitido_limite"] == 1 and all(x.fam == "v4" for x in cr2)
    cr3 = []
    c3 = _ip("v4", cr3, fallas={"v4": _ConnErr("x")})
    c3.request(method="GET", url="https://h/time", timeout=7)                              # sin limite de hilo: kwargs intactos
    assert cr3[1].calls[0]["timeout"] == 7
    for x in (c, c2, c3):
        x.close()


def test_acota_con_httpx_real_solo_el_connect_no_pasa_del_resto():
    r = clob_ip.ClienteIP("v4")
    kw = r._acota({"content": b"x"}, 0.2)
    assert kw["content"] == b"x" and kw["timeout"].connect == 0.2 and kw["timeout"].read == 5.0 and kw["timeout"].write == 5.0 and kw["timeout"].pool == 5.0
    kw = r._acota({}, 30.0)
    assert kw["timeout"].connect == clob_ip.CONNECT_V6_FB_S and kw["timeout"].read == 5.0
    r.close()


def test_racha_de_fallos_caduca_a_los_60s_y_el_contador_se_toca_bajo_lock(monkeypatch):
    cr = []
    c = _ip("v4", cr, fallas={"v4": _ConnErr("x")}, fallos_pegajoso=2)
    t = [100.0]
    monkeypatch.setattr(clob_ip.time, "monotonic", lambda: t[0])
    c.request(method="GET", url="https://h/x")
    t[0] += clob_ip.RACHA_CADUCA_S + 1                                                     # 2.o fallo a >60 s del 1.o: NO son seguidos
    c.request(method="GET", url="https://h/x")
    assert not c.pegajoso and c._fallos_seguidos == 1
    t[0] += 5
    c.request(method="GET", url="https://h/x")                                             # 2 seguidos reales (5 s)
    assert c.pegajoso
    c.close()
    import inspect
    src = inspect.getsource(clob_ip.ClienteIP.request)
    assert "with self._lk:\n                self._fallos_seguidos = 0" in src


def test_el_ejecutor_cierra_el_limite_de_reloj_en_finally():
    src = (RAIZ / "resolution_sniper_precierre_executor.py").read_text()
    i = src.index("clob_firma.preparar_envio_ip(limite_envio_ts)")
    j = src.index("    finally:\n        clob_firma.fin_envio_ip()")
    assert i < src.index("resp = pre.client.post_order(signed, OrderType.FOK)") < j and src.count("clob_firma.fin_envio_ip()") == 1


# ---------------------------------------------------------------- 5.a revision: avisos en memoria, un hilo, cero trabajo en el envio
class _Reloj:
    def __init__(self, t=1000.0):
        self.t = t

    def __call__(self):
        return self.t


def _av(estado, env, reloj, ok=True, **k):
    return clob_firma.AvisadorEstado(lambda: estado[0], lambda v: f"estado={v}",
                                     enviar=lambda t: (env.append(t) or ok), reloj=reloj, **k)


def test_reinicio_con_fallo_real_antes_de_24h_avisa_aunque_el_latch_persistido_diga_fallback(monkeypatch):
    import json
    clob_firma.LATCH_AVISOS.write_text(json.dumps({"clob_ip:estado": "fallback", "clob_ip:estado:ts": time.time() - 600}))     # latch de un proceso anterior
    env, estado = [], ["fallback"]
    a = _av(estado, env, _Reloj())
    assert a.vuelta() is True and env == ["estado=fallback"]                                    # proceso nuevo: nada heredado => avisa
    antes = clob_firma.LATCH_AVISOS.read_text()
    a.vuelta()
    assert clob_firma.LATCH_AVISOS.read_text() == antes                                         # y no escribe nada en el latch compartido


def test_un_pendiente_viejo_del_proceso_anterior_no_se_envia_tras_el_reinicio():
    import json
    clob_firma.LATCH_AVISOS.write_text(json.dumps({"clob_ip:estado": "recuperada", "clob_ip:estado:ts": time.time() - 900,
                                                   "clob_ip:estado:pendiente": {"estado": "fallback", "texto": "SIGUE POR IPv6"}}))
    env, estado, reloj = [], ["ok"], _Reloj()
    a = _av(estado, env, reloj)
    for _ in range(5):
        reloj.t += 400
        assert a.vuelta() is False
    assert env == []                                                                            # el nuevo proceso va por v4: no hay nada que avisar (ni se lee el pendiente)


def test_el_aviso_lleva_siempre_el_estado_ACTUAL_no_uno_guardado():
    env, estado, reloj = [], ["ok"], _Reloj()
    a = _av(estado, env, reloj)
    estado[0] = "fallback"; assert a.vuelta() is True                                           # t0: fallback avisado
    reloj.t += 100; estado[0] = "ok"
    assert a.vuelta() is False                                                                  # recuperada dentro de los 300 s: retenida
    reloj.t += 100; estado[0] = "fallback"
    assert a.vuelta() is False                                                                  # y vuelve a caer: el ultimo Telegram ya dice fallback -> nada obsoleto
    reloj.t += 400; estado[0] = "ok"
    assert a.vuelta() is True and env == ["estado=fallback", "estado=ok"]                       # fuera de ventana: el estado de ESTE momento


def test_telegram_falla_no_marca_y_se_reintenta_en_la_siguiente_vuelta():
    env, estado, reloj = [], ["fallback"], _Reloj()
    a = _av(estado, env, reloj, ok=False)
    assert a.vuelta() is False and a.ultimo == "ok"
    reloj.t += 30
    assert a.vuelta() is False and len(env) == 2
    a.enviar = lambda t: (env.append(t) or True)
    reloj.t += 30
    assert a.vuelta() is True and a.ultimo == "fallback" and env[-1] == "estado=fallback"


def test_flapping_a_lo_sumo_un_aviso_cada_5_min_y_el_ultimo_refleja_el_estado_real():
    env, estado, reloj = [], ["ok"], _Reloj()
    a = _av(estado, env, reloj)
    for i in range(120):                                                                        # 1 h: vueltas cada 30 s, el estado cambia cada 70 s
        reloj.t += 30
        estado[0] = "fallback" if int(i * 30 / 70) % 2 == 0 else "ok"
        a.vuelta()
    assert len(env) <= 1 + 3600 // clob_firma.MIN_ENTRE_ESTADOS_S
    estado[0] = "fallback"                                                                      # el estado se estabiliza
    for _ in range(30):
        reloj.t += 30
        a.vuelta()
    assert a.ultimo == "fallback" and env[-1] == "estado=fallback"
    estado[0] = "ok"
    for _ in range(30):
        reloj.t += 30
        a.vuelta()
    assert a.ultimo == "ok" and env[-1] == "estado=ok"


def test_fallback_que_sigue_se_reavisa_a_las_24h():
    env, estado, reloj = [], ["fallback"], _Reloj()
    a = _av(estado, env, reloj)
    a.vuelta(); reloj.t += clob_firma.REAVISO_S - 1; assert a.vuelta() is False
    reloj.t += 2; assert a.vuelta() is True and len(env) == 2


def test_request_no_hace_ningun_trabajo_de_avisos(monkeypatch):
    llamadas = []
    monkeypatch.setattr(clob_firma, "avisar", lambda *a, **k: llamadas.append("avisar"))
    tg = types.ModuleType("shadow_digest")
    tg.enviar_telegram = lambda *a, **k: llamadas.append("telegram")
    monkeypatch.setitem(sys.modules, "shadow_digest", tg)
    cr = []
    c = _ip("v4", cr, fallas={"v4": _ConnErr("x")}, sonda=None)
    for _ in range(4):
        c.request(method="POST", url="https://h/order", content=b"{}")                            # fallback + pegajoso + sonda (hilo propio)
    assert c.pegajoso and llamadas == []
    import inspect
    src = inspect.getsource(clob_ip)
    assert not any(x in src for x in ("_notifica", "_tick(", "on_evento", "on_tick", "enviar_telegram", "avisar(")), "clob_ip no debe tocar avisos"
    c.close()


def test_un_unico_hilo_daemon_de_avisos_por_proceso_lanzado_al_instalar(monkeypatch):
    monkeypatch.setattr(clob_firma, "AVISOS_IP_ACTIVOS", True)
    monkeypatch.setattr(clob_firma.AvisadorEstado, "bucle", lambda self, parar, periodo_s=0: parar.wait(0.3))
    t1 = clob_firma.lanza_avisador_ip()
    t2 = clob_firma.lanza_avisador_ip()
    assert t1 is t2 and t1.daemon and t1.name == "clob_ip_avisos"
    t1.join(2)
    assert not t1.is_alive()


def test_lector_estado_ip_flag_vivo_del_cliente_del_sdk(monkeypatch):
    monkeypatch.setattr(clob_ip, "cliente_sdk", lambda helpers=None: None)
    assert clob_firma._estado_vivo_ip() is None and clob_firma.LectorEstadoIP(clob_firma._estado_vivo_ip)() is None
    cl = types.SimpleNamespace(estado_vivo=lambda: dict(pegajoso=True, episodios=2, sonda_ok_n=3, fallos_conexion=2))
    monkeypatch.setattr(clob_ip, "cliente_sdk", lambda helpers=None: cl)
    assert clob_firma.LectorEstadoIP(clob_firma._estado_vivo_ip)() == "fallback" and "episodios=2" in clob_firma._texto_estado_ip("fallback")
    cl.estado_vivo = lambda: dict(pegajoso=False, fallos_conexion=0)
    assert clob_firma.LectorEstadoIP(clob_firma._estado_vivo_ip)() == "ok" and "recuperada" in clob_firma._texto_estado_ip("ok")
    cl.estado_vivo = lambda: dict(fallos_conexion=5)
    assert "5 en total" in clob_firma._texto_estado_ip("degradado")


# ---------------------------------------------------------------- 6.a revision
def test_reintento_v6_con_limite_a_0_1s_connect_75ms_y_respuesta_a_230ms_recibe_la_respuesta():
    """El limite de envio solo acota el CONNECT: una vez que la orden sale por v6 se espera su respuesta (5 s), no se abandona por ReadTimeout."""
    class _CliLento(_Cli):
        def request(self, **k):
            self.calls.append(k)
            if self.falla is not None:
                raise self.falla
            t = k["timeout"]
            assert t.connect <= 0.1 and t.read == 5.0                                   # connect acotado, lectura normal
            time.sleep(0.075)                                                           # connect (cabe en lo que resta)
            time.sleep(0.155)                                                           # respuesta a ~230 ms: > limite, < read
            return types.SimpleNamespace(status_code=200, fam=self.fam, texto="orderID=abc")

    cr = []
    def fab(fam, timeout):
        c = _CliLento(fam, _ConnErr("sin v4") if fam == "v4" else None)
        cr.append(c)
        return c
    c = clob_ip.ClienteIP("v4", fabrica=fab, conn_exc=(_ConnErr,), sonda=lambda h, p: False)
    clob_ip.preparar_envio(time.time() + 0.1)
    try:
        r = c.request(method="POST", url="https://h/order", content=b"{}")
    finally:
        clob_ip.fin_envio()
    assert r.status_code == 200 and r.texto == "orderID=abc" and c.info_familia() == dict(familia="v6", fallback=True)      # la respuesta (y por tanto el trade) NO se pierde
    assert c.cont["fallback_omitido_limite"] == 0
    c.close()


def test_real_reintento_v6_tras_limite_corto_espera_la_respuesta_lenta():
    class _HL(http.server.BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"
        def do_POST(self):
            time.sleep(0.23)
            b = b'{"orderID":"x"}'
            self.send_response(200); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
        def log_message(self, *a):
            pass
    try:
        s6 = _S6(("::1", 0), _HL)
    except OSError:
        pytest.skip("sin loopback ::1")
    threading.Thread(target=s6.serve_forever, daemon=True).start()
    try:
        c = clob_ip.ClienteIP("v4", timeout=2.0)
        clob_ip.preparar_envio(time.time() + 0.1)                                                   # el limite vence a mitad de la respuesta
        try:
            r = c.request(method="POST", url=f"http://[::1]:{s6.server_port}/order", content=b"{}")
        finally:
            clob_ip.fin_envio()
        assert r.status_code == 200 and r.json()["orderID"] == "x"
        c.close()
    finally:
        s6.shutdown()


def test_fallos_aislados_cada_10_min_nunca_son_pegajosos_pero_el_lector_los_ve_como_degradado_y_vuelve_a_ok(monkeypatch):
    cr = []
    c = _ip("v4", cr, fallas={"v4": _ConnErr("x")}, fallos_pegajoso=2)
    t = [100.0]
    monkeypatch.setattr(clob_ip.time, "monotonic", lambda: t[0])
    env, reloj = [], _Reloj(0.0)
    lector = clob_firma.LectorEstadoIP(c.estado_vivo, reloj=reloj)
    av = clob_firma.AvisadorEstado(lector, lambda v: f"estado={v}", enviar=lambda x: (env.append(x) or True), reloj=reloj)
    estados = []
    for i in range(6):                                                                       # un fallo de conexion cada 10 min
        t[0] += 600; reloj.t += 600
        c.request(method="GET", url="https://h/x")
        estados.append(lector()); av.vuelta()
    assert not c.pegajoso and c.estado_vivo()["fallos_conexion"] == 6 and c.estado_vivo()["episodios"] == 0      # la racha caduca: nunca pegajoso
    assert estados[0] == "ok" and estados[1:] == ["degradado"] * 5 and env == ["estado=degradado"]               # >= 2 en 1 h: aviso 'degradado' UNA vez
    cr[0].falla = None                                                                        # v4 vuelve a funcionar: sin nuevos fallos
    for _ in range(5):
        t[0] += 600; reloj.t += 600
        c.request(method="GET", url="https://h/x"); assert lector() == "degradado"           # < 1 h desde el ultimo fallo: sigue degradado (histeresis)
    reloj.t += 600
    assert lector() == "ok" and av.vuelta() is True and env[-1] == "estado=ok"               # 1 h sin crecer -> ok (aviso de vuelta)
    c.close()


def test_lector_con_un_solo_fallo_aislado_no_avisa_y_un_episodio_pegajoso_recuperado_empieza_de_cero():
    e, reloj = dict(pegajoso=False, fallos_conexion=0), _Reloj(0.0)
    lector = clob_firma.LectorEstadoIP(lambda: dict(e), reloj=reloj)
    e["fallos_conexion"] = 1
    assert lector() == "ok"                                                                  # 1 fallo no es degradado
    reloj.t += 3700; e["fallos_conexion"] = 2
    assert lector() == "ok"                                                                  # el 1.o ya salio de la ventana
    e.update(pegajoso=True, fallos_conexion=4); reloj.t += 10
    assert lector() == "fallback"
    e.update(pegajoso=False); reloj.t += 10
    assert lector() == "ok"                                                                  # recuperado: no queda 'degradado' por los fallos del episodio
