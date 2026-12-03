#!/usr/bin/env python3
"""[VARIANTE BTC F7 generada por f7_btc_gen.py] f7_frec_k6r_v7.py (engineer 3-Dic, BRIEF G-1) = f7_frec_k6r_v6.py bit a bit salvo: (1) sys.path SOLO con dev-bk-f4 para los modulos del ejecutor (v6 anteponia dev-bk: cargaba bk_k6r/k6r_sim/siml/siml_run de dev-bk); (2) assert fail-closed (f7_modulos_g1.verifica) tras los imports; (2b) P.BK/P.BKE -> dev-bk-f4 (piloto_m1_m4.etapa1 anteponia dev-bk); (3) f7_modulos_DIA.json (escrito ANTES de frec_DIA.json) con module_file+sha256. f7_frec_k6r_v6.py (engineer 2-Dic noche, ENMIENDA B/C) = v5 + F7_BANDA_EJEC=1: la banda de L (G0) se aplica COMO EL EJECUTOR REAL (veto en el hook no_armar: bk_k6r.veto_banda antes que nada; en un repegado fuera de banda la orden previa SIGUE VIVA y en el alta no se arma) en vez de anular el objetivo H35 (que CANCELABA la orden viva: cancela_banda). Sin la variable = v5 bit a bit. v5: f7_frec_k6r_v5.py (engineer 2-Dic noche) = v4 + VARIANTE POR MONEDA en el simulador (F7_CFG_POR_MONEDA=<json esquema bk_f7_config>; ver f7_porm.py): enruta POR MONEDA los 5 puntos globales (ConfigK6R/POLITICAS_K6, HookFrec W, PCP G250/HOLD, banda, K_DEEP) y mantiene hilo unico, cupo y tope por slug COMPARTIDOS. SIN la variable el camino es el de v4 sin tocar (identidad). f7_frec_k6r_v4.py (F7_MAX_VIVAS: paridad de cupo con el ejecutor real) = f7_frec_k6r_v3.py (E-4: F7_COINS) = f7_frec_k6r_v2.py + filtro de monedas. f7_frec_k6r_v2.py (E-2, engineer 2-Dic: COPIA de f7_frec_k6r.py + post-paso P1v-DEEP condicionado F7_DEEP_V2 (f7_deepc.py); sin F7_DEEP_V2 las salidas son bit a bit las de f7_frec_k6r.py) / f7_frec_k6r.py (F7 2-Dic: copia de bk_frec_k6r_v2.py con F7_KSEM/F7_CALMA por entorno) -- original: bk_frec_k6r_v2.py DIA [inf|sup] -- (30-Nov, F3 FRECUENCIA, engineer) COPIA ADITIVA de ms2ref/motor_v2/k6r_v2.py (K6R + Calma on, F ninguno, banda vigente, motor v2 engine_v5_ms2, set de latencias BASE por moneda, SIM-L) con los flags de
bk_frecuencia_motor (REARM_MODE, FREC_TVIS, FREC_W, HYST_UP/HYST_DOWN, FREC_BANDA). NO edita k6r_v2.py ni nada firmado. Con flags por defecto el fuente simulado es el de v3 bit a bit (prueba F0).
Salida: f3/motor/<tag>_<MODE>/ (mismos nombres de fichero que k6r_v2: ordenes_<POL>_base_DIA.pkl, status_motor_DIA.pkl, hook_eventos_DIA.pkl, etapa1_sello_DIA.txt) + frec_DIA.json (flags, sha, orden-min, motivos, casados no visibles en R, eventos de latencia) + frec_eventos_DIA.pkl.
Guarda: dias >= 29-N => SystemExit (precinto v3). PESADO: por cron_pesado.sh con ulimit -v."""
import sys, os, json, time, pickle
_T_IMPORT = time.time()
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import f7_porm as F7PM
PMC = F7PM.desde_env()                                                # v5: None => camino v4 (identidad); si no, variante POR MONEDA (config del ejecutor)
BEJ = os.environ.get('F7_BANDA_EJEC') == '1'                                   # v6: banda del ejecutor (veto en hook) en vez de objetivo H35=None
dia = sys.argv[1]; ksem, calma = os.environ.get('F7_KSEM', 'K6R'), os.environ.get('F7_CALMA', 'on'); MODE = sys.argv[2] if len(sys.argv) > 2 else 'inf'   # F7 (2-Dic, alpha-miner): K semantica y Calma por entorno; resto IDENTICO a bk_frec_k6r_v2.py
PRECINTO_DIR = '/root/polymarket-research-datalogs/precinto_29nov/'
if dia >= '2026-11-29':                                           # E4: sims diarias dentro del precinto SOLO con FREEZE_v4 existente, sin desenlace (gana=NaN) y escribiendo dentro del precinto; nunca antes de la mirada unica de v3
    _ok = os.environ.get('FREC_PRECINTO') == '1' and os.environ.get('K6R_SIN_DESENLACE') == '1' and os.path.isfile(os.environ.get('FREC_FREEZE_V4_FILE', '/nonexistente')) and os.environ.get('FREC_OUT_ROOT', '').startswith(PRECINTO_DIR)
    if not _ok: raise SystemExit('PRECINTO v3: dias >= 29-N prohibidos salvo FREC_PRECINTO=1 + K6R_SIN_DESENLACE=1 + FREC_FREEZE_V4_FILE existente + FREC_OUT_ROOT dentro del precinto (E4)')
