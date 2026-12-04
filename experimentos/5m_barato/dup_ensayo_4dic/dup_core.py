#!/usr/bin/env python3
"""dup_core.py -- NUCLEO del ensayo DUP (DELETE pareado), 4-Dic-2026. STANDALONE: no modifica ni importa ningun modulo pineado de B-K (prio_cancel_bk.py);
reutiliza (import, sin editar) el nucleo YA revisado del paquete de medicion de `l` (pl_core: Ledger con fsync, clasificadores, locks, anclas).

Contiene: configuracion congelada (ficha FICHA_ENSAYO_DUP_PAREADO_4dic.md, sha256 eac76718...), plan determinista de slots, TRANSPORTE de DELETE fijado a una IP v4 de Cloudflare
(nunca v6 en las piernas A/B; la pierna V6 existe SOLO como brazo de control de una pierna), lanzamiento simultaneo por barrera, logueo de cabeceras Poly-RateLimit-*,
infraestructura de run (manifiesto, checkpoint atomico, log con hora, cobertura) y estadistica pura (Spearman, percentiles, KS, bootstrap por grupos).
SIN red al importar, SIN leer .env, SIN firmar. La clave solo entra por el `firmar` que inyecta el backend real (dup_backend_real.py), nunca aqui.
Lista BLANCA de peticiones del transporte: DELETE /order y GET /time. cancel-all, cancel-market-orders, DELETE /orders y cualquier otra ruta => Invariante (prohibido en ruta DUP)."""
import collections, dataclasses, fcntl, importlib.util, hashlib, ipaddress, json, math, os, random, re, shutil, socket, sys, threading, time, types

PL_DIR = '/root/polymarket-research/experimentos/5m_barato/l2_carrera_10nov/paquete_l'
if PL_DIR not in sys.path:
    sys.path.append(PL_DIR)
import pl_core as C                                   # noqa: E402  (nucleo puro revisado: sin red, sin firma)
from pl_core import Invariante, exigir                 # noqa: E402

VERSION = 'dup_ensayo_v1'
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
Z = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7'
BASE_OUT = Z + '/c_amplio_3dic/dup_ensayo'
FICHA = Z + '/c_amplio_3dic/FICHA_ENSAYO_DUP_PAREADO_4dic.md'
FICHA_SHA256 = 'eac767182002a983e2dc0581927c9e91007d7890b2cdd4ffa01da5e47f4465b1'
FIRMA = Z + '/c_amplio_3dic/FIRMA_JAVI_DUP_4dic.md'
HOST = 'clob.polymarket.com'
VOLUMEN_HC = '/mnt/HC_Volume_106538179'
FICHEROS_CODIGO = ('dup_core.py', 'dup_backend_real.py', 'dup_medicion_previa.py', 'dup_ensayo_real.py', 'dup_analiza.py')
PERMITIDOS_EN_DIR = FICHEROS_CODIGO + ('test_dup_ensayo.py', 'LEEME.md')

