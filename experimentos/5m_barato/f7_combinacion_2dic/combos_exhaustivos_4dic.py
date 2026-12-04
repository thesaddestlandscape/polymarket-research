#!/usr/bin/env python3
"""combos_exhaustivos_4dic.py (polymarket-quantum-alpha-miner, 4-Dic; encargo chief COMBOS_EXHAUSTIVOS_4dic) -- busqueda EXHAUSTIVA de carteras por moneda
(conmutacion por franja horaria/bloques/regimen, k-uplas de celdas, piezas cruzadas entre monedas) sobre la tabla POR VENTANA 5m de las celdas F7 tanda2.
SOLO LECTURA: f4/f7/units/*.pkl (cache de unidades del agregador F7, motor engine_v5_ms2 + passT_v4, latencias 144804a5, fee bk_fee por mercado/fecha) y data/prices.
0 simulaciones, 0 ordenes, 0 red. NADA se declara rentable: el PEGADO por ventana es una HIPOTESIS hasta la sim exacta conmutada (cert R-T1/R-T3 16-N = 829/829 identicas, solo esos pares).

Definiciones (identicas al agregador f7_agrega_v2.metrica / bk_f4_agrega_v.as_media):
  unidad = 1.er relleno mercado-lado; pnl = bk_fee.pnl_unidad(U[gana ok], 'principal', '5m', 'tf') (maker no paga, rebate 0,2*fee tomador por moneda y fecha);
  AS absoluta = as_mkb1_st = sum q*(mkb1 + tick(L)) / sum q*L sobre unidades con mkb1 valido (sin tick). En una cartera pegada: A_total / C_total (cociente de SUMAS, no media de cocientes).
  EV/lado = PnL / |U*| con U* = union de lados armados de TODAS las celdas cargadas (+P0C8) por moneda-dia (denominador FIJO).
Subcomandos:
  extrae      -> OUT/tabla_<coin>.npz + OUT/manifest_tabla.json (por celda x dia x ventana: P, A, C, R(rellenos), COSTE, NL(lados armados); U* por ventana)
  valida      -> OUT/valida_tabla.json (totales por celda-moneda frente a agg/aggB: pnl, rell, as_mkb1_st)
  etiquetas   -> OUT/etiquetas.npz (hora UTC, rv60_pool causal por ventana; umbrales de poblacion REGLAS_TIPICIDAD sin EV)
  busca       -> COMBOS_EXHAUSTIVOS_4dic.json/.md (familias, frontera EV-AS, LODO, multiplicidad, cola de sim exacta)
Recursos: ejecutar con `ulimit -v 3000000; nice -n 19 ionice -c3`, nunca 06:00-09:30Z ni con carga alta (lo comprueba `puerta()` salvo --sin-puerta en pruebas)."""
import argparse
import glob
import hashlib
import json
import os
import re
import sys
import time
from datetime import datetime, timezone

import numpy as np
import pandas as pd

BKE = '/root/polymarket-research-dev-bk-f4/experimentos/5m_barato/b_k_ejecutor'
sys.path[:0] = [BKE]
import bk_fee as BKFEE  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
Z = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7'
P = Z + '/c_amplio_3dic'
OUT = P + '/combos_exhaustivos_4dic'
UNITS = Z + '/units'
AGG = Z + '/tanda2/TOTAL/B/agg'
AGGB = Z + '/tanda2/TOTAL/B/aggB'
PRICES = '/root/polymarket-research/data/prices'
DEV = ('2026-11-16', '2026-11-17', '2026-11-25')
PARTIAL = {('xrp', '2026-11-16'), ('xrp', '2026-11-26'), ('xrp', '2026-11-27')}   # = bk_frec_markout.PARTIAL (r8_v2): XRP 16-N fuera
MON = ('eth', 'sol', 'xrp')
NW = 288
METR = ('P', 'A', 'C', 'R', 'COSTE', 'NL')
RX_W1 = re.compile(r'^W1_(K6R30|K6R)_(on|off)_(G250|G250h250|G250h1000|G3|G3h250|G3h1000|PA|PAh250|PAh1000|sinG)_(W0|W25)_c8$')
RX_B = re.compile(r'^B_(W1_.+_c8)_(ninguno|F1|F3)_(vigente|L030|G0)_dup([01])$')
UMBRALES_RV = {'P25': 98.13, 'P40': 111.59, 'P50': 122.0, 'P60': 134.54, 'P65': 141.69, 'P75': 155.15, 'P85': 172.26}   # REGLAS_TIPICIDAD_3dic umbrales_poblacion (22-Oct..28-N, sin EV)


