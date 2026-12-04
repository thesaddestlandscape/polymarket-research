"""clob_ip.py -- familia IP (v4 / v6) de las conexiones REST del SDK hacia el CLOB en el ejecutor de PRECIERRE (4-Dic; OK Javi: FIRMA_JAVI_DUP_4dic punto 3; DUP_VIAS_PLATAFORMA_4dic sec.1).

Hecho medido (4-Dic): httpx resuelve primero AAAA y las IPv6 de Cloudflare salen de Hetzner por un desvio (ping v6 ~30 ms, v4 ~1,4 ms; GET /time caliente v4 ~50 ms, v6 ~74 ms).
`instalar_en_sdk()` sustituye el `httpx.Client` GLOBAL del SDK vendorizado (`py_clob_client_v2.http_helpers.helpers._http_client`: POST de la orden, GET de calentamiento, get_order...) por un `ClienteIP` cuyo
transporte sale por la familia pedida (`local_address`: "0.0.0.0" => IPv4, "::" => IPv6, None => lo que elija el SO, hoy IPv6). NO modifica ningun fichero del SDK (SDK_HASHES.json sigue valiendo) ni la firma.
Familia: variable de entorno `CLOB_IP_FAMILIA` = v4 (DEFECTO) | v6 | auto. Valor invalido => ValueError (fail-closed en el modulo; `clob_firma.crear_cliente` lo trata como fail-open del TRANSPORTE: avisa y sigue con el
cliente del SDK sin tocar = comportamiento de antes, nunca deja de operar por esto).
Red de seguridad SOLO en v4 (code-review 4-Dic):
- La conexion v4 usa un CONNECT timeout corto (`CONNECT_V4_S` 0,4 s; lectura/escritura 5 s como el cliente original del SDK). Si la conexion v4 NO SE ESTABLECE (ConnectError / ConnectTimeout: ni un byte de la peticion salio => repetir por v6 no puede
  duplicar una orden) la peticion se repite UNA vez por v6 (cliente v6 de respaldo con connect 1,0 s: `CONNECT_V6_FB_S`) SALVO que al limite de envio del hilo (`preparar_envio(limite_ts)`) le queden < 50 ms (se cuenta `fallback_omitido_limite`); si queda tiempo, solo el CONNECT del reintento se acota a lo que resta hasta el limite (lectura/escritura normales: la respuesta de una orden ya enviada no se abandona).
- Tras `FALLOS_PEGAJOSO` (2) fallos de conexion v4 SEGUIDOS (un DNS/TLS lento puntual no basta; fallos separados por >`RACHA_CADUCA_S`=60 s no cuentan como seguidos) el fallback es PEGAJOSO: las siguientes peticiones van directas por v6. Un hilo-sonda daemon hace GET /time por el cliente v4 REAL (TCP+TLS+HTTP/2,
  timeout <= `CONNECT_V4_S`; de paso lo calienta) cada `SONDA_S` (20 s) y `SONDA_OK_N` (3) exitos seguidos quitan el pegajoso (sin flapping). Si la sonda no puede lanzarse no bloquea el envio y se reintenta en la siguiente peticion.
- CERO avisos en el camino de envio (5.a review): las transiciones solo cambian el flag `pegajoso` y contadores bajo lock; quien avisa (Telegram) es UN hilo daemon de `clob_firma` que lee `estado_vivo()` cada ~30 s (estado solo en memoria del proceso). `info_familia()` (hilo del envio) dice la familia usada y si fue por fallback.
Cualquier otro error de transporte (reset a mitad, ReadTimeout...) se propaga exactamente como con httpx.Client: jamas se reenvia una orden que pudo salir.
Este modulo no firma, no lee credenciales y no envia nada por si mismo. Si el entorno tiene proxy para el host, `instalar_en_sdk` NO sustituye el cliente (un transport explicito anularia el proxy) y lo dice en `estado()`."""
import collections
import os
import threading
import time
from urllib.parse import urlparse

FAMILIAS = ("v4", "v6", "auto")
DEFECTO = "v4"
ENV = "CLOB_IP_FAMILIA"
LOCAL = {"v4": "0.0.0.0", "v6": "::", "auto": None}
CONNECT_V4_S = 0.4
CONNECT_V6_FB_S = 1.0
SONDA_S = 20.0
SONDA_OK_N = 3
FALLOS_PEGAJOSO = 2
RACHA_CADUCA_S = 60.0                    # fallos de conexion v4 separados por mas de esto NO cuentan como seguidos
MIN_REINTENTO_S = 0.05                  # si al limite de envio le quedan menos segundos, el reintento v6 no se hace
_estado = {}
_lk_inst = threading.Lock()
_tl_lim = threading.local()


