"""Tests del orquestador cadena_dias_extra_5dic.sh (5-Dic, ronda 19: VERIFICAR en vez de redirigir) con STUBS: nunca cron_pesado real ni sims/r5/units reales (todo en un directorio temporal).
Ejecutar: python3 -m unittest test_cadena_5dic -v
Cubre: directorio nuevo por corrida; nada fuera de el; interrupcion -> la siguiente corrida empieza de cero; sin FIN de C AMPLIO -> BLOCKED sin escribir nada; ULTIMO_COMPLETO solo si COMPLETE; paso fallido -> dependientes bloqueados; rc 75 -> reintento;
huella de ENTRADAS y de CODIGO (inicio/fin) -> PARTIAL con motivo y lista; fallo de huella final; vista mixta REAL sobre fixture; humo de cada .py real tocado (--help / fixture / nombres indefinidos)."""
import os, sys, json, glob, shutil, tempfile, subprocess, unittest, hashlib, time
AQ = os.path.dirname(os.path.abspath(__file__)); ORQ = f'{AQ}/cadena_dias_extra_5dic.sh'; MFH = f'{AQ}/cadena_manifest_5dic.py'
DIAS = ('2026-11-25', '2026-11-24', '2026-11-18', '2026-11-16', '2026-11-17'); DIAS4 = ('2026-11-24', '2026-11-18', '2026-11-16', '2026-11-17')
CR2 = 'B_W1_K6R_on_G250_W0_c8_ninguno_L030_dup0'; S1 = ('S1a', 'S1b'); P2 = ('P2a',); F118 = (CR2, 'F7b', 'F7c')

