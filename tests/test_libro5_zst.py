"""Tests de libro5 gz/zst (2-Dic, disco_2dic): lector comun, libro5_cat.sh, l2_gzcat rama zst y retencion v2 (dry-run/real)."""
import gzip, hashlib, io, json, os, subprocess, sys
import pytest
from compression import zstd

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, R)
sys.path.insert(0, os.path.join(R, "experimentos/5m_barato/l2_b5m"))
SH = os.path.join(R, "scripts/libro5_gz_retencion_v2.sh")
CAT = os.path.join(R, "scripts/libro5_cat.sh")
TXT = b"h,x\nT,1,a,b\nd,2,tok,B,0.10,5,3,1\nB,3,tok,0.10:5;0.50:1,,,4,2\n" * 50


def mk_gz(p, data=TXT):
    with gzip.open(p, "wb") as f: f.write(data)

def mk_zst(p, data=TXT):
    with open(p, "wb") as f: f.write(zstd.compress(data))

@pytest.fixture
def vol(tmp_path, monkeypatch):
    o, pr, k, d2 = (tmp_path / n for n in ("libro5_ms", "libro5_ms_prot", "keep", "d2"))
    for x in (o, pr, k, d2): x.mkdir()
    monkeypatch.setenv("LIBRO5_KEEP", str(k))
    import importlib, libro5_fuentes
    importlib.reload(libro5_fuentes)
    return dict(o=o, p=pr, k=k, d2=d2, fu=libro5_fuentes)

def par(v, dia, pid, hard=True, zst=True, data=TXT):
    n = f"libro5_ms_{dia}_{pid}.csv"
    g = v["o"] / (n + ".gz"); mk_gz(g, data)
    if hard: os.link(g, v["p"] / (n + ".gz"))
    if zst: mk_zst(v["k"] / (n + ".zst"), data)
    return g

def run(v, *args, hoy="2026-12-02", age="3", extra=None):
    env = dict(os.environ, LIBRO5_KEEP=str(v["k"]), LIBRO5_DIRS=f'{v["o"]} {v["p"]}', LIBRO5_D2=str(v["d2"]), LIBRO5_HOY=hoy, MIN_AGE_DIAS=age)
    env.update(extra or {})
    return subprocess.run(["bash", SH, *args], env=env, capture_output=True, text=True)

# ---- lector comun
def test_ficheros_dia_prefiere_gz_y_cae_a_zst(vol):
    par(vol, "2026-11-30", "11"); par(vol, "2026-11-30", "22", hard=False)
    os.unlink(vol["o"] / "libro5_ms_2026-11-30_11.csv.gz")            # solo queda el zst del 11
    r = vol["fu"].ficheros_dia("2026-11-30", str(vol["o"]))
    assert [os.path.basename(x) for x in r] == ["libro5_ms_2026-11-30_11.csv.zst", "libro5_ms_2026-11-30_22.csv.gz"]
    for x in r:
        with vol["fu"].abrir(x, "rb") as f: assert f.read() == TXT

def test_dia_sin_datos_es_missing_no_cero(vol):
    assert vol["fu"].ficheros_dia("2026-01-01", str(vol["o"])) == []

def test_gz_truncado_sin_zst_sigue_siendo_gz(vol):
    g = par(vol, "2026-11-30", "33", zst=False)
    assert vol["fu"].ficheros_dia("2026-11-30", str(vol["o"])) == [str(g)]

def test_cat_sh_dia_y_fichero_identicos(vol):
    par(vol, "2026-11-30", "11"); par(vol, "2026-11-30", "22")
    os.unlink(vol["o"] / "libro5_ms_2026-11-30_11.csv.gz")
    env = dict(os.environ)
    lst = subprocess.run([CAT, "--dia", "2026-11-30", str(vol["o"]), str(vol["k"])], capture_output=True, text=True, env=env).stdout.split()
    assert [os.path.basename(x) for x in lst] == ["libro5_ms_2026-11-30_11.csv.zst", "libro5_ms_2026-11-30_22.csv.gz"]
    outs = [subprocess.run([CAT, x], capture_output=True).stdout for x in lst]
    assert outs == [TXT, TXT]

# ---- l2_gzcat: zst == gz bit a bit
def test_l2_gzcat_zst_igual_a_gz(tmp_path):
    import l2_gzcat
    g, z = tmp_path / "a.csv.gz", tmp_path / "a.csv.zst"; mk_gz(g); mk_zst(z)
    a, b = io.BytesIO(), io.BytesIO()
    sa, sb = l2_gzcat.leer_tolerante(str(g), a), l2_gzcat.leer_tolerante(str(z), b)
    assert a.getvalue() == b.getvalue() == TXT and sa["lineas_ok"] == sb["lineas_ok"] and not sb["corrupto"]

# ---- retencion v2
def test_dry_run_no_borra_y_cuenta(vol):
    g = par(vol, "2026-11-25", "1"); r = run(vol)
    assert r.returncode == 0 and g.exists() and "modo=DRY-RUN" in r.stdout and "ficheros_verificados_ok_y_borrables=2" in r.stdout
    assert not (vol["d2"] / "libro5_gz_borrados_manifest.jsonl").exists()