# ===== PREAMBULO BTC F7 (generado por f7_btc_gen.py; NO editar) =====
os.environ['SA2_OUT'] = '/root/polymarket-research-datalogs/sa_ms2_btc/'                                    # relojes.Day2 (motor) lee ms2 de BTC: ANTES de importar relojes
os.environ.setdefault('K6R_KDEEP', 'btc=2')                          # k DEEP_PEG BTC = 2 SUPUESTO declarado (K6R_KDEEP=btc=N lo cambia por celda)
import f7_btc_motor as F7B
_INFO = F7B.guardas_runner(dia)                                       # firma BTC sha d7ea23d5 + set 2e0ade9b + dia DEV/EVAL + sin POR_MONEDA/F3: fail-closed (SystemExit)
# =====
assert ksem in ('K6', 'K6R', 'K6R30') and calma in ('on', 'off') and MODE in ('inf', 'sup')
FF = os.environ.get('K6R_F', 'F3' if ksem == 'K6' else 'ninguno'); BD = os.environ.get('K6R_BANDA', 'vigente'); ARM = os.environ.get('K6R_ARM', '')   # K6 = F3 dentro de la sim (identidad con la cadena K6 v2); K6R/K6R30 = F ninguno (F a posteriori); ARM=l1_47 => L1 de alta = 47 ms
assert FF in ('F3', 'F1', 'ninguno') and BD in ('vigente', 'L030', 'G0') and ARM in ('', 'l1_47')
if ARM == 'l1_47': os.environ['LV_L1_OVERRIDE'] = '47'
KD = {kv.split('=')[0].strip().lower(): int(kv.split('=')[1]) for kv in os.environ.get('K6R_KDEEP', '').split(',') if kv.strip()}; assert all(v in (1, 2, 3) for v in KD.values())   # K DEEP_PEG por moneda (catalogo: 1,2,3; firmado: eth 2, sol 1, xrp 1)
SUF = '_'.join(x for x in (ARM, FF if 'K6R_F' in os.environ else '', BD if BD != 'vigente' else '', ('kd' + ''.join(f'{c}{v}' for c, v in sorted(KD.items()))) if KD else '') if x)
EXP = '/root/polymarket-research/experimentos/5m_barato/exp5bis_27nov'; BASE = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/'; H = BASE + 'ms2ref/btc_pipe/'
BK = '/root/polymarket-research-dev-bk-f4'; BKE = BK + '/experimentos/5m_barato/b_k_ejecutor'; F3 = BASE.replace('sesgo_motor_29nov/', '') + 'frecuencia_30nov/f3/'
sys.path[:0] = [EXP, os.path.dirname(EXP) + '/capacidad_b_27nov', '/root/polymarket-research-dev/misiones/5m_barato/sonda1/p2/escalera_B', BK, BKE]
import bk_frecuencia_motor as FM
FLAGS = FM.flags_desde_env(); TAG = FLAGS.tag + (('_' + SUF) if SUF else '')
OUT = os.environ.get('FREC_OUT_ROOT', F3 + 'motor/') + f'{TAG}_{MODE}/'; os.makedirs(OUT, exist_ok=True)
import numpy as np, pandas as pd
import bk_k6r as BKR, k6r_sim as KS, lv_a_siml as LVA
import cierre_motor_29nov as CM, piloto_m1_m4 as P, engine_v5_ms2 as V5, siml as SL, siml_run as SR
# ===== parches en carga BTC F7 (tras importar los modulos, antes de usarlos) =====
_c0, _p0, _s0 = LVA.carga, LVA.parchea_siml, LVA.sello
LVA.BASE_PATH, LVA.BASE_SHA = _INFO['set_btc'], _INFO['set_btc_sha256']
LVA.carga = lambda path=_INFO['set_btc'], sha=_INFO['set_btc_sha256']: _c0(path, sha)          # set de latencias FIRMADO de BTC (no el de ETH/SOL/XRP)
LVA.parchea_siml = lambda SL_, SR_, coins=('BTC',), por_moneda=True: _p0(SL_, SR_, coins, por_moneda)
LVA.sello = lambda coins=('BTC',), por_moneda=True: _s0(coins, por_moneda)
assert LVA.tabla_por_moneda(coins=('BTC',))['BTC'] == _INFO['tabla'], 'tabla SIM-L BTC != la de FIRMA_LAT_BTC'
BKR.ConfigK6R = F7B.config_btc(BKR)                                                              # ejes Calma on/off y V6 off/on; F3 => ValueError
V5.L2Day.__init__.__defaults__ = (H,)                                                            # L2 de BTC (btc_pipe/l2)
import inspect as _insp
sys.path.insert(0, str(SL.D_RF5)); import rf5_run as _RR
_fb = _insp.getsource(_RR.FB.carga_binance); assert _fb.count('($3==\\"ETHUSDT\\"||$3==\\"SOLUSDT\\"||$3==\\"XRPUSDT\\")') == 1, 'awk de carga_binance cambio'
exec(_fb.replace('($3==\\"ETHUSDT\\"||$3==\\"SOLUSDT\\"||$3==\\"XRPUSDT\\")', '$3==\\"BTCUSDT\\"'), _RR.FB.__dict__)                                       # serie Binance BTCUSDT para V5/V6/Calma/G250/F1
import variantes_b as _VB, calma_gate as _CG
_ESC = F7B.escalas(); _ESCAP = F7B.aplica_escalas(_ESC, _VB, _CG)                                # sensibilidad de umbrales (x0,5/x1/x2); sin variable = ETH primario
# =====
P.BK, P.BKE = BK, BKE                                                          # G-1: piloto_m1_m4.etapa1 hace sys.path.insert(0, BK) con dev-bk (global del modulo, compartido y NO editable): se redirige a dev-bk-f4 en memoria (v6 cargaba experimento_maker_h47, experimento_pares_cola_15m, sdk_bk, vendor_sdk122, etc. de dev-bk)
import f7_modulos_g1 as G1
G1.verifica()                                                                  # G-1: fail-closed si algun bk_*/k6r_sim/siml/siml_run no sale de dev-bk-f4
_MV = os.environ.get('F7_MAX_VIVAS')                                 # v4 (PARIDAD cupo): el simulador toma MAX_VIVAS=5 de experimento_maker_h47.py (dev); el micro-real firmado usa max_vivas=8 (b_k_microreal_config_30nov_v2.json). Sin la variable: bit a bit v3.
if _MV:
    sys.path.insert(0, os.path.dirname(SL.importa_rf5()[2].SRC)); import ejecutor_puro as EP
    _o_carga = EP.carga
    def _carga_mv():
        _ns, _sha = _o_carga(); _ns = dict(_ns); _ns['MAX_VIVAS'] = int(_MV); return _ns, _sha
    EP.carga = _carga_mv
