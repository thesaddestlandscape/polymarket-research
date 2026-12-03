#!/usr/bin/env python3
"""[G-1 v7, 3-Dic: ejecutor SOLO dev-bk-f4 + suelo_p5 sellado + G1.verifica; el resto IDENTICO a f7_btc_ordenes_seed.py (que no se toca)] f7_btc_ordenes_seed.py DIA [prepara|etapa1|etapa2|promueve|todo] (engineer 2-Dic noche; F7-BTC PASO 0-ORDENES, opcion A). 0 ordenes, 0 red de trading. PESADO (etapa1/etapa2): por scripts/cron_pesado.sh + ulimit (lo hace run_btc_ordenes_f7.sh).
Produce las ordenes 'K6 base' de BTC que necesita el PRE (r1/r5/r6/r7): reutiliza SIN modificar fn5bis_etapa1.main (-> piloto_m1_m4.etapa1 = politica REAL K6 con motor passT_v4/DayEngV4) y fn5bis_etapa2.dia (-> fn5bis_ordenes), REDIRIGIENDO en memoria (no se edita ningun fichero ajeno):
  relojes.SA2 (=SA2_OUT) -> sa_ms2_btc (el motor 'causal' de DayEngV3 lee ms2 con ambos relojes via relojes.Day2; NO usa sa_ms v1: el adaptador v1<-ms2_btc se mantiene solo para capt.Day, con identidad bit a bit probada); capt.DL -> f7btc/capt_root/;  eng_v5.PB / siml_run.PB_CINTA -> f7btc/motor_cinta/ (tape_DIA.pkl = enlace a la cinta BTC propia + bad_DIA.json);
  DayEngV3.__init__ universe -> ('BTC',);  tabla de clases -> monedas ('BTC',);  fase_b_run.carga_binance -> BTCUSDT;  rejilla_cruzado (cruce ETH/SOL/XRP) y replay del dry-run CXB60 -> vacios (no aplican a BTC).
Limite DECLARADO: la politica K6 (hooks RF5, umbrales Binance, clase causal) se aplica a BTC con los parametros de ETH/SOL/XRP (los de BTC no estan calibrados): estas ordenes SOLO fijan el conjunto de niveles L (LSET) y la lista de calldata del PRE, no son resultado de EV.
Fail-closed por moneda: tape/ordenes/clases/npz validados con f7_btc_paso0.exige_*; cualquier moneda ajena => rc 4. Salidas: f7btc/seed/ (todo), y al final f7btc/pre/ordenes/{ordenes_K6_base,fn5bis_ordenes}_DIA.pkl (contrato del PRE)."""
import functools
import json
import os
import pickle
import shutil
import sys

sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import f7_btc_paso0 as G0  # noqa: E402
import f7_btc_adapt_v1 as AD  # noqa: E402

os.environ['SA2_OUT'] = G0.SA_BTC     # relojes.Day2 (la capa de datos del motor v4 'causal', con q_t_ex/q_t_rx) lee ms2 de SA2_OUT: sa_ms2_btc (BTC-only). DEBE fijarse ANTES de importar relojes
ROOT = G0.ROOT
SEED = ROOT + 'seed/'
CAPT_ROOT = ROOT + 'capt_root/'
MCINTA = ROOT + 'motor_cinta/'
ORD = ROOT + 'pre/ordenes/'
EXP = '/root/polymarket-research/experimentos/5m_barato/exp5bis_27nov'
CAPB = '/root/polymarket-research/experimentos/5m_barato/capacidad_b_27nov'
BK = '/root/polymarket-research-dev-bk-f4'                                 # G-1 (3-Dic): ejecutor SOLO de dev-bk-f4 (v1 usaba dev-bk)
SUELO_P5 = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/g1_suelo_p5_sellado'   # copia sellada (cp+cmp, SHA256SUMS) de dev-bk/.../b_k_ejecutor/suelo_p5 (hist_coin_*.npz); f4 no la tiene
SUELO_P5_OLD = '/root/polymarket-research-dev-bk/experimentos/5m_barato/b_k_ejecutor/suelo_p5'
BKE = BK + '/experimentos/5m_barato/b_k_ejecutor'
M5 = '/mnt/HC_Volume_106538179/m5_registro/m5_registro_%s.csv.gz'


