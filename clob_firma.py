"""clob_firma.py -- firma CLOB por MERCADO (Polymarket Protocol V1/V2). FASE 1 (2-Dic, OK Javi): SOLO la usa el ejecutor de
PRECIERRE/NAIVE (`resolution_sniper_precierre_executor.py`). Ningun otro proceso la importa para firmar.

Por que: desde 2026-12-01 19:00Z los mercados cripto nuevos son `version:"v2"` (gamma `version`/`positionIds`, CLOB `/clob-markets`
`v`). El SDK del venv (py_clob_client_v2 1.0.1) los firma contra ExchangeV2 con token_id -> `400 invalid POLY_1271`. Los mercados v1
siguen existiendo: la version se decide POR MERCADO.

Piezas: `mercado_version.py` (de B, con el arreglo v1/positionIds y el lock) y `vendor_sdk122/` (py_clob_client_v2 1.2.2, sha256 por
fichero, carga aislada).
  - v2 -> el token va como `position_id` (ExchangeV3 0xe3333700..., dominio "Polymarket CTF Exchange" version "3").
  - v1 -> `token_id` con version de orden 2 FORZADA (ExchangeV2 / neg-risk V2, dominio "2") = lo que firma hoy el 1.0.1.
  - La firma de cada mercado se COMPRUEBA UNA vez en el calentamiento (orden ficticia que no se envia: exchange/dominio de su
    version); la cache solo guarda mercados comprobados y la ruta caliente no repite la comprobacion.

Cache de version SOLO EN MEMORIA del proceso: `preparar(tok, cm, cliente, limite)` la resuelve FUERA de la ruta caliente (calentamiento
de cada ventana, reutilizando la respuesta de `/clob-markets` que ya pide precierre: +1 GET a gamma). La firma solo lee la cache y, si
falta, lanza `ErrVersion("version_no_en_cache")` sin red: SIN VERSION NO SE OPERA ESE MERCADO. Sin negativos; los fallos de `preparar`
lanzan ErrVersion con su causa. Se podan los tokens de mercados cerrados hace >1 h.

SDK: `instalar_sdk()` al arrancar el proceso y otra vez justo antes de cada import perezoso del SDK (idempotente). Si falla al
arrancar, se bloquea el 1.0.1 en ESTE proceso para que el reintento pueda instalar el vendorizado. Si el 1.0.1 ya esta cargado ->
`ErrSDKOtroCargado` (fail-loud: `avisar_estructural`, Telegram con latch). Importar este modulo no tiene efectos.
Fees: NO se tocan aqui."""
import copy
import fcntl
import json
import os
import sys
import threading
import time
from pathlib import Path

import mercado_version as MV

RAIZ = Path(__file__).resolve().parent
RAIZ_SDK = RAIZ / "vendor_sdk122"
VERSION_SDK_V1 = 2          # version de orden del SDK para mercados v1 (ExchangeV2 / neg-risk V2, dominio "2")
LATCH_AVISOS = RAIZ / "logs" / "clob_firma_avisos_latch.json"     # logs/ esta en .gitignore (latch, .lock y .tmp)
REAVISO_S = 24 * 3600
ErrVersion = MV.ErrVersion


class ErrSDK(ErrVersion, ImportError):
    """Fallo ESTRUCTURAL del SDK vendorizado (no instalable, alterado, otro SDK cargado): afecta a todo el proceso. Fail-loud."""


class ErrSDKOtroCargado(ErrSDK):
    """Ya hay un py_clob_client_v2 NO vendorizado en el proceso (no se mezclan SDK)."""


_lk = threading.Lock()


def sdk_vendorizado_activo() -> bool:
    m = sys.modules.get(MV.SDK)
    return m is not None and str(getattr(m, "__file__", "")).startswith(str(RAIZ_SDK.resolve()) + "/")


def instalar_sdk():
    """Instala (idempotente, barato si ya esta) el SDK 1.2.2 vendorizado y verificado por hash. Solo lanza ErrSDK."""
    if sdk_vendorizado_activo():
        return sys.modules[MV.SDK]
    with _lk:
        previo = sys.modules.get(MV.SDK)
        if previo is not None and not sdk_vendorizado_activo():
            raise ErrSDKOtroCargado(f"{MV.SDK} ya cargado desde {getattr(previo, '__file__', '?')}: no se mezclan SDK")
        try:
            h = json.loads((RAIZ_SDK / "SDK_HASHES.json").read_text())["ficheros"]
        except Exception as e:
            raise ErrSDK(f"SDK_HASHES.json ilegible: {type(e).__name__}: {e}") from e
        try:
            sdk = MV.cargar_sdk(str(RAIZ_SDK), h)
            _retirar_bloqueo()
            return sdk
        except Exception as e:                     # todo fallo de instalacion es estructural
            raise ErrSDK(f"carga del SDK vendorizado fallida: {type(e).__name__}: {e}") from e