if PMC is None:
    cfg = BKR.ConfigK6R(ksem, calma == 'on', FF, BD); nombre = cfg.nombre_politica
    FR = FM.HookFrec(FLAGS, d_env_ms=LVA.ms_reloj(LVA.carga()['D_det_a_DELETE']['p50']), dia=dia)
else:                                                                  # v5: por moneda. K_SEM/Calma/F por variante (ConfigK6R sin banda: la banda va por moneda en OBJ); PCP por variante ANTES de crear FR (instala FM.Muestras vigente)
    if os.environ.get('F4_MODE') != 'pcp' or not os.environ.get('F4_UP', '').startswith('vigente_'): raise SystemExit('F7 por-moneda: exige F4_MODE=pcp y F4_UP=vigente_inf|sup (fail-closed)')
    KD = dict(PMC.kd); CFGS = {cl: BKR.ConfigK6R(cl[0], cl[1] == 'on', cl[2], 'vigente') for cl in PMC.grupos}; cfg = next(iter(CFGS.values())); nombre = PMC.nombre
    sys.path.insert(0, str(SL.D_RF5)); import rf5_core as K5; import bk_f4_pcp_up_vigente as PV
    _CT = F7PM.instala_pcp_por_variante(K5, PV, dict(os.environ), list(PMC.grupos))
    FR = F7PM.frec_por_moneda(FM, FLAGS, PMC, LVA.ms_reloj(LVA.carga()['D_det_a_DELETE']['p50']), dia)
