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
    return clase_cliente()(host, key=key, chain_id=chain_id, creds=creds, signature_type=signature_type, funder=funder)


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
