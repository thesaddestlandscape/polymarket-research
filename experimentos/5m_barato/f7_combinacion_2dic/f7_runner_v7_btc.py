#!/usr/bin/env python3
"""[VARIANTE BTC F7 generada por f7_btc_gen.py] f7_runner_v7.py (engineer 3-Dic, BRIEF G-1: ejecuta f7_frec_k6r_v7.py = v6 con modulos del ejecutor SOLO de dev-bk-f4 + f7_modulos_DIA.json; sin otro cambio) / f7_runner_v6.py (engineer 2-Dic noche, ENMIENDA B/C: ejecuta f7_frec_k6r_v7.py = v5 + F7_BANDA_EJEC=1; registra banda_ejec en f4_cfg) / f7_runner_v5.py (engineer 2-Dic noche: ejecuta f7_frec_k6r_v7.py = v4 + variante POR MONEDA con F7_CFG_POR_MONEDA=<json esquema bk_f7_config>; sin la variable es el camino v4 sin tocar). f7_runner_v3.py (E-4: ejecuta f7_frec_k6r_v3.py, F7_COINS) / f7_runner_v2.py (E-2, engineer 2-Dic: COPIA de f7_runner.py que ejecuta f7_frec_k6r_v2.py; F7_DEEP_V2=250,1000 activa el post-paso P1v-DEEP condicionado). f7_runner.py DIA [inf] -- F7 (2-Dic, alpha-miner). IGUAL que bk_f4_pcp_k6r_v4.py (dev-bk-f4, engineer) salvo:
 (1) ejecuta f7_frec_k6r.py (copia de bk_frec_k6r_v2.py con F7_KSEM in {K6R,K6R30,K6} y F7_CALMA in {on,off} por entorno);
 (2) CONGELA el set de anclas de latencia vigente en f4/f7/anclas_congeladas_b5d666a0 (6 runs, sha b5d666a0 = latencias_vigentes 144804a5): un ancla nueva a mitad de F7 no cambia el set (CONTRATO_DATOS_2dic 4a).
Solo simulacion: 0 ordenes, 0 red. Dias >= 29-N: rechazados (guarda de f7_frec_k6r = la de bk_frec_k6r_v2)."""
import os, sys, runpy, glob, hashlib, json
BKE = '/root/polymarket-research-dev-bk-f4/experimentos/5m_barato/b_k_ejecutor'
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path[:0] = [BKE, AQUI]
D_RF5 = '/root/polymarket-research/misiones/5m_barato/alpha_miner_B_F5_15nov/f5_v4_17nov/b_real_sim/ver_todos_17nov/re_f5_23nov'
R1 = '/root/polymarket-research/misiones/5m_barato/alpha_miner_B_F5_15nov/f5_v4_17nov/b_real_sim/ver_todos_17nov/r1v2_eval'
sys.path.insert(0, D_RF5); sys.path.insert(1, R1)
ANCLAS = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/anclas_congeladas_b5d666a0/ancla_p1b_real_*.json'
_h = hashlib.sha256()
for f in sorted(glob.glob(ANCLAS)):
    _h.update(open(f, 'rb').read())
if not _h.hexdigest().startswith('b5d666a0'):
    raise SystemExit('F7: set de anclas congelado alterado (no b5d666a0): fail-closed')
F7B_ = __import__('f7_btc_motor'); _INFO_BTC = F7B_.guardas_runner(sys.argv[1])
if sys.argv[1] >= '2026-11-29':
    raise SystemExit('F7: dias >= 29-N CIEGOS (prereg): rechazado')
import rf5_core as K5
import bk_f4_pcp_motor as PM
import bk_f4_pcp_pl2 as PL2
import bk_f4_pcp_up_vigente as PV
import bk_frecuencia_motor as FM
PV.ANCLA_GLOB = ANCLAS
PV.carga_up_vigente.__defaults__ = (ANCLAS,)
_d = PV.MuestrasVigente.__init__.__defaults__
PV.MuestrasVigente.__init__.__defaults__ = (_d[0], _d[1], ANCLAS)
if os.environ.get('F7_DUP') == '1':                                       # palanca «DELETE duplicado por 2 conexiones»: llegada = min de 2 muestras de `up` vigente (independencia = COTA OPTIMISTA, declarada)
    _up0 = PV.HookPCPV._up
    def _up_dup(self, m, o):
        a = _up0(self, m, o); arr = (self.cfg.up_por_moneda or {}).get(m.coin) if getattr(self.cfg, 'up_por_moneda', None) is not None else None
        if arr is None:
            return a
        h = hashlib.sha256(f'{self.cfg.seed}|DUP|{m.mid}|{int(o["n_ord"])}'.encode()).digest()
        return min(a, float(arr[int.from_bytes(h[:8], 'big') % len(arr)]))
    PV.HookPCPV._up = _up_dup