_SC = os.environ.get('F7_SLUG_CAP') == '1'                           # v4 (PARIDAD, tope por slug): real experimento_maker_h47.py:1243 -> en la PRIMERA puja de un mercado, `len(pujas_en_libro() - {slug}) >= max_vivas` => no pujar. El sim solo tenia el cupo por ordenes. Aprox.: mercados DISTINTOS con orden viva/asentando (rel > t); no cuenta pujas activas aun sin orden posteada.
def _carga_frec_sc(flags, hook, banda_fn=None):
    import bisect, hashlib as _hl, types as _ty
    if getattr(SL, '_MOD_K6R', None): return SL._MOD_K6R[0]
    K5_, RP_, RV_ = SL.importa_rf5(); txt = open(RV_.SRC, encoding='utf-8').read()
    if _hl.sha256(txt.encode()).hexdigest() != RV_.SHA_SRC: raise ValueError('b_policy_sim.py cambio (sha): fail-closed')
    p = RV_.parchea(txt); q = RP_.parchea_rapido(p); s_ = SL.parchea_siml(q); s2 = KS.parchea_k6r(s_)
    if not (RP_.verifica_rapido(p, q) and SL.verifica_siml(q, s_) and KS.verifica_k6r(s_, s2)): raise AssertionError('parches no reversibles')
    s3 = FM.parchea_frec(s2) if flags.necesita_parche() else s2
    if s3 is not s2 and not FM.verifica_frec(s2, s3): raise AssertionError('parche FREC no reversible')
    old = "if ocupados(t) >= MAXV or m.n_ord >= MAXP: return"
    if _SC and s3.count(old) != 1: raise AssertionError(f'F7_SLUG_CAP: la linea del cupo aparece {s3.count(old)} veces (se exige 1): fail-closed')
    s4 = s3 if not _SC else s3.replace(old, "if ocupados(t) >= MAXV or m.n_ord >= MAXP or (m.n_ord == 0 and len({x['mid'] for x in ACT if x['rel'] > t and x['mid'] != m.mid}) >= MAXV): return")
    if PMC is not None: s4 = F7PM.parchea_obj(s4)                      # v5: el objetivo H35 usa la banda de la moneda (OBJ)
    ns = {'__name__': 'b_policy_sim_frec', '__file__': RV_.SRC, '_bs': bisect, '_ar': SL._ar_mod, 'QD': SL.qd, 'FR': hook}
    exec(compile(s4, RV_.SRC + '#frec_sc', 'exec'), ns)
    if PMC is not None: ns['OBJ'] = F7PM.obj_fn(ns, ({c: 'vigente' for c in PMC.bandas} if BEJ else PMC.bandas), BKR.BANDAS)
    mod = _ty.SimpleNamespace(run_day=ns['run_day'], ns=ns, sha_origen=RV_.SHA_SRC, sha_rapido=_hl.sha256(q.encode()).hexdigest(), sha_siml=_hl.sha256(s_.encode()).hexdigest(), sha_k6r=_hl.sha256(s2.encode()).hexdigest(),
                           sha_frec=_hl.sha256(s4.encode()).hexdigest(), parcheado=True)
    SL._MOD_K6R = [mod]; return mod