def familia_vigente():
    f = (os.environ.get(ENV) or DEFECTO).strip()
    if f not in FAMILIAS:
        raise ValueError(f"{ENV}={f!r} no en {FAMILIAS}")
    return f


def _httpx_cliente(fam, timeout):
    import httpx
    return httpx.Client(timeout=timeout, transport=httpx.HTTPTransport(http2=True, local_address=LOCAL[fam]))


def _timeout(timeout, connect_s):
    import httpx
    return httpx.Timeout(timeout, connect=connect_s)


def preparar_envio(limite_ts):
    """Antes de un POST de orden (mismo hilo): fija el limite de reloj (epoch) tras el cual NO se hace el reintento por v6 y borra la familia del envio anterior de este hilo (para que `etiqueta_sdk` no herede otra peticion)."""
    _tl_lim.ts = limite_ts
    try:
        from py_clob_client_v2.http_helpers import helpers
        c = getattr(helpers, "_http_client", None)
        if isinstance(c, ClienteIP):
            c._tl.ultima = None
    except Exception:
        pass


def fin_envio():
    _tl_lim.ts = None


class ClienteIP:
    """Duck-type de httpx.Client para `.request(...)`/`.close()` con familia IP controlada. `fabrica(fam, timeout)`, `conn_exc` y `sonda(host, port)` inyectables (tests)."""

    def __init__(self, familia=None, timeout=5.0, fabrica=None, conn_exc=None, sonda=None, sonda_s=SONDA_S, connect_v4_s=CONNECT_V4_S,
                 fallos_pegajoso=FALLOS_PEGAJOSO, sonda_ok_n=SONDA_OK_N):
        self.familia = familia or familia_vigente()
        if self.familia not in FAMILIAS:
            raise ValueError(f"familia IP {self.familia!r} no en {FAMILIAS}")
        self.timeout, self.connect_v4_s = timeout, connect_v4_s
        self._fab = fabrica or _httpx_cliente
        self._c = {self.familia: self._fab(self.familia, self._timeout_de(self.familia))}
        if conn_exc is None:
            import httpx
            conn_exc = (httpx.ConnectError, httpx.ConnectTimeout)
        self._conn_exc = conn_exc
        self._tl = threading.local()
        self._lk = threading.Lock()
        self.cont = collections.Counter()
        self._sonda, self._sonda_s = sonda, sonda_s
        self._base = ("https", "clob.polymarket.com", 443)
        self._pegajoso, self._hilo_sonda, self._parar = False, None, threading.Event()
        self._fallos_seguidos, self._t_ultimo_fallo = 0, 0.0
        self.fallos_pegajoso, self.sonda_ok_n = max(1, int(fallos_pegajoso)), max(1, int(sonda_ok_n))

    def _timeout_de(self, fam):
        if self._fab is not _httpx_cliente:
            return self.timeout
        if self.familia == "v4" and fam == "v4" and self.connect_v4_s:
            return _timeout(self.timeout, self.connect_v4_s)
        if self.familia == "v4" and fam == "v6":
            return _timeout(self.timeout, CONNECT_V6_FB_S)           # respaldo: un v6 tambien caido no cuesta 5 s
        return self.timeout

    def _cliente(self, fam):
        c = self._c.get(fam)
        if c is None:
            with self._lk:
                c = self._c.get(fam)
                if c is None:
                    c = self._c[fam] = self._fab(fam, self._timeout_de(fam))
        return c

    def _inc(self, k):
        with self._lk:
            self.cont[k] += 1

    @property
    def pegajoso(self):
        return self._pegajoso

    def estado_vivo(self):
        """Foto (bajo lock) del estado para el hilo de avisos: dict(pegajoso, fallos_seguidos, episodios, recuperaciones, sonda_ok_n). Solo lectura; no hace red."""
        with self._lk:
            return dict(pegajoso=self._pegajoso, fallos_seguidos=self._fallos_seguidos, episodios=self.cont["fallback_episodios"],
                        recuperaciones=self.cont["recuperaciones_v4"], sonda_ok_n=self.sonda_ok_n,
                        fallos_conexion=self.cont["fallback_conexion"])          # TODOS los fallos de conexion v4 (`fallback_omitido_limite` es un subconjunto: no se suma)

    def info_familia(self):
        """-> dict(familia, fallback) del ULTIMO envio de este hilo (la INTENTADA si fallo; None/None si no hubo envio o se borro con `preparar_envio`)."""
        return dict(getattr(self._tl, "ultima", None) or dict(familia=None, fallback=None))

    def _lanza_sonda(self):
        """Dentro de `_lk` (el mismo lock que la limpia al recuperar). Si `Thread.start()` falla: `_hilo_sonda=None` y se reintenta en la siguiente peticion; nunca bloquea el envio."""
        with self._lk:
            if not self._pegajoso or self._hilo_sonda is not None or self._parar.is_set():
                return
            t = threading.Thread(target=self._bucle_sonda, daemon=True, name="clob_ip_sonda_v4")
            self._hilo_sonda = t
            try:
                t.start()
            except Exception:
                self._hilo_sonda = None
                self.cont["error_lanzar_sonda"] += 1

    def _fallo_conexion_v4(self, url):
        """Un fallo de CONEXION v4 (la peticion ya se repite por v6). Pegajoso solo al llegar a `fallos_pegajoso` seguidos."""
        with self._lk:
            ahora = time.monotonic()
            if self._fallos_seguidos and ahora - self._t_ultimo_fallo > RACHA_CADUCA_S:
                self._fallos_seguidos = 0                          # racha caducada: un fallo a >60 s del anterior no es "seguido"
            self._t_ultimo_fallo = ahora
            self.cont["fallback_conexion"] += 1
            self._fallos_seguidos += 1
            n_fallos = self._fallos_seguidos                       # valor capturado bajo lock (el aviso no lo relee)
            primero = (not self._pegajoso) and n_fallos >= self.fallos_pegajoso
            if primero:
                self._pegajoso = True
                self.cont["fallback_episodios"] += 1
                u = urlparse(url or "")
                self._base = (u.scheme or "https", u.hostname or "clob.polymarket.com", u.port or (80 if u.scheme == "http" else 443))
            sticky = self._pegajoso
        if sticky:
            self._lanza_sonda()

    def _sonda_get(self):
        """GET /time por el cliente v4 REAL (TCP+TLS+HTTP/2), timeout <= CONNECT_V4_S: la MISMA ruta y plazo que una orden; si responde, ademas lo CALIENTA."""
        esq, host, port = self._base
        r = self._cliente("v4").request(method="GET", url=f"{esq}://{host}:{port}/time", timeout=self.connect_v4_s or 0.4)
        return r.status_code < 500

    def _bucle_sonda(self):
        racha = 0
        while not self._parar.wait(self._sonda_s if racha == 0 else min(1.0, self._sonda_s)):
            try:
                esq, host, port = self._base
                ok = bool(self._sonda(host, port)) if self._sonda is not None else self._sonda_get()
            except Exception:
                ok = False
            racha = racha + 1 if ok else 0
            if racha >= self.sonda_ok_n:
                with self._lk:
                    self._pegajoso = False
                    self._fallos_seguidos = 0
                    self._hilo_sonda = None                        # atomico con `_pegajoso=False`: un fallback posterior lanza su propia sonda
                    self.cont["recuperaciones_v4"] += 1
                return
        with self._lk:
            self._hilo_sonda = None

    def request(self, method=None, url=None, **kw):
        fam, fb = self.familia, False
        if fam == "v4" and self._pegajoso:
            fam, fb = "v6", True                                    # fallback pegajoso: directo por v6, sin pagar otro connect timeout
            if self._hilo_sonda is None:
                self._lanza_sonda()                                 # sonda caida/no lanzada: se reintenta en cada peticion
        self._tl.ultima = dict(familia=fam, fallback=fb)            # familia INTENTADA: si la peticion falla, info_familia() no arrastra la del envio anterior
        try:
            r = self._cliente(fam).request(method=method, url=url, **kw)
        except self._conn_exc:
            if self.familia != "v4" or fam != "v4":
                raise
            self._fallo_conexion_v4(url)                            # la conexion v4 no llego a establecerse: nada enviado, repetir por v6 es seguro
            lim = getattr(_tl_lim, "ts", None)
            if lim is not None:
                resta = lim - time.time()
                if resta < MIN_REINTENTO_S:
                    self._inc("fallback_omitido_limite")            # sin tiempo hasta el limite de envio: NO se reintenta (una orden tardia por v6 no es la orden que se decidio)
                    raise
                kw = self._acota(kw, resta)                         # el reintento v6 (connect y lectura) no pasa del limite de envio
            fam, fb = "v6", True
            self._tl.ultima = dict(familia=fam, fallback=fb)
            r = self._cliente(fam).request(method=method, url=url, **kw)
        if fam == "v4" and self._fallos_seguidos:
            with self._lk:
                self._fallos_seguidos = 0                           # v4 conecto: se acabo la racha de fallos
        self._inc("uso_" + fam)
        return r

    def _acota(self, kw, resta):
        """kwargs del reintento v6 con SOLO el CONNECT acotado a lo que resta hasta el limite (min(1 s, resta)); lectura/escritura/pool NORMALES (`self.timeout`, 5 s): una vez que la orden sale hay que esperar su respuesta (abandonarla por ReadTimeout dejaria una
        posicion real sin registrar). Si el connect no cabe (resta < 50 ms) el llamador no reintenta. Sin deadline no se llama."""
        kw = dict(kw)
        import httpx
        kw["timeout"] = httpx.Timeout(self.timeout, connect=min(CONNECT_V6_FB_S, resta))
        return kw

    def close(self):
        self._parar.set()
        for c in list(self._c.values()):
            try:
                c.close()
            except Exception:
                pass


