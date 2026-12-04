"""f7_tstop.py (engineer T_STOP, 4-Dic) -- T_STOP POR MONEDA para el simulador F7 SIN editar nada sellado (b_policy_sim.py, lv_a_siml.py, f7_frec_k6r_v7.py, f7_porm.py...).
Mecanismo: `parchea(s4)` recibe el texto FINAL del simulador (b_policy_sim + parches rapido/siml/k6r/frec/obj, tal como lo ejecuta `_carga_frec_sc` de f7_frec_k6r_v7) y sustituye CADA uso de la
constante global T_STOP dentro de `run_day` por `_TS(m)` (segundos de T_STOP de la moneda del mercado m). La definicion global `T_STOP = NS['T_STOP_DEF']` (antes de run_day) NO se toca y `ns['T_STOP']`
sigue siendo el defecto (60): solo lo leen la metadata (`t_stop_s` de hook_eventos) y el post-paso DEEP, que aqui es fail-closed si hay un T_STOP distinto de 60.
Configuracion: F7_T_STOP_CFG=<ruta a json {"eth": 60, "sol": 120, "xrp": 60}> (monedas ausentes = 60). Sin la variable: todo 60 (el codigo parcheado SE EJECUTA igualmente: identidad J0 = prueba del parche).
Solo calculo: 0 ordenes, 0 red."""
import hashlib
import json
import os
import re

DEF_S = 60.0                              # = experimento_maker_h47.T_STOP_DEF (el ejecutor firmado); un test lo ata
PERMITIDOS = (60.0, 90.0, 120.0, 150.0, 180.0)
MONEDAS = ('btc', 'eth', 'sol', 'xrp')
ENV = 'F7_T_STOP_CFG'
USOS_ESPERADOS = 7                        # b_policy_sim.py: evtimes(1) + paso(T>, T<=, +2, t_hard = 4) + cands(1) + cierre forzado(1); un cambio de esa cuenta => fail-closed
RE_USO = re.compile(r'\bT_STOP\b')


class TStopError(ValueError):
    pass


def carga(env=None):
    """-> ({moneda: segundos}, sha256 del fichero | 'DEFECTO'). Fail-closed: moneda/valor fuera de rango, clave desconocida, fichero ilegible."""
    env = os.environ if env is None else env
    ruta = (env.get(ENV) or '').strip()
    if not ruta:
        return {c: DEF_S for c in MONEDAS}, 'DEFECTO'
    try:
        raw = open(ruta, 'rb').read()
        d = json.loads(raw)
    except (OSError, ValueError) as e:
        raise TStopError(f'{ENV}={ruta}: ilegible ({type(e).__name__})')
    if not isinstance(d, dict):
        raise TStopError(f'{ENV}: debe ser un objeto {{moneda: segundos}}')
    out = {c: DEF_S for c in MONEDAS}
    for c, v in d.items():
        if c not in MONEDAS:
            raise TStopError(f'{ENV}: moneda {c!r} desconocida (validas {MONEDAS})')
        if isinstance(v, bool) or not isinstance(v, (int, float)) or float(v) not in PERMITIDOS:
            raise TStopError(f'{ENV}.{c}: {v!r} no en {PERMITIDOS}')
        out[c] = float(v)
    return out, hashlib.sha256(raw).hexdigest()


def exige_sin_deep(ts, env=None):
    """El post-paso DEEP (F7_DEEP_V2 / F7_DEEP) lee ns['T_STOP'] global: con T_STOP distinto de 60 daria resultados incoherentes -> fail-closed."""
    env = os.environ if env is None else env
    if (env.get('F7_DEEP_V2') or env.get('F7_DEEP')) and any(v != DEF_S for v in ts.values()):
        raise TStopError('F7_DEEP_V2/F7_DEEP con T_STOP distinto de 60: no soportado (el post-paso usa ns["T_STOP"] global)')


def fn_ts(env=None):
    """Funcion `_TS(m)` que se inyecta en el espacio de nombres del simulador. Fail-closed si la moneda del mercado no tiene entrada."""
    ts, _ = carga(env)
    exige_sin_deep(ts, env)

    def _ts(m):
        try:
            return ts[str(m.coin).lower()]
        except KeyError:
            raise TStopError(f'moneda {m.coin!r} sin T_STOP: fail-closed')
    _ts.mapa = dict(ts)
    return _ts


def parchea(src):
    """Sustituye T_STOP -> _TS(m) SOLO dentro de `def run_day`. Fail-closed si no aparece exactamente USOS_ESPERADOS veces o si no hay `def run_day`."""
    i = src.find('\ndef run_day(')
    if i < 0:
        raise TStopError('no hay def run_day en el fuente del simulador')
    cab, cuerpo = src[:i], src[i:]
    n = len(RE_USO.findall(cuerpo))
    if n != USOS_ESPERADOS:
        raise TStopError(f'T_STOP aparece {n} veces en run_day (se exigen {USOS_ESPERADOS}): fail-closed')
    return cab + RE_USO.sub('_TS(m)', cuerpo)


def escribe(out_dir, dia, env=None):
    """f7_tstop_DIA.json junto a frec_DIA.json: mapa efectivo por moneda + sha del fichero de config y de este modulo."""
    ts, sha = carga(env)
    p = os.path.join(out_dir, f'f7_tstop_{dia}.json')
    json.dump(dict(t_stop_s=ts, cfg_sha256=sha, modulo_sha256=hashlib.sha256(open(__file__, 'rb').read()).hexdigest()), open(p + '.tmp', 'w'), indent=1)
    os.replace(p + '.tmp', p)
    return p