KS.carga_k6r = (lambda: _carga_frec_sc(FLAGS, FR)) if (_SC or PMC is not None) else (lambda: FM.carga_frec(FLAGS, FR))           # el simulador del proceso es el K6R + parche FREC (solo si el flag lo exige)
cls = OUT + f'clases_causales_v34_{dia}.pkl'
if not os.path.exists(cls): (os.path.exists(H + f'clases_btc_v34_{dia}.pkl') or sys.exit(f'F7-BTC: falta {H}clases_btc_v34_{dia}.pkl (genera_clases_btc.py): fail-closed')); os.symlink(H + f'clases_btc_v34_{dia}.pkl', cls)
CD = json.load(open(H + 'calldata.json'))          # BTC: calldata PROPIO obligatorio (r7); ausente => error, nunca {} silencioso
EV = CM.prepara_motor()
# ===== universo BTC del motor =====
_i0 = EV.E4.DayEngV4.__init__
def _i1(self, d, tape_mode, chain=None, bad_hours=None, universe=('BTC',), **kw): _i0(self, d, tape_mode, chain, bad_hours, universe, **kw)
EV.E4.DayEngV4.__init__ = _i1
MCINTA = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7btc/' + ('motor_cinta_sinmasc/' if os.environ.get('F7_BTC_MASCARA') == 'off' else 'motor_cinta/')   # CINTA DE BTC: CM.prepara_motor() apunta EV.PB a la cinta de ETH/SOL/XRP (sin prints BTC => 0 rellenos en silencio): fail-closed
EV.PB = MCINTA; SR.PB_CINTA = MCINTA
_tp = os.path.realpath(MCINTA + f'tape_{dia}.pkl'); assert os.path.basename(_tp) == f'tape_btc_{dia}.pkl' and os.path.isfile(_tp), f'F7-BTC: la cinta del motor no es la de BTC ({_tp}): fail-closed'
# =====
if os.environ.get('K6R_SIN_DESENLACE') == '1':                                  # PRECINTO (>=29-N): ninguna orden ni pnl lleva desenlace (gana = NaN); el desenlace solo lo une el evaluador de confirmacion en la mirada UNICA
    EV.G.capt_outcome = lambda E, k: float('nan')
else:                                                                           # DEV: gmap (sa_r1) NO trae mercados BTC -> desenlace OFICIAL de maker_ms_desenlaces_cache.json (clave mid; coincide con gmap en 25-N y 16-N: 0 discrepancias); sin dato = NaN (missing != 0)
    _GMO = json.load(open('/root/polymarket-research-datalogs/maker_ms_desenlaces_cache.json'))
    EV.G.capt_outcome = lambda E, k: (float('nan') if _GMO.get(str(E.D.mid[k])) is None else float(_GMO[str(E.D.mid[k])] == E.D.lado[k]))
EV.G.Tape = V5.TapeTx; orig = EV.build; _E = {}
_PH = {}
def build_v2(d):
    _tb = time.time(); E, info = orig(d); _PH['build_s'] = round(time.time() - _tb, 1); E.__class__ = V5.DayEngV5; E.attach(V5.L2Day(d), CD, MODE); _E['E'] = E
    _cs = os.environ.get('F7_COINS')                                   # E-4 (v3): solo estas monedas (p. ej. eth). Identidad ETH bit a bit vs corrida completa NO asegurada (el motor tiene hilo unico `busy` y cupo MAX_VIVAS globales entre mercados): se comprueba en tanda2/e4
    if _cs:
        _cc = {x.strip().lower() for x in _cs.split(',') if x.strip()}; E.ks = [k for k in E.ks if str(E.D.act[k]).lower() in _cc]
    return E, dict(info, motor='engine_v5_ms2', mode42=MODE, calldata_tx=len(CD))
EV.build = build_v2
K5 = P.K5 if hasattr(P, 'K5') else None
sys.path.insert(0, str(SL.D_RF5)); import rf5_core as K5
K5.POLITICAS_K6[nombre] = cfg.fila_tabla()
if PMC is not None:
    for _c in CFGS.values(): K5.POLITICAS_K6[_c.nombre_politica] = _c.fila_tabla()                                  # P.etapa1 lee K5.POLITICAS_K6[POL]
if BEJ:                                                                 # v6: veto de banda EXACTO del ejecutor (bk_k6r.ExpBKK6R.k_no_armar: `if veto_banda(banda_de_la_moneda, objetivo): return True` ANTES de FSM/Calma/V5; no toca eventos ni estado)
    import f7_banda_ejec as F7BE
    F7BE.instala(KS.HookK6R, BKR.veto_banda, (lambda coin: PMC.bandas.get(str(coin).lower(), 'vigente')) if PMC is not None else (lambda coin: BD))
_hooks = []; _orig_ch = K5.construye_hook
def ch(*a, **k):
    if PMC is not None:
        r, subs = F7PM.construye_router(K5, KS, BKR, PMC, {cl: (_CT[cl], CFGS[cl], CFGS[cl].nombre_politica) for cl in PMC.grupos}, a, k); _hooks.extend(subs); return r
    h = KS.HookK6R(_orig_ch(*a, **k), cfg); _hooks.append(h); return h
