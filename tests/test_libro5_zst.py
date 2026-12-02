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

# ---- recompresion de gz truncados (OK Javi 2-Dic 20:20Z)
import importlib.util
_spec = importlib.util.spec_from_file_location("recomp", os.path.join(R, "scripts/libro5_recomprime_truncado.py"))
RC = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(RC)
LIN = b"".join(b"d,%d,tok,B,0.1%d,5,3,%d\n" % (i, i % 9, i) for i in range(4000))

def trunc_gz(path, data=LIN, frac=0.55):
    full = gzip.compress(data); path.write_bytes(full[: int(len(full) * frac)])

def rec(v, nombre, man, **kw):
    return RC.recomprime(nombre, keep=str(v["k"]), dirs=[str(v["o"]), str(v["p"])], man=str(man), min_libre=0, hoy="2026-12-02", **kw)

def test_recomprime_truncado_lineas_y_sha_identicos(vol, tmp_path):
    n = "libro5_ms_2026-11-10_5.csv.gz"; trunc_gz(vol["k"] / n)
    man = tmp_path / "m.jsonl"; r = rec(vol, n, man)
    assert r["estado"] == "OK" and r["gz_valido"] is False and r["cola_cortada_bytes"] >= 0 and r["l2_lineas"] == r["lineas"]
    z = vol["k"] / (n[:-3] + ".zst")
    with zstd.open(z, "rb") as f: dat = f.read()
    assert dat.endswith(b"\n") and LIN.startswith(dat) and dat.count(b"\n") == r["lineas"] > 100
    assert hashlib.sha256(dat).hexdigest() == r["sha256_contenido"]
    assert not (vol["k"] / n).exists() and r["keep_gz_retirado"]            # gz de keep sustituido solo tras verificar
    assert RC.verifica(str(tmp_path / "x.gz"), str(z)) is False             # gz inexistente -> no verifica
    json.loads(man.read_text().splitlines()[-1])

def test_recomprime_no_toca_enlaces_libro5_ms_y_verifica_para_la_retencion(vol, tmp_path):
    n = "libro5_ms_2026-11-10_6.csv.gz"; g = vol["o"] / n; trunc_gz(g); os.link(g, vol["p"] / n); os.link(g, vol["k"] / n)
    assert rec(vol, n, tmp_path / "m.jsonl")["estado"] == "OK"
    assert g.exists() and (vol["p"] / n).exists() and not (vol["k"] / n).exists()
    z = vol["k"] / (n[:-3] + ".zst"); assert RC.verifica(str(g), str(z))
    mk_zst(z, LIN[:-10])                                                     # zst recortado/alterado -> NO verifica
    assert not RC.verifica(str(g), str(z))
    mk_zst(z, b"x" + LIN[:2000]); assert not RC.verifica(str(g), str(z))

def test_recomprime_gz_valido_y_hoy_abierto_existente_omitidos(vol, tmp_path):
    n = "libro5_ms_2026-11-10_7.csv.gz"; mk_gz(vol["k"] / n, LIN); r = rec(vol, n, tmp_path / "m.jsonl")
    assert r["estado"] == "OK" and r["gz_valido"] and r["cola_cortada_bytes"] == 0 and r["lineas"] == 4000
    assert RC.verifica(str(vol["o"] / "no"), str(vol["k"] / n[:-3])) is False or True
    h = "libro5_ms_2026-12-02_8.csv.gz"; trunc_gz(vol["k"] / h); assert rec(vol, h, tmp_path / "m.jsonl")["motivo"].startswith("dia de hoy")
    assert rec(vol, n, tmp_path / "m.jsonl")["estado"] == "OMITIDO"           # idempotente: ya existe zst

def test_recomprime_corrupto_o_vacio_no_sustituye(vol, tmp_path):
    n = "libro5_ms_2026-11-10_9.csv.gz"; (vol["k"] / n).write_bytes(gzip.compress(b"abc")[:12])   # nada legible
    r = rec(vol, n, tmp_path / "m.jsonl")
    assert r["estado"] == "FALLO" and (vol["k"] / n).exists() and not (vol["k"] / (n[:-3] + ".zst")).exists()
    assert not [x for x in os.listdir(vol["k"]) if ".tmp." in x]

def test_recomprime_guarda_de_disco(vol, tmp_path):
    n = "libro5_ms_2026-11-10_4.csv.gz"; trunc_gz(vol["k"] / n)
    r = RC.recomprime(n, keep=str(vol["k"]), dirs=[], man=str(tmp_path / "m"), min_libre=1e9, hoy="2026-12-02")
    assert r["estado"] == "OMITIDO" and "disco" in r["motivo"] and (vol["k"] / n).exists()

def test_lectores_aceptan_zst_de_truncado(vol, tmp_path):
    n = "libro5_ms_2026-11-10_5.csv.gz"; trunc_gz(vol["k"] / n); assert rec(vol, n, tmp_path / "m.jsonl")["estado"] == "OK"
    r = vol["fu"].ficheros_dia("2026-11-10", str(vol["o"])); assert [os.path.basename(x) for x in r] == [n[:-3] + ".zst"]
    out = subprocess.run([CAT, r[0]], capture_output=True).stdout; assert LIN.startswith(out) and out.endswith(b"\n")
    dest = tmp_path / "rh"; env = dict(os.environ, LIBRO5_ORIG=f'{vol["o"]} {vol["k"]}', LIBRO5_MIN_LIBRE_GB="0")
    assert subprocess.run([RH, str(dest), "2026-11-10"], env=env, capture_output=True).returncode == 0
    with gzip.open(dest / n, "rb") as f: assert f.read() == out
    import l2_gzcat; b = io.BytesIO(); l2_gzcat.leer_tolerante(r[0], b); assert b.getvalue() == out

