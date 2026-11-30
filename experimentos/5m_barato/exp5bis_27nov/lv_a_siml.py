#!/usr/bin/env python3
"""lv_a_siml.py (30-Nov, engineer) -- adaptador del set de latencias CONGELADO del prereg B-DEC-K6V2-30NOV-v3 §1bis a la configuracion de SIM-L (dev-bk siml.py).
Antes (k6_v2 / piloto_m1_m4): SIM-L con las FIJAS del 13-Nov (L1=34, canc_block 57, post_block 59 via L3b del dia, d_env 7, ex_canc 33): RECHAZADAS por guarda de 14 d (RT 5f).
Ahora: formula C de f2_adaptador5a (t_arr_rx = t_dec + D_post + L_alta_rx ; t_end_rx = t_trig + D_det + L_cancel_rx) sobre latencias_vigentes_4f6cd3fedd98991c.json, sha del FICHERO fijado.
Mapa (SIM-L usa UN P global por corrida, no por moneda => mediana de ETH/SOL/XRP, declarado; spread entre monedas: L_alta_rx 65,6-72,1, L_cancel_rx 58,9-62,6):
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
    return dict(d_env=float(LV['D_post']['p50']), l_alta_rx=g('L_alta_central', 'rx_ms'), l_cancel_rx=g('L_cancel_central', 'rx_ms'), d_det=float(LV['D_det_a_DELETE']['p50']),
                post_http=km('post'), delete_http=km('delete'))


def base_siml(LV=None, coins=MONEDAS):
    """-> (cfg SIM-L (dict para siml.configuracion), P_base (dict base de parametros_sim), meta). Mediana de `coins`; con una sola moneda = sensibilidad por moneda."""
    LV = LV or carga(); v = _vals(LV, tuple(coins))
    cfg = dict(l1=ms_reloj(v['l_alta_rx']), post_block=ms_reloj(v['post_http']), canc_block=ms_reloj(v['delete_http']), d_env=v['d_env'], dec='A', re_llamada=True, ventana_desde_envio=True)
    P = dict(policy='R3', dec_rx=50, d_alta=53, ex_alta=35, d_canc=ms_reloj(v['d_det']), ex_canc=ms_reloj(v['l_cancel_rx']), det_fill=250, post_block=88, canc_block=61, settle_extra=200, tick=1, d_r1=0.06, arm=0.0099)
    meta = dict(latencias_sha256_fichero=BASE_SHA, latencias_sha256_contenido=LV['sha256_contenido'], version=LV['version'], monedas=list(coins), valores=v, cfg=cfg, d_canc=P['d_canc'], ex_canc=P['ex_canc'],
                mapa='formula C f2_adaptador5a: t_arr_rx=t_dec+D_post+L_alta_rx; t_end_rx=t_trig+D_det+L_cancel_rx; HTTP ack KM = bloqueo del bucle', global_no_por_moneda=len(coins) > 1)
    return cfg, P, meta


def sello(coins=MONEDAS):
    """sha16 del set + mapa (entra en el sello de etapa1: cambia el set o el mapa => recalcula)."""
    cfg, P, meta = base_siml(coins=coins)
    return hashlib.sha256(json.dumps([meta['latencias_sha256_contenido'], cfg, P], sort_keys=True, default=str).encode()).hexdigest()[:16]


def parchea_siml(SL, SR, coins=MONEDAS):
    """Aplica el set base a SIM-L SIN editar ficheros: SR.cfg_de -> cfg base; SL.parametros_sim -> P con d_canc/ex_canc base. Devuelve meta."""
    cfg, Pb, meta = base_siml(coins=coins)
    SR.cfg_de = lambda nombre, principal='A', post_block=None: SL.configuracion(**cfg)
    _orig = SL.parametros_sim
    SL.parametros_sim = lambda c, base=None: _orig(c, dict(Pb) if base is None else base)
    return meta


if __name__ == '__main__':
    c, P, m = base_siml(); print(json.dumps(m, indent=1, default=str)); print('sello', sello())
