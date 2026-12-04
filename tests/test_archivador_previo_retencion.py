"""Archivador previo a retencion: nunca borra originales ni archivo, idempotente, sin copia parcial si falla el cmp. Offline, todo en tmp."""
import os, sys, tempfile, time, unittest, gzip
from unittest import mock
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import archivador_previo_retencion as A


def viejo(p, horas=5):
    t = time.time() - horas * 3600
    os.utime(p, (t, t))


class T(unittest.TestCase):
    def setUp(self):
        self.td = tempfile.TemporaryDirectory(); self.d = self.td.name
        self.src = os.path.join(self.d, "src"); self.arch = os.path.join(self.d, "arch"); os.makedirs(self.src)
        g = os.path.join(self.src, "multivenue_ms_2026-11-19_x.csv.gz")
        with gzip.open(g, "wt") as f: f.write("a,b\n1,2\n" * 100)
        c = os.path.join(self.src, "sondeo_hueco_2026-11-19.csv"); open(c, "w").write("a,b\n" + "1,2\n" * 1000)
        for p in (g, c): viejo(p)
        self.msgs = []
        self._p = [mock.patch.object(A, "PISO_LIBRE_GB", 0), mock.patch.object(A, "mem_disponible_mb", return_value=10**6), mock.patch.object(A, "telegram", self.msgs.append)]
        for x in self._p: x.start()
        self.fams = [A.F("fam_gz", [("", self.src)], ["*.csv.gz"], None), A.F("fam_plano", [("", self.src)], ["sondeo_hueco_*.csv"], 5)]

    def tearDown(self):
        for x in self._p: x.stop()
        self.td.cleanup()

    def test_nunca_borra(self):
        borrados = []
        real_unlink, real_remove = os.unlink, os.remove
        tmpdir = os.path.abspath(os.path.join(self.arch, ".tmp"))
        def guard(p, *a, **k):
            if os.path.dirname(os.path.abspath(str(p))) != tmpdir: borrados.append(p)
            return real_unlink(p, *a, **k)
        with mock.patch("os.unlink", guard), mock.patch("os.remove", guard), mock.patch("shutil.rmtree", side_effect=AssertionError):
            ok, fallos, _ = A.ejecutar(self.fams, self.arch, telegram_fn=self.msgs.append)
        self.assertEqual((ok, fallos), (2, 0)); self.assertEqual(borrados, [])
        self.assertTrue(os.path.exists(os.path.join(self.src, "sondeo_hueco_2026-11-19.csv")))

    def test_idempotente_y_hardlink_y_zstd(self):
        A.ejecutar(self.fams, self.arch, telegram_fn=self.msgs.append)
        g = os.path.join(self.arch, "fam_gz", "multivenue_ms_2026-11-19_x.csv.gz")
        self.assertEqual(os.stat(g).st_ino, os.stat(os.path.join(self.src, "multivenue_ms_2026-11-19_x.csv.gz")).st_ino)
        z = os.path.join(self.arch, "fam_plano", "sondeo_hueco_2026-11-19.csv.zst")
        self.assertTrue(os.path.exists(z))
        n1 = len(open(os.path.join(self.arch, "MANIFEST.jsonl")).readlines())
        ok, fallos, _ = A.ejecutar(self.fams, self.arch, telegram_fn=self.msgs.append)
        self.assertEqual((ok, fallos), (0, 0)); self.assertEqual(len(open(os.path.join(self.arch, "MANIFEST.jsonl")).readlines()), n1)

    def test_cmp_falla_sin_copia_parcial(self):
        with mock.patch.object(A, "verificar_zstd", return_value=False):
            ok, fallos, _ = A.ejecutar([self.fams[1]], self.arch, telegram_fn=self.msgs.append)
        self.assertEqual((ok, fallos), (0, 1))
        self.assertFalse(os.path.exists(os.path.join(self.arch, "fam_plano", "sondeo_hueco_2026-11-19.csv.zst")))
        self.assertEqual(os.listdir(os.path.join(self.arch, ".tmp")), [])
        self.assertTrue(os.path.exists(os.path.join(self.src, "sondeo_hueco_2026-11-19.csv")))

    def test_reciente_y_abierto_no_se_copian(self):
        p = os.path.join(self.src, "multivenue_ms_2026-11-20_y.csv.gz")
        with gzip.open(p, "wt") as f: f.write("x")                      # mtime ahora
        h = open(os.path.join(self.src, "multivenue_ms_2026-11-19_x.csv.gz"), "rb"); viejo(p)   # el otro abierto
        ok, fallos, _ = A.ejecutar([self.fams[0]], self.arch, telegram_fn=self.msgs.append)
        h.close()
        self.assertEqual(ok, 1)                                         # solo el no abierto (y: viejo pero cerrado)

    def test_sin_sitio_no_copia_planos_pero_avisa(self):
        msgs = []
        with mock.patch.object(A, "PISO_LIBRE_GB", 10 ** 9), mock.patch.object(A, "telegram", msgs.append):
            ok, fallos, _ = A.ejecutar(self.fams, self.arch, telegram_fn=msgs.append)
        self.assertEqual(ok, 1)                                         # el hardlink (0 bytes) si; el zstd no
        self.assertFalse(os.path.exists(os.path.join(self.arch, "fam_plano", "sondeo_hueco_2026-11-19.csv.zst")))
        self.assertEqual(len(msgs), 1)


if __name__ == "__main__":
    unittest.main()