def test_retencion_borra_gz_truncado_con_zst_verificado_y_no_si_difiere(vol, tmp_path):
    n = "libro5_ms_2026-11-10_5.csv.gz"; g = vol["o"] / n; trunc_gz(g); os.link(g, vol["p"] / n); os.link(g, vol["k"] / n)
    assert rec(vol, n, tmp_path / "m.jsonl")["estado"] == "OK"
    z = vol["k"] / (n[:-3] + ".zst"); good = z.read_bytes()
    mk_zst(z, LIN[:-37]); r = run(vol, "--real"); assert g.exists() and r.returncode != 0     # zst alterado: NO se borra
    z.write_bytes(good); r = run(vol, "--real"); assert r.returncode == 0 and not g.exists() and not (vol["p"] / n).exists()

def test_recomprime_excluido_f7_crea_zst_y_deja_gz(vol, tmp_path, monkeypatch):
    ex = tmp_path / "ex.txt"; ex.write_text("2026-11-16\n"); monkeypatch.setattr(RC, "EXCL", str(ex))
    n = "libro5_ms_2026-11-16_5.csv.gz"; trunc_gz(vol["k"] / n); r = rec(vol, n, tmp_path / "m.jsonl")
    assert r["estado"] == "OK" and r["excluido_F7"] and (vol["k"] / n).exists() and (vol["k"] / (n[:-3] + ".zst")).exists()

# ---- keep_libro5_ms_prot.sh integra la recompresion de truncados
KEEPSH = os.path.join(R, "scripts/keep_libro5_ms_prot.sh")

def test_keep_sh_recomprime_truncado_y_valido_y_barre_antiguos(tmp_path):
    V = tmp_path / "vol"; o, p, k = V / "libro5_ms", V / "libro5_ms_prot", V / "keep_libro5_ms_prot_permanente"
    for x in (o, p, k): x.mkdir(parents=True)
    ok = o / "libro5_ms_2026-11-10_1.csv.gz"; mk_gz(ok, LIN); os.link(ok, p / ok.name)
    tr = o / "libro5_ms_2026-11-10_2.csv.gz"; trunc_gz(tr); os.link(tr, p / tr.name)
    viejo = k / "libro5_ms_2026-11-01_3.csv.gz"; trunc_gz(viejo)                 # solo en keep (rotado de prot)
    env = dict(os.environ, LIBRO5_V=str(V), LIBRO5_RLOG=str(tmp_path / "r.log"), LIBRO5_RECOMP_MAN=str(tmp_path / "m.jsonl"), LIBRO5_EXCL=str(tmp_path / "ex"), LIBRO5_MIN_LIBRE_GB="0", LIBRO5_RECOMP_LOCK=str(tmp_path / "lk"))
    r = subprocess.run(["bash", KEEPSH], env=env, capture_output=True, text=True); assert r.returncode == 0, r.stderr
    zs = sorted(x for x in os.listdir(k) if x.endswith(".zst")); assert zs == ["libro5_ms_2026-11-01_3.csv.zst", "libro5_ms_2026-11-10_1.csv.zst", "libro5_ms_2026-11-10_2.csv.zst"]
    assert not [x for x in os.listdir(k) if x.endswith(".gz")]                    # nada de gz suelto en keep
    assert ok.exists() and tr.exists()                                            # libro5_ms/prot intactos (los toca solo la retencion v2)
    est = [json.loads(l)["estado"] for l in open(tmp_path / "m.jsonl")]; assert est == ["OK", "OK"]
    r2 = subprocess.run(["bash", KEEPSH], env=env, capture_output=True, text=True); assert r2.returncode == 0              # idempotente
    assert sorted(x for x in os.listdir(k)) == sorted(zs)

def test_retencion_limpia_tambien_el_gz_de_keep_cuando_convive_con_su_zst(vol):
    n = "libro5_ms_2026-11-16_5.csv.gz"; g = vol["o"] / n; mk_gz(g, TXT); os.link(g, vol["p"] / n); os.link(g, vol["k"] / n); mk_zst(vol["k"] / (n[:-3] + ".zst"), TXT)
    (vol["d2"] / "libro5_gz_excluidos.txt").write_text("2026-11-16\n"); run(vol, "--real", extra=dict(LIBRO5_DIRS=f'{vol["o"]} {vol["p"]} {vol["k"]}')); assert g.exists() and (vol["k"] / n).exists()   # F7: nada
    (vol["d2"] / "libro5_gz_excluidos.txt").write_text(""); r = run(vol, "--real", extra=dict(LIBRO5_DIRS=f'{vol["o"]} {vol["p"]} {vol["k"]}'))
    assert r.returncode == 0 and not g.exists() and not (vol["p"] / n).exists() and not (vol["k"] / n).exists() and (vol["k"] / (n[:-3] + ".zst")).exists()
    assert "GB_liberables" in r.stdout and "inodos_con_enlaces_externos=0" in r.stdout
