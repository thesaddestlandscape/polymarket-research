#!/usr/bin/env python3
"""freeze_b.py [--ranking dev_b_ranking.json] [--checks checks.json] [--m 1] [--btc] --out FREEZE_B_K6V2_BORRADOR.json -- (30-Nov, engineer) GENERA el borrador de FREEZE (prereg B-DEC-K6V2-30NOV-v3 §4) desde el ranking de desarrollo; NO decide ni firma:
la congelacion la hace el chief (commit del FREEZE ANTES de la 1.a apertura del precinto; el evaluador de confirmacion aborta si no precede). Sin --ranking => plantilla con huecos null (BORRADOR_SIN_RANKING).
Rellena: id de variante y oleada, flags (K_SEM, CALMA, F, banda, k por moneda), monedas congeladas, sha de sim/motor/set de latencias/evaluadores/ejecutor, resultado de la re-simulacion exacta (checks), veredicto de desarrollo, m y alpha_conf = 0,05/m,
presupuesto de tasa con fuente, micro-real. BTC (--btc): ruta B (V5 solo; F1/V6/Calma off; k=2 SUPUESTO declarado; gate propio)."""
import argparse, hashlib, json, os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
BKE = '/root/polymarket-research-dev-bk/experimentos/5m_barato/b_k_ejecutor'
MS = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/ms2ref/'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest() if os.path.exists(p) else None
def git_head(d): return subprocess.run(['git', '-C', d, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
def main(a):
    f = dict(measurement_id='B-DEC-K6V2-30NOV-v3', prereg_sha256='d1e25794bdc5f12b1166fb043e050e5c2c6028d9a7322f92d51c87c84c9cb04a', tipo=('FREEZE_BTC' if a.btc else 'FREEZE_B'), estado='BORRADOR_SIN_RANKING', generado_utc=time.strftime('%FT%TZ', time.gmtime()), firma_chief=None)
    if a.ranking:
        r = json.load(open(a.ranking)); g = r.get('ganadora'); f['estado'] = 'BORRADOR'; f['veredicto_desarrollo'] = r['veredicto']; f['ranking_sha256'] = sha(a.ranking)
        if g:
            base, F, banda = g['id'].split('|'); import re as _re; _m = _re.fullmatch(r'(.+)_kd([13])', base); base, _kdn = (_m.group(1), int(_m.group(2))) if _m else (base, None); ks = base.split('_')[0]
            _kdflag = {c: _kdn for c in ('eth', 'sol', 'xrp')} if _kdn else 'defecto del ejecutor (K_POR_MONEDA firmado) para ETH/SOL/XRP'      # oleada W2: K_DEEP uniforme (§3bis); W1: el del ejecutor
            f['variante'] = dict(id=g['id'], oleada=[o['ola'] for o in r.get('oleadas', [])][-1] if r.get('oleadas') else 'W1', S=g['S'], ev=g['ev'],
                flags=dict(K_SEM=ks, CALMA=('on' if base.endswith('_CALMA') else 'off'), F=F, banda=banda, k_deep=_kdflag))
            f['monedas_congeladas'] = {c: v for c, v in (r.get('monedas_congeladas') or {}).items() if v.get('pasa')}
        else: f['variante'] = None
        f['resim_exacta_y_checks'] = json.load(open(a.checks)) if a.checks else None
    f['m'] = a.m; f['alpha_conf'] = 0.05 / a.m
    if a.btc and a.from_freeze:       # Ruta B: la ganadora CONGELADA de B tal cual con F3->F1, V5 solo (V6/Calma OFF), k BTC=2 SUPUESTO; derivacion pura (bk_k6r_btc.deriva_flags_btc)
        sys.path[:0] = [BKE, os.path.dirname(os.path.dirname(os.path.dirname(BKE)))]; import bk_k6r_btc as BB
        fb = json.load(open(a.from_freeze)); vb = fb.get('variante')
        f['from_freeze_b'] = dict(ruta=a.from_freeze, sha256=sha(a.from_freeze)); f['variante_btc'] = (dict(id_origen=vb['id'], flags=BB.deriva_flags_btc(vb['flags'])) if vb else None)
    f['btc'] = dict(ruta='B', politica='ganadora de B con V5 solo (F1/V6/Calma OFF); k DEEP_PEG BTC = 2 SUPUESTO declarado; gate BTC propio (alpha propio; sin heredar el veredicto de ETH/SOL/XRP)') if a.btc else None
    f['sha'] = dict(sim_b_policy_sim_firmado=sha('/root/polymarket-research/misiones/5m_barato/alpha_miner_B_F5_15nov/f5_v4_17nov/b_real_sim/b_policy_sim.py'), motor_engine_v5_ms2=sha('/root/polymarket-research-dev/misiones/5m_barato/sonda1/p2/escalera_B/engine_v5_ms2.py'),
                    calldata=sha(MS + 'calldata.json'), latencias_set_base=sha('/root/polymarket-research/experimentos/5m_barato/latencias_versiones/latencias_vigentes_4f6cd3fedd98991c.json') or sha(os.path.join(HERE, 'latencias_versiones', 'latencias_vigentes_4f6cd3fedd98991c.json')),
                    lv_a_siml=sha(os.path.join(HERE, 'lv_a_siml.py')), k6r_sim=sha(BKE + '/k6r_sim.py'), k6r_v2=sha(MS + 'motor_v2/k6r_v2.py'), k6r_a_eval=sha(os.path.join(HERE, 'k6r_a_eval.py')),
                    eval_prereg=sha(os.path.join(HERE, 'eval_prereg_b_k6v2.py')), eval_dev=sha(os.path.join(HERE, 'eval_dev_b.py')), manifiesto_precinto=sha(os.path.join(HERE, 'manifiesto_precinto.py')), une_desenlace=sha(os.path.join(HERE, 'une_desenlace.py')), checks_k6r=sha(os.path.join(HERE, 'checks_k6r.py')), lv_btc_set=sha(os.path.join(HERE, 'lv_btc_set.py')), genera_pipe_btc=sha(os.path.join(HERE, 'genera_pipe_btc.py')), bk_k6r_btc=sha(BKE + '/bk_k6r_btc.py'),
                    ejecutor_bk_k6r=sha(BKE + '/bk_k6r.py'), ejecutor_main=sha(BKE + '/bk_k6r_main.py'), dev_bk_head=git_head('/root/polymarket-research-dev-bk'), main_head=git_head('/root/polymarket-research'))
    f['presupuesto_tasa_429'] = dict(altas_mas_cancelaciones_por_10s=40, max_10min=1000, fuente='docs.polymarket.com (30-Nov): per-signer Standard order 40 tok/s burst 60, cancel 80 tok/s burst 120 (modo aviso desde 24-Jul-2026); Cloudflare POST/DELETE /order 5.000/10 s, 120.000/10 min; incidente propio 30-Oct 429 en GET /tick-size (umbral exacto NO medido)')
    f['micro_real'] = dict(L_rango=[0.10, 0.30], acciones=5, max_vivas=8, banda_micro_real='L030 (sub-politica anidada si la congelada es vigente 0,45)', formula_saldo='2*N_lados*q*L_max + kill_eur; kill_eur = min(5, saldo - 2*N*q*L_max) >= 2',
                           N6_ETH_SOL_XRP_saldo_min_usd=18 + 2, N8_con_BTC_saldo_min_usd=24 + 2, saldo_dedicada_onchain_pusd=0.512681, bloque=98218849, hora_utc='2026-11-30T10:15:55Z', fuente_saldo='actualizar.py contabilidad_wallet_dedicada (eth_call balanceOf pUSD, wallet 0x659a...297F; verificado tambien con polygon_rpc bloque 98218544)', ADVERTENCIA='la dedicada tiene 0,512681 pUSD (NO 19,59): N=6 necesita >= 20 $ (18 + kill >= 2) y N=8 con BTC >= 26 $ => RECARGA de ~19,5-25,5 $ o micro-real inviable; decide Javi (el prompt de partida hablaba de 19,59 sin fuente; sin recargas planificadas).', comando_orientativo=' bk_k6r_main.py --k-sem .. --calma .. --f .. --banda L030 --max-vivas 8 --presupuesto-util <= saldo - margen')
    json.dump(f, open(a.out + '.tmp', 'w'), indent=1, default=str); os.replace(a.out + '.tmp', a.out); print(f['estado'], a.out)
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--ranking'); ap.add_argument('--checks'); ap.add_argument('--m', type=int, default=1); ap.add_argument('--btc', action='store_true'); ap.add_argument('--from-freeze'); ap.add_argument('--out', required=True); main(ap.parse_args())