# ------------------------------------------------------------------------------------------------ configuracion congelada
@dataclasses.dataclass(frozen=True)
class CfgDup:
    wallet: str = C.WALLET_DEDICADA
    coins: tuple = ('ETH', 'SOL', 'XRP')
    precio: float = 0.01
    size: float = 5.0
    gtd_expira_s: int = 200                     # cota dura de vida en el exchange (seguro si el proceso muere)
    hold_min_s: float = 2.4                     # ficha 2.1: hold 2,4-2,5 s (get_order devuelve null hasta ~1,4 s tras el POST)
    hold_max_s: float = 2.5
    ask_min: float = 0.30                       # ficha 2.4: ask >= 0,30 y bid >= 0,05; bid_min 0,20 = mas estricto (modo `lejos` de B2/B3/B5: 315/315 sin relleno)
    bid_min: float = 0.20
    min_vida_mercado_s: float = 90.0            # ficha 2.4: a menos de 90 s del cierre NO se coloca
    prep_presupuesto_s: float = 40.0            # margen por la preparacion del lote (gate del canal de usuario) como en paquete_l
    libro_max_s: float = 1.0                    # libro REST mas viejo que esto = rancio => no se envia
    slot_s: float = 4.5                         # ficha 2.4: 1 slot cada 4-5 s
    sesiones: int = 3
    n_par_total: int = 60                       # por moneda (ficha 2.3)
    n_doble_total: int = 20
    n_ctrl_total: int = 15
    max_vivas: int = 2                          # ficha 3: maximo 2 ordenes vivas simultaneas
    tope_rellenos_sesion: int = 2               # A2
    tope_rellenos_total: int = 3                # A2
    tope_gasto_sesion: float = 0.10             # A2
    peor_caso_total: float = 0.20               # ficha 3: 4 rellenos x 0,05; invariante estructural (gasto_global + vivas x coste <= esto)
    timeout_delete_s: float = 1.5               # como ClientePropio (TIMEOUT_PROPIO_S)
    req_por_s: float = 6.0                      # tope global de peticiones con clave (POST+DELETE+lecturas), como paquete_l
    delete_por_s_max: float = 10.0              # <= 12,5 % del cubo Standard de cancelacion (80 tok/s, rafaga 120): criterio 5 de la ficha (<= 50 %)
    skew_max_ms: float = 5.0                    # separacion maxima entre los dos envios de un par; mayor => par invalido (se cuenta, no se descarta en silencio)
    pares_skew_malos_max: int = 3               # por sesion: mas => instrumento defectuoso => parada
    a4_umbral: float = 0.05                     # A4: DELETE invalidada/not found en > 5 % (con n >= min_den o >= abs_min eventos)
    a5_umbral: float = 0.02                     # A5: sin_respuesta/timeout > 2 %
    min_den: int = 20
    abs_min: int = 3
    ack_max_ms: int = 1000                      # ack POST > 1 s dos seguidos => parada ; ack > ack_max_duro_ms una sola vez => parada
    ack_max_duro_ms: int = 3000
    cancel_lecturas_estado: int = 8             # lecturas de get_order tras cancelar antes de declarar INDETERMINADA (como B5 v21)
    cancel_lectura_espera_s: float = 0.5
    no_existe_min_s: float = 2.0               # una orden 'NO_EXISTE' + DELETE invalidada + ausente de abiertas solo cuenta como cerrada si han pasado >= esto desde su intencion/POST (get_order devuelve null hasta ~1,4 s)
    cancel_reintentos: int = 3                  # reintentos del DELETE de una orden NO cancelada por sus piernas (ruta individual DELETE /order)
    chrony_max_offset_s: float = 0.005          # A7: > 5 ms => no empezar / parar
    chrony_max_dispersion_s: float = 0.5
    salto_reloj_max_ms: float = 5.0             # A7: salto (wall - monotonic) entre dos slots
    hc_min_libre_gb: float = 10.0               # A7: libro5 en pausa por debajo
    raiz_min_libre_gb: float = 0.5              # espacio para escribir los logs de este ensayo
    carga_max_por_nucleo: float = 3.0           # A7: load5/nproc (parada a mitad de run)
    carga_max_inicio_por_nucleo: float = 1.5    # 4-Dic: chequeo INSTANTANEO tras reconciliar y antes de calentar/enviar ordenes nuevas; si no se cumple => A7 BLOCKED (la ESPERA con sondeo y la ventana de minutos la hace el lanzador externo dup_lanza_espera_carga.sh)
    lag_slot_max_ms: float = 25.0               # un slot cuyo lag de CPU (sleep de 5 ms) pre o post supera esto se marca `invalido_lag` en su fila slot_carga (solo marca; el analisis lo excluye; NO cambia A5)
    delete_tardio_tol_ms: float = 50.0          # si tras el hold now() > max(t_ack)+hold_s+tol el slot se marca `dele_tardio` (los DELETE salen tarde: instrumento no limpio; solo marca)
    franja_prohibida_utc: tuple = ((6, 0), (9, 15))   # [ini, fin) UTC: ningun slot arranca dentro (PARTIAL); el lanzador no arranca si now+max_minutos entra
    max_saltos_seguidos: int = 6                # slots seguidos sin mercado valido => BLOCKED
    max_minutos: float = 90.0                   # tope por sesion
    corte_eficiencia_pares: int = 40            # A8 (ficha 2.3): tras 40 pares/moneda
    corte_eficiencia_corr: float = 0.9
    corte_eficiencia_g_ms: float = 1.0
    seed: int = 20261204

    def __post_init__(self):
        exigir(self.precio <= 0.02 and self.size >= 5.0, 'precio/size fuera de rango (ficha: 0,01 y 5 acc)')
        exigir(self.max_vivas == 2, 'la ficha fija max 2 vivas')
        exigir(self.tope_rellenos_sesion * self.coste_orden <= self.tope_gasto_sesion + 1e-9, 'tope de rellenos x coste > tope de gasto de sesion')
        exigir((self.tope_rellenos_total + 1) * self.coste_orden <= self.peor_caso_total + 1e-9, 'peor caso (3 rellenos + 1 en vuelo) > 0,20 $')
        exigir(self.sesiones >= 1 and self.hold_min_s <= self.hold_max_s and self.hold_max_s <= 2.5 + 1e-9, 'hold/sesiones fuera de la ficha')
        exigir(self.coins and all(c in ('ETH', 'SOL', 'XRP') for c in self.coins), 'monedas fuera de la ficha (ETH/SOL/XRP)')

    @property
    def coste_orden(self): return round(self.size * self.precio, 6)

    def sha(self): return hashlib.sha256(json.dumps(dataclasses.asdict(self), sort_keys=True, default=str).encode()).hexdigest()


# ------------------------------------------------------------------------------------------------ plan determinista (aleatorizacion por hash(semilla|slot))
@dataclasses.dataclass(frozen=True)
class Slot:
    id: str          # 's{sesion}-{i:03d}'
    sesion: int
    i: int
    coin: str
    arm: str         # 'PAR' (2 ordenes gemelas, 1 DELETE por orden y via) | 'DOBLE' (1 orden, el MISMO DELETE por A y B) | 'CTRL' (1 orden, 1 DELETE por UNA via)
    ab: int          # PAR: 0 => O1 por A y O2 por B; 1 => al reves.  DOBLE/CTRL: sin uso (0)
    ctrl_leg: str    # CTRL: 'A' | 'B' | 'V6' ; '' en los demas
    hold_s: float
    n_ordenes: int


CTRL_ROTACION = ('A', 'V6', 'B', 'V6', 'A')        # alternancia v4/v6 en el control (la mitad v6 es la pierna de control, nunca una pierna del par)


def _h(*partes):
    return int(hashlib.sha256('|'.join(str(p) for p in partes).encode()).hexdigest(), 16)


def _reparto(total, sesiones):
    """Reparto entero de `total` en `sesiones` (los restos a las primeras): 20 DOBLE en 3 -> 7,7,6."""
    b, r = divmod(total, sesiones)
    return [b + (1 if k < r else 0) for k in range(sesiones)]


def cuota_sesion(cfg, sesion):
    """{coin: dict(par, doble, ctrl)} de la sesion (1..cfg.sesiones). 60/20/15 por moneda en 3 sesiones = 20 PAR + (7,7,6) DOBLE + 5 CTRL."""
    exigir(1 <= sesion <= cfg.sesiones, 'sesion fuera de rango')
    return {c: dict(par=_reparto(cfg.n_par_total, cfg.sesiones)[sesion - 1], doble=_reparto(cfg.n_doble_total, cfg.sesiones)[sesion - 1], ctrl=_reparto(cfg.n_ctrl_total, cfg.sesiones)[sesion - 1]) for c in cfg.coins}