def prepara(dia):
    import numpy as np  # noqa: F401
    import pandas as pd
    for d in (SEED, CAPT_ROOT + 'sa_ms/', MCINTA, ORD):
        os.makedirs(d, exist_ok=True)
    tb = G0.toks_btc_5m(dia)
    T = pd.read_pickle(G0.CINTA_BTC + f'tape_btc_{dia}.pkl'); g = G0.exige_tape_btc(T, tb, G0.toks_ajenos_5m(dia)); del T
    AD.convierte(dia, out=CAPT_ROOT + 'sa_ms/')
    G0.instala_bad_motor(dia, MCINTA + f'bad_{dia}.json')      # ENMIENDA A: bad de la cinta U mascara de horas malas (fichero real)
    for src, dst in ((G0.CINTA_BTC + f'tape_btc_{dia}.pkl', MCINTA + f'tape_{dia}.pkl'),):
        if not os.path.exists(src):
            raise G0.CoinError(f'falta {src} (cinta BTC propia sin bad_DIA.json)')
        if os.path.lexists(dst):
            os.remove(dst)
        os.symlink(os.path.realpath(src), dst)
    cl = pickle.load(open(G0.BP + f'clases_btc_v34_{dia}.pkl', 'rb')); G0.exige_clases_btc(cl)
    return dict(dia=dia, tape=g, clases=len(cl))


def _carga_binance_btc(d):
    """igual que fase_b_run.carga_binance pero SOLO BTCUSDT (devuelve {'btc': (recv_ordenado, px)})."""
    import calendar
    import subprocess
    import time
    import numpy as np
    import pandas as pd
    import variantes_b as VB
    d0 = calendar.timegm(time.strptime(d, '%Y-%m-%d')) * 1000; prev = time.strftime('%Y-%m-%d', time.gmtime(d0 / 1000 - 86400)); acc = {}
    for dia in (prev, d):
        p = M5 % dia
        if not os.path.exists(p):
            continue
        cmd = f"set -o pipefail; zcat '{p}' | awk -F, -v a={d0 - 3 * 3600_000} -v b={d0 + 86400_000} '$1==\"x\" && $8>=a && $8<b && $3==\"BTCUSDT\" {{print $3\",\"$4\",\"$8}}'"
        pr = subprocess.Popen(['bash', '-c', cmd], stdout=subprocess.PIPE, text=True, bufsize=1 << 20)
        try:
            for ch in pd.read_csv(pr.stdout, header=None, names=['s', 'px', 'r'], dtype={'s': str, 'px': float, 'r': 'int64'}, chunksize=500_000):
                for s_, g in ch.groupby('s'):
                    acc.setdefault(s_[:3].lower(), []).append((g.r.values, g.px.values))
        except pd.errors.EmptyDataError:
            pass
        if pr.wait() != 0:
            raise RuntimeError(f'm5_registro ilegible/truncado: {p}')
    if set(acc) != {'btc'}:
        raise G0.CoinError(f'serie Binance con monedas {sorted(acc)} (solo btc)')
    return {c: VB.ordena_rx(np.concatenate([a for a, _ in v]), np.concatenate([b for _, b in v])) for c, v in acc.items()}


def parches():
    """Redirecciones EN MEMORIA (nada de ficheros ajenos se edita). Devuelve los modulos usados."""
    import pandas as pd
    sys.path.insert(0, CAPB); sys.path.insert(0, EXP); sys.path.insert(0, BK); sys.path.insert(0, BKE)
    import piloto_m1_m4 as P
    P.BK, P.BKE = BK, BKE                                         # G-1: piloto/fn5bis_etapa1 hacen sys.path.insert(0, P.BK) (dev-bk por defecto)
    import siml as SL
    _t0 = SL.tabla_clases_dia
    SL.tabla_clases_dia = lambda dia_, ver_, npz_dir, *a, **k: _t0(dia_, ver_, (SUELO_P5 if str(npz_dir) == SUELO_P5_OLD else npz_dir), *a, **k)   # fn5bis_etapa1:57 trae la ruta de dev-bk literal: se redirige a la copia sellada
    import siml_run as SR
    import experimento_maker_bk as BKm
    sys.path.insert(0, str(BKm.D_RF5)); sys.path.insert(0, '/root/polymarket-research/misiones/5m_barato/alpha_miner_B_F5_15nov/f5_v4_17nov/b_real_sim')
    import rf5_run as RR
    import eng_v5 as EV
    import engine_v3 as E3
    import relojes as RL
    assert RL.SA2 == G0.SA_BTC, f'relojes.SA2={RL.SA2} (el motor leeria ms2 de otra moneda)'
    capt = EV.G.load_capt()
    capt.DL = CAPT_ROOT
    EV.PB = MCINTA
    EV.G.capt_outcome = lambda E, k: float('nan')     # gmap (sa_r1) no trae mercados BTC: sin esto b_policy_sim salta TODO ('sin_desenlace'). Las ordenes solo fijan niveles/calldata: el desenlace de BTC no interviene (igual que f7_frec_k6r_v6_btc)
    SR.PB_CINTA = MCINTA
    d = E3.DayEngV3.__init__.__defaults__
    assert d is not None and len(d) == 5 and d[2] == ('ETH', 'SOL', 'XRP'), f'DayEngV3.__init__ cambio: {d}'
    E3.DayEngV3.__init__.__defaults__ = (d[0], d[1], ('BTC',), d[3], d[4])
    SL.tabla_clases_dia = functools.partial(SL.tabla_clases_dia, monedas=('BTC',))
    RR.FB.carga_binance = _carga_binance_btc
    P.rejilla_cruzado = lambda *a, **k: pd.DataFrame()
    import rf5_core as K5
    assert K5.POLITICAS_K6['K6'][0] == 'F3' and K5.POLITICAS_K6['K6_menosF3'][0] is None
    K5.POLITICAS_K6['K6'] = K5.POLITICAS_K6['K6_menosF3']   # SOLO en memoria: BTC no tiene cortes F3 (p80 por moneda) => la politica 'K6' de esta semilla = K6 menos F3 = V5+V6+Calma (igual que la familia BTC, F3 NA). El nombre/ficheros siguen siendo K6
    kmon = SL.carga().ns['KMON']
    assert set(kmon) == {'eth', 'sol', 'xrp'}, f'KMON cambio: {kmon}'
    kmon['btc'] = 2           # k DEEP_PEG de BTC = 2: SUPUESTO declarado (igual que f7_frec_k6r_v6_btc: K6R_KDEEP btc=2; firmado eth 2, sol 1, xrp 1)
    import f7_modulos_g1 as G1
    G1.verifica()                                                 # G-1: fail-closed si algun bk_*/siml/... o cualquier modulo sale de dev-bk
    return P, SL, SR, RR, EV


