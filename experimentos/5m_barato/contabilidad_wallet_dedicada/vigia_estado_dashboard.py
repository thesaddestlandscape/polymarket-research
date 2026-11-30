#!/usr/bin/env python3
"""vigia_estado_dashboard.py (30-Nov, engineer) -- avisa por Telegram si `estado_dashboard.json` (contabilidad de la wallet dedicada) tiene mas de MAX_EDAD_S (1 h) de antiguedad, o no existe/no se lee.
Edad = ahora - `generado_utc` del JSON (no el mtime: un fichero tocado sin regenerar no cuenta). Latch por EPISODIO (firma estable 'rancio'): un aviso al entrar y uno al recuperarse; nunca uno por ciclo.
Solo lectura de estado; estado propio en LATCH (datalogs, fuera de git). Cron sugerido (15 min): `*/15 * * * * python3 .../vigia_estado_dashboard.py >> logs/vigia_estado_dashboard.log 2>&1 || python3 -c "from shadow_digest import enviar_telegram; enviar_telegram('vigia_estado_dashboard FALLO')"`."""
import json, os, sys, time, datetime as dt
AQUI = os.path.dirname(os.path.abspath(__file__))
ESTADO = os.environ.get('VED_ESTADO', os.path.join(AQUI, 'estado_dashboard.json'))
LATCH = os.environ.get('VED_LATCH', '/root/polymarket-research-datalogs/vigia_estado_dashboard_latch.json')
MAX_EDAD_S = int(os.environ.get('VED_MAX_EDAD_S', 3600))


def edad_s(ruta=ESTADO, ahora=None):
    """-> (edad_s|None, motivo). None = ilegible/inexistente/sin generado_utc (cuenta como rancio, nunca como 0)."""
    ahora = time.time() if ahora is None else ahora
    try:
        g = json.load(open(ruta))['generado_utc']
        t = dt.datetime.fromisoformat(str(g).replace('Z', '+00:00')).timestamp()
    except Exception as e:
        return None, f'{type(e).__name__}: {str(e)[:80]}'
    return max(0.0, ahora - t), str(g)


def decide(edad, latch_rancio):
    """-> (accion, nuevo_latch). accion in {None,'rancio','recuperado'}."""
    rancio = edad is None or edad > MAX_EDAD_S
    if rancio and not latch_rancio: return 'rancio', True
    if not rancio and latch_rancio: return 'recuperado', False
    return None, latch_rancio


def main(ahora=None, enviar=None):
    ed, det = edad_s(ahora=ahora)
    try: lat = json.load(open(LATCH)).get('rancio', False)
    except Exception: lat = False
    acc, nuevo = decide(ed, lat)
    if acc:
        msg = (f'🚨 dashboard dedicada RANCIO: estado_dashboard.json {"ilegible (" + det + ")" if ed is None else f"generado {det}, edad {ed / 3600:.1f} h"} > {MAX_EDAD_S // 60} min; revisar actualizar.py/dash5m (fichero {ESTADO})'
               if acc == 'rancio' else f'✅ dashboard dedicada recuperado (generado {det}, edad {ed / 60:.0f} min)')
        if enviar is None:
            sys.path.insert(0, '/root/polymarket-research'); from shadow_digest import enviar_telegram as enviar
        enviar(msg)
    os.makedirs(os.path.dirname(LATCH), exist_ok=True)
    tmp = LATCH + '.tmp'; json.dump({'rancio': nuevo, 'ts': time.strftime('%FT%TZ', time.gmtime()), 'edad_s': ed}, open(tmp, 'w')); os.replace(tmp, LATCH)   # latch se escribe DESPUES de enviar: si el envio falla, reintenta
    print(time.strftime('%FT%TZ', time.gmtime()), 'edad_s', None if ed is None else round(ed), 'accion', acc, flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
