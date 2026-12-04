#!/usr/bin/env python3
"""suelo_por_ventana_dia.py DIA [--dl DIR] [--sa DIR] [--out DIR] -- (4-Dic, engineer dias extra) mide la clase de suelo rx-ex (lo/hi/mixta/indet) POR VENTANA de 10 s, por moneda (ETH/SOL/XRP, filas q 5m, bid en [0,03;0,45]),
con el clasificador CAUSAL firmado `suelo_causal.tabla_clases` (constantes sin tocar) sobre el registro ms (maker_ms_DIA_*.csv.gz; el reloj es rx - ex de cada fila q). Mapa token->moneda: sa_ms2 (tokens 5min). Solo lee; RAM < 200 MB.
Salida OUT/suelo_ventana_DIA.json: por moneda, filas, p5 del dia, clases por hora y por ventana 5m (n bins lo/hi/mixta/indet) y lista `ventanas_hi` (ventanas 5m con >= 1 bin hi). Las clases hi/mixta NO se fabrican: solo se listan si aparecen. missing != 0 (bins sin filas = indet)."""
import sys, os, json, glob, subprocess, datetime as dt, argparse
import numpy as np
SC_DIR = '/root/polymarket-research/misiones/5m_barato/alpha_miner_B_F5_15nov/f5_v4_17nov'; sys.path.insert(0, SC_DIR)
import suelo_causal as SC
MON = ('ETH', 'SOL', 'XRP')
PROG = r'''BEGIN{FS=","; while((getline l < KF)>0){split(l,a," "); K[a[1]]=a[2]}}
$1=="q" && ($3 in K) && $4>=0.03 && $4<=0.45 { rx=$8; if(rx>=T0 && rx<T1){ d=rx-$2; if(d<-50)d=-50; else if(d>400)d=400; H[K[$3]","int((rx-T0)/10000)","d+50]++ } }
END{ for(k in H) print k","H[k] }'''
def tokmap(d, sa, path):
    z = np.load(f'{sa}/ms2_{d}.npz', allow_pickle=True); toks = [str(t) for t in z['tokens']]
    import pandas as pd
    tm = pd.DataFrame(z['tmap'], columns=['act', 'marco', 'mid', 'fin', 'lado'])
    with open(path, 'w') as f:
        for k in np.where((tm.marco == '5min') & tm.act.isin(list(MON)))[0]: f.write(f'{toks[k]} {tm.act.values[k]}\n')
def hist_dia(d, dl, kf, T0):
    H = {c: np.zeros((SC.NBINS_DIA, SC.ND), np.int64) for c in MON}; fich = sorted(glob.glob(f'{dl}/maker_ms_{d}_*.csv.gz'))
    for f in fich:
        p = subprocess.run(['bash', '-c', f"zcat '{f}' 2>/dev/null | awk -v KF='{kf}' -v T0={T0} -v T1={T0 + 86400000} '{PROG}'; exit ${{PIPESTATUS[1]}}"], capture_output=True, text=True)   # gz de proceso reiniciado sin cierre: zcat rc!=0 es normal; solo cuenta el rc de awk
        if p.returncode: raise SystemExit(f'fallo leyendo {f}: rc={p.returncode}')
        for ln in p.stdout.splitlines():
            c, b, j, n = ln.split(','); H[c][int(b), int(j)] += int(n)
    return H, fich
def resume(d, H, fich, T0):
    res = dict(dia=d, ficheros=[os.path.basename(f) for f in fich], monedas={})
    for c in MON:
        t = SC.tabla_clases(H[c]); cls = np.array(t['cls'], dtype=str); p5, tot = SC.p5_de(H[c].sum(0))
        porh = {}; v5 = []
        for h in range(24):
            seg = cls[h * 360:(h + 1) * 360]; porh[f'{h:02d}'] = {k: int((seg == k).sum()) for k in ('lo', 'hi', 'mixta', 'indet')}
        for w in range(288):
            seg = cls[w * 30:(w + 1) * 30]; nhi = int((seg == 'hi').sum()); nmx = int((seg == 'mixta').sum())
            if nhi or nmx: v5.append(dict(ventana=f'{w * 5 // 60:02d}:{w * 5 % 60:02d}', bins_hi=nhi, bins_mixta=nmx))
        res['monedas'][c] = dict(filas=int(tot), p5_dia=p5, bins={k: int((cls == k).sum()) for k in ('lo', 'hi', 'mixta', 'indet')}, por_hora=porh, ventanas_5m_con_hi_o_mixta=v5)
    return res
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('dia'); ap.add_argument('--dl', default='/root/polymarket-research-datalogs'); ap.add_argument('--sa', default='/root/polymarket-research-datalogs/sa_ms2')
    ap.add_argument('--out', default='/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/l2v3'); a = ap.parse_args()
    d = a.dia; T0 = int(dt.datetime.strptime(d, '%Y-%m-%d').replace(tzinfo=dt.timezone.utc).timestamp() * 1000); os.makedirs(a.out, exist_ok=True)
    kf = f'{a.out}/tokcoin_{d}.txt'; tokmap(d, a.sa, kf); H, fich = hist_dia(d, a.dl, kf, T0)
    r = resume(d, H, fich, T0); json.dump(r, open(f'{a.out}/suelo_ventana_{d}.json.tmp', 'w'), indent=1); os.replace(f'{a.out}/suelo_ventana_{d}.json.tmp', f'{a.out}/suelo_ventana_{d}.json')
    print(d, {c: (v['filas'], v['p5_dia'], v['bins']) for c, v in r['monedas'].items()})
