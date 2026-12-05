import os, sys, re, json, subprocess, tempfile, unittest, shutil
AQ = os.path.dirname(os.path.abspath(__file__)); PY = [sys.executable, '-I', '-B']
def run(args, env=None, cwd=AQ):
    e = {k: v for k, v in os.environ.items() if not k.startswith('BUSC_') and k != 'PARTIAL_EXCLUYE'}; e.update(MAX_HUECO_S='120'); e.update(env or {})
    if 'COB_DIR' in e: e.setdefault('CINTA_DIR', e['COB_DIR'])   # tests de PARTIAL: cobertura y manifest de cinta en el mismo dir temporal
    return subprocess.run(PY + args, capture_output=True, text=True, cwd=cwd, env=e)
def cinta(o, d, **kw):  # manifest de cinta minimo: kw = moneda -> (estado, frac_mercados_tape); por defecto COMPLETE 1.0
    cs = {'eth': ('COMPLETE', 1.0), 'sol': ('COMPLETE', 1.0), 'xrp': ('COMPLETE', 1.0)}; cs.update(kw)
    json.dump(dict(dia=d, por_moneda={c: dict(frac_mercados_tape=f) for c, (e, f) in cs.items()}, estado_cadena_v2v3={c: dict(estado=e) for c, (e, f) in cs.items()}), open(f'{o}/cinta_manifest_{d}.json', 'w'))
