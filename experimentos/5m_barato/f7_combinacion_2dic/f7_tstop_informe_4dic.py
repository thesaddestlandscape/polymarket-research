#!/usr/bin/env python3
"""f7_tstop_informe_4dic.py (engineer, 4-Dic; gate de integridad C1/C3) -- informe de la OLA 1 T_STOP con ETIQUETAS obligatorias y desglose por regimen de fee. Fichero NUEVO: no toca f7_tstop_ola1.py (sellado) ni ninguna salida de la ola.
Escribe T/informe/ola1_etiquetas.json y ola1_informe.md (atomico). Etiquetas: sha del set de anclas de latencia que verifica el runner (b5d666a0..., sello latencias 144804a5), 'SOLO SUELO LO', 'DEV in-sample', ETH/SOL/XRP PROVISIONAL (latencias_vigentes.json), fee por regimen.
Uso: python3 -I -B f7_tstop_informe_4dic.py   (solo lectura de la ola; el desglose de fee lee unidades de las celdas HECHAS)"""
import glob
import hashlib
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import f7_tstop_ola1 as O  # noqa: E402
import f7_desglose_fee_4dic as DF  # noqa: E402

CA = O.CA
OUT = O.T + '/informe'
ANC = O.Z + '/anclas_congeladas_b5d666a0/ancla_p1b_real_*.json'


def etiquetas():
    h = hashlib.sha256()
    fs = sorted(glob.glob(ANC))
    for f in fs:
        h.update(open(f, 'rb').read())
    return dict(anclas_latencia_sha256=h.hexdigest(), anclas_prefijo_exigido_por_runner='b5d666a0', n_anclas=len(fs), sello_latencias_vigentes='144804a5',
                latencias_vigentes_json_hoy='el fichero vivo exp5bis_27nov/latencias_vigentes.json ya NO tiene el sha 144804a5; el sim usa el set CONGELADO, no el vivo',
                estado_latencia='BTC usable_central; ETH/SOL/XRP PROVISIONAL (censura ETH 13 %; SOL/XRP run con codigo de envio previo)',
                suelo='SOLO SUELO LO (rx-ex ~20-22 ms los 3 dias DEV; no hay dia hi; sin separacion lo/hi en las anclas ni en el runner)', muestra='DEV in-sample (16/17/25-N; franjas HOY elegidas sobre estos mismos dias): confirmacion de motor, NO evidencia',
                referencia_identidad='J0 (16-N, T_STOP=60) identico a la CONJUNTA sellada: una sola referencia/un dia', limitacion_xrp='XRP 16-N PARTIAL (tape 0,986-0,993 < 0,995): BAJA_POTENCIA')


def main():
    os.makedirs(OUT, exist_ok=True)
    et = etiquetas()
    esperado = [(O.J0, O.DIAS[0])] + [(O.J1, d) for d in O.DIAS] + [(O.J2B, d) for d in O.DIAS]
    hechas = sorted({e for e, d in esperado if all(CA.salidas(e, dd, 'frec_{d}.json') for dd in ([O.DIAS[0]] if e == O.J0 else O.DIAS))})
    desg = []
    for c in hechas:
        try:
            desg.append(DF.desglosa(c, [O.DIAS[0]] if c == O.J0 else list(O.DIAS)))
        except SystemExit as e:
            desg.append(dict(celda=c, estado=f'ERROR {e}'))
    CA.atomico(OUT + '/ola1_etiquetas.json', json.dumps(dict(etiquetas=et, desglose_fee=desg, celdas_completas=hechas), indent=1))
    md = ['# OLA 1 T_STOP -- etiquetas obligatorias (gate de integridad 4-Dic)', '']
    md += [f'- {k}: {v}' for k, v in et.items()]
    md += ['', '## PnL por REGIMEN DE FEE (celdas con todos sus dias hechos; regimenes no se suman)', '']
    for r in desg:
        md.append(f"### {r['celda']} ({r['estado']})")
        for x in r.get('regimenes', []):
            md.append(f"- {x['coin']} rate {x['rate']:.2f} dias {','.join(x['dias'])}: n {x['rellenos']}, PnL principal {x['pnl_principal']:+.2f} (D-1 {x['pnl_d1']:+.2f}, sin fee {x['pnl_sin_fee']:+.2f}), EV/EUR ponderado {x['ev_pond_eur_principal']}")
    CA.atomico(OUT + '/ola1_informe.md', '\n'.join(md) + '\n')
    print('escrito', OUT, 'celdas', hechas)


if __name__ == '__main__':
    main()