K5.construye_hook = ch
SL.carga = KS.carga_k6r                                                      # run_day usa carga() -> fuente con el parche K6R
LVMETA = LVA.parchea_siml(SL, SR); (KS.aplica_banda(KS.carga_k6r().ns, FLAGS.banda if FLAGS.banda else (None if BEJ else BKR.BANDAS[BD])) if PMC is None else None); KS.carga_k6r().ns['KMON'].update(KD) if KD else None; json.dump(LVMETA, open(OUT + f'etapa1_latencias_{dia}.json', 'w'), indent=1, default=str)
P.OUT = OUT; P.BRAZOS = {'base': dict()}; P.TAMANOS = (); P.POL = nombre; t0 = time.time()
_te = time.time(); P.etapa1(dia); _PH['etapa1_s'] = round(time.time() - _te, 1)
E = _E['E']
R = pd.read_pickle(OUT + f'ordenes_{nombre}_base_{dia}.pkl'); st = []; NEED = set()
TOLP = 0.0049
def extras(r, res, dg):
    """Por relleno (q>1e-3): tf, tx del print que rellena, precio del print, CAIDA (print < L, :42, o bid EX > L en [tf-2 s, tf)), m5 (mid L2 EX del ultimo estado <= tf+5 s; := gana si la ventana acaba antes). NaN/None si no hay dato (nunca 0)."""
    tf = res[1]; tx = None; px = np.nan
    if tf is not None:
        tt_, pp_, ss_, xx_ = E.tape.get_tx(int(r.k), float(r.L), int(r.t_arr), int(r.t_end))
        for t_, q_, x_ in zip(tt_, pp_, xx_):
            if int(t_) == int(tf): tx, px = str(x_), float(q_); break
    cae = bool((np.isfinite(px) and px < float(r.L) - TOLP) or int(dg.get('fill_42_calldata', 0)) > 0 or int(dg.get('incierto_42', 0)) > 0)
    for dt in (2000, 1500, 1000, 500, 1):
        b2 = E.D.book(int(r.k), int(tf) - dt) if tf is not None else None
        if b2 is not None and b2[0] is not None and b2[0] == b2[0] and float(b2[0]) > float(r.L) + 1e-9: cae = True
    m5 = np.nan
    if tf is not None:
        if int(r.fin) * 1000 <= int(tf) + 5000: m5 = float(r.gana) if r.gana == r.gana else np.nan
        else:
            b5 = E.D.book(int(r.k), int(tf) + 5000)
            if b5 is not None and b5[0] is not None and b5[1] is not None and float(b5[0]) < float(b5[1]): m5 = 0.5 * (float(b5[0]) + float(b5[1]))
    return (float(tf) if tf is not None else np.nan, tx, px, cae, m5)
for r in R.itertuples():                                           # estado/flags del motor por orden (misma llamada que k6_v2.py) + extras por relleno
    b = E.D.book(int(r.k), int(r.t_arr)); E.diag5 = {}; res = E.run_segment(int(r.k), float(r.L), int(r.t_arr), int(r.t_end), float(r.size), 'BASE'); dg = E.diag5; NEED |= dg.get('need42', set())
    ex = extras(r, res, dg) if float(res[0]) > 1e-3 else (np.nan, None, np.nan, False, np.nan)
    st.append((float(b[0]) if b is not None else np.nan, float(b[1]) if b is not None else np.nan, float(res[0]), res[2], int(dg.get('no_identificable', 0)), int(dg.get('incierto_42', 0)), int(dg.get('fill_42_calldata', 0))) + ex)
