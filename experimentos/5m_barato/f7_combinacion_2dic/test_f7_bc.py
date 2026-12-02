import json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f7_bc as B
import f7_cobertura as CO

REGLA = json.load(open(B.REGLA))
CELDA = CO.nombre(CO.familias()[1])          # una celda W1 cualquiera (nombre valido)


def rec(pnl, ev, das, nu=100):
    return dict(pnl=pnl, lados_U=nu, ev_inc=ev, d_as=das)


def T_con(entries):
    """entries: {(coin, celda, combo): {dia: rec}}"""
    T = {c: {} for c in B.MON}
    for (c, n, cb), v in entries.items():
        T[c][(n, cb)] = v
    return T


class TestBC(unittest.TestCase):
    def test_sello_ok_y_falla_si_cambia(self):
        h, r = B.sello(); self.assertEqual(len(h), 64)
        with tempfile.TemporaryDirectory() as d:
            p = d + '/r.json'; open(p, 'w').write(open(B.REGLA).read()); open(p + '.sha256', 'w').write(open(B.REGLA + '.sha256').read())
            B.sello(p); open(p, 'a').write(' ')
            with self.assertRaises(SystemExit): B.sello(p)

    def test_spearman(self):
        self.assertAlmostEqual(B.spearman([1, 2, 3, 4], [2, 4, 6, 8]), 1.0); self.assertAlmostEqual(B.spearman([1, 2, 3, 4], [8, 6, 4, 2]), -1.0)
        self.assertIsNone(B.spearman([1, 1, 1], [1, 2, 3])); self.assertIsNone(B.spearman([1, 2], [1, 2]))

    def test_candidatas_solo_dev_y_viabilidad(self):
        good = {d: rec(10, 0.05, 0.01) for d in B.DEV}; ev_eval = {d: rec(99, 0.9, 0.5) for d in B.EVAL}
        T = T_con({('eth', CELDA, 'F1|G0'): {**good, **ev_eval}, ('eth', CELDA, 'F3|vigente'): {d: rec(-1, -0.1, 0.0) for d in B.DEV}, ('eth', CELDA, None): good})
        cfgs, tz = B.candidatas_b(T)
        et = {c['combo'] for c in cfgs}
        self.assertEqual(et, {'F1|G0', 'DUP'})                                          # F3 no viable; EVAL ignorada (pnl_dia 10, no 55)
        self.assertAlmostEqual(tz['eth'][0]['pnl_dia_cribado'], 10.0)
        self.assertTrue(all(c['dup'] == (c['combo'] == 'DUP') for c in cfgs))

    def test_cola_b_solo_diseno(self):
        T = T_con({('eth', CELDA, 'F1|G0'): {d: rec(10, 0.05, 0.01) for d in B.DEV}}); cfgs, _ = B.candidatas_b(T)
        L = B.cola_b(cfgs); self.assertEqual({l.split()[1] for l in L}, set(B.DEV)); self.assertTrue(all('K6R_F=F1' in l and 'K6R_BANDA=G0' in l for l in L if 'dup0' in l))
        self.assertFalse(any(d in ' '.join(L) for d in B.EVAL))

    def _cal_data(self, concordante, n_dias=3, ncfg=3):
        cfgs, ea, ee = [], {}, {}
        for i in range(ncfg):
            cb = ['F1|vigente', 'F1|G0', 'ninguno|G0'][i]; et = f'B_x{i}'
            cfgs.append(dict(coin='eth', combo=cb, celda_origen=CELDA, etiqueta=et))
            ea[('eth', CELDA, cb)] = {d: rec(1, 0.01 * (i * 3 + j + 1), 0.01) for j, d in enumerate(B.DEV[:n_dias])}
            ee[('eth', et, None)] = {d: rec(1, (0.01 * (i * 3 + j + 1)) if concordante else -0.01 * (i * 3 + j + 1), 0.01) for j, d in enumerate(B.DEV[:n_dias])}
        return cfgs, T_con(ea), T_con(ee)

    def test_calibra_pasa_y_falla(self):
        cfgs, Ta, Te = self._cal_data(True); c = B.calibra(Ta, Te, cfgs, REGLA, 'eth'); self.assertTrue(c['pasa'], c); self.assertEqual(c['n_parejas'], 9)
        cfgs, Ta, Te = self._cal_data(False); c = B.calibra(Ta, Te, cfgs, REGLA, 'eth'); self.assertFalse(c['pasa'])

    def test_calibra_n_menor_9_fail_closed(self):
        cfgs, Ta, Te = self._cal_data(True, n_dias=2); c = B.calibra(Ta, Te, cfgs, REGLA, 'eth'); self.assertFalse(c['pasa']); self.assertIn('n<9', c['motivo'])

    def test_finalistas_calibracion_y_xrp(self):
        base = {d: rec(5, 0.05, 0.01) for d in B.DEV}; mejorB = {d: rec(9, 0.08, 0.02) for d in B.DEV}
        T = T_con({('eth', CELDA, None): base, ('eth', 'B_x0', None): mejorB, ('xrp', CELDA, None): {d: rec(5, 0.05, 0.01) for d in B.DEV[:2]}})
        cfgs = [dict(coin='eth', combo='F1|G0', etiqueta='B_x0', celda_origen=CELDA)]
        f = B.finalistas(T, cfgs, {'eth': dict(pasa=False)}); self.assertEqual(f['eth']['celda'], 'B_x0')            # ENMIENDA: la calibracion fallida NO excluye las re-sims EXACTAS de B
        f = B.finalistas(T, cfgs, {'eth': dict(pasa=True)}); self.assertEqual(f['eth']['celda'], 'B_x0')
        self.assertEqual(f['xrp']['celda'], CELDA); self.assertTrue(f['xrp']['informativa']); self.assertIsNone(f['sol'])  # ENMIENDA D2: XRP con 2 dias DISENO positivos puede ser finalista (informativa); SOL sin datos: no se rellena

    def test_viable_final_exige_signo_por_dias_y_ev_positivo(self):
        r = B.resume({d: rec(p, 0.05, -0.5) for d, p in zip(B.DEV, (5, 5, -1))}); self.assertTrue(B.viable_final(r))                # 2 de 3 dias con EV>0; la d_as (-0,5) NO filtra (D2)
        r = B.resume({d: rec(p, 0.05, 0.5) for d, p in zip(B.DEV, (5, -1, -1))}); self.assertFalse(B.viable_final(r))               # solo 1 dia positivo
        r = B.resume({d: rec(0, 0.0, 0.01) for d in B.DEV}); self.assertFalse(B.viable_final(r))

    def test_cola_c_eval_sup_y_gemela_inf_6_dias(self):
        L = B.cola_c({'eth': dict(celda=CELDA), 'sol': None, 'xrp': None})
        sup = [l for l in L if 'F4_UP=vigente_sup' in l]; inf = [l for l in L if 'F4_UP=vigente_inf' in l]
        self.assertEqual({l.split()[1] for l in sup}, set(B.EVAL)); self.assertEqual({l.split()[1] for l in inf}, set(B.DEV + B.EVAL)); self.assertTrue(all(l.startswith(CELDA + '_INF ') for l in inf))

    def test_lee_dia_missing_no_es_cero(self):
        t = dict(n_dias=1, lados_U=0, pnl=0, ev_inc=None, as_mkb1_st=None)
        res = dict(metricas=dict(P0=dict(eth=dict(todos=dict(as_mkb1_st=-0.02))), X=dict(eth=dict(todos=t))), emparejado_P0=dict(X=dict(eth=dict(as_emparejado=dict(celda=None, p0=None)))), posthoc={})
        self.assertEqual(B.lee_dia(res, 'eth'), {})
        t2 = dict(n_dias=1, lados_U=10, pnl=1.0, ev_inc=0.1, as_mkb1_st=-0.01)
        res['metricas']['X']['eth']['todos'] = t2; o = B.lee_dia(res, 'eth')
        self.assertIsNone(o['X'][None]['d_as'])                                                                         # AS ausente => None, no 0

    def test_con_paridad(self):
        L = B.con_paridad(['X 2026-11-16 0 A=1', '', 'Y 2026-11-17 0 F7_MAX_VIVAS=8 F7_SLUG_CAP=1']); self.assertEqual(len(L), 2); self.assertTrue(all('F7_MAX_VIVAS=8' in l and 'F7_SLUG_CAP=1' in l for l in L)); self.assertEqual(L[1].count('F7_MAX_VIVAS'), 1); self.assertTrue(all('F7_BANDA_EJEC=1' in l for l in L)); self.assertEqual(B.con_paridad(L), L)

    def test_conjunta_mismas_familias_y_distintas(self):
        # engineer 2-Dic noche: variante POR MONEDA (runner v5). Familias distintas ya son SIMULABLES; NO_SIMULABLE solo con DUP mixto o PA/G3 mixto.
        fams = [f for f in CO.familias() if f[2] in ('G250', 'sinG')]; f = fams[2]; n1, n2 = CO.nombre(f, 'A'), CO.nombre(f, 'B')
        r = B.conjunta({'eth': dict(celda=n1), 'sol': dict(celda=n2), 'xrp': None}, {}, paridad_ok=False)
        self.assertEqual(r['estado'], 'SIMULABLE'); self.assertEqual(r['coins'], ['eth', 'sol']); self.assertEqual(r['kd'], {'eth': 1, 'sol': 3}); self.assertEqual(r['ruta'], 'v5_por_moneda')
        self.assertEqual(r['config']['k_deep'], {'eth': 1, 'sol': 3}); self.assertTrue(r['cartera_aditiva_no_validada'])
        self.assertTrue(all('F7_COINS=eth,sol' in l and 'F7_MAX_VIVAS=8' in l and 'F7_CFG_POR_MONEDA=' in l and 'F7_KSEM' not in l for l in r['lineas'])); self.assertEqual({l.split()[1] for l in r['lineas']}, set(B.DEV + B.EVAL))
        g = [x for x in fams if x != f][0]
        r = B.conjunta({'eth': dict(celda=n1), 'sol': dict(celda=CO.nombre(g)), 'xrp': None}, {}, paridad_ok=True); self.assertEqual(r['estado'], 'SIMULABLE'); self.assertFalse(r['cartera_aditiva_no_validada'])
        pa = [x for x in CO.familias() if x[2] in ('PA', 'G3')]
        if pa:
            r = B.conjunta({'eth': dict(celda=n1), 'sol': dict(celda=CO.nombre(pa[0])), 'xrp': None}, {}); self.assertEqual(r['estado'], 'CONJUNTA_NO_SIMULABLE')
            r = B.conjunta({'eth': dict(celda=CO.nombre(pa[0])), 'sol': dict(celda=CO.nombre(pa[0])), 'xrp': None}, {}); self.assertEqual(r['estado'], 'SIMULABLE'); self.assertEqual(r['ruta'], 'v4_uniforme'); self.assertTrue(all('K6R_KDEEP' in l for l in r['lineas']))
        cfg_de = {'X': dict(familia=list(f), f='ninguno', banda='vigente', dup=1, kd=None, etiqueta='X'), 'Y': dict(familia=list(f), f='ninguno', banda='vigente', dup=0, kd=None, etiqueta='Y')}
        self.assertEqual(B.conjunta({'eth': dict(celda='X'), 'sol': dict(celda='Y'), 'xrp': None}, cfg_de)['estado'], 'CONJUNTA_NO_SIMULABLE')
        self.assertEqual(B.conjunta({'eth': dict(celda=n1), 'sol': None, 'xrp': None}, {})['estado'], 'NO_APLICA')

    def test_paridad_validada_exige_sello_y_sha(self):
        import tempfile, json as _j, hashlib as _h, os as _o
        d = tempfile.mkdtemp(); p = d + '/s.json'
        self.assertFalse(B.paridad_validada(p))
        sha = {f: _h.sha256(open(_o.path.join(B.AQUI, f), 'rb').read()).hexdigest() for f in B.ARCHIVOS_PARIDAD}
        _j.dump(dict(a_identidad='PASS', b_por_moneda='PASS', sha256=sha), open(p, 'w')); self.assertTrue(B.paridad_validada(p))
        _j.dump(dict(a_identidad='PASS', b_por_moneda='FAIL', sha256=sha), open(p, 'w')); self.assertFalse(B.paridad_validada(p))
        sha['f7_porm.py'] = '0' * 64; _j.dump(dict(a_identidad='PASS', b_por_moneda='PASS', sha256=sha), open(p, 'w')); self.assertFalse(B.paridad_validada(p))
        open(p, 'w').write('{roto'); self.assertFalse(B.paridad_validada(p))

    def test_compara_conjunta(self):
        t = lambda p, e: dict(todos=dict(pnl=p, n_dias=6, ev_inc=e, rell_dia=10.0))
        res = dict(metricas={'C': {'eth': t(6.0, 0.02)}, 'S': {'eth': t(3.0, 0.01)}}); r = B.compara_conjunta('eth', res, 'C', 'S')
        self.assertAlmostEqual(r['delta_pnl_dia'], 0.5); self.assertAlmostEqual(r['delta_ev_inc'], 0.01)

    def test_parse_celda_kd(self):
        f = CO.familias()[2]; self.assertEqual(B.parse_celda(CO.nombre(f, 'B')), (f, CO.KD_ROT[1])); self.assertEqual(B.parse_celda(CO.nombre(f)), (f, None))


if __name__ == '__main__':
    unittest.main()
