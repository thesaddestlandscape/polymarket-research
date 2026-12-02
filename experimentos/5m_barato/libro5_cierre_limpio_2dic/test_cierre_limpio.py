"""Pruebas del cierre limpio de libro5/maker_ms (2-Dic): proceso aislado, SIGTERM/SIGHUP -> gzip -t OK y G,*,fin_proceso; SIGKILL -> legible, <=~6 s perdidos."""
import glob, gzip, os, signal, subprocess, sys, time
import pytest
HERE = os.path.dirname(os.path.abspath(__file__)); PY = "/root/polymarket-research/.venv/bin/python"

def lanza(tmp, extra=()):
    p = subprocess.Popen([PY, "-u", os.path.join(HERE, "driver_cierre.py"), str(tmp), *extra], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    assert p.stdout.readline().strip() == "listo"; time.sleep(2.2); return p

def ficheros(tmp):
    return glob.glob(str(tmp / "libro5_ms/*.csv.gz")), glob.glob(str(tmp / "maker_ms/*.csv.gz"))

def lineas(f):
    r = subprocess.run(["gzip", "-dc", f], capture_output=True); return r.stdout.decode().splitlines(), r.returncode

@pytest.mark.parametrize("sig", [signal.SIGTERM, signal.SIGHUP, signal.SIGINT])
def test_senal_cierra_limpio(tmp_path, sig):
    p = lanza(tmp_path); t0 = time.time(); p.send_signal(sig); p.wait(timeout=10); dt = time.time() - t0
    a, b = ficheros(tmp_path); assert len(a) == 1 and len(b) == 1 and dt < 6 and p.returncode == 0
    for f in a + b: assert subprocess.run(["gzip", "-t", f]).returncode == 0, f           # trailer escrito
    L, rc = lineas(a[0]); assert rc == 0 and L[-1].split(",")[0] == "G" and "fin_proceso" in L[-1]
    n = sum(1 for x in L if x.startswith("B,")); assert n > 100                          # no se perdio lo escrito
    tx = glob.glob(str(tmp_path / "tx/libro5_tx_*.csv")); assert len(tx) == 1
    raw = open(tx[0], "rb").read(); assert raw.endswith(b"\n") and all(len(l.split(b",")) == 4 for l in raw.splitlines())   # libro5_tx: sin linea cortada

def test_segunda_senal_durante_cierre_no_rompe(tmp_path):
    p = lanza(tmp_path); p.send_signal(signal.SIGTERM); p.send_signal(signal.SIGHUP); p.wait(timeout=10)
    assert subprocess.run(["gzip", "-t", ficheros(tmp_path)[0][0]]).returncode == 0

def test_sigkill_deja_legible_hasta_el_ultimo_vuelco(tmp_path):
    p = lanza(tmp_path); time.sleep(4.5); t_kill = time.time() * 1000; p.kill(); p.wait()          # >5 s desde el arranque: hubo vuelco de datos
    a, b = ficheros(tmp_path); L, rc = lineas(a[0])
    assert rc != 0 and len(L) > 100                                                   # truncado (sin trailer) pero legible: lo recupera libro5_recomprime_truncado
    ult = max(int(x.split(",")[1]) for x in L if x.startswith("B,"))
    assert t_kill - ult < 6500                                                        # SIGKILL pierde <= ~6 s (vuelco cada 5 s), nunca el fichero entero

def test_sin_manejador_reproduce_el_defecto(tmp_path):
    p = lanza(tmp_path, ("sin_manejador",)); p.send_signal(signal.SIGHUP); p.wait(timeout=10)
    assert subprocess.run(["gzip", "-t", ficheros(tmp_path)[0][0]], capture_output=True).returncode != 0    # el defecto original


@pytest.mark.parametrize("sig", [signal.SIGHUP, signal.SIGTERM])
def test_main_hijo_real_cierra_limpio(tmp_path, sig):
    """Entra por _main_hijo (asyncio.run en el hilo principal) y manda la senal con el hijo trabajando: valida el cableado real."""
    p = lanza(tmp_path, ("hijo",)); p.send_signal(sig); p.wait(timeout=12)
    a, b = ficheros(tmp_path); assert len(a) == 1 and len(b) == 1 and p.returncode == 0
    for f in a + b: assert subprocess.run(["gzip", "-t", f]).returncode == 0, f
    assert "fin_proceso" in lineas(a[0])[0][-1]

def test_main_hijo_instala_el_manejador_antes_del_bucle():
    src = open(os.path.join(HERE, "libro_estado_ws.py")).read(); m = src[src.index("def _main_hijo"):]
    assert m.index("_instalar_cierre_limpio()") < m.index("asyncio.run(_gestor(emisor))")
