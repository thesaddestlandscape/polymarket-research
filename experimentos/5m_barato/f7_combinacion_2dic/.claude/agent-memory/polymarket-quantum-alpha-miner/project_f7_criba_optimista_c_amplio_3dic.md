---
name: project-f7-criba-optimista-c-amplio-3dic
description: F7 tanda2 (3-Dic) — criba A1c8 sistemáticamente optimista frente a la exacta, F3≠F1, L030≡vigente, ruido de d_as por config y piezas mitigadoras por moneda; diseño C_AMPLIO con familia confirmatoria F_c
metadata:
  type: project
---
Hechos verificados solo con DISEÑO 16/17/25-N (XRP 17/25), fuentes TOTAL/B/agg y aggB, candidatas_B.json (3-Dic):
- Criba posthoc (A1c8) frente a exacta (B), por config: sesgo −2,90/−3,60/−0,98 €/día ETH/SOL/XRP (n=11/10/15; residuos <0: 8/11, 9/10, 15/15), sd 3,10/3,10/1,46. El ρ 0,14 de SOL es restricción de rango, no desorden. «Dentro del error» = aprox + sesgo + t·sd·√(1+1/n) ≥ corte.
- F3 ≠ F1 en exacta (la criba los suponía iguales). L030 ≡ vigente: 24/24 celda-día idénticos.
- se(d_as) por config (3 días), mediana: 0,007 ETH, 0,016 SOL, 0,027 XRP. Diferencias de mitigación <0,005 = ruido.
- Piezas que mitigan, por moneda: ETH F1/F3 (Δd_as +0,003…+0,005, coste −1,9…−8,3 €/día) y G0 (+0,005, −15,5 €/día); K6R30/G250h1000 no mitigan en ETH. SOL: G0 y K6R30 sin Calma. XRP: F3/K6R30. El pnl del núcleo de ETH se concentra en 17-N (X0 9,6/40,5/9,2 €).
**Why:** Javi exige EV máximo con AS mitigada por moneda; la regla sellada ordenaba solo por pnl.
**How to apply:** ver experimentos de la carpeta datalogs f7/c_amplio_3dic (C_AMPLIO_DISENO_3dic.md, generador `c_amplio_genera_3dic.py`, modo `--s1`). Familia confirmatoria F_c = X0 + 4, elegida solo con DISEÑO y confirmada en EVAL+ciegos con max-T. El lanzador `lanza_c_amplio.sh` espera el .md del diseño: escribirlo el último y de forma atómica. Relacionado: [[project-regimen-persistencia-pegado-ventana-3dic]].