def plan_sesion(cfg, sesion, excluir=()):
    """Lista ordenada y DETERMINISTA de slots de la sesion (orden = hash(semilla|sesion|clave): monedas y brazos intercalados). `excluir` (monedas descartadas por A3/A8) no genera slots;
    los ids son estables aunque se excluya una moneda (el indice sale de la posicion en el plan completo), asi un resume no cambia de id."""
    cu = cuota_sesion(cfg, sesion); items = []
    for c in cfg.coins:
        for arm, n in (('PAR', cu[c]['par']), ('DOBLE', cu[c]['doble']), ('CTRL', cu[c]['ctrl'])):
            for k in range(n):
                items.append((c, arm, k))
    items.sort(key=lambda t: _h(cfg.seed, sesion, t[0], t[1], t[2]))
    out = []
    for i, (c, arm, k) in enumerate(items):
        if c in excluir:
            continue
        sid = f's{sesion}-{i:03d}'
        u = (_h(cfg.seed, sid, 'hold') % 10**6) / 10**6
        out.append(Slot(id=sid, sesion=sesion, i=i, coin=c, arm=arm, ab=(_h(cfg.seed, sid, 'ab') & 1) if arm == 'PAR' else 0,
                        ctrl_leg=CTRL_ROTACION[k % len(CTRL_ROTACION)] if arm == 'CTRL' else '', hold_s=round(cfg.hold_min_s + (cfg.hold_max_s - cfg.hold_min_s) * u, 3),
                        n_ordenes=2 if arm == 'PAR' else 1))
    return out


# ------------------------------------------------------------------------------------------------ IPs de Cloudflare (nunca v6 en las piernas A/B)
CF_V4 = tuple(ipaddress.ip_network(n) for n in ('173.245.48.0/20', '103.21.244.0/22', '103.22.200.0/22', '103.31.4.0/22', '141.101.64.0/18', '108.162.192.0/18', '190.93.240.0/20', '188.114.96.0/20',
                                                '197.234.240.0/22', '198.41.128.0/17', '162.158.0.0/15', '104.16.0.0/13', '104.24.0.0/14', '172.64.0.0/13', '131.0.72.0/22'))
CF_V6 = tuple(ipaddress.ip_network(n) for n in ('2400:cb00::/32', '2606:4700::/32', '2803:f800::/32', '2405:b500::/32', '2405:8100::/32', '2a06:98c0::/29', '2c0f:f248::/32'))


def ip_cloudflare(ip, familia):
    try:
        a = ipaddress.ip_address(ip)
    except ValueError:
        return False
    if familia == 'v4':
        return a.version == 4 and any(a in n for n in CF_V4)
    return a.version == 6 and any(a in n for n in CF_V6)


def resolver_ips(host, familia, getaddrinfo=socket.getaddrinfo, veces=6, pausa_s=0.2, dormir=time.sleep):
    """IPs DISTINTAS que devuelve el DNS para `host` en la familia (varias resoluciones: el orden/subconjunto rota). Ordenadas. Lista vacia si falla."""
    af = socket.AF_INET if familia == 'v4' else socket.AF_INET6
    vistas = set()
    for k in range(veces):
        try:
            for a in getaddrinfo(host, 443, af, socket.SOCK_STREAM):
                vistas.add(a[4][0])
        except OSError:
            pass
        if k < veces - 1:
            dormir(pausa_s)
    return sorted(vistas)


def elegir_ips(v4, v6, ip_a=None, ip_b=None, ip_v6=None):
    """(ip_a, ip_b, ip_v6): DOS IPs v4 de Cloudflare DISTINTAS (override validado con --ip-a/--ip-b) y una v6 de Cloudflare para el brazo control. Fail-closed (Invariante) si no hay dos v4 distintas
    de Cloudflare: NO se degrada a la misma IP (el par dejaria de ser de IPs distintas)."""
    a, b = ip_a or (v4[0] if len(v4) > 0 else None), ip_b or (v4[1] if len(v4) > 1 else None)
    exigir(a and b and a != b, f'no hay dos IPs v4 distintas ({v4}); fuerce --ip-a/--ip-b')
    exigir(ip_cloudflare(a, 'v4') and ip_cloudflare(b, 'v4'), f'IP v4 fuera de los rangos de Cloudflare: {a}, {b}')
    v = ip_v6 or (v6[0] if v6 else None)
    exigir(v and ip_cloudflare(v, 'v6'), f'sin IP v6 de Cloudflare para el brazo control ({v6})')
    return a, b, v


# ------------------------------------------------------------------------------------------------ respuestas de DELETE
PAT_INVALIDADA = ("can't be found", 'cannot be found', 'can not be found', "couldn't be found", 'not found', 'already canceled', 'already cancelled', 'does not exist')
# Texto REAL del CLOB (4-Dic) para un DELETE de un oid inexistente: "order can't be found - already canceled or matched" (contiene 'matched' Y 'already canceled': es INVALIDADA).


def clasifica_resp(oid, resp):
    """Como prio_cancel_bk.clasifica_resp (pura; el modulo esta pineado y no se importa) con UNA divergencia DELIBERADA: se mira 'invalidada' ANTES que 'matched', porque el texto real del CLOB para un oid inexistente es
    "order can't be found - already canceled or matched" (lleva 'matched'; el original lo clasificaria casada_o_terminal). 'limpia' | 'invalidada' | 'casada_o_terminal' | 'otra' | 'sin_respuesta'. Un test compara ambas en el resto de casos."""
    if not isinstance(resp, dict):
        return 'sin_respuesta'
    o = str(oid).lower()
    can = [str(x).lower() for x in (resp.get('canceled') or [])]
    nc = resp.get('not_canceled') or {}
    if o in can and not nc:
        return 'limpia'
    txt = ''
    if isinstance(nc, dict):
        for k, v in nc.items():
            if str(k).lower() == o or len(nc) == 1:
                txt = str(v or '').lower()
                break
    if any(p in txt for p in PAT_INVALIDADA):
        return 'invalidada'
    if 'matched' in txt:
        return 'casada_o_terminal'
    return 'otra'


def clase_delete(oid, status, cuerpo_json, cuerpo_txt, hubo_exc):
    """Clase de UN DELETE /order: 'sin_respuesta' (excepcion/timeout) | 'http429' | 'auth' (401/403) | resultado de clasifica_resp (200 JSON) | por texto en 4xx/5xx
    ('invalidada' si not found/already canceled, 'casada_o_terminal' si matched, si no 'otra')."""
    if hubo_exc:
        return 'sin_respuesta'
    if status == 429:
        return 'http429'
    if status in (401, 403):
        return 'auth'
    if status == 200 and isinstance(cuerpo_json, dict):
        return clasifica_resp(oid, cuerpo_json)
    t = str(cuerpo_txt or '').lower()
    if any(p in t for p in PAT_INVALIDADA):
        return 'invalidada'
    if 'matched' in t:
        return 'casada_o_terminal'
    return 'otra'


