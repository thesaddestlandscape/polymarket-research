"""Falla si un dia SIN resto COMPLETE puede entrar en la lista de borrado de maker_ms (retencion_disco_4dic.resto_ok)."""
import json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import retencion_disco_4dic as R

D = "2026-10-20"
CR = [("maker_ms_2026-10-20_1.csv.gz", 100)]


def mk(d, estado="COMPLETE", igual=True, crudo=None, zst=True, bytes_=5):
    m = {"estado": estado, "crudo": [{"f": f, "bytes": b} for f, b in (crudo or CR)], "tipos": {"q": {"igual": igual, "resto_bytes": bytes_}}}
    json.dump(m, open(f"{d}/maker_ms_resto_{D}.manifest.json", "w"))
    if zst:
        open(f"{d}/maker_ms_resto_{D}_q.csv.zst", "wb").write(b"x" * bytes_)


class T(unittest.TestCase):
    def t(self, **kw):
        with tempfile.TemporaryDirectory() as d:
            mk(d, **kw); return R.resto_ok(D, CR, d)

    def test_ok(self): self.assertTrue(self.t())
    def test_sin_manifest(self):
        with tempfile.TemporaryDirectory() as d: self.assertFalse(R.resto_ok(D, CR, d))
    def test_no_complete(self): self.assertFalse(self.t(estado="PARCIAL_PRUEBA")); self.assertFalse(self.t(estado="FAIL"))
    def test_tipo_distinto(self): self.assertFalse(self.t(igual=False))
    def test_crudo_cambiado(self): self.assertFalse(self.t(crudo=[("maker_ms_2026-10-20_1.csv.gz", 99)]))
    def test_fichero_extra_crudo(self):
        with tempfile.TemporaryDirectory() as d:
            mk(d); self.assertFalse(R.resto_ok(D, CR + [("maker_ms_2026-10-20_2.csv.gz", 1)], d))
    def test_zst_ausente_o_tamano(self): self.assertFalse(self.t(zst=False))
    def test_f1_apagado_por_defecto(self):
        src = open(R.__file__).read(); self.assertIn("sorted(cand.items()) if BORRA_MS else []", src); self.assertIn("resto_cache[d]", src)

    def test_f2_f3_apagados_por_defecto(self):
        src = open(R.__file__).read()
        self.assertIn("os.listdir(V + \"/multivenue_ms\") if BORRA_MV else []", src)
        self.assertIn("(ARCH if BORRA_ARCH else [])", src)
        self.assertFalse(R.BORRA_MV or R.BORRA_ARCH or R.BORRA_MS or R.BORRA_RED)
        self.assertIn("os.walk(RED) if BORRA_RED else []", src)
        self.assertNotIn("rel.startswith(ROT)", src)   # F4 solo copias cuyo original existe

    def test_archivo_volumen_no_borra_sin_flag(self):
        import archivo_volumen as A
        with tempfile.TemporaryDirectory() as d:
            os.environ.pop("ARCHIVO_BORRA", None)
            A.VOL = __import__("pathlib").Path(d); os.makedirs(d + "/m5_registro")
            f = d + "/m5_registro/m5_registro_2020-01-01.csv.gz"; open(f, "wb").write(b"x")
            A.retencion("m5_registro"); self.assertTrue(os.path.exists(f))


if __name__ == "__main__":
    unittest.main()
