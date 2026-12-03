"""3-Dic: fuga NATIVA de la screen `fetchers` (informes/FUGA_FETCHERS_3dic.md). Comprueba
los helpers de fetchers_fase0 sin importar los fetchers (pesado): se extraen por AST.
Correr: .venv/bin/python -m pytest -q tests/test_fetchers_devolver_memoria.py"""
import ast, ctypes, os, subprocess, sys
from pathlib import Path

RUTA = Path(os.environ.get("FETCHERS_PY", Path(__file__).resolve().parents[1] / "fetchers_fase0.py"))
NOMBRES = {"_M_MMAP_THRESHOLD", "_MMAP_THRESHOLD_BYTES", "_LIBC", "_libc", "_fijar_umbral_mmap", "_devolver_memoria"}


def _fuente_helpers() -> str:
    arbol = ast.parse(RUTA.read_text(encoding="utf-8"))
    nodos = [n for n in arbol.body
             if (isinstance(n, ast.FunctionDef) and n.name in NOMBRES)
             or (isinstance(n, ast.Assign) and any(getattr(t, "id", "") in NOMBRES for t in n.targets))]
    assert len(nodos) == len(NOMBRES), "faltan helpers de memoria en fetchers_fase0.py"
    return "import ctypes\n" + ast.unparse(ast.Module(body=nodos, type_ignores=[]))


# Patrón de la fuga, en un HILO (arena propia, como los WS): un bloque grande liberado sube
# el umbral dinámico de mmap; luego buffers de ~200 KB (como el _ssl_buffer de 256 KB de
# asyncio y las fotos del libro) intercalados con objetos pequeños que sobreviven.
CHURN = r'''
import gc, threading
def mb():
    d = {}
    for l in open("/proc/self/status"):
        if l.startswith(("VmRSS", "VmSwap")): d[l[:6]] = int(l.split()[1])
    return sum(d.values()) / 1024
fijos = []
def churn():
    for _ in range(4):
        x = bytearray(8 << 20); del x
        g = []
        for i in range(400):
            g.append(bytearray(200_000)); fijos.append(bytearray(100))
        del g
base = mb()
t = threading.Thread(target=churn); t.start(); t.join(); gc.collect()
print(round(mb() - base, 1))
'''


def _retenido(pre: str) -> float:
    out = subprocess.run([sys.executable, "-c", _fuente_helpers() + "\n" + pre + "\n" + CHURN],
                         capture_output=True, text=True, timeout=120)
    assert out.returncode == 0, out.stderr
    return float(out.stdout.strip().splitlines()[-1])


def test_umbral_mmap_fijo_evita_la_retencion():
    sin_fix = _retenido("")
    con_fix = _retenido("assert _fijar_umbral_mmap()")
    assert sin_fix > 40, f"el patrón no reproduce la retención (sin fix {sin_fix} MB)"
    assert con_fix < 15, f"con umbral fijo sigue reteniendo {con_fix} MB (sin fix {sin_fix})"


def test_trim_suelta_lo_retenido():
    out = subprocess.run([sys.executable, "-c", _fuente_helpers() + CHURN.replace(
        "print(round(mb() - base, 1))", "_devolver_memoria(); print(round(mb() - base, 1))")],
        capture_output=True, text=True, timeout=120)
    assert out.returncode == 0, out.stderr
    assert float(out.stdout.strip()) < 15


def test_fail_silent_sin_libc():
    ns = {}
    exec(_fuente_helpers(), ns)
    ns["ctypes"] = type("X", (), {"CDLL": staticmethod(lambda *_: (_ for _ in ()).throw(OSError("sin libc")))})
    ns["_LIBC"] = None
    assert ns["_fijar_umbral_mmap"]() is False
    ns["_devolver_memoria"]()  # no lanza