pd.DataFrame(st, columns=['bid_arr', 'ask_arr', 'q_motor', 'status_motor', 'no_identificable', 'incierto_42', 'fill_42_calldata', 'tf_motor', 'tx_fill', 'px_print', 'caida', 'm5']).to_pickle(OUT + f'status_motor_{dia}.pkl')
json.dump(sorted(NEED), open(OUT + f'need42_{dia}.json', 'w'))
# --- F7 P1v-DEEP (2-Dic, alpha-miner): contrafactual de 1.er orden CON el modelo de cola del motor (E.run_segment 'BASE', puro: no altera R ni status).
# Por cada orden cancelada por regla SIN relleno (PCP gano la carrera), una orden de 5 acc a L-1 tick vive [t_end, t_end+HOLD] (acotada por la siguiente orden del lado y por T_STOP). Salida aparte: deep_DIA.pkl.
def _f7_deep():                                                         # F7 P1v-DEEP (se llama AL FINAL, ver ultima linea)
    _H = [int(x) for x in os.environ['F7_DEEP'].split(',') if x.strip()]
    _TS = float(KS.carga_k6r().ns['T_STOP']) * 1000.0
    _Rs = R.sort_values(['mid', 'lado', 't_arr'], kind='stable'); _nx = _Rs.groupby(['mid', 'lado']).t_arr.shift(-1)
    _dp = []
    for r, tn in zip(_Rs.itertuples(), _nx.values):
        if r.motivo_fin != 'regla' or float(r.q) > 1e-3:
            continue
        L0 = float(r.L); Ld = round(L0 - 0.01, 2) if L0 > 0.04 + 1e-9 else round(L0 - 0.001, 3)
        if Ld <= 0:
            continue
        ta = int(r.t_end)
        for Hh in _H:
            t1 = ta + Hh
            if tn == tn:
                t1 = min(t1, int(tn))
            t1 = int(min(t1, float(r.fin) * 1000.0 - _TS))
            if t1 <= ta:
                _dp.append((r.mid, r.lado, int(r.k), str(r.coin), int(r.n_ord), L0, Ld, Hh, ta, t1, 0.0, np.nan, float(r.gana) if r.gana == r.gana else np.nan, int(r.fin), float(r.size), 'sin_ventana')); continue
            E.diag5 = {}; res = E.run_segment(int(r.k), float(Ld), ta, t1, float(r.size), 'BASE')
            _dp.append((r.mid, r.lado, int(r.k), str(r.coin), int(r.n_ord), L0, Ld, Hh, ta, t1, float(res[0]), (float(res[1]) if res[1] is not None else np.nan), float(r.gana) if r.gana == r.gana else np.nan, int(r.fin), float(r.size), str(res[2])))
    pd.DataFrame(_dp, columns=['mid', 'lado', 'k', 'coin', 'n_ord', 'L', 'Ld', 'hold', 't_arr', 't_end', 'q', 'tf', 'gana', 'fin', 'size', 'status']).to_pickle(OUT + f'deep_{dia}.pkl')
    print('F7 deep', dia, 'ordenes', len(_dp), 'rellenas', sum(1 for x in _dp if x[10] > 1e-3), flush=True)
sello_k6r = '|'.join([__import__('hashlib').sha256(open('/root/polymarket-research-dev/misiones/5m_barato/sonda1/p2/escalera_B/engine_v5_ms2.py', 'rb').read()).hexdigest()[:16], (__import__('hashlib').sha256(open(H + 'calldata.json', 'rb').read()).hexdigest()[:16] if os.path.exists(H + 'calldata.json') else 'sin_calldata'), 'LV' + LVA.sello(), 'K6R' + KS.carga_k6r().sha_k6r[:16], nombre, MODE, 'FREC' + FM.sha_modulo()[:16] + ':' + TAG + ':' + KS.carga_k6r().sha_frec[:16]])
open(OUT + f'etapa1_sello_{dia}.txt', 'w').write(sello_k6r)
G1.registra(OUT, dia)                                                   # G-1 (ronda 2): ANTES de hook_eventos/frec_DIA.json: si algun modulo viene de fuera de dev-bk-f4 => SystemExit y no hay frec json (el dia no cuenta como hecho). Escribe f7_modulos_DIA.json (module_file+sha256), aparte: no altera ninguna salida de v6
_hev = dict(cfg=cfg.resumen(), eventos=[e for h in _hooks for e in h.eventos], f5_0={kk: v for h in _hooks for kk, v in getattr(h._hk, 'f5_0', {}).items()}, t_stop_s=float(KS.carga_k6r().ns['T_STOP']), sello_latencias=LVA.sello(), sha_k6r=KS.carga_k6r().sha_k6r, mode42=MODE)
if os.environ.get('F7_DEEP_V2'):                                          # E-2 (i): quien/tau por (mid, n_ord) persistidos SOLO con F7_DEEP_V2 (sin el flag el pickle es el de siempre)
    _hev.update(quien={kk: v for h in _hooks for kk, v in getattr(h._hk, 'quien', {}).items()}, tau={kk: int(v) for h in _hooks for kk, v in getattr(h._hk, 'tau', {}).items()})