def test_real_borra_ambos_enlaces_y_manifiesto(vol):
    g = par(vol, "2026-11-25", "1"); sha = hashlib.sha256(g.read_bytes()).hexdigest(); r = run(vol, "--real")
    assert r.returncode == 0 and not g.exists() and not (vol["p"] / g.name).exists()
    m = [json.loads(l) for l in open(vol["d2"] / "libro5_gz_borrados_manifest.jsonl")]
    assert len(m) == 2 and all(x["sha256_gz"] == sha for x in m)
    assert (vol["k"] / (g.name[:-3] + ".zst")).exists()

def test_min_age_hoy_y_ayer_no(vol):
    a = par(vol, "2026-12-02", "1"); b = par(vol, "2026-12-01", "2"); c = par(vol, "2026-11-29", "3")
    run(vol, "--real", age="3")
    assert a.exists() and b.exists() and not c.exists()
    run(vol, "--real", age="1")
    assert a.exists() and not b.exists()

def test_sin_zst_no_se_borra(vol):
    g = par(vol, "2026-11-20", "1", zst=False); run(vol, "--real"); assert g.exists()

def test_zst_corrupto_o_distinto_no_se_borra(vol):
    g = par(vol, "2026-11-20", "1"); mk_zst(vol["k"] / (g.name[:-3] + ".zst"), TXT + b"x\n")
    r = run(vol, "--real"); assert g.exists() and r.returncode != 0 and "CMP DISTINTO" in (vol["d2"] / "libro5_gz_retencion_v2.log").read_text()
    h = par(vol, "2026-11-19", "2"); (vol["k"] / (h.name[:-3] + ".zst")).write_bytes(b"basura")
    run(vol, "--real"); assert h.exists()

def test_gz_truncado_con_zst_completo_no_se_borra(vol):
    g = par(vol, "2026-11-20", "1"); raw = g.read_bytes(); os.unlink(vol["p"] / g.name); g.write_bytes(raw[: len(raw) // 2])
    run(vol, "--real"); assert g.exists()

def test_exclusion_f7_por_fecha_y_basename(vol):
    a = par(vol, "2026-11-26", "1"); b = par(vol, "2026-11-20", "2"); c = par(vol, "2026-11-19", "3")
    (vol["d2"] / "libro5_gz_excluidos.txt").write_text("2026-11-26\n" + b.name + "\n")
    run(vol, "--real"); assert a.exists() and b.exists() and not c.exists()

def test_symlink_no_se_sigue(vol, tmp_path):
    real = tmp_path / "otro.csv.gz"; mk_gz(real)
    ln = vol["o"] / "libro5_ms_2026-11-20_9.csv.gz"; os.symlink(real, ln); mk_zst(vol["k"] / "libro5_ms_2026-11-20_9.csv.zst")
    run(vol, "--real"); assert ln.is_symlink() and real.exists()

def test_idempotente_segunda_pasada(vol):
    par(vol, "2026-11-20", "1"); run(vol, "--real"); r = run(vol, "--real")
    assert r.returncode == 0 and "borrables=0" in r.stdout
    assert sum(1 for _ in open(vol["d2"] / "libro5_gz_borrados_manifest.jsonl")) == 2

def test_enlace_externo_no_cuenta_como_liberable(vol):
    g = par(vol, "2026-11-20", "1"); os.link(g, vol["d2"] / "ext.gz")
    r = run(vol); assert "GB_liberables=0.00" in r.stdout and "inodos_con_enlaces_externos=1" in r.stdout

# ---- rehidratador para lectores congelados
RH = os.path.join(R, "scripts/libro5_rehidrata.sh")

def test_rehidrata_zst_a_gz_identico_y_symlink_si_hay_gz(vol, tmp_path):
    par(vol, "2026-11-30", "11"); par(vol, "2026-11-30", "22")
    os.unlink(vol["o"] / "libro5_ms_2026-11-30_11.csv.gz")                       # el 11 solo vive como zst
    dest = tmp_path / "rh"
    env = dict(os.environ, LIBRO5_ORIG=f'{vol["o"]} {vol["k"]}', LIBRO5_MIN_LIBRE_GB="0")
    r = subprocess.run([RH, str(dest), "2026-11-30"], env=env, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    a, b = dest / "libro5_ms_2026-11-30_11.csv.gz", dest / "libro5_ms_2026-11-30_22.csv.gz"
    assert not a.is_symlink() and b.is_symlink()
    for x in (a, b):
        with gzip.open(x, "rb") as f: assert f.read() == TXT

def test_rehidrata_dia_sin_datos_falla_y_no_escribe(vol, tmp_path):
    env = dict(os.environ, LIBRO5_ORIG=f'{vol["o"]} {vol["k"]}', LIBRO5_MIN_LIBRE_GB="0")
    r = subprocess.run([RH, str(tmp_path / "rh"), "2026-01-01"], env=env, capture_output=True, text=True)
    assert r.returncode == 5 and not list((tmp_path / "rh").iterdir())