class _Bloqueo101:
    """Buscador que, SOLO en este proceso y solo si la instalacion de arranque fallo, impide importar el py_clob_client_v2 de
    site-packages (1.0.1): asi un import perezoso no lo carga y el reintento de `instalar_sdk()` puede instalar el vendorizado
    (cargar_sdk pone su buscador DELANTE de este). Se retira al instalar."""

    def find_spec(self, fullname, path=None, target=None):
        if fullname == MV.SDK or fullname.startswith(MV.SDK + "."):
            raise ErrSDK(f"{fullname}: SDK vendorizado no instalado y el 1.0.1 esta bloqueado en este proceso")
        return None


def _retirar_bloqueo():
    for f in [f for f in sys.meta_path if isinstance(f, _Bloqueo101)]:
        sys.meta_path.remove(f)


def instalar_temprano(log=print, origen="arranque") -> bool:
    """Arranque del proceso: instala el SDK antes de cualquier import del SDK. Nunca lanza; si falla, registra, avisa y bloquea el
    1.0.1 en este proceso (si no estaba ya cargado) para que el reintento antes de firmar pueda instalar el vendorizado."""
    try:
        instalar_sdk()
        return True
    except Exception as e:
        if MV.SDK not in sys.modules and not any(isinstance(f, _Bloqueo101) for f in sys.meta_path):
            sys.meta_path.insert(0, _Bloqueo101())
        try:
            log(f"[clob_firma] AVISO: SDK vendorizado NO instalado ({type(e).__name__}: {e}): se reintentara antes de firmar")
        except Exception:
            pass
        avisar_estructural(e if isinstance(e, ErrSDK) else ErrSDK(str(e)), origen)
        return False


# ------------------------------------------------------------------------------------------------ cache de version (memoria)
_mem = {}                   # token -> InfoMercado
_lk_mem = threading.Lock()
_tls = threading.local()


def _http_get(url, params, timeout=2.5):
    """GET con requests.Session persistente por hilo. timeout = (conexion <= 2 s, lectura): requests acota cada fase (la lectura
    por paquete, no el total), asi que el GET no esta acotado de forma estricta por `limite`; lo estricto es no escribir la cache
    pasado `limite` (preparar lo comprueba al final)."""
    ses = getattr(_tls, "ses", None)
    if ses is None:
        import requests
        ses = _tls.ses = requests.Session()
    r = ses.get(url, params=params, timeout=(min(timeout, 2.0), timeout))
    r.raise_for_status()
    return r.json()


def en_cache(tok):
    return _mem.get(str(tok).strip()) if tok is not None else None


_fin = {}                   # token -> epoch de cierre del mercado (gamma endDate), para podar _mem
PODA_TRAS_CIERRE_S = 3600


def _epoch(iso):
    try:
        from datetime import datetime
        return datetime.fromisoformat(str(iso).replace("Z", "+00:00")).timestamp()
    except Exception:
        return None


def _podar(ahora):
    with _lk_mem:
        for t in [t for t, f in _fin.items() if f is not None and f < ahora - PODA_TRAS_CIERRE_S]:
            _mem.pop(t, None)
            _fin.pop(t, None)


def expulsar(tok):
    """Quita de la cache el mercado del token (sus dos tokens): nada mas se firma con esa version hasta re-prepararlo."""
    with _lk_mem:
        info = _mem.pop(str(tok).strip(), None) if tok is not None else None
        for t in (info.tokens if info is not None else ()):
            _mem.pop(t, None)
            _fin.pop(t, None)


