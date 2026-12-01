# Hipótesis automáticas — 2026-12-01 07:59 UTC
_Generado por shadow_postmortem.py sobre 1562581 resoluciones (PNL=+224232.97€)_

## Patrones causales activos

### BALLENAS_CONFIRMADAS_15M
- **FILTRO** `py_entrada` > `0.495` → IC=-0.239 (n=236)

  - _Acción_: SKIP cuando `py_entrada` > 0.495
  - _Potencial_: sin este filtro IC_bueno=+0.111 (n=746)

- **PATRÓN** `py_entrada` > `0.505` → IC=+0.194 (n=1139)

  - _Acción_: Kelly boost +0.97€ cuando `py_entrada` > 0.505 (IC base=+0.124)

- **PATRÓN** `n_total_lado` > `61.0` → IC=+0.176 (n=362)

  - _Acción_: Kelly boost +0.88€ cuando `n_total_lado` > 61.0 (IC base=+0.124)

- **PATRÓN** `banda_hit_calibrado` > `0.818` → IC=+0.284 (n=359)

  - _Acción_: Kelly boost +1.00€ cuando `banda_hit_calibrado` > 0.818 (IC base=+0.124)

- **PATRÓN** `banda_z` > `8.202` → IC=+0.193 (n=359)

  - _Acción_: Kelly boost +0.96€ cuando `banda_z` > 8.202 (IC base=+0.124)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.130 (n=1084)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.65€ cuando `hora_utc` > 6.0 (IC base=+0.124)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.126 (n=775)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.63€ cuando `hora_utc` < 12.0 (IC base=+0.124)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.135 (n=1164)

  - _Acción_: Kelly boost +0.67€ cuando `libro_spread` < 0.01 (IC base=+0.124)

### BALLENAS_CONFIRMADAS_15M#ETH#15min
- **FILTRO** `py_entrada` > `0.495` → IC=-0.280 (n=171)

  - _Acción_: SKIP cuando `py_entrada` > 0.495
  - _Potencial_: sin este filtro IC_bueno=+0.105 (n=576)

- **PATRÓN** `py_entrada` > `0.505` → IC=+0.192 (n=1002)

  - _Acción_: Kelly boost +0.96€ cuando `py_entrada` > 0.505 (IC base=+0.126)

- **PATRÓN** `n_total_lado` > `63.0` → IC=+0.185 (n=319)

  - _Acción_: Kelly boost +0.93€ cuando `n_total_lado` > 63.0 (IC base=+0.126)

- **PATRÓN** `banda_hit_calibrado` > `0.817` → IC=+0.280 (n=316)

  - _Acción_: Kelly boost +1.00€ cuando `banda_hit_calibrado` > 0.817 (IC base=+0.126)

- **PATRÓN** `banda_z` > `8.273` → IC=+0.195 (n=316)

  - _Acción_: Kelly boost +0.97€ cuando `banda_z` > 8.273 (IC base=+0.126)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.134 (n=956)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.67€ cuando `hora_utc` > 6.0 (IC base=+0.126)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.127 (n=673)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.63€ cuando `hora_utc` < 12.0 (IC base=+0.126)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.130 (n=1064)

  - _Acción_: Kelly boost +0.65€ cuando `libro_spread` < 0.01 (IC base=+0.126)

- **PATRÓN** `libro_liquidez` > `5074.5878` → IC=+0.127 (n=429)

  - _Acción_: Kelly boost +0.63€ cuando `libro_liquidez` > 5074.5878 (IC base=+0.126)

- **PATRÓN** `libro_liquidez` > `8529.0967` → IC=+0.125 (n=254)

  - _Acción_: Kelly boost +0.62€ cuando `libro_liquidez` > 8529.0967 (IC base=+0.017)

### BALLENAS_CONFIRMADAS_15M#SOL#15min
- **FILTRO** `py_entrada` < `0.355` → IC=-0.203 (n=35)

  - _Acción_: SKIP cuando `py_entrada` < 0.355
  - _Potencial_: sin este filtro IC_bueno=+0.239 (n=109)

- **FILTRO** `banda_hit_calibrado` < `0.8028` → IC=-0.133 (n=47)

  - _Acción_: SKIP cuando `banda_hit_calibrado` < 0.8028
  - _Potencial_: sin este filtro IC_bueno=+0.258 (n=97)

- **FILTRO** `libro_spread` > `0.02` → IC=-0.121 (n=27)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=+0.189 (n=117)

- **FILTRO** `py_entrada` > `0.495` → IC=-0.353 (n=32)

  - _Acción_: SKIP cuando `py_entrada` > 0.495
  - _Potencial_: sin este filtro IC_bueno=+0.113 (n=109)

- **FILTRO** `hora_utc` < `10.0` → IC=-0.157 (n=33)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 10.0
  - _Potencial_: sin este filtro IC_bueno=+0.054 (n=108)

- **PATRÓN** `py_entrada` > `0.355` → IC=+0.239 (n=109)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.355 (IC base=+0.130)

- **PATRÓN** `banda_hit_calibrado` > `0.8028` → IC=+0.258 (n=97)

  - _Acción_: Kelly boost +1.00€ cuando `banda_hit_calibrado` > 0.8028 (IC base=+0.130)

- **PATRÓN** `banda_z` > `7.17` → IC=+0.186 (n=49)

  - _Acción_: Kelly boost +0.93€ cuando `banda_z` > 7.17 (IC base=+0.130)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.135 (n=113)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.67€ cuando `hora_utc` > 4.0 (IC base=+0.130)

- **PATRÓN** `hora_utc` < `14.0` → IC=+0.140 (n=98)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.70€ cuando `hora_utc` < 14.0 (IC base=+0.130)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.189 (n=117)

  - _Acción_: Kelly boost +0.95€ cuando `libro_spread` < 0.02 (IC base=+0.130)

- **PATRÓN** `libro_liquidez` > `911.0736` → IC=+0.173 (n=108)

  - _Acción_: Kelly boost +0.86€ cuando `libro_liquidez` > 911.0736 (IC base=+0.130)

- **PATRÓN** `ballena_activa_n` < `79.0` → IC=+0.333 (n=16)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 79.0 (IC base=+0.130)

### BALLENAS_CONFIRMADAS_15M#XRP#15min
- **PATRÓN** `py_entrada` > `0.495` → IC=+0.154 (n=50)

  - _Acción_: Kelly boost +0.77€ cuando `py_entrada` > 0.495 (IC base=+0.153)

- **PATRÓN** `n_ballena_banda` > `26.0` → IC=+0.241 (n=25)

  - _Acción_: Kelly boost +1.00€ cuando `n_ballena_banda` > 26.0 (IC base=+0.153)

- **PATRÓN** `n_total_lado` > `38.0` → IC=+0.232 (n=39)

  - _Acción_: Kelly boost +1.00€ cuando `n_total_lado` > 38.0 (IC base=+0.153)

- **PATRÓN** `banda_hit_calibrado` > `0.6072` → IC=+0.154 (n=24)

  - _Acción_: Kelly boost +0.77€ cuando `banda_hit_calibrado` > 0.6072 (IC base=+0.153)

- **PATRÓN** `banda_z` > `2.517` → IC=+0.227 (n=53)

  - _Acción_: Kelly boost +1.00€ cuando `banda_z` > 2.517 (IC base=+0.153)

- **PATRÓN** `hora_utc` > `11.0` → IC=+0.225 (n=38)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 11.0 (IC base=+0.153)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.154 (n=24)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.77€ cuando `hora_utc` < 7.0 (IC base=+0.153)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.198 (n=41)

  - _Acción_: Kelly boost +0.99€ cuando `libro_spread` < 0.02 (IC base=+0.153)

- **PATRÓN** `libro_liquidez` > `2738.3784` → IC=+0.203 (n=35)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2738.3784 (IC base=+0.153)

### BALLENAS_TARDIAS
- **FILTRO** `restante_s_al_confirmar` < `129.82` → IC=-0.218 (n=13186)

  - _Acción_: SKIP cuando `restante_s_al_confirmar` < 129.82
  - _Potencial_: sin este filtro IC_bueno=-0.039 (n=39567)

### BALLENAS_TARDIAS#BNB#5min
- **FILTRO** `restante_s_al_confirmar` < `122.97` → IC=-0.263 (n=1272)

  - _Acción_: SKIP cuando `restante_s_al_confirmar` < 122.97
  - _Potencial_: sin este filtro IC_bueno=-0.066 (n=3816)

### BALLENAS_TARDIAS#BTC#15min
- **PATRÓN** `restante_s_al_confirmar` < `644.1` → IC=+0.127 (n=2671)

  - _Acción_: Kelly boost +0.64€ cuando `restante_s_al_confirmar` < 644.1 (IC base=+0.086)

### BALLENAS_TARDIAS#DOGE#5min
- **FILTRO** `restante_s_al_confirmar` < `114.34` → IC=-0.279 (n=1281)

  - _Acción_: SKIP cuando `restante_s_al_confirmar` < 114.34
  - _Potencial_: sin este filtro IC_bueno=-0.051 (n=3848)

### BALLENAS_TARDIAS#ETH#5min
- **FILTRO** `restante_s_al_confirmar` < `114.75` → IC=-0.169 (n=3850)

  - _Acción_: SKIP cuando `restante_s_al_confirmar` < 114.75
  - _Potencial_: sin este filtro IC_bueno=+0.005 (n=11553)

### BALLENAS_TARDIAS#SOL#5min
- **FILTRO** `restante_s_al_confirmar` < `146.81` → IC=-0.256 (n=3533)

  - _Acción_: SKIP cuando `restante_s_al_confirmar` < 146.81
  - _Potencial_: sin este filtro IC_bueno=-0.075 (n=10602)

### BALLENAS_TARDIAS#XRP#5min
- **FILTRO** `restante_s_al_confirmar` < `128.04` → IC=-0.267 (n=2359)

  - _Acción_: SKIP cuando `restante_s_al_confirmar` < 128.04
  - _Potencial_: sin este filtro IC_bueno=-0.095 (n=7078)

### CANDIDATA9_BOT_CONSENSO
- **FILTRO** `py_entrada` < `0.48` → IC=-0.224 (n=385)

  - _Acción_: SKIP cuando `py_entrada` < 0.48
  - _Potencial_: sin este filtro IC_bueno=-0.001 (n=385)

- **FILTRO** `py_entrada` > `0.62` → IC=-0.204 (n=174)

  - _Acción_: SKIP cuando `py_entrada` > 0.62
  - _Potencial_: sin este filtro IC_bueno=-0.053 (n=542)

- **FILTRO** `py_entrada` < `0.48` → IC=-0.145 (n=150)

  - _Acción_: SKIP cuando `py_entrada` < 0.48
  - _Potencial_: sin este filtro IC_bueno=-0.076 (n=566)

### CANDIDATA9_BOT_CONSENSO#BTC#5min
- **FILTRO** `py_entrada` < `0.48` → IC=-0.259 (n=164)

  - _Acción_: SKIP cuando `py_entrada` < 0.48
  - _Potencial_: sin este filtro IC_bueno=+0.003 (n=169)

- **FILTRO** `py_entrada` > `0.59` → IC=-0.218 (n=69)

  - _Acción_: SKIP cuando `py_entrada` > 0.59
  - _Potencial_: sin este filtro IC_bueno=-0.025 (n=234)

### CANDIDATA9_BOT_CONSENSO#ETH#5min
- **FILTRO** `py_entrada` < `0.33` → IC=-0.270 (n=72)

  - _Acción_: SKIP cuando `py_entrada` < 0.33
  - _Potencial_: sin este filtro IC_bueno=-0.063 (n=156)

- **FILTRO** `py_entrada` > `0.64` → IC=-0.175 (n=78)

  - _Acción_: SKIP cuando `py_entrada` > 0.64
  - _Potencial_: sin este filtro IC_bueno=-0.095 (n=161)

- **FILTRO** `py_entrada` < `0.47` → IC=-0.167 (n=70)

  - _Acción_: SKIP cuando `py_entrada` < 0.47
  - _Potencial_: sin este filtro IC_bueno=-0.102 (n=169)

### FAVORITO_CONFIRMADO
- **PATRÓN** `py_entrada` > `0.68` → IC=+0.208 (n=32268)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.68 (IC base=+0.102)

- **PATRÓN** `libro_liquidez` > `7539.1186` → IC=+0.146 (n=2615)

  - _Acción_: Kelly boost +0.73€ cuando `libro_liquidez` > 7539.1186 (IC base=+0.102)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.127 (n=28979)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.64€ cuando `hora_utc` > 17.0 (IC base=+0.123)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.127 (n=35222)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.63€ cuando `hora_utc` < 7.0 (IC base=+0.123)

- **PATRÓN** `py_entrada` < `0.35` → IC=+0.223 (n=26090)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.35 (IC base=+0.123)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.134 (n=9216)

  - _Acción_: Kelly boost +0.67€ cuando `libro_spread` < 0.01 (IC base=+0.123)

### FAVORITO_CONFIRMADO#BTC#15min
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.178 (n=2274)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.89€ cuando `hora_utc` > 5.0 (IC base=+0.171)

- **PATRÓN** `py_entrada` > `0.755` → IC=+0.358 (n=751)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.755 (IC base=+0.171)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.174 (n=2777)

  - _Acción_: Kelly boost +0.87€ cuando `libro_spread` < 0.01 (IC base=+0.171)

- **PATRÓN** `libro_liquidez` > `16120.1033` → IC=+0.181 (n=723)

  - _Acción_: Kelly boost +0.91€ cuando `libro_liquidez` > 16120.1033 (IC base=+0.171)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.183 (n=1990)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 7.0 (IC base=+0.175)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.178 (n=2224)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.89€ cuando `hora_utc` < 17.0 (IC base=+0.175)

- **PATRÓN** `py_entrada` < `0.265` → IC=+0.328 (n=764)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.265 (IC base=+0.175)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.178 (n=2846)

  - _Acción_: Kelly boost +0.89€ cuando `libro_spread` < 0.01 (IC base=+0.175)

- **PATRÓN** `libro_liquidez` > `15915.7228` → IC=+0.181 (n=735)

  - _Acción_: Kelly boost +0.91€ cuando `libro_liquidez` > 15915.7228 (IC base=+0.175)

### FAVORITO_CONFIRMADO#BTC#60min
- **FILTRO** `py_entrada` < `0.55` → IC=-0.337 (n=96)

  - _Acción_: SKIP cuando `py_entrada` < 0.55
  - _Potencial_: sin este filtro IC_bueno=+0.088 (n=2574)

- **PATRÓN** `py_entrada` > `0.615` → IC=+0.174 (n=672)

  - _Acción_: Kelly boost +0.87€ cuando `py_entrada` > 0.615 (IC base=+0.073)

- **PATRÓN** `py_entrada` < `0.45` → IC=+0.123 (n=2343)

  - _Acción_: Kelly boost +0.62€ cuando `py_entrada` < 0.45 (IC base=+0.089)

### FAVORITO_CONFIRMADO#ETH#15min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.009 (n=171)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.171 (n=5971)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.86€ cuando `hora_utc` > 6.0 (IC base=+0.169)

- **PATRÓN** `hora_utc` < `8.0` → IC=+0.178 (n=2920)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.89€ cuando `hora_utc` < 8.0 (IC base=+0.169)

- **PATRÓN** `py_entrada` > `0.78` → IC=+0.379 (n=2004)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.78 (IC base=+0.169)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.199 (n=2871)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.99€ cuando `hora_utc` > 7.0 (IC base=+0.189)

- **PATRÓN** `py_entrada` < `0.275` → IC=+0.332 (n=1038)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.275 (IC base=+0.189)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.193 (n=3316)

  - _Acción_: Kelly boost +0.97€ cuando `libro_spread` < 0.01 (IC base=+0.189)

### FAVORITO_CONFIRMADO#ETH#60min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.137 (n=513)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.68€ cuando `hora_utc` > 18.0 (IC base=+0.132)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.137 (n=1029)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.69€ cuando `hora_utc` < 11.0 (IC base=+0.132)

- **PATRÓN** `py_entrada` > `0.65` → IC=+0.241 (n=701)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.65 (IC base=+0.132)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.141 (n=1236)

  - _Acción_: Kelly boost +0.70€ cuando `libro_spread` < 0.01 (IC base=+0.132)

- **PATRÓN** `libro_liquidez` > `4398.6513` → IC=+0.154 (n=157)

  - _Acción_: Kelly boost +0.77€ cuando `libro_liquidez` > 4398.6513 (IC base=+0.077)

### FAVORITO_CONFIRMADO#SOL#15min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.248 (n=1014)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.227)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.227 (n=2073)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 12.0 (IC base=+0.227)

- **PATRÓN** `py_entrada` > `0.83` → IC=+0.421 (n=1425)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.83 (IC base=+0.227)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.143 (n=1525)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.72€ cuando `hora_utc` > 7.0 (IC base=+0.142)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.152 (n=779)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.76€ cuando `hora_utc` < 7.0 (IC base=+0.142)

- **PATRÓN** `py_entrada` < `0.315` → IC=+0.295 (n=558)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.315 (IC base=+0.142)

### FAVORITO_CONFIRMADO#SOL#60min
- **FILTRO** `py_entrada` < `0.55` → IC=-0.306 (n=153)

  - _Acción_: SKIP cuando `py_entrada` < 0.55
  - _Potencial_: sin este filtro IC_bueno=+0.167 (n=512)

- **PATRÓN** `py_entrada` > `0.55` → IC=+0.167 (n=512)

  - _Acción_: Kelly boost +0.84€ cuando `py_entrada` > 0.55 (IC base=+0.058)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.142 (n=584)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.71€ cuando `hora_utc` > 17.0 (IC base=+0.126)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.137 (n=1128)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.69€ cuando `hora_utc` < 12.0 (IC base=+0.126)

- **PATRÓN** `py_entrada` < `0.325` → IC=+0.256 (n=531)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.325 (IC base=+0.126)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION
- **FILTRO** `hora_utc` > `10.0` → IC=-0.295 (n=76)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 10.0
  - _Potencial_: sin este filtro IC_bueno=-0.237 (n=158)

- **FILTRO** `libro_liquidez` < `8957.4571` → IC=-0.263 (n=175)

  - _Acción_: SKIP cuando `libro_liquidez` < 8957.4571
  - _Potencial_: sin este filtro IC_bueno=-0.238 (n=59)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.195 (n=29091)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.98€ cuando `hora_utc` > 5.0 (IC base=+0.190)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.191 (n=18398)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.96€ cuando `hora_utc` < 11.0 (IC base=+0.190)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.216 (n=9376)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.190)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.336 (n=363)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.190)

- **PATRÓN** `libro_liquidez` > `5024.6381` → IC=+0.335 (n=258)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 5024.6381 (IC base=+0.190)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BNB#15min
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.160 (n=6636)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.80€ cuando `hora_utc` > 5.0 (IC base=+0.155)

- **PATRÓN** `py_entrada` < `0.75` → IC=+0.171 (n=6587)

  - _Acción_: Kelly boost +0.85€ cuando `py_entrada` < 0.75 (IC base=+0.155)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BTC#15min
- **FILTRO** `hora_utc` > `11.0` → IC=-0.380 (n=23)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 11.0
  - _Potencial_: sin este filtro IC_bueno=-0.247 (n=89)

- **FILTRO** `py_entrada` > `0.805` → IC=-0.417 (n=22)

  - _Acción_: SKIP cuando `py_entrada` > 0.805
  - _Potencial_: sin este filtro IC_bueno=-0.239 (n=90)

- **FILTRO** `libro_liquidez` < `9614.35` → IC=-0.328 (n=56)

  - _Acción_: SKIP cuando `libro_liquidez` < 9614.35
  - _Potencial_: sin este filtro IC_bueno=-0.224 (n=56)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.208 (n=4175)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.203)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.205 (n=2791)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.203)

- **PATRÓN** `py_entrada` > `0.72` → IC=+0.246 (n=1948)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.72 (IC base=+0.203)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#DOGE#15min
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.180 (n=6425)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.90€ cuando `hora_utc` > 5.0 (IC base=+0.172)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.173 (n=5436)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.86€ cuando `hora_utc` < 15.0 (IC base=+0.172)

- **PATRÓN** `py_entrada` < `0.73` → IC=+0.175 (n=6551)

  - _Acción_: Kelly boost +0.88€ cuando `py_entrada` < 0.73 (IC base=+0.172)

- **PATRÓN** `py_entrada` > `0.71` → IC=+0.181 (n=5082)

  - _Acción_: Kelly boost +0.91€ cuando `py_entrada` > 0.71 (IC base=+0.172)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#ETH#15min
- **PATRÓN** `hora_utc` > `6.0` → IC=+0.256 (n=5075)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.252)

- **PATRÓN** `hora_utc` < `8.0` → IC=+0.254 (n=2467)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 8.0 (IC base=+0.252)

- **PATRÓN** `py_entrada` > `0.8` → IC=+0.364 (n=1736)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.8 (IC base=+0.252)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.306 (n=60)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.252)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#SOL#15min
- **FILTRO** `hora_utc` < `18.0` → IC=-0.217 (n=58)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 18.0
  - _Potencial_: sin este filtro IC_bueno=-0.182 (n=20)

- **FILTRO** `hora_utc` > `12.0` → IC=-0.250 (n=38)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 12.0
  - _Potencial_: sin este filtro IC_bueno=-0.167 (n=40)

- **FILTRO** `py_entrada` > `0.755` → IC=-0.267 (n=58)

  - _Acción_: SKIP cuando `py_entrada` > 0.755
  - _Potencial_: sin este filtro IC_bueno=-0.045 (n=20)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#XRP#15min
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.186 (n=6276)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.93€ cuando `hora_utc` > 5.0 (IC base=+0.183)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.189 (n=3995)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.94€ cuando `hora_utc` < 11.0 (IC base=+0.183)

- **PATRÓN** `py_entrada` > `0.73` → IC=+0.197 (n=2015)

  - _Acción_: Kelly boost +0.99€ cuando `py_entrada` > 0.73 (IC base=+0.183)

### FAVORITO_CONFIRMADO_15MIN_EXTREMO
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.429 (n=1090)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.425)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.425 (n=1083)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 17.0 (IC base=+0.425)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.438 (n=1098)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.425)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.430 (n=1149)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.425)

- **PATRÓN** `libro_liquidez` > `14027.0561` → IC=+0.452 (n=353)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 14027.0561 (IC base=+0.425)

### FAVORITO_CONFIRMADO_15MIN_EXTREMO#BTC#15min
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.440 (n=477)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.439)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.442 (n=467)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 17.0 (IC base=+0.439)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.450 (n=501)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.439)

- **PATRÓN** `libro_liquidez` > `15188.1532` → IC=+0.448 (n=303)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 15188.1532 (IC base=+0.439)

### FAVORITO_CONFIRMADO_15MIN_EXTREMO#ETH#15min
- **PATRÓN** `hora_utc` > `6.0` → IC=+0.428 (n=402)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.421)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.423 (n=399)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 17.0 (IC base=+0.421)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.430 (n=401)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.421)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.426 (n=455)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.421)

- **PATRÓN** `libro_liquidez` > `4833.5247` → IC=+0.425 (n=132)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 4833.5247 (IC base=+0.421)

### FAVORITO_CONFIRMADO_15MIN_EXTREMO#SOL#15min
- **PATRÓN** `hora_utc` > `7.0` → IC=+0.413 (n=183)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 7.0 (IC base=+0.402)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.399 (n=176)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.402)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.419 (n=184)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.402)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION
- **FILTRO** `hora_utc` > `14.0` → IC=-0.324 (n=15)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 14.0
  - _Potencial_: sin este filtro IC_bueno=-0.250 (n=38)

- **FILTRO** `py_entrada` > `0.765` → IC=-0.306 (n=34)

  - _Acción_: SKIP cuando `py_entrada` > 0.765
  - _Potencial_: sin este filtro IC_bueno=-0.214 (n=19)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.333 (n=16)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.244 (n=37)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.207 (n=37953)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.199)

- **PATRÓN** `py_entrada` > `0.75` → IC=+0.237 (n=37088)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.75 (IC base=+0.199)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB#5min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.183 (n=5680)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 18.0 (IC base=+0.175)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.176 (n=12187)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.88€ cuando `hora_utc` < 12.0 (IC base=+0.175)

- **PATRÓN** `py_entrada` > `0.71` → IC=+0.185 (n=17577)

  - _Acción_: Kelly boost +0.92€ cuando `py_entrada` > 0.71 (IC base=+0.175)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BTC#5min
- **PATRÓN** `hora_utc` > `6.0` → IC=+0.226 (n=15810)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.223)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.277 (n=6603)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.223)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#DOGE#5min
- **PATRÓN** `hora_utc` > `17.0` → IC=+0.191 (n=6507)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.95€ cuando `hora_utc` > 17.0 (IC base=+0.180)

- **PATRÓN** `py_entrada` > `0.72` → IC=+0.196 (n=13382)

  - _Acción_: Kelly boost +0.98€ cuando `py_entrada` > 0.72 (IC base=+0.180)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#ETH#5min
- **FILTRO** `py_entrada` < `0.855` → IC=-0.357 (n=19)

  - _Acción_: SKIP cuando `py_entrada` < 0.855
  - _Potencial_: sin este filtro IC_bueno=-0.167 (n=7)

- **PATRÓN** `hora_utc` > `18.0` → IC=+0.228 (n=5316)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.218)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.222 (n=6128)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.218)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.260 (n=6406)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.218)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#SOL#5min
- **FILTRO** `py_entrada` < `0.775` → IC=-0.206 (n=15)

  - _Acción_: SKIP cuando `py_entrada` < 0.775
  - _Potencial_: sin este filtro IC_bueno=-0.167 (n=10)

- **FILTRO** `libro_liquidez` < `3197.0694` → IC=-0.278 (n=16)

  - _Acción_: SKIP cuando `libro_liquidez` < 3197.0694
  - _Potencial_: sin este filtro IC_bueno=-0.045 (n=9)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.214 (n=6257)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.206)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.253 (n=6717)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.206)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#XRP#5min
- **PATRÓN** `hora_utc` > `17.0` → IC=+0.203 (n=6326)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.196)

- **PATRÓN** `hora_utc` < `5.0` → IC=+0.198 (n=5438)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.99€ cuando `hora_utc` < 5.0 (IC base=+0.196)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.238 (n=7786)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.196)

### FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA
- **PATRÓN** `py_entrada` < `0.38` → IC=+0.196 (n=13556)

  - _Acción_: Kelly boost +0.98€ cuando `py_entrada` < 0.38 (IC base=+0.117)

- **PATRÓN** `restante_min` > `4.96` → IC=+0.139 (n=15051)

  - _Acción_: Kelly boost +0.69€ cuando `restante_min` > 4.96 (IC base=+0.117)

- **PATRÓN** `lag_apertura_s` < `3.3` → IC=+0.139 (n=16756)

  - _Acción_: Kelly boost +0.69€ cuando `lag_apertura_s` < 3.3 (IC base=+0.117)

### FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#DOGE#5min
- **PATRÓN** `py_entrada` < `0.38` → IC=+0.197 (n=6573)

  - _Acción_: Kelly boost +0.99€ cuando `py_entrada` < 0.38 (IC base=+0.118)

- **PATRÓN** `restante_min` > `4.96` → IC=+0.143 (n=6856)

  - _Acción_: Kelly boost +0.71€ cuando `restante_min` > 4.96 (IC base=+0.118)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.126 (n=8467)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.63€ cuando `hora_utc` < 7.0 (IC base=+0.118)

- **PATRÓN** `lag_apertura_s` < `3.69` → IC=+0.142 (n=8340)

  - _Acción_: Kelly boost +0.71€ cuando `lag_apertura_s` < 3.69 (IC base=+0.118)

### FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#XRP#5min
- **PATRÓN** `py_entrada` < `0.38` → IC=+0.196 (n=6983)

  - _Acción_: Kelly boost +0.98€ cuando `py_entrada` < 0.38 (IC base=+0.116)

- **PATRÓN** `restante_min` > `4.95` → IC=+0.136 (n=9054)

  - _Acción_: Kelly boost +0.68€ cuando `restante_min` > 4.95 (IC base=+0.116)

- **PATRÓN** `lag_apertura_s` < `2.85` → IC=+0.136 (n=8417)

  - _Acción_: Kelly boost +0.68€ cuando `lag_apertura_s` < 2.85 (IC base=+0.116)

### FAVORITO_CONFIRMADO_60MIN_ALTACONVICCION
- **PATRÓN** `hora_utc` > `11.0` → IC=+0.307 (n=1464)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 11.0 (IC base=+0.294)

- **PATRÓN** `py_entrada` > `0.815` → IC=+0.390 (n=749)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.815 (IC base=+0.294)

- **PATRÓN** `libro_liquidez` > `4014.7683` → IC=+0.295 (n=924)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 4014.7683 (IC base=+0.294)

### FAVORITO_CONFIRMADO_60MIN_ALTACONVICCION#BTC#60min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.302 (n=311)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.283)

- **PATRÓN** `py_entrada` > `0.815` → IC=+0.370 (n=322)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.815 (IC base=+0.283)

- **PATRÓN** `libro_liquidez` > `3967.4956` → IC=+0.294 (n=933)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3967.4956 (IC base=+0.283)

### FAVORITO_CONFIRMADO_60MIN_ALTACONVICCION#ETH#60min
- **PATRÓN** `hora_utc` > `11.0` → IC=+0.317 (n=714)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 11.0 (IC base=+0.297)

- **PATRÓN** `hora_utc` < `18.0` → IC=+0.301 (n=1037)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 18.0 (IC base=+0.297)

- **PATRÓN** `py_entrada` > `0.815` → IC=+0.395 (n=359)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.815 (IC base=+0.297)

- **PATRÓN** `libro_liquidez` > `1486.6908` → IC=+0.307 (n=999)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1486.6908 (IC base=+0.297)

### FAVORITO_CONFIRMADO_60MIN_ALTACONVICCION#SOL#60min
- **PATRÓN** `hora_utc` < `16.0` → IC=+0.369 (n=97)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 16.0 (IC base=+0.347)

- **PATRÓN** `py_entrada` > `0.745` → IC=+0.393 (n=110)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.745 (IC base=+0.347)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.384 (n=41)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.347)

- **PATRÓN** `libro_liquidez` > `745.0217` → IC=+0.378 (n=96)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 745.0217 (IC base=+0.347)

### FAVORITO_CONFIRMADO_60MIN_EXTREMO
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.441 (n=998)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.438)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.444 (n=959)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.438)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.438 (n=1166)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.438)

### FAVORITO_CONFIRMADO_60MIN_EXTREMO#BTC#60min
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.440 (n=464)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.435)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.439 (n=326)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.435)

- **PATRÓN** `py_entrada` < `0.935` → IC=+0.434 (n=482)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.935 (IC base=+0.435)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.439 (n=476)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.435)

- **PATRÓN** `libro_liquidez` > `5550.9682` → IC=+0.437 (n=204)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 5550.9682 (IC base=+0.435)

### FAVORITO_CONFIRMADO_60MIN_EXTREMO#ETH#60min
- **PATRÓN** `hora_utc` > `11.0` → IC=+0.448 (n=324)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 11.0 (IC base=+0.441)

- **PATRÓN** `py_entrada` > `0.91` → IC=+0.444 (n=479)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.91 (IC base=+0.441)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.441 (n=558)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.441)

- **PATRÓN** `libro_liquidez` > `1961.5764` → IC=+0.441 (n=303)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1961.5764 (IC base=+0.441)

### FAVORITO_CONFIRMADO_60MIN_EXTREMO#SOL#60min
- **PATRÓN** `hora_utc` > `11.0` → IC=+0.421 (n=36)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 11.0 (IC base=+0.407)

- **PATRÓN** `hora_utc` < `13.0` → IC=+0.397 (n=27)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 13.0 (IC base=+0.407)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.447 (n=36)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.407)

### FAVORITO_CONFIRMADO_SOL_ALTACONVICCION
- **FILTRO** `hora_utc` < `5.0` → IC=-0.306 (n=34)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 5.0
  - _Potencial_: sin este filtro IC_bueno=-0.176 (n=174)

- **FILTRO** `py_entrada` > `0.745` → IC=-0.365 (n=50)

  - _Acción_: SKIP cuando `py_entrada` > 0.745
  - _Potencial_: sin este filtro IC_bueno=-0.144 (n=158)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.302 (n=225)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.255)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.272 (n=497)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.255)

- **PATRÓN** `libro_liquidez` > `1362.2836` → IC=+0.286 (n=391)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1362.2836 (IC base=+0.255)

### FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#SOL#15min
- **FILTRO** `hora_utc` < `5.0` → IC=-0.306 (n=34)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 5.0
  - _Potencial_: sin este filtro IC_bueno=-0.176 (n=174)

- **FILTRO** `py_entrada` > `0.745` → IC=-0.365 (n=50)

  - _Acción_: SKIP cuando `py_entrada` > 0.745
  - _Potencial_: sin este filtro IC_bueno=-0.144 (n=158)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.302 (n=225)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.255)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.272 (n=497)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.255)

- **PATRÓN** `libro_liquidez` > `1362.2836` → IC=+0.286 (n=391)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1362.2836 (IC base=+0.255)

### GBM_LATE_15M
- **PATRÓN** `drift_60min` |x|≤ `0.5121` → IC=+0.139 (n=21854)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.70€ cuando `drift_60min` |x|≤ 0.5121 (IC base=+0.124)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.128 (n=22108)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.64€ cuando `hora_utc` > 6.0 (IC base=+0.124)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.127 (n=15207)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.63€ cuando `hora_utc` < 12.0 (IC base=+0.124)

- **PATRÓN** `ibs_20min` > `0.972` → IC=+0.246 (n=7286)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.972 (IC base=+0.124)

- **PATRÓN** `dist_vwap_pct` > `0.8884` → IC=+0.287 (n=1183)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.8884 (IC base=+0.124)

- **PATRÓN** `sigma_ewma_delta_pct` > `3.459` → IC=+0.189 (n=10974)

  - _Acción_: Kelly boost +0.94€ cuando `sigma_ewma_delta_pct` > 3.459 (IC base=+0.124)

- **PATRÓN** `volumen_regimen` > `0.6895` → IC=+0.264 (n=5989)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6895 (IC base=+0.124)

- **PATRÓN** `volumen_pendiente_norm` > `0.3059` → IC=+0.254 (n=2269)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3059 (IC base=+0.124)

- **PATRÓN** `volumen_spike_ratio` > `2.7676` → IC=+0.234 (n=5294)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7676 (IC base=+0.124)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.140 (n=10385)

  - _Acción_: Kelly boost +0.70€ cuando `libro_spread` < 0.01 (IC base=+0.124)

- **PATRÓN** `libro_liquidez` > `5183.0343` → IC=+0.147 (n=7285)

  - _Acción_: Kelly boost +0.74€ cuando `libro_liquidez` > 5183.0343 (IC base=+0.124)

- **PATRÓN** `sigma_h` < `0.0067` → IC=+0.122 (n=13841)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.61€ cuando `sigma_h` < 0.0067 (IC base=+0.087)

- **PATRÓN** `ibs_20min` < `0.564` → IC=+0.144 (n=27665)

  - _Acción_: Kelly boost +0.72€ cuando `ibs_20min` < 0.564 (IC base=+0.087)

- **PATRÓN** `dist_vwap_pct` > `0.6854` → IC=+0.194 (n=1856)

  - _Acción_: Kelly boost +0.97€ cuando `dist_vwap_pct` > 0.6854 (IC base=+0.087)

- **PATRÓN** `volumen_regimen` < `0.6898` → IC=+0.199 (n=5082)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6898 (IC base=+0.087)

- **PATRÓN** `volumen_pendiente_norm` > `0.2979` → IC=+0.232 (n=2812)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2979 (IC base=+0.087)

- **PATRÓN** `volumen_spike_ratio` > `2.3005` → IC=+0.214 (n=8901)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.3005 (IC base=+0.087)

- **PATRÓN** `ballena_activa_n` < `100.0` → IC=+0.227 (n=19629)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 100.0 (IC base=+0.087)

### GBM_LATE_15M#BNB#15min
- **PATRÓN** `sigma_h` > `0.0085` → IC=+0.231 (n=3100)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0085 (IC base=+0.209)

- **PATRÓN** `drift_60min` |x|≤ `0.3066` → IC=+0.211 (n=4091)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.3066 (IC base=+0.209)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.220 (n=2269)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.209)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.212 (n=3111)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.209)

- **PATRÓN** `ibs_20min` > `0.981` → IC=+0.271 (n=2110)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.981 (IC base=+0.209)

- **PATRÓN** `sigma_ewma_delta_pct` > `4.433` → IC=+0.272 (n=2074)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 4.433 (IC base=+0.209)

- **PATRÓN** `volumen_pendiente_norm` > `0.2351` → IC=+0.255 (n=811)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2351 (IC base=+0.209)

- **PATRÓN** `volumen_spike_ratio` > `2.2977` → IC=+0.220 (n=2029)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2977 (IC base=+0.209)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.220 (n=4694)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.209)

- **PATRÓN** `libro_liquidez` > `2060.3538` → IC=+0.215 (n=1550)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2060.3538 (IC base=+0.209)

- **PATRÓN** `sigma_h` < `0.0083` → IC=+0.238 (n=2827)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0083 (IC base=+0.237)

- **PATRÓN** `sigma_h` > `0.0066` → IC=+0.239 (n=3781)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0066 (IC base=+0.237)

- **PATRÓN** `drift_60min` |x|≤ `0.0976` → IC=+0.269 (n=1411)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0976 (IC base=+0.237)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.240 (n=4409)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.237)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.241 (n=1945)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.237)

- **PATRÓN** `ibs_20min` < `0.0859` → IC=+0.272 (n=1411)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0859 (IC base=+0.237)

- **PATRÓN** `sigma_ewma_delta_pct` < `1.939` → IC=+0.241 (n=4348)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 1.939 (IC base=+0.237)

- **PATRÓN** `volumen_pendiente_norm` < `0.0733` → IC=+0.239 (n=3674)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0733 (IC base=+0.237)

- **PATRÓN** `volumen_pendiente_norm` > `0.2915` → IC=+0.254 (n=572)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2915 (IC base=+0.237)

- **PATRÓN** `volumen_spike_ratio` > `1.8647` → IC=+0.242 (n=2707)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8647 (IC base=+0.237)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.241 (n=4416)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.237)

### GBM_LATE_15M#BTC#15min
- **PATRÓN** `sigma_h` < `0.0038` → IC=+0.231 (n=1765)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0038 (IC base=+0.219)

- **PATRÓN** `sigma_h` > `0.0071` → IC=+0.219 (n=1337)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0071 (IC base=+0.219)

- **PATRÓN** `drift_60min` |x|≤ `0.1187` → IC=+0.243 (n=1759)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1187 (IC base=+0.219)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.230 (n=4189)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.219)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.219 (n=2860)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 12.0 (IC base=+0.219)

- **PATRÓN** `ibs_20min` > `0.8835` → IC=+0.245 (n=1333)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8835 (IC base=+0.219)

- **PATRÓN** `dist_vwap_pct` > `0.7656` → IC=+0.227 (n=683)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7656 (IC base=+0.219)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.665` → IC=+0.261 (n=562)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 10.665 (IC base=+0.219)

- **PATRÓN** `volumen_regimen` > `0.6936` → IC=+0.226 (n=3572)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6936 (IC base=+0.219)

- **PATRÓN** `volumen_pendiente_norm` > `0.2784` → IC=+0.260 (n=551)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2784 (IC base=+0.219)

- **PATRÓN** `volumen_spike_ratio` > `2.4518` → IC=+0.239 (n=1317)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.4518 (IC base=+0.219)

- **PATRÓN** `sigma_h` < `0.0062` → IC=+0.159 (n=3831)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.79€ cuando `sigma_h` < 0.0062 (IC base=+0.137)

- **PATRÓN** `drift_60min` |x|≤ `0.0853` → IC=+0.160 (n=1451)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.80€ cuando `drift_60min` |x|≤ 0.0853 (IC base=+0.137)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.151 (n=1627)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.76€ cuando `hora_utc` > 17.0 (IC base=+0.137)

- **PATRÓN** `ibs_20min` < `0.3629` → IC=+0.201 (n=2902)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3629 (IC base=+0.137)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.574` → IC=+0.145 (n=679)

  - _Acción_: Kelly boost +0.72€ cuando `sigma_ewma_delta_pct` > 10.574 (IC base=+0.137)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.943` → IC=+0.141 (n=4015)

  - _Acción_: Kelly boost +0.71€ cuando `sigma_ewma_delta_pct` < 3.943 (IC base=+0.137)

- **PATRÓN** `volumen_regimen` < `0.6244` → IC=+0.160 (n=1452)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_regimen` < 0.6244 (IC base=+0.137)

- **PATRÓN** `volumen_pendiente_norm` > `0.0983` → IC=+0.160 (n=1572)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_pendiente_norm` > 0.0983 (IC base=+0.137)

- **PATRÓN** `volumen_spike_ratio` < `2.4609` → IC=+0.143 (n=4221)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_spike_ratio` < 2.4609 (IC base=+0.137)

- **PATRÓN** `volumen_spike_ratio` > `1.7985` → IC=+0.139 (n=2814)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_spike_ratio` > 1.7985 (IC base=+0.137)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.137 (n=5637)

  - _Acción_: Kelly boost +0.68€ cuando `libro_spread` < 0.01 (IC base=+0.137)

- **PATRÓN** `ballena_activa_n` < `165.0` → IC=+0.183 (n=1390)

  - _Acción_: Kelly boost +0.92€ cuando `ballena_activa_n` < 165.0 (IC base=+0.137)

### GBM_LATE_15M#DOGE#15min
- **PATRÓN** `sigma_h` > `0.0119` → IC=+0.213 (n=2229)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0119 (IC base=+0.195)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.203 (n=5172)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.195)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.252 (n=1908)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.195)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.886` → IC=+0.277 (n=1094)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.886 (IC base=+0.195)

- **PATRÓN** `volumen_pendiente_norm` > `0.352` → IC=+0.228 (n=641)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.352 (IC base=+0.195)

- **PATRÓN** `volumen_spike_ratio` > `2.7499` → IC=+0.211 (n=2181)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7499 (IC base=+0.195)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.198 (n=5621)

  - _Acción_: Kelly boost +0.99€ cuando `libro_spread` < 0.04 (IC base=+0.195)

- **PATRÓN** `libro_liquidez` > `1900.1556` → IC=+0.203 (n=2227)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1900.1556 (IC base=+0.195)

- **PATRÓN** `sigma_h` < `0.0083` → IC=+0.227 (n=2039)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0083 (IC base=+0.219)

- **PATRÓN** `sigma_h` > `0.0075` → IC=+0.220 (n=4620)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0075 (IC base=+0.219)

- **PATRÓN** `drift_60min` |x|≤ `0.1853` → IC=+0.231 (n=2031)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1853 (IC base=+0.219)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.240 (n=1740)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.219)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.225 (n=2105)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.219)

- **PATRÓN** `ibs_20min` < `0.0558` → IC=+0.266 (n=1539)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0558 (IC base=+0.219)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.584` → IC=+0.267 (n=492)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.584 (IC base=+0.219)

- **PATRÓN** `volumen_pendiente_norm` > `0.3457` → IC=+0.250 (n=674)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3457 (IC base=+0.219)

- **PATRÓN** `volumen_spike_ratio` > `3.3121` → IC=+0.240 (n=1490)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 3.3121 (IC base=+0.219)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.224 (n=2045)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.219)

- **PATRÓN** `libro_liquidez` > `1991.0984` → IC=+0.223 (n=1539)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1991.0984 (IC base=+0.219)

### GBM_LATE_15M#ETH#15min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.174 (n=302)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.072 (n=5923)

- **PATRÓN** `sigma_h` < `0.0041` → IC=+0.138 (n=808)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.69€ cuando `sigma_h` < 0.0041 (IC base=+0.071)

- **PATRÓN** `ibs_20min` > `0.9377` → IC=+0.246 (n=806)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9377 (IC base=+0.071)

- **PATRÓN** `dist_vwap_pct` > `0.1637` → IC=+0.352 (n=552)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1637 (IC base=+0.071)

- **PATRÓN** `dist_vwap_pct` < `0.3808` → IC=+0.346 (n=957)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.3808 (IC base=+0.071)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.174` → IC=+0.217 (n=1777)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.174 (IC base=+0.071)

- **PATRÓN** `volumen_regimen` < `0.863` → IC=+0.346 (n=665)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.863 (IC base=+0.071)

- **PATRÓN** `volumen_regimen` > `1.0896` → IC=+0.363 (n=452)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0896 (IC base=+0.071)

- **PATRÓN** `volumen_pendiente_norm` < `0.1678` → IC=+0.346 (n=817)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1678 (IC base=+0.071)

- **PATRÓN** `volumen_pendiente_norm` > `0.3037` → IC=+0.361 (n=272)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3037 (IC base=+0.071)

- **PATRÓN** `volumen_spike_ratio` < `1.4229` → IC=+0.365 (n=325)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4229 (IC base=+0.071)

- **PATRÓN** `volumen_spike_ratio` > `2.2962` → IC=+0.356 (n=442)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2962 (IC base=+0.071)

- **PATRÓN** `ballena_activa_n` < `144.0` → IC=+0.352 (n=987)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 144.0 (IC base=+0.071)

- **PATRÓN** `ibs_20min` < `0.0876` → IC=+0.186 (n=1557)

  - _Acción_: Kelly boost +0.93€ cuando `ibs_20min` < 0.0876 (IC base=+0.060)

- **PATRÓN** `dist_vwap_pct` > `0.3721` → IC=+0.162 (n=753)

  - _Acción_: Kelly boost +0.81€ cuando `dist_vwap_pct` > 0.3721 (IC base=+0.060)

- **PATRÓN** `volumen_regimen` < `0.8209` → IC=+0.164 (n=2039)

  - _Acción_: Kelly boost +0.82€ cuando `volumen_regimen` < 0.8209 (IC base=+0.060)

- **PATRÓN** `volumen_regimen` > `0.6669` → IC=+0.156 (n=2732)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_regimen` > 0.6669 (IC base=+0.060)

- **PATRÓN** `volumen_pendiente_norm` > `0.2782` → IC=+0.201 (n=386)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2782 (IC base=+0.060)

- **PATRÓN** `volumen_spike_ratio` > `2.1466` → IC=+0.171 (n=1337)

  - _Acción_: Kelly boost +0.86€ cuando `volumen_spike_ratio` > 2.1466 (IC base=+0.060)

### GBM_LATE_15M#SOL#15min
- **FILTRO** `hora_utc` < `17.0` → IC=-0.178 (n=169)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 17.0
  - _Potencial_: sin este filtro IC_bueno=+0.059 (n=962)

- **FILTRO** `ibs_20min` > `0.1905` → IC=-0.125 (n=5815)

  - _Acción_: SKIP cuando `ibs_20min` > 0.1905
  - _Potencial_: sin este filtro IC_bueno=+0.160 (n=2872)

- **FILTRO** `sigma_ewma_delta_pct` > `8.351` → IC=-0.229 (n=941)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 8.351
  - _Potencial_: sin este filtro IC_bueno=-0.006 (n=7746)

- **PATRÓN** `ibs_20min` > `0.75` → IC=+0.181 (n=387)

  - _Acción_: Kelly boost +0.91€ cuando `ibs_20min` > 0.75 (IC base=+0.023)

- **PATRÓN** `dist_vwap_pct` > `0.9803` → IC=+0.280 (n=107)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.9803 (IC base=+0.023)

- **PATRÓN** `dist_vwap_pct` < `1.3395` → IC=+0.261 (n=396)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 1.3395 (IC base=+0.023)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.673` → IC=+0.172 (n=178)

  - _Acción_: Kelly boost +0.86€ cuando `sigma_ewma_delta_pct` > 6.673 (IC base=+0.023)

- **PATRÓN** `volumen_regimen` > `1.0024` → IC=+0.315 (n=117)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0024 (IC base=+0.023)

- **PATRÓN** `volumen_pendiente_norm` < `0.1622` → IC=+0.271 (n=383)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1622 (IC base=+0.023)

- **PATRÓN** `volumen_spike_ratio` < `1.7847` → IC=+0.276 (n=230)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.7847 (IC base=+0.023)

- **PATRÓN** `volumen_spike_ratio` > `1.5438` → IC=+0.258 (n=308)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5438 (IC base=+0.023)

- **PATRÓN** `ibs_20min` < `0.1905` → IC=+0.160 (n=2872)

  - _Acción_: Kelly boost +0.80€ cuando `ibs_20min` < 0.1905 (IC base=-0.031)

- **PATRÓN** `dist_vwap_pct` > `0.8369` → IC=+0.306 (n=168)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.8369 (IC base=-0.031)

- **PATRÓN** `dist_vwap_pct` < `0.3275` → IC=+0.292 (n=1419)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.3275 (IC base=-0.031)

- **PATRÓN** `volumen_regimen` < `0.6932` → IC=+0.309 (n=584)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6932 (IC base=-0.031)

- **PATRÓN** `volumen_pendiente_norm` > `0.0789` → IC=+0.323 (n=603)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0789 (IC base=-0.031)

- **PATRÓN** `volumen_spike_ratio` < `1.8106` → IC=+0.313 (n=837)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.8106 (IC base=-0.031)

- **PATRÓN** `volumen_spike_ratio` > `1.5308` → IC=+0.301 (n=1121)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5308 (IC base=-0.031)

### GBM_LATE_15M#XRP#15min
- **FILTRO** `libro_spread` > `0.03` → IC=-0.179 (n=1511)

  - _Acción_: SKIP cuando `libro_spread` > 0.03
  - _Potencial_: sin este filtro IC_bueno=-0.024 (n=5194)

- **FILTRO** `ibs_20min` > `0.7178` → IC=-0.187 (n=2350)

  - _Acción_: SKIP cuando `ibs_20min` > 0.7178
  - _Potencial_: sin este filtro IC_bueno=+0.073 (n=7053)

- **PATRÓN** `ibs_20min` > `0.79` → IC=+0.146 (n=2287)

  - _Acción_: Kelly boost +0.73€ cuando `ibs_20min` > 0.79 (IC base=-0.059)

- **PATRÓN** `dist_vwap_pct` > `0.4574` → IC=+0.336 (n=466)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.4574 (IC base=-0.059)

- **PATRÓN** `volumen_regimen` > `0.7043` → IC=+0.309 (n=1210)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.7043 (IC base=-0.059)

- **PATRÓN** `volumen_pendiente_norm` > `0.3091` → IC=+0.320 (n=176)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3091 (IC base=-0.059)

- **PATRÓN** `volumen_spike_ratio` > `1.9063` → IC=+0.304 (n=885)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.9063 (IC base=-0.059)

- **PATRÓN** `dist_vwap_pct` > `1.1098` → IC=+0.292 (n=325)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.1098 (IC base=+0.008)

- **PATRÓN** `volumen_regimen` < `0.6346` → IC=+0.273 (n=938)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6346 (IC base=+0.008)

- **PATRÓN** `volumen_regimen` > `1.209` → IC=+0.279 (n=938)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.209 (IC base=+0.008)

- **PATRÓN** `volumen_pendiente_norm` > `0.242` → IC=+0.282 (n=512)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.242 (IC base=+0.008)

- **PATRÓN** `volumen_spike_ratio` > `1.8565` → IC=+0.265 (n=1788)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8565 (IC base=+0.008)

### GBM_LATE_15M_ESPACIO_ATR
- **PATRÓN** `sigma_h` > `0.0113` → IC=+0.186 (n=9599)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.93€ cuando `sigma_h` > 0.0113 (IC base=+0.088)

- **PATRÓN** `ibs_20min` > `0.8664` → IC=+0.284 (n=13033)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8664 (IC base=+0.088)

- **PATRÓN** `dist_vwap_pct` > `1.0085` → IC=+0.304 (n=1979)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.0085 (IC base=+0.088)

- **PATRÓN** `sigma_ewma_delta_pct` > `3.445` → IC=+0.168 (n=12974)

  - _Acción_: Kelly boost +0.84€ cuando `sigma_ewma_delta_pct` > 3.445 (IC base=+0.088)

- **PATRÓN** `volumen_regimen` > `0.69` → IC=+0.279 (n=9661)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.69 (IC base=+0.088)

- **PATRÓN** `volumen_pendiente_norm` > `0.2964` → IC=+0.298 (n=2416)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2964 (IC base=+0.088)

- **PATRÓN** `volumen_spike_ratio` > `2.6842` → IC=+0.290 (n=5592)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6842 (IC base=+0.088)

- **PATRÓN** `ballena_activa_n` < `89.0` → IC=+0.309 (n=16449)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 89.0 (IC base=+0.088)

- **PATRÓN** `sigma_h` > `0.0073` → IC=+0.135 (n=18661)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.67€ cuando `sigma_h` > 0.0073 (IC base=+0.089)

- **PATRÓN** `ibs_20min` < `0.5152` → IC=+0.174 (n=24637)

  - _Acción_: Kelly boost +0.87€ cuando `ibs_20min` < 0.5152 (IC base=+0.089)

- **PATRÓN** `volumen_regimen` < `0.6885` → IC=+0.280 (n=4254)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6885 (IC base=+0.089)

- **PATRÓN** `volumen_regimen` > `1.1852` → IC=+0.287 (n=3223)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.1852 (IC base=+0.089)

- **PATRÓN** `volumen_pendiente_norm` > `0.2975` → IC=+0.320 (n=2115)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2975 (IC base=+0.089)

- **PATRÓN** `volumen_spike_ratio` < `1.5846` → IC=+0.299 (n=6333)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5846 (IC base=+0.089)

- **PATRÓN** `volumen_spike_ratio` > `2.2947` → IC=+0.306 (n=6525)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2947 (IC base=+0.089)

- **PATRÓN** `ballena_activa_n` < `70.0` → IC=+0.311 (n=14394)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 70.0 (IC base=+0.089)

### GBM_LATE_15M_ESPACIO_ATR#BNB#15min
- **FILTRO** `ibs_20min` < `0.8274` → IC=-0.153 (n=5064)

  - _Acción_: SKIP cuando `ibs_20min` < 0.8274
  - _Potencial_: sin este filtro IC_bueno=+0.321 (n=2609)

- **FILTRO** `ibs_20min` > `0.6978` → IC=-0.245 (n=1756)

  - _Acción_: SKIP cuando `ibs_20min` > 0.6978
  - _Potencial_: sin este filtro IC_bueno=+0.064 (n=5276)

- **FILTRO** `sigma_ewma_delta_pct` > `4.051` → IC=-0.242 (n=1465)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 4.051
  - _Potencial_: sin este filtro IC_bueno=+0.047 (n=5567)

- **PATRÓN** `ibs_20min` > `0.8274` → IC=+0.321 (n=2609)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8274 (IC base=+0.008)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.149` → IC=+0.177 (n=2858)

  - _Acción_: Kelly boost +0.88€ cuando `sigma_ewma_delta_pct` > 2.149 (IC base=+0.008)

- **PATRÓN** `volumen_pendiente_norm` > `0.2317` → IC=+0.334 (n=492)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2317 (IC base=+0.008)

- **PATRÓN** `volumen_spike_ratio` < `1.449` → IC=+0.298 (n=805)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.449 (IC base=+0.008)

- **PATRÓN** `volumen_spike_ratio` > `2.2443` → IC=+0.319 (n=1094)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2443 (IC base=+0.008)

- **PATRÓN** `ibs_20min` < `0.1697` → IC=+0.171 (n=1759)

  - _Acción_: Kelly boost +0.86€ cuando `ibs_20min` < 0.1697 (IC base=-0.013)

- **PATRÓN** `volumen_pendiente_norm` < `0.0763` → IC=+0.387 (n=1410)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0763 (IC base=-0.013)

- **PATRÓN** `volumen_spike_ratio` < `1.4363` → IC=+0.401 (n=522)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4363 (IC base=-0.013)

### GBM_LATE_15M_ESPACIO_ATR#BTC#15min
- **PATRÓN** `dist_vwap_pct` > `0.1864` → IC=+0.229 (n=1156)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1864 (IC base=+0.011)

- **PATRÓN** `volumen_regimen` < `1.1937` → IC=+0.216 (n=2809)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.1937 (IC base=+0.011)

- **PATRÓN** `volumen_regimen` > `0.6906` → IC=+0.223 (n=2510)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6906 (IC base=+0.011)

- **PATRÓN** `volumen_pendiente_norm` < `0.0738` → IC=+0.217 (n=2571)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0738 (IC base=+0.011)

- **PATRÓN** `volumen_pendiente_norm` > `0.2748` → IC=+0.241 (n=377)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2748 (IC base=+0.011)

- **PATRÓN** `volumen_spike_ratio` < `1.4179` → IC=+0.235 (n=926)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4179 (IC base=+0.011)

- **PATRÓN** `volumen_spike_ratio` > `2.473` → IC=+0.222 (n=926)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.473 (IC base=+0.011)

- **PATRÓN** `ballena_activa_n` < `363.0` → IC=+0.233 (n=2779)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 363.0 (IC base=+0.011)

- **PATRÓN** `volumen_regimen` < `0.676` → IC=+0.251 (n=920)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.676 (IC base=+0.004)

- **PATRÓN** `volumen_regimen` > `1.0123` → IC=+0.266 (n=947)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0123 (IC base=+0.004)

- **PATRÓN** `volumen_pendiente_norm` > `0.2723` → IC=+0.284 (n=271)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2723 (IC base=+0.004)

- **PATRÓN** `volumen_spike_ratio` > `2.161` → IC=+0.268 (n=923)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.161 (IC base=+0.004)

- **PATRÓN** `ballena_activa_n` < `196.0` → IC=+0.272 (n=910)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 196.0 (IC base=+0.004)

### GBM_LATE_15M_ESPACIO_ATR#DOGE#15min
- **PATRÓN** `sigma_h` > `0.0099` → IC=+0.317 (n=2610)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0099 (IC base=+0.286)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.294 (n=3921)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.286)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.286 (n=3462)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.286)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.325 (n=2126)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.286)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.539` → IC=+0.306 (n=2676)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 2.539 (IC base=+0.286)

- **PATRÓN** `volumen_pendiente_norm` < `0.1315` → IC=+0.294 (n=3633)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1315 (IC base=+0.286)

- **PATRÓN** `volumen_pendiente_norm` > `0.2015` → IC=+0.288 (n=1060)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2015 (IC base=+0.286)

- **PATRÓN** `volumen_spike_ratio` > `1.6018` → IC=+0.291 (n=3811)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.6018 (IC base=+0.286)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.292 (n=4455)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.286)

- **PATRÓN** `libro_liquidez` > `1999.6584` → IC=+0.301 (n=1303)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1999.6584 (IC base=+0.286)

- **PATRÓN** `sigma_h` > `0.0079` → IC=+0.328 (n=3258)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0079 (IC base=+0.306)

- **PATRÓN** `drift_60min` |x|≤ `0.1898` → IC=+0.328 (n=1604)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1898 (IC base=+0.306)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.321 (n=1395)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.306)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.312 (n=1649)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.306)

- **PATRÓN** `ibs_20min` < `0.3989` → IC=+0.306 (n=3644)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3989 (IC base=+0.306)

- **PATRÓN** `ibs_20min` > `0.1611` → IC=+0.318 (n=2429)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.1611 (IC base=+0.306)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.943` → IC=+0.322 (n=409)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.943 (IC base=+0.306)

- **PATRÓN** `volumen_pendiente_norm` < `0.1997` → IC=+0.307 (n=3629)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1997 (IC base=+0.306)

- **PATRÓN** `volumen_pendiente_norm` > `0.3457` → IC=+0.314 (n=583)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3457 (IC base=+0.306)

- **PATRÓN** `volumen_spike_ratio` > `2.7581` → IC=+0.326 (n=1605)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7581 (IC base=+0.306)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.309 (n=1628)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.306)

- **PATRÓN** `libro_liquidez` > `1987.1062` → IC=+0.322 (n=1215)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1987.1062 (IC base=+0.306)

### GBM_LATE_15M_ESPACIO_ATR#ETH#15min
- **PATRÓN** `dist_vwap_pct` > `0.1642` → IC=+0.239 (n=1307)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1642 (IC base=+0.028)

- **PATRÓN** `dist_vwap_pct` < `0.3917` → IC=+0.231 (n=2722)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.3917 (IC base=+0.028)

- **PATRÓN** `volumen_regimen` < `1.1757` → IC=+0.233 (n=2694)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.1757 (IC base=+0.028)

- **PATRÓN** `volumen_regimen` > `0.6723` → IC=+0.232 (n=2406)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6723 (IC base=+0.028)

- **PATRÓN** `volumen_pendiente_norm` < `0.1634` → IC=+0.233 (n=2833)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1634 (IC base=+0.028)

- **PATRÓN** `volumen_pendiente_norm` > `0.2733` → IC=+0.244 (n=342)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2733 (IC base=+0.028)

- **PATRÓN** `volumen_spike_ratio` < `2.4657` → IC=+0.236 (n=2620)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.4657 (IC base=+0.028)

- **PATRÓN** `volumen_spike_ratio` > `1.5006` → IC=+0.233 (n=2341)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5006 (IC base=+0.028)

- **PATRÓN** `ballena_activa_n` < `120.0` → IC=+0.248 (n=2685)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 120.0 (IC base=+0.028)

- **PATRÓN** `ibs_20min` < `0.0904` → IC=+0.151 (n=1819)

  - _Acción_: Kelly boost +0.75€ cuando `ibs_20min` < 0.0904 (IC base=+0.015)

- **PATRÓN** `volumen_regimen` < `1.1719` → IC=+0.261 (n=1984)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.1719 (IC base=+0.015)

- **PATRÓN** `volumen_regimen` > `0.6049` → IC=+0.258 (n=1983)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6049 (IC base=+0.015)

- **PATRÓN** `volumen_pendiente_norm` > `0.2312` → IC=+0.278 (n=350)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2312 (IC base=+0.015)

- **PATRÓN** `volumen_spike_ratio` < `1.7954` → IC=+0.281 (n=1277)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.7954 (IC base=+0.015)

- **PATRÓN** `ballena_activa_n` < `99.0` → IC=+0.284 (n=1710)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 99.0 (IC base=+0.015)

### GBM_LATE_15M_ESPACIO_ATR#SOL#15min
- **FILTRO** `ibs_20min` < `0.7551` → IC=-0.245 (n=2953)

  - _Acción_: SKIP cuando `ibs_20min` < 0.7551
  - _Potencial_: sin este filtro IC_bueno=+0.318 (n=2958)

- **FILTRO** `ibs_20min` > `0.6` → IC=-0.235 (n=1367)

  - _Acción_: SKIP cuando `ibs_20min` > 0.6
  - _Potencial_: sin este filtro IC_bueno=+0.169 (n=4208)

- **FILTRO** `sigma_ewma_delta_pct` > `8.218` → IC=-0.256 (n=638)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 8.218
  - _Potencial_: sin este filtro IC_bueno=+0.112 (n=4937)

- **PATRÓN** `ibs_20min` > `0.7551` → IC=+0.318 (n=2958)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.7551 (IC base=+0.037)

- **PATRÓN** `dist_vwap_pct` > `0.2343` → IC=+0.345 (n=1221)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2343 (IC base=+0.037)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.438` → IC=+0.162 (n=2427)

  - _Acción_: Kelly boost +0.81€ cuando `sigma_ewma_delta_pct` > 2.438 (IC base=+0.037)

- **PATRÓN** `volumen_regimen` < `0.8409` → IC=+0.350 (n=1460)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8409 (IC base=+0.037)

- **PATRÓN** `volumen_pendiente_norm` > `0.2771` → IC=+0.367 (n=315)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2771 (IC base=+0.037)

- **PATRÓN** `volumen_spike_ratio` < `1.8034` → IC=+0.357 (n=1422)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.8034 (IC base=+0.037)

- **PATRÓN** `ibs_20min` < `0.6` → IC=+0.169 (n=4208)

  - _Acción_: Kelly boost +0.84€ cuando `ibs_20min` < 0.6 (IC base=+0.070)

- **PATRÓN** `dist_vwap_pct` < `0.3286` → IC=+0.274 (n=2319)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.3286 (IC base=+0.070)

- **PATRÓN** `sigma_ewma_delta_pct` < `4.713` → IC=+0.137 (n=4367)

  - _Acción_: Kelly boost +0.69€ cuando `sigma_ewma_delta_pct` < 4.713 (IC base=+0.070)

- **PATRÓN** `volumen_regimen` < `0.6802` → IC=+0.282 (n=985)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6802 (IC base=+0.070)

- **PATRÓN** `volumen_pendiente_norm` > `0.0731` → IC=+0.301 (n=901)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0731 (IC base=+0.070)

- **PATRÓN** `volumen_spike_ratio` < `2.46` → IC=+0.276 (n=2174)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.46 (IC base=+0.070)

### GBM_LATE_15M_ESPACIO_ATR#XRP#15min
- **PATRÓN** `sigma_h` > `0.0093` → IC=+0.342 (n=3124)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0093 (IC base=+0.311)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.313 (n=3143)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.311)

- **PATRÓN** `hora_utc` < `18.0` → IC=+0.314 (n=3279)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 18.0 (IC base=+0.311)

- **PATRÓN** `ibs_20min` > `0.65` → IC=+0.334 (n=3127)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.65 (IC base=+0.311)

- **PATRÓN** `dist_vwap_pct` > `0.2229` → IC=+0.337 (n=1637)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2229 (IC base=+0.311)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.713` → IC=+0.342 (n=1260)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.713 (IC base=+0.311)

- **PATRÓN** `volumen_regimen` > `0.7015` → IC=+0.326 (n=2790)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.7015 (IC base=+0.311)

- **PATRÓN** `volumen_pendiente_norm` > `0.2918` → IC=+0.342 (n=448)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2918 (IC base=+0.311)

- **PATRÓN** `volumen_spike_ratio` > `1.8321` → IC=+0.329 (n=2016)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8321 (IC base=+0.311)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.313 (n=3840)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.311)

- **PATRÓN** `libro_liquidez` > `3003.021` → IC=+0.320 (n=1041)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3003.021 (IC base=+0.311)

- **PATRÓN** `sigma_h` > `0.0102` → IC=+0.332 (n=3006)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0102 (IC base=+0.311)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.315 (n=3377)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.311)

- **PATRÓN** `ibs_20min` < `0.3913` → IC=+0.326 (n=3362)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3913 (IC base=+0.311)

- **PATRÓN** `dist_vwap_pct` > `1.2958` → IC=+0.328 (n=393)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.2958 (IC base=+0.311)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.573` → IC=+0.333 (n=446)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.573 (IC base=+0.311)

- **PATRÓN** `volumen_regimen` < `0.6325` → IC=+0.317 (n=1121)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6325 (IC base=+0.311)

- **PATRÓN** `volumen_regimen` > `1.2077` → IC=+0.342 (n=1121)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2077 (IC base=+0.311)

- **PATRÓN** `volumen_pendiente_norm` > `0.2928` → IC=+0.355 (n=466)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2928 (IC base=+0.311)

- **PATRÓN** `volumen_spike_ratio` < `1.4259` → IC=+0.324 (n=1059)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4259 (IC base=+0.311)

- **PATRÓN** `volumen_spike_ratio` > `2.1795` → IC=+0.317 (n=1437)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1795 (IC base=+0.311)

### GBM_LATE_15M_MULTIHORIZONTE
- **PATRÓN** `sigma_h` > `0.0128` → IC=+0.218 (n=7001)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0128 (IC base=+0.173)

- **PATRÓN** `drift_60min` |x|≤ `0.1291` → IC=+0.193 (n=9233)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.96€ cuando `drift_60min` |x|≤ 0.1291 (IC base=+0.173)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.183 (n=21748)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 5.0 (IC base=+0.173)

- **PATRÓN** `ibs_20min` > `0.5331` → IC=+0.228 (n=20973)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.5331 (IC base=+0.173)

- **PATRÓN** `dist_vwap_pct` > `0.1733` → IC=+0.204 (n=7800)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1733 (IC base=+0.173)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.685` → IC=+0.260 (n=4113)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.685 (IC base=+0.173)

- **PATRÓN** `volumen_regimen` < `1.1718` → IC=+0.152 (n=13992)

  - _Acción_: Kelly boost +0.76€ cuando `volumen_regimen` < 1.1718 (IC base=+0.173)

- **PATRÓN** `volumen_regimen` > `0.6171` → IC=+0.150 (n=13993)

  - _Acción_: Kelly boost +0.75€ cuando `volumen_regimen` > 0.6171 (IC base=+0.173)

- **PATRÓN** `volumen_pendiente_norm` > `0.2967` → IC=+0.211 (n=3035)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2967 (IC base=+0.173)

- **PATRÓN** `volumen_spike_ratio` > `2.6308` → IC=+0.187 (n=6821)

  - _Acción_: Kelly boost +0.94€ cuando `volumen_spike_ratio` > 2.6308 (IC base=+0.173)

- **PATRÓN** `ballena_activa_n` < `85.0` → IC=+0.192 (n=19902)

  - _Acción_: Kelly boost +0.96€ cuando `ballena_activa_n` < 85.0 (IC base=+0.173)

- **PATRÓN** `sigma_h` < `0.0063` → IC=+0.193 (n=9212)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.97€ cuando `sigma_h` < 0.0063 (IC base=+0.185)

- **PATRÓN** `drift_60min` |x|≤ `0.0867` → IC=+0.225 (n=6978)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0867 (IC base=+0.185)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.206 (n=10005)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.185)

- **PATRÓN** `ibs_20min` < `0.5294` → IC=+0.237 (n=20945)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.5294 (IC base=+0.185)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.36` → IC=+0.193 (n=3280)

  - _Acción_: Kelly boost +0.96€ cuando `sigma_ewma_delta_pct` > 9.36 (IC base=+0.185)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.487` → IC=+0.191 (n=18743)

  - _Acción_: Kelly boost +0.95€ cuando `sigma_ewma_delta_pct` < 2.487 (IC base=+0.185)

- **PATRÓN** `volumen_regimen` < `0.6971` → IC=+0.174 (n=6521)

  - _Acción_: Kelly boost +0.87€ cuando `volumen_regimen` < 0.6971 (IC base=+0.185)

- **PATRÓN** `volumen_pendiente_norm` > `0.2986` → IC=+0.219 (n=3164)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2986 (IC base=+0.185)

- **PATRÓN** `volumen_spike_ratio` > `2.6611` → IC=+0.197 (n=6688)

  - _Acción_: Kelly boost +0.99€ cuando `volumen_spike_ratio` > 2.6611 (IC base=+0.185)

- **PATRÓN** `ballena_activa_n` < `90.0` → IC=+0.199 (n=19892)

  - _Acción_: Kelly boost +0.99€ cuando `ballena_activa_n` < 90.0 (IC base=+0.185)

### GBM_LATE_15M_MULTIHORIZONTE#BNB#15min
- **PATRÓN** `sigma_h` > `0.0087` → IC=+0.249 (n=2301)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0087 (IC base=+0.227)

- **PATRÓN** `drift_60min` |x|≤ `0.0762` → IC=+0.263 (n=1150)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0762 (IC base=+0.227)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.233 (n=3594)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.227)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.228 (n=2334)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.227)

- **PATRÓN** `ibs_20min` > `0.9406` → IC=+0.289 (n=2298)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9406 (IC base=+0.227)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.47` → IC=+0.325 (n=1130)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 6.47 (IC base=+0.227)

- **PATRÓN** `volumen_pendiente_norm` > `0.2333` → IC=+0.280 (n=667)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2333 (IC base=+0.227)

- **PATRÓN** `volumen_spike_ratio` < `1.84` → IC=+0.224 (n=2205)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.84 (IC base=+0.227)

- **PATRÓN** `volumen_spike_ratio` > `1.44` → IC=+0.228 (n=3306)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.44 (IC base=+0.227)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.236 (n=3494)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.227)

- **PATRÓN** `libro_liquidez` > `2064.601` → IC=+0.227 (n=1149)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2064.601 (IC base=+0.227)

- **PATRÓN** `sigma_h` < `0.0105` → IC=+0.255 (n=2926)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0105 (IC base=+0.251)

- **PATRÓN** `sigma_h` > `0.008` → IC=+0.251 (n=1951)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.008 (IC base=+0.251)

- **PATRÓN** `drift_60min` |x|≤ `0.102` → IC=+0.308 (n=1287)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.102 (IC base=+0.251)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.255 (n=3025)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.251)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.254 (n=2675)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.251)

- **PATRÓN** `ibs_20min` < `0.0096` → IC=+0.306 (n=976)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0096 (IC base=+0.251)

- **PATRÓN** `sigma_ewma_delta_pct` < `1.952` → IC=+0.256 (n=2904)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 1.952 (IC base=+0.251)

- **PATRÓN** `volumen_pendiente_norm` < `0.1018` → IC=+0.254 (n=2594)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1018 (IC base=+0.251)

- **PATRÓN** `volumen_pendiente_norm` > `0.3032` → IC=+0.270 (n=445)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3032 (IC base=+0.251)

- **PATRÓN** `volumen_spike_ratio` < `1.5563` → IC=+0.265 (n=1238)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5563 (IC base=+0.251)

- **PATRÓN** `volumen_spike_ratio` > `2.6968` → IC=+0.262 (n=938)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6968 (IC base=+0.251)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.261 (n=1873)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.03 (IC base=+0.251)

### GBM_LATE_15M_MULTIHORIZONTE#BTC#15min
- **PATRÓN** `sigma_h` < `0.0034` → IC=+0.190 (n=1077)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.95€ cuando `sigma_h` < 0.0034 (IC base=+0.125)

- **PATRÓN** `drift_60min` |x|≤ `0.0689` → IC=+0.173 (n=1076)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.87€ cuando `drift_60min` |x|≤ 0.0689 (IC base=+0.125)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.142 (n=3354)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.71€ cuando `hora_utc` > 5.0 (IC base=+0.125)

- **PATRÓN** `ibs_20min` > `0.2402` → IC=+0.199 (n=3227)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.2402 (IC base=+0.125)

- **PATRÓN** `dist_vwap_pct` > `0.2011` → IC=+0.206 (n=1531)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2011 (IC base=+0.125)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.497` → IC=+0.199 (n=576)

  - _Acción_: Kelly boost +0.99€ cuando `sigma_ewma_delta_pct` > 11.497 (IC base=+0.125)

- **PATRÓN** `volumen_regimen` < `0.8475` → IC=+0.134 (n=2152)

  - _Acción_: Kelly boost +0.67€ cuando `volumen_regimen` < 0.8475 (IC base=+0.125)

- **PATRÓN** `volumen_regimen` > `1.1889` → IC=+0.128 (n=1076)

  - _Acción_: Kelly boost +0.64€ cuando `volumen_regimen` > 1.1889 (IC base=+0.125)

- **PATRÓN** `volumen_pendiente_norm` > `0.2781` → IC=+0.169 (n=497)

  - _Acción_: Kelly boost +0.85€ cuando `volumen_pendiente_norm` > 0.2781 (IC base=+0.125)

- **PATRÓN** `volumen_spike_ratio` < `1.4127` → IC=+0.131 (n=1060)

  - _Acción_: Kelly boost +0.65€ cuando `volumen_spike_ratio` < 1.4127 (IC base=+0.125)

- **PATRÓN** `volumen_spike_ratio` > `2.4711` → IC=+0.138 (n=1060)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_spike_ratio` > 2.4711 (IC base=+0.125)

- **PATRÓN** `ballena_activa_n` < `378.0` → IC=+0.128 (n=3153)

  - _Acción_: Kelly boost +0.64€ cuando `ballena_activa_n` < 378.0 (IC base=+0.125)

- **PATRÓN** `sigma_h` < `0.0062` → IC=+0.180 (n=3068)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.90€ cuando `sigma_h` < 0.0062 (IC base=+0.154)

- **PATRÓN** `drift_60min` |x|≤ `0.2638` → IC=+0.177 (n=3066)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.89€ cuando `drift_60min` |x|≤ 0.2638 (IC base=+0.154)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.178 (n=1299)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.89€ cuando `hora_utc` > 17.0 (IC base=+0.154)

- **PATRÓN** `ibs_20min` < `0.6175` → IC=+0.211 (n=3485)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6175 (IC base=+0.154)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.86` → IC=+0.183 (n=644)

  - _Acción_: Kelly boost +0.91€ cuando `sigma_ewma_delta_pct` > 10.86 (IC base=+0.154)

- **PATRÓN** `sigma_ewma_delta_pct` < `4.021` → IC=+0.156 (n=3065)

  - _Acción_: Kelly boost +0.78€ cuando `sigma_ewma_delta_pct` < 4.021 (IC base=+0.154)

- **PATRÓN** `volumen_regimen` < `1.2089` → IC=+0.164 (n=3484)

  - _Acción_: Kelly boost +0.82€ cuando `volumen_regimen` < 1.2089 (IC base=+0.154)

- **PATRÓN** `volumen_pendiente_norm` < `0.0978` → IC=+0.155 (n=3077)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_pendiente_norm` < 0.0978 (IC base=+0.154)

- **PATRÓN** `volumen_spike_ratio` < `2.166` → IC=+0.158 (n=2953)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_spike_ratio` < 2.166 (IC base=+0.154)

- **PATRÓN** `ballena_activa_n` < `201.0` → IC=+0.195 (n=1458)

  - _Acción_: Kelly boost +0.97€ cuando `ballena_activa_n` < 201.0 (IC base=+0.154)

### GBM_LATE_15M_MULTIHORIZONTE#DOGE#15min
- **PATRÓN** `sigma_h` > `0.012` → IC=+0.232 (n=1606)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.012 (IC base=+0.211)

- **PATRÓN** `drift_60min` |x|≤ `0.2625` → IC=+0.234 (n=2357)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.2625 (IC base=+0.211)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.219 (n=3693)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.211)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.286 (n=1879)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.211)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.988` → IC=+0.304 (n=840)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.988 (IC base=+0.211)

- **PATRÓN** `volumen_pendiente_norm` > `0.3526` → IC=+0.238 (n=505)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3526 (IC base=+0.211)

- **PATRÓN** `volumen_spike_ratio` > `2.7298` → IC=+0.223 (n=1569)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7298 (IC base=+0.211)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.213 (n=4046)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.211)

- **PATRÓN** `libro_liquidez` > `1999.2712` → IC=+0.225 (n=1178)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1999.2712 (IC base=+0.211)

- **PATRÓN** `sigma_h` < `0.0123` → IC=+0.242 (n=3198)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0123 (IC base=+0.237)

- **PATRÓN** `drift_60min` |x|≤ `0.1421` → IC=+0.275 (n=1406)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1421 (IC base=+0.237)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.271 (n=1200)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.237)

- **PATRÓN** `ibs_20min` < `0.0476` → IC=+0.292 (n=1407)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0476 (IC base=+0.237)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.652` → IC=+0.281 (n=418)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.652 (IC base=+0.237)

- **PATRÓN** `volumen_pendiente_norm` > `0.3533` → IC=+0.276 (n=534)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3533 (IC base=+0.237)

- **PATRÓN** `volumen_spike_ratio` < `1.7731` → IC=+0.235 (n=1366)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.7731 (IC base=+0.237)

- **PATRÓN** `volumen_spike_ratio` > `2.19` → IC=+0.250 (n=2069)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.19 (IC base=+0.237)

- **PATRÓN** `libro_liquidez` > `1878.6774` → IC=+0.244 (n=1449)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1878.6774 (IC base=+0.237)

### GBM_LATE_15M_MULTIHORIZONTE#ETH#15min
- **PATRÓN** `sigma_h` < `0.004` → IC=+0.189 (n=1159)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.95€ cuando `sigma_h` < 0.004 (IC base=+0.128)

- **PATRÓN** `drift_60min` |x|≤ `0.083` → IC=+0.170 (n=1156)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.85€ cuando `drift_60min` |x|≤ 0.083 (IC base=+0.128)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.138 (n=3577)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.69€ cuando `hora_utc` > 5.0 (IC base=+0.128)

- **PATRÓN** `ibs_20min` > `0.2357` → IC=+0.188 (n=3465)

  - _Acción_: Kelly boost +0.94€ cuando `ibs_20min` > 0.2357 (IC base=+0.128)

- **PATRÓN** `dist_vwap_pct` > `0.1534` → IC=+0.190 (n=1928)

  - _Acción_: Kelly boost +0.95€ cuando `dist_vwap_pct` > 0.1534 (IC base=+0.128)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.187` → IC=+0.202 (n=589)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 11.187 (IC base=+0.128)

- **PATRÓN** `volumen_regimen` < `0.8325` → IC=+0.139 (n=2311)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_regimen` < 0.8325 (IC base=+0.128)

- **PATRÓN** `volumen_pendiente_norm` > `0.2885` → IC=+0.182 (n=526)

  - _Acción_: Kelly boost +0.91€ cuando `volumen_pendiente_norm` > 0.2885 (IC base=+0.128)

- **PATRÓN** `volumen_spike_ratio` > `2.5146` → IC=+0.141 (n=1132)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_spike_ratio` > 2.5146 (IC base=+0.128)

- **PATRÓN** `libro_liquidez` > `6909.6924` → IC=+0.197 (n=1571)

  - _Acción_: Kelly boost +0.99€ cuando `libro_liquidez` > 6909.6924 (IC base=+0.128)

- **PATRÓN** `ballena_activa_n` < `126.0` → IC=+0.128 (n=3414)

  - _Acción_: Kelly boost +0.64€ cuando `ballena_activa_n` < 126.0 (IC base=+0.128)

- **PATRÓN** `sigma_h` < `0.0058` → IC=+0.173 (n=2472)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.86€ cuando `sigma_h` < 0.0058 (IC base=+0.134)

- **PATRÓN** `drift_60min` |x|≤ `0.4382` → IC=+0.153 (n=3702)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.76€ cuando `drift_60min` |x|≤ 0.4382 (IC base=+0.134)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.166 (n=1769)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.83€ cuando `hora_utc` > 15.0 (IC base=+0.134)

- **PATRÓN** `ibs_20min` < `0.669` → IC=+0.190 (n=3702)

  - _Acción_: Kelly boost +0.95€ cuando `ibs_20min` < 0.669 (IC base=+0.134)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.494` → IC=+0.147 (n=1261)

  - _Acción_: Kelly boost +0.73€ cuando `sigma_ewma_delta_pct` > 6.494 (IC base=+0.134)

- **PATRÓN** `volumen_regimen` < `0.8506` → IC=+0.153 (n=2468)

  - _Acción_: Kelly boost +0.76€ cuando `volumen_regimen` < 0.8506 (IC base=+0.134)

- **PATRÓN** `volumen_pendiente_norm` > `0.2959` → IC=+0.170 (n=558)

  - _Acción_: Kelly boost +0.85€ cuando `volumen_pendiente_norm` > 0.2959 (IC base=+0.134)

- **PATRÓN** `volumen_spike_ratio` < `2.2056` → IC=+0.135 (n=3108)

  - _Acción_: Kelly boost +0.68€ cuando `volumen_spike_ratio` < 2.2056 (IC base=+0.134)

- **PATRÓN** `volumen_spike_ratio` > `1.4148` → IC=+0.136 (n=3533)

  - _Acción_: Kelly boost +0.68€ cuando `volumen_spike_ratio` > 1.4148 (IC base=+0.134)

- **PATRÓN** `libro_liquidez` > `6656.431` → IC=+0.191 (n=1678)

  - _Acción_: Kelly boost +0.95€ cuando `libro_liquidez` > 6656.431 (IC base=+0.134)

- **PATRÓN** `ballena_activa_n` < `105.0` → IC=+0.142 (n=3103)

  - _Acción_: Kelly boost +0.71€ cuando `ballena_activa_n` < 105.0 (IC base=+0.134)

### GBM_LATE_15M_MULTIHORIZONTE#SOL#15min
- **PATRÓN** `sigma_h` > `0.0131` → IC=+0.175 (n=1284)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.87€ cuando `sigma_h` > 0.0131 (IC base=+0.123)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.137 (n=3949)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.69€ cuando `hora_utc` > 5.0 (IC base=+0.123)

- **PATRÓN** `ibs_20min` > `0.4722` → IC=+0.207 (n=3854)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.4722 (IC base=+0.123)

- **PATRÓN** `dist_vwap_pct` > `0.2103` → IC=+0.188 (n=2058)

  - _Acción_: Kelly boost +0.94€ cuando `dist_vwap_pct` > 0.2103 (IC base=+0.123)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.868` → IC=+0.279 (n=805)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.868 (IC base=+0.123)

- **PATRÓN** `volumen_regimen` < `1.1682` → IC=+0.132 (n=3852)

  - _Acción_: Kelly boost +0.66€ cuando `volumen_regimen` < 1.1682 (IC base=+0.123)

- **PATRÓN** `volumen_regimen` > `0.6211` → IC=+0.126 (n=3852)

  - _Acción_: Kelly boost +0.63€ cuando `volumen_regimen` > 0.6211 (IC base=+0.123)

- **PATRÓN** `volumen_pendiente_norm` < `0.1642` → IC=+0.125 (n=3932)

  - _Acción_: Kelly boost +0.62€ cuando `volumen_pendiente_norm` < 0.1642 (IC base=+0.123)

- **PATRÓN** `volumen_pendiente_norm` > `0.286` → IC=+0.139 (n=538)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_pendiente_norm` > 0.286 (IC base=+0.123)

- **PATRÓN** `volumen_spike_ratio` < `2.4951` → IC=+0.124 (n=3743)

  - _Acción_: Kelly boost +0.62€ cuando `volumen_spike_ratio` < 2.4951 (IC base=+0.123)

- **PATRÓN** `libro_liquidez` > `2693.8352` → IC=+0.199 (n=1746)

  - _Acción_: Kelly boost +0.99€ cuando `libro_liquidez` > 2693.8352 (IC base=+0.123)

- **PATRÓN** `sigma_h` < `0.0112` → IC=+0.153 (n=3563)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.77€ cuando `sigma_h` < 0.0112 (IC base=+0.125)

- **PATRÓN** `drift_60min` |x|≤ `0.1193` → IC=+0.173 (n=1348)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.86€ cuando `drift_60min` |x|≤ 0.1193 (IC base=+0.125)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.140 (n=4127)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.70€ cuando `hora_utc` > 5.0 (IC base=+0.125)

- **PATRÓN** `ibs_20min` < `0.6471` → IC=+0.221 (n=4045)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6471 (IC base=+0.125)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.221` → IC=+0.147 (n=3579)

  - _Acción_: Kelly boost +0.73€ cuando `sigma_ewma_delta_pct` < 2.221 (IC base=+0.125)

- **PATRÓN** `volumen_regimen` < `1.182` → IC=+0.130 (n=4043)

  - _Acción_: Kelly boost +0.65€ cuando `volumen_regimen` < 1.182 (IC base=+0.125)

- **PATRÓN** `volumen_regimen` > `0.6989` → IC=+0.125 (n=3612)

  - _Acción_: Kelly boost +0.62€ cuando `volumen_regimen` > 0.6989 (IC base=+0.125)

- **PATRÓN** `volumen_pendiente_norm` > `0.2815` → IC=+0.159 (n=578)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_pendiente_norm` > 0.2815 (IC base=+0.125)

- **PATRÓN** `volumen_spike_ratio` < `1.4464` → IC=+0.142 (n=1285)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_spike_ratio` < 1.4464 (IC base=+0.125)

- **PATRÓN** `volumen_spike_ratio` > `2.5023` → IC=+0.137 (n=1284)

  - _Acción_: Kelly boost +0.68€ cuando `volumen_spike_ratio` > 2.5023 (IC base=+0.125)

- **PATRÓN** `libro_liquidez` > `2591.446` → IC=+0.195 (n=1833)

  - _Acción_: Kelly boost +0.98€ cuando `libro_liquidez` > 2591.446 (IC base=+0.125)

### GBM_LATE_15M_MULTIHORIZONTE#XRP#15min
- **PATRÓN** `sigma_h` > `0.0104` → IC=+0.244 (n=3452)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0104 (IC base=+0.223)

- **PATRÓN** `drift_60min` |x|≤ `0.1701` → IC=+0.235 (n=1518)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1701 (IC base=+0.223)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.227 (n=3581)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.223)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.226 (n=3107)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.223)

- **PATRÓN** `ibs_20min` > `0.6667` → IC=+0.251 (n=3451)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.6667 (IC base=+0.223)

- **PATRÓN** `dist_vwap_pct` > `0.1879` → IC=+0.232 (n=2101)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1879 (IC base=+0.223)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.348` → IC=+0.273 (n=858)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.348 (IC base=+0.223)

- **PATRÓN** `volumen_regimen` > `0.616` → IC=+0.232 (n=3450)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.616 (IC base=+0.223)

- **PATRÓN** `volumen_pendiente_norm` > `0.2935` → IC=+0.266 (n=472)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2935 (IC base=+0.223)

- **PATRÓN** `volumen_spike_ratio` > `2.5276` → IC=+0.234 (n=1124)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.5276 (IC base=+0.223)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.225 (n=4302)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.223)

- **PATRÓN** `libro_liquidez` > `2633.3465` → IC=+0.226 (n=2299)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2633.3465 (IC base=+0.223)

- **PATRÓN** `sigma_h` > `0.0098` → IC=+0.241 (n=3586)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0098 (IC base=+0.236)

- **PATRÓN** `drift_60min` |x|≤ `0.6149` → IC=+0.246 (n=3586)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.6149 (IC base=+0.236)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.249 (n=1757)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.236)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.239 (n=1607)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.236)

- **PATRÓN** `ibs_20min` < `0.04` → IC=+0.297 (n=1578)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.04 (IC base=+0.236)

- **PATRÓN** `dist_vwap_pct` > `1.1945` → IC=+0.254 (n=311)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.1945 (IC base=+0.236)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.931` → IC=+0.272 (n=674)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.931 (IC base=+0.236)

- **PATRÓN** `volumen_regimen` < `0.8632` → IC=+0.240 (n=2391)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8632 (IC base=+0.236)

- **PATRÓN** `volumen_regimen` > `1.0472` → IC=+0.239 (n=1626)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0472 (IC base=+0.236)

- **PATRÓN** `volumen_pendiente_norm` > `0.2911` → IC=+0.292 (n=512)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2911 (IC base=+0.236)

- **PATRÓN** `volumen_spike_ratio` < `2.5843` → IC=+0.233 (n=3410)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.5843 (IC base=+0.236)

- **PATRÓN** `volumen_spike_ratio` > `1.5686` → IC=+0.236 (n=3046)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5686 (IC base=+0.236)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.237 (n=4424)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.236)

### GBM_LATE_15M_PYCONFIRMADO
- **PATRÓN** `sigma_h` < `0.0044` → IC=+0.199 (n=1814)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0044 (IC base=+0.154)

- **PATRÓN** `drift_60min` |x|≤ `0.1462` → IC=+0.169 (n=2391)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.84€ cuando `drift_60min` |x|≤ 0.1462 (IC base=+0.154)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.188 (n=2642)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.94€ cuando `hora_utc` > 15.0 (IC base=+0.154)

- **PATRÓN** `ibs_20min` > `0.2963` → IC=+0.191 (n=5430)

  - _Acción_: Kelly boost +0.96€ cuando `ibs_20min` > 0.2963 (IC base=+0.154)

- **PATRÓN** `dist_vwap_pct` > `0.9216` → IC=+0.180 (n=823)

  - _Acción_: Kelly boost +0.90€ cuando `dist_vwap_pct` > 0.9216 (IC base=+0.154)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.514` → IC=+0.212 (n=871)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.514 (IC base=+0.154)

- **PATRÓN** `volumen_regimen` < `0.8503` → IC=+0.165 (n=3317)

  - _Acción_: Kelly boost +0.82€ cuando `volumen_regimen` < 0.8503 (IC base=+0.154)

- **PATRÓN** `volumen_regimen` > `1.187` → IC=+0.159 (n=1659)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_regimen` > 1.187 (IC base=+0.154)

- **PATRÓN** `volumen_pendiente_norm` > `0.1557` → IC=+0.171 (n=1400)

  - _Acción_: Kelly boost +0.86€ cuando `volumen_pendiente_norm` > 0.1557 (IC base=+0.154)

- **PATRÓN** `volumen_spike_ratio` < `1.528` → IC=+0.159 (n=2336)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_spike_ratio` < 1.528 (IC base=+0.154)

- **PATRÓN** `volumen_spike_ratio` > `1.8148` → IC=+0.157 (n=3538)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_spike_ratio` > 1.8148 (IC base=+0.154)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.156 (n=5981)

  - _Acción_: Kelly boost +0.78€ cuando `libro_spread` < 0.02 (IC base=+0.154)

- **PATRÓN** `libro_liquidez` > `7407.55` → IC=+0.183 (n=2462)

  - _Acción_: Kelly boost +0.92€ cuando `libro_liquidez` > 7407.55 (IC base=+0.154)

- **PATRÓN** `ibs_20min` < `0.7124` → IC=+0.140 (n=5974)

  - _Acción_: Kelly boost +0.70€ cuando `ibs_20min` < 0.7124 (IC base=+0.098)

- **PATRÓN** `ballena_activa_n` < `22.0` → IC=+0.133 (n=2630)

  - _Acción_: Kelly boost +0.66€ cuando `ballena_activa_n` < 22.0 (IC base=+0.098)

### GBM_LATE_15M_PYCONFIRMADO#BTC#15min
- **PATRÓN** `sigma_h` < `0.003` → IC=+0.212 (n=460)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.003 (IC base=+0.183)

- **PATRÓN** `drift_60min` |x|≤ `0.0835` → IC=+0.225 (n=460)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0835 (IC base=+0.183)

- **PATRÓN** `hora_utc` > `8.0` → IC=+0.212 (n=1243)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 8.0 (IC base=+0.183)

- **PATRÓN** `ibs_20min` > `0.2079` → IC=+0.218 (n=1377)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.2079 (IC base=+0.183)

- **PATRÓN** `dist_vwap_pct` > `0.3425` → IC=+0.215 (n=387)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.3425 (IC base=+0.183)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.781` → IC=+0.218 (n=260)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.781 (IC base=+0.183)

- **PATRÓN** `volumen_regimen` < `0.8573` → IC=+0.201 (n=919)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8573 (IC base=+0.183)

- **PATRÓN** `volumen_pendiente_norm` > `0.0897` → IC=+0.199 (n=477)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0897 (IC base=+0.183)

- **PATRÓN** `volumen_spike_ratio` < `2.1625` → IC=+0.198 (n=1192)

  - _Acción_: Kelly boost +0.99€ cuando `volumen_spike_ratio` < 2.1625 (IC base=+0.183)

- **PATRÓN** `volumen_spike_ratio` > `1.4026` → IC=+0.184 (n=1354)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_spike_ratio` > 1.4026 (IC base=+0.183)

- **PATRÓN** `libro_liquidez` > `15401.5015` → IC=+0.208 (n=625)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 15401.5015 (IC base=+0.183)

- **PATRÓN** `sigma_h` < `0.0033` → IC=+0.156 (n=571)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.78€ cuando `sigma_h` < 0.0033 (IC base=+0.080)

- **PATRÓN** `ibs_20min` < `0.2098` → IC=+0.195 (n=749)

  - _Acción_: Kelly boost +0.98€ cuando `ibs_20min` < 0.2098 (IC base=+0.080)

- **PATRÓN** `ballena_activa_n` < `164.0` → IC=+0.166 (n=740)

  - _Acción_: Kelly boost +0.83€ cuando `ballena_activa_n` < 164.0 (IC base=+0.080)

### GBM_LATE_15M_PYCONFIRMADO#ETH#15min
- **PATRÓN** `sigma_h` < `0.0038` → IC=+0.237 (n=554)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0038 (IC base=+0.146)

- **PATRÓN** `drift_60min` |x|≤ `0.1349` → IC=+0.162 (n=732)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.81€ cuando `drift_60min` |x|≤ 0.1349 (IC base=+0.146)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.163 (n=1723)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.82€ cuando `hora_utc` > 5.0 (IC base=+0.146)

- **PATRÓN** `ibs_20min` > `0.7651` → IC=+0.260 (n=752)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.7651 (IC base=+0.146)

- **PATRÓN** `dist_vwap_pct` > `0.1596` → IC=+0.167 (n=782)

  - _Acción_: Kelly boost +0.84€ cuando `dist_vwap_pct` > 0.1596 (IC base=+0.146)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.086` → IC=+0.189 (n=236)

  - _Acción_: Kelly boost +0.95€ cuando `sigma_ewma_delta_pct` > 10.086 (IC base=+0.146)

- **PATRÓN** `volumen_regimen` < `0.6762` → IC=+0.161 (n=730)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_regimen` < 0.6762 (IC base=+0.146)

- **PATRÓN** `volumen_pendiente_norm` > `0.2699` → IC=+0.192 (n=225)

  - _Acción_: Kelly boost +0.96€ cuando `volumen_pendiente_norm` > 0.2699 (IC base=+0.146)

- **PATRÓN** `volumen_spike_ratio` > `1.776` → IC=+0.161 (n=1090)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_spike_ratio` > 1.776 (IC base=+0.146)

- **PATRÓN** `libro_liquidez` > `7669.9851` → IC=+0.174 (n=752)

  - _Acción_: Kelly boost +0.87€ cuando `libro_liquidez` > 7669.9851 (IC base=+0.146)

- **PATRÓN** `ballena_activa_n` < `31.0` → IC=+0.148 (n=557)

  - _Acción_: Kelly boost +0.74€ cuando `ballena_activa_n` < 31.0 (IC base=+0.146)

- **PATRÓN** `sigma_h` < `0.0045` → IC=+0.137 (n=734)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.69€ cuando `sigma_h` < 0.0045 (IC base=+0.103)

- **PATRÓN** `ibs_20min` < `0.1887` → IC=+0.207 (n=733)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.1887 (IC base=+0.103)

- **PATRÓN** `volumen_regimen` < `0.6736` → IC=+0.131 (n=733)

  - _Acción_: Kelly boost +0.66€ cuando `volumen_regimen` < 0.6736 (IC base=+0.103)

- **PATRÓN** `libro_liquidez` > `7625.3902` → IC=+0.155 (n=755)

  - _Acción_: Kelly boost +0.78€ cuando `libro_liquidez` > 7625.3902 (IC base=+0.103)

- **PATRÓN** `ballena_activa_n` < `41.0` → IC=+0.144 (n=715)

  - _Acción_: Kelly boost +0.72€ cuando `ballena_activa_n` < 41.0 (IC base=+0.103)

### GBM_LATE_15M_PYCONFIRMADO#SOL#15min
- **PATRÓN** `sigma_h` < `0.0073` → IC=+0.160 (n=486)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.80€ cuando `sigma_h` < 0.0073 (IC base=+0.129)

- **PATRÓN** `sigma_h` > `0.0129` → IC=+0.135 (n=485)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.67€ cuando `sigma_h` > 0.0129 (IC base=+0.129)

- **PATRÓN** `hora_utc` > `11.0` → IC=+0.164 (n=1025)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.82€ cuando `hora_utc` > 11.0 (IC base=+0.129)

- **PATRÓN** `ibs_20min` > `0.7317` → IC=+0.229 (n=970)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.7317 (IC base=+0.129)

- **PATRÓN** `dist_vwap_pct` > `0.5118` → IC=+0.152 (n=467)

  - _Acción_: Kelly boost +0.76€ cuando `dist_vwap_pct` > 0.5118 (IC base=+0.129)

- **PATRÓN** `sigma_ewma_delta_pct` > `4.882` → IC=+0.225 (n=551)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 4.882 (IC base=+0.129)

- **PATRÓN** `volumen_regimen` < `1.0411` → IC=+0.138 (n=1281)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_regimen` < 1.0411 (IC base=+0.129)

- **PATRÓN** `volumen_regimen` > `0.6991` → IC=+0.132 (n=1300)

  - _Acción_: Kelly boost +0.66€ cuando `volumen_regimen` > 0.6991 (IC base=+0.129)

- **PATRÓN** `volumen_pendiente_norm` > `0.225` → IC=+0.160 (n=254)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_pendiente_norm` > 0.225 (IC base=+0.129)

- **PATRÓN** `volumen_spike_ratio` < `1.4241` → IC=+0.156 (n=472)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_spike_ratio` < 1.4241 (IC base=+0.129)

- **PATRÓN** `volumen_spike_ratio` > `2.154` → IC=+0.128 (n=641)

  - _Acción_: Kelly boost +0.64€ cuando `volumen_spike_ratio` > 2.154 (IC base=+0.129)

- **PATRÓN** `libro_liquidez` > `3041.3687` → IC=+0.153 (n=485)

  - _Acción_: Kelly boost +0.76€ cuando `libro_liquidez` > 3041.3687 (IC base=+0.129)

- **PATRÓN** `ibs_20min` < `0.7` → IC=+0.140 (n=1633)

  - _Acción_: Kelly boost +0.70€ cuando `ibs_20min` < 0.7 (IC base=+0.074)

- **PATRÓN** `libro_liquidez` > `2729.131` → IC=+0.159 (n=740)

  - _Acción_: Kelly boost +0.80€ cuando `libro_liquidez` > 2729.131 (IC base=+0.074)

### GBM_LATE_15M_PYCONFIRMADO#XRP#15min
- **PATRÓN** `sigma_h` > `0.0146` → IC=+0.236 (n=324)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0146 (IC base=+0.175)

- **PATRÓN** `drift_60min` |x|≤ `0.3209` → IC=+0.175 (n=324)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.87€ cuando `drift_60min` |x|≤ 0.3209 (IC base=+0.175)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.220 (n=230)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.175)

- **PATRÓN** `ibs_20min` < `0.8476` → IC=+0.177 (n=428)

  - _Acción_: Kelly boost +0.88€ cuando `ibs_20min` < 0.8476 (IC base=+0.175)

- **PATRÓN** `ibs_20min` > `0.3816` → IC=+0.189 (n=486)

  - _Acción_: Kelly boost +0.94€ cuando `ibs_20min` > 0.3816 (IC base=+0.175)

- **PATRÓN** `dist_vwap_pct` > `0.2434` → IC=+0.192 (n=235)

  - _Acción_: Kelly boost +0.96€ cuando `dist_vwap_pct` > 0.2434 (IC base=+0.175)

- **PATRÓN** `dist_vwap_pct` < `1.1938` → IC=+0.177 (n=564)

  - _Acción_: Kelly boost +0.88€ cuando `dist_vwap_pct` < 1.1938 (IC base=+0.175)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.689` → IC=+0.185 (n=106)

  - _Acción_: Kelly boost +0.93€ cuando `sigma_ewma_delta_pct` > 7.689 (IC base=+0.175)

- **PATRÓN** `sigma_ewma_delta_pct` < `5.542` → IC=+0.189 (n=486)

  - _Acción_: Kelly boost +0.94€ cuando `sigma_ewma_delta_pct` < 5.542 (IC base=+0.175)

- **PATRÓN** `volumen_regimen` > `1.2178` → IC=+0.256 (n=162)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2178 (IC base=+0.175)

- **PATRÓN** `volumen_pendiente_norm` < `0.2477` → IC=+0.193 (n=522)

  - _Acción_: Kelly boost +0.96€ cuando `volumen_pendiente_norm` < 0.2477 (IC base=+0.175)

- **PATRÓN** `volumen_pendiente_norm` > `0.0806` → IC=+0.194 (n=178)

  - _Acción_: Kelly boost +0.97€ cuando `volumen_pendiente_norm` > 0.0806 (IC base=+0.175)

- **PATRÓN** `volumen_spike_ratio` < `2.5336` → IC=+0.194 (n=456)

  - _Acción_: Kelly boost +0.97€ cuando `volumen_spike_ratio` < 2.5336 (IC base=+0.175)

- **PATRÓN** `volumen_spike_ratio` > `1.4145` → IC=+0.183 (n=456)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_spike_ratio` > 1.4145 (IC base=+0.175)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.190 (n=488)

  - _Acción_: Kelly boost +0.95€ cuando `libro_spread` < 0.03 (IC base=+0.175)

- **PATRÓN** `libro_liquidez` > `2691.2913` → IC=+0.203 (n=324)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2691.2913 (IC base=+0.175)

- **PATRÓN** `sigma_h` > `0.0105` → IC=+0.178 (n=542)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.89€ cuando `sigma_h` > 0.0105 (IC base=+0.163)

- **PATRÓN** `drift_60min` |x|≤ `0.5744` → IC=+0.167 (n=476)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.84€ cuando `drift_60min` |x|≤ 0.5744 (IC base=+0.163)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.208 (n=275)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.163)

- **PATRÓN** `ibs_20min` < `0.6` → IC=+0.176 (n=542)

  - _Acción_: Kelly boost +0.88€ cuando `ibs_20min` < 0.6 (IC base=+0.163)

- **PATRÓN** `ibs_20min` > `0.19` → IC=+0.167 (n=484)

  - _Acción_: Kelly boost +0.83€ cuando `ibs_20min` > 0.19 (IC base=+0.163)

- **PATRÓN** `dist_vwap_pct` > `1.2291` → IC=+0.292 (n=70)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.2291 (IC base=+0.163)

- **PATRÓN** `dist_vwap_pct` < `0.293` → IC=+0.164 (n=507)

  - _Acción_: Kelly boost +0.82€ cuando `dist_vwap_pct` < 0.293 (IC base=+0.163)

- **PATRÓN** `sigma_ewma_delta_pct` < `8.987` → IC=+0.166 (n=656)

  - _Acción_: Kelly boost +0.83€ cuando `sigma_ewma_delta_pct` < 8.987 (IC base=+0.163)

- **PATRÓN** `volumen_regimen` < `1.2424` → IC=+0.183 (n=541)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_regimen` < 1.2424 (IC base=+0.163)

- **PATRÓN** `volumen_pendiente_norm` < `0.1158` → IC=+0.178 (n=508)

  - _Acción_: Kelly boost +0.89€ cuando `volumen_pendiente_norm` < 0.1158 (IC base=+0.163)

- **PATRÓN** `volumen_pendiente_norm` > `0.2422` → IC=+0.198 (n=94)

  - _Acción_: Kelly boost +0.99€ cuando `volumen_pendiente_norm` > 0.2422 (IC base=+0.163)

- **PATRÓN** `volumen_spike_ratio` < `1.4941` → IC=+0.216 (n=174)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4941 (IC base=+0.163)

- **PATRÓN** `volumen_spike_ratio` > `2.6761` → IC=+0.176 (n=174)

  - _Acción_: Kelly boost +0.88€ cuando `volumen_spike_ratio` > 2.6761 (IC base=+0.163)

- **PATRÓN** `libro_liquidez` > `2231.057` → IC=+0.167 (n=484)

  - _Acción_: Kelly boost +0.83€ cuando `libro_liquidez` > 2231.057 (IC base=+0.163)

- **PATRÓN** `ballena_activa_n` < `19.0` → IC=+0.177 (n=524)

  - _Acción_: Kelly boost +0.88€ cuando `ballena_activa_n` < 19.0 (IC base=+0.163)

### GBM_LATE_15M_TARDIO
- **PATRÓN** `sigma_h` > `0.0128` → IC=+0.226 (n=9271)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0128 (IC base=+0.181)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.190 (n=28980)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.95€ cuando `hora_utc` > 5.0 (IC base=+0.181)

- **PATRÓN** `ibs_20min` > `0.9648` → IC=+0.298 (n=9258)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9648 (IC base=+0.181)

- **PATRÓN** `dist_vwap_pct` > `0.9607` → IC=+0.215 (n=3166)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.9607 (IC base=+0.181)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.852` → IC=+0.260 (n=6806)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.852 (IC base=+0.181)

- **PATRÓN** `volumen_regimen` < `0.8623` → IC=+0.163 (n=12487)

  - _Acción_: Kelly boost +0.82€ cuando `volumen_regimen` < 0.8623 (IC base=+0.181)

- **PATRÓN** `volumen_pendiente_norm` > `0.2958` → IC=+0.221 (n=3645)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2958 (IC base=+0.181)

- **PATRÓN** `volumen_spike_ratio` > `2.6653` → IC=+0.194 (n=9062)

  - _Acción_: Kelly boost +0.97€ cuando `volumen_spike_ratio` > 2.6653 (IC base=+0.181)

- **PATRÓN** `libro_liquidez` > `1775.339` → IC=+0.181 (n=27770)

  - _Acción_: Kelly boost +0.91€ cuando `libro_liquidez` > 1775.339 (IC base=+0.181)

- **PATRÓN** `ballena_activa_n` < `101.0` → IC=+0.200 (n=26445)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 101.0 (IC base=+0.181)

- **PATRÓN** `sigma_h` < `0.0056` → IC=+0.199 (n=8628)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0056 (IC base=+0.199)

- **PATRÓN** `sigma_h` > `0.0125` → IC=+0.205 (n=8615)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0125 (IC base=+0.199)

- **PATRÓN** `drift_60min` |x|≤ `0.1149` → IC=+0.204 (n=8616)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1149 (IC base=+0.199)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.218 (n=9631)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.199)

- **PATRÓN** `ibs_20min` < `0.4902` → IC=+0.251 (n=22750)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4902 (IC base=+0.199)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.327` → IC=+0.204 (n=25367)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 3.327 (IC base=+0.199)

- **PATRÓN** `volumen_regimen` < `0.624` → IC=+0.183 (n=5776)

  - _Acción_: Kelly boost +0.91€ cuando `volumen_regimen` < 0.624 (IC base=+0.199)

- **PATRÓN** `volumen_pendiente_norm` > `0.2961` → IC=+0.254 (n=3559)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2961 (IC base=+0.199)

- **PATRÓN** `volumen_spike_ratio` > `2.6524` → IC=+0.212 (n=8308)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6524 (IC base=+0.199)

- **PATRÓN** `ballena_activa_n` < `90.0` → IC=+0.214 (n=24746)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 90.0 (IC base=+0.199)

### GBM_LATE_15M_TARDIO#BNB#15min
- **PATRÓN** `sigma_h` > `0.0114` → IC=+0.268 (n=1480)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0114 (IC base=+0.233)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.238 (n=4643)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.233)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.235 (n=2973)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.233)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.314 (n=1757)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.233)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.031` → IC=+0.298 (n=2904)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 2.031 (IC base=+0.233)

- **PATRÓN** `volumen_pendiente_norm` > `0.2332` → IC=+0.286 (n=780)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2332 (IC base=+0.233)

- **PATRÓN** `volumen_spike_ratio` > `2.2998` → IC=+0.243 (n=1945)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2998 (IC base=+0.233)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.245 (n=4450)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.233)

- **PATRÓN** `libro_liquidez` > `2060.3986` → IC=+0.239 (n=1475)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2060.3986 (IC base=+0.233)

- **PATRÓN** `sigma_h` < `0.0109` → IC=+0.266 (n=4065)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0109 (IC base=+0.263)

- **PATRÓN** `drift_60min` |x|≤ `0.1301` → IC=+0.291 (n=1792)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1301 (IC base=+0.263)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.272 (n=1508)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.263)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.264 (n=3675)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.263)

- **PATRÓN** `ibs_20min` < `0.4715` → IC=+0.284 (n=3577)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4715 (IC base=+0.263)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.027` → IC=+0.266 (n=4235)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 2.027 (IC base=+0.263)

- **PATRÓN** `volumen_pendiente_norm` < `0.1011` → IC=+0.265 (n=3734)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1011 (IC base=+0.263)

- **PATRÓN** `volumen_pendiente_norm` > `0.2932` → IC=+0.290 (n=566)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2932 (IC base=+0.263)

- **PATRÓN** `volumen_spike_ratio` < `1.5704` → IC=+0.263 (n=1726)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5704 (IC base=+0.263)

- **PATRÓN** `volumen_spike_ratio` > `2.6533` → IC=+0.275 (n=1308)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6533 (IC base=+0.263)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.270 (n=2587)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.03 (IC base=+0.263)

### GBM_LATE_15M_TARDIO#BTC#15min
- **PATRÓN** `sigma_h` < `0.0039` → IC=+0.170 (n=2019)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.85€ cuando `sigma_h` < 0.0039 (IC base=+0.139)

- **PATRÓN** `drift_60min` |x|≤ `0.0866` → IC=+0.143 (n=1530)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.71€ cuando `drift_60min` |x|≤ 0.0866 (IC base=+0.139)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.151 (n=4769)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.76€ cuando `hora_utc` > 5.0 (IC base=+0.139)

- **PATRÓN** `ibs_20min` > `0.2865` → IC=+0.200 (n=4093)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.2865 (IC base=+0.139)

- **PATRÓN** `dist_vwap_pct` > `0.7519` → IC=+0.205 (n=763)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7519 (IC base=+0.139)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.01` → IC=+0.171 (n=710)

  - _Acción_: Kelly boost +0.86€ cuando `sigma_ewma_delta_pct` > 11.01 (IC base=+0.139)

- **PATRÓN** `volumen_regimen` < `0.6277` → IC=+0.155 (n=1528)

  - _Acción_: Kelly boost +0.77€ cuando `volumen_regimen` < 0.6277 (IC base=+0.139)

- **PATRÓN** `volumen_regimen` > `1.061` → IC=+0.142 (n=2077)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_regimen` > 1.061 (IC base=+0.139)

- **PATRÓN** `volumen_pendiente_norm` > `0.2748` → IC=+0.186 (n=639)

  - _Acción_: Kelly boost +0.93€ cuando `volumen_pendiente_norm` > 0.2748 (IC base=+0.139)

- **PATRÓN** `volumen_spike_ratio` < `2.1814` → IC=+0.144 (n=3970)

  - _Acción_: Kelly boost +0.72€ cuando `volumen_spike_ratio` < 2.1814 (IC base=+0.139)

- **PATRÓN** `volumen_spike_ratio` > `1.5244` → IC=+0.144 (n=4031)

  - _Acción_: Kelly boost +0.72€ cuando `volumen_spike_ratio` > 1.5244 (IC base=+0.139)

- **PATRÓN** `ballena_activa_n` < `393.0` → IC=+0.145 (n=4457)

  - _Acción_: Kelly boost +0.73€ cuando `ballena_activa_n` < 393.0 (IC base=+0.139)

- **PATRÓN** `sigma_h` < `0.0062` → IC=+0.171 (n=3548)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.85€ cuando `sigma_h` < 0.0062 (IC base=+0.148)

- **PATRÓN** `drift_60min` |x|≤ `0.0858` → IC=+0.174 (n=1344)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.87€ cuando `drift_60min` |x|≤ 0.0858 (IC base=+0.148)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.170 (n=1480)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.85€ cuando `hora_utc` > 17.0 (IC base=+0.148)

- **PATRÓN** `ibs_20min` < `0.3214` → IC=+0.233 (n=2684)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3214 (IC base=+0.148)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.998` → IC=+0.148 (n=1893)

  - _Acción_: Kelly boost +0.74€ cuando `sigma_ewma_delta_pct` > 2.998 (IC base=+0.148)

- **PATRÓN** `sigma_ewma_delta_pct` < `6.188` → IC=+0.151 (n=4114)

  - _Acción_: Kelly boost +0.75€ cuando `sigma_ewma_delta_pct` < 6.188 (IC base=+0.148)

- **PATRÓN** `volumen_regimen` < `1.0382` → IC=+0.158 (n=3541)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_regimen` < 1.0382 (IC base=+0.148)

- **PATRÓN** `volumen_pendiente_norm` > `0.2225` → IC=+0.202 (n=735)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2225 (IC base=+0.148)

- **PATRÓN** `volumen_spike_ratio` < `2.4505` → IC=+0.149 (n=3912)

  - _Acción_: Kelly boost +0.75€ cuando `volumen_spike_ratio` < 2.4505 (IC base=+0.148)

- **PATRÓN** `volumen_spike_ratio` > `2.1435` → IC=+0.160 (n=1774)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_spike_ratio` > 2.1435 (IC base=+0.148)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.149 (n=5212)

  - _Acción_: Kelly boost +0.75€ cuando `libro_spread` < 0.01 (IC base=+0.148)

- **PATRÓN** `ballena_activa_n` < `210.0` → IC=+0.183 (n=1280)

  - _Acción_: Kelly boost +0.92€ cuando `ballena_activa_n` < 210.0 (IC base=+0.148)

### GBM_LATE_15M_TARDIO#DOGE#15min
- **PATRÓN** `sigma_h` > `0.0121` → IC=+0.242 (n=2094)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0121 (IC base=+0.224)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.234 (n=4849)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.224)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.224 (n=4117)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.224)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.298 (n=1717)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.224)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.854` → IC=+0.313 (n=1034)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.854 (IC base=+0.224)

- **PATRÓN** `volumen_pendiente_norm` > `0.3515` → IC=+0.240 (n=601)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3515 (IC base=+0.224)

- **PATRÓN** `volumen_spike_ratio` > `2.7827` → IC=+0.242 (n=2054)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7827 (IC base=+0.224)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.229 (n=5265)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.224)

- **PATRÓN** `libro_liquidez` > `1897.303` → IC=+0.237 (n=2094)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1897.303 (IC base=+0.224)

- **PATRÓN** `sigma_h` < `0.0083` → IC=+0.248 (n=1962)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0083 (IC base=+0.243)

- **PATRÓN** `drift_60min` |x|≤ `0.1872` → IC=+0.260 (n=1961)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1872 (IC base=+0.243)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.263 (n=1682)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.243)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.247 (n=2042)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.243)

- **PATRÓN** `ibs_20min` < `0.0719` → IC=+0.294 (n=1486)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0719 (IC base=+0.243)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.847` → IC=+0.303 (n=459)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.847 (IC base=+0.243)

- **PATRÓN** `volumen_pendiente_norm` > `0.3488` → IC=+0.291 (n=664)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3488 (IC base=+0.243)

- **PATRÓN** `volumen_spike_ratio` > `3.3111` → IC=+0.261 (n=1441)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 3.3111 (IC base=+0.243)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.249 (n=1989)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.243)

- **PATRÓN** `libro_liquidez` > `1986.5254` → IC=+0.253 (n=1486)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1986.5254 (IC base=+0.243)

### GBM_LATE_15M_TARDIO#ETH#15min
- **PATRÓN** `sigma_h` < `0.004` → IC=+0.190 (n=1609)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.95€ cuando `sigma_h` < 0.004 (IC base=+0.140)

- **PATRÓN** `drift_60min` |x|≤ `0.3642` → IC=+0.148 (n=4228)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.74€ cuando `drift_60min` |x|≤ 0.3642 (IC base=+0.140)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.151 (n=4986)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.75€ cuando `hora_utc` > 5.0 (IC base=+0.140)

- **PATRÓN** `ibs_20min` > `0.8733` → IC=+0.264 (n=1602)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8733 (IC base=+0.140)

- **PATRÓN** `dist_vwap_pct` > `0.1548` → IC=+0.169 (n=2331)

  - _Acción_: Kelly boost +0.85€ cuando `dist_vwap_pct` > 0.1548 (IC base=+0.140)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.064` → IC=+0.170 (n=708)

  - _Acción_: Kelly boost +0.85€ cuando `sigma_ewma_delta_pct` > 11.064 (IC base=+0.140)

- **PATRÓN** `volumen_regimen` < `0.6123` → IC=+0.160 (n=1602)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_regimen` < 0.6123 (IC base=+0.140)

- **PATRÓN** `volumen_pendiente_norm` > `0.2816` → IC=+0.205 (n=635)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2816 (IC base=+0.140)

- **PATRÓN** `volumen_spike_ratio` < `1.5216` → IC=+0.153 (n=2070)

  - _Acción_: Kelly boost +0.77€ cuando `volumen_spike_ratio` < 1.5216 (IC base=+0.140)

- **PATRÓN** `volumen_spike_ratio` > `2.1678` → IC=+0.147 (n=2133)

  - _Acción_: Kelly boost +0.73€ cuando `volumen_spike_ratio` > 2.1678 (IC base=+0.140)

- **PATRÓN** `libro_liquidez` > `5936.5261` → IC=+0.227 (n=2178)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 5936.5261 (IC base=+0.140)

- **PATRÓN** `ballena_activa_n` < `86.0` → IC=+0.143 (n=3120)

  - _Acción_: Kelly boost +0.72€ cuando `ballena_activa_n` < 86.0 (IC base=+0.140)

- **PATRÓN** `sigma_h` < `0.0083` → IC=+0.170 (n=4104)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.85€ cuando `sigma_h` < 0.0083 (IC base=+0.152)

- **PATRÓN** `drift_60min` |x|≤ `0.4666` → IC=+0.162 (n=4103)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.81€ cuando `drift_60min` |x|≤ 0.4666 (IC base=+0.152)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.179 (n=1507)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.90€ cuando `hora_utc` > 17.0 (IC base=+0.152)

- **PATRÓN** `ibs_20min` < `0.3475` → IC=+0.239 (n=2735)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3475 (IC base=+0.152)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.033` → IC=+0.158 (n=822)

  - _Acción_: Kelly boost +0.79€ cuando `sigma_ewma_delta_pct` > 9.033 (IC base=+0.152)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.048` → IC=+0.155 (n=3584)

  - _Acción_: Kelly boost +0.78€ cuando `sigma_ewma_delta_pct` < 3.048 (IC base=+0.152)

- **PATRÓN** `volumen_regimen` < `0.6808` → IC=+0.166 (n=1805)

  - _Acción_: Kelly boost +0.83€ cuando `volumen_regimen` < 0.6808 (IC base=+0.152)

- **PATRÓN** `volumen_pendiente_norm` > `0.293` → IC=+0.202 (n=532)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.293 (IC base=+0.152)

- **PATRÓN** `volumen_spike_ratio` < `2.2116` → IC=+0.156 (n=3503)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_spike_ratio` < 2.2116 (IC base=+0.152)

- **PATRÓN** `volumen_spike_ratio` > `1.5325` → IC=+0.158 (n=3556)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_spike_ratio` > 1.5325 (IC base=+0.152)

- **PATRÓN** `libro_liquidez` > `6732.932` → IC=+0.217 (n=1367)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 6732.932 (IC base=+0.152)

- **PATRÓN** `ballena_activa_n` < `89.0` → IC=+0.167 (n=2688)

  - _Acción_: Kelly boost +0.83€ cuando `ballena_activa_n` < 89.0 (IC base=+0.152)

### GBM_LATE_15M_TARDIO#SOL#15min
- **PATRÓN** `sigma_h` > `0.01` → IC=+0.143 (n=3259)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.72€ cuando `sigma_h` > 0.01 (IC base=+0.123)

- **PATRÓN** `hora_utc` > `11.0` → IC=+0.151 (n=3459)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.75€ cuando `hora_utc` > 11.0 (IC base=+0.123)

- **PATRÓN** `ibs_20min` > `0.5185` → IC=+0.211 (n=4365)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.5185 (IC base=+0.123)

- **PATRÓN** `dist_vwap_pct` > `1.0632` → IC=+0.198 (n=799)

  - _Acción_: Kelly boost +0.99€ cuando `dist_vwap_pct` > 1.0632 (IC base=+0.123)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.208` → IC=+0.270 (n=1243)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.208 (IC base=+0.123)

- **PATRÓN** `volumen_regimen` < `1.2099` → IC=+0.129 (n=4885)

  - _Acción_: Kelly boost +0.65€ cuando `volumen_regimen` < 1.2099 (IC base=+0.123)

- **PATRÓN** `volumen_pendiente_norm` < `0.0766` → IC=+0.124 (n=4435)

  - _Acción_: Kelly boost +0.62€ cuando `volumen_pendiente_norm` < 0.0766 (IC base=+0.123)

- **PATRÓN** `volumen_pendiente_norm` > `0.2825` → IC=+0.161 (n=614)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_pendiente_norm` > 0.2825 (IC base=+0.123)

- **PATRÓN** `volumen_spike_ratio` < `2.536` → IC=+0.128 (n=4775)

  - _Acción_: Kelly boost +0.64€ cuando `volumen_spike_ratio` < 2.536 (IC base=+0.123)

- **PATRÓN** `libro_liquidez` > `2461.2569` → IC=+0.224 (n=2215)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2461.2569 (IC base=+0.123)

- **PATRÓN** `sigma_h` < `0.0113` → IC=+0.160 (n=4027)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.80€ cuando `sigma_h` < 0.0113 (IC base=+0.138)

- **PATRÓN** `drift_60min` |x|≤ `0.1433` → IC=+0.152 (n=1524)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.76€ cuando `drift_60min` |x|≤ 0.1433 (IC base=+0.138)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.150 (n=4712)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.75€ cuando `hora_utc` > 5.0 (IC base=+0.138)

- **PATRÓN** `ibs_20min` < `0.5417` → IC=+0.247 (n=4023)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.5417 (IC base=+0.138)

- **PATRÓN** `dist_vwap_pct` < `0.2301` → IC=+0.152 (n=4239)

  - _Acción_: Kelly boost +0.76€ cuando `dist_vwap_pct` < 0.2301 (IC base=+0.138)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.03` → IC=+0.163 (n=4442)

  - _Acción_: Kelly boost +0.82€ cuando `sigma_ewma_delta_pct` < 3.03 (IC base=+0.138)

- **PATRÓN** `volumen_regimen` < `1.193` → IC=+0.144 (n=4570)

  - _Acción_: Kelly boost +0.72€ cuando `volumen_regimen` < 1.193 (IC base=+0.138)

- **PATRÓN** `volumen_pendiente_norm` > `0.2845` → IC=+0.204 (n=590)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2845 (IC base=+0.138)

- **PATRÓN** `volumen_spike_ratio` < `1.4464` → IC=+0.166 (n=1459)

  - _Acción_: Kelly boost +0.83€ cuando `volumen_spike_ratio` < 1.4464 (IC base=+0.138)

- **PATRÓN** `volumen_spike_ratio` > `2.5297` → IC=+0.147 (n=1459)

  - _Acción_: Kelly boost +0.74€ cuando `volumen_spike_ratio` > 2.5297 (IC base=+0.138)

- **PATRÓN** `libro_liquidez` > `2630.2736` → IC=+0.226 (n=1524)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2630.2736 (IC base=+0.138)

### GBM_LATE_15M_TARDIO#XRP#15min
- **PATRÓN** `sigma_h` > `0.0106` → IC=+0.253 (n=4463)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0106 (IC base=+0.235)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.240 (n=4663)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.235)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.238 (n=3991)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.235)

- **PATRÓN** `ibs_20min` > `0.9892` → IC=+0.299 (n=1487)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9892 (IC base=+0.235)

- **PATRÓN** `dist_vwap_pct` > `0.2057` → IC=+0.249 (n=2239)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2057 (IC base=+0.235)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.863` → IC=+0.297 (n=813)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.863 (IC base=+0.235)

- **PATRÓN** `volumen_regimen` < `1.2138` → IC=+0.236 (n=4462)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.2138 (IC base=+0.235)

- **PATRÓN** `volumen_regimen` > `0.6381` → IC=+0.241 (n=4462)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6381 (IC base=+0.235)

- **PATRÓN** `volumen_pendiente_norm` > `0.2988` → IC=+0.264 (n=569)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2988 (IC base=+0.235)

- **PATRÓN** `volumen_spike_ratio` > `2.5687` → IC=+0.257 (n=1459)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.5687 (IC base=+0.235)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.236 (n=2748)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.235)

- **PATRÓN** `libro_liquidez` > `2995.7448` → IC=+0.237 (n=1487)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2995.7448 (IC base=+0.235)

- **PATRÓN** `sigma_h` > `0.0242` → IC=+0.268 (n=1544)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0242 (IC base=+0.244)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.250 (n=4357)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 7.0 (IC base=+0.244)

- **PATRÓN** `ibs_20min` < `0.1408` → IC=+0.302 (n=2037)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.1408 (IC base=+0.244)

- **PATRÓN** `dist_vwap_pct` > `1.1964` → IC=+0.252 (n=582)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.1964 (IC base=+0.244)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.795` → IC=+0.283 (n=841)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.795 (IC base=+0.244)

- **PATRÓN** `volumen_regimen` < `0.6344` → IC=+0.248 (n=1544)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6344 (IC base=+0.244)

- **PATRÓN** `volumen_regimen` > `1.2188` → IC=+0.268 (n=1543)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2188 (IC base=+0.244)

- **PATRÓN** `volumen_pendiente_norm` > `0.291` → IC=+0.310 (n=636)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.291 (IC base=+0.244)

- **PATRÓN** `volumen_spike_ratio` > `1.5567` → IC=+0.247 (n=3942)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5567 (IC base=+0.244)

### GBM_LATE_5M
- **PATRÓN** `sigma_h` < `0.0109` → IC=+0.236 (n=6873)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0109 (IC base=+0.229)

- **PATRÓN** `drift_60min` |x|≤ `0.5487` → IC=+0.236 (n=7807)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.5487 (IC base=+0.229)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.237 (n=7826)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.229)

- **PATRÓN** `ibs_20min` > `0.9278` → IC=+0.260 (n=2604)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9278 (IC base=+0.229)

- **PATRÓN** `dist_vwap_pct` < `0.4645` → IC=+0.234 (n=5516)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.4645 (IC base=+0.229)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.434` → IC=+0.240 (n=2618)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.434 (IC base=+0.229)

- **PATRÓN** `volumen_regimen` < `0.704` → IC=+0.238 (n=2426)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.704 (IC base=+0.229)

- **PATRÓN** `volumen_regimen` > `0.8777` → IC=+0.231 (n=3676)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.8777 (IC base=+0.229)

- **PATRÓN** `volumen_pendiente_norm` > `0.1653` → IC=+0.244 (n=2184)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1653 (IC base=+0.229)

- **PATRÓN** `volumen_spike_ratio` < `1.4531` → IC=+0.239 (n=2562)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4531 (IC base=+0.229)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.233 (n=5476)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.229)

- **PATRÓN** `libro_liquidez` > `3757.86` → IC=+0.239 (n=5205)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3757.86 (IC base=+0.229)

- **PATRÓN** `sigma_h` < `0.0048` → IC=+0.229 (n=1896)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0048 (IC base=+0.210)

- **PATRÓN** `sigma_h` > `0.0077` → IC=+0.213 (n=3790)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0077 (IC base=+0.210)

- **PATRÓN** `drift_60min` |x|≤ `0.5384` → IC=+0.217 (n=5682)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.5384 (IC base=+0.210)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.227 (n=1934)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.210)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.218 (n=2594)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.210)

- **PATRÓN** `ibs_20min` < `0.6122` → IC=+0.215 (n=5000)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6122 (IC base=+0.210)

- **PATRÓN** `dist_vwap_pct` > `0.7189` → IC=+0.215 (n=974)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7189 (IC base=+0.210)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.673` → IC=+0.223 (n=5186)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 3.673 (IC base=+0.210)

- **PATRÓN** `volumen_regimen` < `1.255` → IC=+0.208 (n=5058)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.255 (IC base=+0.210)

- **PATRÓN** `volumen_pendiente_norm` < `0.0999` → IC=+0.213 (n=5256)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0999 (IC base=+0.210)

- **PATRÓN** `volumen_pendiente_norm` > `0.2286` → IC=+0.212 (n=1142)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2286 (IC base=+0.210)

- **PATRÓN** `volumen_spike_ratio` < `1.5469` → IC=+0.212 (n=2463)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5469 (IC base=+0.210)

- **PATRÓN** `volumen_spike_ratio` > `1.8305` → IC=+0.220 (n=3732)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8305 (IC base=+0.210)

- **PATRÓN** `ballena_activa_n` < `46.0` → IC=+0.234 (n=3756)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 46.0 (IC base=+0.210)

### GBM_LATE_5M#BTC#5min
- **PATRÓN** `sigma_h` < `0.0048` → IC=+0.285 (n=672)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0048 (IC base=+0.277)

- **PATRÓN** `drift_60min` |x|≤ `0.0885` → IC=+0.305 (n=336)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0885 (IC base=+0.277)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.285 (n=1009)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.277)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.278 (n=1011)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 17.0 (IC base=+0.277)

- **PATRÓN** `ibs_20min` < `0.1395` → IC=+0.299 (n=336)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.1395 (IC base=+0.277)

- **PATRÓN** `dist_vwap_pct` < `0.2022` → IC=+0.289 (n=934)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.2022 (IC base=+0.277)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.122` → IC=+0.300 (n=113)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 10.122 (IC base=+0.277)

- **PATRÓN** `volumen_regimen` < `1.2303` → IC=+0.286 (n=1006)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.2303 (IC base=+0.277)

- **PATRÓN** `volumen_regimen` > `0.8784` → IC=+0.287 (n=670)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.8784 (IC base=+0.277)

- **PATRÓN** `volumen_pendiente_norm` > `0.2836` → IC=+0.344 (n=145)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2836 (IC base=+0.277)

- **PATRÓN** `volumen_spike_ratio` < `2.4917` → IC=+0.287 (n=1000)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.4917 (IC base=+0.277)

- **PATRÓN** `volumen_spike_ratio` > `1.4169` → IC=+0.276 (n=1000)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.4169 (IC base=+0.277)

- **PATRÓN** `libro_liquidez` > `15027.261` → IC=+0.286 (n=456)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 15027.261 (IC base=+0.277)

- **PATRÓN** `sigma_h` < `0.0033` → IC=+0.258 (n=531)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0033 (IC base=+0.171)

- **PATRÓN** `drift_60min` |x|≤ `0.3961` → IC=+0.187 (n=1592)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.93€ cuando `drift_60min` |x|≤ 0.3961 (IC base=+0.171)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.214 (n=586)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.171)

- **PATRÓN** `hora_utc` < `5.0` → IC=+0.171 (n=597)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.86€ cuando `hora_utc` < 5.0 (IC base=+0.171)

- **PATRÓN** `ibs_20min` < `0.0438` → IC=+0.192 (n=531)

  - _Acción_: Kelly boost +0.96€ cuando `ibs_20min` < 0.0438 (IC base=+0.171)

- **PATRÓN** `dist_vwap_pct` > `0.365` → IC=+0.175 (n=340)

  - _Acción_: Kelly boost +0.88€ cuando `dist_vwap_pct` > 0.365 (IC base=+0.171)

- **PATRÓN** `sigma_ewma_delta_pct` < `6.361` → IC=+0.190 (n=1567)

  - _Acción_: Kelly boost +0.95€ cuando `sigma_ewma_delta_pct` < 6.361 (IC base=+0.171)

- **PATRÓN** `volumen_regimen` < `1.0941` → IC=+0.186 (n=1402)

  - _Acción_: Kelly boost +0.93€ cuando `volumen_regimen` < 1.0941 (IC base=+0.171)

- **PATRÓN** `volumen_pendiente_norm` > `0.1523` → IC=+0.190 (n=488)

  - _Acción_: Kelly boost +0.95€ cuando `volumen_pendiente_norm` > 0.1523 (IC base=+0.171)

- **PATRÓN** `volumen_spike_ratio` < `2.5044` → IC=+0.176 (n=1584)

  - _Acción_: Kelly boost +0.88€ cuando `volumen_spike_ratio` < 2.5044 (IC base=+0.171)

- **PATRÓN** `volumen_spike_ratio` > `1.8093` → IC=+0.176 (n=1056)

  - _Acción_: Kelly boost +0.88€ cuando `volumen_spike_ratio` > 1.8093 (IC base=+0.171)

- **PATRÓN** `ballena_activa_n` < `704.0` → IC=+0.187 (n=1546)

  - _Acción_: Kelly boost +0.94€ cuando `ballena_activa_n` < 704.0 (IC base=+0.171)

### GBM_LATE_5M#DOGE#5min
- **PATRÓN** `sigma_h` > `0.013` → IC=+0.230 (n=405)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.013 (IC base=+0.206)

- **PATRÓN** `drift_60min` |x|≤ `0.6321` → IC=+0.214 (n=1216)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.6321 (IC base=+0.206)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.219 (n=1155)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 7.0 (IC base=+0.206)

- **PATRÓN** `ibs_20min` < `0.7` → IC=+0.218 (n=811)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.7 (IC base=+0.206)

- **PATRÓN** `ibs_20min` > `0.976` → IC=+0.252 (n=405)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.976 (IC base=+0.206)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.32` → IC=+0.244 (n=447)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.32 (IC base=+0.206)

- **PATRÓN** `volumen_pendiente_norm` > `0.2058` → IC=+0.250 (n=338)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2058 (IC base=+0.206)

- **PATRÓN** `volumen_spike_ratio` < `3.35` → IC=+0.209 (n=1212)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 3.35 (IC base=+0.206)

- **PATRÓN** `volumen_spike_ratio` > `1.7994` → IC=+0.211 (n=1083)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.7994 (IC base=+0.206)

- **PATRÓN** `libro_liquidez` > `2757.065` → IC=+0.224 (n=552)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2757.065 (IC base=+0.206)

- **PATRÓN** `sigma_h` < `0.009` → IC=+0.298 (n=102)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.009 (IC base=+0.275)

- **PATRÓN** `sigma_h` > `0.0139` → IC=+0.300 (n=78)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0139 (IC base=+0.275)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.305 (n=239)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 4.0 (IC base=+0.275)

- **PATRÓN** `ibs_20min` < `0.6296` → IC=+0.316 (n=204)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6296 (IC base=+0.275)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.493` → IC=+0.318 (n=42)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 6.493 (IC base=+0.275)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.233` → IC=+0.283 (n=224)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 3.233 (IC base=+0.275)

- **PATRÓN** `volumen_pendiente_norm` < `0.1375` → IC=+0.314 (n=213)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1375 (IC base=+0.275)

- **PATRÓN** `volumen_spike_ratio` > `2.8775` → IC=+0.313 (n=105)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.8775 (IC base=+0.275)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.289 (n=197)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.275)

- **PATRÓN** `libro_liquidez` > `2953.542` → IC=+0.333 (n=106)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2953.542 (IC base=+0.275)

### GBM_LATE_5M#ETH#5min
- **PATRÓN** `sigma_h` < `0.0087` → IC=+0.224 (n=2103)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0087 (IC base=+0.217)

- **PATRÓN** `drift_60min` |x|≤ `0.474` → IC=+0.223 (n=2101)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.474 (IC base=+0.217)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.246 (n=730)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.217)

- **PATRÓN** `ibs_20min` < `0.4661` → IC=+0.233 (n=1401)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4661 (IC base=+0.217)

- **PATRÓN** `ibs_20min` > `0.8303` → IC=+0.217 (n=701)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8303 (IC base=+0.217)

- **PATRÓN** `sigma_ewma_delta_pct` < `6.23` → IC=+0.222 (n=2137)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 6.23 (IC base=+0.217)

- **PATRÓN** `volumen_regimen` < `0.861` → IC=+0.219 (n=1401)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.861 (IC base=+0.217)

- **PATRÓN** `volumen_regimen` > `1.0641` → IC=+0.222 (n=953)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0641 (IC base=+0.217)

- **PATRÓN** `volumen_pendiente_norm` < `0.098` → IC=+0.218 (n=1952)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.098 (IC base=+0.217)

- **PATRÓN** `volumen_pendiente_norm` > `0.1582` → IC=+0.219 (n=595)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1582 (IC base=+0.217)

- **PATRÓN** `volumen_spike_ratio` < `1.4027` → IC=+0.235 (n=685)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4027 (IC base=+0.217)

- **PATRÓN** `volumen_spike_ratio` > `1.4931` → IC=+0.217 (n=1834)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.4931 (IC base=+0.217)

- **PATRÓN** `sigma_h` < `0.0045` → IC=+0.249 (n=568)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0045 (IC base=+0.203)

- **PATRÓN** `drift_60min` |x|≤ `0.511` → IC=+0.217 (n=1696)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.511 (IC base=+0.203)

- **PATRÓN** `hora_utc` > `16.0` → IC=+0.213 (n=628)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 16.0 (IC base=+0.203)

- **PATRÓN** `hora_utc` < `10.0` → IC=+0.214 (n=1138)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 10.0 (IC base=+0.203)

- **PATRÓN** `ibs_20min` > `0.0863` → IC=+0.209 (n=1696)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.0863 (IC base=+0.203)

- **PATRÓN** `dist_vwap_pct` > `0.7287` → IC=+0.216 (n=333)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7287 (IC base=+0.203)

- **PATRÓN** `sigma_ewma_delta_pct` < `4.202` → IC=+0.207 (n=1551)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 4.202 (IC base=+0.203)

- **PATRÓN** `volumen_regimen` < `1.2534` → IC=+0.209 (n=1696)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.2534 (IC base=+0.203)

- **PATRÓN** `volumen_regimen` > `0.7178` → IC=+0.207 (n=1515)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.7178 (IC base=+0.203)

- **PATRÓN** `volumen_pendiente_norm` > `0.0731` → IC=+0.224 (n=701)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0731 (IC base=+0.203)

- **PATRÓN** `volumen_spike_ratio` < `2.1617` → IC=+0.206 (n=1462)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.1617 (IC base=+0.203)

- **PATRÓN** `volumen_spike_ratio` > `1.7691` → IC=+0.206 (n=1107)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.7691 (IC base=+0.203)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.207 (n=2191)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.203)

- **PATRÓN** `libro_liquidez` > `6966.5244` → IC=+0.216 (n=1515)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 6966.5244 (IC base=+0.203)

- **PATRÓN** `ballena_activa_n` < `96.0` → IC=+0.208 (n=1687)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 96.0 (IC base=+0.203)

### GBM_LATE_5M#SOL#5min
- **PATRÓN** `sigma_h` < `0.0105` → IC=+0.242 (n=925)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0105 (IC base=+0.230)

- **PATRÓN** `sigma_h` > `0.0135` → IC=+0.240 (n=463)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0135 (IC base=+0.230)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.260 (n=1240)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.230)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.306 (n=463)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.230)

- **PATRÓN** `dist_vwap_pct` > `1.0964` → IC=+0.254 (n=286)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.0964 (IC base=+0.230)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.166` → IC=+0.286 (n=353)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.166 (IC base=+0.230)

- **PATRÓN** `volumen_regimen` < `0.6416` → IC=+0.260 (n=464)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6416 (IC base=+0.230)

- **PATRÓN** `volumen_regimen` > `1.2487` → IC=+0.233 (n=462)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2487 (IC base=+0.230)

- **PATRÓN** `volumen_pendiente_norm` < `0.1062` → IC=+0.232 (n=1274)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1062 (IC base=+0.230)

- **PATRÓN** `volumen_pendiente_norm` > `0.2775` → IC=+0.257 (n=204)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2775 (IC base=+0.230)

- **PATRÓN** `volumen_spike_ratio` < `2.5258` → IC=+0.238 (n=1353)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.5258 (IC base=+0.230)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.232 (n=1563)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.230)

- **PATRÓN** `libro_liquidez` > `3398.8602` → IC=+0.254 (n=1239)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3398.8602 (IC base=+0.230)

- **PATRÓN** `sigma_h` > `0.008` → IC=+0.246 (n=1083)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.008 (IC base=+0.236)

- **PATRÓN** `drift_60min` |x|≤ `0.5384` → IC=+0.239 (n=953)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.5384 (IC base=+0.236)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.238 (n=990)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.236)

- **PATRÓN** `hora_utc` < `10.0` → IC=+0.251 (n=756)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 10.0 (IC base=+0.236)

- **PATRÓN** `ibs_20min` < `0.6463` → IC=+0.260 (n=953)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6463 (IC base=+0.236)

- **PATRÓN** `dist_vwap_pct` > `0.5619` → IC=+0.237 (n=386)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.5619 (IC base=+0.236)

- **PATRÓN** `dist_vwap_pct` < `0.8911` → IC=+0.239 (n=1157)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.8911 (IC base=+0.236)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.087` → IC=+0.254 (n=1024)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 3.087 (IC base=+0.236)

- **PATRÓN** `volumen_regimen` < `0.7429` → IC=+0.239 (n=477)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.7429 (IC base=+0.236)

- **PATRÓN** `volumen_regimen` > `0.6582` → IC=+0.237 (n=1083)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6582 (IC base=+0.236)

- **PATRÓN** `volumen_pendiente_norm` < `0.0805` → IC=+0.245 (n=930)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0805 (IC base=+0.236)

- **PATRÓN** `volumen_spike_ratio` < `1.4824` → IC=+0.243 (n=352)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4824 (IC base=+0.236)

- **PATRÓN** `volumen_spike_ratio` > `1.8739` → IC=+0.256 (n=703)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8739 (IC base=+0.236)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.247 (n=1231)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.236)

- **PATRÓN** `libro_liquidez` > `4648.1698` → IC=+0.269 (n=361)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 4648.1698 (IC base=+0.236)

### GBM_LATE_60M
- **PATRÓN** `sigma_h` < `0.0044` → IC=+0.138 (n=1052)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.69€ cuando `sigma_h` < 0.0044 (IC base=+0.086)

- **PATRÓN** `hora_utc` > `16.0` → IC=+0.125 (n=1445)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.62€ cuando `hora_utc` > 16.0 (IC base=+0.086)

- **PATRÓN** `ibs_20min` > `0.5516` → IC=+0.165 (n=2733)

  - _Acción_: Kelly boost +0.82€ cuando `ibs_20min` > 0.5516 (IC base=+0.086)

- **PATRÓN** `dist_vwap_pct` > `0.8752` → IC=+0.198 (n=485)

  - _Acción_: Kelly boost +0.99€ cuando `dist_vwap_pct` > 0.8752 (IC base=+0.086)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.248` → IC=+0.155 (n=667)

  - _Acción_: Kelly boost +0.77€ cuando `sigma_ewma_delta_pct` > 10.248 (IC base=+0.086)

- **PATRÓN** `volumen_pendiente_norm` > `0.2779` → IC=+0.122 (n=432)

  - _Acción_: Kelly boost +0.61€ cuando `volumen_pendiente_norm` > 0.2779 (IC base=+0.086)

- **PATRÓN** `sigma_h` > `0.0072` → IC=+0.131 (n=1724)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.65€ cuando `sigma_h` > 0.0072 (IC base=+0.111)

- **PATRÓN** `ibs_20min` < `0.5775` → IC=+0.188 (n=2508)

  - _Acción_: Kelly boost +0.94€ cuando `ibs_20min` < 0.5775 (IC base=+0.111)

- **PATRÓN** `dist_vwap_pct` < `0.1616` → IC=+0.125 (n=2236)

  - _Acción_: Kelly boost +0.62€ cuando `dist_vwap_pct` < 0.1616 (IC base=+0.111)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.538` → IC=+0.142 (n=1118)

  - _Acción_: Kelly boost +0.71€ cuando `sigma_ewma_delta_pct` > 2.538 (IC base=+0.111)

- **PATRÓN** `sigma_ewma_delta_pct` < `5.279` → IC=+0.127 (n=2546)

  - _Acción_: Kelly boost +0.64€ cuando `sigma_ewma_delta_pct` < 5.279 (IC base=+0.111)

- **PATRÓN** `volumen_regimen` > `1.105` → IC=+0.149 (n=744)

  - _Acción_: Kelly boost +0.74€ cuando `volumen_regimen` > 1.105 (IC base=+0.111)

- **PATRÓN** `volumen_pendiente_norm` > `0.1538` → IC=+0.198 (n=706)

  - _Acción_: Kelly boost +0.99€ cuando `volumen_pendiente_norm` > 0.1538 (IC base=+0.111)

- **PATRÓN** `volumen_spike_ratio` < `1.4264` → IC=+0.135 (n=807)

  - _Acción_: Kelly boost +0.68€ cuando `volumen_spike_ratio` < 1.4264 (IC base=+0.111)

- **PATRÓN** `volumen_spike_ratio` > `1.8181` → IC=+0.131 (n=1614)

  - _Acción_: Kelly boost +0.65€ cuando `volumen_spike_ratio` > 1.8181 (IC base=+0.111)

### GBM_LATE_60M#BTC#60min
- **FILTRO** `ibs_20min` < `0.5673` → IC=-0.120 (n=359)

  - _Acción_: SKIP cuando `ibs_20min` < 0.5673
  - _Potencial_: sin este filtro IC_bueno=+0.156 (n=731)

- **PATRÓN** `sigma_h` < `0.0058` → IC=+0.123 (n=748)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.61€ cuando `sigma_h` < 0.0058 (IC base=+0.065)

- **PATRÓN** `ibs_20min` > `0.5673` → IC=+0.156 (n=731)

  - _Acción_: Kelly boost +0.78€ cuando `ibs_20min` > 0.5673 (IC base=+0.065)

- **PATRÓN** `dist_vwap_pct` > `0.3201` → IC=+0.186 (n=250)

  - _Acción_: Kelly boost +0.93€ cuando `dist_vwap_pct` > 0.3201 (IC base=+0.065)

- **PATRÓN** `ibs_20min` < `0.0621` → IC=+0.244 (n=346)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0621 (IC base=+0.056)

- **PATRÓN** `volumen_pendiente_norm` > `0.2129` → IC=+0.167 (n=160)

  - _Acción_: Kelly boost +0.83€ cuando `volumen_pendiente_norm` > 0.2129 (IC base=+0.056)

### GBM_LATE_60M#ETH#60min
- **PATRÓN** `sigma_h` < `0.0044` → IC=+0.157 (n=395)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.79€ cuando `sigma_h` < 0.0044 (IC base=+0.067)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.137 (n=340)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.69€ cuando `hora_utc` > 17.0 (IC base=+0.067)

- **PATRÓN** `ibs_20min` > `0.52` → IC=+0.162 (n=769)

  - _Acción_: Kelly boost +0.81€ cuando `ibs_20min` > 0.52 (IC base=+0.067)

- **PATRÓN** `dist_vwap_pct` > `0.1925` → IC=+0.161 (n=364)

  - _Acción_: Kelly boost +0.81€ cuando `dist_vwap_pct` > 0.1925 (IC base=+0.067)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.996` → IC=+0.168 (n=188)

  - _Acción_: Kelly boost +0.84€ cuando `sigma_ewma_delta_pct` > 11.996 (IC base=+0.067)

- **PATRÓN** `ibs_20min` < `0.309` → IC=+0.229 (n=430)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.309 (IC base=+0.052)

- **PATRÓN** `volumen_pendiente_norm` > `0.2027` → IC=+0.140 (n=123)

  - _Acción_: Kelly boost +0.70€ cuando `volumen_pendiente_norm` > 0.2027 (IC base=+0.052)

### GBM_LATE_60M#SOL#60min
- **PATRÓN** `ibs_20min` > `0.7143` → IC=+0.145 (n=665)

  - _Acción_: Kelly boost +0.72€ cuando `ibs_20min` > 0.7143 (IC base=+0.044)

- **PATRÓN** `dist_vwap_pct` > `0.7683` → IC=+0.167 (n=235)

  - _Acción_: Kelly boost +0.83€ cuando `dist_vwap_pct` > 0.7683 (IC base=+0.044)

- **PATRÓN** `sigma_h` < `0.0102` → IC=+0.184 (n=460)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.92€ cuando `sigma_h` < 0.0102 (IC base=+0.103)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.132 (n=245)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.66€ cuando `hora_utc` > 17.0 (IC base=+0.103)

- **PATRÓN** `ibs_20min` < `0.5106` → IC=+0.199 (n=659)

  - _Acción_: Kelly boost +0.99€ cuando `ibs_20min` < 0.5106 (IC base=+0.103)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.015` → IC=+0.250 (n=102)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 6.015 (IC base=+0.103)

- **PATRÓN** `volumen_regimen` > `1.1221` → IC=+0.189 (n=220)

  - _Acción_: Kelly boost +0.95€ cuando `volumen_regimen` > 1.1221 (IC base=+0.103)

- **PATRÓN** `volumen_pendiente_norm` > `0.2808` → IC=+0.194 (n=83)

  - _Acción_: Kelly boost +0.97€ cuando `volumen_pendiente_norm` > 0.2808 (IC base=+0.103)

- **PATRÓN** `volumen_spike_ratio` > `2.6152` → IC=+0.144 (n=209)

  - _Acción_: Kelly boost +0.72€ cuando `volumen_spike_ratio` > 2.6152 (IC base=+0.103)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.131 (n=353)

  - _Acción_: Kelly boost +0.65€ cuando `libro_spread` < 0.03 (IC base=+0.103)

### GBM_LATE_60M#XRP#60min
- **PATRÓN** `sigma_h` > `0.012` → IC=+0.374 (n=85)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.012 (IC base=+0.289)

- **PATRÓN** `hora_utc` < `18.0` → IC=+0.312 (n=136)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 18.0 (IC base=+0.289)

- **PATRÓN** `ibs_20min` < `0.9079` → IC=+0.298 (n=112)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.9079 (IC base=+0.289)

- **PATRÓN** `ibs_20min` > `0.6044` → IC=+0.328 (n=114)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.6044 (IC base=+0.289)

- **PATRÓN** `dist_vwap_pct` > `0.4579` → IC=+0.387 (n=69)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.4579 (IC base=+0.289)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.738` → IC=+0.304 (n=100)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 2.738 (IC base=+0.289)

- **PATRÓN** `volumen_regimen` < `0.8763` → IC=+0.293 (n=85)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8763 (IC base=+0.289)

- **PATRÓN** `volumen_regimen` > `0.6767` → IC=+0.302 (n=114)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6767 (IC base=+0.289)

- **PATRÓN** `volumen_pendiente_norm` > `0.1895` → IC=+0.353 (n=32)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1895 (IC base=+0.289)

- **PATRÓN** `volumen_spike_ratio` < `3.0062` → IC=+0.319 (n=125)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 3.0062 (IC base=+0.289)

- **PATRÓN** `libro_spread` < `0.07` → IC=+0.301 (n=144)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.07 (IC base=+0.289)

- **PATRÓN** `libro_liquidez` > `1595.8136` → IC=+0.300 (n=58)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1595.8136 (IC base=+0.289)

- **PATRÓN** `sigma_h` > `0.0085` → IC=+0.336 (n=144)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0085 (IC base=+0.330)

- **PATRÓN** `hora_utc` > `8.0` → IC=+0.359 (n=133)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 8.0 (IC base=+0.330)

- **PATRÓN** `ibs_20min` < `0.0552` → IC=+0.363 (n=49)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0552 (IC base=+0.330)

- **PATRÓN** `ibs_20min` > `0.2911` → IC=+0.347 (n=96)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.2911 (IC base=+0.330)

- **PATRÓN** `sigma_ewma_delta_pct` > `4.683` → IC=+0.402 (n=39)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 4.683 (IC base=+0.330)

- **PATRÓN** `volumen_regimen` > `0.8284` → IC=+0.378 (n=96)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.8284 (IC base=+0.330)

- **PATRÓN** `volumen_pendiente_norm` > `0.1656` → IC=+0.413 (n=44)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1656 (IC base=+0.330)

- **PATRÓN** `volumen_spike_ratio` < `1.6093` → IC=+0.377 (n=63)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.6093 (IC base=+0.330)

- **PATRÓN** `volumen_spike_ratio` > `3.2376` → IC=+0.360 (n=48)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 3.2376 (IC base=+0.330)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.343 (n=49)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.03 (IC base=+0.330)

- **PATRÓN** `libro_liquidez` > `1622.237` → IC=+0.400 (n=48)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1622.237 (IC base=+0.330)

### GBM_LATE_60M_FADE
- **FILTRO** `hora_utc` > `7.0` → IC=-0.310 (n=98)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 7.0
  - _Potencial_: sin este filtro IC_bueno=-0.206 (n=338)

- **FILTRO** `dist_vwap_pct` > `0.2646` → IC=-0.289 (n=17)

  - _Acción_: SKIP cuando `dist_vwap_pct` > 0.2646
  - _Potencial_: sin este filtro IC_bueno=-0.226 (n=414)

- **FILTRO** `volumen_regimen` < `0.884` → IC=-0.306 (n=142)

  - _Acción_: SKIP cuando `volumen_regimen` < 0.884
  - _Potencial_: sin este filtro IC_bueno=-0.191 (n=289)

- **FILTRO** `hora_utc` > `10.0` → IC=-0.303 (n=201)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 10.0
  - _Potencial_: sin este filtro IC_bueno=-0.214 (n=204)

- **FILTRO** `dist_vwap_pct` > `0.4617` → IC=-0.405 (n=19)

  - _Acción_: SKIP cuando `dist_vwap_pct` > 0.4617
  - _Potencial_: sin este filtro IC_bueno=-0.260 (n=369)

- **FILTRO** `volumen_pendiente_norm` > `0.0453` → IC=-0.375 (n=30)

  - _Acción_: SKIP cuando `volumen_pendiente_norm` > 0.0453
  - _Potencial_: sin este filtro IC_bueno=-0.241 (n=280)

### GBM_LATE_60M_FADE#BTC#60min
- **FILTRO** `hora_utc` > `8.0` → IC=-0.306 (n=34)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 8.0
  - _Potencial_: sin este filtro IC_bueno=-0.233 (n=103)

- **FILTRO** `ibs_20min` < `0.0329` → IC=-0.306 (n=34)

  - _Acción_: SKIP cuando `ibs_20min` < 0.0329
  - _Potencial_: sin este filtro IC_bueno=-0.233 (n=103)

- **FILTRO** `drift_60min` |x|> `0.1293` → IC=-0.321 (n=54)
  - _Por qué funciona_: drift fuerte en 1h → el movimiento ya está priceado en Polymarket; edge agotado
  - _Acción_: SKIP cuando `drift_60min` |x|> 0.1293
  - _Potencial_: sin este filtro IC_bueno=-0.201 (n=105)

- **FILTRO** `hora_utc` > `8.0` → IC=-0.260 (n=102)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 8.0
  - _Potencial_: sin este filtro IC_bueno=-0.221 (n=59)

### GBM_LATE_60M_FADE#ETH#60min
- **FILTRO** `sigma_h` < `0.0032` → IC=-0.257 (n=35)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0032
  - _Potencial_: sin este filtro IC_bueno=-0.145 (n=105)

- **FILTRO** `hora_utc` < `2.0` → IC=-0.190 (n=27)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 2.0
  - _Potencial_: sin este filtro IC_bueno=-0.170 (n=113)

- **FILTRO** `ibs_20min` < `0.6037` → IC=-0.446 (n=35)

  - _Acción_: SKIP cuando `ibs_20min` < 0.6037
  - _Potencial_: sin este filtro IC_bueno=-0.079 (n=105)

- **FILTRO** `hora_utc` < `8.0` → IC=-0.372 (n=37)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 8.0
  - _Potencial_: sin este filtro IC_bueno=-0.278 (n=106)

- **FILTRO** `volumen_spike_ratio` > `2.2319` → IC=-0.342 (n=36)

  - _Acción_: SKIP cuando `volumen_spike_ratio` > 2.2319
  - _Potencial_: sin este filtro IC_bueno=-0.297 (n=72)

- **FILTRO** `volumen_spike_ratio` < `1.4507` → IC=-0.362 (n=27)

  - _Acción_: SKIP cuando `volumen_spike_ratio` < 1.4507
  - _Potencial_: sin este filtro IC_bueno=-0.295 (n=81)

- **FILTRO** `libro_spread` > `0.02` → IC=-0.324 (n=15)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=-0.300 (n=128)

### GBM_LATE_60M_FADE#SOL#60min
- **FILTRO** `hora_utc` > `5.0` → IC=-0.344 (n=43)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 5.0
  - _Potencial_: sin este filtro IC_bueno=-0.208 (n=111)

- **FILTRO** `libro_spread` > `0.06` → IC=-0.250 (n=30)

  - _Acción_: SKIP cuando `libro_spread` > 0.06
  - _Potencial_: sin este filtro IC_bueno=-0.246 (n=124)

- **FILTRO** `sigma_ewma_delta_pct` > `4.698` → IC=-0.389 (n=16)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 4.698
  - _Potencial_: sin este filtro IC_bueno=-0.182 (n=64)

- **FILTRO** `volumen_regimen` < `0.9169` → IC=-0.455 (n=20)

  - _Acción_: SKIP cuando `volumen_regimen` < 0.9169
  - _Potencial_: sin este filtro IC_bueno=-0.145 (n=60)

- **FILTRO** `volumen_spike_ratio` < `1.8841` → IC=-0.300 (n=28)

  - _Acción_: SKIP cuando `volumen_spike_ratio` < 1.8841
  - _Potencial_: sin este filtro IC_bueno=-0.048 (n=29)

- **FILTRO** `libro_spread` > `0.06` → IC=-0.324 (n=15)

  - _Acción_: SKIP cuando `libro_spread` > 0.06
  - _Potencial_: sin este filtro IC_bueno=-0.202 (n=65)

### GBM_LATE_60M_PYCONFIRMADO
- **PATRÓN** `sigma_h` > `0.0104` → IC=+0.276 (n=337)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0104 (IC base=+0.169)

- **PATRÓN** `hora_utc` > `16.0` → IC=+0.193 (n=461)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.97€ cuando `hora_utc` > 16.0 (IC base=+0.169)

- **PATRÓN** `ibs_20min` > `0.68` → IC=+0.205 (n=1004)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.68 (IC base=+0.169)

- **PATRÓN** `dist_vwap_pct` > `0.9045` → IC=+0.313 (n=164)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.9045 (IC base=+0.169)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.051` → IC=+0.191 (n=241)

  - _Acción_: Kelly boost +0.96€ cuando `sigma_ewma_delta_pct` > 10.051 (IC base=+0.169)

- **PATRÓN** `volumen_regimen` < `0.6221` → IC=+0.190 (n=327)

  - _Acción_: Kelly boost +0.95€ cuando `volumen_regimen` < 0.6221 (IC base=+0.169)

- **PATRÓN** `volumen_regimen` > `1.1915` → IC=+0.184 (n=327)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_regimen` > 1.1915 (IC base=+0.169)

- **PATRÓN** `volumen_pendiente_norm` < `0.2174` → IC=+0.185 (n=1001)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_pendiente_norm` < 0.2174 (IC base=+0.169)

- **PATRÓN** `volumen_spike_ratio` < `1.5232` → IC=+0.202 (n=394)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5232 (IC base=+0.169)

### GBM_LATE_60M_PYCONFIRMADO#BTC#60min
- **FILTRO** `ibs_20min` < `0.7831` → IC=-0.121 (n=114)

  - _Acción_: SKIP cuando `ibs_20min` < 0.7831
  - _Potencial_: sin este filtro IC_bueno=+0.148 (n=234)

- **PATRÓN** `sigma_h` > `0.0067` → IC=+0.152 (n=87)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.76€ cuando `sigma_h` > 0.0067 (IC base=+0.060)

- **PATRÓN** `ibs_20min` > `0.7831` → IC=+0.148 (n=234)

  - _Acción_: Kelly boost +0.74€ cuando `ibs_20min` > 0.7831 (IC base=+0.060)

- **PATRÓN** `dist_vwap_pct` > `0.3381` → IC=+0.233 (n=88)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.3381 (IC base=+0.060)

- **PATRÓN** `ibs_20min` < `0.2563` → IC=+0.137 (n=474)

  - _Acción_: Kelly boost +0.68€ cuando `ibs_20min` < 0.2563 (IC base=+0.073)

### GBM_LATE_60M_PYCONFIRMADO#ETH#60min
- **FILTRO** `ibs_20min` > `0.1566` → IC=-0.175 (n=161)

  - _Acción_: SKIP cuando `ibs_20min` > 0.1566
  - _Potencial_: sin este filtro IC_bueno=+0.081 (n=313)

- **PATRÓN** `sigma_h` > `0.0029` → IC=+0.151 (n=270)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.75€ cuando `sigma_h` > 0.0029 (IC base=+0.133)

- **PATRÓN** `drift_60min` |x|≤ `0.1124` → IC=+0.136 (n=119)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.68€ cuando `drift_60min` |x|≤ 0.1124 (IC base=+0.133)

- **PATRÓN** `hora_utc` > `18.0` → IC=+0.163 (n=99)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.82€ cuando `hora_utc` > 18.0 (IC base=+0.133)

- **PATRÓN** `hora_utc` < `5.0` → IC=+0.145 (n=91)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.73€ cuando `hora_utc` < 5.0 (IC base=+0.133)

- **PATRÓN** `ibs_20min` > `0.7994` → IC=+0.178 (n=243)

  - _Acción_: Kelly boost +0.89€ cuando `ibs_20min` > 0.7994 (IC base=+0.133)

- **PATRÓN** `dist_vwap_pct` > `0.8305` → IC=+0.189 (n=43)

  - _Acción_: Kelly boost +0.94€ cuando `dist_vwap_pct` > 0.8305 (IC base=+0.133)

- **PATRÓN** `dist_vwap_pct` < `0.1156` → IC=+0.153 (n=217)

  - _Acción_: Kelly boost +0.76€ cuando `dist_vwap_pct` < 0.1156 (IC base=+0.133)

- **PATRÓN** `sigma_ewma_delta_pct` < `9.063` → IC=+0.151 (n=279)

  - _Acción_: Kelly boost +0.76€ cuando `sigma_ewma_delta_pct` < 9.063 (IC base=+0.133)

- **PATRÓN** `volumen_regimen` < `0.6195` → IC=+0.188 (n=91)

  - _Acción_: Kelly boost +0.94€ cuando `volumen_regimen` < 0.6195 (IC base=+0.133)

- **PATRÓN** `volumen_regimen` > `1.1834` → IC=+0.163 (n=90)

  - _Acción_: Kelly boost +0.82€ cuando `volumen_regimen` > 1.1834 (IC base=+0.133)

- **PATRÓN** `volumen_pendiente_norm` < `0.0508` → IC=+0.184 (n=223)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_pendiente_norm` < 0.0508 (IC base=+0.133)

- **PATRÓN** `volumen_spike_ratio` < `1.7116` → IC=+0.177 (n=162)

  - _Acción_: Kelly boost +0.88€ cuando `volumen_spike_ratio` < 1.7116 (IC base=+0.133)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.142 (n=224)

  - _Acción_: Kelly boost +0.71€ cuando `libro_spread` < 0.01 (IC base=+0.133)

- **PATRÓN** `libro_liquidez` > `1706.9595` → IC=+0.176 (n=270)

  - _Acción_: Kelly boost +0.88€ cuando `libro_liquidez` > 1706.9595 (IC base=+0.133)

### GBM_LATE_60M_PYCONFIRMADO#SOL#60min
- **FILTRO** `ibs_20min` > `0.0556` → IC=-0.220 (n=123)

  - _Acción_: SKIP cuando `ibs_20min` > 0.0556
  - _Potencial_: sin este filtro IC_bueno=+0.064 (n=124)

- **PATRÓN** `sigma_h` > `0.0127` → IC=+0.354 (n=121)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0127 (IC base=+0.282)

- **PATRÓN** `hora_utc` > `8.0` → IC=+0.303 (n=328)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 8.0 (IC base=+0.282)

- **PATRÓN** `ibs_20min` > `0.6119` → IC=+0.300 (n=363)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.6119 (IC base=+0.282)

- **PATRÓN** `dist_vwap_pct` > `1.0279` → IC=+0.400 (n=68)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.0279 (IC base=+0.282)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.006` → IC=+0.356 (n=109)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.006 (IC base=+0.282)

- **PATRÓN** `volumen_regimen` < `0.6198` → IC=+0.306 (n=122)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6198 (IC base=+0.282)

- **PATRÓN** `volumen_regimen` > `1.1583` → IC=+0.289 (n=121)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.1583 (IC base=+0.282)

- **PATRÓN** `volumen_pendiente_norm` < `0.0741` → IC=+0.307 (n=262)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0741 (IC base=+0.282)

- **PATRÓN** `volumen_pendiente_norm` > `0.0951` → IC=+0.312 (n=131)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0951 (IC base=+0.282)

- **PATRÓN** `volumen_spike_ratio` < `1.5002` → IC=+0.332 (n=135)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5002 (IC base=+0.282)

- **PATRÓN** `volumen_spike_ratio` > `2.4527` → IC=+0.337 (n=102)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.4527 (IC base=+0.282)

- **PATRÓN** `libro_spread` < `0.05` → IC=+0.284 (n=359)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.05 (IC base=+0.282)

### LATE_WINDOW_5MIN
- **FILTRO** `es_ntm_5min` < `1.0` → IC=-0.132 (n=17)

  - _Acción_: SKIP cuando `es_ntm_5min` < 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.321 (n=227)

- **PATRÓN** `drift_ventana_pct` |x|> `0.5556` → IC=+0.364 (n=57)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.5556 (IC base=+0.325)

- **PATRÓN** `elapsed_s` > `231.9` → IC=+0.400 (n=58)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 231.9 (IC base=+0.325)

- **PATRÓN** `drift_15min` |x|≤ `1.1431` → IC=+0.364 (n=57)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 1.1431 (IC base=+0.325)

- **PATRÓN** `drift_60min` |x|≤ `0.6648` → IC=+0.397 (n=114)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.6648 (IC base=+0.325)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.376 (n=192)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.325)

- **PATRÓN** `ballena_activa_n` < `1032.0` → IC=+0.432 (n=57)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 1032.0 (IC base=+0.325)

- **PATRÓN** `drift_ventana_pct` |x|> `0.453` → IC=+0.325 (n=61)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.453 (IC base=+0.289)

- **PATRÓN** `elapsed_s` > `227.0` → IC=+0.371 (n=83)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 227.0 (IC base=+0.289)

- **PATRÓN** `drift_15min` |x|≤ `2.3607` → IC=+0.317 (n=162)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 2.3607 (IC base=+0.289)

- **PATRÓN** `drift_60min` |x|≤ `0.9975` → IC=+0.311 (n=162)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.9975 (IC base=+0.289)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.321 (n=227)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.289)

- **PATRÓN** `ballena_activa_n` < `1717.0` → IC=+0.328 (n=184)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 1717.0 (IC base=+0.289)

### LATE_WINDOW_5MIN#BTC#5min
- **FILTRO** `es_ntm_5min` < `1.0` → IC=-0.132 (n=17)

  - _Acción_: SKIP cuando `es_ntm_5min` < 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.321 (n=227)

- **PATRÓN** `drift_ventana_pct` |x|> `0.5556` → IC=+0.364 (n=57)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.5556 (IC base=+0.325)

- **PATRÓN** `elapsed_s` > `231.9` → IC=+0.400 (n=58)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 231.9 (IC base=+0.325)

- **PATRÓN** `drift_15min` |x|≤ `1.1431` → IC=+0.364 (n=57)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 1.1431 (IC base=+0.325)

- **PATRÓN** `drift_60min` |x|≤ `0.6648` → IC=+0.397 (n=114)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.6648 (IC base=+0.325)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.376 (n=192)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.325)

- **PATRÓN** `ballena_activa_n` < `1032.0` → IC=+0.432 (n=57)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 1032.0 (IC base=+0.325)

- **PATRÓN** `drift_ventana_pct` |x|> `0.453` → IC=+0.325 (n=61)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.453 (IC base=+0.289)

- **PATRÓN** `elapsed_s` > `227.0` → IC=+0.371 (n=83)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 227.0 (IC base=+0.289)

- **PATRÓN** `drift_15min` |x|≤ `2.3607` → IC=+0.317 (n=162)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 2.3607 (IC base=+0.289)

- **PATRÓN** `drift_60min` |x|≤ `0.9975` → IC=+0.311 (n=162)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.9975 (IC base=+0.289)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.321 (n=227)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.289)

- **PATRÓN** `ballena_activa_n` < `1717.0` → IC=+0.328 (n=184)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 1717.0 (IC base=+0.289)

### LIQUIDACIONES_15M
- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.184 (n=17)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.084 (n=315)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.333 (n=16)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.075 (n=316)

- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.152 (n=21)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.038 (n=1985)

### LIQUIDACIONES_15M#BNB#15min
- **PATRÓN** `liq_n` > `2.0` → IC=+0.185 (n=106)

  - _Acción_: Kelly boost +0.93€ cuando `liq_n` > 2.0 (IC base=+0.086)

- **PATRÓN** `liq_usd_total` > `1200.92` → IC=+0.138 (n=103)

  - _Acción_: Kelly boost +0.69€ cuando `liq_usd_total` > 1200.92 (IC base=+0.086)

### LIQUIDACIONES_15M#DOGE#15min
- **FILTRO** `py_entrada` < `0.5` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `py_entrada` < 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.065 (n=221)

### LIQUIDACIONES_15M#ETH#15min
- **FILTRO** `hora_utc` < `15.0` → IC=-0.188 (n=30)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 15.0
  - _Potencial_: sin este filtro IC_bueno=-0.045 (n=31)

- **FILTRO** `py_entrada` < `0.425` → IC=-0.309 (n=19)

  - _Acción_: SKIP cuando `py_entrada` < 0.425
  - _Potencial_: sin este filtro IC_bueno=-0.023 (n=42)

### LIQUIDACIONES_15M#SOL#15min
- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.132 (n=17)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.067 (n=28)

- **FILTRO** `libro_spread` > `0.02` → IC=-0.125 (n=30)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=+0.003 (n=294)

### LIQUIDACIONES_15M#XRP#15min
- **FILTRO** `liq_n` < `7.0` → IC=-0.262 (n=19)

  - _Acción_: SKIP cuando `liq_n` < 7.0
  - _Potencial_: sin este filtro IC_bueno=-0.100 (n=8)

- **FILTRO** `hora_utc` > `10.0` → IC=-0.309 (n=19)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 10.0
  - _Potencial_: sin este filtro IC_bueno=+0.000 (n=8)

- **FILTRO** `libro_liquidez` < `2892.3985` → IC=-0.289 (n=17)

  - _Acción_: SKIP cuando `libro_liquidez` < 2892.3985
  - _Potencial_: sin este filtro IC_bueno=-0.083 (n=10)

### LIQUIDACIONES_5M
- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.121 (n=85)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.025 (n=4488)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.283 (n=21)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.040 (n=309)

- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.273 (n=64)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.090 (n=266)

- **FILTRO** `ballena_activa_n` > `23.0` → IC=-0.147 (n=100)

  - _Acción_: SKIP cuando `ballena_activa_n` > 23.0
  - _Potencial_: sin este filtro IC_bueno=+0.146 (n=196)

### LIQUIDACIONES_5M#BTC#5min
- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.324 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.000 (n=22)

- **FILTRO** `libro_liquidez` < `13988.6712` → IC=-0.200 (n=18)

  - _Acción_: SKIP cuando `libro_liquidez` < 13988.6712
  - _Potencial_: sin este filtro IC_bueno=-0.071 (n=19)

- **PATRÓN** `py_entrada` < `0.495` → IC=+0.151 (n=348)

  - _Acción_: Kelly boost +0.76€ cuando `py_entrada` < 0.495 (IC base=+0.039)

### LIQUIDACIONES_5M#DOGE#5min
- **PATRÓN** `liq_n` > `3.0` → IC=+0.266 (n=62)

  - _Acción_: Kelly boost +1.00€ cuando `liq_n` > 3.0 (IC base=+0.133)

- **PATRÓN** `liq_usd_total` > `656.28` → IC=+0.195 (n=103)

  - _Acción_: Kelly boost +0.98€ cuando `liq_usd_total` > 656.28 (IC base=+0.133)

- **PATRÓN** `hora_utc` < `9.0` → IC=+0.179 (n=107)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.89€ cuando `hora_utc` < 9.0 (IC base=+0.133)

- **PATRÓN** `py_entrada` > `0.5` → IC=+0.132 (n=161)

  - _Acción_: Kelly boost +0.66€ cuando `py_entrada` > 0.5 (IC base=+0.133)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.163 (n=170)

  - _Acción_: Kelly boost +0.81€ cuando `libro_spread` < 0.04 (IC base=+0.133)

- **PATRÓN** `libro_liquidez` > `3283.066` → IC=+0.167 (n=52)

  - _Acción_: Kelly boost +0.83€ cuando `libro_liquidez` > 3283.066 (IC base=+0.133)

### LIQUIDACIONES_5M#ETH#5min
- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.167 (n=16)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.032 (n=1789)

- **FILTRO** `py_entrada` > `0.505` → IC=-0.125 (n=62)

  - _Acción_: SKIP cuando `py_entrada` > 0.505
  - _Potencial_: sin este filtro IC_bueno=+0.036 (n=1743)

- **FILTRO** `liq_n` < `3.0` → IC=-0.214 (n=26)

  - _Acción_: SKIP cuando `liq_n` < 3.0
  - _Potencial_: sin este filtro IC_bueno=-0.167 (n=10)

- **FILTRO** `liq_usd_total` < `6520.36` → IC=-0.220 (n=23)

  - _Acción_: SKIP cuando `liq_usd_total` < 6520.36
  - _Potencial_: sin este filtro IC_bueno=-0.167 (n=13)

- **FILTRO** `hora_utc` > `5.0` → IC=-0.286 (n=26)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 5.0
  - _Potencial_: sin este filtro IC_bueno=+0.000 (n=10)

- **FILTRO** `ballena_activa_n` > `133.0` → IC=-0.250 (n=18)

  - _Acción_: SKIP cuando `ballena_activa_n` > 133.0
  - _Potencial_: sin este filtro IC_bueno=-0.083 (n=10)

### LIQUIDACIONES_5M#SOL#5min
- **FILTRO** `py_entrada` > `0.505` → IC=-0.154 (n=24)

  - _Acción_: SKIP cuando `py_entrada` > 0.505
  - _Potencial_: sin este filtro IC_bueno=+0.025 (n=785)

- **FILTRO** `libro_spread` > `0.02` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=+0.023 (n=794)

- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.300 (n=18)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.000 (n=8)

### LIQUIDACIONES_5M#XRP#5min
- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.222 (n=16)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.006 (n=591)

- **FILTRO** `py_entrada` > `0.505` → IC=-0.122 (n=35)

  - _Acción_: SKIP cuando `py_entrada` > 0.505
  - _Potencial_: sin este filtro IC_bueno=+0.007 (n=572)

- **PATRÓN** `py_entrada` < `0.495` → IC=+0.138 (n=241)

  - _Acción_: Kelly boost +0.69€ cuando `py_entrada` < 0.495 (IC base=-0.001)

### LIQUIDACIONES_60M
- **FILTRO** `liq_imbalance` |x|≤ `1.0` → IC=-0.122 (n=80)

  - _Acción_: SKIP cuando `liq_imbalance` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.060 (n=1247)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.122 (n=80)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.060 (n=1247)

- **FILTRO** `liq_imbalance` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.011 (n=1743)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.011 (n=1743)

### LIQUIDACIONES_60M#BTC#60min
- **FILTRO** `liq_imbalance` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.081 (n=382)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.081 (n=382)

- **FILTRO** `py_entrada` < `0.445` → IC=-0.129 (n=173)

  - _Acción_: SKIP cuando `py_entrada` < 0.445
  - _Potencial_: sin este filtro IC_bueno=-0.049 (n=224)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.006 (n=510)

### LIQUIDACIONES_60M#ETH#60min
- **FILTRO** `py_entrada` < `0.445` → IC=-0.135 (n=50)

  - _Acción_: SKIP cuando `py_entrada` < 0.445
  - _Potencial_: sin este filtro IC_bueno=-0.040 (n=359)

### LIQUIDACIONES_60M#SOL#60min
- **FILTRO** `liq_imbalance` |x|≤ `1.0` → IC=-0.125 (n=30)

  - _Acción_: SKIP cuando `liq_imbalance` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.054 (n=491)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.125 (n=30)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.054 (n=491)

- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.041 (n=471)

### LIQUIDACIONES_DEPTH_FASE0
- **FILTRO** `py_entrada` < `0.4` → IC=-0.129 (n=4041)

  - _Acción_: SKIP cuando `py_entrada` < 0.4
  - _Potencial_: sin este filtro IC_bueno=-0.011 (n=10433)

### LIQUIDACIONES_DEPTH_FASE0#BNB#5min
- **FILTRO** `hora_utc` > `14.0` → IC=-0.143 (n=124)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 14.0
  - _Potencial_: sin este filtro IC_bueno=+0.000 (n=162)

- **FILTRO** `py_entrada` > `0.58` → IC=-0.154 (n=50)

  - _Acción_: SKIP cuando `py_entrada` > 0.58
  - _Potencial_: sin este filtro IC_bueno=-0.016 (n=60)

- **FILTRO** `hora_utc` < `10.0` → IC=-0.194 (n=34)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 10.0
  - _Potencial_: sin este filtro IC_bueno=-0.026 (n=76)

### LIQUIDACIONES_DEPTH_FASE0#BTC#15min
- **FILTRO** `py_entrada` < `0.4` → IC=-0.157 (n=491)

  - _Acción_: SKIP cuando `py_entrada` < 0.4
  - _Potencial_: sin este filtro IC_bueno=-0.004 (n=1192)

### LIQUIDACIONES_DEPTH_FASE0#BTC#5min
- **FILTRO** `py_entrada` > `0.6` → IC=-0.149 (n=400)

  - _Acción_: SKIP cuando `py_entrada` > 0.6
  - _Potencial_: sin este filtro IC_bueno=+0.036 (n=1040)

- **PATRÓN** `py_entrada` < `0.51` → IC=+0.133 (n=488)

  - _Acción_: Kelly boost +0.66€ cuando `py_entrada` < 0.51 (IC base=-0.015)

### LIQUIDACIONES_DEPTH_FASE0#DOGE#15min
- **FILTRO** `py_entrada` < `0.4` → IC=-0.128 (n=221)

  - _Acción_: SKIP cuando `py_entrada` < 0.4
  - _Potencial_: sin este filtro IC_bueno=+0.001 (n=519)

### LIQUIDACIONES_DEPTH_FASE0#DOGE#5min
- **FILTRO** `py_entrada` < `0.43` → IC=-0.122 (n=353)

  - _Acción_: SKIP cuando `py_entrada` < 0.43
  - _Potencial_: sin este filtro IC_bueno=+0.022 (n=377)

### LIQUIDACIONES_DEPTH_FASE0#ETH#5min
- **PATRÓN** `py_entrada` < `0.51` → IC=+0.127 (n=392)

  - _Acción_: Kelly boost +0.63€ cuando `py_entrada` < 0.51 (IC base=-0.024)

### LIQUIDACIONES_DEPTH_FASE0#SOL#15min
- **FILTRO** `py_entrada` < `0.4` → IC=-0.132 (n=414)

  - _Acción_: SKIP cuando `py_entrada` < 0.4
  - _Potencial_: sin este filtro IC_bueno=+0.010 (n=866)

### LIQUIDACIONES_DEPTH_FASE0#SOL#5min
- **FILTRO** `py_entrada` < `0.43` → IC=-0.123 (n=704)

  - _Acción_: SKIP cuando `py_entrada` < 0.43
  - _Potencial_: sin este filtro IC_bueno=+0.036 (n=715)

### LIQUIDACIONES_DEPTH_FASE0#XRP#15min
- **FILTRO** `py_entrada` < `0.43` → IC=-0.124 (n=661)

  - _Acción_: SKIP cuando `py_entrada` < 0.43
  - _Potencial_: sin este filtro IC_bueno=+0.027 (n=691)

### LIQUIDACIONES_DEPTH_FASE0#XRP#5min
- **FILTRO** `py_entrada` < `0.41` → IC=-0.163 (n=502)

  - _Acción_: SKIP cuando `py_entrada` < 0.41
  - _Potencial_: sin este filtro IC_bueno=-0.018 (n=1026)

### MOMENTUM_IBS_15M
- **FILTRO** `py_entrada` < `0.5` → IC=-0.121 (n=1073)

  - _Acción_: SKIP cuando `py_entrada` < 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.001 (n=5550)

- **FILTRO** `py_entrada` > `0.505` → IC=-0.126 (n=241)

  - _Acción_: SKIP cuando `py_entrada` > 0.505
  - _Potencial_: sin este filtro IC_bueno=-0.003 (n=7798)

### MOMENTUM_IBS_15M#BNB#15min
- **FILTRO** `libro_liquidez` < `2151.302` → IC=-0.153 (n=47)

  - _Acción_: SKIP cuando `libro_liquidez` < 2151.302
  - _Potencial_: sin este filtro IC_bueno=+0.003 (n=143)

### MOMENTUM_IBS_15M#BTC#15min
- **FILTRO** `py_entrada` > `0.505` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `py_entrada` > 0.505
  - _Potencial_: sin este filtro IC_bueno=-0.060 (n=1058)

### MOMENTUM_IBS_15M#ETH#15min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.121 (n=27)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.017 (n=1413)

### MOMENTUM_IBS_15M_BALLENA
- **FILTRO** `py_entrada` > `0.59` → IC=-0.171 (n=9763)

  - _Acción_: SKIP cuando `py_entrada` > 0.59
  - _Potencial_: sin este filtro IC_bueno=+0.050 (n=30635)

### MOMENTUM_IBS_15M_BALLENA#BNB#15min
- **FILTRO** `py_entrada` < `0.45` → IC=-0.199 (n=1732)

  - _Acción_: SKIP cuando `py_entrada` < 0.45
  - _Potencial_: sin este filtro IC_bueno=+0.115 (n=5388)

- **FILTRO** `py_entrada` > `0.59` → IC=-0.145 (n=2372)

  - _Acción_: SKIP cuando `py_entrada` > 0.59
  - _Potencial_: sin este filtro IC_bueno=+0.097 (n=4627)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.139 (n=1823)

  - _Acción_: Kelly boost +0.69€ cuando `ibs_20min` > 1.0 (IC base=+0.039)

- **PATRÓN** `libro_liquidez` > `1136.025` → IC=+0.138 (n=3560)

  - _Acción_: Kelly boost +0.69€ cuando `libro_liquidez` > 1136.025 (IC base=+0.039)

- **PATRÓN** `py_entrada` < `0.505` → IC=+0.131 (n=3572)

  - _Acción_: Kelly boost +0.65€ cuando `py_entrada` < 0.505 (IC base=+0.015)

- **PATRÓN** `libro_liquidez` > `1200.2558` → IC=+0.161 (n=2380)

  - _Acción_: Kelly boost +0.80€ cuando `libro_liquidez` > 1200.2558 (IC base=+0.015)

### MOMENTUM_IBS_15M_BALLENA#BTC#15min
- **FILTRO** `py_entrada` > `0.57` → IC=-0.175 (n=1447)

  - _Acción_: SKIP cuando `py_entrada` > 0.57
  - _Potencial_: sin este filtro IC_bueno=+0.019 (n=4603)

### MOMENTUM_IBS_15M_BALLENA#DOGE#15min
- **FILTRO** `py_entrada` > `0.62` → IC=-0.197 (n=1749)

  - _Acción_: SKIP cuando `py_entrada` > 0.62
  - _Potencial_: sin este filtro IC_bueno=+0.089 (n=5429)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.134 (n=2186)

  - _Acción_: Kelly boost +0.67€ cuando `ibs_20min` > 1.0 (IC base=+0.032)

- **PATRÓN** `libro_liquidez` > `1477.4954` → IC=+0.124 (n=3545)

  - _Acción_: Kelly boost +0.62€ cuando `libro_liquidez` > 1477.4954 (IC base=+0.032)

- **PATRÓN** `libro_liquidez` > `657.433` → IC=+0.123 (n=3589)

  - _Acción_: Kelly boost +0.61€ cuando `libro_liquidez` > 657.433 (IC base=+0.019)

### MOMENTUM_IBS_15M_BALLENA#ETH#15min
- **FILTRO** `py_entrada` > `0.575` → IC=-0.181 (n=1492)

  - _Acción_: SKIP cuando `py_entrada` > 0.575
  - _Potencial_: sin este filtro IC_bueno=-0.007 (n=4557)

### MOMENTUM_IBS_15M_BALLENA#SOL#15min
- **FILTRO** `py_entrada` < `0.495` → IC=-0.128 (n=1535)

  - _Acción_: SKIP cuando `py_entrada` < 0.495
  - _Potencial_: sin este filtro IC_bueno=+0.037 (n=4952)

### MOMENTUM_IBS_15M_BALLENA#XRP#15min
- **FILTRO** `py_entrada` < `0.49` → IC=-0.156 (n=1781)

  - _Acción_: SKIP cuando `py_entrada` < 0.49
  - _Potencial_: sin este filtro IC_bueno=+0.083 (n=5358)

### MOMENTUM_IBS_15M_FADE
- **FILTRO** `py_entrada` < `0.485` → IC=-0.171 (n=697)

  - _Acción_: SKIP cuando `py_entrada` < 0.485
  - _Potencial_: sin este filtro IC_bueno=-0.024 (n=2452)

- **FILTRO** `ballena_activa_n` > `10.0` → IC=-0.162 (n=772)

  - _Acción_: SKIP cuando `ballena_activa_n` > 10.0
  - _Potencial_: sin este filtro IC_bueno=-0.022 (n=2376)

- **FILTRO** `py_entrada` > `0.575` → IC=-0.180 (n=973)

  - _Acción_: SKIP cuando `py_entrada` > 0.575
  - _Potencial_: sin este filtro IC_bueno=-0.014 (n=3651)

- **FILTRO** `py_entrada` < `0.505` → IC=-0.239 (n=21)

  - _Acción_: SKIP cuando `py_entrada` < 0.505
  - _Potencial_: sin este filtro IC_bueno=-0.048 (n=4603)

### MOMENTUM_IBS_15M_FADE#BTC#15min
- **FILTRO** `hora_utc` > `20.0` → IC=-0.146 (n=125)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 20.0
  - _Potencial_: sin este filtro IC_bueno=-0.088 (n=447)

- **FILTRO** `py_entrada` < `0.455` → IC=-0.257 (n=142)

  - _Acción_: SKIP cuando `py_entrada` < 0.455
  - _Potencial_: sin este filtro IC_bueno=-0.049 (n=430)

### MOMENTUM_IBS_15M_FADE#DOGE#15min
- **FILTRO** `ibs_20min` > `0.7714` → IC=-0.167 (n=19)

  - _Acción_: SKIP cuando `ibs_20min` > 0.7714
  - _Potencial_: sin este filtro IC_bueno=+0.025 (n=59)

### MOMENTUM_IBS_15M_FADE#ETH#15min
- **FILTRO** `py_entrada` < `0.395` → IC=-0.230 (n=72)

  - _Acción_: SKIP cuando `py_entrada` < 0.395
  - _Potencial_: sin este filtro IC_bueno=-0.076 (n=262)

- **FILTRO** `ibs_20min` < `0.1975` → IC=-0.223 (n=110)

  - _Acción_: SKIP cuando `ibs_20min` < 0.1975
  - _Potencial_: sin este filtro IC_bueno=-0.053 (n=224)

- **FILTRO** `hora_utc` < `7.0` → IC=-0.204 (n=113)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 7.0
  - _Potencial_: sin este filtro IC_bueno=-0.092 (n=388)

- **FILTRO** `drift_20min_pct` |x|> `0.1997` → IC=-0.130 (n=125)

  - _Acción_: SKIP cuando `drift_20min_pct` |x|> 0.1997
  - _Potencial_: sin este filtro IC_bueno=-0.114 (n=376)

- **FILTRO** `libro_liquidez` < `3279.8669` → IC=-0.177 (n=165)

  - _Acción_: SKIP cuando `libro_liquidez` < 3279.8669
  - _Potencial_: sin este filtro IC_bueno=-0.089 (n=336)

### MOMENTUM_IBS_15M_FADE#SOL#15min
- **FILTRO** `ballena_activa_n` > `6.0` → IC=-0.177 (n=339)

  - _Acción_: SKIP cuando `ballena_activa_n` > 6.0
  - _Potencial_: sin este filtro IC_bueno=-0.007 (n=668)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.192 (n=24)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.061 (n=983)

- **FILTRO** `ibs_20min` > `0.8437` → IC=-0.121 (n=686)

  - _Acción_: SKIP cuando `ibs_20min` > 0.8437
  - _Potencial_: sin este filtro IC_bueno=-0.003 (n=688)

- **FILTRO** `ballena_activa_n` > `28.0` → IC=-0.185 (n=335)

  - _Acción_: SKIP cuando `ballena_activa_n` > 28.0
  - _Potencial_: sin este filtro IC_bueno=-0.020 (n=1030)

### MOMENTUM_IBS_15M_FADE#XRP#15min
- **FILTRO** `hora_utc` < `14.0` → IC=-0.141 (n=76)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 14.0
  - _Potencial_: sin este filtro IC_bueno=+0.008 (n=236)

### MOMENTUM_IBS_5M#BNB#5min
- **FILTRO** `hora_utc` > `17.0` → IC=-0.157 (n=33)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 17.0
  - _Potencial_: sin este filtro IC_bueno=+0.053 (n=45)

- **FILTRO** `drift_7min_pct` |x|> `0.0725` → IC=-0.190 (n=27)

  - _Acción_: SKIP cuando `drift_7min_pct` |x|> 0.0725
  - _Potencial_: sin este filtro IC_bueno=+0.133 (n=28)

- **PATRÓN** `drift_7min_pct` |x|≤ `0.0331` → IC=+0.214 (n=19)

  - _Acción_: Kelly boost +1.00€ cuando `drift_7min_pct` |x|≤ 0.0331 (IC base=-0.026)

### MOMENTUM_IBS_5M#DOGE#5min
- **FILTRO** `ibs_7min` < `1.0` → IC=-0.184 (n=17)

  - _Acción_: SKIP cuando `ibs_7min` < 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.085 (n=39)

- **FILTRO** `py_entrada` > `0.5` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `py_entrada` > 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.029 (n=68)

### MOMENTUM_IBS_5M#ETH#5min
- **FILTRO** `ibs_7min` < `1.0` → IC=-0.125 (n=30)

  - _Acción_: SKIP cuando `ibs_7min` < 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.002 (n=414)

### MOMENTUM_IBS_5M_BALLENA
- **FILTRO** `hora_utc` < `8.0` → IC=-0.137 (n=26575)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 8.0
  - _Potencial_: sin este filtro IC_bueno=-0.093 (n=59898)

- **FILTRO** `py_entrada` < `0.32` → IC=-0.301 (n=21047)

  - _Acción_: SKIP cuando `py_entrada` < 0.32
  - _Potencial_: sin este filtro IC_bueno=-0.043 (n=65426)

- **FILTRO** `ibs_7min` < `0.2105` → IC=-0.237 (n=21601)

  - _Acción_: SKIP cuando `ibs_7min` < 0.2105
  - _Potencial_: sin este filtro IC_bueno=-0.063 (n=64872)

- **FILTRO** `py_entrada` > `0.67` → IC=-0.247 (n=26634)

  - _Acción_: SKIP cuando `py_entrada` > 0.67
  - _Potencial_: sin este filtro IC_bueno=+0.007 (n=80996)

- **FILTRO** `ibs_7min` > `0.2778` → IC=-0.183 (n=26876)

  - _Acción_: SKIP cuando `ibs_7min` > 0.2778
  - _Potencial_: sin este filtro IC_bueno=-0.013 (n=80754)

### MOMENTUM_IBS_5M_BALLENA#BNB#5min
- **FILTRO** `hora_utc` < `7.0` → IC=-0.164 (n=3627)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 7.0
  - _Potencial_: sin este filtro IC_bueno=-0.066 (n=11593)

- **FILTRO** `py_entrada` < `0.3` → IC=-0.327 (n=3601)

  - _Acción_: SKIP cuando `py_entrada` < 0.3
  - _Potencial_: sin este filtro IC_bueno=-0.016 (n=11619)

- **FILTRO** `ibs_7min` < `0.7087` → IC=-0.257 (n=5022)

  - _Acción_: SKIP cuando `ibs_7min` < 0.7087
  - _Potencial_: sin este filtro IC_bueno=-0.007 (n=10198)

- **FILTRO** `py_entrada` > `0.72` → IC=-0.280 (n=4447)

  - _Acción_: SKIP cuando `py_entrada` > 0.72
  - _Potencial_: sin este filtro IC_bueno=+0.004 (n=13823)

- **FILTRO** `ibs_7min` > `0.7692` → IC=-0.212 (n=4564)

  - _Acción_: SKIP cuando `ibs_7min` > 0.7692
  - _Potencial_: sin este filtro IC_bueno=-0.017 (n=13706)

### MOMENTUM_IBS_5M_BALLENA#BTC#5min
- **FILTRO** `py_entrada` < `0.34` → IC=-0.265 (n=3685)

  - _Acción_: SKIP cuando `py_entrada` < 0.34
  - _Potencial_: sin este filtro IC_bueno=-0.057 (n=11278)

- **FILTRO** `ibs_7min` < `0.7092` → IC=-0.210 (n=3739)

  - _Acción_: SKIP cuando `ibs_7min` < 0.7092
  - _Potencial_: sin este filtro IC_bueno=-0.075 (n=11224)

- **FILTRO** `ballena_activa_n` > `157.0` → IC=-0.203 (n=3727)

  - _Acción_: SKIP cuando `ballena_activa_n` > 157.0
  - _Potencial_: sin este filtro IC_bueno=-0.077 (n=11236)

- **FILTRO** `py_entrada` > `0.67` → IC=-0.265 (n=3497)

  - _Acción_: SKIP cuando `py_entrada` > 0.67
  - _Potencial_: sin este filtro IC_bueno=-0.043 (n=11831)

- **FILTRO** `ibs_7min` > `0.2635` → IC=-0.189 (n=3830)

  - _Acción_: SKIP cuando `ibs_7min` > 0.2635
  - _Potencial_: sin este filtro IC_bueno=-0.062 (n=11498)

- **FILTRO** `ballena_activa_n` > `153.0` → IC=-0.179 (n=3808)

  - _Acción_: SKIP cuando `ballena_activa_n` > 153.0
  - _Potencial_: sin este filtro IC_bueno=-0.065 (n=11520)

### MOMENTUM_IBS_5M_BALLENA#DOGE#5min
- **FILTRO** `hora_utc` < `7.0` → IC=-0.169 (n=3485)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 7.0
  - _Potencial_: sin este filtro IC_bueno=-0.076 (n=11100)

- **FILTRO** `py_entrada` < `0.3` → IC=-0.329 (n=3483)

  - _Acción_: SKIP cuando `py_entrada` < 0.3
  - _Potencial_: sin este filtro IC_bueno=-0.026 (n=11102)

- **FILTRO** `ibs_7min` < `0.291` → IC=-0.255 (n=4813)

  - _Acción_: SKIP cuando `ibs_7min` < 0.291
  - _Potencial_: sin este filtro IC_bueno=-0.021 (n=9772)

- **FILTRO** `ballena_activa_n` > `4.0` → IC=-0.174 (n=3482)

  - _Acción_: SKIP cuando `ballena_activa_n` > 4.0
  - _Potencial_: sin este filtro IC_bueno=-0.074 (n=11103)

- **FILTRO** `py_entrada` > `0.7` → IC=-0.261 (n=4625)

  - _Acción_: SKIP cuando `py_entrada` > 0.7
  - _Potencial_: sin este filtro IC_bueno=+0.025 (n=14684)

- **FILTRO** `ibs_7min` > `0.7222` → IC=-0.185 (n=4827)

  - _Acción_: SKIP cuando `ibs_7min` > 0.7222
  - _Potencial_: sin este filtro IC_bueno=+0.003 (n=14482)

### MOMENTUM_IBS_5M_BALLENA#ETH#5min
- **FILTRO** `py_entrada` < `0.33` → IC=-0.277 (n=3383)

  - _Acción_: SKIP cuando `py_entrada` < 0.33
  - _Potencial_: sin este filtro IC_bueno=-0.060 (n=11301)

- **FILTRO** `ibs_7min` < `0.7108` → IC=-0.202 (n=3670)

  - _Acción_: SKIP cuando `ibs_7min` < 0.7108
  - _Potencial_: sin este filtro IC_bueno=-0.079 (n=11014)

- **FILTRO** `py_entrada` > `0.67` → IC=-0.262 (n=3530)

  - _Acción_: SKIP cuando `py_entrada` > 0.67
  - _Potencial_: sin este filtro IC_bueno=-0.042 (n=11637)

- **FILTRO** `ibs_7min` > `0.2707` → IC=-0.179 (n=3789)

  - _Acción_: SKIP cuando `ibs_7min` > 0.2707
  - _Potencial_: sin este filtro IC_bueno=-0.064 (n=11378)

### MOMENTUM_IBS_5M_BALLENA#SOL#5min
- **FILTRO** `py_entrada` < `0.32` → IC=-0.303 (n=3271)

  - _Acción_: SKIP cuando `py_entrada` < 0.32
  - _Potencial_: sin este filtro IC_bueno=-0.054 (n=10131)

- **FILTRO** `ibs_7min` < `0.2941` → IC=-0.234 (n=4408)

  - _Acción_: SKIP cuando `ibs_7min` < 0.2941
  - _Potencial_: sin este filtro IC_bueno=-0.056 (n=8994)

- **FILTRO** `ballena_activa_n` > `13.0` → IC=-0.221 (n=3115)

  - _Acción_: SKIP cuando `ballena_activa_n` > 13.0
  - _Potencial_: sin este filtro IC_bueno=-0.083 (n=10287)

- **FILTRO** `py_entrada` > `0.61` → IC=-0.203 (n=4847)

  - _Acción_: SKIP cuando `py_entrada` > 0.61
  - _Potencial_: sin este filtro IC_bueno=+0.032 (n=15553)

### MOMENTUM_IBS_5M_BALLENA#XRP#5min
- **FILTRO** `hora_utc` < `8.0` → IC=-0.135 (n=4401)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 8.0
  - _Potencial_: sin este filtro IC_bueno=-0.110 (n=9218)

- **FILTRO** `py_entrada` < `0.31` → IC=-0.314 (n=3332)

  - _Acción_: SKIP cuando `py_entrada` < 0.31
  - _Potencial_: sin este filtro IC_bueno=-0.055 (n=10287)

- **FILTRO** `ibs_7min` < `0.72` → IC=-0.232 (n=4483)

  - _Acción_: SKIP cuando `ibs_7min` < 0.72
  - _Potencial_: sin este filtro IC_bueno=-0.063 (n=9136)

- **FILTRO** `ballena_activa_n` > `8.0` → IC=-0.195 (n=3395)

  - _Acción_: SKIP cuando `ballena_activa_n` > 8.0
  - _Potencial_: sin este filtro IC_bueno=-0.093 (n=10224)

- **FILTRO** `py_entrada` > `0.66` → IC=-0.231 (n=4655)

  - _Acción_: SKIP cuando `py_entrada` > 0.66
  - _Potencial_: sin este filtro IC_bueno=+0.031 (n=14501)

### MOMENTUM_IBS_5M_FADE#BNB#5min
- **FILTRO** `drift_7min_pct` |x|> `0.1046` → IC=-0.135 (n=61)

  - _Acción_: SKIP cuando `drift_7min_pct` |x|> 0.1046
  - _Potencial_: sin este filtro IC_bueno=-0.024 (n=122)

### MOMENTUM_IBS_5M_FADE#BTC#5min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.324 (n=15)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.038 (n=1357)

- **FILTRO** `py_entrada` > `0.54` → IC=-0.143 (n=239)

  - _Acción_: SKIP cuando `py_entrada` > 0.54
  - _Potencial_: sin este filtro IC_bueno=-0.021 (n=719)

### MOMENTUM_IBS_5M_FADE#ETH#5min
- **FILTRO** `py_entrada` < `0.505` → IC=-0.129 (n=33)

  - _Acción_: SKIP cuando `py_entrada` < 0.505
  - _Potencial_: sin este filtro IC_bueno=-0.001 (n=1458)

- **FILTRO** `py_entrada` > `0.56` → IC=-0.152 (n=303)

  - _Acción_: SKIP cuando `py_entrada` > 0.56
  - _Potencial_: sin este filtro IC_bueno=-0.013 (n=910)

### MOMENTUM_IBS_5M_FADE#SOL#5min
- **FILTRO** `py_entrada` < `0.5` → IC=-0.121 (n=251)

  - _Acción_: SKIP cuando `py_entrada` < 0.5
  - _Potencial_: sin este filtro IC_bueno=-0.002 (n=279)

- **FILTRO** `ballena_activa_n` > `24.0` → IC=-0.141 (n=129)

  - _Acción_: SKIP cuando `ballena_activa_n` > 24.0
  - _Potencial_: sin este filtro IC_bueno=-0.032 (n=400)

- **FILTRO** `libro_spread` > `0.02` → IC=-0.231 (n=50)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=-0.039 (n=480)

- **FILTRO** `py_entrada` > `0.575` → IC=-0.211 (n=199)

  - _Acción_: SKIP cuando `py_entrada` > 0.575
  - _Potencial_: sin este filtro IC_bueno=-0.019 (n=607)

- **FILTRO** `ballena_activa_n` > `8.0` → IC=-0.165 (n=264)

  - _Acción_: SKIP cuando `ballena_activa_n` > 8.0
  - _Potencial_: sin este filtro IC_bueno=-0.015 (n=514)

- **FILTRO** `libro_liquidez` < `3318.6999` → IC=-0.145 (n=201)

  - _Acción_: SKIP cuando `libro_liquidez` < 3318.6999
  - _Potencial_: sin este filtro IC_bueno=-0.040 (n=605)

### MOMENTUM_IBS_5M_FADE#XRP#5min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.121 (n=56)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.028 (n=581)

### ORDER_FLOW_5M
- **PATRÓN** `delta_ratio` |x|> `0.4305` → IC=+0.139 (n=817)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +0.69€ cuando `delta_ratio` |x|> 0.4305 (IC base=+0.121)

- **PATRÓN** `hora_utc` < `4.0` → IC=+0.130 (n=650)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.65€ cuando `hora_utc` < 4.0 (IC base=+0.121)

- **PATRÓN** `total_vol_5m` < `458.564` → IC=+0.160 (n=598)

  - _Acción_: Kelly boost +0.80€ cuando `total_vol_5m` < 458.564 (IC base=+0.121)

- **PATRÓN** `libro_liquidez` > `4247.7354` → IC=+0.127 (n=598)

  - _Acción_: Kelly boost +0.63€ cuando `libro_liquidez` > 4247.7354 (IC base=+0.121)

### ORDER_FLOW_5M#BNB#5min
- **PATRÓN** `hora_utc` > `14.0` → IC=+0.179 (n=207)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.90€ cuando `hora_utc` > 14.0 (IC base=+0.138)

- **PATRÓN** `total_vol_5m` < `287.685` → IC=+0.169 (n=276)

  - _Acción_: Kelly boost +0.85€ cuando `total_vol_5m` < 287.685 (IC base=+0.138)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.145 (n=367)

  - _Acción_: Kelly boost +0.72€ cuando `libro_spread` < 0.04 (IC base=+0.138)

### ORDER_FLOW_5M#DOGE#5min
- **PATRÓN** `delta_ratio` |x|> `0.4307` → IC=+0.142 (n=171)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +0.71€ cuando `delta_ratio` |x|> 0.4307 (IC base=+0.116)

- **PATRÓN** `hora_utc` < `4.0` → IC=+0.156 (n=155)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.78€ cuando `hora_utc` < 4.0 (IC base=+0.116)

### ORDER_FLOW_5M#ETH#5min
- **PATRÓN** `delta_ratio` |x|> `0.4156` → IC=+0.161 (n=216)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +0.80€ cuando `delta_ratio` |x|> 0.4156 (IC base=+0.128)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.185 (n=109)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.92€ cuando `hora_utc` > 15.0 (IC base=+0.128)

- **PATRÓN** `total_vol_5m` < `706.5888` → IC=+0.172 (n=285)

  - _Acción_: Kelly boost +0.86€ cuando `total_vol_5m` < 706.5888 (IC base=+0.128)

- **PATRÓN** `ballena_activa_n` < `59.0` → IC=+0.186 (n=116)

  - _Acción_: Kelly boost +0.93€ cuando `ballena_activa_n` < 59.0 (IC base=+0.128)

### ORDER_FLOW_5M#SOL#5min
- **PATRÓN** `delta_ratio` |x|> `0.4315` → IC=+0.216 (n=139)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio` |x|> 0.4315 (IC base=+0.133)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.136 (n=108)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.68€ cuando `hora_utc` > 17.0 (IC base=+0.133)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.151 (n=210)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.75€ cuando `hora_utc` < 11.0 (IC base=+0.133)

- **PATRÓN** `total_vol_5m` < `4761.643` → IC=+0.180 (n=204)

  - _Acción_: Kelly boost +0.90€ cuando `total_vol_5m` < 4761.643 (IC base=+0.133)

### ORDER_FLOW_5M#XRP#5min
- **PATRÓN** `libro_spread` < `0.01` → IC=+0.128 (n=224)

  - _Acción_: Kelly boost +0.64€ cuando `libro_spread` < 0.01 (IC base=+0.087)

### PRICE_TARGET_GBM
- **FILTRO** `pct_vs_K` |x|> `4.3182` → IC=-0.210 (n=143)

  - _Acción_: SKIP cuando `pct_vs_K` |x|> 4.3182
  - _Potencial_: sin este filtro IC_bueno=+0.017 (n=145)

- **FILTRO** `sigma_h` > `0.0106` → IC=-0.174 (n=280)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0106
  - _Potencial_: sin este filtro IC_bueno=+0.016 (n=847)

- **PATRÓN** `sigma_h` < `0.0044` → IC=+0.170 (n=283)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.85€ cuando `sigma_h` < 0.0044 (IC base=-0.031)

### PRICE_TARGET_GBM#ETH#atexpiry
- **FILTRO** `sigma_h` > `0.0079` → IC=-0.155 (n=114)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0079
  - _Potencial_: sin este filtro IC_bueno=+0.088 (n=224)

- **PATRÓN** `sigma_h` < `0.0049` → IC=+0.282 (n=85)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0049 (IC base=+0.006)

- **PATRÓN** `pct_vs_K` |x|≤ `2.1117` → IC=+0.228 (n=112)

  - _Acción_: Kelly boost +1.00€ cuando `pct_vs_K` |x|≤ 2.1117 (IC base=+0.006)

### PRICE_TARGET_GBM#ETH#reach
- **FILTRO** `pct_vs_K` |x|> `2.3656` → IC=-0.199 (n=71)

  - _Acción_: SKIP cuando `pct_vs_K` |x|> 2.3656
  - _Potencial_: sin este filtro IC_bueno=+0.095 (n=35)

### PRICE_TARGET_GBM#SOL#atexpiry
- **FILTRO** `sigma_h` > `0.014` → IC=-0.193 (n=73)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.014
  - _Potencial_: sin este filtro IC_bueno=-0.021 (n=142)

### PRICE_TARGET_GBM_FADE
- **FILTRO** `sigma_h` > `0.0068` → IC=-0.275 (n=637)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0068
  - _Potencial_: sin este filtro IC_bueno=-0.218 (n=314)

- **FILTRO** `sigma_h` < `0.0068` → IC=-0.174 (n=302)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0068
  - _Potencial_: sin este filtro IC_bueno=-0.088 (n=615)

### PRICE_TARGET_GBM_FADE#BTC#atexpiry
- **FILTRO** `sigma_h` > `0.007` → IC=-0.244 (n=154)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.007
  - _Potencial_: sin este filtro IC_bueno=-0.228 (n=156)

- **FILTRO** `T_h` > `48.8172` → IC=-0.256 (n=232)

  - _Acción_: SKIP cuando `T_h` > 48.8172
  - _Potencial_: sin este filtro IC_bueno=-0.175 (n=78)

- **FILTRO** `sigma_h` < `0.007` → IC=-0.176 (n=168)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.007
  - _Potencial_: sin este filtro IC_bueno=-0.050 (n=169)

### PRICE_TARGET_GBM_FADE#BTC#reach
- **FILTRO** `sigma_h` > `0.0067` → IC=-0.346 (n=24)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0067
  - _Potencial_: sin este filtro IC_bueno=-0.093 (n=25)

- **FILTRO** `T_h` > `59.4821` → IC=-0.237 (n=36)

  - _Acción_: SKIP cuando `T_h` > 59.4821
  - _Potencial_: sin este filtro IC_bueno=-0.167 (n=13)

- **FILTRO** `sigma_h` < `0.0081` → IC=-0.260 (n=23)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0081
  - _Potencial_: sin este filtro IC_bueno=-0.020 (n=23)

- **FILTRO** `T_h` > `148.7378` → IC=-0.265 (n=15)

  - _Acción_: SKIP cuando `T_h` > 148.7378
  - _Potencial_: sin este filtro IC_bueno=-0.076 (n=31)

### PRICE_TARGET_GBM_FADE#ETH#atexpiry
- **FILTRO** `sigma_h` > `0.0069` → IC=-0.326 (n=182)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0069
  - _Potencial_: sin este filtro IC_bueno=-0.287 (n=92)

- **FILTRO** `T_h` > `135.7558` → IC=-0.343 (n=68)

  - _Acción_: SKIP cuando `T_h` > 135.7558
  - _Potencial_: sin este filtro IC_bueno=-0.303 (n=206)

- **FILTRO** `sigma_h` < `0.0065` → IC=-0.137 (n=89)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0065
  - _Potencial_: sin este filtro IC_bueno=-0.065 (n=184)

- **PATRÓN** `pct_vs_K` |x|≤ `1.9861` → IC=+0.171 (n=138)

  - _Acción_: Kelly boost +0.86€ cuando `pct_vs_K` |x|≤ 1.9861 (IC base=-0.089)

### PRICE_TARGET_GBM_FADE#ETH#reach
- **FILTRO** `sigma_h` < `0.0111` → IC=-0.219 (n=30)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0111
  - _Potencial_: sin este filtro IC_bueno=-0.083 (n=10)

- **FILTRO** `sigma_h` < `0.0097` → IC=-0.206 (n=15)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0097
  - _Potencial_: sin este filtro IC_bueno=-0.059 (n=32)

- **FILTRO** `T_h` > `174.6713` → IC=-0.206 (n=15)

  - _Acción_: SKIP cuando `T_h` > 174.6713
  - _Potencial_: sin este filtro IC_bueno=-0.059 (n=32)

### PRICE_TARGET_GBM_FADE#SOL#atexpiry
- **FILTRO** `sigma_h` > `0.0147` → IC=-0.234 (n=62)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0147
  - _Potencial_: sin este filtro IC_bueno=-0.219 (n=190)

- **FILTRO** `T_h` > `61.551` → IC=-0.237 (n=188)

  - _Acción_: SKIP cuando `T_h` > 61.551
  - _Potencial_: sin este filtro IC_bueno=-0.182 (n=64)

- **FILTRO** `sigma_h` > `0.014` → IC=-0.312 (n=67)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.014
  - _Potencial_: sin este filtro IC_bueno=-0.056 (n=133)

- **FILTRO** `sigma_h` < `0.0104` → IC=-0.269 (n=50)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0104
  - _Potencial_: sin este filtro IC_bueno=-0.099 (n=150)

### RESOLUTION_SNIPER
- **PATRÓN** `edge` > `0.106` → IC=+0.453 (n=125)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.106 (IC base=+0.333)

- **PATRÓN** `sigma_h` < `0.0148` → IC=+0.352 (n=140)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0148 (IC base=+0.333)

- **PATRÓN** `sigma_h` > `0.0115` → IC=+0.374 (n=93)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0115 (IC base=+0.333)

- **PATRÓN** `T_h` < `0.3439` → IC=+0.398 (n=47)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.3439 (IC base=+0.333)

- **PATRÓN** `T_h` > `0.4216` → IC=+0.344 (n=126)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 0.4216 (IC base=+0.333)

- **PATRÓN** `dist_50` > `0.4666` → IC=+0.485 (n=64)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.4666 (IC base=+0.333)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.347 (n=155)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.333)

- **PATRÓN** `edge` > `0.099` → IC=+0.424 (n=312)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.099 (IC base=+0.389)

- **PATRÓN** `sigma_h` > `0.0085` → IC=+0.404 (n=280)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0085 (IC base=+0.389)

- **PATRÓN** `T_h` < `0.7285` → IC=+0.421 (n=138)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.7285 (IC base=+0.389)

- **PATRÓN** `dist_50` > `0.3641` → IC=+0.440 (n=312)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.3641 (IC base=+0.389)

- **PATRÓN** `hora_utc` < `3.0` → IC=+0.473 (n=148)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 3.0 (IC base=+0.389)

### RESOLUTION_SNIPER#BTC#sniper
- **PATRÓN** `edge` > `0.0972` → IC=+0.278 (n=79)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.0972 (IC base=+0.210)

- **PATRÓN** `sigma_h` < `0.0069` → IC=+0.284 (n=35)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0069 (IC base=+0.210)

- **PATRÓN** `sigma_h` > `0.0126` → IC=+0.259 (n=27)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0126 (IC base=+0.210)

- **PATRÓN** `T_h` > `1.4441` → IC=+0.245 (n=53)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 1.4441 (IC base=+0.210)

- **PATRÓN** `dist_50` > `0.47` → IC=+0.272 (n=55)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.47 (IC base=+0.210)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.243 (n=72)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.210)

### RESOLUTION_SNIPER#ETH#sniper
- **PATRÓN** `edge` > `0.1246` → IC=+0.444 (n=16)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.1246 (IC base=+0.284)

- **PATRÓN** `sigma_h` < `0.0084` → IC=+0.340 (n=23)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0084 (IC base=+0.284)

- **PATRÓN** `sigma_h` > `0.0099` → IC=+0.333 (n=16)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0099 (IC base=+0.284)

- **PATRÓN** `T_h` < `0.7719` → IC=+0.375 (n=30)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.7719 (IC base=+0.284)

- **PATRÓN** `dist_50` > `0.4377` → IC=+0.444 (n=16)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.4377 (IC base=+0.284)

- **PATRÓN** `edge` > `0.0992` → IC=+0.453 (n=62)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.0992 (IC base=+0.408)

- **PATRÓN** `sigma_h` < `0.0108` → IC=+0.417 (n=70)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0108 (IC base=+0.408)

- **PATRÓN** `T_h` < `1.2028` → IC=+0.444 (n=70)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 1.2028 (IC base=+0.408)

- **PATRÓN** `dist_50` > `0.4122` → IC=+0.484 (n=62)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.4122 (IC base=+0.408)

- **PATRÓN** `hora_utc` < `3.0` → IC=+0.444 (n=34)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 3.0 (IC base=+0.408)

### RESOLUTION_SNIPER#SOL#sniper
- **PATRÓN** `edge` > `0.1338` → IC=+0.488 (n=82)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.1338 (IC base=+0.420)

- **PATRÓN** `sigma_h` < `0.0155` → IC=+0.473 (n=72)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0155 (IC base=+0.420)

- **PATRÓN** `T_h` < `1.0173` → IC=+0.419 (n=72)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 1.0173 (IC base=+0.420)

- **PATRÓN** `T_h` > `0.3968` → IC=+0.429 (n=82)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 0.3968 (IC base=+0.420)

- **PATRÓN** `dist_50` > `0.357` → IC=+0.474 (n=74)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.357 (IC base=+0.420)

- **PATRÓN** `edge` > `0.1767` → IC=+0.473 (n=110)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.1767 (IC base=+0.462)

- **PATRÓN** `sigma_h` < `0.0162` → IC=+0.470 (n=165)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0162 (IC base=+0.462)

- **PATRÓN** `T_h` < `0.8021` → IC=+0.460 (n=73)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.8021 (IC base=+0.462)

- **PATRÓN** `T_h` > `1.4841` → IC=+0.482 (n=55)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 1.4841 (IC base=+0.462)

- **PATRÓN** `dist_50` > `0.4455` → IC=+0.487 (n=148)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.4455 (IC base=+0.462)

- **PATRÓN** `hora_utc` < `14.0` → IC=+0.468 (n=154)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 14.0 (IC base=+0.462)

### STREAK_FADE_15M
- **FILTRO** `streak_len` > `5.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `streak_len` > 5.0
  - _Potencial_: sin este filtro IC_bueno=+0.023 (n=518)

- **FILTRO** `py_entrada` < `0.495` → IC=-0.180 (n=23)

  - _Acción_: SKIP cuando `py_entrada` < 0.495
  - _Potencial_: sin este filtro IC_bueno=+0.077 (n=556)

- **PATRÓN** `streak_estiramiento` < `0.3813` → IC=+0.138 (n=172)

  - _Acción_: Kelly boost +0.69€ cuando `streak_estiramiento` < 0.3813 (IC base=+0.018)

- **PATRÓN** `streak_estiramiento` < `0.8362` → IC=+0.127 (n=387)

  - _Acción_: Kelly boost +0.64€ cuando `streak_estiramiento` < 0.8362 (IC base=+0.066)

### STREAK_FADE_15M#ETH#15min
- **FILTRO** `py_entrada` < `0.505` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `py_entrada` < 0.505
  - _Potencial_: sin este filtro IC_bueno=+0.026 (n=17)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.132 (n=36)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.66€ cuando `hora_utc` < 15.0 (IC base=+0.093)

- **PATRÓN** `py_entrada` < `0.495` → IC=+0.152 (n=21)

  - _Acción_: Kelly boost +0.76€ cuando `py_entrada` < 0.495 (IC base=+0.093)

- **PATRÓN** `streak_estiramiento` < `0.5551` → IC=+0.222 (n=16)

  - _Acción_: Kelly boost +1.00€ cuando `streak_estiramiento` < 0.5551 (IC base=+0.093)

- **PATRÓN** `ballena_activa_n` < `103.0` → IC=+0.122 (n=35)

  - _Acción_: Kelly boost +0.61€ cuando `ballena_activa_n` < 103.0 (IC base=+0.093)

### STREAK_FADE_15M#SOL#15min
- **FILTRO** `py_entrada` > `0.495` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `py_entrada` > 0.495
  - _Potencial_: sin este filtro IC_bueno=+0.190 (n=27)

- **PATRÓN** `py_entrada` < `0.495` → IC=+0.190 (n=27)

  - _Acción_: Kelly boost +0.95€ cuando `py_entrada` < 0.495 (IC base=+0.068)

- **PATRÓN** `libro_liquidez` > `2474.7486` → IC=+0.196 (n=21)

  - _Acción_: Kelly boost +0.98€ cuando `libro_liquidez` > 2474.7486 (IC base=+0.068)

### STREAK_FADE_15M#XRP#15min
- **PATRÓN** `streak_estiramiento` < `0.2918` → IC=+0.153 (n=93)

  - _Acción_: Kelly boost +0.76€ cuando `streak_estiramiento` < 0.2918 (IC base=+0.030)

- **PATRÓN** `streak_estiramiento` < `0.3894` → IC=+0.201 (n=135)

  - _Acción_: Kelly boost +1.00€ cuando `streak_estiramiento` < 0.3894 (IC base=+0.088)

### STREAK_FADE_5M#ETH#5min
- **FILTRO** `hora_utc` > `7.0` → IC=-0.192 (n=50)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 7.0
  - _Potencial_: sin este filtro IC_bueno=+0.013 (n=115)

### STREAK_FADE_5M#SOL#5min
- **FILTRO** `py_entrada` > `0.5` → IC=-0.157 (n=33)

  - _Acción_: SKIP cuando `py_entrada` > 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.062 (n=71)

- **FILTRO** `libro_liquidez` < `3678.6572` → IC=-0.214 (n=26)

  - _Acción_: SKIP cuando `libro_liquidez` < 3678.6572
  - _Potencial_: sin este filtro IC_bueno=+0.062 (n=78)

- **FILTRO** `hora_utc` < `12.0` → IC=-0.167 (n=31)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 12.0
  - _Potencial_: sin este filtro IC_bueno=-0.061 (n=64)

- **FILTRO** `py_entrada` > `0.515` → IC=-0.167 (n=19)

  - _Acción_: SKIP cuando `py_entrada` > 0.515
  - _Potencial_: sin este filtro IC_bueno=-0.077 (n=76)

- **FILTRO** `streak_len` > `3.0` → IC=-0.222 (n=16)

  - _Acción_: SKIP cuando `streak_len` > 3.0
  - _Potencial_: sin este filtro IC_bueno=-0.068 (n=79)

### STREAK_FADE_5M#XRP#5min
- **FILTRO** `libro_spread` > `0.02` → IC=-0.152 (n=21)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=-0.042 (n=826)

- **FILTRO** `libro_spread` > `0.03` → IC=-0.122 (n=35)

  - _Acción_: SKIP cuando `libro_spread` > 0.03
  - _Potencial_: sin este filtro IC_bueno=+0.015 (n=878)

### STREAK_FADE_60M
- **FILTRO** `py_entrada` < `0.515` → IC=-0.214 (n=19)

  - _Acción_: SKIP cuando `py_entrada` < 0.515
  - _Potencial_: sin este filtro IC_bueno=+0.146 (n=46)

- **PATRÓN** `py_entrada` > `0.515` → IC=+0.146 (n=46)

  - _Acción_: Kelly boost +0.73€ cuando `py_entrada` > 0.515 (IC base=+0.037)

- **PATRÓN** `streak_estiramiento` < `0.538` → IC=+0.177 (n=29)

  - _Acción_: Kelly boost +0.89€ cuando `streak_estiramiento` < 0.538 (IC base=-0.004)

### STREAK_FADE_60M#ETH#60min
- **FILTRO** `hora_utc` < `17.0` → IC=-0.136 (n=20)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 17.0
  - _Potencial_: sin este filtro IC_bueno=-0.056 (n=7)

- **FILTRO** `hora_utc` > `3.0` → IC=-0.136 (n=20)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 3.0
  - _Potencial_: sin este filtro IC_bueno=-0.056 (n=7)

- **FILTRO** `py_entrada` < `0.515` → IC=-0.227 (n=20)

  - _Acción_: SKIP cuando `py_entrada` < 0.515
  - _Potencial_: sin este filtro IC_bueno=+0.167 (n=7)

- **FILTRO** `streak_len` > `4.0` → IC=-0.132 (n=17)

  - _Acción_: SKIP cuando `streak_len` > 4.0
  - _Potencial_: sin este filtro IC_bueno=-0.083 (n=10)

### STREAK_FADE_60M#SOL#60min
- **FILTRO** `py_entrada` < `0.525` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `py_entrada` < 0.525
  - _Potencial_: sin este filtro IC_bueno=+0.029 (n=15)

- **PATRÓN** `streak_estiramiento` < `0.6439` → IC=+0.208 (n=22)

  - _Acción_: Kelly boost +1.00€ cuando `streak_estiramiento` < 0.6439 (IC base=+0.022)

### STREAK_MOM_5M#ETH#5min
- **FILTRO** `streak_len` > `3.0` → IC=-0.155 (n=27)

  - _Acción_: SKIP cuando `streak_len` > 3.0
  - _Potencial_: sin este filtro IC_bueno=+0.018 (n=1143)

### STREAK_MOM_5M#SOL#5min
- **FILTRO** `py_entrada` < `0.5` → IC=-0.128 (n=41)

  - _Acción_: SKIP cuando `py_entrada` < 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.005 (n=1387)

### STREAK_MOM_5M#XRP#5min
- **FILTRO** `py_entrada` < `0.5` → IC=-0.121 (n=27)

  - _Acción_: SKIP cuando `py_entrada` < 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.007 (n=1244)

- **FILTRO** `streak_len` > `3.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `streak_len` > 3.0
  - _Potencial_: sin este filtro IC_bueno=+0.025 (n=1342)

### STRUCT_NO_15M
- **FILTRO** `hora_utc` < `15.0` → IC=-0.167 (n=25)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 15.0
  - _Potencial_: sin este filtro IC_bueno=-0.107 (n=26)

- **FILTRO** `hora_utc` > `4.0` → IC=-0.167 (n=37)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 4.0
  - _Potencial_: sin este filtro IC_bueno=-0.062 (n=14)

- **FILTRO** `py_entrada` < `0.455` → IC=-0.206 (n=15)

  - _Acción_: SKIP cuando `py_entrada` < 0.455
  - _Potencial_: sin este filtro IC_bueno=-0.105 (n=36)

- **FILTRO** `libro_liquidez` < `6744.0765` → IC=-0.175 (n=38)

  - _Acción_: SKIP cuando `libro_liquidez` < 6744.0765
  - _Potencial_: sin este filtro IC_bueno=-0.033 (n=13)

### STRUCT_NO_15M#BTC#15min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.167 (n=19)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.021 (n=5967)

### STRUCT_NO_15M#ETH#15min
- **FILTRO** `hora_utc` < `15.0` → IC=-0.167 (n=25)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 15.0
  - _Potencial_: sin este filtro IC_bueno=-0.107 (n=26)

- **FILTRO** `hora_utc` > `4.0` → IC=-0.167 (n=37)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 4.0
  - _Potencial_: sin este filtro IC_bueno=-0.062 (n=14)

- **FILTRO** `py_entrada` < `0.455` → IC=-0.206 (n=15)

  - _Acción_: SKIP cuando `py_entrada` < 0.455
  - _Potencial_: sin este filtro IC_bueno=-0.105 (n=36)

- **FILTRO** `libro_liquidez` < `6744.0765` → IC=-0.175 (n=38)

  - _Acción_: SKIP cuando `libro_liquidez` < 6744.0765
  - _Potencial_: sin este filtro IC_bueno=-0.033 (n=13)

### STRUCT_NO_15M#SOL#15min
- **FILTRO** `py_entrada` < `0.495` → IC=-0.159 (n=39)

  - _Acción_: SKIP cuando `py_entrada` < 0.495
  - _Potencial_: sin este filtro IC_bueno=+0.016 (n=3535)

### UPDOWN_GBM#15min
- **PATRÓN** `sigma_h` < `0.0059` → IC=+0.184 (n=2323)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.92€ cuando `sigma_h` < 0.0059 (IC base=+0.131)

- **PATRÓN** `drift_60min` |x|≤ `0.2339` → IC=+0.157 (n=6970)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.78€ cuando `drift_60min` |x|≤ 0.2339 (IC base=+0.131)

- **PATRÓN** `drift_15min` |x|≤ `1.124` → IC=+0.132 (n=6968)

  - _Acción_: Kelly boost +0.66€ cuando `drift_15min` |x|≤ 1.124 (IC base=+0.131)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0645` → IC=+0.131 (n=6967)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.66€ cuando `delta_ratio_macro` |x|> 0.0645 (IC base=+0.131)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.0986` → IC=+0.142 (n=2202)

  - _Acción_: Kelly boost +0.71€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.0986 (IC base=+0.131)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.141 (n=6436)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.71€ cuando `hora_utc` > 6.0 (IC base=+0.131)

- **PATRÓN** `ibs_15` > `0.55` → IC=+0.205 (n=6227)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.55 (IC base=+0.131)

- **PATRÓN** `sigma_ewma_delta_pct` > `18.963` → IC=+0.221 (n=1300)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 18.963 (IC base=+0.131)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.152 (n=3622)

  - _Acción_: Kelly boost +0.76€ cuando `libro_spread` < 0.01 (IC base=+0.131)

- **PATRÓN** `libro_liquidez` > `4341.9197` → IC=+0.173 (n=2322)

  - _Acción_: Kelly boost +0.87€ cuando `libro_liquidez` > 4341.9197 (IC base=+0.131)

### UPDOWN_GBM#60min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.222 (n=16)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.015 (n=2767)

### UPDOWN_GBM#BTC#15min
- **PATRÓN** `sigma_h` < `0.0055` → IC=+0.227 (n=838)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0055 (IC base=+0.208)

- **PATRÓN** `drift_60min` |x|≤ `0.0772` → IC=+0.243 (n=419)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0772 (IC base=+0.208)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2623` → IC=+0.230 (n=317)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2623 (IC base=+0.208)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.2192` → IC=+0.219 (n=579)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.2192 (IC base=+0.208)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.231 (n=880)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.208)

- **PATRÓN** `ibs_15` > `0.702` → IC=+0.274 (n=952)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.702 (IC base=+0.208)

- **PATRÓN** `dist_vwap_pct` > `0.4131` → IC=+0.232 (n=263)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.4131 (IC base=+0.208)

- **PATRÓN** `dist_vwap_pct` < `0.5699` → IC=+0.211 (n=1075)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5699 (IC base=+0.208)

- **PATRÓN** `sigma_ewma_delta_pct` > `17.959` → IC=+0.287 (n=294)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 17.959 (IC base=+0.208)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.210 (n=1234)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.208)

- **PATRÓN** `libro_liquidez` > `11807.429` → IC=+0.221 (n=635)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 11807.429 (IC base=+0.208)

### UPDOWN_GBM#ETH#15min
- **PATRÓN** `sigma_h` < `0.0068` → IC=+0.147 (n=1072)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.74€ cuando `sigma_h` < 0.0068 (IC base=+0.132)

- **PATRÓN** `drift_60min` |x|≤ `0.0668` → IC=+0.152 (n=536)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.76€ cuando `drift_60min` |x|≤ 0.0668 (IC base=+0.132)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0818` → IC=+0.140 (n=1089)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.70€ cuando `delta_ratio_macro` |x|> 0.0818 (IC base=+0.132)

- **PATRÓN** `hora_utc` > `16.0` → IC=+0.147 (n=488)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.73€ cuando `hora_utc` > 16.0 (IC base=+0.132)

- **PATRÓN** `ibs_15` > `0.4753` → IC=+0.218 (n=1218)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.4753 (IC base=+0.132)

- **PATRÓN** `dist_vwap_pct` > `0.1262` → IC=+0.145 (n=750)

  - _Acción_: Kelly boost +0.72€ cuando `dist_vwap_pct` > 0.1262 (IC base=+0.132)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.04` → IC=+0.279 (n=206)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.04 (IC base=+0.132)

- **PATRÓN** `libro_liquidez` > `6107.0908` → IC=+0.174 (n=553)

  - _Acción_: Kelly boost +0.87€ cuando `libro_liquidez` > 6107.0908 (IC base=+0.132)

### UPDOWN_GBM#SOL#15min
- **PATRÓN** `ibs_15` > `0.8333` → IC=+0.145 (n=727)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +0.72€ cuando `ibs_15` > 0.8333 (IC base=+0.046)

### UPDOWN_GBM#XRP#15min
- **PATRÓN** `sigma_h` > `0.0117` → IC=+0.141 (n=1733)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.70€ cuando `sigma_h` > 0.0117 (IC base=+0.134)

- **PATRÓN** `drift_60min` |x|≤ `0.2398` → IC=+0.171 (n=1733)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.85€ cuando `drift_60min` |x|≤ 0.2398 (IC base=+0.134)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0587` → IC=+0.135 (n=1733)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.67€ cuando `delta_ratio_macro` |x|> 0.0587 (IC base=+0.134)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.0933` → IC=+0.182 (n=546)

  - _Acción_: Kelly boost +0.91€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.0933 (IC base=+0.134)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.139 (n=1578)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.70€ cuando `hora_utc` > 6.0 (IC base=+0.134)

- **PATRÓN** `hora_utc` < `14.0` → IC=+0.140 (n=1529)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.70€ cuando `hora_utc` < 14.0 (IC base=+0.134)

- **PATRÓN** `ibs_15` > `0.6923` → IC=+0.230 (n=1160)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.6923 (IC base=+0.134)

- **PATRÓN** `dist_vwap_pct` > `0.2145` → IC=+0.139 (n=793)

  - _Acción_: Kelly boost +0.69€ cuando `dist_vwap_pct` > 0.2145 (IC base=+0.134)

- **PATRÓN** `sigma_ewma_delta_pct` > `20.9` → IC=+0.185 (n=293)

  - _Acción_: Kelly boost +0.92€ cuando `sigma_ewma_delta_pct` > 20.9 (IC base=+0.134)

- **PATRÓN** `libro_liquidez` > `2946.3003` → IC=+0.174 (n=786)

  - _Acción_: Kelly boost +0.87€ cuando `libro_liquidez` > 2946.3003 (IC base=+0.134)

### UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD
- **PATRÓN** `sigma_h` > `0.0058` → IC=+0.384 (n=395)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0058 (IC base=+0.363)

- **PATRÓN** `drift_60min` |x|≤ `0.151` → IC=+0.364 (n=768)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.151 (IC base=+0.363)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1417` → IC=+0.376 (n=580)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.1417 (IC base=+0.363)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1007` → IC=+0.378 (n=260)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1007 (IC base=+0.363)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.372 (n=914)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 4.0 (IC base=+0.363)

- **PATRÓN** `ibs_15` > `0.7863` → IC=+0.391 (n=871)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.7863 (IC base=+0.363)

- **PATRÓN** `dist_vwap_pct` > `0.273` → IC=+0.385 (n=379)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.273 (IC base=+0.363)

- **PATRÓN** `dist_vwap_pct` < `0.5715` → IC=+0.363 (n=983)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5715 (IC base=+0.363)

- **PATRÓN** `sigma_ewma_delta_pct` > `18.725` → IC=+0.383 (n=280)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 18.725 (IC base=+0.363)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.364 (n=1056)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.363)

- **PATRÓN** `libro_liquidez` > `9881.1452` → IC=+0.374 (n=395)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 9881.1452 (IC base=+0.363)

### UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min
- **PATRÓN** `sigma_h` > `0.0049` → IC=+0.386 (n=191)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0049 (IC base=+0.361)

- **PATRÓN** `drift_60min` |x|≤ `0.1544` → IC=+0.366 (n=371)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1544 (IC base=+0.361)

- **PATRÓN** `drift_15min` |x|≤ `0.42` → IC=+0.367 (n=186)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 0.42 (IC base=+0.361)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2146` → IC=+0.370 (n=191)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2146 (IC base=+0.361)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1356` → IC=+0.388 (n=159)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1356 (IC base=+0.361)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.379 (n=387)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.361)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.362 (n=432)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 17.0 (IC base=+0.361)

- **PATRÓN** `ibs_15` > `0.8038` → IC=+0.379 (n=421)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8038 (IC base=+0.361)

- **PATRÓN** `dist_vwap_pct` > `0.2573` → IC=+0.396 (n=190)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2573 (IC base=+0.361)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.506` → IC=+0.377 (n=258)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 6.506 (IC base=+0.361)

- **PATRÓN** `libro_liquidez` > `15040.1489` → IC=+0.391 (n=191)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 15040.1489 (IC base=+0.361)

- **PATRÓN** `ballena_activa_n` < `398.0` → IC=+0.385 (n=250)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 398.0 (IC base=+0.361)

### UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min
- **PATRÓN** `sigma_h` < `0.007` → IC=+0.363 (n=451)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.007 (IC base=+0.364)

- **PATRÓN** `sigma_h` > `0.0055` → IC=+0.381 (n=300)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0055 (IC base=+0.364)

- **PATRÓN** `drift_60min` |x|≤ `0.1062` → IC=+0.368 (n=301)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1062 (IC base=+0.364)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1252` → IC=+0.381 (n=300)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.1252 (IC base=+0.364)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1013` → IC=+0.380 (n=140)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1013 (IC base=+0.364)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.373 (n=479)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 4.0 (IC base=+0.364)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.368 (n=211)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.364)

- **PATRÓN** `ibs_15` > `0.7574` → IC=+0.398 (n=450)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.7574 (IC base=+0.364)

- **PATRÓN** `dist_vwap_pct` > `0.4673` → IC=+0.377 (n=128)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.4673 (IC base=+0.364)

- **PATRÓN** `sigma_ewma_delta_pct` > `21.857` → IC=+0.386 (n=103)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 21.857 (IC base=+0.364)

- **PATRÓN** `sigma_ewma_delta_pct` < `13.666` → IC=+0.368 (n=414)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 13.666 (IC base=+0.364)

- **PATRÓN** `libro_liquidez` > `3750.0434` → IC=+0.367 (n=300)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3750.0434 (IC base=+0.364)

### UPDOWN_GBM_15M_TARDIO
- **FILTRO** `sigma_h` > `0.008` → IC=-0.203 (n=3197)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.008
  - _Potencial_: sin este filtro IC_bueno=+0.030 (n=3198)

- **FILTRO** `drift_15min` |x|> `0.9488` → IC=-0.158 (n=1598)
  - _Por qué funciona_: drift fuerte en 15min → momentum reciente ya en el precio Polymarket
  - _Acción_: SKIP cuando `drift_15min` |x|> 0.9488
  - _Potencial_: sin este filtro IC_bueno=-0.063 (n=4796)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.219 (n=2855)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.021 (n=3540)

- **FILTRO** `libro_liquidez` < `4442.5032` → IC=-0.173 (n=4220)

  - _Acción_: SKIP cuando `libro_liquidez` < 4442.5032
  - _Potencial_: sin este filtro IC_bueno=+0.082 (n=2175)

- **PATRÓN** `ibs_15` > `0.6306` → IC=+0.277 (n=1403)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.6306 (IC base=-0.086)

- **PATRÓN** `dist_vwap_pct` > `0.1169` → IC=+0.207 (n=828)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1169 (IC base=-0.086)

- **PATRÓN** `dist_vwap_pct` < `0.4333` → IC=+0.201 (n=1395)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.4333 (IC base=-0.086)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2278` → IC=+0.268 (n=2126)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2278 (IC base=+0.001)

- **PATRÓN** `ibs_15` < `0.3781` → IC=+0.282 (n=6379)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.3781 (IC base=+0.001)

- **PATRÓN** `dist_vwap_pct` > `0.7112` → IC=+0.263 (n=927)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7112 (IC base=+0.001)

### UPDOWN_GBM_15M_TARDIO#BTC#15min
- **FILTRO** `pct_spot_vs_ref` |x|> `0.0342` → IC=-0.215 (n=3266)
  - _Por qué funciona_: precio spot lejos de la referencia → señal GBM sobreextiende; riesgo de reversión
  - _Acción_: SKIP cuando `pct_spot_vs_ref` |x|> 0.0342
  - _Potencial_: sin este filtro IC_bueno=-0.076 (n=1089)

- **FILTRO** `sigma_ewma_delta_pct` > `22.129` → IC=-0.236 (n=607)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 22.129
  - _Potencial_: sin este filtro IC_bueno=-0.171 (n=3748)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1422` → IC=+0.280 (n=221)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1422 (IC base=+0.067)

- **PATRÓN** `ibs_15` > `0.7503` → IC=+0.310 (n=514)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.7503 (IC base=+0.067)

- **PATRÓN** `dist_vwap_pct` > `0.1068` → IC=+0.283 (n=334)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1068 (IC base=+0.067)

- **PATRÓN** `dist_vwap_pct` < `0.5565` → IC=+0.285 (n=575)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5565 (IC base=+0.067)

- **PATRÓN** `sigma_ewma_delta_pct` > `21.573` → IC=+0.130 (n=255)

  - _Acción_: Kelly boost +0.65€ cuando `sigma_ewma_delta_pct` > 21.573 (IC base=+0.067)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0659` → IC=+0.217 (n=90)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.0659 (IC base=-0.180)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1404` → IC=+0.281 (n=39)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1404 (IC base=-0.180)

- **PATRÓN** `ibs_15` < `0.6353` → IC=+0.283 (n=90)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.6353 (IC base=-0.180)

- **PATRÓN** `dist_vwap_pct` < `0.052` → IC=+0.260 (n=73)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.052 (IC base=-0.180)

- **PATRÓN** `ballena_activa_n` < `381.0` → IC=+0.293 (n=90)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 381.0 (IC base=-0.180)

### UPDOWN_GBM_15M_TARDIO#ETH#15min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.132 (n=17)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.154 (n=922)

- **PATRÓN** `sigma_h` < `0.0067` → IC=+0.161 (n=705)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.80€ cuando `sigma_h` < 0.0067 (IC base=+0.148)

- **PATRÓN** `sigma_h` > `0.0053` → IC=+0.150 (n=470)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.75€ cuando `sigma_h` > 0.0053 (IC base=+0.148)

- **PATRÓN** `drift_60min` |x|≤ `0.0716` → IC=+0.176 (n=310)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.88€ cuando `drift_60min` |x|≤ 0.0716 (IC base=+0.148)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.2968` → IC=+0.181 (n=559)

  - _Acción_: Kelly boost +0.90€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.2968 (IC base=+0.148)

- **PATRÓN** `hora_utc` > `11.0` → IC=+0.173 (n=503)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.87€ cuando `hora_utc` > 11.0 (IC base=+0.148)

- **PATRÓN** `ibs_15` > `0.563` → IC=+0.240 (n=705)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.563 (IC base=+0.148)

- **PATRÓN** `dist_vwap_pct` > `0.6745` → IC=+0.167 (n=139)

  - _Acción_: Kelly boost +0.83€ cuando `dist_vwap_pct` > 0.6745 (IC base=+0.148)

- **PATRÓN** `dist_vwap_pct` < `0.1597` → IC=+0.149 (n=539)

  - _Acción_: Kelly boost +0.74€ cuando `dist_vwap_pct` < 0.1597 (IC base=+0.148)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.588` → IC=+0.244 (n=131)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.588 (IC base=+0.148)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.154 (n=922)

  - _Acción_: Kelly boost +0.77€ cuando `libro_spread` < 0.01 (IC base=+0.148)

- **PATRÓN** `libro_liquidez` > `5252.8024` → IC=+0.172 (n=470)

  - _Acción_: Kelly boost +0.86€ cuando `libro_liquidez` > 5252.8024 (IC base=+0.148)

- **PATRÓN** `sigma_h` < `0.0055` → IC=+0.259 (n=1124)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0055 (IC base=+0.234)

- **PATRÓN** `drift_60min` |x|≤ `0.484` → IC=+0.243 (n=2555)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.484 (IC base=+0.234)

- **PATRÓN** `drift_15min` |x|≤ `0.8367` → IC=+0.248 (n=2248)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 0.8367 (IC base=+0.234)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1956` → IC=+0.257 (n=1158)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.1956 (IC base=+0.234)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.241 (n=941)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.234)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.239 (n=1129)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.234)

- **PATRÓN** `ibs_15` < `0.1956` → IC=+0.295 (n=1703)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.1956 (IC base=+0.234)

- **PATRÓN** `dist_vwap_pct` > `0.2426` → IC=+0.250 (n=861)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2426 (IC base=+0.234)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.574` → IC=+0.240 (n=1101)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.574 (IC base=+0.234)

- **PATRÓN** `sigma_ewma_delta_pct` < `12.254` → IC=+0.237 (n=2679)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 12.254 (IC base=+0.234)

### UPDOWN_GBM_15M_TARDIO#SOL#15min
- **FILTRO** `pct_spot_vs_ref` |x|> `0.1562` → IC=-0.293 (n=524)
  - _Por qué funciona_: precio spot lejos de la referencia → señal GBM sobreextiende; riesgo de reversión
  - _Acción_: SKIP cuando `pct_spot_vs_ref` |x|> 0.1562
  - _Potencial_: sin este filtro IC_bueno=-0.161 (n=1019)

- **FILTRO** `drift_60min` |x|> `0.2011` → IC=-0.285 (n=385)
  - _Por qué funciona_: drift fuerte en 1h → el movimiento ya está priceado en Polymarket; edge agotado
  - _Acción_: SKIP cuando `drift_60min` |x|> 0.2011
  - _Potencial_: sin este filtro IC_bueno=-0.179 (n=1158)

- **FILTRO** `drift_15min` |x|> `1.0228` → IC=-0.304 (n=385)
  - _Por qué funciona_: drift fuerte en 15min → momentum reciente ya en el precio Polymarket
  - _Acción_: SKIP cuando `drift_15min` |x|> 1.0228
  - _Potencial_: sin este filtro IC_bueno=-0.173 (n=1158)

- **FILTRO** `sigma_ewma_delta_pct` > `6.129` → IC=-0.218 (n=335)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 6.129
  - _Potencial_: sin este filtro IC_bueno=-0.203 (n=1208)

- **FILTRO** `libro_spread` > `0.03` → IC=-0.271 (n=151)

  - _Acción_: SKIP cuando `libro_spread` > 0.03
  - _Potencial_: sin este filtro IC_bueno=-0.199 (n=1392)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1478` → IC=+0.188 (n=46)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.94€ cuando `delta_ratio_macro` |x|> 0.1478 (IC base=-0.206)

- **PATRÓN** `ibs_15` > `0.9231` → IC=+0.380 (n=23)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.9231 (IC base=-0.206)

- **PATRÓN** `dist_vwap_pct` < `0.4298` → IC=+0.158 (n=77)

  - _Acción_: Kelly boost +0.79€ cuando `dist_vwap_pct` < 0.4298 (IC base=-0.206)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2153` → IC=+0.254 (n=351)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2153 (IC base=-0.026)

- **PATRÓN** `ibs_15` < `0.381` → IC=+0.297 (n=1055)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.381 (IC base=-0.026)

- **PATRÓN** `dist_vwap_pct` < `0.2022` → IC=+0.260 (n=960)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.2022 (IC base=-0.026)

### UPDOWN_GBM_15M_TARDIO#XRP#15min
- **FILTRO** `pct_spot_vs_ref` |x|> `0.1211` → IC=-0.275 (n=883)
  - _Por qué funciona_: precio spot lejos de la referencia → señal GBM sobreextiende; riesgo de reversión
  - _Acción_: SKIP cuando `pct_spot_vs_ref` |x|> 0.1211
  - _Potencial_: sin este filtro IC_bueno=-0.165 (n=885)

- **FILTRO** `sigma_h` > `0.0119` → IC=-0.244 (n=1325)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0119
  - _Potencial_: sin este filtro IC_bueno=-0.149 (n=443)

- **FILTRO** `drift_15min` |x|> `1.2845` → IC=-0.281 (n=441)
  - _Por qué funciona_: drift fuerte en 15min → momentum reciente ya en el precio Polymarket
  - _Acción_: SKIP cuando `drift_15min` |x|> 1.2845
  - _Potencial_: sin este filtro IC_bueno=-0.200 (n=1327)

- **FILTRO** `libro_spread` > `0.04` → IC=-0.250 (n=26)

  - _Acción_: SKIP cuando `libro_spread` > 0.04
  - _Potencial_: sin este filtro IC_bueno=-0.220 (n=1742)

- **PATRÓN** `delta_ratio_macro` |x|> `0.132` → IC=+0.196 (n=21)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.98€ cuando `delta_ratio_macro` |x|> 0.132 (IC base=-0.220)

- **PATRÓN** `ibs_15` > `0.5856` → IC=+0.326 (n=21)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.5856 (IC base=-0.220)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0705` → IC=+0.280 (n=1297)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.0705 (IC base=-0.008)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1182` → IC=+0.281 (n=634)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1182 (IC base=-0.008)

- **PATRÓN** `ibs_15` < `0.3333` → IC=+0.294 (n=1454)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.3333 (IC base=-0.008)

- **PATRÓN** `dist_vwap_pct` > `1.0485` → IC=+0.323 (n=201)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.0485 (IC base=-0.008)

### UPDOWN_GBM_ETH_15M_HORA7
- **PATRÓN** `sigma_h` < `0.0064` → IC=+0.182 (n=61)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.91€ cuando `sigma_h` < 0.0064 (IC base=+0.113)

- **PATRÓN** `drift_60min` |x|≤ `0.1094` → IC=+0.167 (n=46)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.83€ cuando `drift_60min` |x|≤ 0.1094 (IC base=+0.113)

- **PATRÓN** `drift_15min` |x|≤ `0.7471` → IC=+0.162 (n=69)

  - _Acción_: Kelly boost +0.81€ cuando `drift_15min` |x|≤ 0.7471 (IC base=+0.113)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.235` → IC=+0.174 (n=44)

  - _Acción_: Kelly boost +0.87€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.235 (IC base=+0.113)

- **PATRÓN** `ibs_15` > `0.8357` → IC=+0.318 (n=31)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8357 (IC base=+0.113)

- **PATRÓN** `dist_vwap_pct` < `0.0949` → IC=+0.221 (n=41)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.0949 (IC base=+0.113)

- **PATRÓN** `sigma_ewma_delta_pct` > `20.341` → IC=+0.206 (n=15)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 20.341 (IC base=+0.113)

- **PATRÓN** `ballena_activa_n` < `56.0` → IC=+0.177 (n=29)

  - _Acción_: Kelly boost +0.89€ cuando `ballena_activa_n` < 56.0 (IC base=+0.113)

- **PATRÓN** `drift_60min` |x|≤ `0.0854` → IC=+0.159 (n=80)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.79€ cuando `drift_60min` |x|≤ 0.0854 (IC base=+0.050)

- **PATRÓN** `dist_vwap_pct` > `0.1929` → IC=+0.137 (n=100)

  - _Acción_: Kelly boost +0.69€ cuando `dist_vwap_pct` > 0.1929 (IC base=+0.050)

### UPDOWN_GBM_ETH_15M_HORA7#ETH#15min
- **PATRÓN** `sigma_h` < `0.0064` → IC=+0.182 (n=61)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.91€ cuando `sigma_h` < 0.0064 (IC base=+0.113)

- **PATRÓN** `drift_60min` |x|≤ `0.1094` → IC=+0.167 (n=46)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.83€ cuando `drift_60min` |x|≤ 0.1094 (IC base=+0.113)

- **PATRÓN** `drift_15min` |x|≤ `0.7471` → IC=+0.162 (n=69)

  - _Acción_: Kelly boost +0.81€ cuando `drift_15min` |x|≤ 0.7471 (IC base=+0.113)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.235` → IC=+0.174 (n=44)

  - _Acción_: Kelly boost +0.87€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.235 (IC base=+0.113)

- **PATRÓN** `ibs_15` > `0.8357` → IC=+0.318 (n=31)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8357 (IC base=+0.113)

- **PATRÓN** `dist_vwap_pct` < `0.0949` → IC=+0.221 (n=41)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.0949 (IC base=+0.113)

- **PATRÓN** `sigma_ewma_delta_pct` > `20.341` → IC=+0.206 (n=15)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 20.341 (IC base=+0.113)

- **PATRÓN** `ballena_activa_n` < `56.0` → IC=+0.177 (n=29)

  - _Acción_: Kelly boost +0.89€ cuando `ballena_activa_n` < 56.0 (IC base=+0.113)

- **PATRÓN** `drift_60min` |x|≤ `0.0854` → IC=+0.159 (n=80)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.79€ cuando `drift_60min` |x|≤ 0.0854 (IC base=+0.050)

- **PATRÓN** `dist_vwap_pct` > `0.1929` → IC=+0.137 (n=100)

  - _Acción_: Kelly boost +0.69€ cuando `dist_vwap_pct` > 0.1929 (IC base=+0.050)

### UPDOWN_GBM_IBS_ALTO
- **PATRÓN** `sigma_h` < `0.0035` → IC=+0.298 (n=527)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0035 (IC base=+0.285)

- **PATRÓN** `sigma_h` > `0.0068` → IC=+0.296 (n=527)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0068 (IC base=+0.285)

- **PATRÓN** `drift_60min` |x|≤ `0.0714` → IC=+0.306 (n=695)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0714 (IC base=+0.285)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0665` → IC=+0.287 (n=1579)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.0665 (IC base=+0.285)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.215` → IC=+0.288 (n=974)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.215 (IC base=+0.285)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.300 (n=1434)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.285)

- **PATRÓN** `ibs_15` > `0.8357` → IC=+0.310 (n=1580)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8357 (IC base=+0.285)

- **PATRÓN** `dist_vwap_pct` > `0.2773` → IC=+0.315 (n=668)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2773 (IC base=+0.285)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.54` → IC=+0.378 (n=342)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.54 (IC base=+0.285)

- **PATRÓN** `libro_liquidez` > `12965.0021` → IC=+0.303 (n=527)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 12965.0021 (IC base=+0.285)

### UPDOWN_GBM_IBS_ALTO#BTC#15min
- **PATRÓN** `sigma_h` < `0.0031` → IC=+0.301 (n=280)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0031 (IC base=+0.278)

- **PATRÓN** `sigma_h` > `0.0061` → IC=+0.286 (n=278)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0061 (IC base=+0.278)

- **PATRÓN** `drift_60min` |x|≤ `0.0763` → IC=+0.295 (n=368)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0763 (IC base=+0.278)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2674` → IC=+0.279 (n=278)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2674 (IC base=+0.278)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.2237` → IC=+0.288 (n=507)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.2237 (IC base=+0.278)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.300 (n=768)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.278)

- **PATRÓN** `ibs_15` > `0.8536` → IC=+0.305 (n=746)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8536 (IC base=+0.278)

- **PATRÓN** `dist_vwap_pct` > `0.2627` → IC=+0.306 (n=348)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2627 (IC base=+0.278)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.43` → IC=+0.378 (n=195)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.43 (IC base=+0.278)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.279 (n=1079)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.278)

- **PATRÓN** `libro_liquidez` > `14282.4496` → IC=+0.314 (n=379)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 14282.4496 (IC base=+0.278)

### UPDOWN_GBM_IBS_ALTO#ETH#15min
- **PATRÓN** `sigma_h` < `0.0046` → IC=+0.300 (n=328)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0046 (IC base=+0.292)

- **PATRÓN** `sigma_h` > `0.0056` → IC=+0.300 (n=498)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0056 (IC base=+0.292)

- **PATRÓN** `drift_60min` |x|≤ `0.0504` → IC=+0.325 (n=250)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0504 (IC base=+0.292)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0631` → IC=+0.294 (n=745)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.0631 (IC base=+0.292)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.101` → IC=+0.308 (n=233)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.101 (IC base=+0.292)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.299 (n=764)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 4.0 (IC base=+0.292)

- **PATRÓN** `ibs_15` > `0.845` → IC=+0.319 (n=745)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.845 (IC base=+0.292)

- **PATRÓN** `dist_vwap_pct` > `0.2918` → IC=+0.318 (n=322)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2918 (IC base=+0.292)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.615` → IC=+0.373 (n=148)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.615 (IC base=+0.292)

### UPDOWN_OU_5M
- **FILTRO** `divergencia_cvd_spot_perp` |x|> `0.106` → IC=-0.168 (n=242)

  - _Acción_: SKIP cuando `divergencia_cvd_spot_perp` |x|> 0.106
  - _Potencial_: sin este filtro IC_bueno=-0.082 (n=120)

- **FILTRO** `ballena_activa_n` > `42.0` → IC=-0.148 (n=248)

  - _Acción_: SKIP cuando `ballena_activa_n` > 42.0
  - _Potencial_: sin este filtro IC_bueno=-0.105 (n=127)

- **FILTRO** `pct_spot_vs_ref` |x|> `0.1237` → IC=-0.214 (n=131)
  - _Por qué funciona_: precio spot lejos de la referencia → señal GBM sobreextiende; riesgo de reversión
  - _Acción_: SKIP cuando `pct_spot_vs_ref` |x|> 0.1237
  - _Potencial_: sin este filtro IC_bueno=-0.080 (n=398)

- **FILTRO** `sigma_h` > `0.007` → IC=-0.179 (n=132)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.007
  - _Potencial_: sin este filtro IC_bueno=-0.091 (n=397)

### UPDOWN_OU_5M#BNB#5min
- **FILTRO** `sigma_h` < `0.0065` → IC=-0.450 (n=18)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0065
  - _Potencial_: sin este filtro IC_bueno=-0.375 (n=6)

- **FILTRO** `drift_15min` |x|> `0.2904` → IC=-0.447 (n=17)
  - _Por qué funciona_: drift fuerte en 15min → momentum reciente ya en el precio Polymarket
  - _Acción_: SKIP cuando `drift_15min` |x|> 0.2904
  - _Potencial_: sin este filtro IC_bueno=-0.389 (n=7)

- **FILTRO** `divergencia_cvd_spot_perp` |x|> `0.1682` → IC=-0.191 (n=40)

  - _Acción_: SKIP cuando `divergencia_cvd_spot_perp` |x|> 0.1682
  - _Potencial_: sin este filtro IC_bueno=-0.081 (n=41)

- **FILTRO** `ballena_activa_n` > `13.0` → IC=-0.160 (n=48)

  - _Acción_: SKIP cuando `ballena_activa_n` > 13.0
  - _Potencial_: sin este filtro IC_bueno=-0.054 (n=54)

### UPDOWN_OU_5M#BTC#5min
- **FILTRO** `delta_ratio_macro` |x|≤ `0.1442` → IC=-0.161 (n=57)
  - _Por qué funciona_: flow macro débil → el mercado no ha procesado aún la presión; lag explotable
  - _Acción_: SKIP cuando `delta_ratio_macro` |x|≤ 0.1442
  - _Potencial_: sin este filtro IC_bueno=-0.043 (n=171)

- **FILTRO** `drift_15min` |x|> `0.2798` → IC=-0.278 (n=25)
  - _Por qué funciona_: drift fuerte en 15min → momentum reciente ya en el precio Polymarket
  - _Acción_: SKIP cuando `drift_15min` |x|> 0.2798
  - _Potencial_: sin este filtro IC_bueno=-0.069 (n=49)

### UPDOWN_OU_5M#ETH#5min
- **FILTRO** `delta_ratio_macro` |x|≤ `0.1667` → IC=-0.167 (n=22)
  - _Por qué funciona_: flow macro débil → el mercado no ha procesado aún la presión; lag explotable
  - _Acción_: SKIP cuando `delta_ratio_macro` |x|≤ 0.1667
  - _Potencial_: sin este filtro IC_bueno=-0.074 (n=45)

- **FILTRO** `sigma_h` < `0.0052` → IC=-0.315 (n=25)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0052
  - _Potencial_: sin este filtro IC_bueno=-0.300 (n=13)

### UPDOWN_OU_5M#SOL#5min
- **FILTRO** `pct_spot_vs_ref` |x|> `0.1546` → IC=-0.260 (n=23)
  - _Por qué funciona_: precio spot lejos de la referencia → señal GBM sobreextiende; riesgo de reversión
  - _Acción_: SKIP cuando `pct_spot_vs_ref` |x|> 0.1546
  - _Potencial_: sin este filtro IC_bueno=-0.117 (n=45)

- **FILTRO** `sigma_h` > `0.0104` → IC=-0.220 (n=23)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0104
  - _Potencial_: sin este filtro IC_bueno=-0.138 (n=45)

- **FILTRO** `drift_60min` |x|> `0.4093` → IC=-0.278 (n=16)
  - _Por qué funciona_: drift fuerte en 1h → el movimiento ya está priceado en Polymarket; edge agotado
  - _Acción_: SKIP cuando `drift_60min` |x|> 0.4093
  - _Potencial_: sin este filtro IC_bueno=-0.130 (n=52)

- **FILTRO** `ballena_activa_n` > `10.0` → IC=-0.235 (n=47)

  - _Acción_: SKIP cuando `ballena_activa_n` > 10.0
  - _Potencial_: sin este filtro IC_bueno=+0.000 (n=16)

- **FILTRO** `pct_spot_vs_ref` |x|> `0.1446` → IC=-0.315 (n=25)
  - _Por qué funciona_: precio spot lejos de la referencia → señal GBM sobreextiende; riesgo de reversión
  - _Acción_: SKIP cuando `pct_spot_vs_ref` |x|> 0.1446
  - _Potencial_: sin este filtro IC_bueno=-0.115 (n=50)

- **FILTRO** `sigma_h` > `0.0083` → IC=-0.400 (n=18)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0083
  - _Potencial_: sin este filtro IC_bueno=-0.110 (n=57)

- **FILTRO** `sigma_h` < `0.0051` → IC=-0.250 (n=18)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0051
  - _Potencial_: sin este filtro IC_bueno=-0.161 (n=57)

- **FILTRO** `delta_ratio_macro` |x|≤ `0.0571` → IC=-0.200 (n=18)
  - _Por qué funciona_: flow macro débil → el mercado no ha procesado aún la presión; lag explotable
  - _Acción_: SKIP cuando `delta_ratio_macro` |x|≤ 0.0571
  - _Potencial_: sin este filtro IC_bueno=-0.178 (n=57)

- **FILTRO** `ballena_activa_n` > `3.0` → IC=-0.200 (n=38)

  - _Acción_: SKIP cuando `ballena_activa_n` > 3.0
  - _Potencial_: sin este filtro IC_bueno=-0.062 (n=14)

### WEEKLY_PRICE
- **PATRÓN** `ratio` < `0.9866` → IC=+0.252 (n=578)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` < 0.9866 (IC base=+0.122)

- **PATRÓN** `T_h` > `119.9477` → IC=+0.349 (n=3554)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 119.9477 (IC base=+0.328)

- **PATRÓN** `ratio` > `1.0005` → IC=+0.301 (n=1058)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` > 1.0005 (IC base=+0.328)

### WEEKLY_PRICE#BTC
- **PATRÓN** `ratio` < `0.9756` → IC=+0.190 (n=217)

  - _Acción_: Kelly boost +0.95€ cuando `ratio` < 0.9756 (IC base=+0.064)

- **PATRÓN** `T_h` > `111.9558` → IC=+0.316 (n=1332)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 111.9558 (IC base=+0.296)

- **PATRÓN** `ratio` > `1.0001` → IC=+0.284 (n=564)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` > 1.0001 (IC base=+0.296)

### WEEKLY_PRICE#ETH
- **PATRÓN** `ratio` < `0.9775` → IC=+0.361 (n=293)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` < 0.9775 (IC base=+0.185)

- **PATRÓN** `T_h` > `114.1701` → IC=+0.345 (n=1305)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 114.1701 (IC base=+0.312)

- **PATRÓN** `ratio` > `1.0204` → IC=+0.412 (n=328)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` > 1.0204 (IC base=+0.312)

### WEEKLY_PRICE#SOL
- **PATRÓN** `T_h` > `146.0788` → IC=+0.408 (n=314)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 146.0788 (IC base=+0.396)

## Estrategias nuevas sugeridas
_Derivadas de los patrones aprendidos:_

- **H-IBS-UPDOWN_GBM#15min**: dentro de BUY_YES, IBS > 0.55 sube el IC de +0.131 a +0.205 en UPDOWN_GBM#15min (n=6227). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM#BTC#15min**: dentro de BUY_YES, IBS > 0.702 sube el IC de +0.208 a +0.274 en UPDOWN_GBM#BTC#15min (n=952). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM#ETH#15min**: dentro de BUY_YES, IBS > 0.4753 sube el IC de +0.132 a +0.218 en UPDOWN_GBM#ETH#15min (n=1218). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM#XRP#15min**: dentro de BUY_YES, IBS > 0.6923 sube el IC de +0.134 a +0.230 en UPDOWN_GBM#XRP#15min (n=1160). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO**: dentro de BUY_YES, IBS > 0.6306 sube el IC de -0.086 a +0.277 en UPDOWN_GBM_15M_TARDIO (n=1403). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO**: dentro de BUY_NO, IBS < 0.3781 sube el IC de +0.001 a +0.282 en UPDOWN_GBM_15M_TARDIO (n=6379). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#BTC#15min**: dentro de BUY_YES, IBS > 0.7503 sube el IC de +0.067 a +0.310 en UPDOWN_GBM_15M_TARDIO#BTC#15min (n=514). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#BTC#15min**: dentro de BUY_NO, IBS < 0.6353 sube el IC de -0.180 a +0.283 en UPDOWN_GBM_15M_TARDIO#BTC#15min (n=90). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#ETH#15min**: dentro de BUY_YES, IBS > 0.563 sube el IC de +0.148 a +0.240 en UPDOWN_GBM_15M_TARDIO#ETH#15min (n=705). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#ETH#15min**: dentro de BUY_NO, IBS < 0.1956 sube el IC de +0.234 a +0.295 en UPDOWN_GBM_15M_TARDIO#ETH#15min (n=1703). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#SOL#15min**: dentro de BUY_YES, IBS > 0.9231 sube el IC de -0.206 a +0.380 en UPDOWN_GBM_15M_TARDIO#SOL#15min (n=23). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#SOL#15min**: dentro de BUY_NO, IBS < 0.381 sube el IC de -0.026 a +0.297 en UPDOWN_GBM_15M_TARDIO#SOL#15min (n=1055). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#XRP#15min**: dentro de BUY_YES, IBS > 0.5856 sube el IC de -0.220 a +0.326 en UPDOWN_GBM_15M_TARDIO#XRP#15min (n=21). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#XRP#15min**: dentro de BUY_NO, IBS < 0.3333 sube el IC de -0.008 a +0.294 en UPDOWN_GBM_15M_TARDIO#XRP#15min (n=1454). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_ETH_15M_HORA7**: dentro de BUY_YES, IBS > 0.8357 sube el IC de +0.113 a +0.318 en UPDOWN_GBM_ETH_15M_HORA7 (n=31). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_ETH_15M_HORA7#ETH#15min**: dentro de BUY_YES, IBS > 0.8357 sube el IC de +0.113 a +0.318 en UPDOWN_GBM_ETH_15M_HORA7#ETH#15min (n=31). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_IBS_ALTO**: dentro de BUY_YES, IBS > 0.8357 sube el IC de +0.285 a +0.310 en UPDOWN_GBM_IBS_ALTO (n=1580). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_IBS_ALTO#BTC#15min**: dentro de BUY_YES, IBS > 0.8536 sube el IC de +0.278 a +0.305 en UPDOWN_GBM_IBS_ALTO#BTC#15min (n=746). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_IBS_ALTO#ETH#15min**: dentro de BUY_YES, IBS > 0.845 sube el IC de +0.292 a +0.319 en UPDOWN_GBM_IBS_ALTO#ETH#15min (n=745). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD**: dentro de BUY_YES, IBS > 0.7863 sube el IC de +0.363 a +0.391 en UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD (n=871). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min**: dentro de BUY_YES, IBS > 0.8038 sube el IC de +0.361 a +0.379 en UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min (n=421). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min**: dentro de BUY_YES, IBS > 0.7574 sube el IC de +0.364 a +0.398 en UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min (n=450). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.

## Estado de aprendizaje por estrategia

| Estrategia | n | IC | PNL | Filtros | Patrones |
|---|---|---|---|---|---|
| ✅ BALLENAS_CONFIRMADAS_15M | 2418 | +0.084 | +266.63€ | 1 | 7 |
| ✅ BALLENAS_CONFIRMADAS_15M#15min | 2418 | +0.084 | +266.63€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M#DOGE | 31 | +0.045 | -0.33€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M#DOGE#15min | 31 | +0.045 | -0.33€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M#ETH | 2006 | +0.085 | +227.14€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M#ETH#15min | 2006 | +0.085 | +227.14€ | 1 | 9 |
| ✅ BALLENAS_CONFIRMADAS_15M#SOL | 285 | +0.068 | +10.79€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M#SOL#15min | 285 | +0.068 | +10.79€ | 5 | 8 |
| ✅ BALLENAS_CONFIRMADAS_15M#XRP | 96 | +0.122 | +29.03€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M#XRP#15min | 96 | +0.122 | +29.03€ | 0 | 9 |
| ✅ BALLENAS_CONFIRMADAS_15M_BUYNO_DEPTH_FASE0 | 1542 | -0.029 | +46.77€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M_BUYNO_DEPTH_FASE0#15min | 1542 | -0.029 | +46.77€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M_BUYNO_DEPTH_FASE0#DOGE | 7 | +0.019 | +3.25€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M_BUYNO_DEPTH_FASE0#DOGE#15min | 7 | +0.019 | +3.25€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M_BUYNO_DEPTH_FASE0#ETH | 1218 | -0.040 | +34.13€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M_BUYNO_DEPTH_FASE0#ETH#15min | 1218 | -0.040 | +34.13€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M_BUYNO_DEPTH_FASE0#SOL | 224 | +0.035 | +20.04€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M_BUYNO_DEPTH_FASE0#SOL#15min | 224 | +0.035 | +20.04€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M_BUYNO_DEPTH_FASE0#XRP | 93 | -0.037 | -10.65€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M_BUYNO_DEPTH_FASE0#XRP#15min | 93 | -0.037 | -10.65€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS | 52753 | -0.084 | -6715.55€ | 1 | 0 |
| ✅ BALLENAS_TARDIAS#15min | 3561 | +0.086 | -313.76€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS#5min | 49192 | -0.096 | -6401.79€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS#BNB | 5088 | -0.116 | -816.49€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS#BNB#5min | 5088 | -0.116 | -816.49€ | 1 | 0 |
| ✅ BALLENAS_TARDIAS#BTC | 3561 | +0.086 | -313.76€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS#BTC#15min | 3561 | +0.086 | -313.76€ | 0 | 1 |
| ✅ BALLENAS_TARDIAS#DOGE | 5129 | -0.108 | -957.76€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS#DOGE#5min | 5129 | -0.108 | -957.76€ | 1 | 0 |
| ✅ BALLENAS_TARDIAS#ETH | 15403 | -0.039 | -1457.07€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS#ETH#5min | 15403 | -0.039 | -1457.07€ | 1 | 0 |
| ✅ BALLENAS_TARDIAS#SOL | 14135 | -0.121 | -1627.38€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS#SOL#5min | 14135 | -0.121 | -1627.38€ | 1 | 0 |
| ✅ BALLENAS_TARDIAS#XRP | 9437 | -0.138 | -1543.09€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS#XRP#5min | 9437 | -0.138 | -1543.09€ | 1 | 0 |
| ✅ CANDIDATA10_CONFIRMACION_CRUZADA | 61339 | -0.011 | +2362.10€ | 0 | 0 |
| ✅ CANDIDATA10_CONFIRMACION_CRUZADA#15min | 15785 | +0.004 | +1445.48€ | 0 | 0 |
| ✅ CANDIDATA10_CONFIRMACION_CRUZADA#5min | 45554 | -0.016 | +916.62€ | 0 | 0 |
| ✅ CANDIDATA10_CONFIRMACION_CRUZADA#BTC | 61339 | -0.011 | +2362.10€ | 0 | 0 |
| ✅ CANDIDATA10_CONFIRMACION_CRUZADA#BTC#15min | 15785 | +0.004 | +1445.48€ | 0 | 0 |
| ✅ CANDIDATA10_CONFIRMACION_CRUZADA#BTC#5min | 45554 | -0.016 | +916.62€ | 0 | 0 |
| ✅ CANDIDATA9_BOT_CONSENSO | 1486 | -0.102 | -190.28€ | 3 | 0 |
| ✅ CANDIDATA9_BOT_CONSENSO#15min | 176 | -0.045 | -19.67€ | 0 | 0 |
| ✅ CANDIDATA9_BOT_CONSENSO#5min | 1310 | -0.110 | -170.61€ | 0 | 0 |
| ✅ CANDIDATA9_BOT_CONSENSO#BNB | 22 | -0.083 | +4.56€ | 0 | 0 |
| ✅ CANDIDATA9_BOT_CONSENSO#BNB#5min | 22 | -0.083 | +4.56€ | 0 | 0 |
| ✅ CANDIDATA9_BOT_CONSENSO#BTC | 788 | -0.089 | -95.94€ | 0 | 0 |
| ✅ CANDIDATA9_BOT_CONSENSO#BTC#15min | 152 | -0.039 | -14.45€ | 0 | 0 |
| ✅ CANDIDATA9_BOT_CONSENSO#BTC#5min | 636 | -0.100 | -81.50€ | 2 | 0 |
| ✅ CANDIDATA9_BOT_CONSENSO#ETH | 491 | -0.125 | -74.32€ | 0 | 0 |
| ✅ CANDIDATA9_BOT_CONSENSO#ETH#15min | 24 | -0.077 | -5.22€ | 0 | 0 |
| ✅ CANDIDATA9_BOT_CONSENSO#ETH#5min | 467 | -0.127 | -69.10€ | 3 | 0 |
| ✅ CANDIDATA9_BOT_CONSENSO#SOL | 119 | -0.045 | -14.09€ | 0 | 0 |
| ✅ CANDIDATA9_BOT_CONSENSO#SOL#5min | 119 | -0.045 | -14.09€ | 0 | 0 |
| ✅ CANDIDATA9_BOT_CONSENSO#XRP | 66 | -0.191 | -10.49€ | 0 | 0 |
| ✅ CANDIDATA9_BOT_CONSENSO#XRP#5min | 66 | -0.191 | -10.49€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO | 225801 | +0.112 | -9244.17€ | 0 | 6 |
| ✅ FAVORITO_CONFIRMADO#15min | 24408 | +0.176 | -834.41€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#240min | 1060 | +0.026 | -78.91€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#5min | 187553 | +0.105 | -7885.20€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#60min | 12780 | +0.094 | -445.64€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BNB | 31085 | +0.101 | -2248.94€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO#BNB#15min | 92 | -0.202 | +7.23€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO#BNB#240min | 15 | -0.243 | -11.78€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BNB#5min | 30955 | +0.102 | -2264.86€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BNB#60min | 23 | +0.140 | +20.47€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC | 42094 | +0.121 | -738.30€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC#15min | 5829 | +0.173 | -258.97€ | 0 | 9 |
| ✅ FAVORITO_CONFIRMADO#BTC#240min | 42 | -0.114 | -22.23€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC#5min | 31041 | +0.118 | -273.99€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC#60min | 5182 | +0.081 | -183.10€ | 1 | 2 |
| ✅ FAVORITO_CONFIRMADO#DOGE | 31159 | +0.099 | -2121.86€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#DOGE#15min | 122 | -0.105 | +20.55€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO#DOGE#240min | 15 | -0.243 | -11.19€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#DOGE#5min | 30995 | +0.100 | -2146.56€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#DOGE#60min | 27 | -0.017 | +15.34€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH | 48421 | +0.123 | -1056.62€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH#15min | 12056 | +0.176 | -360.53€ | 1 | 6 |
| ✅ FAVORITO_CONFIRMADO#ETH#240min | 12 | -0.129 | -8.57€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH#5min | 31560 | +0.106 | -578.77€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH#60min | 4793 | +0.101 | -108.75€ | 0 | 5 |
| ✅ FAVORITO_CONFIRMADO#SOL | 41948 | +0.111 | -1706.34€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#SOL#15min | 6208 | +0.197 | -260.21€ | 0 | 6 |
| ✅ FAVORITO_CONFIRMADO#SOL#240min | 963 | +0.049 | -24.95€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#SOL#5min | 32025 | +0.096 | -1228.76€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#SOL#60min | 2752 | +0.109 | -192.42€ | 1 | 4 |
| ✅ FAVORITO_CONFIRMADO#XRP | 31094 | +0.106 | -1372.11€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#XRP#15min | 101 | -0.131 | +17.52€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#XRP#240min | 13 | -0.022 | -0.19€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#XRP#5min | 30977 | +0.107 | -1392.27€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION | 37011 | +0.187 | -2895.39€ | 2 | 5 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#15min | 37011 | +0.187 | -2895.39€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BNB | 8398 | +0.154 | -1095.08€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BNB#15min | 8398 | +0.154 | -1095.08€ | 0 | 2 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BTC | 5669 | +0.193 | -251.73€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BTC#15min | 5669 | +0.193 | -251.73€ | 3 | 3 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#DOGE | 8138 | +0.172 | -755.93€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#DOGE#15min | 8138 | +0.172 | -755.93€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#ETH | 6750 | +0.252 | -232.13€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#ETH#15min | 6750 | +0.252 | -232.13€ | 0 | 4 |
| 🚫 FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#SOL | 79 | -0.204 | +13.76€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#SOL#15min | 79 | -0.204 | +13.76€ | 3 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#XRP | 7977 | +0.182 | -574.29€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#XRP#15min | 7977 | +0.182 | -574.29€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO | 1409 | +0.425 | -54.07€ | 0 | 5 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#15min | 1409 | +0.425 | -54.07€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#BTC | 605 | +0.439 | -5.59€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#BTC#15min | 605 | +0.439 | -5.59€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#DOGE | 5 | +0.089 | +0.24€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#DOGE#15min | 5 | +0.089 | +0.24€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#ETH | 528 | +0.421 | -23.69€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#ETH#15min | 528 | +0.421 | -23.69€ | 0 | 5 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#SOL | 262 | +0.402 | -20.92€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#SOL#15min | 262 | +0.402 | -20.92€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#XRP | 5 | +0.018 | -2.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#XRP#15min | 5 | +0.018 | -2.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION | 130462 | +0.199 | -9520.17€ | 3 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#5min | 130462 | +0.199 | -9520.17€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB | 22629 | +0.175 | -2687.85€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB#5min | 22629 | +0.175 | -2687.85€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BTC | 21027 | +0.223 | -685.53€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BTC#5min | 21027 | +0.223 | -685.53€ | 0 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#DOGE | 22360 | +0.180 | -2350.80€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#DOGE#5min | 22360 | +0.180 | -2350.80€ | 0 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#ETH | 21208 | +0.218 | -817.16€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#ETH#5min | 21208 | +0.218 | -817.16€ | 1 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#SOL | 21516 | +0.206 | -1248.86€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#SOL#5min | 21516 | +0.206 | -1248.86€ | 2 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#XRP | 21722 | +0.196 | -1729.97€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#XRP#5min | 21722 | +0.196 | -1729.97€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA | 50739 | +0.117 | +469.67€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#5min | 50739 | +0.117 | +469.67€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#DOGE | 25258 | +0.118 | +316.68€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#DOGE#5min | 25258 | +0.118 | +316.68€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#XRP | 25481 | +0.116 | +152.99€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#XRP#5min | 25481 | +0.116 | +152.99€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_60MIN_ALTACONVICCION | 2717 | +0.294 | -7.95€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_60MIN_ALTACONVICCION#60min | 2717 | +0.294 | -7.95€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60MIN_ALTACONVICCION#BTC | 1243 | +0.283 | -25.31€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60MIN_ALTACONVICCION#BTC#60min | 1243 | +0.283 | -25.31€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_60MIN_ALTACONVICCION#ETH | 1332 | +0.297 | +10.63€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60MIN_ALTACONVICCION#ETH#60min | 1332 | +0.297 | +10.63€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_60MIN_ALTACONVICCION#SOL | 142 | +0.347 | +6.73€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60MIN_ALTACONVICCION#SOL#60min | 142 | +0.347 | +6.73€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_60MIN_EXTREMO | 1258 | +0.438 | -5.42€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_60MIN_EXTREMO#60min | 1258 | +0.438 | -5.42€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60MIN_EXTREMO#BTC | 600 | +0.435 | -7.20€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60MIN_EXTREMO#BTC#60min | 600 | +0.435 | -7.20€ | 0 | 5 |
| ✅ FAVORITO_CONFIRMADO_60MIN_EXTREMO#ETH | 606 | +0.441 | +0.37€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60MIN_EXTREMO#ETH#60min | 606 | +0.441 | +0.37€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_60MIN_EXTREMO#SOL | 52 | +0.407 | +1.41€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60MIN_EXTREMO#SOL#60min | 52 | +0.407 | +1.41€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0 | 2112 | +0.063 | -112.14€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#240min | 725 | +0.046 | -64.18€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#60min | 1387 | +0.072 | -47.96€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#BTC | 82 | +0.107 | +3.65€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#BTC#240min | 82 | +0.107 | +3.65€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#ETH | 1678 | +0.069 | -66.96€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#ETH#240min | 291 | +0.053 | -19.00€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#ETH#60min | 1387 | +0.072 | -47.96€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#SOL | 352 | +0.025 | -48.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#SOL#240min | 352 | +0.025 | -48.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0 | 104245 | +0.101 | -2159.76€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#15min | 8473 | +0.095 | +166.21€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#5min | 95772 | +0.101 | -2325.97€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#BTC | 56856 | +0.104 | -487.49€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#BTC#15min | 8473 | +0.095 | +166.21€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#BTC#5min | 48383 | +0.106 | -653.71€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#ETH | 22514 | +0.109 | -99.79€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#ETH#5min | 22514 | +0.109 | -99.79€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#SOL | 24875 | +0.084 | -1572.47€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#SOL#5min | 24875 | +0.084 | -1572.47€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION | 989 | +0.159 | -105.43€ | 2 | 3 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#15min | 989 | +0.159 | -105.43€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#SOL | 989 | +0.159 | -105.43€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#SOL#15min | 989 | +0.159 | -105.43€ | 2 | 3 |
| ✅ GBM_LATE_15M | 71053 | +0.102 | +39993.40€ | 0 | 18 |
| ✅ GBM_LATE_15M#15min | 71053 | +0.102 | +39993.40€ | 0 | 0 |
| ✅ GBM_LATE_15M#BNB | 11841 | +0.223 | +10080.73€ | 0 | 0 |
| ✅ GBM_LATE_15M#BNB#15min | 11841 | +0.223 | +10080.73€ | 0 | 21 |
| ✅ GBM_LATE_15M#BTC | 11133 | +0.176 | +8980.80€ | 0 | 0 |
| ✅ GBM_LATE_15M#BTC#15min | 11133 | +0.176 | +8980.80€ | 0 | 23 |
| ✅ GBM_LATE_15M#DOGE | 12704 | +0.207 | +10022.98€ | 0 | 0 |
| ✅ GBM_LATE_15M#DOGE#15min | 12704 | +0.207 | +10022.98€ | 0 | 19 |
| ✅ GBM_LATE_15M#ETH | 9449 | +0.064 | +3265.76€ | 0 | 0 |
| ✅ GBM_LATE_15M#ETH#15min | 9449 | +0.064 | +3265.76€ | 1 | 18 |
| ✅ GBM_LATE_15M#SOL | 9818 | -0.024 | +2563.40€ | 0 | 0 |
| ✅ GBM_LATE_15M#SOL#15min | 9818 | -0.024 | +2563.40€ | 3 | 15 |
| ✅ GBM_LATE_15M#XRP | 16108 | -0.020 | +5079.73€ | 0 | 0 |
| ✅ GBM_LATE_15M#XRP#15min | 16108 | -0.020 | +5079.73€ | 2 | 10 |
| ✅ GBM_LATE_15M_ESPACIO_ATR | 75638 | +0.088 | +44466.54€ | 0 | 16 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#15min | 75638 | +0.088 | +44466.54€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BNB | 14705 | -0.002 | +7707.78€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BNB#15min | 14705 | -0.002 | +7707.78€ | 3 | 8 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BTC | 16222 | +0.008 | +4545.46€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BTC#15min | 16222 | +0.008 | +4545.46€ | 0 | 13 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#DOGE | 10068 | +0.296 | +11548.08€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#DOGE#15min | 10068 | +0.296 | +11548.08€ | 0 | 22 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#ETH | 14513 | +0.021 | +4750.47€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#ETH#15min | 14513 | +0.021 | +4750.47€ | 0 | 15 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#SOL | 11486 | +0.053 | +5449.92€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#SOL#15min | 11486 | +0.053 | +5449.92€ | 3 | 12 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#XRP | 8644 | +0.312 | +10464.83€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#XRP#15min | 8644 | +0.312 | +10464.83€ | 0 | 21 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE | 55871 | +0.179 | +46495.39€ | 0 | 21 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#15min | 55871 | +0.179 | +46495.39€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BNB | 8494 | +0.238 | +7839.52€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BNB#15min | 8494 | +0.238 | +7839.52€ | 0 | 23 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BTC | 8946 | +0.140 | +6733.25€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BTC#15min | 8946 | +0.140 | +6733.25€ | 0 | 22 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#DOGE | 8972 | +0.224 | +7767.19€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#DOGE#15min | 8972 | +0.224 | +7767.19€ | 0 | 18 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#ETH | 9555 | +0.131 | +7555.60€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#ETH#15min | 9555 | +0.131 | +7555.60€ | 0 | 22 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#SOL | 10525 | +0.124 | +8224.71€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#SOL#15min | 10525 | +0.124 | +8224.71€ | 0 | 22 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#XRP | 9379 | +0.230 | +8375.12€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#XRP#15min | 9379 | +0.230 | +8375.12€ | 0 | 25 |
| ✅ GBM_LATE_15M_PYCONFIRMADO | 15205 | +0.125 | +7734.48€ | 0 | 15 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#15min | 15205 | +0.125 | +7734.48€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BNB | 680 | +0.161 | +443.81€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BNB#15min | 680 | +0.161 | +443.81€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BTC | 4103 | +0.126 | +2185.28€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BTC#15min | 4103 | +0.126 | +2185.28€ | 0 | 14 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#DOGE | 510 | +0.154 | +284.67€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#DOGE#15min | 510 | +0.154 | +284.67€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#ETH | 4430 | +0.124 | +2226.91€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#ETH#15min | 4430 | +0.124 | +2226.91€ | 0 | 16 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#SOL | 4114 | +0.100 | +1715.68€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#SOL#15min | 4114 | +0.100 | +1715.68€ | 0 | 14 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#XRP | 1368 | +0.169 | +878.12€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#XRP#15min | 1368 | +0.169 | +878.12€ | 0 | 31 |
| ✅ GBM_LATE_15M_TARDIO | 71484 | +0.190 | +59716.84€ | 0 | 20 |
| ✅ GBM_LATE_15M_TARDIO#15min | 71484 | +0.190 | +59716.84€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#BNB | 11316 | +0.248 | +10815.61€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#BNB#15min | 11316 | +0.248 | +10815.61€ | 0 | 20 |
| ✅ GBM_LATE_15M_TARDIO#BTC | 11473 | +0.143 | +8404.75€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#BTC#15min | 11473 | +0.143 | +8404.75€ | 0 | 24 |
| ✅ GBM_LATE_15M_TARDIO#DOGE | 12097 | +0.233 | +10865.71€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#DOGE#15min | 12097 | +0.233 | +10865.71€ | 0 | 19 |
| ✅ GBM_LATE_15M_TARDIO#ETH | 11873 | +0.146 | +9052.20€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#ETH#15min | 11873 | +0.146 | +9052.20€ | 0 | 24 |
| ✅ GBM_LATE_15M_TARDIO#SOL | 12605 | +0.130 | +9365.88€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#SOL#15min | 12605 | +0.130 | +9365.88€ | 0 | 21 |
| ✅ GBM_LATE_15M_TARDIO#XRP | 12120 | +0.240 | +11212.69€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#XRP#15min | 12120 | +0.240 | +11212.69€ | 0 | 21 |
| ✅ GBM_LATE_5M | 17983 | +0.221 | +15275.63€ | 0 | 26 |
| ✅ GBM_LATE_5M#5min | 17983 | +0.221 | +15275.63€ | 0 | 0 |
| ✅ GBM_LATE_5M#BNB | 1960 | +0.255 | +1922.19€ | 0 | 0 |
| ✅ GBM_LATE_5M#BNB#5min | 1960 | +0.255 | +1922.19€ | 0 | 0 |
| ✅ GBM_LATE_5M#BTC | 3462 | +0.212 | +2969.70€ | 0 | 0 |
| ✅ GBM_LATE_5M#BTC#5min | 3462 | +0.212 | +2969.70€ | 0 | 25 |
| ✅ GBM_LATE_5M#DOGE | 1929 | +0.218 | +1600.46€ | 0 | 0 |
| ✅ GBM_LATE_5M#DOGE#5min | 1929 | +0.218 | +1600.46€ | 0 | 20 |
| ✅ GBM_LATE_5M#ETH | 5062 | +0.211 | +3977.77€ | 0 | 0 |
| ✅ GBM_LATE_5M#ETH#5min | 5062 | +0.211 | +3977.77€ | 0 | 27 |
| ✅ GBM_LATE_5M#SOL | 3291 | +0.233 | +2956.15€ | 0 | 0 |
| ✅ GBM_LATE_5M#SOL#5min | 3291 | +0.233 | +2956.15€ | 0 | 28 |
| ✅ GBM_LATE_5M#XRP | 2279 | +0.215 | +1849.37€ | 0 | 0 |
| ✅ GBM_LATE_5M#XRP#5min | 2279 | +0.215 | +1849.37€ | 0 | 0 |
| ✅ GBM_LATE_60M | 7645 | +0.098 | +3046.90€ | 0 | 15 |
| ✅ GBM_LATE_60M#60min | 7645 | +0.098 | +3046.90€ | 0 | 0 |
| ✅ GBM_LATE_60M#BNB | 364 | +0.287 | +413.80€ | 0 | 0 |
| ✅ GBM_LATE_60M#BNB#60min | 364 | +0.287 | +413.80€ | 0 | 0 |
| ✅ GBM_LATE_60M#BTC | 2210 | +0.061 | +655.77€ | 0 | 0 |
| ✅ GBM_LATE_60M#BTC#60min | 2210 | +0.061 | +655.77€ | 1 | 5 |
| ✅ GBM_LATE_60M#DOGE | 357 | +0.313 | +437.34€ | 0 | 0 |
| ✅ GBM_LATE_60M#DOGE#60min | 357 | +0.313 | +437.34€ | 0 | 0 |
| ✅ GBM_LATE_60M#ETH | 2075 | +0.061 | +662.39€ | 0 | 0 |
| ✅ GBM_LATE_60M#ETH#60min | 2075 | +0.061 | +662.39€ | 0 | 7 |
| ✅ GBM_LATE_60M#SOL | 2278 | +0.068 | +448.78€ | 0 | 0 |
| ✅ GBM_LATE_60M#SOL#60min | 2278 | +0.068 | +448.78€ | 0 | 10 |
| ✅ GBM_LATE_60M#XRP | 361 | +0.313 | +428.83€ | 0 | 0 |
| ✅ GBM_LATE_60M#XRP#60min | 361 | +0.313 | +428.83€ | 0 | 23 |
| 🚫 GBM_LATE_60M_FADE | 841 | -0.245 | -34.38€ | 6 | 0 |
| 🚫 GBM_LATE_60M_FADE#60min | 841 | -0.245 | -34.38€ | 0 | 0 |
| ✅ GBM_LATE_60M_FADE#BNB | 12 | +0.000 | +4.05€ | 0 | 0 |
| ✅ GBM_LATE_60M_FADE#BNB#60min | 12 | +0.000 | +4.05€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#BTC | 298 | -0.253 | -17.21€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#BTC#60min | 298 | -0.253 | -17.21€ | 4 | 0 |
| ✅ GBM_LATE_60M_FADE#DOGE | 10 | -0.083 | +0.19€ | 0 | 0 |
| ✅ GBM_LATE_60M_FADE#DOGE#60min | 10 | -0.083 | +0.19€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#ETH | 283 | -0.244 | -8.10€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#ETH#60min | 283 | -0.244 | -8.10€ | 7 | 0 |
| 🚫 GBM_LATE_60M_FADE#SOL | 234 | -0.246 | -12.33€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#SOL#60min | 234 | -0.246 | -12.33€ | 6 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO | 2833 | +0.096 | +800.42€ | 0 | 9 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#60min | 2833 | +0.096 | +800.42€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#BTC | 979 | +0.069 | +268.66€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#BTC#60min | 979 | +0.069 | +268.66€ | 1 | 4 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#DOGE | 64 | +0.197 | +38.87€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#DOGE#60min | 64 | +0.197 | +38.87€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#ETH | 834 | +0.054 | +160.87€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#ETH#60min | 834 | +0.054 | +160.87€ | 1 | 14 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#SOL | 731 | +0.160 | +255.88€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#SOL#60min | 731 | +0.160 | +255.88€ | 1 | 12 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#XRP | 225 | +0.126 | +76.14€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#XRP#60min | 225 | +0.126 | +76.14€ | 0 | 0 |
| ✅ LATE_WINDOW_5MIN | 470 | +0.307 | +565.86€ | 1 | 12 |
| ✅ LATE_WINDOW_5MIN#5min | 470 | +0.307 | +565.86€ | 0 | 0 |
| ✅ LATE_WINDOW_5MIN#BTC | 470 | +0.307 | +565.86€ | 0 | 0 |
| ✅ LATE_WINDOW_5MIN#BTC#5min | 470 | +0.307 | +565.86€ | 1 | 12 |
| ✅ LEADLAG_BTC_XRP_15M | 5418 | +0.096 | +1169.69€ | 0 | 0 |
| ✅ LEADLAG_BTC_XRP_15M#15min | 5418 | +0.096 | +1169.69€ | 0 | 0 |
| ✅ LEADLAG_BTC_XRP_15M#XRP | 5418 | +0.096 | +1169.69€ | 0 | 0 |
| ✅ LEADLAG_BTC_XRP_15M#XRP#15min | 5418 | +0.096 | +1169.69€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M | 2338 | +0.018 | +108.66€ | 3 | 0 |
| ✅ LIQUIDACIONES_15M#15min | 2338 | +0.018 | +108.66€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#BNB | 303 | +0.084 | +50.65€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#BNB#15min | 303 | +0.084 | +50.65€ | 0 | 2 |
| ✅ LIQUIDACIONES_15M#BTC | 416 | -0.014 | +9.04€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#BTC#15min | 416 | -0.014 | +9.04€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#DOGE | 246 | +0.032 | +18.51€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#DOGE#15min | 246 | +0.032 | +18.51€ | 1 | 0 |
| ✅ LIQUIDACIONES_15M#ETH | 489 | +0.025 | +24.68€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#ETH#15min | 489 | +0.025 | +24.68€ | 2 | 0 |
| ✅ LIQUIDACIONES_15M#SOL | 369 | -0.020 | +1.40€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#SOL#15min | 369 | -0.020 | +1.40€ | 2 | 0 |
| ✅ LIQUIDACIONES_15M#XRP | 515 | +0.018 | +4.38€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#XRP#15min | 515 | +0.018 | +4.38€ | 3 | 0 |
| ✅ LIQUIDACIONES_5M | 4903 | +0.022 | +237.95€ | 4 | 0 |
| ✅ LIQUIDACIONES_5M#5min | 4903 | +0.022 | +237.95€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BNB | 241 | +0.002 | -6.16€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BNB#5min | 241 | +0.002 | -6.16€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BTC | 957 | +0.032 | +77.06€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BTC#5min | 957 | +0.032 | +77.06€ | 2 | 1 |
| ✅ LIQUIDACIONES_5M#DOGE | 402 | +0.057 | +85.57€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#DOGE#5min | 402 | +0.057 | +85.57€ | 0 | 6 |
| ✅ LIQUIDACIONES_5M#ETH | 1841 | +0.025 | +44.75€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#ETH#5min | 1841 | +0.025 | +44.75€ | 6 | 0 |
| ✅ LIQUIDACIONES_5M#SOL | 835 | +0.011 | +3.54€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#SOL#5min | 835 | +0.011 | +3.54€ | 3 | 0 |
| ✅ LIQUIDACIONES_5M#XRP | 627 | -0.001 | +33.19€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#XRP#5min | 627 | -0.001 | +33.19€ | 2 | 1 |
| ✅ LIQUIDACIONES_60M | 3085 | -0.035 | -9.17€ | 4 | 0 |
| ✅ LIQUIDACIONES_60M#60min | 3085 | -0.035 | -9.17€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#BTC | 922 | -0.036 | -17.18€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#BTC#60min | 922 | -0.036 | -17.18€ | 4 | 0 |
| ✅ LIQUIDACIONES_60M#ETH | 1118 | -0.021 | +14.26€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#ETH#60min | 1118 | -0.021 | +14.26€ | 1 | 0 |
| ✅ LIQUIDACIONES_60M#SOL | 1007 | -0.052 | -7.66€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#SOL#60min | 1007 | -0.052 | -7.66€ | 3 | 0 |
| ✅ LIQUIDACIONES_60M#XRP | 31 | +0.045 | +0.87€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#XRP#60min | 31 | +0.045 | +0.87€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0 | 23830 | -0.032 | -231.59€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#15min | 11629 | -0.029 | -16.69€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#5min | 12201 | -0.035 | -214.90€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BNB | 816 | -0.053 | -42.90€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BNB#15min | 420 | -0.038 | -5.80€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BNB#5min | 396 | -0.068 | -37.10€ | 3 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BTC | 6538 | -0.025 | -15.29€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BTC#15min | 3124 | -0.019 | +33.29€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BTC#5min | 3414 | -0.030 | -48.58€ | 1 | 1 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#DOGE | 2133 | -0.033 | -12.81€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#DOGE#15min | 1110 | -0.031 | -4.66€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#DOGE#5min | 1023 | -0.035 | -8.15€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#ETH | 5501 | -0.030 | -42.95€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#ETH#15min | 2674 | -0.024 | +10.42€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#ETH#5min | 2827 | -0.035 | -53.37€ | 0 | 1 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#SOL | 4506 | -0.028 | +21.45€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#SOL#15min | 2219 | -0.028 | +12.13€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#SOL#5min | 2287 | -0.028 | +9.32€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#XRP | 4336 | -0.045 | -139.09€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#XRP#15min | 2082 | -0.046 | -62.07€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#XRP#5min | 2254 | -0.045 | -77.02€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M | 14662 | -0.012 | -218.19€ | 2 | 0 |
| ✅ MOMENTUM_IBS_15M#15min | 14662 | -0.012 | -218.19€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M#BNB | 578 | -0.010 | -0.50€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M#BNB#15min | 578 | -0.010 | -0.50€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M#BTC | 3379 | -0.021 | -71.38€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M#BTC#15min | 3379 | -0.021 | -71.38€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M#DOGE | 2562 | +0.007 | -17.72€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M#DOGE#15min | 2562 | +0.007 | -17.72€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M#ETH | 3075 | -0.015 | -29.21€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M#ETH#15min | 3075 | -0.015 | -29.21€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M#SOL | 3388 | -0.018 | -66.54€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M#SOL#15min | 3388 | -0.018 | -66.54€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M#XRP | 1680 | -0.005 | -32.85€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M#XRP#15min | 1680 | -0.005 | -32.85€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA | 79425 | -0.001 | +4142.59€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#15min | 79425 | -0.001 | +4142.59€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#BNB | 14119 | +0.027 | +1963.05€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#BNB#15min | 14119 | +0.027 | +1963.05€ | 2 | 4 |
| ✅ MOMENTUM_IBS_15M_BALLENA#BTC | 11691 | -0.038 | -157.97€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#BTC#15min | 11691 | -0.038 | -157.97€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#DOGE | 14267 | +0.026 | +1578.46€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#DOGE#15min | 14267 | +0.026 | +1578.46€ | 1 | 3 |
| ✅ MOMENTUM_IBS_15M_BALLENA#ETH | 11600 | -0.054 | -321.01€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#ETH#15min | 11600 | -0.054 | -321.01€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#SOL | 13237 | -0.004 | +377.63€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#SOL#15min | 13237 | -0.004 | +377.63€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#XRP | 14511 | +0.020 | +702.42€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#XRP#15min | 14511 | +0.020 | +702.42€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE | 7773 | -0.052 | -112.23€ | 4 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#15min | 7773 | -0.052 | -112.23€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BNB | 1271 | -0.002 | -14.77€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BNB#15min | 1271 | -0.002 | -14.77€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BTC | 2301 | -0.058 | -23.18€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BTC#15min | 2301 | -0.058 | -23.18€ | 2 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#DOGE | 108 | -0.036 | -2.22€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#DOGE#15min | 108 | -0.036 | -2.22€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#ETH | 835 | -0.115 | -33.00€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#ETH#15min | 835 | -0.115 | -33.00€ | 5 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#SOL | 2381 | -0.063 | -8.69€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#SOL#15min | 2381 | -0.063 | -8.69€ | 4 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#XRP | 877 | -0.021 | -30.36€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#XRP#15min | 877 | -0.021 | -30.36€ | 1 | 0 |
| ✅ MOMENTUM_IBS_5M | 4207 | -0.001 | -20.91€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#5min | 4207 | -0.001 | -20.91€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#BNB | 133 | -0.033 | -0.70€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#BNB#5min | 133 | -0.033 | -0.70€ | 2 | 1 |
| ✅ MOMENTUM_IBS_5M#BTC | 1015 | -0.011 | -22.92€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#BTC#5min | 1015 | -0.011 | -22.92€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#DOGE | 139 | -0.004 | -2.34€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#DOGE#5min | 139 | -0.004 | -2.34€ | 2 | 0 |
| ✅ MOMENTUM_IBS_5M#ETH | 1328 | +0.007 | +7.39€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#ETH#5min | 1328 | +0.007 | +7.39€ | 1 | 0 |
| ✅ MOMENTUM_IBS_5M#SOL | 1392 | +0.006 | -0.70€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#SOL#5min | 1392 | +0.006 | -0.70€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#XRP | 200 | -0.020 | -1.65€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#XRP#5min | 200 | -0.020 | -1.65€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA | 194103 | -0.078 | +2044.46€ | 5 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#5min | 194103 | -0.078 | +2044.46€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#BNB | 33490 | -0.076 | +1909.17€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#BNB#5min | 33490 | -0.076 | +1909.17€ | 5 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#BTC | 30291 | -0.101 | -1429.88€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#BTC#5min | 30291 | -0.101 | -1429.88€ | 6 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#DOGE | 33894 | -0.067 | +1650.49€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#DOGE#5min | 33894 | -0.067 | +1650.49€ | 6 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#ETH | 29851 | -0.101 | -1084.79€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#ETH#5min | 29851 | -0.101 | -1084.79€ | 4 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#SOL | 33802 | -0.060 | +156.49€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#SOL#5min | 33802 | -0.060 | +156.49€ | 4 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#XRP | 32775 | -0.068 | +842.98€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#XRP#5min | 32775 | -0.068 | +842.98€ | 5 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE | 9612 | -0.035 | -179.59€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#5min | 9612 | -0.035 | -179.59€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BNB | 1014 | -0.017 | -18.55€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BNB#5min | 1014 | -0.017 | -18.55€ | 1 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BTC | 2330 | -0.046 | -29.01€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BTC#5min | 2330 | -0.046 | -29.01€ | 2 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#DOGE | 1018 | -0.022 | -30.85€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#DOGE#5min | 1018 | -0.022 | -30.85€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#ETH | 2704 | -0.024 | -31.68€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#ETH#5min | 2704 | -0.024 | -31.68€ | 2 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#SOL | 1336 | -0.064 | -31.74€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#SOL#5min | 1336 | -0.064 | -31.74€ | 6 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#XRP | 1210 | -0.035 | -37.75€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#XRP#5min | 1210 | -0.035 | -37.75€ | 1 | 0 |
| ✅ ORDER_FLOW_5M | 2527 | +0.117 | +995.01€ | 0 | 4 |
| ✅ ORDER_FLOW_5M#5min | 2391 | +0.121 | +982.42€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#BNB | 550 | +0.138 | +278.39€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#BNB#5min | 550 | +0.138 | +278.39€ | 0 | 3 |
| ✅ ORDER_FLOW_5M#DOGE | 501 | +0.116 | +176.03€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#DOGE#5min | 501 | +0.116 | +176.03€ | 0 | 2 |
| ✅ ORDER_FLOW_5M#ETH | 431 | +0.128 | +200.53€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#ETH#5min | 431 | +0.128 | +200.53€ | 0 | 4 |
| ✅ ORDER_FLOW_5M#SOL | 407 | +0.133 | +198.68€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#SOL#5min | 407 | +0.133 | +198.68€ | 0 | 4 |
| ✅ ORDER_FLOW_5M#XRP | 502 | +0.087 | +128.79€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#XRP#5min | 502 | +0.087 | +128.79€ | 0 | 1 |
| ✅ ORDER_FLOW_5M_REACTIVO | 2713 | -0.021 | -49.58€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#5min | 2713 | -0.021 | -49.58€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#BNB | 462 | +0.000 | +13.87€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#BNB#5min | 462 | +0.000 | +13.87€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#DOGE | 483 | -0.051 | -35.43€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#DOGE#5min | 483 | -0.051 | -35.43€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#ETH | 655 | -0.039 | -39.68€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#ETH#5min | 655 | -0.039 | -39.68€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#SOL | 566 | -0.012 | -11.87€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#SOL#5min | 566 | -0.012 | -11.87€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#XRP | 547 | -0.001 | +23.53€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#XRP#5min | 547 | -0.001 | +23.53€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM | 1482 | -0.043 | +135.98€ | 2 | 1 |
| ✅ PRICE_TARGET_GBM#BTC | 681 | -0.068 | +26.61€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#BTC#atexpiry | 524 | -0.067 | +52.17€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#BTC#reach | 157 | -0.072 | -25.57€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#ETH | 527 | -0.001 | +76.23€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#ETH#atexpiry | 372 | +0.011 | +89.01€ | 1 | 2 |
| ✅ PRICE_TARGET_GBM#ETH#reach | 155 | -0.029 | -12.78€ | 1 | 0 |
| ✅ PRICE_TARGET_GBM#SOL | 274 | -0.058 | +33.15€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#SOL#atexpiry | 233 | -0.057 | +29.68€ | 1 | 0 |
| ✅ PRICE_TARGET_GBM#SOL#reach | 41 | -0.058 | +3.47€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#atexpiry | 1129 | -0.039 | +170.86€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#reach | 353 | -0.052 | -34.88€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE | 1868 | -0.188 | -47.61€ | 2 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#BTC | 742 | -0.176 | -11.77€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#BTC#atexpiry | 647 | -0.173 | -7.48€ | 3 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#BTC#reach | 95 | -0.191 | -4.29€ | 4 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#ETH | 634 | -0.197 | -33.86€ | 0 | 0 |
| 🚫 PRICE_TARGET_GBM_FADE#ETH#atexpiry | 547 | -0.203 | -36.78€ | 3 | 1 |
| ✅ PRICE_TARGET_GBM_FADE#ETH#reach | 87 | -0.152 | +2.92€ | 3 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#SOL | 492 | -0.194 | -1.98€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#SOL#atexpiry | 452 | -0.189 | -3.25€ | 4 | 0 |
| 🚫 PRICE_TARGET_GBM_FADE#SOL#reach | 40 | -0.238 | +1.27€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#atexpiry | 1646 | -0.188 | -47.51€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#reach | 222 | -0.188 | -0.10€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER | 636 | +0.373 | +558.67€ | 0 | 12 |
| ✅ RESOLUTION_SNIPER#BTC | 148 | +0.187 | +121.37€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER#BTC#sniper | 148 | +0.187 | +121.37€ | 0 | 6 |
| ✅ RESOLUTION_SNIPER#ETH | 145 | +0.371 | +107.67€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER#ETH#sniper | 145 | +0.371 | +107.67€ | 0 | 10 |
| ✅ RESOLUTION_SNIPER#SOL | 343 | +0.451 | +329.64€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER#SOL#sniper | 343 | +0.451 | +329.64€ | 0 | 11 |
| ✅ RESOLUTION_SNIPER#sniper | 636 | +0.373 | +558.67€ | 0 | 0 |
| 🚫 SMART_FLOW_1H | 29 | -0.274 | -13.82€ | 0 | 0 |
| ✅ SMART_FLOW_1H#BTC | 12 | -0.086 | -3.30€ | 0 | 0 |
| ✅ STREAK_FADE_15M | 1112 | +0.043 | +103.17€ | 2 | 2 |
| ✅ STREAK_FADE_15M#15min | 1112 | +0.043 | +103.17€ | 0 | 0 |
| ✅ STREAK_FADE_15M#DOGE | 364 | +0.019 | +5.38€ | 0 | 0 |
| ✅ STREAK_FADE_15M#DOGE#15min | 364 | +0.019 | +5.38€ | 0 | 0 |
| ✅ STREAK_FADE_15M#ETH | 84 | +0.035 | +4.01€ | 0 | 0 |
| ✅ STREAK_FADE_15M#ETH#15min | 84 | +0.035 | +4.01€ | 1 | 4 |
| ✅ STREAK_FADE_15M#SOL | 87 | +0.039 | +10.03€ | 0 | 0 |
| ✅ STREAK_FADE_15M#SOL#15min | 87 | +0.039 | +10.03€ | 1 | 2 |
| ✅ STREAK_FADE_15M#XRP | 577 | +0.060 | +83.75€ | 0 | 0 |
| ✅ STREAK_FADE_15M#XRP#15min | 577 | +0.060 | +83.75€ | 0 | 2 |
| ✅ STREAK_FADE_5M | 3748 | -0.022 | -140.24€ | 0 | 0 |
| ✅ STREAK_FADE_5M#5min | 3748 | -0.022 | -140.24€ | 0 | 0 |
| ✅ STREAK_FADE_5M#DOGE | 1132 | -0.022 | -39.60€ | 0 | 0 |
| ✅ STREAK_FADE_5M#DOGE#5min | 1132 | -0.022 | -39.60€ | 0 | 0 |
| ✅ STREAK_FADE_5M#ETH | 657 | -0.025 | -25.29€ | 0 | 0 |
| ✅ STREAK_FADE_5M#ETH#5min | 657 | -0.025 | -25.29€ | 1 | 0 |
| ✅ STREAK_FADE_5M#SOL | 199 | -0.052 | -17.73€ | 0 | 0 |
| ✅ STREAK_FADE_5M#SOL#5min | 199 | -0.052 | -17.73€ | 5 | 0 |
| ✅ STREAK_FADE_5M#XRP | 1760 | -0.017 | -57.62€ | 0 | 0 |
| ✅ STREAK_FADE_5M#XRP#5min | 1760 | -0.017 | -57.62€ | 2 | 0 |
| ✅ STREAK_FADE_60M | 186 | +0.011 | -1.63€ | 1 | 2 |
| ✅ STREAK_FADE_60M#60min | 186 | +0.011 | -1.63€ | 0 | 0 |
| ✅ STREAK_FADE_60M#BNB | 13 | +0.108 | +6.89€ | 0 | 0 |
| ✅ STREAK_FADE_60M#BNB#60min | 13 | +0.108 | +6.89€ | 0 | 0 |
| ✅ STREAK_FADE_60M#DOGE | 11 | -0.021 | -2.73€ | 0 | 0 |
| ✅ STREAK_FADE_60M#DOGE#60min | 11 | -0.021 | -2.73€ | 0 | 0 |
| ✅ STREAK_FADE_60M#ETH | 56 | +0.000 | +0.94€ | 0 | 0 |
| ✅ STREAK_FADE_60M#ETH#60min | 56 | +0.000 | +0.94€ | 4 | 0 |
| ✅ STREAK_FADE_60M#SOL | 97 | -0.005 | -6.36€ | 0 | 0 |
| ✅ STREAK_FADE_60M#SOL#60min | 97 | -0.005 | -6.36€ | 1 | 1 |
| ✅ STREAK_FADE_60M#XRP | 9 | +0.021 | -0.37€ | 0 | 0 |
| ✅ STREAK_FADE_60M#XRP#60min | 9 | +0.021 | -0.37€ | 0 | 0 |
| ✅ STREAK_MOM_5M | 11927 | +0.013 | +67.50€ | 0 | 0 |
| ✅ STREAK_MOM_5M#5min | 11927 | +0.013 | +67.50€ | 0 | 0 |
| ✅ STREAK_MOM_5M#DOGE | 3054 | +0.017 | +23.01€ | 0 | 0 |
| ✅ STREAK_MOM_5M#DOGE#5min | 3054 | +0.017 | +23.01€ | 0 | 0 |
| ✅ STREAK_MOM_5M#ETH | 3216 | +0.010 | +18.97€ | 0 | 0 |
| ✅ STREAK_MOM_5M#ETH#5min | 3216 | +0.010 | +18.97€ | 1 | 0 |
| ✅ STREAK_MOM_5M#SOL | 3029 | +0.010 | +5.58€ | 0 | 0 |
| ✅ STREAK_MOM_5M#SOL#5min | 3029 | +0.010 | +5.58€ | 1 | 0 |
| ✅ STREAK_MOM_5M#XRP | 2628 | +0.014 | +19.94€ | 0 | 0 |
| ✅ STREAK_MOM_5M#XRP#5min | 2628 | +0.014 | +19.94€ | 2 | 0 |
| ✅ STRUCT_NO_15M | 14955 | +0.018 | +3.07€ | 4 | 0 |
| ✅ STRUCT_NO_15M#15min | 14955 | +0.018 | +3.07€ | 0 | 0 |
| ✅ STRUCT_NO_15M#BTC | 5986 | +0.020 | +2.52€ | 0 | 0 |
| ✅ STRUCT_NO_15M#BTC#15min | 5986 | +0.020 | +2.52€ | 1 | 0 |
| ✅ STRUCT_NO_15M#ETH | 5395 | +0.019 | +4.97€ | 0 | 0 |
| ✅ STRUCT_NO_15M#ETH#15min | 5395 | +0.019 | +4.97€ | 4 | 0 |
| ✅ STRUCT_NO_15M#SOL | 3574 | +0.014 | -4.42€ | 0 | 0 |
| ✅ STRUCT_NO_15M#SOL#15min | 3574 | +0.014 | -4.42€ | 1 | 0 |
| ✅ UPDOWN_GBM | 134666 | +0.060 | +12893.50€ | 0 | 0 |
| ✅ UPDOWN_GBM#15min | 33431 | +0.077 | +6481.12€ | 0 | 10 |
| ✅ UPDOWN_GBM#240min | 3818 | -0.001 | +45.62€ | 0 | 0 |
| ✅ UPDOWN_GBM#5min | 88774 | +0.062 | +6230.70€ | 0 | 0 |
| ✅ UPDOWN_GBM#60min | 8179 | -0.002 | +141.39€ | 1 | 0 |
| ✅ UPDOWN_GBM#BNB | 11834 | +0.103 | +2211.87€ | 0 | 0 |
| ✅ UPDOWN_GBM#BNB#15min | 2285 | +0.162 | +1056.25€ | 0 | 0 |
| ✅ UPDOWN_GBM#BNB#240min | 90 | -0.011 | -2.00€ | 0 | 0 |
| ✅ UPDOWN_GBM#BNB#5min | 9459 | +0.090 | +1157.61€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC | 30845 | +0.056 | +2711.95€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#15min | 4605 | +0.078 | +1023.31€ | 0 | 11 |
| ✅ UPDOWN_GBM#BTC#240min | 1136 | +0.000 | +24.30€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#5min | 21248 | +0.065 | +1569.43€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#60min | 3689 | -0.003 | +90.53€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#daily | 167 | -0.062 | +4.38€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE | 14858 | +0.073 | +1613.64€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE#15min | 2096 | +0.155 | +896.58€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE#240min | 86 | +0.023 | -0.87€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE#5min | 12676 | +0.060 | +717.93€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH | 31809 | +0.049 | +2274.16€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#15min | 7855 | +0.068 | +1213.33€ | 0 | 8 |
| ✅ UPDOWN_GBM#ETH#240min | 1098 | +0.005 | +16.58€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#5min | 19692 | +0.052 | +1000.35€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#60min | 3009 | -0.003 | +42.36€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#daily | 155 | -0.099 | +1.54€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL | 27522 | +0.042 | +1643.23€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#15min | 8982 | +0.034 | +519.58€ | 0 | 1 |
| ✅ UPDOWN_GBM#SOL#240min | 1011 | -0.011 | +9.22€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#5min | 15957 | +0.055 | +1116.69€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#60min | 1432 | +0.003 | +7.16€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#daily | 140 | -0.141 | -9.41€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP | 17796 | +0.073 | +2440.49€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP#15min | 7608 | +0.088 | +1772.07€ | 0 | 10 |
| ✅ UPDOWN_GBM#XRP#240min | 397 | +0.006 | -1.62€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP#5min | 9742 | +0.065 | +668.69€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP#60min | 49 | +0.010 | +1.35€ | 0 | 0 |
| ✅ UPDOWN_GBM#daily | 462 | -0.099 | -3.49€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD | 1161 | +0.363 | +450.00€ | 0 | 11 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#15min | 1161 | +0.363 | +450.00€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC | 561 | +0.361 | +205.07€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min | 561 | +0.361 | +205.07€ | 0 | 12 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH | 600 | +0.364 | +244.93€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min | 600 | +0.364 | +244.93€ | 0 | 12 |
| ✅ UPDOWN_GBM_15M_TARDIO | 31699 | -0.017 | +7961.17€ | 4 | 6 |
| ✅ UPDOWN_GBM_15M_TARDIO#15min | 31699 | -0.017 | +7961.17€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BNB | 2584 | -0.046 | +677.22€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BNB#15min | 2584 | -0.046 | +677.22€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BTC | 5919 | -0.115 | +374.74€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BTC#15min | 5919 | -0.115 | +374.74€ | 2 | 10 |
| ✅ UPDOWN_GBM_15M_TARDIO#DOGE | 1302 | +0.217 | +1066.53€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#DOGE#15min | 1302 | +0.217 | +1066.53€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#ETH | 4344 | +0.215 | +2709.10€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#ETH#15min | 4344 | +0.215 | +2709.10€ | 1 | 21 |
| ✅ UPDOWN_GBM_15M_TARDIO#SOL | 8883 | -0.057 | +1361.77€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#SOL#15min | 8883 | -0.057 | +1361.77€ | 5 | 6 |
| ✅ UPDOWN_GBM_15M_TARDIO#XRP | 8667 | -0.052 | +1771.81€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#XRP#15min | 8667 | -0.052 | +1771.81€ | 4 | 6 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7 | 409 | +0.065 | +49.77€ | 0 | 10 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7#15min | 409 | +0.065 | +49.77€ | 0 | 0 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7#ETH | 409 | +0.065 | +49.77€ | 0 | 0 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7#ETH#15min | 409 | +0.065 | +49.77€ | 0 | 10 |
| ✅ UPDOWN_GBM_IBS_ALTO | 2105 | +0.285 | +1796.38€ | 0 | 10 |
| ✅ UPDOWN_GBM_IBS_ALTO#15min | 2105 | +0.285 | +1796.38€ | 0 | 0 |
| ✅ UPDOWN_GBM_IBS_ALTO#BTC | 1112 | +0.278 | +886.86€ | 0 | 0 |
| ✅ UPDOWN_GBM_IBS_ALTO#BTC#15min | 1112 | +0.278 | +886.86€ | 0 | 11 |
| ✅ UPDOWN_GBM_IBS_ALTO#ETH | 993 | +0.292 | +909.53€ | 0 | 0 |
| ✅ UPDOWN_GBM_IBS_ALTO#ETH#15min | 993 | +0.292 | +909.53€ | 0 | 9 |
| ✅ UPDOWN_OU_5M | 936 | -0.121 | -96.77€ | 4 | 0 |
| ✅ UPDOWN_OU_5M#5min | 936 | -0.121 | -96.77€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#BNB | 313 | -0.081 | -36.53€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#BNB#5min | 313 | -0.081 | -36.53€ | 4 | 0 |
| ✅ UPDOWN_OU_5M#BTC | 302 | -0.092 | -25.99€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#BTC#5min | 302 | -0.092 | -25.99€ | 2 | 0 |
| ✅ UPDOWN_OU_5M#DOGE | 35 | -0.176 | -5.86€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#DOGE#5min | 35 | -0.176 | -5.86€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#ETH | 105 | -0.192 | -14.83€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#ETH#5min | 105 | -0.192 | -14.83€ | 2 | 0 |
| ✅ UPDOWN_OU_5M#SOL | 143 | -0.183 | -6.96€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#SOL#5min | 143 | -0.183 | -6.96€ | 9 | 0 |
| ✅ UPDOWN_OU_5M#XRP | 38 | -0.175 | -6.61€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#XRP#5min | 38 | -0.175 | -6.61€ | 0 | 0 |
| ✅ WEEKLY_PRICE | 5762 | +0.290 | +2440.82€ | 0 | 3 |
| ✅ WEEKLY_PRICE#BTC | 2270 | +0.244 | +342.35€ | 0 | 3 |
| ✅ WEEKLY_PRICE#ETH | 2225 | +0.283 | +898.78€ | 0 | 3 |
| ✅ WEEKLY_PRICE#SOL | 1267 | +0.382 | +1199.70€ | 0 | 1 |
## Hipótesis pendientes — tracking automático


### 🟡 Listas para evaluar

**✅ H-GBM-18H** — Bloquear hora 18h UTC en GBM
  - _Umbral_: n≥15 y IC<-0.05
  - _Acción_: Añadir 18 a GBM_BLACKLIST_HOURS en shadow_predict.py
  - _Estado_: IC=+0.025 n=1645 — no justifica filtro, seguir monitorizando
  - _Datos_: n=1645 IC=+0.025 PNL=+78.64€

**🟡 H-KELLY-HORA** — Kelly boost ×1.2 por celda (estrategia#subtype#dirección#hora)
  - _Umbral_: n≥40 por celda + gate riguroso completo (Wilson+shuffle+PnL bootstrap)
  - _Acción_: Añadir claves 'ESTRATEGIA#SUBTYPE#DIRECCION#HORA':1.2 a meta.hora_boost_factor, solo por celda confirmada
  - _Estado_: 871 celda(s) pasan gate riguroso completo de 3140 evaluadas (n>=40) y 4265 trackeadas (n>=15). Detalle: kelly_hora_segmentado.json

**⚠️ H-SOL-15MIN** — SOL#15min → umbral live (IC≥0.08 n≥40)
  - _Umbral_: IC≥0.08 y n≥40
  - _Acción_: Activar live cuando haya credenciales Polymarket API
  - _Estado_: SOL#15min: n≥40 pero IC=+0.034 < 0.08 — monitorear
  - _Datos_: n=8978 IC=+0.034 PNL=+519.86€

**🟡 H-WEEKLY** — Predicciones semanales de precio por par
  - _Umbral_: n≥15 por par con IC≥+0.05
  - _Acción_: Si confirma IC≥+0.10 n≥15 en SOL → considerar live semanal
  - _Estado_: ETH: n=2225/15 IC=+0.283 PNL=+898.78€ | BTC: n=2270/15 IC=+0.244 PNL=+342.35€ | SOL: n=1267/15 IC=+0.382 PNL=+1199.70€

**🟡 H-KALMAN** — Kalman filter para drift adaptativo
  - _Umbral_: n≥200 por subtipo para calibrar parámetros Q/R del KF
  - _Acción_: Sustituir DRIFT_DAMPING por KalmanDrift en fetch_binance_klines.py
  - _Estado_: 31 subtypes con n≥200: UPDOWN_GBM, UPDOWN_GBM#ETH#60min, UPDOWN_GBM#ETH, UPDOWN_GBM#60min, UPDOWN_GBM#BTC#60min
  - _Bloqueante_: N_INSUFICIENTE


### ⏳ Acumulando datos

**⏳ H-IBS-15** — IBS-15 como señal de mean-reversion
  - _Umbral_: 40
  - _Acción_: Añadir ibs_15 como boost/filtro en FEATURE_RULES de shadow_postmortem.py
  - _Estado_: Solo 0 ops con ibs_15 (feature añadida 2026-06-27). Esperar n≥40.

**⏳ H-HORA-GBM** — hora_utc causal automático en GBM (forward)
  - _Umbral_: 20
  - _Acción_: El sistema lo aplica automáticamente vía FEATURE_RULES. Verificar en strategy_params.json.
  - _Estado_: Solo 0 ops GBM con hora_utc en features. Esperar n≥20 para patrones.

**⏳ H-WINDOW-MOMENTUM** — Momentum de outcome entre ventanas 15min contiguas
  - _Umbral_: n≥60 alineadas y gap IC≥0.08 vs contrarias — y descartar que sea proxy de drift_15min/60min
  - _Acción_: Si confirma e independiente de drift → capturar prev_window_outcome como feature en shadow_predict y boost ×1.1-1.2 en señales alineadas
  - _Estado_: alineada_con_outcome_prev IC=+0.140 n=1255/60 | contraria IC=+0.184 n=1332 | gap=-0.044 (umbral 0.08) — verificar independencia de drift_15min/60min antes de actuar

**⏳ H-CROSS-ASSET** — Cross-asset confirmation GBM+OF BUY_NO
  - _Umbral_: n_overlaps≥20 y IC_overlap > IC_base + 0.05
  - _Acción_: Cambiar _aplicar_kelly_compuesto: match por activo, no market_id
  - _Estado_: n_overlaps=687, boost estimado=+0.009. Necesita 0 más y boost>0.05

**⏳ H-OF-PAR** — ORDER_FLOW per-pair delta_ratio ranges
  - _Umbral_: n≥200 por par con delta_ratio feature en shadow
  - _Acción_: Añadir DELTA_MIN/MAX por par dict en shadow_predict.py
  - _Estado_: BTC: 0/50 ops con delta_ratio feature | SOL: 0/50 ops con delta_ratio feature

**⏳ H-60MIN-LIVE** — Estrategias 60min → umbral live (IC≥0.08 n≥40)
  - _Umbral_: IC≥0.08 y n≥40 en cualquier subtipo 60min
  - _Acción_: Activar live cuando haya credenciales Polymarket API
  - _Estado_: ETH#60min: n=3009/40 IC=-0.003 PNL=+42.36€ | BTC#60min: n=3689/40 IC=-0.003 PNL=+90.53€ | SOL#60min: n=1432/40 IC=+0.003 PNL=+7.16€ | XRP#60min: n=49/40 IC=+0.010 PNL=+1.35€

**⏳ H-STREAK-COOLDOWN** — Cooldown tras 2 derrotas consecutivas (mismo subtype)
  - _Umbral_: n≥40 tras 2 losses y gap(IC_tras_win - IC_tras_2loss)≥0.05
  - _Acción_: Reducir stake (no desactivar) 1-2h tras 2 derrotas consecutivas en el mismo subtype
  - _Estado_: tras_win IC=+0.045 n=891128 | tras_1loss IC=+0.104 n=670867 | tras_2loss IC=+0.076 n=265274/40 | gap=-0.031 (umbral 0.05)

**⏳ H-BTC-LEADS-ETH** — ETH/SOL GBM contrario al drift_15min de BTC del mismo ciclo
  - _Umbral_: n≥40 en contrario_BTC y gap≥0.08 — y descartar confound con drift propio antes de actuar
  - _Acción_: Si se confirma y no es confound → boost en ETH/SOL cuando decisión contraria a drift_15min BTC
  - _Estado_: alineado_BTC IC=+0.000 n=0 | contrario_BTC IC=+0.000 n=0/40 | gap=+0.000 (umbral 0.08) — SIN CONFIRMAR independencia de filtros propios de ETH


### 🔒 Bloqueadas (requieren dataset/API)

**🔒 H-OBI** — Orderbook Imbalance como señal
  - _Umbral_: Dataset Jon-Becker + API CLOB con orderbook histórico
  - _Acción_: Implementar s_obi en shadow_predict.py usando L2 orderbook
  - _Estado_: Descargar github.com/Jon-Becker/prediction-market-analysis (36GB). Analizar spread bid/ask e imbalance por mercado en 60min previos a resolución.
  - _Bloqueante_: JON_BECKER_DATASET

**🔒 H-OU-THETA** — Calibrar theta OU con datos históricos
  - _Umbral_: Dataset Jon-Becker con series de precios históricos suficientes
  - _Acción_: Ajustar THETA_OU por par en strategy_params.json (BTC/ETH/SOL independientes)
  - _Estado_: Descargar github.com/Jon-Becker/prediction-market-analysis (36GB). Fit OU sobre series históricas por par y estimar theta por MLE.
  - _Bloqueante_: JON_BECKER_DATASET

**🔒 H-HMM-REGIME** — HMM para régimen de mercado
  - _Umbral_: n≥200 ops GBM forward con hora_utc/ibs_15, o dataset Jon-Becker
  - _Acción_: Implementar hmmlearn sobre features GBM; condicionar estrategia al régimen detectado
  - _Estado_: Descargar github.com/Jon-Becker/prediction-market-analysis (36GB). Entrenar HMM 3-estado sobre (drift_60min, sigma_h) histórico. Validar en forward.
  - _Bloqueante_: JON_BECKER_DATASET

**🔒 H-CROSS-ARB** — Arbitraje Polymarket vs Kalshi
  - _Umbral_: API Kalshi activa + credenciales Polymarket live
  - _Acción_: Extender arb_scanner.py con endpoints Kalshi; comparar mismo evento cross-plataforma
  - _Estado_: Requiere acceso API Kalshi + credenciales Polymarket live
  - _Bloqueante_: API_KALSHI


### 🧪 Hipótesis custom (editables en hipotesis_custom.json)

**🟡 H-24H-GBM-BUYYES-MADRUGADA** — GBM BUY_YES en madrugada europea (05-07h UTC) — señal alcista
  - _Hipótesis_: Patrón detectado 2026-06-30: GBM BUY_YES funciona en horas 05-07h UTC (7-9h Madrid). IC=+0.087 n=14 a las 06h, +0.063 n=11 a las 05h, +0.067 n=17 a las 07h. Hipótesis: apertura europea genera momentum alcista que el GBM captura. La dirección dominante cambia de BUY_NO (madrugada americana 13h) a BUY_YES (apertura europea). Objetivo: cubrir franja horaria 05-07h UTC en el camino hacia operación 24h.
  - _Umbral_: n≥40 en franja 05-07h y IC>+0.08
  - _Acción_: Si IC>+0.08 con n≥40 → añadir GBM BUY_YES a subtypes_permitidos_live para horas 05-07h UTC
  - _Estado_: SEÑAL POSITIVA confirmada: IC=+0.145 > 0.08 con n=1386 PNL=+771.44€
  - _Datos_: n=1386 IC=+0.145 PNL=+771.44€

**🟡 H-24H-GBM-BUYYES-TARDE** — GBM BUY_YES en tarde europea (15-19h UTC) — señal alcista sostenida
  - _Hipótesis_: Patrón detectado 2026-06-30: GBM BUY_YES funciona consistentemente en 15-19h UTC (17-21h Madrid). IC=+0.136 n=7 a las 17h, +0.097 n=7 a las 19h, +0.080 n=8 a las 15h. Franja de sesión americana donde el mercado tiende a subir. Complementa BUY_NO de las 13-14h. Objetivo: cubrir tarde completa 15-19h UTC.
  - _Umbral_: n≥40 en franja 15-19h y IC>+0.08
  - _Acción_: Si IC>+0.08 con n≥40 → habilitar GBM BUY_YES en live para horas 15-19h UTC (además del BUY_NO actual)
  - _Estado_: SEÑAL POSITIVA confirmada: IC=+0.123 > 0.08 con n=1617 PNL=+704.53€
  - _Datos_: n=1617 IC=+0.123 PNL=+704.53€

**🟡 H-24H-OF-18H** — ORDER_FLOW BUY_NO a las 18h UTC — GBM bloqueado pero OF funciona
  - _Hipótesis_: GBM está en blacklist a las 18h UTC (IC muy negativo). Pero ORDER_FLOW BUY_NO BTC+SOL a las 18h: IC=+0.106 n=11. El blacklist de GBM no debería afectar a OF. Hipótesis: son señales independientes — OF captura flujo real de órdenes mientras GBM falla con el modelo de precios en esa hora. Objetivo: activar OF BUY_NO específicamente a las 18h sin tocar blacklist GBM.
  - _Umbral_: n≥25 y IC>+0.08
  - _Acción_: Si IC>+0.08 con n≥25 → eliminar 18h del blacklist ORDER_FLOW (no del GBM) para recuperar esa hora
  - _Estado_: SEÑAL POSITIVA confirmada: IC=+0.100 > 0.08 con n=98 PNL=+31.24€
  - _Datos_: n=98 IC=+0.100 PNL=+31.24€

**🟡 H-WEEKLY-BUYNO** — WEEKLY_PRICE BUY_NO — dirección dominante con IC muy alto
  - _Hipótesis_: Split por dirección en WEEKLY_PRICE: BUY_NO n=38 WR=66% IC=+0.316 vs BUY_YES n=19 WR=21% IC=-0.579. El mercado semanal de precios tiende a NO cumplir el target → BUY_NO tiene edge estructural fuerte. PNL negativo por apuestas pequeñas y slippage, no por dirección. Candidata live si se confirma con n≥50.
  - _Umbral_: n≥50 y IC>+0.10
  - _Acción_: Si IC>+0.10 con n≥50 → activar WEEKLY_PRICE BUY_NO en live (filtrar BUY_YES). Si IC cae <+0.05 con n≥50 → el edge se ha erosionado.
  - _Estado_: SEÑAL POSITIVA confirmada: IC=+0.326 > 0.1 con n=4782 PNL=+2585.94€
  - _Datos_: n=4782 IC=+0.326 PNL=+2585.94€

**〰️ H-CUSTOM-GBM-17H-BTC** — GBM BTC a las 17h UTC — ¿edge real?
  - _Hipótesis_: La hora 17h UTC aparece como la mejor en historial. ¿Se confirma solo en BTC?
  - _Umbral_: n≥15 y IC>+0.08
  - _Acción_: Boost ×1.2 en GBM BTC a las 17h si se confirma
  - _Estado_: n=1389 IC=+0.056 PNL=+129.31€ — sin señal clara aún (umbral IC: min=0.08 max=None)
  - _Datos_: n=1389 IC=+0.056 PNL=+129.31€

**〰️ H-CUSTOM-OF-MADRUGADA** — ORDER_FLOW de madrugada (0h-6h UTC) BTC+SOL — ¿neutralizar?
  - _Hipótesis_: Las horas 0-6h UTC en ORDER_FLOW. El blacklist fue calculado con todos los pares incluyendo los negativos (ETH/XRP/DOGE). ¿Con BTC+SOL sigue siendo negativo?
  - _Umbral_: n≥30 y IC<-0.05
  - _Acción_: Mantener bloqueo si IC<-0.05; desbloquear si IC>0 con n≥30
  - _Estado_: n=125 IC=+0.153 PNL=+69.63€ — sin señal clara aún (umbral IC: min=None max=-0.05)
  - _Datos_: n=125 IC=+0.153 PNL=+69.63€

**⏳ H-CUSTOM-GBM-SIGMA-ALTO** — GBM con sigma_h alto (>0.002/h) — ¿destruye edge?
  - _Hipótesis_: Cuando la volatilidad horaria es muy alta el GBM puede sobreestimar el edge. Testear.
  - _Umbral_: 30
  - _Acción_: Filtrar señales GBM cuando sigma_h > 0.002 si se confirma IC negativo
  - _Estado_: 0/30 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**⏳ H-CUSTOM-OF-02H-BTCSOL** — ORDER_FLOW H=02h UTC — BTC+SOL solamente (revisar blacklist)
  - _Hipótesis_: La hora 02h está en el blacklist basado en TODOS los pares. Con BTC+SOL solo, el historial muestra 4/5 (80%) IC=+0.054. ¿Se confirma la señal positiva con más datos?
  - _Umbral_: 15
  - _Acción_: Si IC>0.05 con n≥20 → proponer eliminar 02h del blacklist ORDER_FLOW
  - _Estado_: 7/15 ops en el filtro definido (IC actual=+0.097 PNL=+9.02€)
  - _Datos_: n=7 IC=+0.097 PNL=+9.02€

**⏳ H-CUSTOM-OF-07H-BTCSOL** — ORDER_FLOW H=07h UTC — BTC+SOL solamente (revisar blacklist)
  - _Hipótesis_: La hora 07h está en el blacklist. Con BTC+SOL solo, el historial muestra 7/12 (58%) IC=+0.043. El blacklist puede estar basado en pares negativos que ya están excluidos.
  - _Umbral_: 20
  - _Acción_: Si IC>0.05 con n≥20 → proponer eliminar 07h del blacklist ORDER_FLOW
  - _Estado_: 3/20 ops en el filtro definido (IC actual=-0.015 PNL=-2.12€)
  - _Datos_: n=3 IC=-0.015 PNL=-2.12€
  - _Bloqueante_: FILTRO_YA_IMPLEMENTADO: 07h sigue en ORDER_FLOW_BLACKLIST_HOURS -- mientras siga ahí, nunca genera fila para volver a evaluarse (26-Ago, triage candidatas estancadas)

**〰️ H-CUSTOM-GBM-60MIN-BUYYES** — GBM 60min BUY_YES — ¿edge superior al BUY_NO?
  - _Hipótesis_: Análisis actual muestra BUY_YES 60min: 22/36 (61%) IC=+0.105 vs BUY_NO 60min: 8/14 (57%) IC=+0.044. En 60min parece que BUY_YES es la dirección dominante, al contrario que en 15min.
  - _Umbral_: n≥30 y IC>+0.08
  - _Acción_: Si BUY_YES 60min confirma IC≥0.10 n≥40 → prioridad live por encima de BUY_NO
  - _Estado_: n=5358 IC=-0.009 PNL=-73.16€ — sin señal clara aún (umbral IC: min=0.08 max=None)
  - _Datos_: n=5358 IC=-0.009 PNL=-73.16€

**〰️ H-CUSTOM-GBM-60MIN-BUYNO** — GBM 60min BUY_NO — tracking por separado
  - _Hipótesis_: En 15min BUY_NO tiene IC=+0.119. ¿Se repite en 60min? Datos actuales: 8/14 (57%) IC=+0.044 — positivo pero débil. Puede ser que 60min requiera dirección alcista (BUY_YES) y no bajista.
  - _Umbral_: n≥30 para confirmar dirección
  - _Acción_: Si IC<0.05 con n≥30 → en 60min priorizar solo BUY_YES; si IC>0.08 → igualar al BUY_YES
  - _Estado_: n=2821 IC=+0.012 PNL=+214.55€ — sin señal clara aún (umbral IC: min=0.05 max=None)
  - _Datos_: n=2821 IC=+0.012 PNL=+214.55€

**〰️ H-CUSTOM-GBM-18H** — GBM a las 18h UTC — ¿blacklist necesario?
  - _Hipótesis_: IC=-0.148 con n=11 en GBM a las 18h UTC. P5 del roadmap: bloquear cuando n≥15. Esta hipótesis hace el tracking automático.
  - _Umbral_: n≥15 y IC<-0.08
  - _Acción_: Auto-añadir 18h a GBM_BLACKLIST cuando IC<-0.08 con n≥15 (P5 roadmap)
  - _Estado_: n=1645 IC=+0.025 PNL=+78.64€ — sin señal clara aún (umbral IC: min=None max=-0.08)
  - _Datos_: n=1645 IC=+0.025 PNL=+78.64€

**🟡 H-CUSTOM-BUYYES-15MIN-POSTFILTRO** — BUY_YES #15min con filtro drift_60min activo — ¿funciona en forward?
  - _Hipótesis_: El filtro drift_60min ∈ [0,+0.5%) se implementó el 2026-06-26. Datos forward desde 2026-06-27: 8/18 (44%) IC=-0.045. Aún n pequeño. Monitorear si el IC sube a +0.10 con n≥40. ACTUALIZADO 2026-07-05: el filtro NO funciona en forward (27jun-05jul): [0,0.25) IC=-0.018 n=195, [0.25,0.5) IC=-0.071 n=82. Se estrecha DRIFT_60_BUY_YES_15M_HI de 0.5 a 0.25 (quita el tramo peor). Ninguna zona drift es positiva — si el IC forward de [0,0.25) no mejora con n≥250, considerar cerrar BUY_YES #15min por completo (coherente con H-CUSTOM-GBM-BUYYES-GLOBAL-MALO).
  - _Umbral_: n≥40 y IC>+0.10 para confirmar el filtro funciona en forward
  - _Acción_: Filtro estrechado a [0,0.25) el 2026-07-05. Si IC forward sigue <0 con n≥250 en la zona restante → proponer cierre total de BUY_YES #15min en shadow_predict.
  - _Estado_: SEÑAL POSITIVA confirmada: IC=+0.131 > 0.1 con n=9286 PNL=+4353.81€
  - _Datos_: n=9286 IC=+0.131 PNL=+4353.81€

**⏳ H-CUSTOM-GBM-SIGMA-BAJO** — GBM con sigma_h muy bajo (<0.0018/h, p1 real) — ¿mercado dormido = más predecible?
  - _Hipótesis_: Hipótesis opuesta a sigma_alto: cuando el mercado está muy quieto, ¿el GBM captura mejor la señal porque hay menos ruido? RECALIBRADO 06-Ago (checkpoint 05-Ago, 'sin verificar todavía'): el umbral original (<0.0008) no era imposible (mínimo real 0.000046) pero SÍ prácticamente congelado -- solo 2/7438 filas de UPDOWN_GBM lo cruzan (p0.1 real ya es 0.001068), a ese ritmo n≥30 tardaría ~100+ días. Recalibrado a p1 real (0.0018, n=68 ya disponibles, >>umbral_n=30) -- mismo espíritu 'sigma muy bajo' pero anclado a un percentil real en vez de un número arbitrario.
  - _Umbral_: 30
  - _Acción_: Si IC>0.10 con n≥30 → boost ×1.2 en señales GBM con sigma_h<0.0018
  - _Estado_: 0/30 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**〰️ H-CUSTOM-BTC15-TENDENCIA** — BTC#15min — ¿el edge está decayendo?
  - _Hipótesis_: Análisis split: primeras 20 ops IC=+0.136 (65%); últimas 20 ops IC=-0.091 (40%). El edge era real pero puede estar desapareciendo. n=43 actual con IC=+0.056 ya bajo umbral. Tracking continuo. ACTUALIZADO 2026-07-02: el agregado IC=-0.022 n=159 mezcla historia pre-filtros. Supervivientes a filtros causales actuales: IC=+0.008 n=131 (break-even). Tercio reciente (30jun-2jul): IC=+0.057. NO desactivar por el agregado — ver H-CUSTOM-BTC15-TARDE para el bolsillo rentable (hora>=16).
  - _Umbral_: n≥50 — si IC<0.04 con n≥50 considerar desactivar BTC#15min
  - _Acción_: NO desactivar por el agregado (confundido por historia pre-filtros). Evaluar sobre supervivientes post-filtro: si IC post-filtro <0 con n>=60 forward → desactivar; si H-CUSTOM-BTC15-TARDE confirma → acotar a tarde en vez de matar.
  - _Estado_: n=4604 IC=+0.078 PNL=+1022.83€ — sin señal clara aún (umbral IC: min=None max=0.02)
  - _Datos_: n=4604 IC=+0.078 PNL=+1022.83€

**⏳ H-CUSTOM-DRIFT15-ZONA-MUERTA** — GBM#15min drift_15min ∈ [-0.3,+0.3] — zona muerta de señal
  - _Hipótesis_: Análisis n=127 GBM#15min: cuando drift_15min está entre -0.3 y +0.3 (mercado sin dirección clara) el IC es negativo (-0.043). Cuando drift>0.3 IC=+0.100 (n=28). Cuando drift<-1 IC=+0.048 (reversión). La señal requiere mercado con dirección clara.
  - _Umbral_: 50
  - _Acción_: Filtrar señales GBM#15min cuando drift_15min ∈ [-0.3, +0.3] — validar con n≥50 antes de implementar
  - _Estado_: 0/50 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)
  - _Bloqueante_: FILTRO_YA_IMPLEMENTADO: confirmada 2026-07-01 (IC=-0.037 n=52) e implementada en shadow_predict.py (skip si drift_15min∈[-0.3,0.3)) -- verificado 26-Ago con 2177 filas post-TWAP reales, 0 caen en la zona filtrada. Frozen by design, no falta n

**⏳ H-CUSTOM-DRIFT15-MOMENTUM** — GBM#15min drift_15min > 0.3 — zona de momentum (señal fuerte)
  - _Hipótesis_: Cuando drift_15min > 0.3%/h el GBM captura bien la dirección: IC=+0.100 n=28 en todos GBM#15min; IC=+0.152 n=13 solo BTC. El mercado tiene dirección clara y el GBM la sigue. Hipótesis: este rango es donde la señal es real.
  - _Umbral_: 40
  - _Acción_: Si se confirma IC>0.10 con n≥40 → boost ×1.2 en GBM#15min cuando drift_15min>0.3
  - _Estado_: 0/40 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**⏳ H-CUSTOM-LONGSHOT-BIAS** — Longshot bias — ¿mejor IC cuando py_mkt < 0.20 o > 0.80?
  - _Hipótesis_: Jon-Becker repo documenta formalmente: contratos a 1-20 cents tienen win_rate < precio implícito (compradores pierden sistemáticamente en longshots). En nuestro sistema: cuando py_mkt<0.20 el GBM predice BUY_NO con edge estructural adicional al del modelo. ¿Se confirma en nuestros datos? Buscar en feature pct_spot_vs_ref si los mercados extremos tienen mejor IC en BUY_NO.
  - _Umbral_: 30
  - _Acción_: Si IC>0.10 con n≥30 en mercados extremos → boost ×1.2 en BUY_NO cuando py_mkt<0.20
  - _Estado_: 0/30 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**⏳ H-CUSTOM-ETH15-REVERSION** — ETH#15min con drift_15min < -1 — ¿mean reversion?
  - _Hipótesis_: ETH y BTC tienen patrones opuestos: BTC funciona con momentum (drift>0.3). ETH funciona con reversión (drift<-1): 9/14 (64%) IC=+0.087. La hipótesis es que ETH tiene más mean-reversion que BTC en 15min.
  - _Umbral_: 20
  - _Acción_: Si ETH drift<-1 confirma IC>0.08 con n≥20 → boost ×1.1 en ETH#15min cuando drift_15min<-1
  - _Estado_: 0/20 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**〰️ H-CUSTOM-GBM-09H** — GBM a las 09h UTC — bloqueada 2026-06-29
  - _Hipótesis_: IC=-0.158 n=19 PNL=-11.62€. Bloqueada manualmente el 2026-06-29 añadiendo hora 9 a meta.gbm_blacklist_hours_auto. Esta hipótesis monitorea que el IC siga siendo negativo para justificar el bloqueo.
  - _Umbral_: n≥25 para confirmar el bloqueo es necesario
  - _Acción_: Si IC sube a >-0.05 con n≥30 → evaluar desbloquear. Si se mantiene <-0.10 → confirmar bloqueo permanente.
  - _Estado_: n=1861 IC=+0.043 PNL=+156.39€ — sin señal clara aún (umbral IC: min=None max=-0.1)
  - _Datos_: n=1861 IC=+0.043 PNL=+156.39€

**〰️ H-CUSTOM-GBM-10H** — GBM a las 10h UTC — ¿blacklist necesario?
  - _Hipótesis_: IC=-0.175 n=14 PNL=-7.70€. Muy cercano al umbral n≥15 para bloquear. Si IC<-0.08 con n≥15, considerar añadir al blacklist (igual que se hizo con 09h).
  - _Umbral_: n≥15 y IC<-0.08
  - _Acción_: Si IC<-0.08 con n≥15 → añadir 10h a meta.gbm_blacklist_hours_auto en strategy_params.json
  - _Estado_: n=234 IC=-0.025 PNL=-7.04€ — sin señal clara aún (umbral IC: min=None max=-0.08)
  - _Datos_: n=234 IC=-0.025 PNL=-7.04€

**⏳ H-FUNDING-HIGH-BUYNO** — Funding rate alto (>p90 real ≈0.009%/8h) → BUY_NO tiene más edge
  - _Hipótesis_: Cuando funding perps Binance está en el decil superior real (>0.009%/8h, ver recalibración 06-Ago), los longs están sobrecargados y pagan por mantener. Hipótesis: BUY_NO GBM tiene IC superior en este régimen vs funding neutral. RECALIBRADO 06-Ago: el umbral original (0.03) era FÍSICAMENTE IMPOSIBLE -- el máximo real observado en 5428 filas de UPDOWN_GBM (feature funding_rate_8h = round(fr*100,5), fr=lastFundingRate crudo de Binance) es 0.01, y nunca lo cruzaba -- n=0 desde que se creó, atrapada sin poder acumular ni una fila. Recalibrado a p90 real (percentiles: p50=0.00368, p75=0.00651, p90=0.00943, p95=p99=p100=0.01 -- el feature satura en 0.01 en el 8.4% de las filas, sin evidencia de que sea un bug de captura, no de que sea funding genuinamente extremo). n=332 BUY_NO ya disponibles con el umbral nuevo (>>umbral_n=40), frente a n=0 con el original.
  - _Umbral_: 40
  - _Acción_: Si IC_funding_alto > IC_baseline + 0.05 con n≥40 → boost ×1.1 en BUY_NO cuando funding_rate_8h > 0.009
  - _Estado_: 0/40 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**⏳ H-FUNDING-NEGATIVE-BUYYES** — Funding rate negativo (<-0.01%/8h) → BUY_YES tiene más edge (short squeeze)
  - _Hipótesis_: Cuando funding < -0.01%/8h, los shorts están pagando por mantener la posición. Históricamente precede squeezes en cripto. Hipótesis: BUY_YES GBM tiene IC superior en régimen de funding negativo.
  - _Umbral_: 30
  - _Acción_: Si se confirma → boost ×1.1 en BUY_YES cuando funding_rate_8h < -0.01
  - _Estado_: 0/30 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**🔶 H-LATE-WINDOW-5MIN** — Late-window BTC 5min — arbitraje timing vs Polymarket
  - _Hipótesis_: Inspirado en VyvanseWithMarijuana (36.5% ROI, $42k vol). A T+160-270s dentro de una ventana BTC 5min, si BTC ya se movió >0.3%, Polymarket no ha actualizado precio → edge estructural. Estrategia LATE_WINDOW_5MIN en shadow hasta n≥30. FIX 2026-07-02: la estrategia llevaba 0 predicciones desde su creacion porque HORIZONTE_MIN_HORAS=0.05 (3min) descartaba todo mercado a <3min de expirar — y su zona de entrada (160-270s de una ventana de 5min) deja 30-140s restantes, siempre bajo el suelo. Corregido en shadow_predict (zona late-window marcada _solo_late, 30s-3min, solo evaluada por esta estrategia). El reloj de acumulacion empieza de verdad hoy. Contexto extra: el estudio de ballenas de hoy confirma que comprar el lado ganador a mitad/final de ventana es el playbook comun de los 3 mayores ganadores verificados de estos mercados (Bonereaper +$19.9k/mes, wowitsamazing +$10k/mes, zhangfan151 +$8.7k/mes).
  - _Umbral_: n≥30 y IC>+0.05
  - _Acción_: Si IC≥0.08 con n≥30 → proponer pasar a live con stake mínimo (0.50€). Si IC<0 con n≥30 → el lag de Polymarket en BTC es insuficiente.
  - _Estado_: SEÑAL POSITIVA en BTC (IC=+0.307 n=470) pero sin cruzar ≥2 pares más — sin otros pares con datos
  - _Datos_: n=470 IC=+0.307 PNL=+565.86€

**⏳ H-DVOL-SPIKE-BUYNO** — DVOL spike (sigma_h alto) → BUY_NO tiene más edge (panic regime)
  - _Hipótesis_: Inspirado en 'The Volatility Edge' (Concretum Research, 2025): en equities, VIX spikes identifican regímenes de pánico donde los moves están sobreamplificados por feedback loops (deleveraging, hedgers, etc). En cripto el análogo es DVOL (Deribit BTC IV). Sin acceso a DVOL, usamos sigma_h como proxy (vol realizada 1h). Hipótesis: cuando sigma_h > 0.004/h (≈ vol diaria >9.6%), los mercados de predicción exageran la bajada en 15min → BUY_NO tiene IC superior porque el pánico se revierte intraday. Activar cuando n≥200 en BUY_NO #15min para tener potencia suficiente para subdividir por régimen.
  - _Umbral_: 40
  - _Acción_: Si IC_sigma_alto > IC_baseline + 0.08 con n≥40 → boost ×1.2 en BUY_NO cuando sigma_h>0.004. Pendiente integrar DVOL real (Deribit API) cuando n≥500.
  - _Estado_: 0/40 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**⏳ H-CUSTOM-POLY-DRIFT-CONFIRM** — poly_drift_5obs: ¿el precio YES interno de Polymarket confirma nuestra señal?
  - _Hipótesis_: Feature nueva 2026-06-27: drift del precio YES en Polymarket en últimas 5 obs (~5min). Si poly_drift<0 y decidimos BUY_NO (o poly_drift>0 y BUY_YES) → confluencia. Si diverge → reducción de stake. Hipótesis: confluencia Binance+Polymarket mejora IC; divergencia empeora.
  - _Umbral_: 40
  - _Acción_: Si IC_confluencia>IC_divergencia con n≥40 → mantener el boost. Si no → retirar.
  - _Estado_: 0/40 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**⏳ H-CUSTOM-OF-VOLUMEN-ALTO** — ORDER_FLOW_5M con total_vol_5m alto — ¿volumen extremo mejora el IC?
  - _Hipótesis_: Inspirado en un artículo sobre 'volume trading strategy' (mean-reversion en SPY): la idea es que un mismo movimiento de precio con volumen inusualmente alto refleja pánico/liquidación forzada y tiene más probabilidad de revertir que el mismo movimiento con volumen normal. No es transplantable tal cual (esa estrategia opera en barras diarias de SPY, nosotros en ventanas de 15-60min de cripto), pero el feature total_vol_5m ya se captura en cada predicción de ORDER_FLOW_5M (shadow_predict.py) y nunca se ha usado como filtro independiente — solo sirve de denominador para calcular delta_ratio. Hipótesis: dentro de las señales que ya pasan el filtro de delta_ratio, un total_vol_5m alto (volumen real, no solo desequilibrio) mejora el IC. Distribución real en predictions_*.csv (n=843): mediana=1696, p75=108522 (muy asimétrica) — se usa p75 como umbral de 'volumen alto'.
  - _Umbral_: 40
  - _Acción_: Si IC_volumen_alto > IC_baseline + 0.05 con n≥40 → boost ×1.1 en ORDER_FLOW_5M cuando total_vol_5m>100000
  - _Estado_: 0/40 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**⏳ H-CUSTOM-CROSS-WINDOW-SPREAD-POS** — GBM 15min/60min: spread positivo alto de precio_yes contra la ventana relacionada
  - _Hipótesis_: Inspirado en un artículo sobre bots de Polymarket: mercados de distinta duración del mismo activo (ej. BTC#15min vs BTC#60min) no repriciician a la misma velocidad — uno puede quedarse rezagado tras un movimiento. Si el spread entre ambos se sale de lo normal, puede indicar que uno de los dos aún no ha incorporado la información que el otro ya tiene. No es transplantable tal cual (el artículo lo usa para arbitraje comprando ambos lados a la vez, algo que no hacemos — ver idea_bidirectional_accumulation aparcada), pero el feature cross_window_spread (precio_yes propio menos precio_yes de la ventana relacionada, sin normalizar aún por z-score) ya se captura para GBM#15min (contra 60min) y GBM#60min (contra 15min) desde el 2026-07-01, sin cambiar ninguna decisión. Esta hipótesis cubre el lado positivo (mercado propio más caro que el relacionado); ver H-CUSTOM-CROSS-WINDOW-SPREAD-NEG para el lado negativo.
  - _Umbral_: 40
  - _Acción_: Si se confirma con n≥40 → considerar boost/filtro por cross_window_spread, y evaluar si merece la pena normalizar a z-score con más histórico
  - _Estado_: 0/40 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**⏳ H-CUSTOM-CROSS-WINDOW-SPREAD-NEG** — GBM 15min/60min: spread negativo alto de precio_yes contra la ventana relacionada
  - _Hipótesis_: Lado negativo de H-CUSTOM-CROSS-WINDOW-SPREAD-POS (mercado propio más barato que el relacionado). Mismo feature cross_window_spread, mismo origen (artículo sobre bots de Polymarket), umbral simétrico.
  - _Umbral_: 40
  - _Acción_: Si se confirma con n≥40 → considerar boost/filtro por cross_window_spread
  - _Estado_: 0/40 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**⏳ H-CUSTOM-MOON-LLENA** — Fase lunar: ¿rendimiento peor cerca de luna llena?
  - _Hipótesis_: Inspirado en el paper de Fornero (2023, 43 Jornadas SADAF) sobre astrología financiera: 5 estudios peer-review (Dichev & Janes 2003, Yuan et al. 2006, Keef & Khaled 2011, Floros & Tan 2013, Liu & Tseng 2009) en 25-62 mercados bursátiles encuentran rendimientos 5-10%/año más bajos cerca de luna llena que de luna nueva. El propio paper es escéptico de la astrología como tal, pero el mecanismo que documenta no es místico: sesgo de humor de inversores minoristas (más fuerte en acciones con dominancia retail, casi nulo en institucional). Polymarket es un mercado muy retail/cripto — hipótesis: si el mecanismo transfiere, debería verse peor IC cerca de luna llena (moon_phase≈0.5) que en el resto del ciclo.
  - _Umbral_: 200
  - _Acción_: Si IC cerca de luna llena < IC resto del ciclo con margen ≥0.05 y ≥3 ciclos lunares cubiertos → considerar boost/filtro por moon_phase. No implementar con menos de 3 ciclos aunque n sea alto — el efecto es de calendario lento, no de volumen.
  - _Estado_: 0/200 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**⏳ H-CUSTOM-MERCURY-RETROGRADO** — Mercurio retrógrado: ¿rendimiento peor durante la ventana?
  - _Hipótesis_: Mismo origen que H-CUSTOM-MOON-LLENA (paper de Fornero, 43 Jornadas SADAF 2023). Qi, Wang & Zhang (2022, 48 mercados, 1973-2019): rendimientos 3.33%/año más bajos durante Mercurio retrógrado. Kou & Ma (2022) en China (99.8% cuentas retail): hasta -31% anualizado. Ambos estudios confirman que el mecanismo es la creencia/superstición de inversores retail (mayor efecto cuanto más retail y más supersticioso el mercado), no un efecto astral literal — Polymarket encaja en ese perfil. Ventanas 2026 (fuente pública, actualizar cada año): 26-feb a 20-mar, 29-jun a 23-jul, 24-oct a 13-nov.
  - _Umbral_: 100
  - _Acción_: Si IC en mercury_retrogrado=1 < IC en mercury_retrogrado=0 con margen ≥0.05 y ≥2 ventanas distintas cubiertas → considerar boost/filtro. No implementar tras una sola ventana (jun-jul 2026) por more que n sea alto — sería solo un evento, no un patrón.
  - _Estado_: 0/100 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**⏳ H-CUSTOM-SMART-MONEY-CONSENSUS** — Consenso de wallets 'smart money' — ¿confirma nuestra dirección?
  - _Hipótesis_: Javi propuso estudiar bots/wallets que operan bien en nuestros mismos mercados. En vez de creer artículos (ya verificamos 2 veces esta semana que las narrativas no aguantan el cruce con datos reales), smart_money_tracker.py mide el track record REAL de wallets activas en BTC/ETH/SOL/XRP Up-or-Down 5/15/60min vía data-api.polymarket.com/positions, filtrado a posiciones 'Up or Down'. Clasifica como 'smart' las wallets con n>=10 posiciones, win_rate>=0.55 y pnl_total>0. smart_money_consensus es el sesgo direccional reciente (Up-Down)/(Up+Down) de esas wallets 'smart' por activo. Hipótesis: si nuestra decisión (BUY_YES/BUY_NO) coincide con el consenso smart money, mejor IC que cuando diverge. RESET METODOLOGICO 2026-07-02: la clasificacion 'smart' original via /positions estaba INVERTIDA para wallets de alta frecuencia (el endpoint solo retiene el residuo perdedor sin redimir; verificado: 'wowitsamazing' figuraba como -$478k y es +$10k/mes en el leaderboard oficial). Desde 2026-07-02T06:12Z el consenso se construye solo con wallets verificadas en el leaderboard oficial (pnl_mes>=$1000, 24 wallets). Los valores de smart_money_consensus capturados en features ANTES de esa fecha provienen de la clasificacion rota — descontar ese tramo al evaluar.
  - _Umbral_: 40
  - _Acción_: Si IC en confluencia (decisión coincide con signo de smart_money_consensus) supera en >=0.05 al IC en divergencia, con n≥40 en cada lado → boost ×1.1-1.2 cuando coincide, considerar reducir stake cuando diverge fuerte.
  - _Estado_: 0/40 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**🟡 H-CUSTOM-OF-EDGE-ALTO** — ORDER_FLOW_5M: edge alto (>0.20) rinde mejor que edge cerca del suelo
  - _Hipótesis_: Analizado 2026-07-01 sobre 794 resoluciones de ORDER_FLOW_5M: edge_neto en [0.025,0.198) -> IC=-0.009 (n=397, PNL=-10.49€) vs edge_neto en [0.198,0.385] -> IC=+0.029 (n=397, PNL=+16.43€). Comprobado que NO es un efecto general: en UPDOWN_GBM el patrón se invierte (edge bajo IC=-0.002 vs edge alto IC=-0.033), así que este filtro debe quedar scoped solo a ORDER_FLOW_5M, no aplicarse a otras estrategias. CORREGIDO 2026-07-01 (mismo día, encontrado por auditoría): el filtro original usaba 'edge_neto' con solo feature_lo, pero edge_neto está firmado por dirección (negativo en BUY_NO, positivo en BUY_YES) y ORDER_FLOW_5M solo genera BUY_NO desde 2026-06-25 — el filtro nunca podía matchear ningún BUY_NO real, solo el remanente BUY_YES histórico de antes del 25-jun (n=151, datos muertos, no crecen hacia adelante). Cambiado a 'edge_direccional' (siempre positivo, = abs(edge_neto)) + decision=BUY_NO explícito. Con el fix: n=227, IC=+0.0502, PNL=+19.15€ — señal real y viva.
  - _Umbral_: n≥80 en cada mitad (bajo/alto) para confirmar con más margen que el análisis inicial
  - _Acción_: Si se confirma con n≥80 y el gap se mantiene ≥0.03 → subir EDGE_MINIMO solo para ORDER_FLOW_5M a ~0.20 (o escalar Kelly con la magnitud del edge)
  - _Estado_: SEÑAL POSITIVA confirmada: IC=+0.114 > 0.02 con n=1479 PNL=+586.70€
  - _Datos_: n=1479 IC=+0.114 PNL=+586.70€

**〰️ H-CUSTOM-PRICETARGET-BUYYES-MALO** — PRICE_TARGET_GBM BUY_YES estructuralmente roto (BUY_NO no)
  - _Hipótesis_: Analizado 2026-07-01: BTC#atexpiry BUY_YES 2/16 (12%) IC=-0.267 PNL=-8.83€; ETH#atexpiry BUY_YES 2/8 (25%) IC=-0.080 PNL=-3.70€. Mientras BUY_NO en ambos activos está en break-even (IC≈0 a +0.02). Prácticamente toda la sangría de la estrategia completa (-13€ de -13.08€ totales) es BUY_YES. Podría rescatar una estrategia que hoy está en la lista de revisar-desactivación.
  - _Umbral_: n≥30 en BUY_YES y IC<-0.15 para confirmar bloqueo
  - _Acción_: Si se confirma con n≥30 → filtro causal decision==BUY_YES → skip en PRICE_TARGET_GBM, dejar solo BUY_NO activo
  - _Estado_: n=317 IC=-0.111 PNL=+2.80€ — sin señal clara aún (umbral IC: min=None max=-0.15)
  - _Datos_: n=317 IC=-0.111 PNL=+2.80€

**⏳ H-CUSTOM-WEEKLY-INRANGE-BUYYES** — WEEKLY_PRICE BUY_YES con in_range=1 — ¿estructuralmente sobrevalorado?
  - _Hipótesis_: Analizado 2026-07-01, n=10 (evidencia mínima): BUY_YES cuando in_range=1 fue 0/3 (todo pérdida). Mecanismo propuesto: acertar un rango de precio estrecho al vencimiento es intrínsecamente poco probable, el mercado puede estar sobrevalorando el 'sí'. Ver H-CUSTOM-WEEKLY-PCTDIST-BUYNO para el lado complementario (BUY_NO con pct_dist alto).
  - _Umbral_: 25
  - _Acción_: Si se confirma con n≥25 → filtro causal in_range==1 + BUY_YES → skip en WEEKLY_PRICE
  - _Estado_: 0/25 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**⏳ H-CUSTOM-WEEKLY-PCTDIST-BUYNO** — WEEKLY_PRICE BUY_NO con pct_dist alto — cuanto más lejos del rango, más seguro
  - _Hipótesis_: Analizado 2026-07-01, n=10 (evidencia mínima): BUY_NO con pct_dist>=2.09% fue 4/4 victorias (rango 2.09%-23.4%); BUY_NO con pct_dist<8% (pero fuera del corte anterior) tuvo derrotas. Patrón: cuanto más lejos está el spot del rango objetivo al momento de la predicción, más fiable el BUY_NO. Complementa H-CUSTOM-WEEKLY-INRANGE-BUYYES.
  - _Umbral_: 25
  - _Acción_: Si se confirma con n≥25 → boost ×1.2 en WEEKLY_PRICE BUY_NO cuando pct_dist≥2
  - _Estado_: 0/25 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**〰️ H-CUSTOM-GBM-BUYYES-GLOBAL-MALO** — UPDOWN_GBM BUY_YES global — ¿estructuralmente peor que BUY_NO en todas las estrategias activas?
  - _Hipótesis_: Analizado 2026-07-01: patrón cross-estrategia consistente en las 4 estrategias activas — BUY_NO gana a BUY_YES sin excepción (UPDOWN_GBM IC=+0.058 n=154 vs -0.046 n=412; ORDER_FLOW_5M +0.053 n=439 vs -0.043 n=355; PRICE_TARGET_GBM +0.011 n=45 vs -0.267 n=28; WEEKLY_PRICE +0.115 n=50 vs -0.315 n=25). Mecanismo propuesto: sesgo retail comprando 'Up'/'YES' en cripto infla el precio de YES por encima de su valor justo en Polymarket — consistente con la sobreconfianza del modelo en probabilidades altas de YES detectada en la calibración Platt (ver idea_calibracion_platt). ORDER_FLOW_5M (solo genera BUY_NO desde 2026-06-25) y WEEKLY_PRICE (H-WEEKLY-BUYNO) ya actúan sobre este mismo patrón; UPDOWN_GBM y PRICE_TARGET_GBM (ver H-CUSTOM-PRICETARGET-BUYYES-MALO) todavía no tienen un tratamiento sistemático equivalente, solo filtros puntuales por hora/subtipo.
  - _Umbral_: n≥50 y IC<-0.05 para confirmar bloqueo global (a día de hoy ya está en n=412, IC=-0.046 — muy cerca)
  - _Acción_: Si se confirma con n≥50 → exigir evidencia direccional más fuerte por subtipo antes de permitir BUY_YES en live (barra asimétrica frente a BUY_NO), en vez de auto-desactivar de golpe todo BUY_YES de GBM
  - _Estado_: n=55810 IC=+0.069 PNL=+7460.64€ — sin señal clara aún (umbral IC: min=None max=-0.05)
  - _Datos_: n=55810 IC=+0.069 PNL=+7460.64€

**⏳ H-CUSTOM-LATE-ENTRY-15MIN** — Entrada tardía en ventanas 15min (T_h<0.2) — el edge vive al final de la ventana
  - _Hipótesis_: Detectado 2026-07-02 sobre results.csv: GBM#15min con T_h<0.2 (≤12min restantes al predecir) IC=+0.279 n=61 PNL=+6.38€, vs entrada temprana (T_h≥0.2) IC=-0.024 n=123. Por buckets: T_h 0.15-0.2 (9-12min) IC=+0.353 n=34; T_h 0.08-0.15 (5-9min) IC=+0.217 n=23. Sin confound aparente: las 61 ops tardías están repartidas entre 5 pares, 19 horas distintas y 8 fechas. Mecanismo: con menos tiempo restante la varianza residual cae y el drift observado pesa más en el outcome, pero Polymarket sigue cotizando cerca de 50/50 — mismo mecanismo que el bot VyvanseWithMarijuana explota en ventanas de 5min (H-LATE-WINDOW-5MIN), aplicado a 15min donde hay menos competencia. Hoy las entradas tardías solo ocurren por accidente (mercado descubierto tarde); si confirma, hacerlas deliberadas.
  - _Umbral_: 120
  - _Acción_: Si confirma → segunda pasada deliberada en shadow_predict a mitad de ventana 15min (re-evaluar mercados ya vistos con T_h<0.2), y considerar variante live con la misma barra IC≥0.08 n≥40
  - _Estado_: 0/120 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**🔴 H-CUSTOM-BUYNO-LONGSHOT-15MIN** — BUY_NO longshot en 15min (py_mkt≥0.55) — comprar NO barato pierde
  - _Hipótesis_: Detectado 2026-07-02: GBM#15min BUY_NO con precio_yes_mercado≥0.55 (NO cotiza <0.45, es underdog) IC=-0.333 n=21 PNL=-9.03€, mientras BUY_NO en zona moneda py∈[0.45,0.55) IC=+0.162 n=167 PNL=+31.94€. Es el mismo favorite-longshot bias que documenta Jon-Becker, pero aplicado a nuestro lado NO: cuando el mercado ya cree que sube, comprar NO barato es apostar contra el favorito y pierde sistemáticamente. Complementa H-CUSTOM-LONGSHOT-BIAS (que mide el lado py<0.20 y va mal: IC=-0.133 n=16 — coherente con esta).
  - _Umbral_: n≥40 y IC<-0.10
  - _Acción_: Si confirma → filtro causal en shadow_predict: skip BUY_NO en #15min cuando py_mkt≥0.55 (equivale a exigir que NO sea favorito o moneda justa)
  - _Estado_: SEÑAL NEGATIVA confirmada: IC=-0.117 < -0.1 con n=945 PNL=+166.26€
  - _Datos_: n=945 IC=-0.117 PNL=+166.26€

**〰️ H-CUSTOM-XRP15-BUYNO-LIVE** — XRP#15min BUY_NO — candidato live nº2 (detrás de ETH#15min)
  - _Hipótesis_: Detectado 2026-07-02: XRP#15min BUY_NO IC=+0.257 n=35 PNL=+8.53€ (vs BUY_YES IC=-0.143 n=21 — mismo patrón direccional que ETH). Además el postmortem ya le descubrió patrón ganador propio: sigma_h<0.0125 → IC=+0.200 n=18. XRP es el único par además de ETH con IC positivo sostenido en 15min. Objetivo: segundo subtype live para diversificar — ETH#15min es hoy la única señal con dinero real y un solo subtype es fragilidad estructural (si su edge decae como pasó con BTC#15min, live se queda a cero).
  - _Umbral_: n≥50 y IC>+0.10 (barra live es n≥40 IC≥0.08; se exige margen porque el n=35 del descubrimiento está incluido)
  - _Acción_: Si confirma con n≥50 → proponer añadir XRP#15min a la operativa live (ya cumple estrategias_permitidas_live=UPDOWN_GBM; revisar liquidez del libro XRP antes)
  - _Estado_: n=5296 IC=+0.068 PNL=+629.05€ — sin señal clara aún (umbral IC: min=0.1 max=None)
  - _Datos_: n=5296 IC=+0.068 PNL=+629.05€

**〰️ H-CUSTOM-DAILY-BUYNO** — UPDOWN_GBM#daily BUY_NO — el sesgo anti-YES amplificado en ventanas diarias
  - _Hipótesis_: Detectado 2026-07-02: BUY_NO en ventanas daily va 7/8 (BTC 3/3, ETH 2/2, SOL 2/3), IC=+0.750 n=8 PNL=+11.64€ — el agregado daily completo (IC=+0.110 n=15, único subtipo-ventana de GBM en verde) lo sostiene íntegramente la pata BUY_NO. Mecanismo: extensión de H-CUSTOM-GBM-BUYYES-GLOBAL-MALO — el sesgo retail 'Up' debería ser MÁS fuerte en daily que en 15min (la apuesta optimista direccional de largo plazo es la apuesta retail típica), y en daily el drift damping del GBM importa menos. n mínimo, pero el prior direccional viene de n=507 del patrón global confirmado.
  - _Umbral_: n≥20 y IC>+0.10
  - _Acción_: Si confirma con n≥20 → subir apuesta_kelly del subtipo daily en shadow y trackear hacia barra live (n≥40); daily genera ~1 op/día/par — considerar añadir pares (XRP/DOGE/BNB) para acumular más rápido
  - _Estado_: n=234 IC=-0.085 PNL=+3.36€ — sin señal clara aún (umbral IC: min=0.1 max=None)
  - _Datos_: n=234 IC=-0.085 PNL=+3.36€

**〰️ H-CUSTOM-BTC15-TARDE** — BTC#15min en tarde UTC (hora>=16) — el bolsillo rentable dentro de un subtipo mediocre
  - _Hipótesis_: Detectado 2026-07-02 al analizar si BTC#15min es rescatable en vez de desactivarla: sobre los supervivientes a los filtros causales actuales, hora_utc>=16 da IC=+0.385 n=26 PNL=+4.16€, mientras el agregado del subtipo es IC=-0.044 n=159. Convergen 3 señales independientes: el patron ganador del postmortem (BUY_YES hora>17 IC=+0.125 n=22), H-KELLY-HORA (17h IC=+0.221 n=41 global) y este split. Ademas el tercio temporal reciente (30-jun a 2-jul, ya con filtros activos) esta en IC=+0.057 — el 'declive' de H-CUSTOM-BTC15-TENDENCIA mezclaba historia pre-filtros. CAVEAT: n=26 y encontrado explorando varios splits (riesgo de comparaciones multiples) — la convergencia con las otras 2 señales mitiga pero no elimina; exigir confirmacion forward.
  - _Umbral_: n>=50 y IC>+0.10 en forward
  - _Acción_: Si confirma con n>=50 → candidato live acotado a horas 16-23 UTC (la ventana 15:00-21:30 Madrid ya cubre 14-19:30 UTC, encaja); si ademas H-KELLY-HORA confirma → boost conjunto
  - _Estado_: n=1492 IC=+0.094 PNL=+346.87€ — sin señal clara aún (umbral IC: min=0.1 max=None)
  - _Datos_: n=1492 IC=+0.094 PNL=+346.87€

**⏳ H-CUSTOM-ETH15-BUYNO-PRECIO-ALTO** — ETH#15min BUY_NO con precio_yes>0.55 pierde (NO longshot contra favorito)
  - _Hipótesis_: Detectado 2026-07-02: ult.60 shadow ETH15 BUY_NO — py_mkt~0.5 wr=0.67 PNL=+29.3 (n=49); py_mkt 0.6-0.8 wr 0.33-0 PNL=-5.75 (n=9). Filtro RETURN NONE (no SKIP) aplicado en shadow_predict.py (PY_MKT_MAX_BUY_NO_ETH15=0.55) el mismo dia -- bloquea la GENERACIÓN de la fila, no solo la decisión. Esta hipotesis trackea la zona filtrada: si las ops que HABRIAN caido aqui siguen apareciendo en otras estrategias o el IC forward de la zona se vuelve positivo, revisar el filtro. CAVEAT: n=9, muestra chica — el filtro se aplico por asimetria de riesgo (afecta a dinero live), no por significancia. ⚠️ 05-Ago (fix): la clave del filtro decía 'py_mkt', que NUNCA existió ni en features de UPDOWN_GBM (T_h/delta_ratio_macro/drift_15min/drift_60min/pct_spot_vs_ref/sigma_h) ni como columna top-level de results.csv -- corregida a 'precio_yes_mercado' (columna real). Aun así, con la clave correcta esta hipótesis NUNCA podrá acumular n mientras el filtro RETURN NONE siga activo -- es el mismo patrón 'frozen by design' que H-CUSTOM-LATE15-PHOTO-FINISH (más abajo): la propia protección impide generar los datos necesarios para volver a evaluarla. Para monitorearla de verdad haría falta un logger separado que capture la señal SIN aplicar el filtro (mismo patrón que gate_bucket_propio con data/markets histórico) -- no construido, pendiente decisión.
  - _Umbral_: 20
  - _Acción_: Si IC forward de la zona >0 con n>=20 → retirar filtro; si confirma negativo → considerar extender a BTC/SOL 15min
  - _Estado_: 8/20 ops en el filtro definido (IC actual=-0.040 PNL=-0.55€)
  - _Datos_: n=8 IC=-0.040 PNL=-0.55€
  - _Bloqueante_: FILTRO_YA_IMPLEMENTADO: PY_MKT_MAX_BUY_NO_ETH15=0.55 en shadow_predict.py hace RETURN NONE (bloquea generación, no solo decisión) -- nunca podrá acumular n mientras siga activo. Haría falta un logger separado sin el filtro para monitorear de verdad (no construido, 26-Ago)

**〰️ H-PRECIO-YES-BARATO** — BUY_YES con precio de mercado 0.30-0.40 — mercado infravalora YES
  - _Hipótesis_: Detectado 2026-07-03 en benchmark de calibración del mercado (7d, estrategias GBM): en el bucket precio_yes_mercado [0.3-0.4) la frecuencia real de YES fue 0.45 vs 0.35 implícito (+0.10, n=38). Posible sesgo favorito-longshot suave en binarios de 15min (complemento del LONGSHOT ya activo para BUY_NO con py<0.20). Si se confirma, BUY_YES comprado en esa banda lleva viento de cola estructural del propio mercado, independiente del modelo.
  - _Umbral_: n≥40 y IC>+0.08
  - _Acción_: Si IC>+0.08 con n≥40 → kelly_boost ×1.1 para BUY_YES con precio_yes_mercado en [0.30,0.40), simétrico al longshot BUY_NO existente
  - _Estado_: n=52826 IC=-0.136 PNL=+3534.88€ — sin señal clara aún (umbral IC: min=0.08 max=None)
  - _Datos_: n=52826 IC=-0.136 PNL=+3534.88€

**⏳ H-CUSTOM-LATE15-PHOTO-FINISH** — GBM_LATE_15M photo finish — entrar pegado al strike es moneda al aire cobrada como favorito
  - _Hipótesis_: Detectado 2026-07-05 validando contra nuestros datos la única idea aprovechable de un artículo-anuncio de copy-bot: GBM_LATE_15M con |drift_ventana_pct|<0.02 tenía IC=-0.145 n=181 (win 35%, -9.70€), estable en ambas mitades temporales (-0.163/-0.127), monótono con la distancia (0.02-0.05: IC=+0.061; ≥0.05: IC=+0.14..0.19) y consistente en crudo y normalizado por sigma (|d_gbm|<0.1 IC=-0.081 n=244). BTC (IC=-0.163 n=90) y ETH (-0.130 n=79) concentraban el daño; SOL/XRP apenas entran en esa zona. Mecanismo: sin distancia real al strike el resultado es ~50/50 pero py_entrada ya cobra favorito. Filtro GBM_LATE_DRIFT_VENT_MIN_PCT=0.02 aplicado en shadow_predict el 2026-07-05. Esta hipótesis trackea la zona filtrada: si vuelven a aparecer ops aquí, el filtro se ha roto.
  - _Umbral_: 200
  - _Acción_: Si aparecen ops nuevas en la zona → el filtro está roto, revisar shadow_predict. Si el buffer [0.02,0.05) se vuelve negativo con n≥60 forward → subir el corte a 0.05.
  - _Estado_: 0/200 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)
  - _Bloqueante_: FILTRO_YA_IMPLEMENTADO: GBM_LATE_DRIFT_VENT_MIN_PCT=0.02 aplicado en shadow_predict.py desde 2026-07-05 -- bloquea la generación de la zona que esta hipótesis mide. Se mantiene como vigilancia pasiva (si vuelven a aparecer ops en la zona, el filtro se rompió), no como 'acumulando' (26-Ago)

**⏳ H-CUSTOM-PHOTO-FINISH-SNIPER** — Photo finish sniper — comprar el lado rezagado a 1-3c en los últimos segundos (estilo egig)
  - _Hipótesis_: 2026-07-05: wallet 'egig' verificada on-chain (leaderboard oficial +$41k all-time; flujo 23h: -$729 compras / +$2,140 redeems). Forense de 497 trades: compra a 1-3c (mediana 2c) el lado rezagado a mediana 2s del cierre, exclusivamente en photo finishes (dist spot-strike mediana 0.027%). Mecanismo: el mercado cobra los finales de foto como decididos cuando son ~moneda al aire — es el espejo del filtro photo finish que aplicamos a GBM_LATE el mismo día. Win rate implícito ~6% con breakeven 2% (~3x por ticket). photo_finish_logger.py (screen pfinish) acumula dataset en data/shadow/photo_finish_YYYY-MM-DD.csv: libro del lado rezagado a T-10s + outcome oficial vía outcomePrices. CAVEATS a medir: profundidad real del ask a 1-3c (egig compite por asks rancios), frecuencia del setup, y que nuestro T-10s no es su T-2s.
  - _Umbral_: 200
  - _Acción_: Si EV>2x sostenido con n≥200 → proponer watcher de ejecución dedicado (decisión de Javi: toca dinero real y requiere loop sub-5s). Si win rate ≈ ask (mercado calibrado también aquí) → archivar.
  - _Estado_: 0/200 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)
  - _Bloqueante_: REFUTADA_28JUL_TRACKING_SEPARADO: ya evaluada a mano 28-Jul con data/shadow/photo_finish_YYYY-MM-DD.csv directo (ver CLAUDE.md punto 13 protocolo arranque / memoria hipotesis_auto.md) -- este filtro genérico busca strategy='PHOTO_FINISH_SNIPER' en results.csv, pero photo_finish_logger.py escribe a un CSV propio con schema distinto y JAMÁS escribe ahí, así que n=0 estructuralmente para siempre por este motor. No repetir la evaluación por aquí; si se reabre, hacerlo contra el CSV propio como el 28-Jul.

**〰️ H-CUSTOM-LATE15-BTC-BUYNO-COINFLIP** — GBM_LATE_15M BTC#BUY_NO es moneda al aire — candidata a quitar del motor estrella
  - _Hipótesis_: Detectado 2026-07-06 desglosando la estrategia que carga el bankroll shadow (GBM_LATE_15M, +364€): por par×dirección, BTC#BUY_NO es la única tupla sin edge — 90/182 (49.5%) PNL=+8.92€, prácticamente coinflip, arrastrando a la baja el IC medio del subtipo. Contraste con las estrellas del mismo motor: SOL#BUY_NO 66.1% (+86.70€), XRP#BUY_YES 67.4% (+80.35€), SOL#BUY_YES 64.4% (+77.08€). ETH#BUY_NO (53.6%) es débil pero positivo; BTC#BUY_YES (57.8%) sí funciona. Hipótesis: el edge de entrada tardía en 15min es fuerte en SOL/XRP, medio en ETH/BTC alcista, y NULO en BTC bajista (BTC es el par más eficiente/arbitrado). Quitar BTC#BUY_NO sube el IC del subtipo sin perder PNL real. NO afecta live (la whitelist live es SOL/XRP BUY_NO + ETH BUY_YES, BTC no está).
  - _Umbral_: n≥150 y IC<+0.03 (n=182 ya disponible al crearla)
  - _Acción_: Si IC<+0.03 con n≥150 → filtro causal skip GBM_LATE_15M BTC#BUY_NO en shadow_predict (deja de diluir el subtipo). Si IC sube >+0.08 → mantener.
  - _Estado_: n=5802 IC=+0.137 PNL=+4111.24€ — sin señal clara aún (umbral IC: min=None max=0.03)
  - _Datos_: n=5802 IC=+0.137 PNL=+4111.24€

**⏳ H-CUSTOM-BUYYES15-SOLO-TARDIO** — UPDOWN_GBM BUY_YES #15min solo tardío (T_h<0.2) — gate forward hacia live
  - _Hipótesis_: Implementado 2026-07-06 (BUY_YES_15M_TH_MAX=0.2 en shadow_predict): BUY_YES #15min solo se permite en zona tardía. Motivo medido: temprana IC=-0.062 n=404 PNL=-46.2€ vs tardía IC=+0.123 n=51 — el sesgo retail 'Up' infla el YES al inicio de la ventana y se disuelve cerca del cierre (mismo mecanismo que GBM_LATE_15M BUY_YES +0.119 n=672, y coherente con H-CUSTOM-GBM-BUYYES-GLOBAL-MALO y H-CUSTOM-LATE-ENTRY-15MIN). El skip temprano deja el mercado sin predecir y el loop lo re-evalúa → la entrada tardía es deliberada, no accidental. CAVEAT: el n=51 tardío es retrospectivo y multi-par; esta hipótesis mide el FORWARD post-implementación con la barra live (n≥40 IC≥0.08). No proponer live sin además comprobar solapamiento con GBM_LATE_15M (misma ventana/mercados → correlación, techo 2 posiciones misma dirección).
  - _Umbral_: 40
  - _Acción_: Si confirma forward con n≥40 IC≥0.08 → discutir whitelist live SOLO si aporta algo que GBM_LATE_15M no cubre (franja T_h u ocasiones distintas); si IC<0 con n≥40 → cerrar BUY_YES #15min por completo (culmina H-CUSTOM-BUYYES-15MIN-POSTFILTRO).
  - _Estado_: 0/40 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**〰️ H-CUSTOM-GBM-04H-ASIA** — UPDOWN_GBM 04h-05h UTC — media sesión asiática, ¿mejor franja nocturna?
  - _Hipótesis_: Detectado 2026-07-06 al evaluar si la apertura china (01:30 UTC) merece ventana: la apertura en sí es NEGATIVA (01h IC=0.000, 02h IC=-0.066 — mismo mecanismo que los opens US 9/10/18h: flujo informado rompe el GBM), pero la media sesión asiática 04h-05h UTC es la mejor franja nocturna sin ventana: UPDOWN_GBM+GBM_LATE 04h IC=+0.112 n=96, 05h IC=+0.067 n=125, +63€. Mecanismo: mercado tranquilo, sigma baja — coherente con el patrón causal sigma_h<0.0084→IC=+0.125 confirmado el mismo día. CAVEATS: (1) mejor-de-9-horas mirado a posteriori — sesgo de selección, por eso barra n≥40 forward; (2) el shadow no mide fill-ability y a las 04h UTC los libros pueden estar vacíos — medir profundidad con libro_snapshots (motivo fuera_ventana, 24/7) antes de proponer ventana live 06:00-07:00 Madrid. Ver gemela H-CUSTOM-LATE-04H-ASIA. BASELINE 2026-07-06: n=62 IC=-0.016 — en UPDOWN_GBM la franja es PLANA (el edge agregado que motivó la hipótesis era de GBM_LATE); umbral_n=102 para que la evaluación sea forward (+40 sobre baseline).
  - _Umbral_: n≥102 (baseline 62 + 40 forward) y IC>+0.08
  - _Acción_: Si confirma IC≥0.08 n≥40 forward Y la profundidad de libro a 04-05h es viable → proponer a Javi ventana live 06:00-07:00 Madrid (decisión suya, dinero real). Si IC<0 con n≥40 → archivar y no volver a mirar horas sueltas sin mecanismo.
  - _Estado_: n=14169 IC=+0.057 PNL=+1251.79€ — sin señal clara aún (umbral IC: min=0.08 max=None)
  - _Datos_: n=14169 IC=+0.057 PNL=+1251.79€

**🟡 H-CUSTOM-LATE-04H-ASIA** — GBM_LATE_15M 04h-05h UTC — media sesión asiática (gemela de GBM-04H-ASIA)
  - _Hipótesis_: Gemela de H-CUSTOM-GBM-04H-ASIA para la estrategia live principal (GBM_LATE_15M). El tracker no soporta dos strategy_prefix en un filtro — mismas horas, misma barra, misma acción. Se evalúan por separado y solo se propone ventana si AMBAS confirman o la que confirme tiene n≥40 propio. BASELINE 2026-07-06: n=112 IC=+0.123 PNL=+40.09€ — retrospectivo ya positivo, pero es el mismo dato que generó la hipótesis (sesgo de selección). umbral_n=152 exige 40 resoluciones forward antes de confirmar. El edge 04-05h es de GBM_LATE, no de UPDOWN_GBM (ver gemela: plana).
  - _Umbral_: n≥152 (baseline 112 + 40 forward) y IC>+0.08
  - _Acción_: Ver H-CUSTOM-GBM-04H-ASIA — misma decisión conjunta.
  - _Estado_: SEÑAL POSITIVA confirmada: IC=+0.104 > 0.08 con n=5913 PNL=+3400.19€
  - _Datos_: n=5913 IC=+0.104 PNL=+3400.19€

**⏳ H-CUSTOM-UPDOWNGBM-BTC15-TARDIO** — UPDOWN_GBM BTC#15min BUY_YES tardío (T_h<0.2) — lane nueva, no cubierta por GBM_LATE_15M
  - _Hipótesis_: Detectado 2026-07-09 al recalcular el checklist del item 13 (el análisis previo de esa misma sesión, n=510 IC=-0.0195, estaba mal filtrado — mezclaba entrada temprana+tardía; el filtro T_h<0.2 real da n=120 IC=+0.164 agregado, coincidiendo con H-CUSTOM-BUYYES15-SOLO-TARDIO). Aislando BTC: n=49 IC=+0.225 hit 73.5% PNL=+16.68€. BTC no está en pares_permitidos_live en ninguna tupla hoy (GBM_LATE_15M live es solo SOL/XRP/ETH BUY_YES), así que no hay riesgo de duplicar posición real. Comprobado solapamiento con GBM_LATE_15M (misma ventana/mercado): de los 49, 23 son mercados donde GBM_LATE_15M no dispara nada (IC=+0.260 ahí, el edge no depende de colarse en mercados ya cubiertos) y 26 solapan con un BTC BUY_YES de GBM_LATE_15M que existe en shadow pero no está whitelisted (IC=+0.179 en ese subconjunto). CAVEAT: n=49 es un recorte por-par posterior al hallazgo agregado (multiple comparisons) — por eso el umbral aquí es más exigente que el estándar (n≥80, no 40). CAVEAT 2: cero datos de fill-ability — libro_snapshots solo captura tuplas ya en pares_permitidos_live, y esta nunca lo estuvo (12 filas UPDOWN_GBM en todo el histórico, ninguna BTC#15min#BUY_YES). No proponer whitelist sin eso, ver tarea de instrumentación en dev.
  - _Umbral_: 80
  - _Acción_: Si confirma con n≥80 IC≥0.08 Y hay datos de fill-ability viables (pendiente instrumentar) → proponer a Javi añadir UPDOWN_GBM#BTC#15min#BUY_YES a pares_permitidos_live con stake mínimo (dinero real, decisión suya). Si IC cae <0.05 con n≥80 → archivar, era ruido del recorte por-par.
  - _Estado_: 0/80 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**🔴 H-CUSTOM-GBMLATE-PYBAJO-LONGSHOT** — GBM_LATE_15M BUY_YES con prob_yes_modelo<0.53 — mismo sesgo favorito-longshot que el resto del sistema. IMPLEMENTADO 21-Jul
  - _Hipótesis_: Detectado 2026-07-09 buscando por qué correlacionan las pérdidas en la misma ventana (no se encontró causa cruzada limpia — ver H-CUSTOM-GBMLATE-ANCHURA-MERCADO — pero apareció esto por otra vía). Deciles de prob_yes_modelo en GBM_LATE_15M BUY_YES (n=1257, 4 pares): relación MONÓTONA fuerte (decil1 hit 28.8% IC=-0.209 → decil10 hit 81.0% IC=+0.305), el modelo SÍ está bien calibrado en general. Pero por debajo de ≈0.53 el signo es negativo y consistente en los 4 pares (BTC IC=-0.185, ETH -0.171, SOL -0.153, XRP -0.015), n=249, PNL=-32.89€, y EMPEORANDO con el tiempo (1ª mitad IC=-0.095, 2ª mitad IC=-0.209) — no es un efecto que se esté corrigiendo solo. Comprobado el mecanismo: precio_yes_mercado medio en esta zona es 0.35 (min 0.105), el 76% por debajo de 0.45 — es comprar un YES que el propio mercado ya trata de longshot, y GBM_LATE dispara solo porque su estimación (aun siendo <0.53) queda por encima del precio aún más barato del mercado (edge técnico +0.10 de media). Es el MISMO sesgo favorito-longshot que el sistema ya filtra en otros sitios (H-CUSTOM-BUYNO-LONGSHOT-15MIN, PY_MKT_MAX_BUY_NO_ETH15). CAVEAT histórico (ya resuelto, ver ACTUALIZACIÓN 21-Jul): en LIVE (dinero real) la misma zona daba +14.03€ en n=27 — no confirmaba el signo negativo. Cruzado con H-CUSTOM-GBMLATE-ANCHURA-MERCADO (n=802, 05-09jul): esta señal (prob_yes_modelo) es la DOMINANTE — con conviccion sana (>=0.53) la anchura baja no hunde el resultado (sigue en +41.81€); con conviccion baja Y anchura baja juntas es la peor celda (n=86, hit 24.4%, IC=-0.250, PNL=-29.63€); con solo conviccion baja (anchura ok) ya es negativo por sí solo (n=37, IC=-0.090). Tratar como filtro PRIMARIO, la anchura como agravante secundario. ACTUALIZACIÓN 21-Jul (gate cruzado 11-Jul por vigia_pybajo.py, n=290 IC=-0.154; refrescado hoy n=520 IC=-0.190 PNL=-82.41€, reforzado no diluido): filtro IMPLEMENTADO en shadow_predict.py::main() (GBM_LATE_PYBAJO_LONGSHOT_MIN=0.53, aprobado Javi), tras /code-review que exigió el test de permutación que faltaba. Test corrido (analisis_shuffle_pybajo_longshot_21jul.py, reusa sp._shuffle_pvalue): zona baja n=524 hit=30.7% IC=-0.1920 PNL=-87.63€, shuffle p=0.0000/20000 (cola baja) — sobrevive holgadamente, NO es ruido de partición. Split temporal 1ª/2ª mitad ambas negativas y empeorando (-0.159→-0.223), consistente. El caveat live QUEDA RESUELTO: recalculado con metodología del shuffle sobre n=21 trades reales en la zona (join trades.csv↔predictions por market_id), IC=-0.0217, shuffle p=0.4944 — el antiguo +14.03€/n=27 era ruido de muestra pequeña, no una señal real contraria; no hay contradicción entre shadow y live, solo falta de potencia estadística en live. Vigilar forward n del bucket filtrado (ahora congelado, no seguirá creciendo salvo que se reactive) por si el mecanismo cambia.
  - _Umbral_: n≥289 (baseline 249 + 40 forward) e IC<-0.10 en las 4 monedas conjuntas para confirmar — CUMPLIDO, ver ACTUALIZACIÓN 21-Jul
  - _Acción_: IMPLEMENTADO 21-Jul: filtro causal decision==BUY_YES + prob_yes_modelo<0.53 → skip en GBM_LATE_15M, activo en shadow_predict.py (afecta a GBM_LATE_15M#ETH#15min#BUY_YES, live hoy). Validado con shuffle test (p=0.0000, n=524) tras el gap de rigor detectado en /code-review — ya no queda ninguna condición pendiente para archivar.
  - _Estado_: SEÑAL NEGATIVA confirmada: IC=-0.215 < -0.1 con n=5929 PNL=-418.55€
  - _Datos_: n=5929 IC=-0.215 PNL=-418.55€

**⏳ H-CUSTOM-GBMLATE-ANCHURA-MERCADO** — GBM_LATE_15M BUY_YES — anchura de mercado (retorno concurrente de los otros 3 majors) como modificador secundario
  - _Hipótesis_: Detectado 2026-07-09 buscando explicar por qué varias pérdidas de la racha=4 comparten ventana de 15min. Con precios reales (05-09jul, ~20k muestras BTC) se calculó el retorno concurrente de los OTROS 3 majors desde el inicio de la ventana hasta el momento exacto de la decisión (sin fuga de datos, nunca el precio de cierre) y se cruzó con resultados reales de GBM_LATE_15M BUY_YES: n=802, magnitud media de los otros 3 en deciles limpios y monótonos (decil1 IC=-0.146 hit 35% → decil6-9 IC≈+0.20/+0.29 hit 70-80%). NO es redundante con drift_ventana_pct propio del par (correlación solo 0.26); controlando por el drift propio, la anchura sigue añadiendo información (dentro de drift propio>=0, que es el 90% de los casos: IC=0.127 si anchura baja vs IC=0.211 si anchura alta). Funciona en espejo para BUY_NO (shadow, n=685, anchura negativa 0/3→3/3: hit 47.4%→70.3%). CAVEAT importante: NO explica los clusters concretos de racha=4 en vivo — 6 de los 8 eventos históricos tienen anchura ALTA en al menos 2 de las 4 pérdidas (ver notas de sesión 09-Jul), y el backtest directo sobre trades.csv real (n=105-116) es inconcluso/contradictorio (gate anchura>=3 empeora el PnL real, -2.11€ vs +32.32€ sin filtro — probablemente confusión por mezcla de pares en una muestra pequeña, SOL domina ese bucket y SOL es el par MENOS sensible a esta señal: IC 0.132→0.143 apenas cambia, vs ETH 0.038→0.192). Tratar como MODIFICADOR del filtro primario H-CUSTOM-GBMLATE-PYBAJO-LONGSHOT, no como filtro independiente — ver esa hipótesis para la tabla cruzada. Feature `mercado_anchura_pct` añadida 2026-07-09 en shadow_predict.py (_s_gbm_late), puro logging, no cambia ninguna decisión — empieza a acumular desde cero en predicciones nuevas. ACTUALIZACIÓN 12-Jul (desagregación por activo, n fresco): BTC n=35 ic=+0.392 z=+4.90, ETH n=32 ic=+0.353 z=+4.24, XRP n=31 ic=+0.288 z=+3.41 -- los 3 MUY fuertes y consistentes. SOL sigue siendo el único débil (n=30 ic=+0.094 z=+1.10), confirma el caveat ya escrito arriba (SOL insensible). Con XRP incluido, el patrón deja de ser '3 activos + SOL raro' para ser una regla casi universal salvo SOL -- candidato fuerte para boost Kelly restringido a BTC/ETH/XRP (excluir SOL explícitamente) en vez de aplicar a las 4 monedas por igual.
  - _Umbral_: 100
  - _Acción_: Si confirma con n≥100 IC≥0.20 → boost Kelly cuando mercado_anchura_pct≥0.056 Y prob_yes_modelo≥0.53 (la celda 'doble buena', hit 72.7% retrospectivo). No usar como filtro solo — ver CAVEAT de los clusters de racha en la descripción, y el análisis por-par (SOL insensible) antes de aplicar a las 4 monedas por igual.
  - _Estado_: 0/100 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**⏳ H-CUSTOM-OF5M-SMARTMONEY-CONTRARIO** — ORDER_FLOW_5M SOL BUY_NO — smart money EN CONTRA del flujo CEX, no a favor, predice mejor
  - _Hipótesis_: Detectado 11-Jul revisando el backlog quant-desk (reencuadre de ORDER_FLOW_5M). ORDER_FLOW_5M solo dispara BUY_NO (presión vendedora en Binance). Split retrospectivo SOL#5min por smart_money_consensus (ya logueado, nunca cruzado con esta estrategia): cuando el consenso on-chain es BAJISTA (smart_money_consensus<0, 'confirma' la señal CEX) el hit cae a 47.1% (ic_bayes=-0.026, n=17); cuando el consenso es ALCISTA/neutro (smart_money_consensus>=0, CONTRARIO a la señal CEX) el hit sube a 65.0% (ic_bayes=+0.136, n=20, pnl/trade+0.294). Contraintuitivo: la 'confirmación' de dos fuentes empeora, la divergencia mejora. Hipótesis mecánica: el flujo de Binance ya captura la información rápida de 5min; smart money on-chain se mueve más lento (posiciones ya tomadas), así que cuando coincide con el flujo CEX puede ser la MISMA información ya vista dos veces sin dar nada nuevo (o incluso momentum ya agotado), mientras que la divergencia indica que el flujo CEX es el que se está moviendo AHORA sobre información fresca que smart money aún no reflejó. Distinto del cierre 08-Jul del consenso poblacional plano (n=2494, ruido puro) — aquello era agregado sobre TODAS las estrategias; esto es específico del mecanismo de ORDER_FLOW_5M. n=17/20 insuficiente para concluir (regla del proyecto n≥15 es el mínimo absoluto, no un veredicto) — vigilar forward.
  - _Umbral_: 40
  - _Acción_: Si confirma con n≥40 e ic_bayes contrario≥+0.08 (con alineado claramente peor) → boost Kelly en ORDER_FLOW_5M BUY_NO cuando smart_money_consensus>=0; considerar filtro/veto cuando smart_money_consensus<0 y muy negativo (posible señal 'ya vista', sin ventaja).
  - _Estado_: 0/40 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**⏳ H-CUSTOM-ETH15-SIGMA-ACCEL** — GBM_LATE_15M ETH — vol acelerando (EWMA10>flat) mejora la señal
  - _Hipótesis_: 12-Jul: sigma_ewma_delta_pct = (sigma_h_ewma10-sigma_h)/sigma_h. Verificado ad-hoc n=47: cuando la vol reciente (EWMA half-life 10min) supera la ventana plana, hit sube de 59.5% (agregado ETH) a 66.0%, ic_bayes=+0.153. Efecto NO uniforme entre activos (ver hermanas BTC/XRP) -- desagregar por activo es obligatorio, el agregado GBM_LATE_15M diluye esto a ruido.
  - _Umbral_: 40
  - _Acción_: Si confirma con n>=40 -> proponer kelly_boost condicionado a sigma_ewma_delta_pct>=0 en ETH#15min
  - _Estado_: 0/40 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**⏳ H-CUSTOM-BTC15-SIGMA-ACCEL** — GBM_LATE_15M BTC — vol acelerando (EWMA10>flat) mejora la señal
  - _Hipótesis_: 12-Jul: mismo mecanismo que ETH (ver H-CUSTOM-ETH15-SIGMA-ACCEL). Verificado ad-hoc n=35: hit sube de 63.6% (agregado BTC) a 68.6%, ic_bayes=+0.176.
  - _Umbral_: 40
  - _Acción_: Si confirma con n>=40 -> proponer kelly_boost condicionado a sigma_ewma_delta_pct>=0 en BTC#15min
  - _Estado_: 0/40 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**⏳ H-CUSTOM-XRP15-SIGMA-DECEL** — GBM_LATE_15M XRP — vol DESacelerando (EWMA10<=flat) mejora la señal (signo opuesto a ETH/BTC)
  - _Hipótesis_: 12-Jul: XRP muestra el signo CONTRARIO a ETH/BTC -- cuando la vol reciente cae por debajo de la ventana plana, hit sube de 63.9% (agregado XRP) a 68.8%, ic_bayes=+0.180 (n=48). Cuando acelera, hit CAE a 57.1%. Confirma que este feature no puede tratarse con un umbral global -- cada activo necesita su propio signo. REFUTADA 13-Jul: recalculado con n=61 (más del doble del n original) usando el mismo método riguroso (percentiles + permutación 20k) que confirmó BTC/SOL/ETH -- el signo se INVIRTIÓ: decel (sigma<0) da IC=-0.065 n=21 (malo), accel (sigma>=0) da IC=+0.071 n=40 (bueno). XRP en realidad tiene el MISMO signo que BTC/ETH (sigma alto=bueno), solo que más débil -- coherente con el patrón ganador ya auto-descubierto por postmortem (sigma_ewma_delta_pct>5.563, ic_patron=+0.20 n=18, mismo signo). El hallazgo ad-hoc del 12-Jul con n=48 no replicó con más datos -- probable ruido de una muestra menor/distinta. Ver idea_estrategia_mercado_bajista... no, ver project_sigma_filtro_sol_xrp_no_promociona_13jul (memoria) para el detalle completo.
  - _Umbral_: 40
  - _Acción_: REFUTADA -- no implementar kelly_boost por sigma<0 en XRP. El signo correcto es el opuesto (sigma alto=bueno), ya cubierto por el patron_ganador automático de postmortem sobre GBM_LATE_15M#XRP#15min -- no hace falta ninguna acción manual adicional.
  - _Estado_: 0/40 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**⏳ H-CUSTOM-SMARTMONEY-FAVORITO-SOL** — FAVORITO_CONFIRMADO SOL — alineado con smart_money_consensus bate ir en contra (REABRE hallazgo cerrado 08-Jul)
  - _Hipótesis_: 12-Jul: el cierre 08-Jul (n=2494, sin desagregar por estrategia/activo) encontro ruido puro. Desagregando por estrategia+activo (mecanismo nuevo): FAVORITO_CONFIRMADO#SOL alineado con smart_money_consensus (|consenso|>0.1, n_wallets>=3) hit=78.4% (n=37) vs contrario hit=52.4% (n=42), z=+2.41. GBM_LATE_15M tambien muestra el mismo signo en BTC/ETH/XRP (z=0.86-1.61, mas debil) pero SOL plano ahi -- inconsistencia entre estrategias que hay que entender antes de actuar.
  - _Umbral_: 40
  - _Acción_: Si confirma con n>=40 y z>=2 -> considerar boost condicionado a alineacion con smart_money_consensus en FAVORITO_CONFIRMADO#SOL
  - _Estado_: 0/40 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**⏳ H-CUSTOM-FAVORITO-SOL-ALTACONVICCION** — FAVORITO_CONFIRMADO SOL BUY_YES alta conviccion (py_entrada alto) — UNICO caso positivo en fill-ability de hoy
  - _Hipótesis_: 12-Jul: auditoria de fill-ability de las 8 candidatas encontro las 8 negativas en agregado. Pero desagregando FAVORITO_CONFIRMADO por activo (mecanismo nuevo, no mirado hasta hoy): SOL#BUY_YES con py_entrada>=0.665-0.695 da pnl/trade POSITIVO en el subconjunto fillable real (+0.12 a +0.41 EUR/trade, n=6-17 segun el corte exacto) -- unico resultado positivo de toda la auditoria de candidatas. n todavia bajo, necesita mas dato antes de proponer nada.
  - _Umbral_: 40
  - _Acción_: Seguir acumulando snapshots candidato_evaluacion para SOL#15min#BUY_YES en FAVORITO_CONFIRMADO; re-evaluar fill-ability con n>=40 antes de proponer whitelist
  - _Estado_: 0/40 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**〰️ H-CUSTOM-GBM18H-XRP-EXCEPCION** — UPDOWN_GBM XRP a las 18h UTC -- puede estar mal incluida en el blacklist horario global
  - _Hipótesis_: 12-Jul: gbm_blacklist_hours_auto=[9,10,18] bloquea GBM en las 4 monedas a las 18h. Desagregando por activo (h9/h10 no tienen dato retrospectivo -- el propio blacklist impide que se genere): BTC ic=-0.140 (n=48), ETH ic=-0.136 (n=42), SOL ic=-0.167 (n=22) consistentes con el bloqueo, pero XRP ic=+0.100 (n=23) -- signo OPUESTO. El bloqueo agregado puede estar sobre-bloqueando XRP especificamente.
  - _Umbral_: n>=40 y IC>0.08
  - _Acción_: Si confirma con n>=40 IC>0.08 -> considerar excepcion de XRP en gbm_blacklist_hours_auto para la hora 18 (shadow puro, UPDOWN_GBM no esta live)
  - _Estado_: n=142 IC=+0.069 PNL=+21.45€ — sin señal clara aún (umbral IC: min=0.08 max=None)
  - _Datos_: n=142 IC=+0.069 PNL=+21.45€

**🔶 H-CUSTOM-LEADLAG-XRP-BUYNO** — LEADLAG_BTC_XRP_15M -- la señal se concentra en BUY_NO, BUY_YES está plano
  - _Hipótesis_: 12-Jul: revisando dead/tracking ideas por petición Javi. El tracker agregado (activa=True, ic_bayes=+0.1154 n=63) ya cruza el umbral histórico de gate n>=40 IC>=0.08, pero mezclaba direcciones. Desagregado: BUY_NO hit=71.9% n=32 z=+2.47 (fuerte); BUY_YES hit=51.6% n=31 z=+0.18 (plano, sin señal). Coherente con el hallazgo offline previo (idea_leadlag_btc_xrp_revive_parcial: BTC-momentum-fills predice BTC->XRP estable en split-half, mecanismo distinto del spot-drift ya refutado). No confirmado a nivel BH-FDR (K=223, z individual no llega a 2.677), pero es la única sub-hipotesis de LEADLAG con dirección consistente con el hallazgo offline. Shadow puro, LEADLAG no esta en pares_permitidos_live ni candidatos_evaluacion_live -- cero riesgo, cero dato de fill-ability todavia.
  - _Umbral_: n>=40 y IC>0.08 (en BUY_NO especificamente, no agregado)
  - _Acción_: Si BUY_NO confirma n>=40 IC>=0.08 sostenido -> considerar instrumentar fill-ability (candidatos_evaluacion_live) antes de cualquier propuesta de whitelist, dado el patron ya conocido de selección adversa en BUY_NO
  - _Estado_: SEÑAL POSITIVA en XRP (IC=+0.098 n=2769) pero sin cruzar ≥2 pares más — sin otros pares con datos
  - _Datos_: n=2769 IC=+0.098 PNL=+548.33€

**⏳ H-CUSTOM-ETH15-BUYNO-TARDIO** — UPDOWN_GBM ETH#15min BUY_NO tardío (T_h<0.2) -- edge fuerte no capturado por el aprendizaje causal automático
  - _Hipótesis_: 12-Jul: desagregando por (activo, dirección) la hipótesis agregada H-CUSTOM-LATE-ENTRY-15MIN (T_h<0.2, sin filtro de dirección, n=261 ic+0.173 agregado). Split por dirección: BTC BUY_YES n=81 ic=+0.235 z=+4.33 (fuerte, coincide con el mecanismo ya conocido/implementado en GBM_LATE_15M#BTC BUY_YES); BTC BUY_NO n=12 z=+0.58 (débil, n insuficiente). ETH BUY_YES n=102 ic=+0.144 z=+2.97 (fuerte); **ETH BUY_NO n=38 ic=+0.250 z=+3.24 -- tan fuerte como el BUY_YES, y NUNCA se había mirado por separado**. Verificado contra strategy_params.json: UPDOWN_GBM#ETH#15min tiene ic_BUY_NO agregado=+0.038 (n=249, sin filtro T_h) -- el aprendizaje causal automático (FEATURE_RULES) no ha encontrado todavía este corte T_h<0.2 específico pese a tener la feature T_h en su base. UPDOWN_GBM no está en pares_permitidos_live en ninguna tupla BUY_NO -- shadow puro, cero riesgo. Casi cruza el gate estándar (n=38 de 40).
  - _Umbral_: 40
  - _Acción_: Si confirma con n>=40 (2 resoluciones más) -> vigilar si el postmortem automático lo descubre solo vía FEATURE_RULES; si no, considerar patrón manual. Dado que BUY_NO ya tiene selección adversa conocida en otras estrategias (GBM_LATE_15M), NO proponer para whitelist sin antes medir fill-ability (candidatos_evaluacion_live) -- mismo patrón de cautela que el resto de hallazgos BUY_NO de esta sesión.
  - _Estado_: 0/40 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**🔶 H-CUSTOM-WEEKLY-SOL-BUYNO-PRECIO-ALTO** — WEEKLY_PRICE SOL BUY_NO -- edge fuerte concentrado en precio alto (py>=0.45), posible pero sin fill-ability medida
  - _Hipótesis_: 06-Ago: hallazgo al minar gate_bucket_propio.json tras extender su cobertura a TODA estrategia en shadow (antes WEEKLY_PRICE era invisible para este mecanismo -- su formato de 3 segmentos, sin marco, no lo soportaba el parseo original). WEEKLY_PRICE#SOL#BUY_NO ya tenia IC agregado fuerte (ic_bayes=0.3605 global, ic_BUY_NO=0.4159 n=224, strategy_params.json) pero JAMAS se habia desagregado por precio. Al hacerlo: el edge NO es uniforme -- buckets bajos [0.20,0.25)/[0.40,0.45) dan pnl/trade positivo pero modesto (+0.459/+0.445, marcados malo_confirmado por quedar muy por debajo del resto, shuffle p=0.000/0.001) mientras [0.45,0.50) (n=133, el bucket mas grande) da pnl/trade +1.249 y [0.50,0.55) (n=19, gate riguroso completo: shuffle p=0.000, split-half consistente ambas mitades) da +1.878, veredicto bueno_confirmado. CAVEAT SERIO -- bucket 0.45 (n=133, el de mas peso) NO pasa split-half: primera mitad diff=-0.006 (nula), segunda mitad diff=+1.123 -- el edge podria ser reciente/emergente, no necesariamente estructural, sin mas n no se puede afirmar que sea estable. CAVEAT MAS SERIO -- WEEKLY_PRICE NUNCA ha estado en pares_permitidos_live ni ha pasado por el camino de ejecucion real: las 429 filas en libro_snapshots.csv son TODAS motivo=candidato_evaluacion (solo observacion de libro), CERO intentos de fill real -- fill-ability completamente desconocida. Antes de proponer cualquier promocion hace falta (1) que bucket 0.45 pase split-half con mas n, (2) medir fill-ability real (requiere activarlo primero solo como observador de ejecucion, sin dinero), (3) cruzar contra ballenas (no aplica directo -- mercados semanales de precio, no UP/DOWN, el timing de ballenas de corto plazo no es la fuente natural aqui).
  - _Umbral_: bucket [0.45,0.55) con n>=200 y split-half consistente en ambas mitades antes de considerar promocion
  - _Acción_: Vigilar crecimiento de gate_bucket_propio.json (cron diario) para este par exacto. Si bucket 0.45 pasa split-half con mas n, siguiente paso es medir fill-ability real (instrumentar solo observacion de libro, cero riesgo) antes de cualquier propuesta de whitelist.
  - _Estado_: SEÑAL POSITIVA en SOL (IC=+0.410 n=702) pero sin cruzar ≥2 pares más — sin otros pares con datos
  - _Datos_: n=702 IC=+0.410 PNL=+1021.61€

**〰️ H-CUSTOM-FAVALTACONV-BNB5M-PAYOUT-NEGATIVO** — ALERTA -- FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB#5min#BUY_YES pierde dinero en TODOS los buckets de precio pese a IC positivo
  - _Hipótesis_: 06-Ago: hallazgo al barrer gate_bucket_propio.json completo tras la extension de hoy. strategy_params.json muestra ic_bayes=+0.158 (n=1448, activa=True) -- a primera vista parece una candidata razonable. Desagregado por precio (gate_bucket_propio.json): pnl/trade NEGATIVO en 5 de 6 buckets (0.70:-0.071 bueno_confirmado[relativo, sigue siendo negativo]/0.75:-0.212 malo_confirmado/0.80:-0.263/0.85:-0.506 malo_confirmado/0.90:-0.090), solo 0.95 (n=6, ruido) da +0.025. pnl/trade ponderado por n en TODO el rango = -0.132EUR/trade sobre n=1447. Mismo patron payout-asimetrico ya conocido en el proyecto (hit-rate alto, breakeven=precio de entrada, entra caro 0.70-0.95 -> paga poco cuando gana, pierde el stake completo cuando falla). IC positivo mide correlacion/direccion, NO mide si el payout deja margen -- exactamente el gap que motivo kelly_precio_gate.py en su dia. Esta hipotesis es una ALERTA, no una oportunidad: documentar para que nadie proponga esta tupla a whitelist guiandose solo por el ic_bayes agregado.
  - _Umbral_: NO promocionar sin resolver el payout asimetrico -- ningun n adicional lo arregla si el mecanismo de precio de entrada no cambia
  - _Acción_: Bloqueo informativo -- si alguna sesion futura propone FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB#5min#BUY_YES para pares_permitidos_live, releer esta nota antes de aprobar. No requiere accion de codigo, es memoria del hallazgo.
  - _Estado_: n=22624 IC=+0.175 PNL=-2687.33€ — sin señal clara aún (umbral IC: min=999 max=None)
  - _Datos_: n=22624 IC=+0.175 PNL=-2687.33€

**🟡 H-CUSTOM-GBMLATE15M-SOL-RESCATE-PRECIO** — GBM_LATE_15M#SOL#15min#BUY_YES (pausada 05-Ago) -- posible rescate con filtro py en [0.45,0.55)
  - _Hipótesis_: 06-Ago: hallazgo al barrer gate_bucket_propio.json. GBM_LATE_15M#SOL#15min#BUY_YES fue PAUSADA el 05-Ago por veto sigma_ewma_delta_pct (ver project_veto_sigma_ewma_gbmlate_05ago). Desagregando por precio: bucket [0.50,0.55) tiene n=411, pnl/trade +0.498, gate riguroso COMPLETO (bueno_confirmado, split-half consistente ambas mitades [0.305,0.273]). El bucket vecino [0.45,0.50) (n=356, sin_concluir todavia) tambien da pnl positivo +0.323. Juntos (0.45-0.55) suman n=767, la mayoria del volumen de la tupla. En cambio [0.20,0.25) (n=20) da pnl=-0.866, malo_confirmado -- el problema parece concentrado en precio bajo, no en toda la tupla. HIPOTESIS: restringir la reactivacion a un filtro de precio py en [0.45,0.55) en vez de mantener la pausa total podria rescatar la mayor parte del edge sin el drenaje que motivo la pausa -- pero el veto sigma_ewma que causo la pausa es una dimension DISTINTA (volatilidad reciente, no precio), asi que ambos filtros podrian ser complementarios, no sustitutos. NO proponer reactivacion sin cruzar este hallazgo con el analisis original de sigma_ewma que motivo la pausa. ACTUALIZADO 06-Ago mismo dia, cruce con sigma_ewma pedido por Javi: filtros COMPLEMENTARIOS confirmado, no redundantes. 4 grupos (n con sigma_ewma disponible, n=1169 total, 767 filtrado a py[0.45,0.55)): solo_precio n=348 hit=59.8% pnl=+0.266; solo_sigma n=41 hit=63.4% pnl=+0.322; AMBOS n=92 hit=75.0% pnl=+0.755 (shuffle p=0.0014, split-half CONSISTENTE ambas mitades +0.511/+0.632); ninguno n=226 hit=42.5% pnl=+0.033 (casi breakeven). El filtro combinado casi TRIPLICA el pnl/trade del filtro de precio solo y confirma con rigor completo -- el edge real de esta tupla esta concentrado en la interseccion de ambos filtros, no en cualquiera de los dos por separado. Sigue pendiente medir fill-ability real antes de proponer reactivacion (mismo caveat que siempre).
  - _Umbral_: YA CONFIRMADO con rigor (shuffle p=0.0014, split-half OK, n=92) -- falta fill-ability real antes de proponer reactivacion
  - _Acción_: Investigacion pendiente: cruzar bucket de precio con el estado de sigma_ewma_delta_pct en las mismas filas. Si son independientes, un filtro combinado (precio Y sigma_ewma) podria ser mas preciso que cualquiera de los dos solo.
  - _Estado_: SEÑAL POSITIVA confirmada: IC=+0.226 > 0.1 con n=374 PNL=+256.46€
  - _Datos_: n=374 IC=+0.226 PNL=+256.46€