def utc():
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def atomico_json(p, obj):
    tmp = p + '.tmp'
    with open(tmp, 'w') as f:
        json.dump(obj, f, indent=1, default=lambda x: (None if (isinstance(x, float) and x != x) else (float(x) if isinstance(x, (np.floating,)) else (int(x) if isinstance(x, np.integer) else str(x)))))
    os.replace(tmp, p)


def puerta(sin_puerta=False):
    """Recursos (brief chief, literal): nunca 06:00-09:30Z, nunca con load5 > 4, nunca con MemAvailable < 2,5 GB."""
    if sin_puerta:
        return True, 'sin_puerta (prueba)'
    t = datetime.now(timezone.utc)
    m = t.hour * 60 + t.minute
    if 6 * 60 <= m < 9 * 60 + 30:
        return False, f'franja prohibida 06:00-09:30Z ({t:%H:%M}Z)'
    l5 = os.getloadavg()[1]
    ma = 0
    for ln in open('/proc/meminfo'):
        if ln.startswith('MemAvailable:'):
            ma = int(ln.split()[1]) / 1e6
    if ma < 2.5:
        return False, f'MemAvailable {ma:.2f} GB < 2,5'
    nc = os.cpu_count() or 1
    if l5 / nc > 3.0:                                               # chief 4-Dic: regla CLAUDE.md (load5/nproc > 3 = sobresuscripcion); la literal load5>4 casi nunca se abria (0,9 % en 7 dias)
        return False, f'load5/nproc {l5/nc:.2f} > 3'
    return True, f'ok load5 {l5:.1f} MemAvailable {ma:.1f} GB'


# ------------------------------------------------------------------ catalogo de celdas
def familia(nom):
    """-> dict(k_sem, calma, g, hold, w, f, banda, dup, gatillo, clase) | None. clase: DESPLEGABLE (bk_f7_config), REQUIERE_DUP, NO_DESPLEGABLE_GATILLO (PA/G3), P0C8."""
    if nom == 'P0C8':
        return dict(k_sem='P0', calma='-', g='-', hold=0, w='W25', f='ninguno', banda='vigente', dup=0, gatillo='-', clase='P0C8', base='P0C8')
    m = RX_B.match(nom)
    base, f, banda, dup = (m.group(1), m.group(2), m.group(3), int(m.group(4))) if m else (nom, 'ninguno', 'vigente', 0)
    banda = 'vigente' if banda == 'L030' else banda                 # L030 == vigente (generador de la cola; 24/24 celda-dia identicos)
    w1 = RX_W1.match(base)
    if not w1:
        return None
    ks, ca, g, w = w1.groups()
    gat = re.sub(r'h\d+$', '', g)
    hold = int(re.search(r'h(\d+)$', g).group(1)) if re.search(r'h(\d+)$', g) else 0
    clase = 'DESPLEGABLE' if gat in ('G250', 'sinG') else 'NO_DESPLEGABLE_GATILLO'
    if dup == 1 and clase == 'DESPLEGABLE':
        clase = 'REQUIERE_DUP'
    return dict(k_sem=ks, calma=ca, g=gat, hold=hold, w=w, f=f, banda=banda, dup=dup, gatillo=gat, clase=clase, base=base)