def cabeceras_ratelimit(headers):
    """Poly-RateLimit-* y Retry-After (minusculas) de las cabeceras de una respuesta; {} si no hay (hoy /time publico no las trae; los DELETE con clave si deberian)."""
    try:
        return {str(k).lower(): str(v) for k, v in dict(headers).items() if str(k).lower().startswith('poly-ratelimit') or str(k).lower() == 'retry-after'}
    except Exception:
        return {}


def firma_error_v1_v2(texto):
    """A3: error de firma por version del mercado (`400 invalid POLY_1271` y afines)."""
    t = str(texto or '').lower()
    return 'poly_1271' in t or 'invalid signature' in t or 'invalid order signature' in t


# ------------------------------------------------------------------------------------------------ transporte de DELETE por IP fijada
PERMITIDOS = frozenset({('DELETE', '/order'), ('GET', '/time')})


def _misma_ip(a, b):
    try:
        return ipaddress.ip_address(str(a)) == ipaddress.ip_address(str(b))
    except ValueError:
        return False


class Transporte:
    """Una pierna: conexion HTTP/2 PROPIA (su pool TLS) fijada a UNA IP y a UNA familia. v4: local_address 0.0.0.0 e IP en rangos de Cloudflare; v6: '::'. El host real va en SNI/Host (el certificado se valida contra `host`).
    Solo DELETE /order y GET /time (lista blanca; cancel-all/cancel-market/DELETE /orders => Invariante). Tras CADA respuesta se verifica el peer: una pierna v4 que conectase a una IP v6 o distinta de la fijada queda
    `envenenada` (Invariante) y no se usa mas. `http` es inyectable (tests): objeto con .request(method=, url=, headers=, content=, extensions=)."""

    def __init__(self, nombre, familia, ip, host=HOST, http=None, timeout_s=1.5):
        exigir(familia in ('v4', 'v6'), 'familia v4|v6')
        exigir(ip_cloudflare(ip, familia), f'{nombre}: IP {ip} no es de Cloudflare {familia}')
        self.nombre, self.familia, self.ip, self.host, self.timeout_s = nombre, familia, ip, host, timeout_s
        self.envenenada = False
        self._tl = threading.local()
        if http is None:
            import httpx
            http = httpx.Client(http2=True, timeout=timeout_s, transport=httpx.HTTPTransport(http2=True, local_address='0.0.0.0' if familia == 'v4' else '::'))
        self.http = http
        self.n_envios = 0

    @property
    def base(self):
        return f'https://{self.ip}' if self.familia == 'v4' else f'https://[{self.ip}]'

    def preparar(self, metodo, ruta, cuerpo=None, firmar=None):
        """Construye TODO lo que no depende del reloj (cuerpo serializado, cabeceras firmadas) para que el envio sea inmediato. `firmar(ruta, cuerpo, serializado) -> dict de cabeceras` lo aporta el backend (HMAC L2)."""
        if (metodo, ruta) not in PERMITIDOS:
            raise Invariante(f'peticion {metodo} {ruta} PROHIBIDA en la ruta DUP (lista blanca: DELETE /order, GET /time)')
        exigir(not self.envenenada, f'{self.nombre}: pierna envenenada (peer inesperado)')
        ser = json.dumps(cuerpo, separators=(',', ':'), ensure_ascii=False) if cuerpo is not None else None
        h = dict(firmar(ruta, cuerpo, ser)) if (firmar and cuerpo is not None) else {}
        h['Host'] = self.host
        return dict(metodo=metodo, ruta=ruta, url=self.base + ruta, headers=h, content=ser.encode('utf-8') if ser is not None else None, oid=(cuerpo or {}).get('orderID'))

    def enviar(self, prep):
        """UN envio. Nunca lanza (salvo Invariante de peer): devuelve dict con t_send_ns/t_resp_ns (reloj local alineado) y mono, status, clase, cuerpo, cabeceras ratelimit, peer/local, http_version."""
        exigir((prep['metodo'], prep['ruta']) in PERMITIDOS, 'peticion fuera de la lista blanca')
        r = dict(leg=self.nombre, familia=self.familia, ip=self.ip, ruta=prep['ruta'], oid=prep['oid'])
        exc = None; resp = None
        r['t_send_ns'] = time.time_ns(); r['mono_send_ns'] = time.monotonic_ns()
        try:
            resp = self.http.request(method=prep['metodo'], url=prep['url'], headers=prep['headers'], content=prep['content'], extensions={'sni_hostname': self.host})
        except BaseException as e:            # timeout, reset, TLS...: sin_respuesta (el servidor pudo procesarla: NO se da por no enviada)
            exc = e
        r['t_resp_ns'] = time.time_ns(); r['mono_resp_ns'] = time.monotonic_ns()
        self.n_envios += 1
        r['rtt_ms'] = round((r['mono_resp_ns'] - r['mono_send_ns']) / 1e6, 3)
        cj, ct = None, ''
        if exc is None:
            r['status'] = resp.status_code; r['http_version'] = getattr(resp, 'http_version', None)
            try:
                ct = resp.text[:300]; cj = resp.json()
            except Exception:
                cj = None
            r['rl'] = cabeceras_ratelimit(resp.headers)
            ns = (getattr(resp, 'extensions', None) or {}).get('network_stream')
            try:
                sa = ns.get_extra_info('server_addr') if ns is not None else None; ca = ns.get_extra_info('client_addr') if ns is not None else None
            except Exception:
                sa = ca = None
            r['peer'] = f'{sa[0]}:{sa[1]}' if sa else None; r['local'] = f'{ca[0]}:{ca[1]}' if ca else None
            if not sa:                                              # FAIL-CLOSED: sin peer observable no se puede garantizar IP fijada ni 'nunca v6'
                self.envenenada = True; r['invariante'] = 'peer no observable (sin network_stream/server_addr): no se puede verificar la IP'
            elif not _misma_ip(sa[0], self.ip) or (self.familia == 'v4' and ':' in str(sa[0])):
                self.envenenada = True; r['invariante'] = f'peer {sa[0]} != IP fijada {self.ip} ({self.familia})'
        else:
            r['exc_tipo'] = type(exc).__name__; r['exc'] = str(exc)[:200]; r['status'] = getattr(exc, 'status_code', None)
        r['cuerpo'] = cj if isinstance(cj, (dict, list)) else None; r['cuerpo_txt'] = ct if cj is None else ''
        r['clase'] = clase_delete(prep['oid'], r.get('status'), cj, ct, exc is not None) if prep['ruta'] == '/order' else ('ok' if r.get('status') == 200 else 'otra')
        return r

    def calienta(self):
        """GET /time (publico, sin clave) por ESTA pierna: mantiene viva la conexion y mide el RTT base."""
        return self.enviar(self.preparar('GET', '/time'))