STUB_RUN = r'''#!/bin/bash
# stub de run_f7_dia_v4/v5: $1 celda $2 dia $3 W resto envs. Crea frec_DIA.json + f7_modulos_DIA.json (contenido ligado al r5 del dia). Idempotente como el real: si hay salida mas nueva que r5, no hace nada.
C=$1; D=$2; X=$F7_F4_ROOT/motor/$C/x_inf; R5=$F7_ALT/r5_l2_$D.pkl
[ "$STUB_FALLA" = "$C $D" ] && { echo "$(date +%s.%N) FALLA $C $D" >> $STUB_LOG; exit 1; }
[ "$STUB_NOOP" = "$C $D" ] && { echo "NOOP $C $D" >> $STUB_LOG; exit 0; }
if [ -s $X/frec_$D.json ] && [ $X/frec_$D.json -nt $R5 ]; then exit 0; fi
if [ "$STUB_CORTA" = "$C $D" ]; then echo "CORTE $C $D" >> $STUB_LOG; kill -9 $(cat $F7_F4_ROOT/../cadena.pid); exit 9; fi
echo "ENVX [$EST0|$ENL_L2|$F7_L2_COPIA|$R5_L2D]" >> $STUB_LOG
if [ "$STUB_MUTA" = 1 ] && [ ! -f $STUB_LOG.muta ]; then touch $STUB_LOG.muta; for f in $STUB_O/g_2026-11-17.csv $STUB_P/estado/p2_cfg/x; do echo MUTADO >> $f; done; fi
[ "$STUB_BORRA" = 1 ] && rm -f $SELLADO_MANIFEST
[ "$STUB_CODE" = 1 ] && echo '# cambio' >> $STUB_MOD
mkdir -p $X; echo "SIM $C $D sin_excluir=${F7_SIN_EXCLUIR:-0}" >> $STUB_LOG
printf '{"celda":"%s","dia":"%s","r5":"%s"}\n' $C $D "$(cat $R5)" > $X/frec_$D.json; echo '{"m":1}' > $X/f7_modulos_$D.json
if [ "$STUB_VIEJA" = "$C $D" ]; then touch -d 2001-01-01 $X/frec_$D.json $X/f7_modulos_$D.json; fi
'''
STUB_UNITS = r'''#!/bin/bash
C=$1; D=$2; f=$(ls $F4X_RUN/motor/$C/*_inf/frec_$D.json | head -1); [ -n "$f" ] || exit 1
mkdir -p $F4X_RUN/f7/units; echo "UNIT $C $D" >> $STUB_LOG; { cat $f; echo unit; } > $F4X_RUN/f7/units/${C}_$D.pkl
'''
STUB_R5 = r'''#!/bin/bash
D=$1; echo "R5 $D" >> $STUB_LOG; for k in l2 snap ev; do echo "r5-$D-$k" > $R5_OUT/r5_${k}_${D}_v3.pkl; done; echo '{}' > $R5_OUT/r5_dia_${D}_v3.json
'''
STUB_CMP = r'''#!/bin/bash
echo "CMP $1" >> $STUB_LOG; if [ "$STUB_REG_DIFF" = 1 ]; then echo '{"diferencias": ["x"]}'; exit 1; fi; echo '{"identicos": ["a"], "diferencias": []}'
'''
STUB_ZON = r'''#!/bin/bash
# stub de am_zonas_estables_4dic.py: tabla --dias T --out DD --partial P --sin-puerta | zonas --tabla-dir DD --out Z ...
sub=$1; shift; while [ $# -gt 0 ]; do case $1 in --out) OUT=$2; shift;; --partial) PARTIAL=$2; shift;; --dias) DIAS=$2; shift;; --tabla-dir) TD=$2; shift;; esac; shift; done
if [ $sub = tabla ]; then echo "ZON tabla $(basename $OUT) partial=$PARTIAL" >> $STUB_LOG; mkdir -p $OUT; printf '{"dias": "%s", "partial": "%s"}\n' "$DIAS" "$PARTIAL" > $OUT/zonas_tabla_manifest.json
  for c in eth sol xrp; do echo "tabla-$c-$PARTIAL" > $OUT/tabla_$c.npz; done; echo et > $OUT/etiquetas.npz; echo '{"celdas": []}' > $OUT/manifest_tabla.json
else echo "ZON zonas $(basename $TD)" >> $STUB_LOG; { echo zonas; cat $TD/zonas_tabla_manifest.json; } > $OUT; fi
'''
STUB_VISTA = r'''#!/bin/bash
echo "VISTA $2" >> $STUB_LOG; mkdir -p $1; echo '{}' > $1/vista_manifest.json
'''
STUB_SEM = r'''#!/bin/bash
if [ "$STUB_SEM_FAIL" = 1 ]; then echo semillas-falla; exit 1; fi
echo '{}' > $1
'''
STUB_BUSC = r'''#!/bin/bash
while [ $# -gt 0 ]; do case $1 in --salida) S=$2; shift;; esac; shift; done
echo "BUSC $(basename $(dirname $S)) partial=$BUSC_PARTIAL dev=$BUSC_DEV" >> $STUB_LOG; mkdir -p $S; echo "resumen partial=$BUSC_PARTIAL" > $S/CARTERAS_RESUMEN.md; echo '{}' > $S/CARTERAS_ETH.json; echo '{"ok": 1}' > $S/CARTERAS_DONE
'''
STUB_TG = '#!/bin/bash\necho "$1" >> $STUB_TGLOG\n'
STUB_CP = r'''#!/bin/bash
echo "CP $*" >> $STUB_CPLOG
if [ -n "$STUB_CP_OMIT" ] && [ -f "$STUB_CP_OMIT" ]; then n=$(cat $STUB_CP_OMIT); if [ "$n" -gt 0 ]; then echo $((n-1)) > $STUB_CP_OMIT; echo "OMIT $*" >> $STUB_CPLOG; exit 75; fi; fi
exec "$@"
'''


def w(p, txt='', mode=None):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f:
        f.write(txt)
    if mode:
        os.chmod(p, mode)


def cob(d, estado='COMPLETE'):
    return json.dumps(dict(dia=d, version='v3.1', estado='COMPLETE', estado_por_moneda={c: dict(estado=estado if c == 'xrp' and estado != 'COMPLETE' else 'COMPLETE') for c in ('eth', 'sol', 'xrp')}))