def celdas_disponibles():
    """celdas con unidades (cache) en TODOS los dias DEV (sup; nunca _INF_, nunca EVAL/ciegos)."""
    fs = glob.glob(UNITS + '/*.pkl')
    por = {}
    for p in fs:
        b = os.path.basename(p)[:-4]
        m = re.match(r'^(.+)_(2026-11-\d\d)$', b)
        if not m or '_INF' in b:
            continue
        nom, d = m.groups()
        if d in DEV:
            por.setdefault(nom, set()).add(d)
    out = sorted(n for n, ds in por.items() if ds >= set(DEV) and familia(n) is not None)
    return out


# ------------------------------------------------------------------ extraccion
def t0_dia(d):
    return int(pd.Timestamp(d, tz='UTC').timestamp())


def tick(L):
    L = np.asarray(L, float)
    return np.where((L >= 0.04 - 1e-9) & (L <= 0.96 + 1e-9), 0.01, 0.001)


VARIANTES = tuple((t, a) for a in (0, 1) for t in (60, 120, 150, 180))   # (t_stop_s, asentar): emulacion por FILTRO de unidades (PIEZAS_MITIGACION_XRP_ETH_4dic: P-T150 casi exacta salvo cupo; ASENTAR = cota, sin re-relleno posterior)
METV = ('P', 'A', 'C', 'R', 'COSTE')
ASENTAR_S = 1.67