def lanzar_par(fa, fb, join_s=3.0):
    """Lanza fa() y fb() (cada una = un `Transporte.enviar` con todo preconstruido) en DOS hilos liberados por una barrera: los dos envios salen en el mismo instante (skew medido aparte por t_send_ns).
    Devuelve (ra, rb): dict de cada una; `sin_envio=True` si la barrera se rompio (no salio ninguna), `hilo_colgado=True` si no volvio a tiempo (puede haber salido: NO es 'no enviada')."""
    barrera = threading.Barrier(2, timeout=2.0); out = [None, None]

    def run(i, f):
        try:
            barrera.wait()
        except threading.BrokenBarrierError:
            out[i] = dict(sin_envio=True, clase='sin_respuesta', exc_tipo='BarreraRota'); return
        try:
            out[i] = f()
        except BaseException as e:
            out[i] = dict(clase='sin_respuesta', exc_tipo=type(e).__name__, exc=str(e)[:200], invariante=str(e)[:200] if isinstance(e, Invariante) else None)
    th = [threading.Thread(target=run, args=(0, fa), daemon=True), threading.Thread(target=run, args=(1, fb), daemon=True)]
    for t in th:
        t.start()
    for t in th:
        t.join(join_s)
    for i in (0, 1):
        if out[i] is None:
            out[i] = dict(clase='sin_respuesta', hilo_colgado=True, exc_tipo='HiloColgado')
    return out[0], out[1]


def skew_ms(ra, rb):
    """Separacion entre los dos envios (ms) o None si alguno no tiene t_send_ns."""
    if ra.get('t_send_ns') is None or rb.get('t_send_ns') is None:
        return None
    return abs(ra['t_send_ns'] - rb['t_send_ns']) / 1e6


# ------------------------------------------------------------------------------------------------ limitador
class Limitador:
    """Intervalo minimo entre peticiones (tope global req/s). Reloj y sleep inyectables."""
    def __init__(self, req_por_s, mono=time.monotonic, dormir=time.sleep):
        exigir(req_por_s > 0, 'req_por_s > 0')
        self.min_dt, self.mono, self.dormir, self.prox = 1.0 / req_por_s, mono, dormir, 0.0
        self.lock = threading.Lock(); self.n = 0

    def esperar(self, n=1):
        for _ in range(n):
            with self.lock:
                ahora = self.mono(); t = max(self.prox, ahora); self.prox = t + self.min_dt; espera = t - ahora; self.n += 1
            if espera > 0:
                self.dormir(espera)


# ------------------------------------------------------------------------------------------------ exclusion mutua con P1b / paquete_l / ejecutor B-K y confinamiento del --out
LOCKS_AJENOS = ('/tmp/p1b_lanza.lock', '/tmp/p1b_paquete.lock', '/tmp/siml_vivo.lock')      # los que toman p1b_lanza.py / p1b_paquete.py y SIM-L/KS (flock COMPARTIDO de exclusion_siml_p1b): con nuestro flock exclusivo P1b real y SIM-L se niegan a arrancar, y si alguno vive no empezamos
BASENAMES_CONFLICTO = frozenset({'experimento_maker_bk_f4.py', 'experimento_maker_bk.py', 'experimento_maker_h47.py', 'p1b_paquete.py', 'p1b_lanza.py', 'paquete_l.py', 'dup_ensayo_real.py', 'dup_medicion_previa.py'})


def _listar_proc(raiz='/proc'):
    """[(pid, ppid, argv)] de /proc; None si /proc no es legible (fail-closed en quien llama)."""
    out = []
    try:
        pids = [p for p in os.listdir(raiz) if p.isdigit()]
    except OSError:
        return None
    for p in pids:
        try:
            argv = open(f'{raiz}/{p}/cmdline', 'rb').read().split(b'\0')
            st = open(f'{raiz}/{p}/stat').read(); ppid = int(st[st.rindex(')') + 2:].split()[1])
        except (OSError, ValueError, IndexError):
            continue                                                    # proceso que acaba de morir
        out.append((int(p), ppid, [a.decode('utf-8', 'replace') for a in argv if a]))
    return out


def procesos_conflictivos(listar=None, propio=None):
    """[(pid, basename)] de procesos vivos con algun argumento cuyo BASENAME exacto es uno de BASENAMES_CONFLICTO (ejecutor B-K, P1b, paquete_l, otro DUP). Se excluyen el propio proceso y TODOS sus ancestros (nice/timeout/bash).
    /proc ilegible => [(-1, '__proc_ilegible__')] (fail-closed). Basename exacto: `test_experimento_maker_bk.py` (pytest) NO coincide."""
    todos = (listar or _listar_proc)()
    if todos is None:
        return [(-1, '__proc_ilegible__')]
    propio = os.getpid() if propio is None else propio
    ppid = {p: pp for p, pp, _a in todos}; excl = {propio}; cur = propio
    for _ in range(32):
        cur = ppid.get(cur)
        if not cur or cur <= 1:
            break
        excl.add(cur)
    return [(p, os.path.basename(a)) for p, _pp, argv in todos if p not in excl for a in argv if os.path.basename(a) in BASENAMES_CONFLICTO]