def preparar(tok, cm=None, cliente=None, limite=None):
    """FUERA de la ruta caliente: resuelve la version del mercado del token, la contrasta con CLOB y COMPRUEBA UNA VEZ que el
    cliente la firma con el exchange/dominio correctos (firma de una orden ficticia que NO se envia); solo entonces la guarda en la
    cache. `cm` = respuesta de `/clob-markets/{cond}` si el llamador ya la tiene (si no, se pide al cliente tras leer gamma).
    `limite` (epoch): gamma y, si falta `cm`, `/clob-markets` van con requests y timeout por fase min(2,5 s, limite - ahora) (ver
    _http_get: no es un tope estricto del total); la respuesta de `/clob-markets` se carga en la cache de mercado del cliente sin
    otro GET. Lo estricto: la cache NO se escribe pasado `limite`.
    Devuelve el InfoMercado; ante cualquier fallo lanza ErrVersion con la CAUSA (no se cachea nada)."""
    if tok is None or not str(tok).strip():
        raise ErrVersion("token_vacio")
    tok = str(tok).strip()
    ahora = time.time()
    _podar(ahora)
    if en_cache(tok) is not None:
        return en_cache(tok)
    if cliente is None:
        raise ErrVersion("sin_cliente_para_verificar_firma")

    def _plazo():
        t = 2.5 if limite is None else min(2.5, limite - time.time())
        if t <= 0:
            raise ErrVersion("fuera_de_plazo")
        return t
    try:
        r = _http_get(f"{MV.GAMMA}/markets", {"clob_token_ids": tok}, timeout=_plazo())
    except ErrVersion:
        raise
    except Exception as e:
        raise ErrVersion(f"gamma_fallo:{type(e).__name__}:{str(e)[:80]}") from e
    if not isinstance(r, list) or len(r) != 1:
        raise ErrVersion(f"gamma_por_token_{len(r) if isinstance(r, list) else 'no_lista'}_mercados")
    info = MV.info_de_gamma(r[0])
    if tok not in info.tokens:
        raise ErrVersion("token_no_pertenece_al_mercado")
    if cm is None:                               # sin depender del httpx del SDK (timeout no acotable por peticion)
        try:
            cm = _http_get(f"{MV.CLOB}/clob-markets/{info.condition_id}", None, timeout=_plazo())
        except ErrVersion:
            raise
        except Exception as e:
            raise ErrVersion(f"clob_markets_fallo:{type(e).__name__}:{str(e)[:80]}") from e
        MV.verificar_clob(info, cm)
        try:                                     # misma carga que get_clob_market_info: la firma no hara otro GET
            cliente.cargar_market_info(info.condition_id, cm)
        except ErrVersion:
            raise
        except Exception as e:
            raise ErrVersion(f"clob_markets_esquema:{type(e).__name__}:{str(e)[:80]}") from e
    else:
        MV.verificar_clob(info, cm)
    try:
        cliente.verificar_firma(info, tok)
    except ErrVersion:
        raise
    except Exception as e:
        raise ErrVersion(f"firma_ficticia_fallo:{type(e).__name__}:{str(e)[:80]}") from e
    if limite is not None and time.time() >= limite:
        raise ErrVersion("fuera_de_plazo_al_guardar")
    fin = _epoch(r[0].get("endDate"))
    if fin is None:                              # sin fin no se puede podar: no se cachea (causa visible)
        raise ErrVersion("gamma_sin_enddate")
    with _lk_mem:
        for t in info.tokens:
            _mem[t] = info
            _fin[t] = fin
    return info


# ------------------------------------------------------------------------------------------------ firma
def adaptar(order_args, options, opciones_cls):
    """(order_args, options) del llamador -> (args, options, info) para el SDK 1.2.2 segun la version del MERCADO del token, leida SOLO
    de la cache (sin red). No muta los objetos del llamador. ErrVersion ante cualquier duda."""
    pos = getattr(order_args, "position_id", None)
    tok = getattr(order_args, "token_id", None)
    if (pos is None) == (tok is None):
        raise ErrVersion("orden_sin_token_o_con_token_y_position_id")
    tok = str(pos if pos is not None else tok).strip()
    info = en_cache(tok)
    if info is None:
        raise ErrVersion("version_no_en_cache")
    return _convertir(info, tok, pos, order_args, options, opciones_cls)


