#!/usr/bin/env python3
"""f7_ventana.py (E-6, F7 tanda2, engineer 2-Dic) -- UNICA fuente de verdad de las ventanas en las que NO se arranca ni se deja correr un dia-simulacion F7.
Ventanas prohibidas (HHMM, Z): 06:00-09:15 racimo de crons, puertas P1b 10:58-11:31 y 14:58-15:31, 21:50-02:30 seco/nulo. Un job de duracion estimada `dur` min solo puede ARRANCAR en t si [t, t+dur] no toca ninguna
(la guarda se evalua tambien DENTRO del cerrojo, tras la espera de cola: la espera de flock/cron_pesado puede arrastrar el arranque a la puerta). Stdlib, sin red.
CLI: python3 f7_ventana.py [--dur MIN] [--espera]  -> rc 0 libre / rc 75 (EX_TEMPFAIL: NO es fallo, no gasta intento); con --espera imprime ESPERA_S=<segundos hasta el primer minuto de arranque valido>.
Reloj inyectable SOLO para pruebas: F7_HHMM_FAKE=1503."""
import os
import sys
import time

PROHIBIDAS = ((600, 915), (1058, 1131), (1458, 1531), (2150, 2400), (0, 230))
EX_TEMPFAIL = 75


def a_min(hhmm):
    return (int(hhmm) // 100) * 60 + int(hhmm) % 100


def ahora_hhmm():
    f = os.environ.get('F7_HHMM_FAKE')
    return int(f) if f else int(time.strftime('%H%M', time.gmtime()))


NOCHE = ((2150, 2400), (0, 230))
FLAG_NOCHE = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/tanda2/NOCHE_ABIERTA'  # 2-Dic OK Javi: si existe, la franja 21:50-02:30 seco/nulo queda ABIERTA para F7 (se lee en cada llamada)


def prohibidas():
    return tuple(w for w in PROHIBIDAS if not (w in NOCHE and os.path.exists(FLAG_NOCHE)))


def _toca(m0, dur):
    """[m0, m0+dur] (minutos del dia, con vuelta) intersecta alguna ventana prohibida (intervalos [a,b) en minutos)."""
    for off in (0, 1440):
        for a, b in prohibidas():
            A, B = a_min(a) + off, a_min(b) + off
            if m0 < B and m0 + dur >= A:
                return True
    return False


def libre(hhmm=None, dur_min=0):
    h = ahora_hhmm() if hhmm is None else int(hhmm)
    return not _toca(a_min(h), float(dur_min))


def espera_s(hhmm=None, dur_min=0):
    """Segundos hasta el primer minuto de arranque valido (0 si ya es libre)."""
    h = ahora_hhmm() if hhmm is None else int(hhmm)
    m = a_min(h)
    for k in range(0, 1441):
        if not _toca((m + k) % 1440, float(dur_min)):
            return k * 60
    return 86400


if __name__ == '__main__':
    dur = float(sys.argv[sys.argv.index('--dur') + 1]) if '--dur' in sys.argv else 0.0
    ok = libre(None, dur)
    if '--espera' in sys.argv:
        print(f'ESPERA_S={espera_s(None, dur)}')
    sys.exit(0 if ok else EX_TEMPFAIL)