def tomar_locks_ajenos(rutas=LOCKS_AJENOS):
    """flock exclusivo NO bloqueante de los locks de P1b (lanzador y wrapper); se MANTIENEN mientras viva el proceso. -> (fds, motivos). Si alguno esta tomado o no se puede abrir => (None, motivos): fail-closed."""
    fds = []
    for r in rutas:
        try:
            fd = os.open(r, os.O_RDWR | os.O_CREAT, 0o600)
        except OSError as e:
            C.liberar_locks(fds); return None, [f'{r}: no se puede abrir ({type(e).__name__})']
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            os.close(fd); C.liberar_locks(fds); return None, [f'{r} tomado por otro proceso (P1b real vivo?)']
        fds.append(fd)
    return fds, []


def exclusion_mutua(listar=None, rutas=LOCKS_AJENOS):
    """(fds, motivos): sin procesos conflictivos (B-K, P1b, paquete_l, otro DUP) Y con los locks de P1b tomados. Motivos no vacios => no empezar (fail-closed)."""
    mot = [f'proceso conflictivo vivo: pid {p} {b}' for p, b in procesos_conflictivos(listar)]
    fds, m = tomar_locks_ajenos(rutas); mot += m
    if mot:
        C.liberar_locks(fds); return None, mot
    return fds, []


def exigir_out_en_base(out, prefijos, base=None):
    """El --out DEBE vivir dentro de BASE_OUT y llamarse `<prefijo>*` (ses* en (b), prev_* en (a)): es lo que lee el tope GLOBAL de rellenos/gasto (A2). Fuera => Invariante (sys.exit en main)."""
    base = os.path.realpath(base or BASE_OUT); real = os.path.realpath(out)
    exigir(os.path.dirname(real) == base and os.path.basename(real).startswith(tuple(prefijos)), f'--out {out} debe ser un subdirectorio directo de {base} con nombre {tuple(prefijos)}*')
    return real


def es_429_texto(x):
    """429 en el texto de un error (p.ej. `cancelar_crudo` -> 'PolyApiException: status=429 ...' / 'PolyApiException[status_code=429, ...]')."""
    t = str(x or '')
    return bool(re.search(r'status(?:_code)?\s*[=:]\s*429\b', t)) or bool(re.search(r'too many requests|rate[ -]?limit(?:ed)?\b', t, re.I))