def _convertir(info, tok, pos, order_args, options, opciones_cls):
    if tok not in info.tokens:
        raise ErrVersion("token_no_pertenece_al_mercado")
    v_llamador = getattr(options, "version", None) if options is not None else None
    nr_llamador = getattr(options, "neg_risk", None) if options is not None else None
    args = copy.copy(order_args)
    opts = copy.copy(options) if options is not None else opciones_cls()
    if info.version == "v2":
        if v_llamador not in (None, 3):
            raise ErrVersion(f"mercado_v2_pero_version_pedida={v_llamador}")
        if nr_llamador:
            raise ErrVersion("mercado_v2_con_neg_risk_pedido")
        args.token_id, args.position_id = None, tok
        opts.version = None                      # position_id => el SDK fija version 3 (ExchangeV3)
        opts.neg_risk = False
    elif info.version == "v1":
        if pos is not None:
            raise ErrVersion("mercado_v1_con_position_id")
        if v_llamador not in (None, VERSION_SDK_V1):
            raise ErrVersion(f"mercado_v1_pero_version_pedida={v_llamador}")
        if nr_llamador is not None and bool(nr_llamador) != info.neg_risk:
            raise ErrVersion(f"neg_risk_pedido={bool(nr_llamador)}_difiere_de_gamma={info.neg_risk}")
        opts.version = VERSION_SDK_V1            # = lo que firma hoy el 1.0.1 (neg_risk: si no lo da el llamador, el SDK lo lee del CLOB)
    else:
        raise ErrVersion(f"version_desconocida:{info.version!r}")
    return args, opts, info


def comprobar_firmada(signer, signed, info, tok):
    """La orden lleva el token del mercado y su firma es la del exchange/dominio de la version del mercado (ECDSA deterministica:
    se recalcula con el mismo firmante). Si no => ErrVersion."""
    if str(getattr(signed, "tokenId", "")) != str(tok):
        raise ErrVersion("la_orden_firmada_no_lleva_el_token_del_mercado")
    from py_clob_client_v2.order_utils.exchange_order_builder_v2 import ExchangeOrderBuilderV2
    kw = {} if info.dominio_version == MV.DOMINIO_V1 else dict(domain_version=info.dominio_version)
    b = ExchangeOrderBuilderV2(info.exchange, 137, signer, **kw)
    if b.build_order_signature(MV.typed_data(signed, info)) != getattr(signed, "signature", None):
        raise ErrVersion(f"firma_no_corresponde_a_{info.exchange}_dominio_{info.dominio_version}")
    return signed


_clase = [None]


def clase_cliente():
    """Subclase de ClobClient (SDK vendorizado) cuya firma pasa SIEMPRE por `adaptar` + `comprobar_firmada`."""
    if _clase[0] is not None:
        return _clase[0]
    if not sdk_vendorizado_activo():
        raise ErrSDK("sdk_vendorizado_no_instalado: llamar a clob_firma.instalar_sdk() antes de importar py_clob_client_v2")
    from py_clob_client_v2 import ClobClient, PartialCreateOrderOptions

    class ClienteFirmaPorMercado(ClobClient):
        """ClobClient 1.2.2 que decide la version de firma por MERCADO (ver clob_firma)."""

        def create_order(self, order_args, options=None):
            args, opts, _ = adaptar(order_args, options, PartialCreateOrderOptions)
            return super().create_order(args, opts)

        def create_market_order(self, order_args, options=None):
            # Ruta caliente: solo cache (sin red) + firma del SDK. La comprobacion exchange/dominio se hizo UNA vez por mercado en
            # `verificar_firma` (calentamiento): la cache solo contiene mercados cuya firma ya se comprobo.
            args, opts, _ = adaptar(order_args, options, PartialCreateOrderOptions)
            return super().create_market_order(args, opts)

        def cargar_market_info(self, condition_id, result):
            """Lo MISMO que ClobClient.get_clob_market_info hace con su respuesta (tick, neg_risk, fee y token->condition de los
            dos tokens), con una respuesta de `/clob-markets` ya obtenida (requests con timeout acotado): la firma no hara GET."""
            from py_clob_client_v2.clob_types import FeeInfo
            if not result or not result.get("t"):
                raise ErrVersion("clob_markets_sin_tokens")
            for token in result["t"]:
                if not token:
                    continue
                t = token["t"]
                self._ClobClient__token_condition_map[t] = condition_id
                self._ClobClient__tick_sizes[t] = str(result["mts"])
                self._ClobClient__neg_risk[t] = result.get("nr", False)
                fd = result.get("fd") or {}
                self._ClobClient__fee_infos[t] = FeeInfo(rate=fd.get("r", 0.0), exponent=fd.get("e", 0.0))

        def verificar_firma(self, info, tok):
            """Calentamiento: firma una orden FICTICIA (nunca se envia) con la conversion de este mercado y comprueba exchange/dominio."""
            from py_clob_client_v2 import MarketOrderArgsV2
            args, opts, _ = _convertir(info, tok, None, MarketOrderArgsV2(token_id=tok, amount=1.0, side="BUY", price=0.01),
                                       None, PartialCreateOrderOptions)
            comprobar_firmada(self.builder.signer, super().create_market_order(args, opts), info, tok)

        def _is_order_version_mismatch(self, resp):
            # La version de cada orden la fija clob_firma por mercado (no la cacheada del servidor): un "order_version_mismatch" no
            # debe disparar el GET /version extra del SDK dentro de post_order. La orden queda rechazada igual (el ejecutor lo loguea).
            return False

    _clase[0] = ClienteFirmaPorMercado
    return ClienteFirmaPorMercado