def cinta(d, xrp_frac=1.0):
    return json.dumps(dict(dia=d, por_moneda={c: dict(frac_mercados_tape=(xrp_frac if c == 'xrp' else 1.0)) for c in ('eth', 'sol', 'xrp')}, estado_cadena_v2v3={c: dict(estado='COMPLETE') for c in ('eth', 'sol', 'xrp')}))


def nombres_indefinidos(path):
    """nombres globales usados (en cualquier ambito) que no se definen a nivel de modulo ni son builtins: caza NameError sin ejecutar (p. ej. una variable cuya asignacion quedo dentro de un comentario)."""
    import symtable, builtins
    src = open(path).read(); top = symtable.symtable(src, path, 'exec'); definidos = set(dir(builtins)) | {'__file__', '__name__', '__doc__'}
    def todos(t):
        yield t
        for c in t.get_children(): yield from todos(c)
    for t in todos(top):
        for sy in t.get_symbols():
            if (t is top or sy.is_declared_global()) and (sy.is_assigned() or sy.is_imported() or sy.is_namespace()): definidos.add(sy.get_name())
    malos = set()
    for t in todos(top):
        for sy in t.get_symbols():
            if sy.is_global() and sy.is_referenced() and sy.get_name() not in definidos: malos.add(sy.get_name())
    return sorted(malos)