def por_ventana(nom, d):
    """-> {coin: dict(P,A,C,R,COSTE: arrays (n_var, 288), NL: (288,), lados: set((mid,lado,w)))}, fuera_rango, meta.
    Variante v = (t_stop, asentar): unidad conservada si Tf = fin - tf/1000 > t_stop (t_stop=60 = celda tal cual: el motor ya corta a T-60) y, con asentar, si dt_prev (t_dec de su orden - t_dec de la orden anterior del lado) >= 1,67 s o es la 1.a orden del lado.
    Unidad sin tf: se conserva solo en t_stop=60 (no se puede fechar; missing != 0, se cuenta aparte)."""
    U, meta, R = pd.read_pickle(f'{UNITS}/{nom}_{d}.pkl')
    t0 = t0_dia(d)
    out, fuera = {}, 0
    nv = len(VARIANTES)
    for c in MON:
        if (c, d) in PARTIAL:
            continue
        o = {k: np.zeros((nv, NW)) for k in METV}
        o['NL'] = np.zeros(NW)
        o['sin_tf'] = 0
        Uc = U[U.coin == c].copy() if len(U) else U
        Rc = R[R.coin.astype(str).str.lower() == c] if len(R) else R
        if len(Uc):
            w = ((Uc.fin.values.astype(np.int64) - 300 - t0) // 300).astype(int)
            ok = (w >= 0) & (w < NW)
            fuera += int((~ok).sum())
            Uc = Uc[ok].copy()
            w = w[ok]
            if len(Rc):
                Rs = Rc[['mid', 'lado', 'n_ord', 't_dec']].copy()
                Rs['mid'] = Rs.mid.astype(str)
                Rs = Rs.sort_values(['mid', 'lado', 't_dec'], kind='stable')
                Rs['dt_prev'] = Rs.groupby(['mid', 'lado'], sort=False).t_dec.diff() / 1000.0
                Rs = Rs.drop_duplicates(['mid', 'lado', 'n_ord'])
                Uc['mid_s'] = Uc.mid.astype(str)
                m = Uc[['mid_s', 'lado', 'n_ord']].merge(Rs.rename(columns={'mid': 'mid_s'}), on=['mid_s', 'lado', 'n_ord'], how='left')
                dtp = m.dt_prev.values
            else:
                dtp = np.full(len(Uc), np.nan)
            tf = Uc.tf.values.astype(float)
            Tf = Uc.fin.values.astype(float) - tf / 1000.0
            o['sin_tf'] = int(np.isnan(tf).sum())
            g = Uc.gana.notna().values
            pr = np.zeros(len(Uc))
            if g.any():
                pr[g] = BKFEE.pnl_unidad(Uc[g], 'principal', '5m', 'tf').values
            mk = Uc.mkb1.notna().values if 'mkb1' in Uc else np.zeros(len(Uc), bool)
            amk = np.where(mk, Uc.q.values * (np.nan_to_num(Uc.mkb1.values.astype(float)) + tick(Uc.L.values)), 0.0)
            cmk = np.where(mk, Uc.q.values * Uc.L.values, 0.0)
            cos = np.where(g, Uc.q.values * Uc.L.values, 0.0)
            for iv, (ts, asn) in enumerate(VARIANTES):
                keep = np.ones(len(Uc), bool) if ts == 60 else (~np.isnan(Tf) & (Tf > ts))
                if asn:
                    keep &= ~(dtp < ASENTAR_S)                     # NaN (1.a orden del lado o sin cruce) => se conserva
                np.add.at(o['P'][iv], w[keep], pr[keep])
                np.add.at(o['COSTE'][iv], w[keep], cos[keep])
                np.add.at(o['A'][iv], w[keep], amk[keep])
                np.add.at(o['C'][iv], w[keep], cmk[keep])
                np.add.at(o['R'][iv], w[keep], 1.0)
        lados = np.zeros((NW, 2), bool)                              # U*: (ventana, lado YES=1/NO=0) armado por la celda (1 mercado por moneda y ventana)
        if len(Rc):
            g1 = Rc.groupby(['mid', 'lado'], sort=False).fin.first()
            wl = ((g1.values.astype(np.int64) - 300 - t0) // 300).astype(int)
            okl = (wl >= 0) & (wl < NW)
            np.add.at(o['NL'], wl[okl], 1.0)
            ly = np.array([1 if str(la).upper() in ('YES', 'UP') else 0 for (_, la) in g1.index], int)
            lados[wl[okl], ly[okl]] = True
        o['lados'] = lados
        out[c] = o
    return out, fuera, meta


def _cache(nom, d):
    return f'{OUT}/cache/{nom}_{d}.npz'


def _guarda_cache(nom, d, r, fuera, src):
    st = os.stat(src)
    kw = dict(fuera=np.array(fuera), src_size=np.array(st.st_size), src_mtime=np.array(st.st_mtime), sha16=np.array(sha(src)[:16]))
    for c, o in r.items():
        for k in METV:
            kw[f'{c}__{k}'] = o[k]
        kw[f'{c}__NL'] = o['NL']; kw[f'{c}__lados'] = o['lados']; kw[f'{c}__sin_tf'] = np.array(o['sin_tf'])
    tmp = _cache(nom, d) + '.tmp.npz'
    np.savez_compressed(tmp, **kw)
    os.replace(tmp, _cache(nom, d))


def _cache_ok(nom, d):
    p, src = _cache(nom, d), f'{UNITS}/{nom}_{d}.pkl'
    if not os.path.exists(p):
        return False
    try:
        z = np.load(p, allow_pickle=False)
        st = os.stat(src)
        return int(z['src_size']) == st.st_size and float(z['src_mtime']) == st.st_mtime
    except Exception:
        return False


def extrae(args):
    """Incremental (Javi 4-Dic: sin saturar RAM): 1 pickle a la vez -> cache/<celda>_<dia>.npz (idempotente: se salta lo ya extraido si el pickle no cambio); ensamblado por moneda leyendo caches."""
    ok, mot = puerta(args.sin_puerta)
    if not ok:
        print('PUERTA cerrada:', mot)
        return 4
    os.makedirs(OUT + '/cache', exist_ok=True)
    cel = celdas_disponibles()
    if args.max_celdas:
        cel = cel[:args.max_celdas]
    t_ini = time.time()
    n_new = 0
    for i, nom in enumerate(cel):
        for d in DEV:
            if not args.reinicia and _cache_ok(nom, d):
                continue
            ok, mot = puerta(args.sin_puerta)
            if not ok:
                print('PUERTA cerrada a mitad (lo extraido queda en cache):', mot)
                return 4
            r, fuera, meta = por_ventana(nom, d)
            _guarda_cache(nom, d, r, fuera, f'{UNITS}/{nom}_{d}.pkl')
            n_new += 1
        if (i + 1) % 10 == 0:
            print(f'{utc()} {i + 1}/{len(cel)} celdas ({time.time() - t_ini:.0f} s, nuevas {n_new})', flush=True)
    man = dict(tipo='COMBOS_EXHAUSTIVOS_TABLA_4dic', creado=utc(), script_sha256=sha(os.path.abspath(__file__)), bk_fee_sha256=sha(BKFEE.__file__), fee_fuente=BKFEE.fuente_fecha(),
               celdas=cel, dias=list(DEV), partial=sorted(map(list, PARTIAL)), variantes=[list(v) for v in VARIANTES], entradas={}, fuera_rango=0)
    for c in MON:
        dias = [d for d in DEV if (c, d) not in PARTIAL]
        nv = len(VARIANTES)
        arr = {k: np.zeros((len(cel), nv, len(dias), NW)) for k in METV}
        NLa = np.zeros((len(cel), len(dias), NW))
        ust = np.zeros((len(dias), NW, 2), bool)
        sin_tf = 0
        for i, nom in enumerate(cel):
            for j, d in enumerate(dias):
                z = np.load(_cache(nom, d), allow_pickle=False)
                for k in METV:
                    arr[k][i, :, j] = z[f'{c}__{k}']
                NLa[i, j] = z[f'{c}__NL']
                sin_tf += int(z[f'{c}__sin_tf'])
                ust[j] |= z[f'{c}__lados']
                if c == MON[0] or (c, d) not in PARTIAL:
                    man['entradas'][f'{nom}|{d}'] = str(z['sha16'])
                    if c == MON[0]:
                        man['fuera_rango'] += int(z['fuera'])
        U = ust.sum(axis=2).astype(float)
        np.savez_compressed(OUT + f'/tabla_{c}.npz', celdas=np.array(cel), dias=np.array(dias), variantes=np.array(VARIANTES), U=U, NL=NLa, **arr)
        man[f'tabla_{c}'] = dict(sha256=sha(OUT + f'/tabla_{c}.npz'), dias=dias, ustar_total=int(U.sum()), unidades_sin_tf=int(sin_tf))
        del arr, NLa
    atomico_json(OUT + '/manifest_tabla.json', man)
    print('EXTRAE COMPLETE', len(cel), 'celdas', f'{time.time() - t_ini:.0f} s')
    return 0


def carga_tabla(c):
    z = np.load(OUT + f'/tabla_{c}.npz', allow_pickle=False)
    return {k: z[k] for k in z.files}


def valida(args):
    """Reproduce los totales del agregador (todos = dias DEV de la moneda): pnl, rell, as_mkb1_st por celda-moneda; tolerancia 1e-6 (pnl, AS) y exacto (rell)."""
    res, malos = {}, []
    for c in MON:
        T = carga_tabla(c)
        cel = list(T['celdas'])
        dias = list(T['dias'])
        ref = {}
        for src in (AGG, AGGB):
            for d in dias:
                p = f'{src}/{c}_{d}.json'
                if not os.path.exists(p):
                    continue
                j = json.load(open(p))
                for nom, m in j['metricas'].items():
                    t = m[c]['todos']
                    ref.setdefault(nom if nom != 'P0' else 'P0C8', {})[d] = (t['pnl'], t['rell'], t.get('as_mkb1_st'), t['lados_armados'])
        n_ok = n_cmp = 0
        det = {}
        for i, nom in enumerate(cel):
            r = ref.get(nom)
            if not r or set(r) != set(dias):
                det[nom] = 'sin_referencia_completa'
                continue
            n_cmp += 1
            pnl = float(T['P'][i, 0].sum()); rell = int(T['R'][i, 0].sum()); A = float(T['A'][i, 0].sum()); C = float(T['C'][i, 0].sum())
            pnl_r = sum(v[0] for v in r.values()); rell_r = sum(v[1] for v in r.values())
            # AS de referencia: cociente de sumas exige A y C por dia; el agregador publica as por dia -> recomponer con los C diarios de la tabla
            as_r_num = sum((r[d][2] or 0.0) * float(T['C'][i, 0, j].sum()) for j, d in enumerate(dias) if r[d][2] is not None)
            as_r = as_r_num / C if C > 0 else None
            nl = int(T['NL'][i].sum()); nl_r = sum(v[3] for v in r.values())
            okk = abs(pnl - pnl_r) < 1e-6 and rell == rell_r and (as_r is None or abs(A / C - as_r) < 1e-9) and nl == nl_r
            n_ok += okk
            if not okk:
                malos.append((c, nom, pnl, pnl_r, rell, rell_r, (A / C if C else None), as_r, nl, nl_r))
            det[nom] = dict(pnl=pnl, pnl_ref=pnl_r, rell=rell, rell_ref=rell_r, as_abs=(A / C if C else None), as_ref=as_r, lados=nl, lados_ref=nl_r, ok=bool(okk))
        res[c] = dict(comparadas=n_cmp, identicas=n_ok, detalle=det)
    out = dict(tipo='VALIDA_TABLA', creado=utc(), por_moneda={c: {k: v for k, v in r.items() if k != 'detalle'} for c, r in res.items()}, discrepancias=malos[:50], detalle=res)
    atomico_json(OUT + '/valida_tabla.json', out)
    print(json.dumps(out['por_moneda']), 'discrepancias', len(malos))
    for m in malos[:10]:
        print(m)
    return 0 if not malos else 1


# ------------------------------------------------------------------ etiquetas causales por ventana
def etiquetas(args):
    sys.path.insert(0, AQUI)
    import f7_pw_labels as PWL
    out = {}
    for d in DEV:
        prev = (pd.Timestamp(d) - pd.Timedelta(days=1)).strftime('%Y-%m-%d')
        PX = PWL.carga_precios(PRICES, [prev, d])
        tws = PWL.ventanas_dia(d)
        rv = np.array([PWL.rv60_pool(PX, t) for t in tws])
        rvc = {a: np.array([PWL.rv(PX, a.upper(), t - 3600, t) for t in tws]) for a in MON}
        out[d] = dict(rv60_pool=rv, **{f'rv60_{a}': v for a, v in rvc.items()})
    np.savez_compressed(OUT + '/etiquetas.npz', dias=np.array(DEV), **{f'{k}__{d}': v for d, o in out.items() for k, v in o.items()})
    print('ETIQUETAS', {d: dict(nan=int(np.isnan(o['rv60_pool']).sum()), p50=float(np.nanmedian(o['rv60_pool']))) for d, o in out.items()})
    return 0


def carga_etiquetas():
    z = np.load(OUT + '/etiquetas.npz', allow_pickle=False)
    return {k: z[k] for k in z.files}


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=('extrae', 'valida', 'etiquetas', 'busca'))
    ap.add_argument('--sin-puerta', action='store_true')
    ap.add_argument('--max-celdas', type=int, default=0)
    ap.add_argument('--reinicia', action='store_true')
    ap.add_argument('--monedas', default='')
    a = ap.parse_args(argv)
    if a.cmd == 'extrae':
        return extrae(a)
    if a.cmd == 'valida':
        return valida(a)
    if a.cmd == 'etiquetas':
        return etiquetas(a)
    if a.cmd == 'busca':
        sys.path.insert(0, AQUI)                                    # python3 -I no anade el directorio del script
        import combos_exhaustivos_busca_4dic as CB
        return CB.busca(a)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