import f7_porm as F7PM
_PMC = F7PM.desde_env()                                                 # v5: config por moneda (None => camino v4: PCP global de PL2/PV)
cfg = PL2.instala(K5) if _PMC is None else PV.CfgV()           # por moneda: el PCP se instala POR VARIANTE dentro de f7_frec_k6r_v5 (K5 queda limpio); cfg global solo informa (F4_MODE/F4_UP)
import f7_btc_motor as F7B
_BTC_LAT = F7B.instala_latencia_btc(cfg, PV, FM, ANCLAS)                       # mezcla BTC por run: up (PCP) y ack de re-arme
os.environ.setdefault('F4_RESUMEN', '1')
print('F7 cfg', cfg.resumen(), 'POR_MONEDA', (None if _PMC is None else _PMC.resumen()), 'KSEM', os.environ.get('F7_KSEM', 'K6R'), 'CALMA', os.environ.get('F7_CALMA', 'on'), 'sha_modulo', PM.sha_modulo()[:16], flush=True)
runpy.run_path(os.path.join(AQUI, 'f7_frec_k6r_v7_btc.py'), run_name='__main__')
dia = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else 'inf'
out = os.environ.get('FREC_OUT_ROOT', '')
for d in glob.glob(os.path.join(out, '*_' + mode)):
    json.dump(dict(cfg=cfg.resumen(), sha_modulo=PM.sha_modulo(), sha_up_vigente=PV.sha_modulo(), sha_pl2=PL2.sha_modulo(), g250_var=dict(PM.G250_VAR), pl2_shift_s=float(os.environ.get('F4_PL2_SHIFT_S', 0)), dia=dia,
                   f7=dict(ksem=os.environ.get('F7_KSEM', 'K6R'), calma=os.environ.get('F7_CALMA', 'on'), dup=os.environ.get('F7_DUP', '0'), deep=os.environ.get('F7_DEEP', ''), deep_v2=os.environ.get('F7_DEEP_V2', ''), deepc_corte=os.environ.get('F7_DEEPC_CORTE', ''), coins=os.environ.get('F7_COINS', ''), max_vivas=os.environ.get('F7_MAX_VIVAS', ''), slug_cap=os.environ.get('F7_SLUG_CAP', ''), banda_ejec=os.environ.get('F7_BANDA_EJEC', ''), kdeep=os.environ.get('K6R_KDEEP', ''), g_thr=os.environ.get('F4V_G_THR', ''), g_w=os.environ.get('F4V_G_W', ''), anclas=ANCLAS, sha_anclas_congeladas=_h.hexdigest(), por_moneda=(None if _PMC is None else _PMC.resumen()), porm_sha=F7PM.sha_modulo(), runner_sha=hashlib.sha256(open(__file__, 'rb').read()).hexdigest(),
                           frec_sha=hashlib.sha256(open(os.path.join(AQUI, 'f7_frec_k6r_v7_btc.py'), 'rb').read()).hexdigest())), open(os.path.join(d, f'f4_cfg_{dia}.json'), 'w'), indent=1)

for d in glob.glob(os.path.join(out, '*_' + mode)):                                   # F7-BTC: registro de la mezcla de latencia, firma, set, escalas y V6 (f4_btc_DIA.json) junto a f4_cfg
    json.dump(dict(dia=dia, ruta='F7_BTC', mezcla=_BTC_LAT, firma_sha256=_INFO_BTC['firma_sha256'], set_btc_sha256=_INFO_BTC['set_btc_sha256'], tabla_simL_btc=_INFO_BTC['tabla'], escalas=F7B.escalas(), v6=os.environ.get('F7_BTC_V6', 'off'), kdeep=os.environ.get('K6R_KDEEP', 'btc=2'),
                   f=os.environ.get('K6R_F', 'ninguno'), btc_run=os.environ.get('F7_BTC_RUN', ''), runner_btc_sha=hashlib.sha256(open(__file__, 'rb').read()).hexdigest(), motor_btc_sha=hashlib.sha256(open(os.path.join(AQUI, 'f7_btc_motor.py'), 'rb').read()).hexdigest(),
                   etiqueta='EXPLORATORIO, mezcla por run (4 runs: central inestable), EVAL BTC no independiente, hi INSUFFICIENT'), open(os.path.join(d, f'f4_btc_{dia}.json'), 'w'), indent=1)