class Mundo:
    """sandbox completo: raiz de datos (CAD_F), stubs y entorno."""
    def __init__(self, tmp, plantilla_17=True):
        self.T = tmp; self.F = f'{tmp}/paso3'; self.H = f'{self.F}/sesgo_motor_29nov/ms2ref'; self.O = f'{self.H}/l2v3'; self.CI = f'{self.F}/cierre_29nov'
        self.P = f'{self.F}/frecuencia_30nov/f4/f7/c_amplio_3dic'; self.F4X = f'{self.F}/frecuencia_30nov/f4_dias_extra'; self.RUNS = f'{self.F}/frecuencia_30nov/dias_extra_runs'; self.LOG = f'{tmp}/calls.log'
        for d in DIAS + ('2026-11-15',):
            w(f'{self.O}/d_{d}.csv', 'd\n'); w(f'{self.O}/s_{d}.csv', 's\n'); w(f'{self.O}/g_{d}.csv', 'g\n'); w(f'{self.O}/tok_{d}.txt', 'T 1\n'); w(f'{self.O}/files_{d}.txt', '1 f\n'); w(f'{self.O}/cobertura_{d}.json', cob(d))
            now = time.time()
            for k in ('d_%s.csv', 's_%s.csv', 'g_%s.csv', 'files_%s.txt', 'tok_%s.txt'): os.utime(f'{self.O}/' + k % d, (now - 100, now - 100))   # la cobertura es MAS NUEVA que d_/s_/g_/files_ (como la deja r5b_extrae)
            os.utime(f'{self.O}/cobertura_{d}.json', (now - 50, now - 50))
            w(f'{self.H}/r1_ev_{d}.pkl', 'ev'); w(f'{self.H}/r1_ord_{d}.pkl', 'ord'); w(f'{self.CI}/cinta/tape_{d}.pkl', 'tape'); w(f'{self.CI}/cinta/cinta_manifest_{d}.json', cinta(d))
        w(f'{self.P}/combos_exhaustivos_4dic/manifest_tabla.json', json.dumps(dict(dias=['2026-11-16', '2026-11-17', '2026-11-25'], partial=[['xrp', '2026-11-16'], ['xrp', '2026-11-26']])))
        self.cola_s1 = ''.join(f'{c} {d} 25 F7_X=1\n' for c in S1 for d in ('2026-11-16', '2026-11-17')) if plantilla_17 else ''
        w(f'{self.P}/estado/p2_cfg/x', 'cfg\n'); w(f'{self.P}/estado/cola_S1.txt', self.cola_s1); w(f'{self.P}/estado/cola_P2.txt', ''.join(f'{c} {d} 0 F7_PW_LABELS=x\n' for c in P2 for d in ('2026-11-16', '2026-11-17')) if plantilla_17 else '')
        w(f'{self.T}/cola118.txt', ''.join(f'{c} 0 F7_K=1\n' for c in F118))
        self.camplio_completo(); w(f'{tmp}/codigo/mod.py', 'x = 1\n')
        S = f'{tmp}/stubs'
        for n, t in (('run.sh', STUB_RUN), ('units.sh', STUB_UNITS), ('r5.sh', STUB_R5), ('cmp.sh', STUB_CMP), ('zon.sh', STUB_ZON), ('vista.sh', STUB_VISTA), ('sem.sh', STUB_SEM), ('busc.sh', STUB_BUSC), ('tg.sh', STUB_TG), ('cp.sh', STUB_CP)):
            w(f'{S}/{n}', t, 0o755)
        w(f'{S}/enlaza.sh', '#!/bin/bash\necho "ENLAZA $1" >> $STUB_LOG; mkdir -p $ENL_ALT; for k in l2 snap; do cp $ENL_R5/r5_${k}_$1_v3.pkl $ENL_ALT/r5_${k}_$1.pkl; done\n', 0o755)
        e = {k: v for k, v in os.environ.items() if not k.startswith(('CAD_', 'STUB_', 'BUSC_'))}
        e.update(CAD_F=self.F, CAD_RUNS=self.RUNS, CAD_CP=f'{S}/cp.sh', CAD_RUN_V4=f'{S}/run.sh', CAD_R5_CMD=f'bash {S}/r5.sh', CAD_ENLAZA=f'{S}/enlaza.sh', CAD_UNITS_CMD=f'bash {S}/units.sh',
                 CAD_CMP_S1=f'bash {S}/cmp.sh', CAD_CMP_F7=f'bash {S}/cmp.sh', CAD_ZON_CMD=f'bash {S}/zon.sh', CAD_VISTA_CMD=f'bash {S}/vista.sh', CAD_SEM_CMD=f'bash {S}/sem.sh', CAD_BUSC_CMD=f'bash {S}/busc.sh', CAD_TG=f'{S}/tg.sh',
                 CAD_COLA118=f'{tmp}/cola118.txt', CAD_N118='3', CAD_NCA='3', CAD_POLL='0', CAD_CODIGO_DIRS=f'{tmp}/codigo', STUB_O=self.O, STUB_NOOP='', STUB_VIEJA='', STUB_SEM_FAIL='', STUB_CP_OMIT='', CAD_HHMM_FAKE='1200', CAD_ESPERA_MAX='0', CAD_SIN_GUARDA='1', CAD_MINGB='0',
                 COB_DIR=self.O, CINTA_DIR=f'{self.CI}/cinta', SELLADO_MANIFEST=f'{self.P}/combos_exhaustivos_4dic/manifest_tabla.json',
                 STUB_LOG=self.LOG, STUB_P=self.P, STUB_MOD=f'{tmp}/codigo/mod.py', STUB_MUTA='', STUB_CODE='', STUB_BORRA='', STUB_TGLOG=f'{tmp}/tg.log', STUB_CPLOG=f'{tmp}/cp.log', STUB_FALLA='', STUB_CORTA='', STUB_REG_DIFF='0')
        self.env = e; open(self.LOG, 'a').close()

    def camplio_completo(self, estado='COMPLETE', fin='COMPLETE', marca_fin_cadena=False):
        w(f'{self.P}/run_manifest.json', json.dumps(dict(job='C_AMPLIO', estado=estado, aditivas_P2='COMPLETE', bloques={'S1': dict(esperados=3, hechos=3, fallidos=[]), 'INF': dict(estado='NO_GENERADO')})))
        w(f'{self.P}/FIN_C_AMPLIO', f'{fin} 2026-12-05T00:00:00Z x\n')
        if marca_fin_cadena:
            w(f'{self.P}/FIN_CADENA', '')

    def corre(self, *args, env=None, timeout=300):
        e = dict(self.env); e.update(env or {})
        return subprocess.run(['bash', ORQ, *args], env=e, capture_output=True, text=True, timeout=timeout)

    def calls(self, prefijo=None):
        L = [(l.split(maxsplit=1) + [''])[:2] for l in open(self.LOG).read().splitlines() if l.strip()]
        return [tuple(x) for x in L if prefijo is None or x[0] == prefijo]

    def n(self, prefijo, contiene=''):
        return sum(1 for k, v in self.calls(prefijo) if contiene in v)

    def runs(self):
        return sorted(d for d in glob.glob(f'{self.RUNS}/2*') if os.path.isdir(d))

    def manifest(self, run):
        return json.load(open(f'{run}/run_manifest.json'))

    def arbol(self, excluye_runs=True):
        """foto del arbol de datos (ruta -> (size, mtime_ns)) sin los directorios de corridas."""
        out = {}
        for d, ds, fs in os.walk(self.F):
            if excluye_runs and d.startswith(self.RUNS):
                continue
            for f in fs:
                p = os.path.join(d, f); st = os.stat(p); out[p] = (st.st_size, st.st_mtime_ns)
        return out