def etapa1(dia):
    P, SL, SR, RR, EV = parches()
    import fn5bis_etapa1 as F
    F.OUT5 = SEED
    F.replay_dryrun = lambda dia_, E, info: ({}, [], 0)        # el dry-run CXB60 es de ETH/SOL/XRP
    if not (os.path.exists(MCINTA + f'tape_{dia}.pkl') and os.path.exists(CAPT_ROOT + f'sa_ms/ms_{dia}.npz')):
        raise G0.CoinError('falta prepara (cinta/capt_root)')
    F.main(dia)
    R = __import__('pandas').read_pickle(SEED + f'ordenes_K6_base_{dia}.pkl')
    G0.exige_ordenes_btc(R, G0.toks_btc_5m(dia))
    return len(R)


def etapa2(dia):
    sys.path.insert(0, EXP); sys.path.insert(0, CAPB)
    import fn5bis_etapa2 as F2
    F2.OUT5 = SEED
    F2.dia(dia)
    return True


def promueve(dia):
    import pandas as pd
    tb = G0.toks_btc_5m(dia)
    R = pd.read_pickle(SEED + f'ordenes_K6_base_{dia}.pkl'); O = pd.read_pickle(SEED + f'fn5bis_ordenes_{dia}.pkl')
    G0.exige_ordenes_btc(R, tb)
    if 'coin' not in O.columns or set(O.coin.astype(str).str.lower()) != {'btc'}:        # fn5bis_ordenes no lleva token: se valida por coin y por correspondencia fila a fila (mid) con las ordenes ya validadas
        raise G0.CoinError('fn5bis_ordenes sin coin o con monedas ajenas')
    if len(O) != len(R) or not (O.mid.astype(str).values == R.mid.astype(str).values).all():
        raise G0.CoinError('fn5bis_ordenes no corresponde fila a fila con ordenes_K6_base (fn5bis_etapa2 excluyo/reordeno ordenes)')
    cl = pickle.load(open(SEED + f'clases_causales_v34_{dia}.pkl', 'rb')); G0.exige_clases_btc(cl)
    if len(O) != len(R):
        raise G0.CoinError(f'fn5bis_ordenes ({len(O)}) != ordenes_K6_base ({len(R)}): fn5bis_etapa2 excluyo la moneda (sin cadena)')
    for n in (f'ordenes_K6_base_{dia}.pkl', f'fn5bis_ordenes_{dia}.pkl'):
        shutil.copy2(SEED + n, ORD + n + '.tmp'); os.replace(ORD + n + '.tmp', ORD + n)
    return dict(dia=dia, ordenes=int(len(R)), rellenos=int((R.q > 1e-3).sum()), mercados=int(R.mid.nunique()))


if __name__ == '__main__':
    dia = sys.argv[1]; fase = sys.argv[2] if len(sys.argv) > 2 else 'todo'
    out = {}
    if fase in ('prepara', 'todo'):
        out['prepara'] = prepara(dia)
    if fase in ('etapa1', 'todo'):
        out['etapa1_ordenes'] = etapa1(dia)
    if fase in ('etapa2', 'todo'):
        out['etapa2'] = etapa2(dia)
    if fase in ('promueve', 'todo'):
        out['promueve'] = promueve(dia)
    print(json.dumps(out, default=str))
