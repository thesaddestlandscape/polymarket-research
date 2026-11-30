#!/usr/bin/env python3
"""lv_a_siml.py (30-Nov, engineer) -- adaptador del set de latencias CONGELADO del prereg B-DEC-K6V2-30NOV-v3 §1bis a la configuracion de SIM-L (dev-bk siml.py).
Antes (k6_v2 / piloto_m1_m4): SIM-L con las FIJAS del 13-Nov (L1=34, canc_block 57, post_block 59 via L3b del dia, d_env 7, ex_canc 33): RECHAZADAS por guarda de 14 d (RT 5f).
Ahora: formula C de f2_adaptador5a (t_arr_rx = t_dec + D_post + L_alta_rx ; t_end_rx = t_trig + D_det + L_cancel_rx) sobre latencias_vigentes_4f6cd3fedd98991c.json, sha del FICHERO fijado.
30-Nov (orden chief, Javi): P POR MONEDA. `parchea_siml(..., por_moneda=True)` (defecto) aplica 6 anclas exactas sobre el fuente SIM-L (LA/LC/post_block/canc_block pasan a depender de m.coin, el bucle/busy sigue UNICO y compartido entre monedas
como en el ejecutor real) + HookL.cancela con l1 de la moneda (fail-closed: moneda sin P => KeyError, BTC no medido NO entra). La mediana (base_siml) queda como referencia/cfg SIM-L y para comparar.
Mapa (cfg/mediana de ETH/SOL/XRP; por moneda cada una con su valor; spread entre monedas: L_alta_rx 65,6-72,1, L_cancel_rx 58,9-62,6):
  d_env = D_post p50 (todas las monedas, ledger P1b) | l1 = mediana L_alta_central.rx_ms | post_block = mediana ack_http_km.post.p50 | canc_block = mediana ack_http_km.delete.p50
  d_canc = D_det_a_DELETE p50 | ex_canc = mediana L_cancel_central.rx_ms.  Redondeo conservador ms_reloj (+0,5 arriba). BTC: no medido => no entra (nunca 0).
Sensibilidad por moneda: base_por_moneda(coin) (misma funcion con los valores de esa moneda). Fail-closed: sha del fichero distinto de BASE_SHA => LatenciasBase."""
import hashlib, json, math, os, statistics, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
BASE_PATH = os.path.join(HERE, 'latencias_versiones', 'latencias_vigentes_4f6cd3fedd98991c.json')
BASE_SHA = '4fd2399b3062b417cd1b380b230bf53d65e1ae0bb036a156042bbf2db2acad07'
MONEDAS = ('ETH', 'SOL', 'XRP')


class LatenciasBase(Exception):
    pass


def ms_reloj(x):
    return int(math.floor(float(x) + 0.5))


def carga(path=BASE_PATH, sha=BASE_SHA):
    raw = open(path, 'rb').read()
    if sha and hashlib.sha256(raw).hexdigest() != sha:
        raise LatenciasBase(f'sha256 del fichero de latencias != {sha[:12]} (set BASE congelado)')
    import latencias_vigentes as LVm
    return LVm.carga(path)


def _vals(LV, coins):
    def g(tabla, k):
        v = [LV[tabla][c][k] for c in coins]
        if any(x is None for x in v): raise LatenciasBase(f'{tabla}.{k} no medido en {coins}')
        return statistics.median(v)
    km = lambda f: statistics.median([LV['por_moneda'][c]['ack_http_km'][f]['p50'] for c in coins])
    l1o = os.environ.get('LV_L1_OVERRIDE')                                   # brazo de robustez l1_47 (prereg 1bis): L_alta rx := valor, SOLO para esa corrida (el sello cambia)
    return dict(d_env=float(LV['D_post']['p50']), l_alta_rx=(float(l1o) if l1o else g('L_alta_central', 'rx_ms')), l_cancel_rx=g('L_cancel_central', 'rx_ms'), d_det=float(LV['D_det_a_DELETE']['p50']),
                post_http=km('post'), delete_http=km('delete'))


def base_siml(LV=None, coins=MONEDAS):
    """-> (cfg SIM-L (dict para siml.configuracion), P_base (dict base de parametros_sim), meta). Mediana de `coins`; con una sola moneda = sensibilidad por moneda."""
    LV = LV or carga(); v = _vals(LV, tuple(coins))
    cfg = dict(l1=ms_reloj(v['l_alta_rx']), post_block=ms_reloj(v['post_http']), canc_block=ms_reloj(v['delete_http']), d_env=v['d_env'], dec='A', re_llamada=True, ventana_desde_envio=True)
    P = dict(policy='R3', dec_rx=50, d_alta=53, ex_alta=35, d_canc=ms_reloj(v['d_det']), ex_canc=ms_reloj(v['l_cancel_rx']), det_fill=250, post_block=88, canc_block=61, settle_extra=200, tick=1, d_r1=0.06, arm=0.0099)
    meta = dict(latencias_sha256_fichero=BASE_SHA, latencias_sha256_contenido=LV['sha256_contenido'], version=LV['version'], monedas=list(coins), valores=v, cfg=cfg, d_canc=P['d_canc'], ex_canc=P['ex_canc'],
                mapa='formula C f2_adaptador5a: t_arr_rx=t_dec+D_post+L_alta_rx; t_end_rx=t_trig+D_det+L_cancel_rx; HTTP ack KM = bloqueo del bucle', global_no_por_moneda=len(coins) > 1)
    return cfg, P, meta