class T(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.mkdtemp(prefix='cad5dic_'); self.addCleanup(shutil.rmtree, self._td, True); self.M = Mundo(self._td)

    def ok(self, r):
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_1_directorio_nuevo_por_corrida_y_nada_fuera(self):
        antes = self.M.arbol(); self.ok(self.M.corre()); self.ok(self.M.corre())
        rs = self.M.runs(); self.assertEqual(len(rs), 2); self.assertNotEqual(rs[0], rs[1])
        for r in rs:
            m = self.M.manifest(r); self.assertEqual(m['estado'], 'COMPLETE'); self.assertEqual(m['cobertura_pasos'].get('fallo', 0), 0)
            self.assertTrue(glob.glob(f'{r}/f4/f7/units/*.pkl') and glob.glob(f'{r}/zonas/*/zonas.json') and glob.glob(f'{r}/r5/r5_l2_*_v3.pkl'))
        self.assertEqual(self.M.arbol(), antes, 'la corrida escribio FUERA de su directorio (arbol compartido distinto)')
        self.assertFalse(os.path.exists(f'{self.M.F4X}'), 'f4_dias_extra no debe existir ni tocarse')
        self.assertEqual(os.path.realpath(f'{self.M.RUNS}/ULTIMO_COMPLETO'), os.path.realpath(rs[-1]))
        # sin reanudacion: la segunda corrida rehizo TODO desde cero (mismos conteos que la primera)
        self.assertEqual(self.M.n('R5'), 10); self.assertEqual(self.M.n('R5', '2026-11-25'), 2)

    def test_2_interrupcion_la_siguiente_empieza_de_cero(self):
        r = self.M.corre(env=dict(STUB_CORTA=f'{S1[0]} 2026-11-17'))
        self.assertNotEqual(r.returncode, 0); self.assertEqual(len(self.M.runs()), 1)
        self.assertFalse(os.path.lexists(f'{self.M.RUNS}/ULTIMO_COMPLETO'))
        m1 = self.M.manifest(self.M.runs()[0]); self.assertEqual(m1['estado'], 'RUNNING', 'un proceso muerto sin senal queda sin FIN (PARTIAL/FAILED por evidencia, nunca COMPLETE)')
        n_r5 = self.M.n('R5'); self.ok(self.M.corre())
        self.assertEqual(len(self.M.runs()), 2); self.assertEqual(self.M.n('R5') - n_r5, 5, 'la corrida nueva debe hacer los 5 R5 de cero')
        self.assertEqual(self.M.manifest(self.M.runs()[1])['estado'], 'COMPLETE')
        self.assertEqual(os.path.realpath(f'{self.M.RUNS}/ULTIMO_COMPLETO'), os.path.realpath(self.M.runs()[1]))
        self.assertTrue(glob.glob(f'{self.M.runs()[0]}/f4/motor/*'), 'los restos de la corrida interrumpida se quedan en SU directorio (no se apartan ni se tocan)')

    def test_3_sin_fin_de_camplio_blocked_sin_escribir_nada(self):
        for estado, fin in (('FAILED', 'FAILED'), ('RUNNING', 'RUNNING')):
            self.M.camplio_completo(estado=estado, fin=fin); antes = self.M.arbol(excluye_runs=False)
            r = self.M.corre(); self.assertEqual(r.returncode, 4, r.stdout + r.stderr); self.assertIn('BLOCKED', r.stdout)
            self.assertEqual(self.M.arbol(excluye_runs=False), antes); self.assertFalse(os.path.exists(self.M.RUNS), 'BLOCKED no debe crear ni el directorio de corridas')
            self.assertEqual(self.M.n('R5'), 0)

    def test_4_ultimo_completo_solo_si_complete(self):
        r = self.M.corre(env=dict(STUB_FALLA=f'{S1[0]} 2026-11-17')); self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertFalse(os.path.lexists(f'{self.M.RUNS}/ULTIMO_COMPLETO'))
        m = self.M.manifest(self.M.runs()[0]); self.assertEqual(m['estado'], 'PARTIAL'); pas = {p['paso']: p['estado'] for p in m['pasos']}
        self.assertEqual(pas[f'SIM_{S1[0]}_2026-11-17'], 'fallo'); self.assertEqual(pas['SIMS_2026-11-17'], 'fallo'); self.assertEqual(pas['UCA_2026-11-17'], 'bloqueado')   # dependientes no avanzan
        self.assertEqual(pas['R5_2026-11-18'], 'ok');
        self.ok(self.M.corre()); self.assertEqual(os.path.realpath(f'{self.M.RUNS}/ULTIMO_COMPLETO'), os.path.realpath(self.M.runs()[1]))
        r = self.M.corre(env=dict(STUB_REG_DIFF='1')); self.assertNotEqual(r.returncode, 0)   # una corrida posterior que falla NO mueve el enlace
        self.assertEqual(os.path.realpath(f'{self.M.RUNS}/ULTIMO_COMPLETO'), os.path.realpath(self.M.runs()[1]))

    def test_5_rc75_reintenta_y_salida_vieja_es_fallo(self):
        w(f'{self._td}/omit', '3'); self.ok(self.M.corre(env=dict(STUB_CP_OMIT=f'{self._td}/omit')))
        self.assertGreaterEqual(open(f'{self._td}/cp.log').read().count('OMIT'), 3)
        r = self.M.corre(env=dict(STUB_VIEJA=f'{S1[0]} 2026-11-24')); self.assertNotEqual(r.returncode, 0)
        self.assertIn('no mas nueva que el marcador', open(f'{self.M.runs()[-1]}/cadena.log').read())

    def test_7_run_manifest_registro(self):
        w(f'{self.M.H}/calldata.json', '{"tx": 1}'); self.ok(self.M.corre()); r = self.M.runs()[0]; m = self.M.manifest(r)
        self.assertEqual(m['estado'], 'COMPLETE'); self.assertEqual(m['motivo'], ''); self.assertTrue(m['fin']); self.assertEqual(len(m['calldata_json_sha256']), 16); self.assertNotEqual(m['calldata_json_sha256'], 'MISSING')
        self.assertIn('sello_latencias_LVA', m)   # solo registro (puede ser ERROR sin afectar al estado)
        for k in ('entradas', 'codigo'): self.assertGreater(m['huellas'][k]['n_ficheros_inicio'], 0); self.assertEqual(m['huellas'][k]['n_ficheros_inicio'], m['huellas'][k]['n_ficheros_fin']); self.assertEqual(m['huellas'][k]['cambiados'], [])
        self.assertFalse(os.path.exists(f'{r}/inputs'), 'ya no se copian entradas')
        self.assertTrue(os.path.exists(f'{r}/cadena.log') and os.path.exists(f'{r}/stdout.log') and not os.path.exists(f'{r}/cadena.pid'))
        self.assertTrue(all(v == '[|||]' for k, v in self.M.calls('ENVX')), 'ningun lector se redirige a copias')

    def test_8_semillas_fallo_es_fatal_y_plantilla_incorrecta(self):
        r = self.M.corre(env=dict(STUB_SEM_FAIL='1')); self.assertNotEqual(r.returncode, 0)
        pas = {p['paso']: p['estado'] for p in self.M.manifest(self.M.runs()[0])['pasos']}; self.assertEqual(pas['CARTERAS_E1_24N'], 'fallo')
        r = self.M.corre(env=dict(CAD_NCA='4')); self.assertNotEqual(r.returncode, 0); self.assertEqual({p['paso']: p['estado'] for p in self.M.manifest(self.M.runs()[-1])['pasos']}['PLANTILLA'], 'fallo')

    def test_9_entradas_cambiadas_es_partial_con_lista(self):
        r = self.M.corre(env=dict(STUB_MUTA='1')); self.assertEqual(r.returncode, 1, r.stdout + r.stderr); d = self.M.runs()[0]; m = self.M.manifest(d)
        self.assertEqual(m['estado'], 'PARTIAL'); self.assertIn('entradas_cambiadas', m['motivo']); self.assertNotIn('codigo_cambiado', m['motivo'])
        cam = m['huellas']['entradas']['cambiados']; self.assertIn(f'{self.M.O}/g_2026-11-17.csv', cam); self.assertIn(f'{self.M.P}/estado/p2_cfg/x', cam); self.assertEqual(len(cam), 2)
        self.assertFalse(os.path.lexists(f'{self.M.RUNS}/ULTIMO_COMPLETO'))

    def test_10_codigo_cambiado_es_partial_con_lista_y_sin_enlace(self):
        r = self.M.corre(env=dict(STUB_CODE='1')); self.assertEqual(r.returncode, 1, r.stdout + r.stderr); m = self.M.manifest(self.M.runs()[0])
        self.assertEqual(m['estado'], 'PARTIAL'); self.assertIn('codigo_cambiado', m['motivo']); self.assertEqual(m['huellas']['codigo']['cambiados'], [f'{self._td}/codigo/mod.py']); self.assertEqual(m['huellas']['entradas']['cambiados'], [])
        self.assertFalse(os.path.lexists(f'{self.M.RUNS}/ULTIMO_COMPLETO'))

    def test_11_rutas_sin_barra_final(self):
        # variables de ruta SIN barra final: enlaza_alt real y lectores
        d = f'{self._td}/enl'; w(f'{d}/r5/r5_l2_2026-11-25_v3.pkl', 'x'); w(f'{d}/r5/r5_snap_2026-11-25_v3.pkl', 'y')
        e = dict(os.environ, ENL_ALT=f'{d}/alt', ENL_R5=f'{d}/r5')
        self.ok(subprocess.run(['bash', f'{AQ}/enlaza_alt.sh', '2026-11-25'], env=e, capture_output=True, text=True))
        for k in ('l2/tok_2026-11-25.txt', 'r5_l2_2026-11-25.pkl', 'r5_snap_2026-11-25.pkl', 'l2/g_2026-11-25.csv'):
            t = os.readlink(f'{d}/alt/{k}'); self.assertTrue('//' not in t, t)
        # todo os.environ.get de ruta en los scripts tocados normaliza con rstrip('/')
        for f, v in ((f'{AQ}/r5_l2_v3.py', 'R5_OUT'), (f'{AQ}/compara_regresion_25n.py', 'R5_OUT'), (f'{AQ}/compara_regresion_25n.py', 'F4X_RUN'), (f'{AQ}/compara_regresion_f7_v2.py', 'F4X_RUN'), (f'{AQ}/arma_vista_mixta_4dic.py', 'F4X_RUN'), (f'{AQ}/arma_vista_mixta_4dic.py', 'EST0'),
                     (f'{AQ}/../zonas_estables_4dic/am_zonas_estables_4dic.py', 'F4X_RUN')):
            for ln in open(f).read().replace('\n', '\n').split('\n'):
                if f"environ.get('{v}'" in ln: self.assertIn("rstrip('/')", ln, f'{f}: {v}')
        self.assertIn('ALT=${ALT%/}', open(f'{AQ}/run_f7_dia_v4.sh').read()); self.assertIn('F4=${F4%/}', open(f'{AQ}/run_f7_dia_v4.sh').read())

    def test_12_fallo_de_huella_final_motivo_propio(self):
        r = self.M.corre(env=dict(STUB_BORRA='1')); self.assertNotEqual(r.returncode, 0); m = self.M.manifest(self.M.runs()[0])
        self.assertNotEqual(m['estado'], 'COMPLETE'); self.assertIn('huella_entradas_final_fallida', m['motivo'])

    def test_13_vista_mixta_real_sobre_fixture(self):
        b = f'{self._td}/vb'; ex = f'{self._td}/vx'; E0 = f'{b}/f4/f7/c_amplio_3dic'
        w(f'{E0}/combos_exhaustivos_4dic/manifest_tabla.json', json.dumps(dict(celdas=['F7a']))); os.makedirs(f'{E0}/estado/S1'); os.makedirs(f'{E0}/estado/P2')
        w(f'{E0}/estado/cola_S1.txt', 'S1a 2026-11-17 25 F7_X=1\n'); w(f'{E0}/estado/cola_P2.txt', 'P2a 2026-11-17 0 F7_PW_LABELS=x\n'); w(f'{E0}/estado/S1/ya.txt', 'x')
        for c in ('F7a', 'S1a', 'P2a'): w(f'{b}/f4/motor/{c}/x_inf/frec_2026-11-16.json', '{}'); w(f'{b}/f4/motor/{c}/x_inf/config.json', '{}')
        w(f'{b}/f4/f7/units/F7a_2026-11-16.pkl', 'u'); w(f'{b}/f4/f7/units/S1a_2026-11-16.pkl', 'u'); w(f'{ex}/motor/F7a/x_inf/frec_2026-11-24.json', '{}'); w(f'{ex}/f7/units/F7a_2026-11-24.pkl', 'u')
        r = subprocess.run(['python3', '-I', '-B', f'{AQ}/arma_vista_mixta_4dic.py', f'{self._td}/vista', '--dias', '2026-11-16@sellado,2026-11-24@extra'], env=dict(os.environ, VISTA_BASE=b, F4X_RUN=ex), capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr); v = f'{self._td}/vista'
        self.assertTrue(os.path.islink(f'{v}/units/F7a_2026-11-24.pkl') and os.path.islink(f'{v}/motor/F7a/x_inf/frec_2026-11-24.json') and os.path.islink(f'{v}/motor/F7a/x_inf/config.json'))
        self.assertTrue(os.path.exists(f'{v}/estado/cola_S1.txt') and os.path.exists(f'{v}/vista_manifest.json')); self.assertEqual(json.load(open(f'{v}/vista_manifest.json'))['falta'], [])

    def test_14_humo_de_cada_py_real_tocado(self):
        ZA = f'{AQ}/../zonas_estables_4dic'
        for cmd in (['arma_vista_mixta_4dic.py', '--help'], ['cadena_manifest_5dic.py'], ['labels_franja_dia_4dic.py', '2026-11-16', f'{self._td}/lab']):
            r = subprocess.run(['python3', '-I', '-B', f'{AQ}/{cmd[0]}', *cmd[1:]], capture_output=True, text=True); self.assertNotIn('Error', r.stderr, f'{cmd}: {r.stderr[-300:]}')
        r = subprocess.run(['python3', '-I', '-B', f'{ZA}/am_zonas_estables_4dic.py', '--help'], capture_output=True, text=True); self.assertEqual(r.returncode, 0, r.stderr[-300:])
        r = subprocess.run(['bash', f'{AQ}/run_f7_dia_v4.sh', 'C', '2026-11-26', '0'], capture_output=True, text=True); self.assertEqual(r.returncode, 4, r.stdout + r.stderr)   # dia fuera del DEV: ejecuta la cabecera real
        for f in ('r5_l2_v3.py', 'compara_regresion_25n.py', 'compara_regresion_f7_v2.py', 'arma_vista_mixta_4dic.py', 'cadena_manifest_5dic.py', 'labels_franja_dia_4dic.py', '../zonas_estables_4dic/am_zonas_estables_4dic.py'):
            self.assertEqual(nombres_indefinidos(f'{AQ}/{f}'), [], f)
        for f in ('cadena_dias_extra_5dic.sh', 'enlaza_alt.sh', 'run_f7_dia_v4.sh'): self.assertEqual(subprocess.run(['bash', '-n', f'{AQ}/{f}']).returncode, 0, f)


if __name__ == '__main__':
    unittest.main()
