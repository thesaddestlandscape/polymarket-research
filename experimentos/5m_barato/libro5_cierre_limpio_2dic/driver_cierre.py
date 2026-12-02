"""Proceso de prueba AISLADO (2-Dic): arranca _Libro5 y _Registro de la copia parcheada contra directorios temporales (nunca el volumen real ni
libro5_estado.json real), instala el cierre limpio como lo hace _main_hijo y escribe filas sin parar hasta recibir una senal. Imprime 'listo'."""
import os, sys, time
from pathlib import Path
D = Path(sys.argv[1]); os.environ["LIBRO5_DIR"] = str(D / "libro5_ms"); os.environ["LIBRO_WS_REGISTRO_DIR"] = str(D / "maker_ms"); os.environ["TXLOG_DIR"] = str(D / "tx")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import libro_estado_ws as L
L._Libro5.ESTADO = D / "libro5_estado.json"; L._Libro5.INTERRUPTOR = D / "LIBRO5_OFF"; L._Libro5.MIN_LIBRE_GB = 0.0; L._Libro5.PRESUPUESTO_GB = 1e6
assert str(L.REGISTRO_MS_DIR).startswith(str(D)) and str(L.LIBRO5_DIR).startswith(str(D)) and str(L.TXLOG_DIR).startswith(str(D)), 'salida fuera del tmp: abortado'
(D / "maker_ms").mkdir(exist_ok=True)
modo = sys.argv[2] if len(sys.argv) > 2 else ""
if modo != "hijo": L._REGISTRO = L._Registro(); L._LIBRO5 = L._Libro5()
def alimenta():
    i = 0
    while True:
        i += 1; t = int(time.time() * 1000)
        L._LIBRO5.put([("B", t, "tokX", "0.10:5;0.11:7", "0.20:3")], recv=t)
        L._REGISTRO.put(f"h,{t},tokX,0.1,0.2,0.3,0.4,{i}\n")
        L._txlog(t, "tokX", "0x" + f"{i:064x}")
        time.sleep(0.01)
if modo == "hijo":
    # entra por el _main_hijo REAL (asyncio.run en el hilo principal); solo se sustituye el gestor de WS por un bucle ocioso
    import asyncio, threading
    async def _g(emisor):
        while True: await asyncio.sleep(0.5)
    L._gestor = _g
    L._hilo_stdin = lambda: None
    def arr():
        while L._LIBRO5 is None: time.sleep(0.05)
        print("listo", flush=True); alimenta()
    threading.Thread(target=arr, daemon=True).start()
    L._main_hijo()
if modo != "sin_manejador": L._instalar_cierre_limpio()
i = 0; print("listo", flush=True)
while True:
    i += 1; t = int(time.time() * 1000)
    L._LIBRO5.put([("B", t, "tokX", "0.10:5;0.11:7", "0.20:3")], recv=t)
    L._REGISTRO.put(f"h,{t},tokX,0.1,0.2,0.3,0.4,{i}\n")
    L._txlog(t, "tokX", "0x" + f"{i:064x}")
    time.sleep(0.01)