class T(unittest.TestCase):
    def test_cobertura_intra_fichero_y_por_moneda(self):
        d = '2026-11-20'; t0 = 1795132800000   # 20-N 00:00Z
        with tempfile.TemporaryDirectory() as o:
            open(f'{o}/cob_{d}.tsv', 'w').write(f'1\ta\t100\t{t0 + 1000}\t{t0 + 86400000 - 1000}\n')
            open(f'{o}/cobc_{d}.tsv', 'w').write(f'1\teth\t50\t{t0 + 1000}\t{t0 + 86400000 - 1000}\n1\txrp\t50\t{t0 + 1000}\t{t0 + 86400000 - 1000}\n')
            open(f'{o}/gaps_{d}.tsv', 'w').write(f'1\tALL\t{t0 + 3600000}\t{t0 + 3600000 + 130000}\n1\txrp\t{t0 + 7200000}\t{t0 + 7200000 + 200000}\n')
            r = run(['cobertura_dia_v3.py', d, o]); self.assertEqual(r.returncode, 0, r.stderr)
            j = json.load(open(f'{o}/cobertura_{d}.json'))
            self.assertEqual(j['estado'], 'PARTIAL'); self.assertTrue(any(h['tipo'] == 'hueco' for h in j['huecos']))
            self.assertIn((t0 + 3600000) // 300000 * 300000, j['excluir_ventanas_5m'])
            self.assertEqual(j['estado_por_moneda']['xrp']['estado'], 'PARTIAL'); self.assertEqual(j['estado_por_moneda']['eth']['estado'], 'COMPLETE')
            self.assertIn((t0 + 7200000) // 300000 * 300000, j['excluir_por_moneda']['xrp']); self.assertNotIn((t0 + 7200000) // 300000 * 300000, j['excluir_por_moneda']['eth'])   # N1: exclusion por moneda sale de los mismos huecos
            self.assertNotIn((t0 + 7200000) // 300000 * 300000, j['excluir_ventanas_5m'])   # hueco solo de XRP: no global
            cinta(o, d); r = run(['partial_de_cobertura_4dic.py', d], env={'COB_DIR': o}); self.assertEqual(r.stdout.strip(), f'sol:{d},xrp:{d}')   # sol: esperada sin eventos (I1)
    def _cob(self, o, d, files, cobc, gaps, tokcoin=None):
        open(f'{o}/cob_{d}.tsv', 'w').write(''.join('\t'.join(map(str, f)) + '\n' for f in files)); open(f'{o}/cobc_{d}.tsv', 'w').write(''.join('\t'.join(map(str, f)) + '\n' for f in cobc))
        open(f'{o}/gaps_{d}.tsv', 'w').write(''.join('\t'.join(map(str, f)) + '\n' for f in gaps))
        if tokcoin: open(f'{o}/tokcoin_{d}.txt', 'w').write(tokcoin)
        r = run(['cobertura_dia_v3.py', d, o]); self.assertEqual(r.returncode, 0, r.stderr); return json.load(open(f'{o}/cobertura_{d}.json'))
    def test_I1_moneda_esperada_sin_eventos_es_partial(self):
        d = '2026-11-20'; t0 = 1795132800000; a, b = t0 + 1000, t0 + 86400000 - 1000
        with tempfile.TemporaryDirectory() as o:
            j = self._cob(o, d, [(1, 'a', 9, a, b)], [(1, 'eth', 5, a, b), (1, 'xrp', 4, a, b)], [], tokcoin='T1 ETH\nT2 SOL\nT3 XRP\n')
            self.assertEqual(j['estado_por_moneda']['sol']['estado'], 'PARTIAL'); self.assertEqual(j['estado_por_moneda']['sol']['motivo'], 'sin eventos')
            self.assertEqual((j['estado_por_moneda']['eth']['estado'], j['estado_por_moneda']['xrp']['estado']), ('COMPLETE', 'COMPLETE'))
            cinta(o, d); r = run(['partial_de_cobertura_4dic.py', d], env={'COB_DIR': o}); self.assertEqual(r.stdout.strip(), f'sol:{d}')
    def test_I2_hueco_intra_cubierto_por_otro_fichero(self):
        d = '2026-11-20'; t0 = 1795132800000; a, b = t0 + 1000, t0 + 86400000 - 1000; g0, g1 = t0 + 3600000, t0 + 3600000 + 130000
        with tempfile.TemporaryDirectory() as o:   # fichero 1 con hueco de 130 s; fichero 2 (solapado) tiene eventos en ese tramo -> la union no tiene hueco
            j = self._cob(o, d, [(1, 'a', 9, a, b), (2, 'b', 9, g0 - 1000, g1 + 1000)], [(1, 'eth', 5, a, b), (2, 'eth', 5, g0 - 1000, g1 + 1000)], [(1, 'ALL', g0, g1), (1, 'eth', g0, g1)])
            self.assertEqual(j['estado'], 'COMPLETE'); self.assertEqual(j['estado_por_moneda']['eth']['estado'], 'COMPLETE'); self.assertFalse([h for h in j['huecos'] if h['tipo'] == 'hueco'])
        with tempfile.TemporaryDirectory() as o:   # sin fichero 2: el hueco sigue
            j = self._cob(o, d, [(1, 'a', 9, a, b)], [(1, 'eth', 5, a, b)], [(1, 'ALL', g0, g1), (1, 'eth', g0, g1)])
            self.assertEqual(j['estado'], 'PARTIAL'); self.assertEqual(j['estado_por_moneda']['eth']['estado'], 'PARTIAL'); self.assertEqual(j['umbrales']['MAX_HUECO_S'], 120)
    def test_I3_partial_exige_v31_y_falla_cerrado(self):
        d = '2026-11-20'; t0 = 1795132800000; a, b = t0 + 1000, t0 + 86400000 - 1000
        with tempfile.TemporaryDirectory() as o:
            r = run(['partial_de_cobertura_4dic.py', d], env={'COB_DIR': o}); self.assertEqual(r.returncode, 3)                   # ausente
            open(f'{o}/cobertura_{d}.json', 'w').write('{corrupto'); self.assertEqual(run(['partial_de_cobertura_4dic.py', d], env={'COB_DIR': o}).returncode, 3)   # corrupto
            open(f'{o}/cobertura_{d}.json', 'w').write(json.dumps(dict(dia=d, estado='COMPLETE', estado_por_moneda={'eth': {'estado': 'COMPLETE'}}))); self.assertEqual(run(['partial_de_cobertura_4dic.py', d], env={'COB_DIR': o}).returncode, 3)   # sin version v3.1 (cobertura antigua)
            self._cob(o, d, [(1, 'a', 9, a, b)], [(1, 'eth', 5, a, b), (1, 'sol', 5, a, b), (1, 'xrp', 5, a, b)], []); cinta(o, d); r = run(['partial_de_cobertura_4dic.py', d], env={'COB_DIR': o}); self.assertEqual((r.returncode, r.stdout.strip()), (0, ''))
    def test_I5_comparador_ignora_procedencia_no_resultado(self):
        D = '2026-11-25'
        with tempfile.TemporaryDirectory() as o:
            for r_, fecha, pnl in (('A', '2026-12-04', 1), ('B', '2026-12-05', 1)):
                os.makedirs(f'{o}/{r_}/x_inf'); open(f'{o}/{r_}/x_inf/ordenes_K_{D}.pkl', 'w').write('1'); open(f'{o}/{r_}/x_inf/frec_{D}.json', 'w').write(json.dumps(dict(pnl=pnl)))
                open(f'{o}/{r_}/x_inf/etapa1_{D}.json', 'w').write(json.dumps(dict(l3b=dict(fecha=fecha), sha_modulo=r_, t_seg=3 if r_ == 'A' else 4, pkl_sha16='abc')))
            r = run(['compara_salidas_4dic.py', f'{o}/A', f'{o}/B', D]); self.assertEqual(r.returncode, 0, r.stdout)   # fecha, sha_modulo y t_seg distintos: procedencia
            open(f'{o}/B/x_inf/etapa1_{D}.json', 'w').write(json.dumps(dict(l3b=dict(fecha='x'), pkl_sha16='OTRO'))); self.assertEqual(run(['compara_salidas_4dic.py', f'{o}/A', f'{o}/B', D]).returncode, 1)   # sha de CONTENIDO distinto: es diferencia real
            open(f'{o}/B/x_inf/etapa1_{D}.json', 'w').write(open(f'{o}/A/x_inf/etapa1_{D}.json').read()); open(f'{o}/B/x_inf/frec_{D}.json', 'w').write(json.dumps(dict(pnl=2))); self.assertEqual(run(['compara_salidas_4dic.py', f'{o}/A', f'{o}/B', D]).returncode, 1)   # resultado distinto
    def test_I6_pausas_maquina_de_estados(self):
        import importlib.util
        sp = importlib.util.spec_from_file_location('rx', f'{AQ}/cobertura_rx_contraste_5dic.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
        L = lambda h, txt: f'[2026-11-20T{h}+00:00] [libro_estado_ws] registro_libro5 {txt}'
        ms = lambda h: m.ms(f'2026-11-20T{h}+00:00')
        self.assertEqual(m.pausas([L('01:00:00', 'EN PAUSA: x'), L('01:10:00', 'EN PAUSA: x'), L('01:20:00', 'REANUDADO: y')]), [(ms('01:00:00'), ms('01:20:00'))])   # 2.a EN PAUSA no pisa ini
        self.assertEqual(m.pausas([L('02:00:00', 'DESACTIVADO'), L('02:30:00', 'REANUDADO')]), [(ms('02:00:00'), ms('02:30:00'))])                                       # DESACTIVADO abre y se cierra
        self.assertEqual(m.pausas([L('03:00:00', 'EN PAUSA'), '[2026-11-20T03:05:00+00:00] otra cosa', '[observadores_fase0] arrancando 54 observadores en hilos separados']), [(ms('03:00:00'), ms('03:05:00'))])   # reinicio cierra
        self.assertEqual(m.pausas([L('04:00:00', 'EN PAUSA'), L('04:10:00', 'reactivado')]), [(ms('04:00:00'), ms('04:10:00'))])
        self.assertEqual(m.pausas([L('05:00:00', 'EN PAUSA')]), [(ms('05:00:00'), None)]); self.assertEqual(m.pausas([L('06:00:00', 'REANUDADO')]), [])                 # abierta al final; REANUDADO suelto no inventa pausa
    def test_partial_sellado_sale_del_sello_y_esperadas_sin_btc_espurio(self):
        d = '2026-11-20'; t0 = 1795132800000; a, b = t0 + 1000, t0 + 86400000 - 1000
        with tempfile.TemporaryDirectory() as o:
            sello = f'{o}/manifest_tabla.json'; json.dump(dict(dias=['2026-11-16', '2026-11-17', '2026-11-25'], partial=[['xrp', '2026-11-16'], ['xrp', '2026-11-26'], ['xrp', '2026-11-27']]), open(sello, 'w'))
            P = lambda *x: run(['partial_de_cobertura_4dic.py', *x], env=dict(COB_DIR=o, SELLADO_MANIFEST=sello))
            r = P('2026-11-16@sellado', '2026-11-17@sellado', '2026-11-25@sellado'); self.assertEqual((r.returncode, r.stdout.strip()), (0, 'xrp:2026-11-16'), r.stderr)   # IDENTICO al CE.PARTIAL historico (sin 26/27: no pedidos)
            r = P('2026-11-17@sellado'); self.assertEqual((r.returncode, r.stdout.strip()), (0, ''))
            self.assertEqual(P('2026-11-24@sellado').returncode, 3)                                  # dia que no esta en el sello: missing != 0 (fail-closed)
            self.assertEqual(P('2026-11-16@raro').returncode, 3)
            self._cob(o, d, [(1, 'a', 9, a, b)], [(1, 'eth', 5, a, b), (1, 'sol', 5, a, b), (1, 'xrp', 5, a, b)], []); cinta(o, d)
            m = json.load(open(f'{o}/cinta_manifest_{d}.json')); m['estado_cadena_v2v3']['btc'] = dict(estado='PARTIAL'); json.dump(m, open(f'{o}/cinta_manifest_{d}.json', 'w'))   # btc SOLO en estado_cadena_v2v3 (otra cadena)
            r = P(d); self.assertEqual((r.returncode, r.stdout.strip()), (0, '')); r = P(d + '@extra'); self.assertEqual(r.stdout.strip(), '')   # no inventa btc:DIA
            m['por_moneda']['btc'] = dict(frac_mercados_tape=1.0); json.dump(m, open(f'{o}/cinta_manifest_{d}.json', 'w')); self.assertIn(f'btc:{d}', P(d).stdout)   # btc en por_moneda de la cinta SI es una moneda esperada
    def test_am_zonas_cache_depende_de_partial(self):
        import importlib.util
        sp = importlib.util.spec_from_file_location('amz', f'{AQ}/../zonas_estables_4dic/am_zonas_estables_4dic.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
        with tempfile.TemporaryDirectory() as o:
            self.assertFalse(m.cache_reinicia(o, 'xrp:2026-11-16'))                          # sin cache: nada que rehacer
            os.makedirs(f'{o}/cache'); open(f'{o}/cache/c_2026-11-16.npz', 'w').write('x')
            self.assertTrue(m.cache_reinicia(o, 'xrp:2026-11-16'))                           # cache sin marcador (procedencia desconocida): se rehace
            m.escribe_marca_partial(o, 'xrp:2026-11-16,eth:2026-11-17'); self.assertFalse(m.cache_reinicia(o, 'eth:2026-11-17,xrp:2026-11-16'))   # mismo PARTIAL, otro orden: se reutiliza
            self.assertTrue(m.cache_reinicia(o, 'xrp:2026-11-16')); self.assertTrue(m.cache_reinicia(o, 'xrp:2026-11-16,eth:2026-11-17,sol:2026-11-18')); self.assertTrue(m.cache_reinicia(o, ''))   # cambia -> TODA la cache se rehace
    def test_R3_partial_union_libro5_y_cinta_sin_defaults_fijos(self):
        d = '2026-11-20'; t0 = 1795132800000; a, b = t0 + 1000, t0 + 86400000 - 1000; P = lambda o, env=None: run(['partial_de_cobertura_4dic.py', d], env=dict(COB_DIR=o, **(env or {})))
        with tempfile.TemporaryDirectory() as o:   # libro5: hueco solo de ETH; cinta: XRP con 0,99 de mercados y SOL con estado cadena PARTIAL -> union de las dos fuentes
            self._cob(o, d, [(1, 'a', 9, a, b)], [(1, 'eth', 5, a, b), (1, 'sol', 5, a, b), (1, 'xrp', 5, a, b)], [(1, 'eth', t0 + 3600000, t0 + 3600000 + 130000)])
            cinta(o, d, xrp=('COMPLETE', 0.99), sol=('PARTIAL', 1.0)); r = P(o); self.assertEqual((r.returncode, r.stdout.strip()), (0, f'eth:{d},sol:{d},xrp:{d}'), r.stderr)
            cinta(o, d, xrp=('COMPLETE', 0.995)); self.assertEqual(P(o).stdout.strip(), f'eth:{d}')   # 0,995 justo = COMPLETE (umbral < 0,995); sol vuelve a COMPLETE
            cinta(o, d, xrp=('COMPLETE', 0.99)); self.assertEqual(P(o, {'PARTIAL_EXCLUYE': f'xrp:{d}'}).stdout.strip(), f'eth:{d}')   # override unico, explicito
            os.remove(f'{o}/cinta_manifest_{d}.json'); self.assertEqual(P(o).returncode, 3)   # manifest de cinta ausente: fail-closed (missing != 0)
            open(f'{o}/cinta_manifest_{d}.json', 'w').write(json.dumps(dict(dia=d, por_moneda={'xrp': {}}, estado_cadena_v2v3={'xrp': {'estado': 'COMPLETE'}})))
            r = P(o); self.assertEqual((r.returncode, r.stdout.strip()), (0, f'eth:{d},sol:{d},xrp:{d}'), r.stderr)   # MECANISMO 1: sin frac_mercados_tape (xrp) y eth/sol ausentes de la cinta = PARTIAL (nunca 'no consta = bien')
            cinta(o, d); j0 = open(f'{o}/cobertura_{d}.json').read(); j = json.loads(j0); del j['estado_por_moneda']['xrp']; json.dump(j, open(f'{o}/cobertura_{d}.json', 'w')); self.assertEqual(P(o).stdout.strip(), f'eth:{d},xrp:{d}')   # (eth ya PARTIAL por su hueco) moneda esperada AUSENTE de la cobertura de libro5 -> PARTIAL
            open(f'{o}/cobertura_{d}.json', 'w').write(j0); cinta(o, d); m = json.load(open(f'{o}/cinta_manifest_{d}.json')); del m['por_moneda']['sol']; json.dump(m, open(f'{o}/cinta_manifest_{d}.json', 'w')); self.assertEqual(P(o).stdout.strip(), f'eth:{d},sol:{d}')   # moneda ausente de por_moneda de la CINTA (moneda de cinta no esperada: xrp ya fuera arriba) -> PARTIAL
            cinta(o, d, btc=('COMPLETE', 1.0)); self.assertIn(f'btc:{d}', P(o).stdout)   # moneda extra solo en la cinta (no esta en libro5): union -> PARTIAL
        for f in ('cadena_dias_extra_5dic.sh', '../zonas_estables_4dic/am_zonas_estables_4dic.py'):
            s = open(f'{AQ}/{f}').read(); self.assertNotRegex(s, r'xrp:2026', f); self.assertNotIn('ZONAS_PARTIAL', s, f)   # sin listas fijas ni override paralelo
        self.assertEqual(subprocess.run(PY + [f'{AQ}/../zonas_estables_4dic/am_zonas_estables_4dic.py', 'tabla', '--dias', 'x', '--out', 'y'], capture_output=True, text=True).returncode, 2)   # --partial obligatorio (sin default)
    def test_N3_vigia_omitidos_cabecera_neutra_con_rc_y_espera(self):
        with tempfile.TemporaryDirectory() as o:
            lg, es = f'{o}/cp.log', f'{o}/est.json'; open(lg, 'w').write('x\n')
            vg = ['/root/polymarket-research/scripts/vigia_cron_pesado_omitidos.py', '--log', lg, '--estado', es, '--no-telegram']; subprocess.run([sys.executable, '-I', '-B'] + vg, capture_output=True)
            open(lg, 'a').write('2026-12-05T05:30:02Z OMITIDO (cola >55 min): flock a\n2026-12-05T05:31:00Z OMITIDO ESTRICTO (cola >14400 s) rc=75: bash b\n')
            r = subprocess.run([sys.executable, '-I', '-B'] + vg, capture_output=True, text=True); self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn('original rc=0 cola>55 min', r.stdout); self.assertIn('estricto rc=75 cola>14400 s', r.stdout); self.assertNotIn('el original sale rc=0', r.stdout.split('\n')[0])
            open(es, 'w').write('{corrupto'); r = subprocess.run([sys.executable, '-I', '-B'] + vg, capture_output=True, text=True)   # N3: estado corrupto != primera ejecucion: aviso y relectura desde 0
            self.assertIn('AVISO estado ilegible', r.stdout); self.assertIn('2 OMITIDO nuevos', r.stdout); self.assertNotIn('primera ejecucion', r.stdout)
    def test_N4_vigia_omitidos_truncado_lee_log1_desde_offset(self):
        with tempfile.TemporaryDirectory() as o:
            lg, es = f'{o}/cp.log', f'{o}/est.json'; open(lg, 'w').write('2026-12-05T05:00:00Z OMITIDO (cola >55 min): viejo_leido\n')
            vg = ['/root/polymarket-research/scripts/vigia_cron_pesado_omitidos.py', '--log', lg, '--estado', es, '--no-telegram']; run_v = lambda: subprocess.run([sys.executable, '-I', '-B'] + vg, capture_output=True, text=True)
            run_v()                                                                    # 1.a: fija offset al final (historico no se re-avisa)
            with open(lg, 'a') as f: f.write('2026-12-05T05:10:00Z OMITIDO (cola >55 min): sin_leer_antes_del_truncado\n')   # escrito tras el offset y ANTES de rotar
            shutil.copy(lg, lg + '.1'); open(lg, 'w').write('2026-12-05T05:20:00Z OMITIDO (cola >55 min): tras_truncado\n')   # copytruncate: mismo inodo, log nuevo mas pequeno
            r = run_v(); self.assertEqual(r.returncode, 0, r.stderr); self.assertIn('2 OMITIDO nuevos', r.stdout); self.assertIn('sin_leer_antes_del_truncado', r.stdout); self.assertIn('tras_truncado', r.stdout); self.assertNotIn('viejo_leido', r.stdout)
            r = run_v(); self.assertNotIn('OMITIDO nuevos', r.stdout)                  # offset avanzado: sin duplicados
    def test_M1_buscador_asigna_partial_sin_unir_con_el_fijo(self):
        code = "import sys, importlib.util as u; s=u.spec_from_file_location('b','f7_carteras_buscador_4dic_%s.py'); m=u.module_from_spec(s); s.loader.exec_module(m); print(sorted(m.CE.PARTIAL))"
        for v in ('v3', 'v4'):
            r = run(['-c', code % v], env={'BUSC_PARTIAL': 'eth:2026-11-24', 'BUSC_DEV': '2026-11-16,2026-11-24'}); self.assertEqual(r.stdout.strip(), "[('eth', '2026-11-24')]", r.stderr)   # ni xrp:16/26/27 del fijo de combos_exhaustivos
            r = run(['-c', code % v], env={'BUSC_PARTIAL': '', 'BUSC_DEV': '2026-11-16,2026-11-24'}); self.assertEqual(r.stdout.strip(), '[]', r.stderr)             # vacio explicito = nada PARTIAL
            r = run(['-c', code % v], env={'BUSC_DEV': '2026-11-16,2026-11-24'}); self.assertIn("('xrp', '2026-11-16')", r.stdout, r.stderr)                         # sin variable: la calcula partial_de_cobertura_4dic.py sobre los DEV
            r = run(['-c', code % v], env={'BUSC_DEV': '2026-11-16,2026-11-20'}); self.assertNotEqual(r.returncode, 0)                                                 # sin cobertura del dia: rc 3 -> aborta (fail-closed)
    def test_buscador_v4_dev_invalido(self):
        code = "import sys, importlib.util as u; s=u.spec_from_file_location('b','f7_carteras_buscador_4dic_v4.py'); m=u.module_from_spec(s); s.loader.exec_module(m); print('OK', m.DEV)"
        for dev in ('2026-11-16,2026-11-26', '2026-11-16,2026-11-28', '2026-11-16,2026-11-21', '2026-11-16,2026-11-16'):
            r = run(['-c', code], env={'BUSC_DEV': dev}); self.assertNotEqual(r.returncode, 0, dev)
        r = run(['-c', code], env={'BUSC_DEV': '2026-11-16,2026-11-24'}); self.assertIn('OK', r.stdout, r.stderr)
        self.assertNotIn('BUSC_DEV', os.environ)   # entorno del proceso de test intacto (los tests usan subprocess)
    def test_resumen_regA_coste_cero(self):
        with tempfile.TemporaryDirectory() as o:
            open(f'{o}/regA_contrafactual_fee001_2026-11-17.csv', 'w').write('dia,celda,coin,n_unidades,coste,pnl_real_A,pnl_cf_fee001,ev_eur_A,ev_eur_cf,regimen_real,etiqueta\n2026-11-17,c1,eth,0,0.0,0.0,0.0,,,A,X\n2026-11-17,c2,sol,3,10.0,1.0,0.5,0.1,0.05,A,X\n')
            r = run(['resumen_regA_parcial_4dic.py', o]); self.assertEqual(r.returncode, 0, r.stderr)
            md = open(f'{o}/regA_parcial_resumen.md').read(); self.assertIn('| c1 | eth | 0 |', md); self.assertIn('NA', md)
    def test_comparador_conjuntos_asimetricos(self):
        with tempfile.TemporaryDirectory() as o:
            for r_ in ('A', 'B'): os.makedirs(f'{o}/{r_}/x_inf')
            for r_, ex in (('A', True), ('B', False)):
                open(f'{o}/{r_}/x_inf/ordenes_K_2026-11-25.pkl', 'w').write('1'); open(f'{o}/{r_}/x_inf/frec_2026-11-25.json', 'w').write('{"t_seg": %d}' % (1 if ex else 2))
            open(f'{o}/A/x_inf/deep_v2_2026-11-25.pkl', 'w').write('1')    # solo en A => asimetrico
            r = run(['compara_salidas_4dic.py', f'{o}/A', f'{o}/B', '2026-11-25']); self.assertEqual(r.returncode, 1)
            os.remove(f'{o}/A/x_inf/deep_v2_2026-11-25.pkl'); r = run(['compara_salidas_4dic.py', f'{o}/A', f'{o}/B', '2026-11-25']); self.assertEqual(r.returncode, 0, r.stdout)
            r = run(['compara_salidas_4dic.py', f'{o}/vacio', f'{o}/vacio2', '2026-11-25']); self.assertEqual(r.returncode, 1)   # vacio no pasa por vacuidad
if __name__ == '__main__': unittest.main()