# ------------------------------------------------------------------------------------------------ firma de Javi y entorno
def sha256_fichero(ruta):
    h = hashlib.sha256()
    with open(ruta, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def verificar_firma(ruta_firma=FIRMA, ruta_ficha=FICHA):
    """(ok, motivo). La FIRMA existe, su .sha256 coincide con su contenido, nombra el sha256 de la ficha y la ficha en disco tiene ESE sha256 (la ficha no cambio tras la firma). Fail-closed."""
    try:
        sfirma = sha256_fichero(ruta_firma); lado = open(ruta_firma + '.sha256').read().split()[0]; txt = open(ruta_firma, encoding='utf-8').read()
        sficha = sha256_fichero(ruta_ficha)
    except (OSError, IndexError) as e:
        return False, f'firma/ficha ilegible: {type(e).__name__}'
    if lado != sfirma:
        return False, 'FIRMA alterada (sha256 != .sha256)'
    if FICHA_SHA256 not in txt:
        return False, 'la FIRMA no nombra el sha256 de la ficha esperado'
    if sficha != FICHA_SHA256:
        return False, 'la ficha en disco cambio tras la firma'
    return True, 'ok'


def slots_a5(filas):
    """A5 por SLOT (4-Dic): (slots con >=1 DELETE sin_respuesta, slots con >=1 DELETE intentado) desde el LEDGER (la verdad). Las dos patas de un par (o el doble DELETE) de un mismo slot cuentan UNA vez: un stall comun a ambas IPs es UN evento, no dos fallos independientes."""
    sr, tot = set(), set()
    for r in filas:
        if r.get('k') != 'delete' or r.get('modo') == 'retry':
            continue                                                   # OJO: las filas sin_envio (barrera rota) cuentan como INTENTO y, si su clase es sin_respuesta, como FALLO del slot (si no, A5 seria fail-open con la barrera rota en cada slot)
        s = r.get('slot')
        if s is None:
            continue
        tot.add(s)
        if r.get('clase') == 'sin_respuesta':
            sr.add(s)
    return len(sr), len(tot)


def carga_inicio_ok(cfg, carga_fn):
    """Chequeo INSTANTANEO de carga antes de enviar ordenes nuevas (4-Dic). carga_fn() -> (load5, nproc) o OSError (ilegible = no ok). Devuelve (ok, motivo). No espera."""
    try:
        l5, nc = carga_fn()
    except OSError:
        return False, 'carga ilegible'
    if l5 / nc > cfg.carga_max_inicio_por_nucleo:
        return False, f'carga {l5:.1f}/{nc} = {l5 / nc:.2f} > {cfg.carga_max_inicio_por_nucleo}'
    return True, None


def en_franja_prohibida(cfg, t):
    """True si el instante t (datetime UTC) cae en [franja_prohibida_utc[0], [1]) (06:00-09:15Z: racimo pesado)."""
    hm = t.hour * 60 + t.minute
    (h0, m0), (h1, m1) = cfg.franja_prohibida_utc
    return h0 * 60 + m0 <= hm < h1 * 60 + m1


def sonda_carga(dormir_s=0.005, mono=time.perf_counter, dormir=time.sleep, loadavg=os.getloadavg, nproc=None):
    """Lag de CPU y carga en un instante (4-Dic): `lag_ms` = retraso de un sleep(dormir_s) (planificador/GIL/steal del proceso cliente), load1/5/15, load5 por nucleo y `steal` = ticks de steal acumulados de /proc/stat (None si ilegible). Solo mide: NO decide nada."""
    t0 = mono(); dormir(dormir_s); lag = (mono() - t0 - dormir_s) * 1000.0
    try:
        l1, l5, l15 = loadavg()
    except OSError:
        l1 = l5 = l15 = None
    nc = nproc or (os.cpu_count() or 1)
    steal = None
    try:
        with open('/proc/stat') as f:
            ln = f.readline().split()
        steal = int(ln[8]) if len(ln) > 8 else None
    except (OSError, ValueError):
        pass
    return dict(lag_ms=round(lag, 3), load1=l1, load5=l5, load15=l15, nproc=nc, load5_por_nucleo=(round(l5 / nc, 3) if l5 is not None else None), steal_ticks=steal)


def estado_entorno(cfg, carga=None, hc=None, raiz=None):
    """A7 (no empezar/parar): [motivos] vacios = ok. carga=(load5, nproc); hc/raiz = shutil.disk_usage. Inyectables (tests)."""
    mot = []
    try:
        l5 = carga[0] if carga else os.getloadavg()[1]; nc = carga[1] if carga else (os.cpu_count() or 1)
        if l5 / nc > cfg.carga_max_por_nucleo:
            mot.append(f'carga {l5:.1f}/{nc} nucleos > {cfg.carga_max_por_nucleo}')
    except OSError:
        mot.append('carga ilegible')
    try:
        du = hc or shutil.disk_usage(VOLUMEN_HC)
        if du.free / 1e9 < cfg.hc_min_libre_gb:
            mot.append(f'volumen HC libre {du.free / 1e9:.1f} GB < {cfg.hc_min_libre_gb}')
    except OSError:
        mot.append('volumen HC ilegible')
    try:
        du = raiz or shutil.disk_usage('/')
        if du.free / 1e9 < cfg.raiz_min_libre_gb:
            mot.append(f'raiz libre {du.free / 1e9:.2f} GB < {cfg.raiz_min_libre_gb}')
    except OSError:
        mot.append('raiz ilegible')
    return mot


def reloj_ok(cfg, ch):
    """A7: chrony sincronizado con |offset| <= 5 ms (ficha); reutiliza pl_core.reloj_sincronizado con los umbrales de ESTE ensayo."""
    return C.reloj_sincronizado(ch, types.SimpleNamespace(reloj_max_offset_s=cfg.chrony_max_offset_s, reloj_max_dispersion_s=cfg.chrony_max_dispersion_s))


class Abort(Exception):
    """Parada controlada del ensayo. codigo = A1..A8/INV; status = BLOCKED | FAILED | PARTIAL (benigno)."""
    def __init__(self, codigo, motivo, status='FAILED'):
        super().__init__(f'{codigo}: {motivo}'); self.codigo, self.motivo, self.status = codigo, motivo, status


# ------------------------------------------------------------------------------------------------ infraestructura de run
def pid_vivo(pid):
    try:
        os.kill(int(pid), 0)
        return True
    except (OSError, ValueError, TypeError):
        return False


class Corrida:
    """Directorio de un run: ledger.jsonl (idempotente, fsync), run_manifest.json (job, codigo, parametros, hashes de entrada, fechas, estado), checkpoint.json (atomico), run.log (hora UTC),
    resumen_parcial.json y informe_final.json. Reinicio: si el manifiesto dice RUNNING y su pid ya no existe, el run anterior murio sin informe => se anota como reinicio (PARTIAL del tramo previo) y se continua
    desde el ledger; si el pid sigue vivo => Invariante (instancia unica)."""
    def __init__(self, directorio, job_id, params, inputs, codigo_sha, reloj_ns=time.time_ns, stdout=True):
        self.dir = directorio; os.makedirs(directorio, exist_ok=True); self.P = lambda n: os.path.join(directorio, n)
        self.job_id, self.params, self.inputs, self.codigo_sha, self.r, self.stdout = job_id, params, inputs, codigo_sha, reloj_ns, stdout
        self.led = C.Ledger(self.P('ledger.jsonl')); self.logf = None; self.cont = collections.Counter(); self.reinicios = []
        prev = None; self.prev_manifest = None
        if os.path.exists(self.P('run_manifest.json')):
            try:
                prev = json.load(open(self.P('run_manifest.json')))
            except ValueError:
                prev = None
        if prev and prev.get('status') == 'RUNNING':
            exigir(not (pid_vivo(prev.get('pid')) and prev.get('pid') != os.getpid()), f'instancia previa viva (pid {prev.get("pid")})')
            self.reinicios = list(prev.get('reinicios', [])) + [dict(t_utc=self.ahora_iso(), pid_previo=prev.get('pid'), estado_previo='RUNNING sin informe => PARTIAL')]
        elif prev:
            self.reinicios = list(prev.get('reinicios', []))
        self.prev_manifest = prev                                               # manifiesto del tramo anterior (status/codigo_abort): arranque() lo mira para no reanudar tras A1/A4/A5/A6/INV
        self.t_inicio = (prev or {}).get('inicio_utc') or self.ahora_iso()
        self.manifiesto('RUNNING')

    def ahora_iso(self):
        return time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime(self.r() / 1e9)) + f'.{(self.r() // 1_000_000) % 1000:03d}Z'

    def log(self, msg, err=False):
        linea = f'{self.ahora_iso()} {"ERR " if err else ""}{msg}'
        try:
            if self.logf is None:
                self.logf = open(self.P('run.log'), 'a')
            self.logf.write(linea + '\n'); self.logf.flush()
        except (OSError, ValueError):
            print('LOG NO ESCRIBIBLE: ' + linea, file=sys.stderr, flush=True)
        if self.stdout:
            print(linea, file=sys.stderr if err else sys.stdout, flush=True)

    def manifiesto(self, status, extra=None):
        m = dict(job_id=self.job_id, version=VERSION, status=status, pid=os.getpid(), inicio_utc=self.t_inicio, fin_utc=None if status == 'RUNNING' else self.ahora_iso(), codigo_sha=self.codigo_sha,
                 parametros=self.params, entradas=self.inputs, reinicios=self.reinicios, escrituras_fallidas=self.led.fallos_escritura)
        if extra:
            m.update(extra)
        C.escribir_con_fallback(self.P('run_manifest.json'), m, f'dup_{self.job_id}_manifest.json')
        return m

    def checkpoint(self, d):
        C.escribir_con_fallback(self.P('checkpoint.json'), dict(d, t_utc=self.ahora_iso(), filas_ledger=len(self.led.filas)), f'dup_{self.job_id}_checkpoint.json')

    def cerrar(self):
        self.led.cerrar()
        try:
            if self.logf:
                self.logf.close()
        except Exception:
            pass