pickle.dump(_hev, open(OUT + f'hook_eventos_{dia}.pkl', 'wb'))
import hashlib as _h
_om = float(((R.t_end - R.t_arr).clip(lower=0)).sum()) / 60000.0
_dobles = int(sum(1 for _, g in R.groupby(['mid', 'lado']) if int((g.q > 1e-3).sum()) >= 2))
_nm = int(R.groupby(['mid', 'lado']).ngroups)
json.dump(dict(f7_pm=(PMC.resumen() if PMC is not None else None), dia=dia, tag=TAG, modo=MODE, flags=FLAGS.resumen(), sha_modulo=FM.sha_modulo(), sha_fuente=KS.carga_k6r().sha_frec, parcheado=bool(KS.carga_k6r().parcheado), ordenes=int(len(R)), rellenos=int((R.q > 1e-3).sum()), orden_min=_om,
               lados=_nm, lados_doble_relleno=_dobles, casados_no_visibles_en_R=len(FR.eventos), cancelaciones=int(FR.n_cancela), motivos=R.motivo_fin.value_counts().to_dict(), por_moneda={c: dict(ordenes=int(len(g)), orden_min=float(((g.t_end - g.t_arr).clip(lower=0)).sum()) / 60000.0, rellenos=int((g.q > 1e-3).sum()), motivos=g.motivo_fin.value_counts().to_dict()) for c, g in R.groupby('coin')},
               muestras_sha=(FR.mu.sha if FR.mu is not None else None), t_seg=round(time.time() - t0)), open(OUT + f'frec_{dia}.json', 'w'), indent=1, default=str)
pickle.dump(FR.eventos, open(OUT + f'frec_eventos_{dia}.pkl', 'wb'))
print('k6r_v2 OK', dia, ksem, calma, MODE, 'ordenes', len(R), 'rellenos', int((R.q > 1e-3).sum()), 'seg', round(time.time() - t0), flush=True)
print('F7_PROFILE fases(s)', dict(_PH, total_hasta_aqui=round(time.time() - t0, 1), arranque_antes_de_t0_s=round(t0 - _T_IMPORT, 1)), flush=True)   # E-2/cobertura: separa carga (build) de politica+cola para el modelo de coste
if os.environ.get('F7_DEEP'):                                            # F7: post-paso P1v-DEEP AL FINAL (salidas principales ya escritas e intactas => identidad); un fallo NO tumba el dia
    try:
        _f7_deep()
    except Exception:
        import traceback; open(OUT + f'deep_error_{dia}.txt', 'w').write(traceback.format_exc())
def _f7_deep_v2():                                                      # E-2: P1v-DEEP CONDICIONADO al precursor (quien) + E1b S1, con latencia de alta y cola LC (logica pura en f7_deepc.py)
    import f7_deepc as DC
    import variantes_b as VB
    Hs = [int(x) for x in os.environ['F7_DEEP_V2'].split(',') if x.strip()]
    corte = tuple(x for x in os.environ.get('F7_DEEPC_CORTE', 'V5,V6,G250').split(',') if x)
    quien, tau = {}, {}
    for h in _hooks:
        quien.update(getattr(h._hk, 'quien', {})); tau.update({kk: int(v) for kk, v in getattr(h._hk, 'tau', {}).items()})
    inner = _hooks[0]._hk
    comp = {n: getattr(inner, a, None) for n, a in (('V5', 'v5'), ('V6', 'v6'), ('CALMA', 'calma'), ('G250', 'g250'))}
    def adv(n, coin, lado):
        h = comp.get(n)
        return VB.adverso(h.J[coin], lado) if h is not None and coin in h.J else np.array([], np.int64)
    def no_armar(n, coin, lado, t):
        h = comp.get(n); a = adv(n, coin, lado)
        return bool(h is not None and len(a) and VB.no_armar(a, t, h.var))
    def rs(k, L, ta, te, size):
        E.diag5 = {}; res = E.run_segment(int(k), float(L), int(ta), int(te), float(size), 'BASE'); return res[0], res[1], res[2]
    pm = LVMETA['por_moneda']
    LA = {c.upper(): int(v['LA']) for c, v in pm.items()}; LC = {c.upper(): int(v['LC']) for c, v in pm.items()}
    D = DC.deepc_filas(R, quien, tau, adv, no_armar, LA, LC, rs, float(KS.carga_k6r().ns['T_STOP']) * 1000.0, Hs, corte)
    D.to_pickle(OUT + f'deep_v2_{dia}.pkl')
    print('F7 deep_v2', dia, 'modos', D.drop_duplicates(['mid', 'n_ord']).modo.value_counts().to_dict(), 'rellenas', int((D.q > 1e-3).sum()), flush=True)
if os.environ.get('F7_DEEP_V2'):
    try:
        _f7_deep_v2()
    except Exception:
        import traceback; open(OUT + f'deep_v2_error_{dia}.txt', 'w').write(traceback.format_exc())
