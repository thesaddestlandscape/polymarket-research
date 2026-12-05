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
        # ronda 8: eventos DENSOS (cada 60 s): los huecos intra-fichero > 120 s ahora cuentan (PARTIAL); el fixture solo debe tener el hueco de reinicio entre ficheros
        f1 = ''.join(fila_d(t, 'TOKA', 5.0, i) for i, t in enumerate(range(T0 + 5000, t1 + 5700, 60000))) + fila_d(t1 + 5700, 'TOKA', 5.0, 9998)
        f2 = fila_d(t1 + 47000, 'TOKA', 5.0, 9999) + ''.join(fila_d(t, 'TOKA', 5.0, i) for i, t in enumerate(range(t1 + 107000, T0 + 86399000, 60000))) + fila_d(T0 + 86399000, 'TOKA', 5.0, 10000)
        self.NF = f1.count('\n') + f2.count('\n')
        hdr = 'tipo,t_ms,token,c1,c2,c3,recepcion,seq\n'
        gzip.open(f'{self.V}/libro5_ms/libro5_ms_{D}_111.csv.gz', 'wt').write(hdr + f1)
        gzip.open(f'{self.V}/keep_libro5_ms_prot_permanente/libro5_ms_{D}_222.csv.gz', 'wt').write(hdr + f2)
        open(f'{self.H}/l2v3/tokcoin_{D}.txt', 'w').write('TOKA ETH\n'); os.makedirs(f'{self.tmp}/tt'); os.makedirs(f'{self.tmp}/sa')   # mapa token->moneda de fixture: no se lee sa_ms2 de produccion
        import numpy as np; np.savez(f'{self.tmp}/sa/ms2_{D}.npz', tokens=np.array(['TOKA']), tmap=np.array([['ETH', '5min', 'm', 'f', 'up']], dtype=object))   # ronda 15: tokcoin se regenera SIEMPRE (fuera de COB_SOLO) desde este npz
        self.env = dict(os.environ, H_DIR=self.H, V_DIR=self.V, TOK_FIJO='1', L2D=f'{self.H}/l2v3', SA_MS2=f'{self.tmp}/sa', TMPDIR=f'{self.tmp}/tt')
    def corre(self): return subprocess.run(['bash', f'{AQUI}/r5b_extrae_v3.sh', D], env=self.env, capture_output=True, text=True)
    def test_extrae_dos_ficheros_hueco_e_idempotencia(self):
        r = self.corre(); self.assertEqual(r.returncode, 0, r.stderr); O = f'{self.H}/l2v3'
        self.assertEqual(len(open(f'{O}/d_{D}.csv').read().splitlines()), self.NF)      # TODAS las filas d de B de AMBOS ficheros (v1 habria perdido el 2.o)
        self.assertEqual([x.split()[1].split('_')[-1] for x in open(f'{O}/files_{D}.txt')], ['111.csv.gz', '222.csv.gz'])
        c = json.load(open(f'{O}/cobertura_{D}.json')); self.assertEqual(c['estado'], 'COMPLETE')
        self.assertEqual([h['tipo'] for h in c['huecos']], ['reinicio_corto']); self.assertAlmostEqual(c['huecos'][0]['dur_s'], 41.3, places=1)
        w = {x // 1000 % 86400 // 60 for x in c['excluir_ventanas_5m']}; self.assertEqual(w, {10 * 60 + 15, 10 * 60 + 20})   # 10:15-10:20 y 10:20-10:25
        h1 = open(f'{O}/d_{D}.csv', 'rb').read(); self.assertEqual(self.corre().returncode, 0); self.assertEqual(h1, open(f'{O}/d_{D}.csv', 'rb').read())   # reinicio idempotente
    def test_N2_umbral_unico_sa_ms2_configurable_y_trap(self):
        self.env['MAX_HUECO_S'] = '30'; r = self.corre(); self.assertEqual(r.returncode, 0, r.stderr)   # fixture con eventos cada 60 s: con umbral 30 hay huecos intra-fichero
        c = json.load(open(f'{self.H}/l2v3/cobertura_{D}.json')); self.assertEqual(c['umbrales']['MAX_HUECO_S'], 30); self.assertEqual(c['estado'], 'PARTIAL'); self.assertEqual(os.listdir(f'{self.tmp}/tt'), [])   # trap: sin mktemp huerfanos
        self.env['SA_MS2'] = f'{self.tmp}/sa_inexistente'; r = self.corre(); self.assertEqual(r.returncode, 6); self.assertIn('sa_inexistente', r.stderr); self.assertEqual(os.listdir(f'{self.tmp}/tt'), [])   # sa_ms2 por env; fallo -> rc 6 y limpio
    def test_un_solo_fichero_es_partial(self):
        os.remove(f'{self.V}/keep_libro5_ms_prot_permanente/libro5_ms_{D}_222.csv.gz'); self.assertEqual(self.corre().returncode, 0)
        c = json.load(open(f'{self.H}/l2v3/cobertura_{D}.json')); self.assertEqual(c['estado'], 'PARTIAL'); self.assertEqual(c['huecos'][-1]['tipo'], 'fin_dia')
    def test_orden_legado_conserva_indices(self):
        open(f'{self.H}/l2/files_{D}.txt', 'w').write(f'1 {self.V}/keep_libro5_ms_prot_permanente/libro5_ms_{D}_222.csv.gz\n'); self.assertEqual(self.corre().returncode, 0)
        self.assertEqual([x.split()[1].split('_')[-1] for x in open(f'{self.H}/l2v3/files_{D}.txt')], ['222.csv.gz', '111.csv.gz'])   # bloque legado primero (mismo f), nuevos al final
    def test_M3_cob_solo_no_escribe_nada_salvo_cobertura(self):
        import hashlib, shutil
        H = self.H; O = f'{H}/l2v3'; C = f'{self.tmp}/cobsolo'; os.makedirs(C); sha = lambda f: hashlib.sha256(open(f, 'rb').read()).hexdigest()
        self.assertEqual(self.corre().returncode, 0)                                  # extraccion normal en l2v3 (sellada): d/s/g, files_, dec_rc_, tok_, cobertura
        sellado = {f: sha(f'{O}/{f}') for f in os.listdir(O)}
        e = dict(self.env, COB_SOLO='1', L2D=C); e.pop('TOK_FIJO')                     # sin TOK_FIJO en el entorno: COB_SOLO lo fuerza
        run = lambda: subprocess.run(['bash', f'{AQUI}/r5b_extrae_v3.sh', D], env=e, capture_output=True, text=True)
        r = run(); self.assertEqual(r.returncode, 7, r.stderr); self.assertIn('tok_', r.stderr)           # falta tok_ en la dir de cobertura: no lo regenera (r5a_tokens_v3 no se invoca)
        shutil.copy(f'{O}/tok_{D}.txt', C); shutil.copy(f'{O}/tokcoin_{D}.txt', C)
        r = run(); self.assertEqual(r.returncode, 0, r.stderr); self.assertEqual(sorted(x for x in os.listdir(C) if not x.startswith('.')), sorted([f'tok_{D}.txt', f'tokcoin_{D}.txt', f'cob_{D}.tsv', f'cobc_{D}.tsv', f'gaps_{D}.tsv', f'cobertura_{D}.json', f'files_{D}.txt', f'dec_rc_{D}.tsv']))   # ni d_/s_/g_ (en /dev/null); files_/dec_rc_ solo como baseline inexistente
        self.assertEqual([x for x in os.listdir(C) if x.startswith('.')], [])                          # temporales limpiados
        self.assertEqual(json.load(open(f'{C}/cobertura_{D}.json'))['estado'], 'COMPLETE'); self.assertEqual(sellado, {f: sha(f'{O}/{f}') for f in os.listdir(O)})   # la dir sellada no se toca
        f0 = sha(f'{C}/files_{D}.txt'); d0 = sha(f'{C}/dec_rc_{D}.tsv'); self.assertEqual(run().returncode, 0); self.assertEqual((f0, d0), (sha(f'{C}/files_{D}.txt'), sha(f'{C}/dec_rc_{D}.tsv')))   # idempotente, no sobrescribe
        gzip.open(f'{self.V}/libro5_ms/libro5_ms_{D}_000.csv.gz', 'wt').write('tipo,t_ms,token,c1,c2,c3,recepcion,seq\n' + fila_d(T0 + 3000, 'TOKA', 5.0, 1))   # aparece un 3.er fichero en las carpetas (orden por nombre: 000 va primero)
        cob0 = {f: sha(f'{C}/{f}') for f in os.listdir(C)}; r = run(); self.assertNotEqual(r.returncode, 0); self.assertIn('difiere', r.stderr)
        self.assertEqual(cob0, {f: sha(f'{C}/{f}') for f in os.listdir(C)})                           # rc != 0 y NADA escrito (ni cob_ ni cobertura)
        self.assertEqual(sellado, {f: sha(f'{O}/{f}') for f in os.listdir(O)})
    def test_cob_solo_si_cobertura_falla_no_publica_nada(self):
        import hashlib
        O = f'{self.H}/l2v3'; C = f'{self.tmp}/cobsolo2'; os.makedirs(C); self.assertEqual(self.corre().returncode, 0)
        import shutil; shutil.copy(f'{O}/tok_{D}.txt', C); shutil.copy(f'{O}/tokcoin_{D}.txt', C)
        e = dict(self.env, COB_SOLO='1', L2D=C); e.pop('TOK_FIJO')
        r = subprocess.run(['bash', f'{AQUI}/r5b_extrae_v3.sh', D], env=e, capture_output=True, text=True); self.assertEqual(r.returncode, 0, r.stderr)   # 1.a medicion buena
        sha = lambda f: hashlib.sha256(open(f, 'rb').read()).hexdigest(); antes = {f: sha(f'{C}/{f}') for f in os.listdir(C)}
        e2 = dict(e, MAX_HUECO_S='abc'); r = subprocess.run(['bash', f'{AQUI}/r5b_extrae_v3.sh', D], env=e2, capture_output=True, text=True); self.assertNotEqual(r.returncode, 0)   # cobertura_dia_v3.py falla (umbral no numerico)
        self.assertEqual(antes, {f: sha(f'{C}/{f}') for f in os.listdir(C)})                       # cob_/cobc_/gaps_/cobertura_ intactos: nada a medias, nada mezclado
        self.assertEqual([x for x in os.listdir(C) if x.startswith('.')], [])                       # temporal limpiado
    def test_normal_aparta_cobertura_antes_de_truncar(self):
        O = f'{self.H}/l2v3'; self.assertEqual(self.corre().returncode, 0); cob = f'{O}/cobertura_{D}.json'; self.assertTrue(os.path.getsize(cob) > 0)
        antes = open(cob).read(); e2 = dict(self.env, MAX_HUECO_S='abc'); r = subprocess.run(['bash', f'{AQUI}/r5b_extrae_v3.sh', D], env=e2, capture_output=True, text=True); self.assertNotEqual(r.returncode, 0)   # d_/s_/g_ se reescriben y cobertura_dia_v3.py falla
        self.assertFalse(os.path.exists(cob))                                                         # la cobertura vieja NO queda en su sitio (una extraccion muerta a medias no hereda la anterior)...
        ap = [f for f in os.listdir(O) if f.startswith(f'cobertura_{D}.json.obsoleto_')]; self.assertEqual(len(ap), 1); self.assertEqual(open(f'{O}/{ap[0]}').read(), antes)   # ...y se APARTO, no se borro
        self.assertEqual(self.corre().returncode, 0); self.assertTrue(os.path.getsize(cob) > 0)        # la siguiente extraccion buena vuelve a escribirla, la ULTIMA
        self.assertTrue(os.stat(cob).st_mtime_ns > os.stat(f'{O}/d_{D}.csv').st_mtime_ns)
    def test_r15_cobertura_se_aparta_antes_de_r5a_tokcoin_se_regenera_y_tok_atomico(self):
        O = f'{self.H}/l2v3'; self.assertEqual(self.corre().returncode, 0); cob = f'{O}/cobertura_{D}.json'; self.assertTrue(os.path.getsize(cob) > 0)
        # (a) r5a_tokens falla (dia sin sa_ms2): la cobertura previa YA se aparto (antes de r5a) y NO se creo un tok_ a medias
        D2 = '2026-01-02'; open(f'{O}/cobertura_{D2}.json', 'w').write('{}'); e = dict(self.env); e.pop('TOK_FIJO')
        r = subprocess.run(['bash', f'{AQUI}/r5b_extrae_v3.sh', D2], env=e, capture_output=True, text=True); self.assertNotEqual(r.returncode, 0)
        self.assertFalse(os.path.exists(f'{O}/cobertura_{D2}.json')); self.assertEqual(len([f for f in os.listdir(O) if f.startswith(f'cobertura_{D2}.json.obsoleto_')]), 1)
        self.assertFalse([f for f in os.listdir(O) if f.startswith(f'tok_{D2}')])
        # (b) tokcoin viejo: fuera de COB_SOLO se REGENERA siempre; con COB_SOLO se conserva
        open(f'{O}/tokcoin_{D}.txt', 'w').write('STALE XXX\n'); self.assertEqual(self.corre().returncode, 0); self.assertEqual(open(f'{O}/tokcoin_{D}.txt').read(), 'TOKA ETH\n')
        open(f'{O}/tokcoin_{D}.txt', 'w').write('STALE XXX\n'); r = subprocess.run(['bash', f'{AQUI}/r5b_extrae_v3.sh', D], env=dict(self.env, COB_SOLO='1'), capture_output=True, text=True)
        self.assertEqual(open(f'{O}/tokcoin_{D}.txt').read(), 'STALE XXX\n')
        # (c) r5a_tokens_v3.py escribe atomico (tmp + os.replace)
        src = open(f'{AQUI}/r5a_tokens_v3.py').read(); self.assertIn('os.replace(', src); self.assertIn('.tmp{os.getpid()}', src)
class R(unittest.TestCase):
    def test_regimen_fee(self):
        os.environ['BUSC_DEV'] = '2026-11-16,2026-11-24'; spec = importlib.util.spec_from_file_location('b', f'{AQUI}/f7_carteras_buscador_4dic_v3.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        self.assertEqual((m.REG['2026-11-16'], m.REG['2026-11-18'], m.REG['2026-11-24'], m.REG['2026-11-25']), ('A', 'A', 'B', 'B')); self.assertRaises(KeyError, lambda: m.REG['2026-11-21'])
if __name__ == '__main__': unittest.main()