def sha_codigo(base=HERE, extra=()):
    h = hashlib.sha256()
    for n in FICHEROS_CODIGO:
        p = base + n
        h.update(n.encode() + b'\0' + (open(p, 'rb').read() if os.path.exists(p) else b'<falta>') + b'\0')
    for p in extra:
        h.update(os.path.basename(p).encode() + b'\0' + (open(p, 'rb').read() if os.path.exists(p) else b'<falta>') + b'\0')
    return h.hexdigest()


PY_REAL = '/root/polymarket-research/.venv/bin/python'                  # interprete del paquete_l / P1b: trae websockets, httpx+h2, requests y el SDK vendorizado se carga aparte
DEPENDENCIAS_REAL = ('websockets', 'httpx', 'h2', 'requests')            # websockets: canal de usuario (anclas + gate de envio); httpx+h2: transporte HTTP/2 de las piernas


def dependencias_faltantes(find_spec=importlib.util.find_spec):
    """Modulos de DEPENDENCIAS_REAL NO importables con el interprete actual. 4-Dic: la sesion 1 real se lanzo con el `python3` del sistema (sin `websockets`) y el hilo del canal de usuario murio en silencio
    ('Task exception never retrieved'): el gate de envio esperaba 6 s, daba 'sin_suscripcion' y el run abortaba A7 (0 ordenes). El canal funciona con el interprete del venv para ETH, SOL y XRP (no era V1/V2)."""
    out = []
    for m in DEPENDENCIAS_REAL:
        try:
            if find_spec(m) is None:
                out.append(m)
        except (ImportError, ValueError):
            out.append(m)
    return out


def exigir_aislamiento(base=HERE, find_spec=importlib.util.find_spec, flags=None, path=None):
    """Solo ejecucion con clave: `python3 -I`, sin -O (los invariantes de dinero no pueden depender de assert), sys.path sin '.', y el directorio del ensayo sin .py ajenos que sombreen modulos. Fail-closed (sys.exit)."""
    flags = flags or sys.flags; path = sys.path if path is None else path
    if not flags.isolated:
        sys.exit('ejecucion con clave exige `python3 -I`: NO envio')
    if flags.optimize:
        sys.exit('ejecucion con clave exige SIN -O/-OO: NO envio')
    if any(p in ('', '.') for p in path):
        sys.exit('sys.path contiene el directorio actual: NO envio')
    falta = dependencias_faltantes(find_spec)
    if falta:
        sys.exit(f'el interprete {sys.executable} no tiene {falta} (canal de usuario / HTTP2): usa `{PY_REAL} -I ...`: NO envio')
    extra = sorted(f for f in os.listdir(base) if f.endswith('.py') and f not in PERMITIDOS_EN_DIR)
    if extra:
        sys.exit(f'ficheros .py ajenos en el directorio del ensayo: {extra}: NO envio')


# ------------------------------------------------------------------------------------------------ estadistica pura (sin numpy)
def percentil(v, p):
    s = sorted(x for x in v if x is not None and x == x)
    if not s:
        return None
    k = (len(s) - 1) * p / 100.0; f = int(math.floor(k)); c = min(f + 1, len(s) - 1)
    return s[f] + (s[c] - s[f]) * (k - f)


def media(v):
    v = [x for x in v if x is not None and x == x]
    return sum(v) / len(v) if v else None


def resumen(v):
    v = [x for x in v if x is not None and x == x]
    return dict(n=len(v)) if not v else dict(n=len(v), media=media(v), p50=percentil(v, 50), p90=percentil(v, 90), p95=percentil(v, 95), max=max(v), min=min(v))


def _rangos(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]:
            j += 1
        for k in range(i, j + 1):
            r[o[k]] = (i + j) / 2.0 + 1
        i = j + 1
    return r


def spearman(x, y):
    """Spearman con empates por rango medio; None si n < 3 o varianza 0."""
    if len(x) != len(y) or len(x) < 3:
        return None
    rx, ry = _rangos(list(x)), _rangos(list(y)); mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    sxx = sum((a - mx) ** 2 for a in rx); syy = sum((b - my) ** 2 for b in ry)
    if sxx == 0 or syy == 0:
        return None
    return sum((a - mx) * (b - my) for a, b in zip(rx, ry)) / math.sqrt(sxx * syy)


def wilson(k, n, z=1.645):
    """IC Wilson (90 % por defecto) de una proporcion; None si n=0."""
    if n <= 0:
        return None
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); a = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return dict(p=p, lo=(c - a) / d, hi=(c + a) / d, n=n, k=k)


def ks_2samp(a, b):
    """Kolmogorov-Smirnov de dos muestras: (D, p asintotico). (None, None) si alguna esta vacia."""
    a, b = sorted(x for x in a if x is not None), sorted(x for x in b if x is not None)
    if not a or not b:
        return None, None
    i = j = 0; d = 0.0; na, nb = len(a), len(b)
    while i < na and j < nb:
        x = min(a[i], b[j])
        while i < na and a[i] <= x:
            i += 1
        while j < nb and b[j] <= x:
            j += 1
        d = max(d, abs(i / na - j / nb))
    en = math.sqrt(na * nb / (na + nb)); lam = (en + 0.12 + 0.11 / en) * d
    if lam < 0.2:
        return d, 1.0                                    # la serie alterna no converge para lam pequeno (Q_KS = 1 a efectos practicos)
    s = 0.0
    for k in range(1, 101):
        s += 2 * (-1) ** (k - 1) * math.exp(-2 * (k * lam) ** 2)
    return d, max(0.0, min(1.0, s))


def ic90_por_grupos(grupos, n_boot=2000, seed=1):
    """IC90 percentil-bootstrap de la media de las MEDIAS de grupo (dias/sesiones): `grupos` = {id: [valores]}. Con < 2 grupos con datos => dict(n_grupos=k, ic90=None) (no se inventa)."""
    medias = [media(v) for v in grupos.values() if v]; medias = [m for m in medias if m is not None]
    if len(medias) < 2:
        return dict(n_grupos=len(medias), media=(medias[0] if medias else None), ic90=None)
    r = random.Random(seed); bs = sorted(sum(r.choice(medias) for _ in medias) / len(medias) for _ in range(n_boot))
    return dict(n_grupos=len(medias), media=sum(medias) / len(medias), ic90=[bs[int(0.05 * n_boot)], bs[int(0.95 * n_boot) - 1]])