def crear_cliente(host, key, chain_id, creds, signature_type, funder):
    """Cliente autenticado que firma por mercado (instala el SDK vendorizado; ErrSDK si no se puede)."""
    instalar_sdk()
    _familia_ip_sdk()
    return clase_cliente()(host, key=key, chain_id=chain_id, creds=creds, signature_type=signature_type, funder=funder)


def _familia_ip_sdk():
    """4-Dic (OK Javi, FIRMA_JAVI_DUP_4dic p.3): el httpx GLOBAL del SDK vendorizado sale por IPv4 (`clob_ip`; env CLOB_IP_FAMILIA=v4|v6|auto, defecto v4). Fail-open SOLO del transporte: si no se puede instalar (o hay proxy en el
    entorno), aviso (Telegram, latch) y el SDK sigue con su cliente original (= comportamiento de antes); nunca se deja de operar por esto. Los cambios fallback/recuperada los avisa UN hilo daemon (`lanza_avisador_ip`, estado solo en memoria; nada en el camino de envio). Idempotente. Devuelve el estado de `clob_ip` o None."""
    try:
        import clob_ip
        e = clob_ip.instalar_en_sdk()
        if e.get("sdk"):
            lanza_avisador_ip()                      # hilo daemon de avisos (estado en memoria; ver AvisadorEstado)
        else:
            avisar(f"clob_ip:no_instalada:{e.get('motivo')}", f"⚠️ clob_firma: familia IP del SDK NO instalada ({e.get('motivo')}): PRECIERRE sigue con el cliente por defecto (IPv6)")
        return e
    except Exception as e:
        try:
            avisar(f"clob_ip:{type(e).__name__}", f"⚠️ clob_firma: familia IP del SDK NO instalada ({type(e).__name__}: {str(e)[:120]}): PRECIERRE sigue con el cliente por defecto (IPv6)")
        except Exception:
            pass
        return None


def preparar_envio_ip(limite_ts):
    """Antes del POST de una orden (mismo hilo): limite de reloj para el reintento v4->v6 y borrado de la familia del envio anterior. Nunca lanza."""
    try:
        import clob_ip
        clob_ip.preparar_envio(limite_ts)
    except Exception:
        pass


def fin_envio_ip():
    """Tras el POST: quita el limite de reloj del hilo (los GET posteriores, p. ej. get_order, conservan el reintento por v6). Nunca lanza."""
    try:
        import clob_ip
        clob_ip.fin_envio()
    except Exception:
        pass


def etiqueta_ip():
    """'v4' | 'v6' | 'v6fb' | 'auto' | None: familia del ULTIMO envio de este hilo por el SDK (para `notas` del trade). Nunca lanza."""
    try:
        import clob_ip
        return clob_ip.etiqueta_sdk()
    except Exception:
        return None


# ------------------------------------------------------------------------------------------------ fail-loud
def avisar_estructural(e, origen, enviar=None) -> bool:
    """Fail-loud de un ErrSDK: Telegram UNA vez por causa (latch, re-aviso a las 24 h). True si `e` es estructural. Nunca lanza."""
    if not isinstance(e, ErrSDK):
        return False
    avisar(f"{type(e).__name__}:{str(e)[:160]}", f"🚨 clob_firma ({origen}): SDK de firma NO disponible -> este proceso NO puede "
           f"firmar ordenes. {type(e).__name__}: {str(e)[:160]}", enviar)
    return True


_pool_avisos = [None]