def _proxy_para(host):
    """True si el entorno obliga a usar proxy para `host` (httpx lo aplicaria con Client(); con un transport explicito se perderia)."""
    import urllib.request as ur
    p = ur.getproxies()
    return bool((p.get("https") or p.get("all")) and not ur.proxy_bypass_environment(host))


def instalar_en_sdk(familia=None, helpers=None, timeout=5.0, fabrica=None, sonda=None, host="clob.polymarket.com"):
    """Sustituye `helpers._http_client` (httpx GLOBAL del SDK) por un `ClienteIP` y cierra (best-effort) el sustituido. Idempotente y con lock de modulo (hilos concurrentes: un solo cliente). Con proxy en el entorno NO sustituye (estado sdk=False, motivo). -> dict de estado."""
    fam = familia or familia_vigente()
    if fam not in FAMILIAS:
        raise ValueError(f"familia IP {fam!r} no en {FAMILIAS}")
    if helpers is None:
        from py_clob_client_v2.http_helpers import helpers
    with _lk_inst:
        actual = getattr(helpers, "_http_client", None)
        if isinstance(actual, ClienteIP) and actual.familia == fam:
            return estado()
        if _proxy_para(host):
            _estado.clear()
            _estado.update(sdk=False, familia=None, motivo="proxy_en_entorno")
            return estado()
        helpers._http_client = ClienteIP(fam, timeout=timeout, fabrica=fabrica, sonda=sonda)
        try:
            if actual is not None and hasattr(actual, "close"):
                actual.close()
        except Exception:
            pass
        _estado.clear()
        _estado.update(sdk=True, familia=fam, timeout_s=timeout, connect_v4_s=CONNECT_V4_S if fam == "v4" else None, modulo=getattr(helpers, "__name__", "?"))
        return estado()


def cliente_sdk(helpers=None):
    """El `ClienteIP` instalado como httpx global del SDK, o None. Nunca lanza."""
    try:
        if helpers is None:
            from py_clob_client_v2.http_helpers import helpers
        c = getattr(helpers, "_http_client", None)
        return c if isinstance(c, ClienteIP) else None
    except Exception:
        return None


def etiqueta_sdk(helpers=None):
    """Etiqueta del ultimo envio de ESTE hilo por el cliente del SDK: 'v4' | 'v6' | 'v6fb' (v6 por fallback) | 'auto'; None si el cliente no es ClienteIP o no hubo envio desde `preparar_envio`. Nunca lanza."""
    try:
        if helpers is None:
            from py_clob_client_v2.http_helpers import helpers
        c = getattr(helpers, "_http_client", None)
        if not isinstance(c, ClienteIP):
            return None
        i = c.info_familia()
        if i.get("familia") is None:
            return None
        return "v6fb" if i.get("fallback") else i["familia"]
    except Exception:
        return None


def estado():
    return dict(_estado)
