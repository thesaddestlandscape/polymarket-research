"""Tests ligeros de dias extra 4-Dic: extraccion v3 (fixture, idempotencia, orden legado, hueco de reinicio), cobertura y regimen de fee del buscador v3. Sin datos reales. Ejecutar: python3 -m unittest test_dias_extra_4dic -v"""
import os, subprocess, tempfile, json, gzip, unittest, importlib.util, datetime as dt
AQUI = os.path.dirname(os.path.abspath(__file__)); D = '2026-11-24'; T0 = int(dt.datetime(2026, 11, 24, tzinfo=dt.timezone.utc).timestamp() * 1000)
def fila_d(t, tok, s, seq): return f'd,{t},{tok},B,0.20,{s},{t + 20},{seq}\n'
class T(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(); self.V = f'{self.tmp}/V'; self.H = f'{self.tmp}/H'
        for x in ('libro5_ms', 'libro5_ms_prot', 'keep_libro5_ms_prot_permanente'): os.makedirs(f'{self.V}/{x}')
        os.makedirs(f'{self.H}/l2v3'); os.makedirs(f'{self.H}/l2'); open(f'{self.H}/l2v3/tok_{D}.txt', 'w').write('TOKA 7\n')
        a = ''.join(fila_d(T0 + 1000 + i * 1000, 'TOKA', 5.0, i) for i in range(4)) + 'G,%d,*,arranque,,,,1\n' % (T0 + 1000)
        # fichero 1: 00:00-10:20:05 ; fichero 2: 10:20:47 -> 24:00
        t1 = T0 + (10 * 3600 + 20 * 60) * 1000
        f1 = fila_d(T0 + 5000, 'TOKA', 5.0, 1) + fila_d(t1 + 5700, 'TOKA', 5.0, 2)
        f2 = fila_d(t1 + 47000, 'TOKA', 5.0, 3) + fila_d(T0 + 86399000, 'TOKA', 5.0, 4)
        hdr = 'tipo,t_ms,token,c1,c2,c3,recepcion,seq\n'
        gzip.open(f'{self.V}/libro5_ms/libro5_ms_{D}_111.csv.gz', 'wt').write(hdr + f1)
        gzip.open(f'{self.V}/keep_libro5_ms_prot_permanente/libro5_ms_{D}_222.csv.gz', 'wt').write(hdr + f2)
        self.env = dict(os.environ, H_DIR=self.H, V_DIR=self.V, TOK_FIJO='1', L2D=f'{self.H}/l2v3')
    def corre(self): return subprocess.run(['bash', f'{AQUI}/r5b_extrae_v3.sh', D], env=self.env, capture_output=True, text=True)
    def test_extrae_dos_ficheros_hueco_e_idempotencia(self):
        r = self.corre(); self.assertEqual(r.returncode, 0, r.stderr); O = f'{self.H}/l2v3'
        self.assertEqual(len(open(f'{O}/d_{D}.csv').read().splitlines()), 4)          # 4 filas d de B, de AMBOS ficheros (v1 habria dado 2)
        self.assertEqual([x.split()[1].split('_')[-1] for x in open(f'{O}/files_{D}.txt')], ['111.csv.gz', '222.csv.gz'])
        c = json.load(open(f'{O}/cobertura_{D}.json')); self.assertEqual(c['estado'], 'COMPLETE')
        self.assertEqual([h['tipo'] for h in c['huecos']], ['reinicio_corto']); self.assertAlmostEqual(c['huecos'][0]['dur_s'], 41.3, places=1)
        w = {x // 1000 % 86400 // 60 for x in c['excluir_ventanas_5m']}; self.assertEqual(w, {10 * 60 + 15, 10 * 60 + 20})   # 10:15-10:20 y 10:20-10:25
        h1 = open(f'{O}/d_{D}.csv', 'rb').read(); self.assertEqual(self.corre().returncode, 0); self.assertEqual(h1, open(f'{O}/d_{D}.csv', 'rb').read())   # reinicio idempotente
    def test_un_solo_fichero_es_partial(self):
        os.remove(f'{self.V}/keep_libro5_ms_prot_permanente/libro5_ms_{D}_222.csv.gz'); self.assertEqual(self.corre().returncode, 0)
        c = json.load(open(f'{self.H}/l2v3/cobertura_{D}.json')); self.assertEqual(c['estado'], 'PARTIAL'); self.assertEqual(c['huecos'][-1]['tipo'], 'fin_dia')
    def test_orden_legado_conserva_indices(self):
        open(f'{self.H}/l2/files_{D}.txt', 'w').write(f'1 {self.V}/keep_libro5_ms_prot_permanente/libro5_ms_{D}_222.csv.gz\n'); self.assertEqual(self.corre().returncode, 0)
        self.assertEqual([x.split()[1].split('_')[-1] for x in open(f'{self.H}/l2v3/files_{D}.txt')], ['222.csv.gz', '111.csv.gz'])   # bloque legado primero (mismo f), nuevos al final
class R(unittest.TestCase):
    def test_regimen_fee(self):
        os.environ['BUSC_DEV'] = '2026-11-16,2026-11-24'; spec = importlib.util.spec_from_file_location('b', f'{AQUI}/f7_carteras_buscador_4dic_v3.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        self.assertEqual((m.REG['2026-11-16'], m.REG['2026-11-18'], m.REG['2026-11-24'], m.REG['2026-11-25']), ('A', 'A', 'B', 'B')); self.assertRaises(KeyError, lambda: m.REG['2026-11-21'])
if __name__ == '__main__': unittest.main()