def avisar(causa, texto, enviar=None):
    """Telegram UNA vez por `causa` en SEGUNDO PLANO (un hilo propio, en serie): quien avisa vuelve al instante, sin esperar al
    flock ni a Telegram (p. ej. el worker de envio de precierre). `causa` no debe llevar ids de mercado/ventana (latch). Devuelve
    el Future (los tests lo esperan); nunca lanza."""
    try:
        with _lk:
            if _pool_avisos[0] is None:
                from concurrent.futures import ThreadPoolExecutor
                _pool_avisos[0] = ThreadPoolExecutor(max_workers=1, thread_name_prefix="clob_firma_avisos")
        if enviar is None:                       # se resuelve AQUI (no en el hilo): el destino es el del momento del aviso
            from shadow_digest import enviar_telegram as enviar
        return _pool_avisos[0].submit(avisar_ya, causa, texto, enviar)
    except Exception:
        return None


MIN_ENTRE_ESTADOS_S = 300     # separacion minima entre dos avisos de cambio de estado de la familia IP
AVISO_PERIODO_S = 30.0        # el hilo de avisos mira el estado vivo cada ~30 s
AVISOS_IP_ACTIVOS = True      # (tests: False para no lanzar el hilo)
_avisador_ip = [None]


class AvisadorEstado:
    """Avisos de un estado ('ok' | 'degradado' | 'fallback') con estado SOLO en memoria del proceso (5.a review): nada se lee ni se escribe en LATCH_AVISOS (un proceso nuevo no hereda ni 'ya avisado' ni pendientes viejos). `vuelta()` compara el estado VIVO
    (`leer()`) con el ultimo avisado y, respetando `separacion_s` entre avisos, envia el estado ACTUAL (`textos(vivo)`; nunca uno guardado); si el envio falla, reintenta en la siguiente vuelta; un fallback que sigue tras `reavisa_s` se re-avisa. `leer()` None = sin dato."""

    def __init__(self, leer, textos, enviar=None, separacion_s=MIN_ENTRE_ESTADOS_S, reavisa_s=REAVISO_S, reloj=time.monotonic):
        self.leer, self.textos, self.enviar, self.separacion_s, self.reavisa_s, self.reloj = leer, textos, enviar, separacion_s, reavisa_s, reloj
        self.ultimo, self.t_ultimo = "ok", None                 # un proceso arranca sin nada avisado: el estado inicial es 'ok'

    def vuelta(self) -> bool:
        """-> True si se envio un aviso en esta vuelta. Nunca lanza."""
        try:
            vivo = self.leer()
            if vivo is None:
                return False
            ahora = self.reloj()
            if vivo == self.ultimo:
                if vivo == "ok" or ahora - self.t_ultimo < self.reavisa_s:
                    return False
            elif self.t_ultimo is not None and ahora - self.t_ultimo < self.separacion_s:
                return False                                    # demasiado pronto: se reevalua (con el estado de ENTONCES) en la siguiente vuelta
            enviar = self.enviar
            if enviar is None:
                from shadow_digest import enviar_telegram as enviar
            if enviar(self.textos(vivo)):
                self.ultimo, self.t_ultimo = vivo, ahora
                return True
        except Exception:
            pass
        return False

    def bucle(self, parar, periodo_s=AVISO_PERIODO_S):
        while not parar.wait(periodo_s):
            self.vuelta()


class LectorEstadoIP:
    """Estado vivo de la familia IP para el hilo de avisos: 'fallback' (pegajoso) | 'degradado' | 'ok' | None (sin cliente). 'degradado' = fallos de CONEXION v4 aislados (separados > 60 s: nunca activan el pegajoso, pero cada orden afectada paga 0,4 s):
    >= `min_fallos` en la ultima `ventana_s` (1 h); vuelve a 'ok' tras `ventana_s` sin nuevos fallos. Un episodio pegajoso que se recupera empieza de cero. `estado_vivo()` -> dict(pegajoso, fallos_conexion, ...) o None."""

    def __init__(self, estado_vivo, reloj=time.monotonic, ventana_s=3600.0, min_fallos=2):
        self.estado_vivo, self.reloj, self.ventana_s, self.min_fallos = estado_vivo, reloj, ventana_s, min_fallos
        self.total, self.crec, self.t_cambio, self.degradado, self.pegajoso = 0, [], None, False, False

    def __call__(self):
        e = self.estado_vivo()
        if e is None:
            return None
        ahora, total = self.reloj(), int(e.get("fallos_conexion", 0) or 0)
        if total > self.total:
            self.crec.append((ahora, total - self.total))
            self.t_cambio = ahora
        self.total = total
        self.crec = [(t, n) for t, n in self.crec if ahora - t < self.ventana_s]
        if e.get("pegajoso"):
            self.pegajoso = True
            return "fallback"
        if self.pegajoso:                                        # acaba de recuperarse de un episodio pegajoso: borron y cuenta nueva
            self.pegajoso, self.crec, self.degradado = False, [], False
        if sum(n for _, n in self.crec) >= self.min_fallos:
            self.degradado = True
        elif self.degradado and (self.t_cambio is None or ahora - self.t_cambio >= self.ventana_s):
            self.degradado = False
        return "degradado" if self.degradado else "ok"