def tabla_por_moneda(LV=None, coins=MONEDAS):
    """{MONEDA: dict(l1, LA, LC, PB, CB)} con el set BASE de CADA moneda (mismas reglas de redondeo que siml.parametros_sim: d_alta=ms_reloj(d_env+l1); post_block=ms_reloj(d_env+post_http); canc_block=ms_reloj(delete_http); LC=d_canc+ex_canc)."""
    LV = LV or carga(); out = {}
    for c in coins:
        v = _vals(LV, (c,)); de = v['d_env']; l1 = ms_reloj(v['l_alta_rx'])
        out[c] = dict(l1=l1, LA=ms_reloj(de + l1), LC=ms_reloj(v['d_det']) + ms_reloj(v['l_cancel_rx']), PB=ms_reloj(de + ms_reloj(v['post_http'])), CB=ms_reloj(v['delete_http']))
    return out


def sello(coins=MONEDAS, por_moneda=True):
    """sha16 del set + mapa (entra en el sello de etapa1: cambia el set, el mapa o el modo por moneda => recalcula)."""
    cfg, P, meta = base_siml(coins=coins)
    extra = [tabla_por_moneda(coins=coins), PC_ANCLAS] if por_moneda else None
    return hashlib.sha256(json.dumps([meta['latencias_sha256_contenido'], cfg, P, extra], sort_keys=True, default=str).encode()).hexdigest()[:16]


# 6 anclas exactas (cada una UNA vez en el fuente SIM-L): LA/LC/post_block/canc_block por moneda. `_PC` = P['por_moneda'] ({MONEDA: dict}); sin _PC => identico al global.
PC_ANCLAS = [
    ("DET = P['det_fill']; DEC = P['dec_rx']",
     "DET = P['det_fill']; DEC = P['dec_rx']; _PC = P.get('por_moneda'); _la = (lambda m: _PC[str(m.coin).upper()]['LA']) if _PC else (lambda m: LA); _lc = (lambda m: _PC[str(m.coin).upper()]['LC']) if _PC else (lambda m: LC); _pb = (lambda m: _PC[str(m.coin).upper()]['PB']) if _PC else (lambda m: P['post_block']); _cb = (lambda m: _PC[str(m.coin).upper()]['CB']) if _PC else (lambda m: P['canc_block'])"),
    ("settle(m, o, t + LC); o['motivo_fin'] = motivo;", "settle(m, o, t + _lc(m)); o['motivo_fin'] = motivo;"),
    ("busy[0] = max(busy[0], t) + P['canc_block']", "busy[0] = max(busy[0], t) + _cb(m)"),
    ("t_arr = t + LA; t_hard = int(m.fin * 1000 - T_STOP * 1000 + LC + 1000)", "t_arr = t + _la(m); t_hard = int(m.fin * 1000 - T_STOP * 1000 + _lc(m) + 1000)"),
    ("busy[0] = t + P['post_block']", "busy[0] = t + _pb(m)"),
    ("settle(m, m.o, int(m.fin * 1000 - T_STOP * 1000 + LC))", "settle(m, m.o, int(m.fin * 1000 - T_STOP * 1000 + _lc(m)))"),
]


def pc_patch(s):
    for a, n in PC_ANCLAS:
        if s.count(a) != 1: raise LatenciasBase(f'ancla por-moneda no unica/ausente ({s.count(a)}): {a[:50]}')
        s = s.replace(a, n)
    return s


def pc_unpatch(s):
    for a, n in reversed(PC_ANCLAS): s = s.replace(n, a)
    return s


def parchea_siml(SL, SR, coins=MONEDAS, por_moneda=True):
    """Aplica el set base a SIM-L SIN editar ficheros: SR.cfg_de -> cfg base (mediana); SL.parametros_sim -> P con d_canc/ex_canc base (+ P['por_moneda'] si por_moneda); con por_moneda ademas SL.parchea_siml/verifica_siml
    anaden las 6 anclas por moneda y SL.HookL.cancela usa el l1 de la moneda. LLAMAR ANTES de la primera SL.carga() del proceso. Devuelve meta."""
    cfg, Pb, meta = base_siml(coins=coins)
    SR.cfg_de = lambda nombre, principal='A', post_block=None: SL.configuracion(**cfg)
    if por_moneda:
        tab = tabla_por_moneda(coins=coins); Pb = dict(Pb, por_moneda=tab); meta['por_moneda'] = tab; meta['global_no_por_moneda'] = False
        if getattr(SL, '_PC_APLICADO', False): raise LatenciasBase('parchea_siml por moneda ya aplicado en este proceso')
        if getattr(SL, '_MOD', None): raise LatenciasBase('SL.carga() ya se llamo: el parche por moneda llegaria tarde')
        _pa, _va = SL.parchea_siml, SL.verifica_siml
        SL.parchea_siml = lambda q: pc_patch(_pa(q))
        SL.verifica_siml = lambda q, s: _va(q, pc_unpatch(s))
        def cancela(self, m, o, trx):
            if not self._cfg["ventana_desde_envio"]: return self._hk.cancela(m, o, trx)
            t_env = o["t_arr"] - int(tab[str(m.coin).upper()]['l1'])           # l1 de la moneda de la orden (KeyError si no medida: fail-closed)
            r = self._hk.cancela(m, dict(o, t_arr=t_env), trx)
            self.cuenta["cancela_desde_envio"] += int(r)
            return r
        SL.HookL.cancela = cancela; SL._PC_APLICADO = True
    _orig = SL.parametros_sim
    SL.parametros_sim = lambda c, base=None: _orig(c, dict(Pb) if base is None else base)
    return meta


if __name__ == '__main__':
    c, P, m = base_siml(); print(json.dumps(m, indent=1, default=str)); print('sello', sello())