def _estado_vivo_ip():
    import clob_ip
    c = clob_ip.cliente_sdk()
    return None if c is None else c.estado_vivo()


def _texto_estado_ip(vivo):
    import clob_ip
    c = clob_ip.cliente_sdk()
    e = c.estado_vivo() if c is not None else {}
    if vivo == "fallback":
        return (f"⚠️ clob_ip: la conexion IPv4 al CLOB falla (episodios={e.get('episodios')}, connect > {clob_ip.CONNECT_V4_S} s o rechazada): PRECIERRE sigue por IPv6 (+~25 ms) "
                f"hasta {e.get('sonda_ok_n')} GET /time seguidos por IPv4")
    if vivo == "degradado":
        return (f"⚠️ clob_ip: fallos de conexion IPv4 repetidos y aislados ({e.get('fallos_conexion')} en total, >= 2 en la ultima hora; sin llegar a fallback pegajoso): cada orden afectada paga "
                f"{clob_ip.CONNECT_V4_S} s de connect antes del reintento por IPv6")
    return "ℹ️ clob_ip: IPv4 recuperada (sin fallos de conexion nuevos / GET /time por IPv4 OK): PRECIERRE vuelve a IPv4 normal"


def lanza_avisador_ip():
    """UN hilo daemon de avisos de la familia IP por proceso (idempotente; lo lanza `_familia_ip_sdk` al instalar). Nada de avisos en `request()`/`post_order`. -> el hilo (o None). Nunca lanza."""
    try:
        if not AVISOS_IP_ACTIVOS:
            return None
        with _lk:
            if _avisador_ip[0] is not None and _avisador_ip[0].is_alive():
                return _avisador_ip[0]
            av = AvisadorEstado(LectorEstadoIP(_estado_vivo_ip), _texto_estado_ip)
            t = threading.Thread(target=av.bucle, args=(threading.Event(),), daemon=True, name="clob_ip_avisos")
            t.start()
            _avisador_ip[0] = t
            return t
    except Exception:
        return None


def esperar_avisos(timeout=30):
    """Espera a que se hayan procesado los avisos encolados hasta ahora (tests / salida ordenada)."""
    if _pool_avisos[0] is not None:
        _pool_avisos[0].submit(lambda: None).result(timeout=timeout)


def avisar_ya(causa, texto, enviar=None) -> bool:
    """Telegram UNA vez por `causa` (latch en fichero con flock, re-aviso a las 24 h). El latch SOLO se escribe si el envio devuelve
    verdadero (si Telegram falla, el siguiente aviso lo reintenta). True si se envio. Nunca lanza."""
    try:
        LATCH_AVISOS.parent.mkdir(parents=True, exist_ok=True)
        with open(str(LATCH_AVISOS) + ".lock", "a") as fl:
            fcntl.flock(fl, fcntl.LOCK_EX)
            try:
                latch = json.loads(LATCH_AVISOS.read_text())
            except Exception:
                latch = {}
            ahora = time.time()
            if ahora - float(latch.get(causa, 0)) >= REAVISO_S:
                if enviar is None:
                    from shadow_digest import enviar_telegram as enviar
                if not enviar(texto):
                    return False
                latch[causa] = ahora
                tmp = LATCH_AVISOS.with_name(LATCH_AVISOS.name + f".{os.getpid()}.tmp")
                tmp.write_text(json.dumps(latch))
                os.replace(tmp, LATCH_AVISOS)
                return True
    except Exception:
        pass
    return False
