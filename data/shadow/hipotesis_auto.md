# Hipótesis automáticas — 2026-12-04 20:46 UTC
_Generado por shadow_postmortem.py sobre 1602531 resoluciones (PNL=+233171.46€)_

## Patrones causales activos

### BALLENAS_CONFIRMADAS_15M
- **FILTRO** `py_entrada` > `0.495` → IC=-0.239 (n=236)

  - _Acción_: SKIP cuando `py_entrada` > 0.495
  - _Potencial_: sin este filtro IC_bueno=+0.111 (n=746)

- **PATRÓN** `py_entrada` > `0.505` → IC=+0.193 (n=1143)

  - _Acción_: Kelly boost +0.96€ cuando `py_entrada` > 0.505 (IC base=+0.123)

- **PATRÓN** `banda_hit_calibrado` > `0.818` → IC=+0.282 (n=360)

  - _Acción_: Kelly boost +1.00€ cuando `banda_hit_calibrado` > 0.818 (IC base=+0.123)

- **PATRÓN** `banda_z` > `8.202` → IC=+0.191 (n=360)

  - _Acción_: Kelly boost +0.95€ cuando `banda_z` > 8.202 (IC base=+0.123)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.128 (n=1088)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.64€ cuando `hora_utc` > 6.0 (IC base=+0.123)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.134 (n=1166)

  - _Acción_: Kelly boost +0.67€ cuando `libro_spread` < 0.01 (IC base=+0.123)

### BALLENAS_CONFIRMADAS_15M#ETH#15min
- **FILTRO** `py_entrada` > `0.495` → IC=-0.280 (n=171)

  - _Acción_: SKIP cuando `py_entrada` > 0.495
  - _Potencial_: sin este filtro IC_bueno=+0.105 (n=576)

- **PATRÓN** `py_entrada` > `0.505` → IC=+0.191 (n=1006)

  - _Acción_: Kelly boost +0.95€ cuando `py_entrada` > 0.505 (IC base=+0.124)

- **PATRÓN** `banda_hit_calibrado` > `0.817` → IC=+0.275 (n=318)

  - _Acción_: Kelly boost +1.00€ cuando `banda_hit_calibrado` > 0.817 (IC base=+0.124)

- **PATRÓN** `banda_z` > `8.273` → IC=+0.193 (n=317)

  - _Acción_: Kelly boost +0.96€ cuando `banda_z` > 8.273 (IC base=+0.124)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.132 (n=960)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.66€ cuando `hora_utc` > 6.0 (IC base=+0.124)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.129 (n=1066)

  - _Acción_: Kelly boost +0.65€ cuando `libro_spread` < 0.01 (IC base=+0.124)

- **PATRÓN** `libro_liquidez` > `5074.5878` → IC=+0.127 (n=430)

  - _Acción_: Kelly boost +0.64€ cuando `libro_liquidez` > 5074.5878 (IC base=+0.124)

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
- **FILTRO** `restante_s_al_confirmar` < `129.65` → IC=-0.219 (n=13217)

  - _Acción_: SKIP cuando `restante_s_al_confirmar` < 129.65
  - _Potencial_: sin este filtro IC_bueno=-0.039 (n=39654)

### BALLENAS_TARDIAS#BNB#5min
- **FILTRO** `restante_s_al_confirmar` < `122.97` → IC=-0.263 (n=1272)

  - _Acción_: SKIP cuando `restante_s_al_confirmar` < 122.97
  - _Potencial_: sin este filtro IC_bueno=-0.066 (n=3816)

### BALLENAS_TARDIAS#BTC#15min
- **PATRÓN** `restante_s_al_confirmar` < `646.42` → IC=+0.125 (n=2683)

  - _Acción_: Kelly boost +0.63€ cuando `restante_s_al_confirmar` < 646.42 (IC base=+0.085)

### BALLENAS_TARDIAS#DOGE#5min
- **FILTRO** `restante_s_al_confirmar` < `114.34` → IC=-0.279 (n=1281)

  - _Acción_: SKIP cuando `restante_s_al_confirmar` < 114.34
  - _Potencial_: sin este filtro IC_bueno=-0.051 (n=3848)

### BALLENAS_TARDIAS#ETH#5min
- **FILTRO** `restante_s_al_confirmar` < `114.58` → IC=-0.173 (n=3876)

  - _Acción_: SKIP cuando `restante_s_al_confirmar` < 114.58
  - _Potencial_: sin este filtro IC_bueno=+0.005 (n=11629)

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
- **PATRÓN** `py_entrada` > `0.68` → IC=+0.206 (n=33021)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.68 (IC base=+0.101)

- **PATRÓN** `libro_liquidez` > `7339.9992` → IC=+0.143 (n=2701)

  - _Acción_: Kelly boost +0.71€ cuando `libro_liquidez` > 7339.9992 (IC base=+0.101)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.128 (n=29836)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.64€ cuando `hora_utc` > 17.0 (IC base=+0.124)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.128 (n=36198)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.64€ cuando `hora_utc` < 7.0 (IC base=+0.124)

- **PATRÓN** `py_entrada` < `0.35` → IC=+0.224 (n=26841)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.35 (IC base=+0.124)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.135 (n=9369)

  - _Acción_: Kelly boost +0.67€ cuando `libro_spread` < 0.01 (IC base=+0.124)

### FAVORITO_CONFIRMADO#BTC#15min
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.174 (n=2299)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.87€ cuando `hora_utc` > 5.0 (IC base=+0.168)

- **PATRÓN** `py_entrada` > `0.755` → IC=+0.358 (n=751)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.755 (IC base=+0.168)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.170 (n=2804)

  - _Acción_: Kelly boost +0.85€ cuando `libro_spread` < 0.01 (IC base=+0.168)

- **PATRÓN** `libro_liquidez` > `16074.9801` → IC=+0.182 (n=730)

  - _Acción_: Kelly boost +0.91€ cuando `libro_liquidez` > 16074.9801 (IC base=+0.168)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.182 (n=2007)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 7.0 (IC base=+0.175)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.177 (n=2247)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.89€ cuando `hora_utc` < 17.0 (IC base=+0.175)

- **PATRÓN** `py_entrada` < `0.265` → IC=+0.328 (n=764)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.265 (IC base=+0.175)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.178 (n=2869)

  - _Acción_: Kelly boost +0.89€ cuando `libro_spread` < 0.01 (IC base=+0.175)

- **PATRÓN** `libro_liquidez` > `15889.5889` → IC=+0.181 (n=742)

  - _Acción_: Kelly boost +0.91€ cuando `libro_liquidez` > 15889.5889 (IC base=+0.175)

### FAVORITO_CONFIRMADO#BTC#60min
- **FILTRO** `py_entrada` < `0.55` → IC=-0.337 (n=96)

  - _Acción_: SKIP cuando `py_entrada` < 0.55
  - _Potencial_: sin este filtro IC_bueno=+0.087 (n=2630)

- **PATRÓN** `py_entrada` > `0.62` → IC=+0.173 (n=692)

  - _Acción_: Kelly boost +0.86€ cuando `py_entrada` > 0.62 (IC base=+0.071)

- **PATRÓN** `libro_liquidez` > `7489.3548` → IC=+0.146 (n=125)

  - _Acción_: Kelly boost +0.73€ cuando `libro_liquidez` > 7489.3548 (IC base=+0.071)

- **PATRÓN** `py_entrada` < `0.45` → IC=+0.126 (n=2415)

  - _Acción_: Kelly boost +0.63€ cuando `py_entrada` < 0.45 (IC base=+0.092)

### FAVORITO_CONFIRMADO#ETH#15min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.009 (n=171)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.171 (n=6005)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.85€ cuando `hora_utc` > 6.0 (IC base=+0.169)

- **PATRÓN** `hora_utc` < `8.0` → IC=+0.178 (n=2925)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.89€ cuando `hora_utc` < 8.0 (IC base=+0.169)

- **PATRÓN** `py_entrada` > `0.78` → IC=+0.379 (n=2016)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.78 (IC base=+0.169)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.199 (n=2954)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.99€ cuando `hora_utc` > 7.0 (IC base=+0.189)

- **PATRÓN** `py_entrada` < `0.28` → IC=+0.330 (n=1066)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.28 (IC base=+0.189)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.195 (n=3385)

  - _Acción_: Kelly boost +0.97€ cuando `libro_spread` < 0.01 (IC base=+0.189)

### FAVORITO_CONFIRMADO#ETH#60min
- **PATRÓN** `hora_utc` > `15.0` → IC=+0.132 (n=778)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.66€ cuando `hora_utc` > 15.0 (IC base=+0.129)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.133 (n=1402)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.66€ cuando `hora_utc` < 15.0 (IC base=+0.129)

- **PATRÓN** `py_entrada` > `0.65` → IC=+0.236 (n=726)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.65 (IC base=+0.129)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.138 (n=1262)

  - _Acción_: Kelly boost +0.69€ cuando `libro_spread` < 0.01 (IC base=+0.129)

- **PATRÓN** `libro_liquidez` > `2032.2957` → IC=+0.130 (n=1050)

  - _Acción_: Kelly boost +0.65€ cuando `libro_liquidez` > 2032.2957 (IC base=+0.129)

- **PATRÓN** `libro_liquidez` > `4398.6513` → IC=+0.150 (n=158)

  - _Acción_: Kelly boost +0.75€ cuando `libro_liquidez` > 4398.6513 (IC base=+0.081)

### FAVORITO_CONFIRMADO#SOL#15min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.243 (n=1025)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.225)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.226 (n=2089)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 12.0 (IC base=+0.225)

- **PATRÓN** `py_entrada` > `0.83` → IC=+0.421 (n=1425)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.83 (IC base=+0.225)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.142 (n=1552)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.71€ cuando `hora_utc` > 7.0 (IC base=+0.141)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.152 (n=788)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.76€ cuando `hora_utc` < 7.0 (IC base=+0.141)

- **PATRÓN** `py_entrada` < `0.32` → IC=+0.291 (n=567)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.32 (IC base=+0.141)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.141 (n=991)

  - _Acción_: Kelly boost +0.71€ cuando `libro_spread` < 0.01 (IC base=+0.141)

### FAVORITO_CONFIRMADO#SOL#60min
- **FILTRO** `py_entrada` < `0.555` → IC=-0.277 (n=177)

  - _Acción_: SKIP cuando `py_entrada` < 0.555
  - _Potencial_: sin este filtro IC_bueno=+0.169 (n=538)

- **PATRÓN** `py_entrada` > `0.555` → IC=+0.169 (n=538)

  - _Acción_: Kelly boost +0.84€ cuando `py_entrada` > 0.555 (IC base=+0.058)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.146 (n=606)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.73€ cuando `hora_utc` > 17.0 (IC base=+0.128)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.138 (n=1166)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.69€ cuando `hora_utc` < 12.0 (IC base=+0.128)

- **PATRÓN** `py_entrada` < `0.325` → IC=+0.260 (n=547)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.325 (IC base=+0.128)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION
- **FILTRO** `hora_utc` > `10.0` → IC=-0.295 (n=76)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 10.0
  - _Potencial_: sin este filtro IC_bueno=-0.239 (n=159)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.194 (n=28284)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.97€ cuando `hora_utc` > 6.0 (IC base=+0.188)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.189 (n=25189)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.94€ cuando `hora_utc` < 15.0 (IC base=+0.188)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.215 (n=9502)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.188)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.336 (n=363)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.188)

- **PATRÓN** `libro_liquidez` > `5024.6381` → IC=+0.335 (n=258)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 5024.6381 (IC base=+0.188)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BNB#15min
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.158 (n=6821)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.79€ cuando `hora_utc` > 5.0 (IC base=+0.154)

- **PATRÓN** `py_entrada` < `0.75` → IC=+0.170 (n=6783)

  - _Acción_: Kelly boost +0.85€ cuando `py_entrada` < 0.75 (IC base=+0.154)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BTC#15min
- **FILTRO** `hora_utc` > `11.0` → IC=-0.380 (n=23)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 11.0
  - _Potencial_: sin este filtro IC_bueno=-0.247 (n=89)

- **FILTRO** `py_entrada` > `0.805` → IC=-0.417 (n=22)

  - _Acción_: SKIP cuando `py_entrada` > 0.805
  - _Potencial_: sin este filtro IC_bueno=-0.239 (n=90)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.205 (n=4342)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.200)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.203 (n=2895)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.200)

- **PATRÓN** `py_entrada` > `0.72` → IC=+0.243 (n=2018)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.72 (IC base=+0.200)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#DOGE#15min
- **PATRÓN** `hora_utc` > `6.0` → IC=+0.178 (n=6280)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.89€ cuando `hora_utc` > 6.0 (IC base=+0.170)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.171 (n=5602)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.85€ cuando `hora_utc` < 15.0 (IC base=+0.170)

- **PATRÓN** `py_entrada` < `0.73` → IC=+0.173 (n=6763)

  - _Acción_: Kelly boost +0.86€ cuando `py_entrada` < 0.73 (IC base=+0.170)

- **PATRÓN** `py_entrada` > `0.71` → IC=+0.179 (n=5210)

  - _Acción_: Kelly boost +0.90€ cuando `py_entrada` > 0.71 (IC base=+0.170)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#ETH#15min
- **PATRÓN** `hora_utc` > `6.0` → IC=+0.256 (n=5102)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.251)

- **PATRÓN** `hora_utc` < `8.0` → IC=+0.254 (n=2469)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 8.0 (IC base=+0.251)

- **PATRÓN** `py_entrada` > `0.8` → IC=+0.364 (n=1744)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.8 (IC base=+0.251)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.306 (n=60)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.251)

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
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.183 (n=6454)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.92€ cuando `hora_utc` > 5.0 (IC base=+0.181)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.184 (n=5472)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.92€ cuando `hora_utc` < 15.0 (IC base=+0.181)

- **PATRÓN** `py_entrada` > `0.73` → IC=+0.199 (n=2051)

  - _Acción_: Kelly boost +0.99€ cuando `py_entrada` > 0.73 (IC base=+0.181)

### FAVORITO_CONFIRMADO_15MIN_EXTREMO
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.429 (n=1115)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.425)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.425 (n=1108)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 17.0 (IC base=+0.425)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.438 (n=1118)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.425)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.430 (n=1170)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.425)

- **PATRÓN** `libro_liquidez` > `14058.852` → IC=+0.453 (n=360)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 14058.852 (IC base=+0.425)

### FAVORITO_CONFIRMADO_15MIN_EXTREMO#BTC#15min
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.439 (n=490)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.439)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.448 (n=324)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.439)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.451 (n=511)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.439)

- **PATRÓN** `libro_liquidez` > `15238.5904` → IC=+0.449 (n=310)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 15238.5904 (IC base=+0.439)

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
- **PATRÓN** `hora_utc` > `7.0` → IC=+0.418 (n=193)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 7.0 (IC base=+0.403)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.418 (n=194)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.403)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION
- **FILTRO** `hora_utc` > `14.0` → IC=-0.324 (n=15)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 14.0
  - _Potencial_: sin este filtro IC_bueno=-0.250 (n=38)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.333 (n=16)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.244 (n=37)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.205 (n=39116)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.198)

- **PATRÓN** `py_entrada` > `0.75` → IC=+0.236 (n=38087)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.75 (IC base=+0.198)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB#5min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.180 (n=5866)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.90€ cuando `hora_utc` > 18.0 (IC base=+0.172)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.173 (n=12579)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.87€ cuando `hora_utc` < 12.0 (IC base=+0.172)

- **PATRÓN** `py_entrada` > `0.71` → IC=+0.181 (n=18237)

  - _Acción_: Kelly boost +0.91€ cuando `py_entrada` > 0.71 (IC base=+0.172)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BTC#5min
- **PATRÓN** `hora_utc` > `6.0` → IC=+0.226 (n=16306)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.223)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.277 (n=6741)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.223)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#DOGE#5min
- **PATRÓN** `hora_utc` > `17.0` → IC=+0.190 (n=6703)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.95€ cuando `hora_utc` > 17.0 (IC base=+0.180)

- **PATRÓN** `py_entrada` > `0.76` → IC=+0.208 (n=6046)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.76 (IC base=+0.180)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#ETH#5min
- **FILTRO** `py_entrada` < `0.855` → IC=-0.357 (n=19)

  - _Acción_: SKIP cuando `py_entrada` < 0.855
  - _Potencial_: sin este filtro IC_bueno=-0.167 (n=7)

- **PATRÓN** `hora_utc` > `18.0` → IC=+0.226 (n=5472)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.217)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.222 (n=6295)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.217)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.258 (n=6576)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.217)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#SOL#5min
- **FILTRO** `py_entrada` < `0.775` → IC=-0.206 (n=15)

  - _Acción_: SKIP cuando `py_entrada` < 0.775
  - _Potencial_: sin este filtro IC_bueno=-0.167 (n=10)

- **FILTRO** `libro_liquidez` < `3197.0694` → IC=-0.278 (n=16)

  - _Acción_: SKIP cuando `libro_liquidez` < 3197.0694
  - _Potencial_: sin este filtro IC_bueno=-0.045 (n=9)

- **PATRÓN** `hora_utc` > `8.0` → IC=+0.209 (n=14835)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 8.0 (IC base=+0.205)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.252 (n=6871)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.205)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#XRP#5min
- **PATRÓN** `hora_utc` > `17.0` → IC=+0.201 (n=6514)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.195)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.199 (n=6515)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.99€ cuando `hora_utc` < 6.0 (IC base=+0.195)

- **PATRÓN** `py_entrada` > `0.75` → IC=+0.242 (n=6518)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.75 (IC base=+0.195)

### FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA
- **PATRÓN** `py_entrada` < `0.38` → IC=+0.197 (n=13992)

  - _Acción_: Kelly boost +0.99€ cuando `py_entrada` < 0.38 (IC base=+0.118)

- **PATRÓN** `restante_min` > `4.96` → IC=+0.141 (n=15582)

  - _Acción_: Kelly boost +0.71€ cuando `restante_min` > 4.96 (IC base=+0.118)

- **PATRÓN** `lag_apertura_s` < `3.29` → IC=+0.141 (n=17292)

  - _Acción_: Kelly boost +0.71€ cuando `lag_apertura_s` < 3.29 (IC base=+0.118)

### FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#DOGE#5min
- **PATRÓN** `py_entrada` < `0.38` → IC=+0.197 (n=6784)

  - _Acción_: Kelly boost +0.98€ cuando `py_entrada` < 0.38 (IC base=+0.119)

- **PATRÓN** `restante_min` > `4.96` → IC=+0.145 (n=7124)

  - _Acción_: Kelly boost +0.73€ cuando `restante_min` > 4.96 (IC base=+0.119)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.127 (n=8703)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.63€ cuando `hora_utc` < 7.0 (IC base=+0.119)

- **PATRÓN** `lag_apertura_s` < `3.66` → IC=+0.145 (n=8616)

  - _Acción_: Kelly boost +0.72€ cuando `lag_apertura_s` < 3.66 (IC base=+0.119)

### FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#XRP#5min
- **PATRÓN** `py_entrada` < `0.38` → IC=+0.197 (n=7208)

  - _Acción_: Kelly boost +0.99€ cuando `py_entrada` < 0.38 (IC base=+0.117)

- **PATRÓN** `restante_min` > `4.95` → IC=+0.138 (n=9361)

  - _Acción_: Kelly boost +0.69€ cuando `restante_min` > 4.95 (IC base=+0.117)

- **PATRÓN** `lag_apertura_s` < `2.84` → IC=+0.138 (n=8686)

  - _Acción_: Kelly boost +0.69€ cuando `lag_apertura_s` < 2.84 (IC base=+0.117)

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
- **FILTRO** `py_entrada` > `0.74` → IC=-0.357 (n=54)

  - _Acción_: SKIP cuando `py_entrada` > 0.74
  - _Potencial_: sin este filtro IC_bueno=-0.147 (n=185)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.302 (n=225)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.255)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.272 (n=497)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.255)

- **PATRÓN** `libro_liquidez` > `1362.2836` → IC=+0.286 (n=391)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1362.2836 (IC base=+0.255)

### FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#SOL#15min
- **FILTRO** `py_entrada` > `0.74` → IC=-0.357 (n=54)

  - _Acción_: SKIP cuando `py_entrada` > 0.74
  - _Potencial_: sin este filtro IC_bueno=-0.147 (n=185)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.302 (n=225)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.255)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.272 (n=497)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.255)

- **PATRÓN** `libro_liquidez` > `1362.2836` → IC=+0.286 (n=391)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1362.2836 (IC base=+0.255)

### GBM_LATE_15M
- **PATRÓN** `drift_60min` |x|≤ `0.5193` → IC=+0.138 (n=22540)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.69€ cuando `drift_60min` |x|≤ 0.5193 (IC base=+0.122)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.126 (n=22836)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.63€ cuando `hora_utc` > 6.0 (IC base=+0.122)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.125 (n=15670)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.63€ cuando `hora_utc` < 12.0 (IC base=+0.122)

- **PATRÓN** `ibs_20min` > `0.9701` → IC=+0.244 (n=7514)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9701 (IC base=+0.122)

- **PATRÓN** `dist_vwap_pct` > `0.9096` → IC=+0.284 (n=1186)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.9096 (IC base=+0.122)

- **PATRÓN** `sigma_ewma_delta_pct` > `3.46` → IC=+0.187 (n=11341)

  - _Acción_: Kelly boost +0.94€ cuando `sigma_ewma_delta_pct` > 3.46 (IC base=+0.122)

- **PATRÓN** `volumen_regimen` > `0.6929` → IC=+0.262 (n=6210)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6929 (IC base=+0.122)

- **PATRÓN** `volumen_pendiente_norm` > `0.2509` → IC=+0.251 (n=3184)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2509 (IC base=+0.122)

- **PATRÓN** `volumen_spike_ratio` > `2.7648` → IC=+0.231 (n=5476)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7648 (IC base=+0.122)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.141 (n=10621)

  - _Acción_: Kelly boost +0.70€ cuando `libro_spread` < 0.01 (IC base=+0.122)

- **PATRÓN** `libro_liquidez` > `5172.5336` → IC=+0.147 (n=7514)

  - _Acción_: Kelly boost +0.74€ cuando `libro_liquidez` > 5172.5336 (IC base=+0.122)

- **PATRÓN** `sigma_h` < `0.0058` → IC=+0.127 (n=10867)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.64€ cuando `sigma_h` < 0.0058 (IC base=+0.090)

- **PATRÓN** `ibs_20min` < `0.5625` → IC=+0.146 (n=28617)

  - _Acción_: Kelly boost +0.73€ cuando `ibs_20min` < 0.5625 (IC base=+0.090)

- **PATRÓN** `dist_vwap_pct` > `0.6966` → IC=+0.194 (n=1861)

  - _Acción_: Kelly boost +0.97€ cuando `dist_vwap_pct` > 0.6966 (IC base=+0.090)

- **PATRÓN** `volumen_regimen` < `0.6904` → IC=+0.202 (n=5259)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6904 (IC base=+0.090)

- **PATRÓN** `volumen_pendiente_norm` > `0.2977` → IC=+0.234 (n=2906)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2977 (IC base=+0.090)

- **PATRÓN** `volumen_spike_ratio` > `2.3002` → IC=+0.216 (n=9234)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.3002 (IC base=+0.090)

### GBM_LATE_15M#BNB#15min
- **PATRÓN** `sigma_h` > `0.0086` → IC=+0.229 (n=3192)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0086 (IC base=+0.208)

- **PATRÓN** `drift_60min` |x|≤ `0.3987` → IC=+0.211 (n=4788)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.3987 (IC base=+0.208)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.218 (n=2340)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.208)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.210 (n=3196)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.208)

- **PATRÓN** `ibs_20min` > `0.9808` → IC=+0.266 (n=2171)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9808 (IC base=+0.208)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.848` → IC=+0.287 (n=1136)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.848 (IC base=+0.208)

- **PATRÓN** `volumen_pendiente_norm` > `0.2354` → IC=+0.252 (n=838)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2354 (IC base=+0.208)

- **PATRÓN** `volumen_spike_ratio` > `2.2976` → IC=+0.219 (n=2090)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2976 (IC base=+0.208)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.219 (n=4847)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.208)

- **PATRÓN** `libro_liquidez` > `2071.8172` → IC=+0.212 (n=1596)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2071.8172 (IC base=+0.208)

- **PATRÓN** `sigma_h` < `0.0084` → IC=+0.240 (n=2943)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0084 (IC base=+0.239)

- **PATRÓN** `drift_60min` |x|≤ `0.0997` → IC=+0.268 (n=1470)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0997 (IC base=+0.239)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.248 (n=1647)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.239)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.242 (n=2017)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.239)

- **PATRÓN** `ibs_20min` < `0.0869` → IC=+0.273 (n=1471)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0869 (IC base=+0.239)

- **PATRÓN** `sigma_ewma_delta_pct` < `1.937` → IC=+0.243 (n=4528)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 1.937 (IC base=+0.239)

- **PATRÓN** `volumen_pendiente_norm` < `0.0732` → IC=+0.241 (n=3829)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0732 (IC base=+0.239)

- **PATRÓN** `volumen_pendiente_norm` > `0.2911` → IC=+0.258 (n=593)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2911 (IC base=+0.239)

- **PATRÓN** `volumen_spike_ratio` > `1.8623` → IC=+0.244 (n=2821)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8623 (IC base=+0.239)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.245 (n=2865)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.03 (IC base=+0.239)

### GBM_LATE_15M#BTC#15min
- **PATRÓN** `sigma_h` < `0.0033` → IC=+0.233 (n=1386)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0033 (IC base=+0.217)

- **PATRÓN** `drift_60min` |x|≤ `0.1213` → IC=+0.239 (n=1822)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1213 (IC base=+0.217)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.227 (n=4338)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.217)

- **PATRÓN** `ibs_20min` > `0.882` → IC=+0.244 (n=1379)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.882 (IC base=+0.217)

- **PATRÓN** `dist_vwap_pct` > `0.784` → IC=+0.229 (n=681)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.784 (IC base=+0.217)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.669` → IC=+0.263 (n=584)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 10.669 (IC base=+0.217)

- **PATRÓN** `volumen_regimen` < `0.8546` → IC=+0.216 (n=2760)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8546 (IC base=+0.217)

- **PATRÓN** `volumen_regimen` > `0.6254` → IC=+0.223 (n=4137)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6254 (IC base=+0.217)

- **PATRÓN** `volumen_pendiente_norm` > `0.2781` → IC=+0.263 (n=572)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2781 (IC base=+0.217)

- **PATRÓN** `volumen_spike_ratio` > `2.4483` → IC=+0.237 (n=1364)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.4483 (IC base=+0.217)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.216 (n=5314)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.217)

- **PATRÓN** `sigma_h` < `0.0039` → IC=+0.178 (n=1985)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.89€ cuando `sigma_h` < 0.0039 (IC base=+0.140)

- **PATRÓN** `drift_60min` |x|≤ `0.0871` → IC=+0.162 (n=1497)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.81€ cuando `drift_60min` |x|≤ 0.0871 (IC base=+0.140)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.156 (n=1680)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.78€ cuando `hora_utc` > 17.0 (IC base=+0.140)

- **PATRÓN** `ibs_20min` < `0.7064` → IC=+0.174 (n=4491)

  - _Acción_: Kelly boost +0.87€ cuando `ibs_20min` < 0.7064 (IC base=+0.140)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.597` → IC=+0.151 (n=703)

  - _Acción_: Kelly boost +0.76€ cuando `sigma_ewma_delta_pct` > 10.597 (IC base=+0.140)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.942` → IC=+0.144 (n=4152)

  - _Acción_: Kelly boost +0.72€ cuando `sigma_ewma_delta_pct` < 3.942 (IC base=+0.140)

- **PATRÓN** `volumen_regimen` < `0.6251` → IC=+0.162 (n=1497)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_regimen` < 0.6251 (IC base=+0.140)

- **PATRÓN** `volumen_pendiente_norm` > `0.0977` → IC=+0.165 (n=1614)

  - _Acción_: Kelly boost +0.83€ cuando `volumen_pendiente_norm` > 0.0977 (IC base=+0.140)

- **PATRÓN** `volumen_spike_ratio` < `2.4535` → IC=+0.146 (n=4358)

  - _Acción_: Kelly boost +0.73€ cuando `volumen_spike_ratio` < 2.4535 (IC base=+0.140)

- **PATRÓN** `volumen_spike_ratio` > `1.7921` → IC=+0.142 (n=2905)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_spike_ratio` > 1.7921 (IC base=+0.140)

- **PATRÓN** `ballena_activa_n` < `160.0` → IC=+0.196 (n=1443)

  - _Acción_: Kelly boost +0.98€ cuando `ballena_activa_n` < 160.0 (IC base=+0.140)

### GBM_LATE_15M#DOGE#15min
- **PATRÓN** `sigma_h` > `0.012` → IC=+0.206 (n=2305)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.012 (IC base=+0.193)

- **PATRÓN** `drift_60min` |x|≤ `0.5923` → IC=+0.193 (n=5073)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.97€ cuando `drift_60min` |x|≤ 0.5923 (IC base=+0.193)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.200 (n=5347)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.193)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.250 (n=1968)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.193)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.873` → IC=+0.273 (n=1132)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.873 (IC base=+0.193)

- **PATRÓN** `volumen_pendiente_norm` > `0.3511` → IC=+0.226 (n=663)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3511 (IC base=+0.193)

- **PATRÓN** `volumen_spike_ratio` > `2.7465` → IC=+0.206 (n=2252)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7465 (IC base=+0.193)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.197 (n=5737)

  - _Acción_: Kelly boost +0.98€ cuando `libro_spread` < 0.04 (IC base=+0.193)

- **PATRÓN** `libro_liquidez` > `1914.9184` → IC=+0.197 (n=2300)

  - _Acción_: Kelly boost +0.98€ cuando `libro_liquidez` > 1914.9184 (IC base=+0.193)

- **PATRÓN** `sigma_h` < `0.0084` → IC=+0.225 (n=2108)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0084 (IC base=+0.220)

- **PATRÓN** `sigma_h` > `0.0076` → IC=+0.221 (n=4791)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0076 (IC base=+0.220)

- **PATRÓN** `drift_60min` |x|≤ `0.621` → IC=+0.224 (n=4791)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.621 (IC base=+0.220)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.241 (n=1809)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.220)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.225 (n=2174)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.220)

- **PATRÓN** `ibs_20min` < `0.0576` → IC=+0.262 (n=1597)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0576 (IC base=+0.220)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.569` → IC=+0.266 (n=506)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.569 (IC base=+0.220)

- **PATRÓN** `volumen_pendiente_norm` > `0.3457` → IC=+0.250 (n=698)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3457 (IC base=+0.220)

- **PATRÓN** `volumen_spike_ratio` > `2.1618` → IC=+0.232 (n=3094)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1618 (IC base=+0.220)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.224 (n=2057)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.220)

- **PATRÓN** `libro_liquidez` > `2009.281` → IC=+0.228 (n=1597)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2009.281 (IC base=+0.220)

### GBM_LATE_15M#ETH#15min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.174 (n=302)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.077 (n=6075)

- **PATRÓN** `sigma_h` < `0.0048` → IC=+0.126 (n=1090)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.63€ cuando `sigma_h` < 0.0048 (IC base=+0.073)

- **PATRÓN** `ibs_20min` > `0.9373` → IC=+0.247 (n=825)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9373 (IC base=+0.073)

- **PATRÓN** `dist_vwap_pct` > `0.1662` → IC=+0.345 (n=578)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1662 (IC base=+0.073)

- **PATRÓN** `dist_vwap_pct` < `0.3905` → IC=+0.338 (n=1009)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.3905 (IC base=+0.073)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.233` → IC=+0.216 (n=1838)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.233 (IC base=+0.073)

- **PATRÓN** `volumen_regimen` < `0.613` → IC=+0.338 (n=349)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.613 (IC base=+0.073)

- **PATRÓN** `volumen_regimen` > `1.0858` → IC=+0.359 (n=475)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0858 (IC base=+0.073)

- **PATRÓN** `volumen_pendiente_norm` < `0.1682` → IC=+0.338 (n=857)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1682 (IC base=+0.073)

- **PATRÓN** `volumen_pendiente_norm` > `0.3052` → IC=+0.359 (n=288)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3052 (IC base=+0.073)

- **PATRÓN** `volumen_spike_ratio` < `1.4231` → IC=+0.355 (n=342)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4231 (IC base=+0.073)

- **PATRÓN** `volumen_spike_ratio` > `2.3001` → IC=+0.348 (n=465)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.3001 (IC base=+0.073)

- **PATRÓN** `ballena_activa_n` < `142.0` → IC=+0.342 (n=1038)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 142.0 (IC base=+0.073)

- **PATRÓN** `ibs_20min` < `0.0862` → IC=+0.191 (n=1595)

  - _Acción_: Kelly boost +0.96€ cuando `ibs_20min` < 0.0862 (IC base=+0.065)

- **PATRÓN** `dist_vwap_pct` > `0.381` → IC=+0.171 (n=775)

  - _Acción_: Kelly boost +0.85€ cuando `dist_vwap_pct` > 0.381 (IC base=+0.065)

- **PATRÓN** `dist_vwap_pct` < `0.1618` → IC=+0.160 (n=3046)

  - _Acción_: Kelly boost +0.80€ cuando `dist_vwap_pct` < 0.1618 (IC base=+0.065)

- **PATRÓN** `volumen_regimen` < `0.823` → IC=+0.169 (n=2112)

  - _Acción_: Kelly boost +0.84€ cuando `volumen_regimen` < 0.823 (IC base=+0.065)

- **PATRÓN** `volumen_pendiente_norm` > `0.2781` → IC=+0.198 (n=398)

  - _Acción_: Kelly boost +0.99€ cuando `volumen_pendiente_norm` > 0.2781 (IC base=+0.065)

- **PATRÓN** `volumen_spike_ratio` < `1.77` → IC=+0.162 (n=2039)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_spike_ratio` < 1.77 (IC base=+0.065)

- **PATRÓN** `volumen_spike_ratio` > `2.1466` → IC=+0.172 (n=1387)

  - _Acción_: Kelly boost +0.86€ cuando `volumen_spike_ratio` > 2.1466 (IC base=+0.065)

### GBM_LATE_15M#SOL#15min
- **FILTRO** `hora_utc` < `17.0` → IC=-0.165 (n=177)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 17.0
  - _Potencial_: sin este filtro IC_bueno=+0.056 (n=996)

- **FILTRO** `ibs_20min` > `0.1867` → IC=-0.122 (n=6013)

  - _Acción_: SKIP cuando `ibs_20min` > 0.1867
  - _Potencial_: sin este filtro IC_bueno=+0.163 (n=2962)

- **FILTRO** `sigma_ewma_delta_pct` > `8.347` → IC=-0.224 (n=974)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 8.347
  - _Potencial_: sin este filtro IC_bueno=-0.004 (n=8001)

- **PATRÓN** `ibs_20min` > `0.75` → IC=+0.176 (n=399)

  - _Acción_: Kelly boost +0.88€ cuando `ibs_20min` > 0.75 (IC base=+0.023)

- **PATRÓN** `dist_vwap_pct` > `0.9817` → IC=+0.263 (n=112)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.9817 (IC base=+0.023)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.906` → IC=+0.144 (n=355)

  - _Acción_: Kelly boost +0.72€ cuando `sigma_ewma_delta_pct` > 2.906 (IC base=+0.023)

- **PATRÓN** `volumen_regimen` > `1.005` → IC=+0.308 (n=123)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.005 (IC base=+0.023)

- **PATRÓN** `volumen_spike_ratio` < `1.8068` → IC=+0.278 (n=241)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.8068 (IC base=+0.023)

- **PATRÓN** `ibs_20min` < `0.1867` → IC=+0.163 (n=2962)

  - _Acción_: Kelly boost +0.81€ cuando `ibs_20min` < 0.1867 (IC base=-0.028)

- **PATRÓN** `dist_vwap_pct` > `0.843` → IC=+0.303 (n=171)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.843 (IC base=-0.028)

- **PATRÓN** `volumen_regimen` < `0.6921` → IC=+0.309 (n=604)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6921 (IC base=-0.028)

- **PATRÓN** `volumen_regimen` > `1.0477` → IC=+0.295 (n=622)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0477 (IC base=-0.028)

- **PATRÓN** `volumen_pendiente_norm` > `0.0789` → IC=+0.321 (n=622)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0789 (IC base=-0.028)

- **PATRÓN** `volumen_spike_ratio` < `1.8114` → IC=+0.311 (n=865)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.8114 (IC base=-0.028)

- **PATRÓN** `volumen_spike_ratio` > `1.5354` → IC=+0.303 (n=1158)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5354 (IC base=-0.028)

### GBM_LATE_15M#XRP#15min
- **FILTRO** `libro_spread` > `0.03` → IC=-0.182 (n=1594)

  - _Acción_: SKIP cuando `libro_spread` > 0.03
  - _Potencial_: sin este filtro IC_bueno=-0.024 (n=5327)

- **FILTRO** `ibs_20min` > `0.7143` → IC=-0.184 (n=2421)

  - _Acción_: SKIP cuando `ibs_20min` > 0.7143
  - _Potencial_: sin este filtro IC_bueno=+0.075 (n=7308)

- **PATRÓN** `ibs_20min` > `0.7833` → IC=+0.143 (n=2354)

  - _Acción_: Kelly boost +0.72€ cuando `ibs_20min` > 0.7833 (IC base=-0.060)

- **PATRÓN** `dist_vwap_pct` > `0.4606` → IC=+0.333 (n=470)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.4606 (IC base=-0.060)

- **PATRÓN** `volumen_regimen` > `0.7043` → IC=+0.306 (n=1252)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.7043 (IC base=-0.060)

- **PATRÓN** `volumen_pendiente_norm` > `0.3087` → IC=+0.304 (n=187)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3087 (IC base=-0.060)

- **PATRÓN** `volumen_spike_ratio` > `1.907` → IC=+0.302 (n=917)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.907 (IC base=-0.060)

- **PATRÓN** `dist_vwap_pct` > `1.1293` → IC=+0.297 (n=319)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.1293 (IC base=+0.011)

- **PATRÓN** `volumen_regimen` < `0.6346` → IC=+0.274 (n=975)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6346 (IC base=+0.011)

- **PATRÓN** `volumen_regimen` > `1.2094` → IC=+0.280 (n=974)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2094 (IC base=+0.011)

- **PATRÓN** `volumen_pendiente_norm` > `0.2418` → IC=+0.284 (n=525)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2418 (IC base=+0.011)

- **PATRÓN** `volumen_spike_ratio` > `1.5634` → IC=+0.266 (n=2490)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5634 (IC base=+0.011)

### GBM_LATE_15M_ESPACIO_ATR
- **PATRÓN** `sigma_h` > `0.0114` → IC=+0.178 (n=9925)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.89€ cuando `sigma_h` > 0.0114 (IC base=+0.086)

- **PATRÓN** `ibs_20min` > `0.8653` → IC=+0.283 (n=13480)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8653 (IC base=+0.086)

- **PATRÓN** `dist_vwap_pct` > `1.0188` → IC=+0.304 (n=1986)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.0188 (IC base=+0.086)

- **PATRÓN** `sigma_ewma_delta_pct` > `3.442` → IC=+0.167 (n=13437)

  - _Acción_: Kelly boost +0.83€ cuando `sigma_ewma_delta_pct` > 3.442 (IC base=+0.086)

- **PATRÓN** `volumen_regimen` > `0.6906` → IC=+0.278 (n=9994)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6906 (IC base=+0.086)

- **PATRÓN** `volumen_pendiente_norm` > `0.2956` → IC=+0.297 (n=2500)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2956 (IC base=+0.086)

- **PATRÓN** `volumen_spike_ratio` > `2.6809` → IC=+0.289 (n=5774)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6809 (IC base=+0.086)

- **PATRÓN** `ballena_activa_n` < `85.0` → IC=+0.307 (n=16995)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 85.0 (IC base=+0.086)

- **PATRÓN** `sigma_h` > `0.0074` → IC=+0.139 (n=19393)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.70€ cuando `sigma_h` > 0.0074 (IC base=+0.092)

- **PATRÓN** `ibs_20min` < `0.5132` → IC=+0.177 (n=25574)

  - _Acción_: Kelly boost +0.88€ cuando `ibs_20min` < 0.5132 (IC base=+0.092)

- **PATRÓN** `volumen_regimen` < `0.6891` → IC=+0.281 (n=4434)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6891 (IC base=+0.092)

- **PATRÓN** `volumen_regimen` > `1.1855` → IC=+0.290 (n=3359)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.1855 (IC base=+0.092)

- **PATRÓN** `volumen_pendiente_norm` > `0.2975` → IC=+0.320 (n=2204)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2975 (IC base=+0.092)

- **PATRÓN** `volumen_spike_ratio` < `1.5835` → IC=+0.301 (n=6618)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5835 (IC base=+0.092)

- **PATRÓN** `volumen_spike_ratio` > `2.2933` → IC=+0.307 (n=6819)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2933 (IC base=+0.092)

### GBM_LATE_15M_ESPACIO_ATR#BNB#15min
- **FILTRO** `ibs_20min` < `0.8278` → IC=-0.159 (n=5234)

  - _Acción_: SKIP cuando `ibs_20min` < 0.8278
  - _Potencial_: sin este filtro IC_bueno=+0.320 (n=2700)

- **FILTRO** `ibs_20min` > `0.6937` → IC=-0.243 (n=1830)

  - _Acción_: SKIP cuando `ibs_20min` > 0.6937
  - _Potencial_: sin este filtro IC_bueno=+0.069 (n=5500)

- **FILTRO** `sigma_ewma_delta_pct` > `4.054` → IC=-0.242 (n=1519)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 4.054
  - _Potencial_: sin este filtro IC_bueno=+0.052 (n=5811)

- **PATRÓN** `ibs_20min` > `0.8278` → IC=+0.320 (n=2700)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8278 (IC base=+0.004)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.93` → IC=+0.183 (n=2646)

  - _Acción_: Kelly boost +0.92€ cuando `sigma_ewma_delta_pct` > 2.93 (IC base=+0.004)

- **PATRÓN** `volumen_pendiente_norm` > `0.2317` → IC=+0.333 (n=508)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2317 (IC base=+0.004)

- **PATRÓN** `volumen_spike_ratio` < `1.4503` → IC=+0.299 (n=827)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4503 (IC base=+0.004)

- **PATRÓN** `volumen_spike_ratio` > `2.2427` → IC=+0.319 (n=1124)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2427 (IC base=+0.004)

- **PATRÓN** `ibs_20min` < `0.1667` → IC=+0.174 (n=1834)

  - _Acción_: Kelly boost +0.87€ cuando `ibs_20min` < 0.1667 (IC base=-0.009)

- **PATRÓN** `volumen_pendiente_norm` < `0.1572` → IC=+0.386 (n=1745)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1572 (IC base=-0.009)

- **PATRÓN** `volumen_spike_ratio` < `2.6465` → IC=+0.388 (n=1673)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.6465 (IC base=-0.009)

### GBM_LATE_15M_ESPACIO_ATR#BTC#15min
- **PATRÓN** `dist_vwap_pct` > `0.1877` → IC=+0.229 (n=1181)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1877 (IC base=+0.009)

- **PATRÓN** `volumen_regimen` < `1.195` → IC=+0.214 (n=2898)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.195 (IC base=+0.009)

- **PATRÓN** `volumen_regimen` > `0.693` → IC=+0.222 (n=2591)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.693 (IC base=+0.009)

- **PATRÓN** `volumen_pendiente_norm` > `0.2739` → IC=+0.247 (n=389)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2739 (IC base=+0.009)

- **PATRÓN** `volumen_spike_ratio` < `1.417` → IC=+0.234 (n=955)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.417 (IC base=+0.009)

- **PATRÓN** `volumen_spike_ratio` > `2.4623` → IC=+0.223 (n=955)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.4623 (IC base=+0.009)

- **PATRÓN** `ballena_activa_n` < `357.0` → IC=+0.229 (n=2865)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 357.0 (IC base=+0.009)

- **PATRÓN** `volumen_regimen` < `0.6773` → IC=+0.253 (n=954)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6773 (IC base=+0.007)

- **PATRÓN** `volumen_regimen` > `1.0193` → IC=+0.268 (n=983)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0193 (IC base=+0.007)

- **PATRÓN** `volumen_pendiente_norm` > `0.2723` → IC=+0.289 (n=282)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2723 (IC base=+0.007)

- **PATRÓN** `volumen_spike_ratio` > `2.1556` → IC=+0.270 (n=958)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1556 (IC base=+0.007)

- **PATRÓN** `ballena_activa_n` < `168.0` → IC=+0.279 (n=707)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 168.0 (IC base=+0.007)

### GBM_LATE_15M_ESPACIO_ATR#DOGE#15min
- **PATRÓN** `sigma_h` > `0.01` → IC=+0.313 (n=2687)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.01 (IC base=+0.285)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.293 (n=4042)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.285)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.286 (n=3570)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.285)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.325 (n=2189)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.285)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.529` → IC=+0.304 (n=2765)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 2.529 (IC base=+0.285)

- **PATRÓN** `volumen_pendiente_norm` < `0.1308` → IC=+0.292 (n=3742)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1308 (IC base=+0.285)

- **PATRÓN** `volumen_spike_ratio` > `1.6016` → IC=+0.290 (n=3927)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.6016 (IC base=+0.285)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.292 (n=4538)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.285)

- **PATRÓN** `libro_liquidez` > `2015.955` → IC=+0.292 (n=1342)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2015.955 (IC base=+0.285)

- **PATRÓN** `sigma_h` > `0.0072` → IC=+0.322 (n=3788)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0072 (IC base=+0.305)

- **PATRÓN** `drift_60min` |x|≤ `0.1919` → IC=+0.323 (n=1667)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1919 (IC base=+0.305)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.321 (n=1457)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.305)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.311 (n=1704)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.305)

- **PATRÓN** `ibs_20min` < `0.4` → IC=+0.305 (n=3788)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4 (IC base=+0.305)

- **PATRÓN** `ibs_20min` > `0.1626` → IC=+0.319 (n=2524)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.1626 (IC base=+0.305)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.936` → IC=+0.320 (n=420)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.936 (IC base=+0.305)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.439` → IC=+0.307 (n=3803)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 2.439 (IC base=+0.305)

- **PATRÓN** `volumen_pendiente_norm` < `0.1998` → IC=+0.306 (n=3776)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1998 (IC base=+0.305)

- **PATRÓN** `volumen_pendiente_norm` > `0.3457` → IC=+0.310 (n=605)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3457 (IC base=+0.305)

- **PATRÓN** `volumen_spike_ratio` > `2.758` → IC=+0.325 (n=1669)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.758 (IC base=+0.305)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.309 (n=1639)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.305)

- **PATRÓN** `libro_liquidez` > `2008.2098` → IC=+0.324 (n=1262)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2008.2098 (IC base=+0.305)

### GBM_LATE_15M_ESPACIO_ATR#ETH#15min
- **PATRÓN** `dist_vwap_pct` > `0.1665` → IC=+0.238 (n=1342)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1665 (IC base=+0.026)

- **PATRÓN** `dist_vwap_pct` < `0.3971` → IC=+0.229 (n=2827)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.3971 (IC base=+0.026)

- **PATRÓN** `volumen_regimen` < `1.1749` → IC=+0.230 (n=2793)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.1749 (IC base=+0.026)

- **PATRÓN** `volumen_regimen` > `0.6735` → IC=+0.231 (n=2495)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6735 (IC base=+0.026)

- **PATRÓN** `volumen_pendiente_norm` < `0.1632` → IC=+0.232 (n=2934)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1632 (IC base=+0.026)

- **PATRÓN** `volumen_pendiente_norm` > `0.2733` → IC=+0.246 (n=356)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2733 (IC base=+0.026)

- **PATRÓN** `volumen_spike_ratio` < `2.4726` → IC=+0.233 (n=2716)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.4726 (IC base=+0.026)

- **PATRÓN** `volumen_spike_ratio` > `1.5011` → IC=+0.233 (n=2427)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5011 (IC base=+0.026)

- **PATRÓN** `ballena_activa_n` < `117.0` → IC=+0.246 (n=2772)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 117.0 (IC base=+0.026)

- **PATRÓN** `ibs_20min` < `0.0906` → IC=+0.155 (n=1891)

  - _Acción_: Kelly boost +0.78€ cuando `ibs_20min` < 0.0906 (IC base=+0.019)

- **PATRÓN** `dist_vwap_pct` < `0.2446` → IC=+0.260 (n=2157)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.2446 (IC base=+0.019)

- **PATRÓN** `volumen_regimen` < `1.1719` → IC=+0.264 (n=2073)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.1719 (IC base=+0.019)

- **PATRÓN** `volumen_regimen` > `0.6068` → IC=+0.262 (n=2073)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6068 (IC base=+0.019)

- **PATRÓN** `volumen_pendiente_norm` < `0.1001` → IC=+0.269 (n=1955)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1001 (IC base=+0.019)

- **PATRÓN** `volumen_pendiente_norm` > `0.16` → IC=+0.276 (n=524)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.16 (IC base=+0.019)

- **PATRÓN** `volumen_spike_ratio` < `1.7898` → IC=+0.287 (n=1335)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.7898 (IC base=+0.019)

- **PATRÓN** `ballena_activa_n` < `98.0` → IC=+0.288 (n=1803)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 98.0 (IC base=+0.019)

### GBM_LATE_15M_ESPACIO_ATR#SOL#15min
- **FILTRO** `ibs_20min` < `0.7576` → IC=-0.245 (n=3053)

  - _Acción_: SKIP cuando `ibs_20min` < 0.7576
  - _Potencial_: sin este filtro IC_bueno=+0.317 (n=3053)

- **FILTRO** `ibs_20min` > `0.5926` → IC=-0.227 (n=1434)

  - _Acción_: SKIP cuando `ibs_20min` > 0.5926
  - _Potencial_: sin este filtro IC_bueno=+0.173 (n=4323)

- **FILTRO** `sigma_ewma_delta_pct` > `8.236` → IC=-0.253 (n=653)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 8.236
  - _Potencial_: sin este filtro IC_bueno=+0.115 (n=5104)

- **PATRÓN** `ibs_20min` > `0.7576` → IC=+0.317 (n=3053)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.7576 (IC base=+0.036)

- **PATRÓN** `dist_vwap_pct` > `0.8598` → IC=+0.351 (n=583)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.8598 (IC base=+0.036)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.423` → IC=+0.160 (n=2515)

  - _Acción_: Kelly boost +0.80€ cuando `sigma_ewma_delta_pct` > 2.423 (IC base=+0.036)

- **PATRÓN** `volumen_regimen` < `0.8409` → IC=+0.349 (n=1510)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8409 (IC base=+0.036)

- **PATRÓN** `volumen_regimen` > `1.1516` → IC=+0.336 (n=756)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.1516 (IC base=+0.036)

- **PATRÓN** `volumen_pendiente_norm` > `0.2777` → IC=+0.363 (n=327)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2777 (IC base=+0.036)

- **PATRÓN** `volumen_spike_ratio` < `1.8019` → IC=+0.355 (n=1471)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.8019 (IC base=+0.036)

- **PATRÓN** `ibs_20min` < `0.5926` → IC=+0.173 (n=4323)

  - _Acción_: Kelly boost +0.87€ cuando `ibs_20min` < 0.5926 (IC base=+0.073)

- **PATRÓN** `sigma_ewma_delta_pct` < `4.747` → IC=+0.140 (n=4507)

  - _Acción_: Kelly boost +0.70€ cuando `sigma_ewma_delta_pct` < 4.747 (IC base=+0.073)

- **PATRÓN** `volumen_regimen` < `0.6802` → IC=+0.284 (n=1025)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6802 (IC base=+0.073)

- **PATRÓN** `volumen_pendiente_norm` > `0.0724` → IC=+0.301 (n=934)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0724 (IC base=+0.073)

- **PATRÓN** `volumen_spike_ratio` < `2.4641` → IC=+0.278 (n=2261)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.4641 (IC base=+0.073)

- **PATRÓN** `volumen_spike_ratio` > `1.5555` → IC=+0.274 (n=2020)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5555 (IC base=+0.073)

### GBM_LATE_15M_ESPACIO_ATR#XRP#15min
- **PATRÓN** `sigma_h` > `0.0094` → IC=+0.340 (n=3231)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0094 (IC base=+0.311)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.312 (n=3257)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.311)

- **PATRÓN** `hora_utc` < `18.0` → IC=+0.312 (n=3399)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 18.0 (IC base=+0.311)

- **PATRÓN** `ibs_20min` > `0.6429` → IC=+0.332 (n=3231)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.6429 (IC base=+0.311)

- **PATRÓN** `dist_vwap_pct` > `0.2234` → IC=+0.336 (n=1662)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2234 (IC base=+0.311)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.693` → IC=+0.343 (n=1312)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.693 (IC base=+0.311)

- **PATRÓN** `volumen_regimen` > `0.7012` → IC=+0.325 (n=2886)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.7012 (IC base=+0.311)

- **PATRÓN** `volumen_pendiente_norm` > `0.2907` → IC=+0.342 (n=461)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2907 (IC base=+0.311)

- **PATRÓN** `volumen_spike_ratio` > `1.5505` → IC=+0.326 (n=2796)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5505 (IC base=+0.311)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.312 (n=3932)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.311)

- **PATRÓN** `libro_liquidez` > `3029.4784` → IC=+0.316 (n=1077)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3029.4784 (IC base=+0.311)

- **PATRÓN** `sigma_h` > `0.0091` → IC=+0.329 (n=3511)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0091 (IC base=+0.314)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.318 (n=3532)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.314)

- **PATRÓN** `ibs_20min` < `0.0263` → IC=+0.344 (n=1545)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0263 (IC base=+0.314)

- **PATRÓN** `dist_vwap_pct` > `1.3247` → IC=+0.326 (n=382)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.3247 (IC base=+0.314)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.501` → IC=+0.332 (n=463)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.501 (IC base=+0.314)

- **PATRÓN** `volumen_regimen` < `0.6328` → IC=+0.318 (n=1170)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6328 (IC base=+0.314)

- **PATRÓN** `volumen_regimen` > `1.2057` → IC=+0.346 (n=1170)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2057 (IC base=+0.314)

- **PATRÓN** `volumen_pendiente_norm` > `0.2929` → IC=+0.356 (n=485)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2929 (IC base=+0.314)

- **PATRÓN** `volumen_spike_ratio` < `1.4259` → IC=+0.325 (n=1107)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4259 (IC base=+0.314)

- **PATRÓN** `volumen_spike_ratio` > `2.1777` → IC=+0.321 (n=1503)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1777 (IC base=+0.314)

### GBM_LATE_15M_MULTIHORIZONTE
- **PATRÓN** `sigma_h` > `0.0129` → IC=+0.216 (n=7189)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0129 (IC base=+0.172)

- **PATRÓN** `drift_60min` |x|≤ `0.13` → IC=+0.192 (n=9482)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.96€ cuando `drift_60min` |x|≤ 0.13 (IC base=+0.172)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.182 (n=22338)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 5.0 (IC base=+0.172)

- **PATRÓN** `ibs_20min` > `0.5315` → IC=+0.227 (n=21541)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.5315 (IC base=+0.172)

- **PATRÓN** `dist_vwap_pct` > `0.1746` → IC=+0.203 (n=7979)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1746 (IC base=+0.172)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.694` → IC=+0.259 (n=4238)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.694 (IC base=+0.172)

- **PATRÓN** `volumen_regimen` < `1.1703` → IC=+0.152 (n=14377)

  - _Acción_: Kelly boost +0.76€ cuando `volumen_regimen` < 1.1703 (IC base=+0.172)

- **PATRÓN** `volumen_regimen` > `0.6176` → IC=+0.150 (n=14376)

  - _Acción_: Kelly boost +0.75€ cuando `volumen_regimen` > 0.6176 (IC base=+0.172)

- **PATRÓN** `volumen_pendiente_norm` > `0.2965` → IC=+0.210 (n=3118)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2965 (IC base=+0.172)

- **PATRÓN** `volumen_spike_ratio` > `2.63` → IC=+0.186 (n=7004)

  - _Acción_: Kelly boost +0.93€ cuando `volumen_spike_ratio` > 2.63 (IC base=+0.172)

- **PATRÓN** `sigma_h` < `0.0064` → IC=+0.195 (n=9579)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.97€ cuando `sigma_h` < 0.0064 (IC base=+0.188)

- **PATRÓN** `drift_60min` |x|≤ `0.0885` → IC=+0.224 (n=7256)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0885 (IC base=+0.188)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.212 (n=8129)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.188)

- **PATRÓN** `ibs_20min` < `0.4038` → IC=+0.247 (n=19130)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4038 (IC base=+0.188)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.333` → IC=+0.197 (n=3395)

  - _Acción_: Kelly boost +0.98€ cuando `sigma_ewma_delta_pct` > 9.333 (IC base=+0.188)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.472` → IC=+0.193 (n=19474)

  - _Acción_: Kelly boost +0.97€ cuando `sigma_ewma_delta_pct` < 2.472 (IC base=+0.188)

- **PATRÓN** `volumen_regimen` < `0.6985` → IC=+0.177 (n=6763)

  - _Acción_: Kelly boost +0.88€ cuando `volumen_regimen` < 0.6985 (IC base=+0.188)

- **PATRÓN** `volumen_pendiente_norm` > `0.2984` → IC=+0.220 (n=3282)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2984 (IC base=+0.188)

- **PATRÓN** `volumen_spike_ratio` > `2.6594` → IC=+0.199 (n=6951)

  - _Acción_: Kelly boost +0.99€ cuando `volumen_spike_ratio` > 2.6594 (IC base=+0.188)

### GBM_LATE_15M_MULTIHORIZONTE#BNB#15min
- **PATRÓN** `sigma_h` > `0.0115` → IC=+0.259 (n=1178)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0115 (IC base=+0.227)

- **PATRÓN** `drift_60min` |x|≤ `0.077` → IC=+0.261 (n=1178)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.077 (IC base=+0.227)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.233 (n=3680)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.227)

- **PATRÓN** `ibs_20min` > `0.9405` → IC=+0.288 (n=2354)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9405 (IC base=+0.227)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.845` → IC=+0.334 (n=861)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.845 (IC base=+0.227)

- **PATRÓN** `volumen_pendiente_norm` > `0.2845` → IC=+0.283 (n=523)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2845 (IC base=+0.227)

- **PATRÓN** `volumen_spike_ratio` < `1.8416` → IC=+0.224 (n=2259)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.8416 (IC base=+0.227)

- **PATRÓN** `volumen_spike_ratio` > `2.2634` → IC=+0.231 (n=1536)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2634 (IC base=+0.227)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.235 (n=3591)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.227)

- **PATRÓN** `sigma_h` < `0.0106` → IC=+0.256 (n=3050)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0106 (IC base=+0.252)

- **PATRÓN** `drift_60min` |x|≤ `0.1048` → IC=+0.304 (n=1342)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1048 (IC base=+0.252)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.257 (n=3163)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.252)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.257 (n=2074)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.252)

- **PATRÓN** `ibs_20min` < `0.0093` → IC=+0.306 (n=1018)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0093 (IC base=+0.252)

- **PATRÓN** `sigma_ewma_delta_pct` < `1.953` → IC=+0.258 (n=3027)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 1.953 (IC base=+0.252)

- **PATRÓN** `volumen_pendiente_norm` < `0.1016` → IC=+0.256 (n=2704)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1016 (IC base=+0.252)

- **PATRÓN** `volumen_pendiente_norm` > `0.3017` → IC=+0.273 (n=464)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3017 (IC base=+0.252)

- **PATRÓN** `volumen_spike_ratio` < `1.5538` → IC=+0.266 (n=1292)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5538 (IC base=+0.252)

- **PATRÓN** `volumen_spike_ratio` > `2.6907` → IC=+0.258 (n=979)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6907 (IC base=+0.252)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.261 (n=1996)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.03 (IC base=+0.252)

- **PATRÓN** `libro_liquidez` > `1977.7036` → IC=+0.252 (n=1383)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1977.7036 (IC base=+0.252)

### GBM_LATE_15M_MULTIHORIZONTE#BTC#15min
- **PATRÓN** `sigma_h` < `0.0035` → IC=+0.188 (n=1112)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.94€ cuando `sigma_h` < 0.0035 (IC base=+0.124)

- **PATRÓN** `drift_60min` |x|≤ `0.0978` → IC=+0.166 (n=1461)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.83€ cuando `drift_60min` |x|≤ 0.0978 (IC base=+0.124)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.141 (n=3444)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.70€ cuando `hora_utc` > 5.0 (IC base=+0.124)

- **PATRÓN** `ibs_20min` > `0.2385` → IC=+0.198 (n=3319)

  - _Acción_: Kelly boost +0.99€ cuando `ibs_20min` > 0.2385 (IC base=+0.124)

- **PATRÓN** `dist_vwap_pct` > `0.2023` → IC=+0.206 (n=1567)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2023 (IC base=+0.124)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.482` → IC=+0.200 (n=591)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 11.482 (IC base=+0.124)

- **PATRÓN** `volumen_regimen` < `0.8497` → IC=+0.133 (n=2213)

  - _Acción_: Kelly boost +0.66€ cuando `volumen_regimen` < 0.8497 (IC base=+0.124)

- **PATRÓN** `volumen_regimen` > `1.1872` → IC=+0.127 (n=1107)

  - _Acción_: Kelly boost +0.63€ cuando `volumen_regimen` > 1.1872 (IC base=+0.124)

- **PATRÓN** `volumen_pendiente_norm` > `0.2765` → IC=+0.173 (n=506)

  - _Acción_: Kelly boost +0.87€ cuando `volumen_pendiente_norm` > 0.2765 (IC base=+0.124)

- **PATRÓN** `volumen_spike_ratio` < `1.4122` → IC=+0.129 (n=1091)

  - _Acción_: Kelly boost +0.64€ cuando `volumen_spike_ratio` < 1.4122 (IC base=+0.124)

- **PATRÓN** `volumen_spike_ratio` > `2.4677` → IC=+0.142 (n=1092)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_spike_ratio` > 2.4677 (IC base=+0.124)

- **PATRÓN** `ballena_activa_n` < `373.0` → IC=+0.126 (n=3246)

  - _Acción_: Kelly boost +0.63€ cuando `ballena_activa_n` < 373.0 (IC base=+0.124)

- **PATRÓN** `sigma_h` < `0.0063` → IC=+0.181 (n=3188)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.91€ cuando `sigma_h` < 0.0063 (IC base=+0.160)

- **PATRÓN** `drift_60min` |x|≤ `0.2749` → IC=+0.178 (n=3188)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.89€ cuando `drift_60min` |x|≤ 0.2749 (IC base=+0.160)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.186 (n=1359)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.93€ cuando `hora_utc` > 17.0 (IC base=+0.160)

- **PATRÓN** `ibs_20min` < `0.6123` → IC=+0.215 (n=3622)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6123 (IC base=+0.160)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.792` → IC=+0.190 (n=669)

  - _Acción_: Kelly boost +0.95€ cuando `sigma_ewma_delta_pct` > 10.792 (IC base=+0.160)

- **PATRÓN** `sigma_ewma_delta_pct` < `4.001` → IC=+0.161 (n=3195)

  - _Acción_: Kelly boost +0.80€ cuando `sigma_ewma_delta_pct` < 4.001 (IC base=+0.160)

- **PATRÓN** `volumen_regimen` < `0.6343` → IC=+0.186 (n=1208)

  - _Acción_: Kelly boost +0.93€ cuando `volumen_regimen` < 0.6343 (IC base=+0.160)

- **PATRÓN** `volumen_pendiente_norm` < `0.0963` → IC=+0.160 (n=3213)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_pendiente_norm` < 0.0963 (IC base=+0.160)

- **PATRÓN** `volumen_spike_ratio` < `2.4922` → IC=+0.162 (n=3493)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_spike_ratio` < 2.4922 (IC base=+0.160)

- **PATRÓN** `ballena_activa_n` < `167.0` → IC=+0.211 (n=1157)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 167.0 (IC base=+0.160)

### GBM_LATE_15M_MULTIHORIZONTE#DOGE#15min
- **PATRÓN** `sigma_h` > `0.0121` → IC=+0.232 (n=1648)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0121 (IC base=+0.211)

- **PATRÓN** `drift_60min` |x|≤ `0.2629` → IC=+0.234 (n=2424)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.2629 (IC base=+0.211)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.219 (n=3801)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.211)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.286 (n=1936)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.211)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.987` → IC=+0.300 (n=865)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.987 (IC base=+0.211)

- **PATRÓN** `volumen_pendiente_norm` > `0.351` → IC=+0.237 (n=520)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.351 (IC base=+0.211)

- **PATRÓN** `volumen_spike_ratio` > `2.1821` → IC=+0.220 (n=2373)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1821 (IC base=+0.211)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.212 (n=4113)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.211)

- **PATRÓN** `libro_liquidez` > `2009.87` → IC=+0.222 (n=1212)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2009.87 (IC base=+0.211)

- **PATRÓN** `sigma_h` < `0.0113` → IC=+0.241 (n=2924)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0113 (IC base=+0.237)

- **PATRÓN** `sigma_h` > `0.0073` → IC=+0.238 (n=3322)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0073 (IC base=+0.237)

- **PATRÓN** `drift_60min` |x|≤ `0.1429` → IC=+0.276 (n=1461)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1429 (IC base=+0.237)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.271 (n=1257)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.237)

- **PATRÓN** `ibs_20min` < `0.0498` → IC=+0.287 (n=1461)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0498 (IC base=+0.237)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.61` → IC=+0.281 (n=432)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.61 (IC base=+0.237)

- **PATRÓN** `volumen_pendiente_norm` > `0.3522` → IC=+0.276 (n=552)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3522 (IC base=+0.237)

- **PATRÓN** `volumen_spike_ratio` > `2.1818` → IC=+0.252 (n=2151)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1818 (IC base=+0.237)

- **PATRÓN** `libro_liquidez` > `2000.5776` → IC=+0.253 (n=1107)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2000.5776 (IC base=+0.237)

### GBM_LATE_15M_MULTIHORIZONTE#ETH#15min
- **PATRÓN** `sigma_h` < `0.004` → IC=+0.187 (n=1191)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.94€ cuando `sigma_h` < 0.004 (IC base=+0.127)

- **PATRÓN** `drift_60min` |x|≤ `0.0838` → IC=+0.169 (n=1190)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.84€ cuando `drift_60min` |x|≤ 0.0838 (IC base=+0.127)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.137 (n=3676)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.68€ cuando `hora_utc` > 5.0 (IC base=+0.127)

- **PATRÓN** `ibs_20min` > `0.2368` → IC=+0.188 (n=3563)

  - _Acción_: Kelly boost +0.94€ cuando `ibs_20min` > 0.2368 (IC base=+0.127)

- **PATRÓN** `dist_vwap_pct` > `0.1552` → IC=+0.189 (n=1982)

  - _Acción_: Kelly boost +0.95€ cuando `dist_vwap_pct` > 0.1552 (IC base=+0.127)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.255` → IC=+0.205 (n=608)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 11.255 (IC base=+0.127)

- **PATRÓN** `volumen_regimen` < `0.8339` → IC=+0.139 (n=2376)

  - _Acción_: Kelly boost +0.70€ cuando `volumen_regimen` < 0.8339 (IC base=+0.127)

- **PATRÓN** `volumen_pendiente_norm` > `0.2887` → IC=+0.188 (n=540)

  - _Acción_: Kelly boost +0.94€ cuando `volumen_pendiente_norm` > 0.2887 (IC base=+0.127)

- **PATRÓN** `volumen_spike_ratio` > `2.5163` → IC=+0.141 (n=1163)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_spike_ratio` > 2.5163 (IC base=+0.127)

- **PATRÓN** `libro_liquidez` > `6902.1329` → IC=+0.199 (n=1615)

  - _Acción_: Kelly boost +0.99€ cuando `libro_liquidez` > 6902.1329 (IC base=+0.127)

- **PATRÓN** `ballena_activa_n` < `124.0` → IC=+0.127 (n=3503)

  - _Acción_: Kelly boost +0.64€ cuando `ballena_activa_n` < 124.0 (IC base=+0.127)

- **PATRÓN** `sigma_h` < `0.0059` → IC=+0.176 (n=2557)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.88€ cuando `sigma_h` < 0.0059 (IC base=+0.139)

- **PATRÓN** `drift_60min` |x|≤ `0.4489` → IC=+0.155 (n=3835)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.77€ cuando `drift_60min` |x|≤ 0.4489 (IC base=+0.139)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.169 (n=1844)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.84€ cuando `hora_utc` > 15.0 (IC base=+0.139)

- **PATRÓN** `ibs_20min` < `0.667` → IC=+0.194 (n=3835)

  - _Acción_: Kelly boost +0.97€ cuando `ibs_20min` < 0.667 (IC base=+0.139)

- **PATRÓN** `dist_vwap_pct` < `0.1796` → IC=+0.162 (n=3955)

  - _Acción_: Kelly boost +0.81€ cuando `dist_vwap_pct` < 0.1796 (IC base=+0.139)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.474` → IC=+0.152 (n=1306)

  - _Acción_: Kelly boost +0.76€ cuando `sigma_ewma_delta_pct` > 6.474 (IC base=+0.139)

- **PATRÓN** `volumen_regimen` < `0.8509` → IC=+0.157 (n=2557)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_regimen` < 0.8509 (IC base=+0.139)

- **PATRÓN** `volumen_pendiente_norm` > `0.2957` → IC=+0.171 (n=579)

  - _Acción_: Kelly boost +0.86€ cuando `volumen_pendiente_norm` > 0.2957 (IC base=+0.139)

- **PATRÓN** `volumen_spike_ratio` < `1.8074` → IC=+0.141 (n=2444)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_spike_ratio` < 1.8074 (IC base=+0.139)

- **PATRÓN** `volumen_spike_ratio` > `1.4171` → IC=+0.140 (n=3663)

  - _Acción_: Kelly boost +0.70€ cuando `volumen_spike_ratio` > 1.4171 (IC base=+0.139)

- **PATRÓN** `libro_liquidez` > `6684.4328` → IC=+0.194 (n=1739)

  - _Acción_: Kelly boost +0.97€ cuando `libro_liquidez` > 6684.4328 (IC base=+0.139)

- **PATRÓN** `ballena_activa_n` < `46.0` → IC=+0.180 (n=1226)

  - _Acción_: Kelly boost +0.90€ cuando `ballena_activa_n` < 46.0 (IC base=+0.139)

### GBM_LATE_15M_MULTIHORIZONTE#SOL#15min
- **PATRÓN** `sigma_h` > `0.0101` → IC=+0.156 (n=2644)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.78€ cuando `sigma_h` > 0.0101 (IC base=+0.122)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.135 (n=4064)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.67€ cuando `hora_utc` > 5.0 (IC base=+0.122)

- **PATRÓN** `ibs_20min` > `0.4717` → IC=+0.205 (n=3960)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.4717 (IC base=+0.122)

- **PATRÓN** `dist_vwap_pct` > `0.8018` → IC=+0.212 (n=988)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.8018 (IC base=+0.122)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.862` → IC=+0.277 (n=828)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.862 (IC base=+0.122)

- **PATRÓN** `volumen_regimen` < `1.1668` → IC=+0.132 (n=3961)

  - _Acción_: Kelly boost +0.66€ cuando `volumen_regimen` < 1.1668 (IC base=+0.122)

- **PATRÓN** `volumen_regimen` > `0.6206` → IC=+0.125 (n=3960)

  - _Acción_: Kelly boost +0.62€ cuando `volumen_regimen` > 0.6206 (IC base=+0.122)

- **PATRÓN** `volumen_pendiente_norm` < `0.1645` → IC=+0.124 (n=4040)

  - _Acción_: Kelly boost +0.62€ cuando `volumen_pendiente_norm` < 0.1645 (IC base=+0.122)

- **PATRÓN** `volumen_pendiente_norm` > `0.286` → IC=+0.132 (n=553)

  - _Acción_: Kelly boost +0.66€ cuando `volumen_pendiente_norm` > 0.286 (IC base=+0.122)

- **PATRÓN** `volumen_spike_ratio` < `1.8118` → IC=+0.127 (n=2567)

  - _Acción_: Kelly boost +0.64€ cuando `volumen_spike_ratio` < 1.8118 (IC base=+0.122)

- **PATRÓN** `libro_liquidez` > `2699.9007` → IC=+0.200 (n=1796)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2699.9007 (IC base=+0.122)

- **PATRÓN** `sigma_h` < `0.0113` → IC=+0.154 (n=3690)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.77€ cuando `sigma_h` < 0.0113 (IC base=+0.128)

- **PATRÓN** `drift_60min` |x|≤ `0.1236` → IC=+0.177 (n=1397)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.88€ cuando `drift_60min` |x|≤ 0.1236 (IC base=+0.128)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.144 (n=4285)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.72€ cuando `hora_utc` > 5.0 (IC base=+0.128)

- **PATRÓN** `ibs_20min` < `0.4872` → IC=+0.241 (n=3687)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4872 (IC base=+0.128)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.203` → IC=+0.149 (n=3710)

  - _Acción_: Kelly boost +0.74€ cuando `sigma_ewma_delta_pct` < 2.203 (IC base=+0.128)

- **PATRÓN** `volumen_regimen` < `1.1856` → IC=+0.132 (n=4189)

  - _Acción_: Kelly boost +0.66€ cuando `volumen_regimen` < 1.1856 (IC base=+0.128)

- **PATRÓN** `volumen_pendiente_norm` > `0.283` → IC=+0.162 (n=601)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_pendiente_norm` > 0.283 (IC base=+0.128)

- **PATRÓN** `volumen_spike_ratio` < `1.4464` → IC=+0.144 (n=1331)

  - _Acción_: Kelly boost +0.72€ cuando `volumen_spike_ratio` < 1.4464 (IC base=+0.128)

- **PATRÓN** `volumen_spike_ratio` > `2.5164` → IC=+0.138 (n=1331)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_spike_ratio` > 2.5164 (IC base=+0.128)

- **PATRÓN** `libro_liquidez` > `2603.2858` → IC=+0.195 (n=1899)

  - _Acción_: Kelly boost +0.97€ cuando `libro_liquidez` > 2603.2858 (IC base=+0.128)

### GBM_LATE_15M_MULTIHORIZONTE#XRP#15min
- **PATRÓN** `sigma_h` > `0.0104` → IC=+0.243 (n=3535)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0104 (IC base=+0.223)

- **PATRÓN** `drift_60min` |x|≤ `0.1696` → IC=+0.235 (n=1556)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1696 (IC base=+0.223)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.226 (n=3673)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.223)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.225 (n=3184)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.223)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.293 (n=1654)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.223)

- **PATRÓN** `dist_vwap_pct` > `0.1888` → IC=+0.231 (n=2134)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1888 (IC base=+0.223)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.341` → IC=+0.276 (n=889)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.341 (IC base=+0.223)

- **PATRÓN** `volumen_regimen` > `0.6153` → IC=+0.231 (n=3536)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6153 (IC base=+0.223)

- **PATRÓN** `volumen_pendiente_norm` > `0.2928` → IC=+0.262 (n=486)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2928 (IC base=+0.223)

- **PATRÓN** `volumen_spike_ratio` > `2.5276` → IC=+0.235 (n=1153)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.5276 (IC base=+0.223)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.224 (n=4373)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.223)

- **PATRÓN** `libro_liquidez` > `2646.4017` → IC=+0.229 (n=2357)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2646.4017 (IC base=+0.223)

- **PATRÓN** `sigma_h` > `0.0098` → IC=+0.243 (n=3725)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0098 (IC base=+0.237)

- **PATRÓN** `drift_60min` |x|≤ `0.6217` → IC=+0.246 (n=3725)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.6217 (IC base=+0.237)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.251 (n=1828)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.237)

- **PATRÓN** `ibs_20min` < `0.0417` → IC=+0.298 (n=1639)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0417 (IC base=+0.237)

- **PATRÓN** `dist_vwap_pct` > `1.2313` → IC=+0.253 (n=301)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.2313 (IC base=+0.237)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.858` → IC=+0.271 (n=698)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.858 (IC base=+0.237)

- **PATRÓN** `volumen_regimen` < `0.8624` → IC=+0.240 (n=2483)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8624 (IC base=+0.237)

- **PATRÓN** `volumen_regimen` > `1.0483` → IC=+0.242 (n=1689)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0483 (IC base=+0.237)

- **PATRÓN** `volumen_pendiente_norm` > `0.2921` → IC=+0.292 (n=532)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2921 (IC base=+0.237)

- **PATRÓN** `volumen_spike_ratio` < `1.8597` → IC=+0.235 (n=2363)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.8597 (IC base=+0.237)

- **PATRÓN** `volumen_spike_ratio` > `1.5634` → IC=+0.238 (n=3166)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5634 (IC base=+0.237)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.238 (n=4537)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.237)

- **PATRÓN** `libro_liquidez` > `3004.8944` → IC=+0.237 (n=1242)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3004.8944 (IC base=+0.237)

### GBM_LATE_15M_PYCONFIRMADO
- **PATRÓN** `sigma_h` < `0.0045` → IC=+0.195 (n=1920)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.98€ cuando `sigma_h` < 0.0045 (IC base=+0.150)

- **PATRÓN** `drift_60min` |x|≤ `0.1505` → IC=+0.168 (n=2528)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.84€ cuando `drift_60min` |x|≤ 0.1505 (IC base=+0.150)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.182 (n=2786)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 15.0 (IC base=+0.150)

- **PATRÓN** `ibs_20min` > `0.4114` → IC=+0.195 (n=5133)

  - _Acción_: Kelly boost +0.97€ cuando `ibs_20min` > 0.4114 (IC base=+0.150)

- **PATRÓN** `dist_vwap_pct` > `0.9344` → IC=+0.179 (n=846)

  - _Acción_: Kelly boost +0.90€ cuando `dist_vwap_pct` > 0.9344 (IC base=+0.150)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.441` → IC=+0.213 (n=911)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.441 (IC base=+0.150)

- **PATRÓN** `volumen_regimen` < `0.851` → IC=+0.160 (n=3494)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_regimen` < 0.851 (IC base=+0.150)

- **PATRÓN** `volumen_regimen` > `1.1853` → IC=+0.156 (n=1746)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_regimen` > 1.1853 (IC base=+0.150)

- **PATRÓN** `volumen_pendiente_norm` > `0.156` → IC=+0.167 (n=1474)

  - _Acción_: Kelly boost +0.84€ cuando `volumen_pendiente_norm` > 0.156 (IC base=+0.150)

- **PATRÓN** `volumen_spike_ratio` < `2.5152` → IC=+0.151 (n=5620)

  - _Acción_: Kelly boost +0.76€ cuando `volumen_spike_ratio` < 2.5152 (IC base=+0.150)

- **PATRÓN** `volumen_spike_ratio` > `1.8181` → IC=+0.153 (n=3746)

  - _Acción_: Kelly boost +0.77€ cuando `volumen_spike_ratio` > 1.8181 (IC base=+0.150)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.152 (n=6222)

  - _Acción_: Kelly boost +0.76€ cuando `libro_spread` < 0.02 (IC base=+0.150)

- **PATRÓN** `libro_liquidez` > `7317.467` → IC=+0.177 (n=2605)

  - _Acción_: Kelly boost +0.89€ cuando `libro_liquidez` > 7317.467 (IC base=+0.150)

- **PATRÓN** `ibs_20min` < `0.5939` → IC=+0.156 (n=5558)

  - _Acción_: Kelly boost +0.78€ cuando `ibs_20min` < 0.5939 (IC base=+0.105)

- **PATRÓN** `ballena_activa_n` < `42.0` → IC=+0.136 (n=4141)

  - _Acción_: Kelly boost +0.68€ cuando `ballena_activa_n` < 42.0 (IC base=+0.105)

### GBM_LATE_15M_PYCONFIRMADO#BTC#15min
- **PATRÓN** `sigma_h` < `0.0031` → IC=+0.215 (n=490)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0031 (IC base=+0.176)

- **PATRÓN** `drift_60min` |x|≤ `0.0857` → IC=+0.221 (n=489)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0857 (IC base=+0.176)

- **PATRÓN** `hora_utc` > `8.0` → IC=+0.205 (n=1325)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 8.0 (IC base=+0.176)

- **PATRÓN** `ibs_20min` > `0.3216` → IC=+0.218 (n=1309)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.3216 (IC base=+0.176)

- **PATRÓN** `dist_vwap_pct` > `0.1976` → IC=+0.210 (n=556)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1976 (IC base=+0.176)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.728` → IC=+0.221 (n=274)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.728 (IC base=+0.176)

- **PATRÓN** `volumen_regimen` < `0.8571` → IC=+0.190 (n=977)

  - _Acción_: Kelly boost +0.95€ cuando `volumen_regimen` < 0.8571 (IC base=+0.176)

- **PATRÓN** `volumen_pendiente_norm` < `0.1488` → IC=+0.177 (n=1554)

  - _Acción_: Kelly boost +0.88€ cuando `volumen_pendiente_norm` < 0.1488 (IC base=+0.176)

- **PATRÓN** `volumen_pendiente_norm` > `0.0903` → IC=+0.191 (n=503)

  - _Acción_: Kelly boost +0.96€ cuando `volumen_pendiente_norm` > 0.0903 (IC base=+0.176)

- **PATRÓN** `volumen_spike_ratio` < `2.1608` → IC=+0.187 (n=1269)

  - _Acción_: Kelly boost +0.93€ cuando `volumen_spike_ratio` < 2.1608 (IC base=+0.176)

- **PATRÓN** `volumen_spike_ratio` > `1.4016` → IC=+0.177 (n=1442)

  - _Acción_: Kelly boost +0.89€ cuando `volumen_spike_ratio` > 1.4016 (IC base=+0.176)

- **PATRÓN** `libro_liquidez` > `15228.0272` → IC=+0.209 (n=665)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 15228.0272 (IC base=+0.176)

- **PATRÓN** `sigma_h` < `0.0034` → IC=+0.156 (n=599)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.78€ cuando `sigma_h` < 0.0034 (IC base=+0.089)

- **PATRÓN** `ibs_20min` < `0.2067` → IC=+0.199 (n=789)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.2067 (IC base=+0.089)

- **PATRÓN** `ballena_activa_n` < `218.0` → IC=+0.159 (n=1177)

  - _Acción_: Kelly boost +0.80€ cuando `ballena_activa_n` < 218.0 (IC base=+0.089)

### GBM_LATE_15M_PYCONFIRMADO#ETH#15min
- **PATRÓN** `sigma_h` < `0.0038` → IC=+0.235 (n=572)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0038 (IC base=+0.147)

- **PATRÓN** `drift_60min` |x|≤ `0.1383` → IC=+0.162 (n=753)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.81€ cuando `drift_60min` |x|≤ 0.1383 (IC base=+0.147)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.163 (n=1776)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.82€ cuando `hora_utc` > 5.0 (IC base=+0.147)

- **PATRÓN** `ibs_20min` > `0.765` → IC=+0.261 (n=776)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.765 (IC base=+0.147)

- **PATRÓN** `dist_vwap_pct` > `0.1633` → IC=+0.168 (n=804)

  - _Acción_: Kelly boost +0.84€ cuando `dist_vwap_pct` > 0.1633 (IC base=+0.147)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.086` → IC=+0.199 (n=244)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 10.086 (IC base=+0.147)

- **PATRÓN** `volumen_regimen` < `0.8289` → IC=+0.158 (n=1141)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_regimen` < 0.8289 (IC base=+0.147)

- **PATRÓN** `volumen_pendiente_norm` > `0.2706` → IC=+0.197 (n=229)

  - _Acción_: Kelly boost +0.98€ cuando `volumen_pendiente_norm` > 0.2706 (IC base=+0.147)

- **PATRÓN** `volumen_spike_ratio` > `1.7736` → IC=+0.164 (n=1125)

  - _Acción_: Kelly boost +0.82€ cuando `volumen_spike_ratio` > 1.7736 (IC base=+0.147)

- **PATRÓN** `libro_liquidez` > `7640.8642` → IC=+0.172 (n=776)

  - _Acción_: Kelly boost +0.86€ cuando `libro_liquidez` > 7640.8642 (IC base=+0.147)

- **PATRÓN** `ballena_activa_n` < `36.0` → IC=+0.148 (n=736)

  - _Acción_: Kelly boost +0.74€ cuando `ballena_activa_n` < 36.0 (IC base=+0.147)

- **PATRÓN** `sigma_h` < `0.0046` → IC=+0.137 (n=759)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.69€ cuando `sigma_h` < 0.0046 (IC base=+0.103)

- **PATRÓN** `ibs_20min` < `0.1925` → IC=+0.204 (n=759)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.1925 (IC base=+0.103)

- **PATRÓN** `volumen_regimen` < `0.6748` → IC=+0.133 (n=760)

  - _Acción_: Kelly boost +0.66€ cuando `volumen_regimen` < 0.6748 (IC base=+0.103)

- **PATRÓN** `libro_liquidez` > `7554.489` → IC=+0.157 (n=782)

  - _Acción_: Kelly boost +0.78€ cuando `libro_liquidez` > 7554.489 (IC base=+0.103)

- **PATRÓN** `ballena_activa_n` < `39.0` → IC=+0.142 (n=749)

  - _Acción_: Kelly boost +0.71€ cuando `ballena_activa_n` < 39.0 (IC base=+0.103)

### GBM_LATE_15M_PYCONFIRMADO#SOL#15min
- **PATRÓN** `sigma_h` < `0.0074` → IC=+0.154 (n=513)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.77€ cuando `sigma_h` < 0.0074 (IC base=+0.126)

- **PATRÓN** `sigma_h` > `0.0131` → IC=+0.130 (n=512)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.65€ cuando `sigma_h` > 0.0131 (IC base=+0.126)

- **PATRÓN** `hora_utc` > `11.0` → IC=+0.161 (n=1076)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.80€ cuando `hora_utc` > 11.0 (IC base=+0.126)

- **PATRÓN** `ibs_20min` > `0.5357` → IC=+0.195 (n=1368)

  - _Acción_: Kelly boost +0.97€ cuando `ibs_20min` > 0.5357 (IC base=+0.126)

- **PATRÓN** `dist_vwap_pct` > `1.0603` → IC=+0.158 (n=267)

  - _Acción_: Kelly boost +0.79€ cuando `dist_vwap_pct` > 1.0603 (IC base=+0.126)

- **PATRÓN** `sigma_ewma_delta_pct` > `4.884` → IC=+0.225 (n=572)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 4.884 (IC base=+0.126)

- **PATRÓN** `volumen_regimen` < `0.8649` → IC=+0.138 (n=1020)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_regimen` < 0.8649 (IC base=+0.126)

- **PATRÓN** `volumen_regimen` > `0.6978` → IC=+0.129 (n=1367)

  - _Acción_: Kelly boost +0.64€ cuando `volumen_regimen` > 0.6978 (IC base=+0.126)

- **PATRÓN** `volumen_pendiente_norm` > `0.2253` → IC=+0.153 (n=266)

  - _Acción_: Kelly boost +0.76€ cuando `volumen_pendiente_norm` > 0.2253 (IC base=+0.126)

- **PATRÓN** `volumen_spike_ratio` < `1.4321` → IC=+0.153 (n=496)

  - _Acción_: Kelly boost +0.76€ cuando `volumen_spike_ratio` < 1.4321 (IC base=+0.126)

- **PATRÓN** `volumen_spike_ratio` > `2.1683` → IC=+0.131 (n=675)

  - _Acción_: Kelly boost +0.65€ cuando `volumen_spike_ratio` > 2.1683 (IC base=+0.126)

- **PATRÓN** `libro_liquidez` > `3060.0718` → IC=+0.150 (n=510)

  - _Acción_: Kelly boost +0.75€ cuando `libro_liquidez` > 3060.0718 (IC base=+0.126)

- **PATRÓN** `ibs_20min` < `0.3804` → IC=+0.193 (n=1137)

  - _Acción_: Kelly boost +0.96€ cuando `ibs_20min` < 0.3804 (IC base=+0.083)

- **PATRÓN** `libro_liquidez` > `2755.7226` → IC=+0.177 (n=773)

  - _Acción_: Kelly boost +0.89€ cuando `libro_liquidez` > 2755.7226 (IC base=+0.083)

### GBM_LATE_15M_PYCONFIRMADO#XRP#15min
- **PATRÓN** `sigma_h` > `0.0141` → IC=+0.218 (n=356)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0141 (IC base=+0.160)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.211 (n=247)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.160)

- **PATRÓN** `ibs_20min` < `0.7143` → IC=+0.171 (n=357)

  - _Acción_: Kelly boost +0.86€ cuando `ibs_20min` < 0.7143 (IC base=+0.160)

- **PATRÓN** `ibs_20min` > `0.9523` → IC=+0.178 (n=178)

  - _Acción_: Kelly boost +0.89€ cuando `ibs_20min` > 0.9523 (IC base=+0.160)

- **PATRÓN** `dist_vwap_pct` > `0.2435` → IC=+0.177 (n=258)

  - _Acción_: Kelly boost +0.88€ cuando `dist_vwap_pct` > 0.2435 (IC base=+0.160)

- **PATRÓN** `sigma_ewma_delta_pct` < `5.467` → IC=+0.171 (n=542)

  - _Acción_: Kelly boost +0.85€ cuando `sigma_ewma_delta_pct` < 5.467 (IC base=+0.160)

- **PATRÓN** `volumen_regimen` > `1.1814` → IC=+0.239 (n=178)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.1814 (IC base=+0.160)

- **PATRÓN** `volumen_pendiente_norm` < `0.2473` → IC=+0.179 (n=577)

  - _Acción_: Kelly boost +0.89€ cuando `volumen_pendiente_norm` < 0.2473 (IC base=+0.160)

- **PATRÓN** `volumen_pendiente_norm` > `0.1049` → IC=+0.172 (n=181)

  - _Acción_: Kelly boost +0.86€ cuando `volumen_pendiente_norm` > 0.1049 (IC base=+0.160)

- **PATRÓN** `volumen_spike_ratio` < `2.5488` → IC=+0.178 (n=504)

  - _Acción_: Kelly boost +0.89€ cuando `volumen_spike_ratio` < 2.5488 (IC base=+0.160)

- **PATRÓN** `volumen_spike_ratio` > `1.4391` → IC=+0.166 (n=504)

  - _Acción_: Kelly boost +0.83€ cuando `volumen_spike_ratio` > 1.4391 (IC base=+0.160)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.169 (n=663)

  - _Acción_: Kelly boost +0.85€ cuando `libro_spread` < 0.04 (IC base=+0.160)

- **PATRÓN** `sigma_h` > `0.0104` → IC=+0.188 (n=603)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.94€ cuando `sigma_h` > 0.0104 (IC base=+0.172)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.194 (n=547)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.97€ cuando `hora_utc` > 7.0 (IC base=+0.172)

- **PATRÓN** `ibs_20min` > `0.1942` → IC=+0.175 (n=539)

  - _Acción_: Kelly boost +0.87€ cuando `ibs_20min` > 0.1942 (IC base=+0.172)

- **PATRÓN** `dist_vwap_pct` > `1.2295` → IC=+0.303 (n=69)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.2295 (IC base=+0.172)

- **PATRÓN** `volumen_regimen` < `1.054` → IC=+0.190 (n=530)

  - _Acción_: Kelly boost +0.95€ cuando `volumen_regimen` < 1.054 (IC base=+0.172)

- **PATRÓN** `volumen_pendiente_norm` < `0.1092` → IC=+0.184 (n=571)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_pendiente_norm` < 0.1092 (IC base=+0.172)

- **PATRÓN** `volumen_pendiente_norm` > `0.2383` → IC=+0.211 (n=102)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2383 (IC base=+0.172)

- **PATRÓN** `volumen_spike_ratio` < `1.4768` → IC=+0.219 (n=194)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4768 (IC base=+0.172)

- **PATRÓN** `volumen_spike_ratio` > `2.6395` → IC=+0.179 (n=194)

  - _Acción_: Kelly boost +0.89€ cuando `volumen_spike_ratio` > 2.6395 (IC base=+0.172)

### GBM_LATE_15M_TARDIO
- **PATRÓN** `sigma_h` > `0.013` → IC=+0.221 (n=9561)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.013 (IC base=+0.180)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.188 (n=29936)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.94€ cuando `hora_utc` > 5.0 (IC base=+0.180)

- **PATRÓN** `ibs_20min` > `0.4204` → IC=+0.222 (n=28663)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.4204 (IC base=+0.180)

- **PATRÓN** `dist_vwap_pct` > `0.9767` → IC=+0.212 (n=3177)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.9767 (IC base=+0.180)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.859` → IC=+0.258 (n=7053)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.859 (IC base=+0.180)

- **PATRÓN** `volumen_regimen` < `1.2111` → IC=+0.159 (n=19344)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_regimen` < 1.2111 (IC base=+0.180)

- **PATRÓN** `volumen_pendiente_norm` > `0.2952` → IC=+0.221 (n=3778)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2952 (IC base=+0.180)

- **PATRÓN** `volumen_spike_ratio` > `2.661` → IC=+0.194 (n=9355)

  - _Acción_: Kelly boost +0.97€ cuando `volumen_spike_ratio` > 2.661 (IC base=+0.180)

- **PATRÓN** `sigma_h` > `0.0126` → IC=+0.212 (n=8929)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0126 (IC base=+0.201)

- **PATRÓN** `drift_60min` |x|≤ `0.1165` → IC=+0.205 (n=8932)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1165 (IC base=+0.201)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.222 (n=9990)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.201)

- **PATRÓN** `ibs_20min` < `0.4894` → IC=+0.253 (n=23568)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4894 (IC base=+0.201)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.318` → IC=+0.207 (n=26330)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 3.318 (IC base=+0.201)

- **PATRÓN** `volumen_regimen` < `0.6243` → IC=+0.186 (n=5978)

  - _Acción_: Kelly boost +0.93€ cuando `volumen_regimen` < 0.6243 (IC base=+0.201)

- **PATRÓN** `volumen_pendiente_norm` > `0.2963` → IC=+0.254 (n=3678)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2963 (IC base=+0.201)

- **PATRÓN** `volumen_spike_ratio` > `2.6521` → IC=+0.214 (n=8615)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6521 (IC base=+0.201)

### GBM_LATE_15M_TARDIO#BNB#15min
- **PATRÓN** `sigma_h` > `0.0087` → IC=+0.255 (n=3039)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0087 (IC base=+0.233)

- **PATRÓN** `drift_60min` |x|≤ `0.3168` → IC=+0.233 (n=4010)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.3168 (IC base=+0.233)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.237 (n=4787)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.233)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.234 (n=3054)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.233)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.311 (n=1808)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.233)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.04` → IC=+0.296 (n=3001)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 2.04 (IC base=+0.233)

- **PATRÓN** `volumen_pendiente_norm` > `0.2339` → IC=+0.281 (n=807)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2339 (IC base=+0.233)

- **PATRÓN** `volumen_spike_ratio` > `2.2998` → IC=+0.243 (n=2005)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2998 (IC base=+0.233)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.245 (n=4595)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.233)

- **PATRÓN** `libro_liquidez` > `2074.0044` → IC=+0.234 (n=1519)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2074.0044 (IC base=+0.233)

- **PATRÓN** `sigma_h` < `0.011` → IC=+0.266 (n=4233)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.011 (IC base=+0.264)

- **PATRÓN** `drift_60min` |x|≤ `0.1314` → IC=+0.289 (n=1863)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1314 (IC base=+0.264)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.275 (n=1572)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.264)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.266 (n=2833)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.264)

- **PATRÓN** `ibs_20min` < `0.4706` → IC=+0.286 (n=3723)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4706 (IC base=+0.264)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.027` → IC=+0.269 (n=4409)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 2.027 (IC base=+0.264)

- **PATRÓN** `volumen_pendiente_norm` < `0.1011` → IC=+0.266 (n=3889)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1011 (IC base=+0.264)

- **PATRÓN** `volumen_pendiente_norm` > `0.2932` → IC=+0.291 (n=587)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2932 (IC base=+0.264)

- **PATRÓN** `volumen_spike_ratio` > `2.6495` → IC=+0.276 (n=1362)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6495 (IC base=+0.264)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.271 (n=2749)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.03 (IC base=+0.264)

### GBM_LATE_15M_TARDIO#BTC#15min
- **PATRÓN** `sigma_h` < `0.004` → IC=+0.170 (n=2088)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.85€ cuando `sigma_h` < 0.004 (IC base=+0.137)

- **PATRÓN** `drift_60min` |x|≤ `0.0877` → IC=+0.141 (n=1581)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.71€ cuando `drift_60min` |x|≤ 0.0877 (IC base=+0.137)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.149 (n=4933)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.75€ cuando `hora_utc` > 5.0 (IC base=+0.137)

- **PATRÓN** `ibs_20min` > `0.2844` → IC=+0.196 (n=4235)

  - _Acción_: Kelly boost +0.98€ cuando `ibs_20min` > 0.2844 (IC base=+0.137)

- **PATRÓN** `dist_vwap_pct` > `0.7679` → IC=+0.207 (n=760)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7679 (IC base=+0.137)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.003` → IC=+0.173 (n=735)

  - _Acción_: Kelly boost +0.86€ cuando `sigma_ewma_delta_pct` > 11.003 (IC base=+0.137)

- **PATRÓN** `volumen_regimen` < `0.6316` → IC=+0.151 (n=1581)

  - _Acción_: Kelly boost +0.76€ cuando `volumen_regimen` < 0.6316 (IC base=+0.137)

- **PATRÓN** `volumen_regimen` > `1.06` → IC=+0.141 (n=2150)

  - _Acción_: Kelly boost +0.70€ cuando `volumen_regimen` > 1.06 (IC base=+0.137)

- **PATRÓN** `volumen_pendiente_norm` > `0.2735` → IC=+0.194 (n=661)

  - _Acción_: Kelly boost +0.97€ cuando `volumen_pendiente_norm` > 0.2735 (IC base=+0.137)

- **PATRÓN** `volumen_spike_ratio` < `2.1727` → IC=+0.142 (n=4108)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_spike_ratio` < 2.1727 (IC base=+0.137)

- **PATRÓN** `volumen_spike_ratio` > `1.5228` → IC=+0.142 (n=4171)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_spike_ratio` > 1.5228 (IC base=+0.137)

- **PATRÓN** `ballena_activa_n` < `280.0` → IC=+0.147 (n=3096)

  - _Acción_: Kelly boost +0.74€ cuando `ballena_activa_n` < 280.0 (IC base=+0.137)

- **PATRÓN** `sigma_h` < `0.005` → IC=+0.179 (n=2772)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.90€ cuando `sigma_h` < 0.005 (IC base=+0.152)

- **PATRÓN** `drift_60min` |x|≤ `0.0874` → IC=+0.176 (n=1385)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.88€ cuando `drift_60min` |x|≤ 0.0874 (IC base=+0.152)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.175 (n=1533)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.87€ cuando `hora_utc` > 17.0 (IC base=+0.152)

- **PATRÓN** `ibs_20min` < `0.3189` → IC=+0.237 (n=2770)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3189 (IC base=+0.152)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.983` → IC=+0.154 (n=1946)

  - _Acción_: Kelly boost +0.77€ cuando `sigma_ewma_delta_pct` > 2.983 (IC base=+0.152)

- **PATRÓN** `sigma_ewma_delta_pct` < `6.161` → IC=+0.153 (n=4247)

  - _Acción_: Kelly boost +0.77€ cuando `sigma_ewma_delta_pct` < 6.161 (IC base=+0.152)

- **PATRÓN** `volumen_regimen` < `1.0383` → IC=+0.161 (n=3656)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_regimen` < 1.0383 (IC base=+0.152)

- **PATRÓN** `volumen_pendiente_norm` > `0.2222` → IC=+0.207 (n=757)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2222 (IC base=+0.152)

- **PATRÓN** `volumen_spike_ratio` < `2.4423` → IC=+0.153 (n=4042)

  - _Acción_: Kelly boost +0.77€ cuando `volumen_spike_ratio` < 2.4423 (IC base=+0.152)

- **PATRÓN** `volumen_spike_ratio` > `1.7785` → IC=+0.161 (n=2695)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_spike_ratio` > 1.7785 (IC base=+0.152)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.152 (n=5372)

  - _Acción_: Kelly boost +0.76€ cuando `libro_spread` < 0.01 (IC base=+0.152)

- **PATRÓN** `ballena_activa_n` < `204.0` → IC=+0.194 (n=1320)

  - _Acción_: Kelly boost +0.97€ cuando `ballena_activa_n` < 204.0 (IC base=+0.152)

### GBM_LATE_15M_TARDIO#DOGE#15min
- **PATRÓN** `sigma_h` > `0.0122` → IC=+0.241 (n=2162)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0122 (IC base=+0.222)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.231 (n=5011)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.222)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.223 (n=4252)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.222)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.295 (n=1772)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.222)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.847` → IC=+0.307 (n=1076)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.847 (IC base=+0.222)

- **PATRÓN** `volumen_pendiente_norm` > `0.3511` → IC=+0.240 (n=625)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3511 (IC base=+0.222)

- **PATRÓN** `volumen_spike_ratio` > `2.7768` → IC=+0.238 (n=2120)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7768 (IC base=+0.222)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.228 (n=5373)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.222)

- **PATRÓN** `libro_liquidez` > `1913.32` → IC=+0.233 (n=2161)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1913.32 (IC base=+0.222)

- **PATRÓN** `sigma_h` < `0.0099` → IC=+0.246 (n=3087)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0099 (IC base=+0.244)

- **PATRÓN** `sigma_h` > `0.0128` → IC=+0.247 (n=1549)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0128 (IC base=+0.244)

- **PATRÓN** `drift_60min` |x|≤ `0.1891` → IC=+0.261 (n=2036)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1891 (IC base=+0.244)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.265 (n=1747)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.244)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.246 (n=2110)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.244)

- **PATRÓN** `ibs_20min` < `0.0726` → IC=+0.293 (n=1542)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0726 (IC base=+0.244)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.824` → IC=+0.302 (n=469)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.824 (IC base=+0.244)

- **PATRÓN** `volumen_pendiente_norm` > `0.3492` → IC=+0.290 (n=689)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3492 (IC base=+0.244)

- **PATRÓN** `volumen_spike_ratio` > `2.184` → IC=+0.254 (n=2995)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.184 (IC base=+0.244)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.250 (n=2000)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.244)

- **PATRÓN** `libro_liquidez` > `2004.1719` → IC=+0.259 (n=1542)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2004.1719 (IC base=+0.244)

### GBM_LATE_15M_TARDIO#ETH#15min
- **PATRÓN** `sigma_h` < `0.004` → IC=+0.185 (n=1658)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.92€ cuando `sigma_h` < 0.004 (IC base=+0.139)

- **PATRÓN** `drift_60min` |x|≤ `0.3712` → IC=+0.146 (n=4369)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.73€ cuando `drift_60min` |x|≤ 0.3712 (IC base=+0.139)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.149 (n=5157)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.74€ cuando `hora_utc` > 5.0 (IC base=+0.139)

- **PATRÓN** `ibs_20min` > `0.8717` → IC=+0.264 (n=1655)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8717 (IC base=+0.139)

- **PATRÓN** `dist_vwap_pct` > `0.1571` → IC=+0.169 (n=2402)

  - _Acción_: Kelly boost +0.84€ cuando `dist_vwap_pct` > 0.1571 (IC base=+0.139)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.069` → IC=+0.173 (n=729)

  - _Acción_: Kelly boost +0.87€ cuando `sigma_ewma_delta_pct` > 11.069 (IC base=+0.139)

- **PATRÓN** `volumen_regimen` < `0.6136` → IC=+0.158 (n=1655)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_regimen` < 0.6136 (IC base=+0.139)

- **PATRÓN** `volumen_pendiente_norm` > `0.2813` → IC=+0.206 (n=654)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2813 (IC base=+0.139)

- **PATRÓN** `volumen_spike_ratio` < `1.5221` → IC=+0.148 (n=2139)

  - _Acción_: Kelly boost +0.74€ cuando `volumen_spike_ratio` < 1.5221 (IC base=+0.139)

- **PATRÓN** `volumen_spike_ratio` > `2.1656` → IC=+0.148 (n=2203)

  - _Acción_: Kelly boost +0.74€ cuando `volumen_spike_ratio` > 2.1656 (IC base=+0.139)

- **PATRÓN** `libro_liquidez` > `5960.612` → IC=+0.229 (n=2251)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 5960.612 (IC base=+0.139)

- **PATRÓN** `sigma_h` < `0.0085` → IC=+0.171 (n=4257)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.86€ cuando `sigma_h` < 0.0085 (IC base=+0.155)

- **PATRÓN** `drift_60min` |x|≤ `0.4776` → IC=+0.165 (n=4254)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.82€ cuando `drift_60min` |x|≤ 0.4776 (IC base=+0.155)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.181 (n=1561)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 17.0 (IC base=+0.155)

- **PATRÓN** `ibs_20min` < `0.3468` → IC=+0.240 (n=2837)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3468 (IC base=+0.155)

- **PATRÓN** `dist_vwap_pct` < `0.1772` → IC=+0.162 (n=4089)

  - _Acción_: Kelly boost +0.81€ cuando `dist_vwap_pct` < 0.1772 (IC base=+0.155)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.007` → IC=+0.157 (n=852)

  - _Acción_: Kelly boost +0.78€ cuando `sigma_ewma_delta_pct` > 9.007 (IC base=+0.155)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.052` → IC=+0.159 (n=3728)

  - _Acción_: Kelly boost +0.79€ cuando `sigma_ewma_delta_pct` < 3.052 (IC base=+0.155)

- **PATRÓN** `volumen_regimen` < `0.6821` → IC=+0.172 (n=1872)

  - _Acción_: Kelly boost +0.86€ cuando `volumen_regimen` < 0.6821 (IC base=+0.155)

- **PATRÓN** `volumen_pendiente_norm` > `0.2929` → IC=+0.196 (n=548)

  - _Acción_: Kelly boost +0.98€ cuando `volumen_pendiente_norm` > 0.2929 (IC base=+0.155)

- **PATRÓN** `volumen_spike_ratio` < `2.5127` → IC=+0.159 (n=4128)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_spike_ratio` < 2.5127 (IC base=+0.155)

- **PATRÓN** `volumen_spike_ratio` > `1.533` → IC=+0.160 (n=3688)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_spike_ratio` > 1.533 (IC base=+0.155)

- **PATRÓN** `libro_liquidez` > `6736.6684` → IC=+0.221 (n=1418)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 6736.6684 (IC base=+0.155)

- **PATRÓN** `ballena_activa_n` < `56.0` → IC=+0.188 (n=1432)

  - _Acción_: Kelly boost +0.94€ cuando `ballena_activa_n` < 56.0 (IC base=+0.155)

### GBM_LATE_15M_TARDIO#SOL#15min
- **PATRÓN** `sigma_h` > `0.0101` → IC=+0.145 (n=3361)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.73€ cuando `sigma_h` > 0.0101 (IC base=+0.123)

- **PATRÓN** `hora_utc` > `11.0` → IC=+0.150 (n=3577)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.75€ cuando `hora_utc` > 11.0 (IC base=+0.123)

- **PATRÓN** `ibs_20min` > `0.7` → IC=+0.254 (n=3361)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.7 (IC base=+0.123)

- **PATRÓN** `dist_vwap_pct` > `0.8217` → IC=+0.196 (n=1080)

  - _Acción_: Kelly boost +0.98€ cuando `dist_vwap_pct` > 0.8217 (IC base=+0.123)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.229` → IC=+0.265 (n=1289)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.229 (IC base=+0.123)

- **PATRÓN** `volumen_regimen` < `1.2118` → IC=+0.128 (n=5041)

  - _Acción_: Kelly boost +0.64€ cuando `volumen_regimen` < 1.2118 (IC base=+0.123)

- **PATRÓN** `volumen_pendiente_norm` < `0.0765` → IC=+0.123 (n=4571)

  - _Acción_: Kelly boost +0.62€ cuando `volumen_pendiente_norm` < 0.0765 (IC base=+0.123)

- **PATRÓN** `volumen_pendiente_norm` > `0.2825` → IC=+0.159 (n=638)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_pendiente_norm` > 0.2825 (IC base=+0.123)

- **PATRÓN** `volumen_spike_ratio` < `2.5363` → IC=+0.127 (n=4927)

  - _Acción_: Kelly boost +0.63€ cuando `volumen_spike_ratio` < 2.5363 (IC base=+0.123)

- **PATRÓN** `libro_liquidez` > `2466.062` → IC=+0.226 (n=2286)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2466.062 (IC base=+0.123)

- **PATRÓN** `sigma_h` < `0.0114` → IC=+0.161 (n=4151)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.81€ cuando `sigma_h` < 0.0114 (IC base=+0.141)

- **PATRÓN** `drift_60min` |x|≤ `0.1444` → IC=+0.151 (n=1573)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.76€ cuando `drift_60min` |x|≤ 0.1444 (IC base=+0.141)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.154 (n=4874)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.77€ cuando `hora_utc` > 5.0 (IC base=+0.141)

- **PATRÓN** `ibs_20min` < `0.5368` → IC=+0.249 (n=4151)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.5368 (IC base=+0.141)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.06` → IC=+0.167 (n=4591)

  - _Acción_: Kelly boost +0.84€ cuando `sigma_ewma_delta_pct` < 3.06 (IC base=+0.141)

- **PATRÓN** `volumen_regimen` < `1.1935` → IC=+0.147 (n=4718)

  - _Acción_: Kelly boost +0.74€ cuando `volumen_regimen` < 1.1935 (IC base=+0.141)

- **PATRÓN** `volumen_pendiente_norm` > `0.2851` → IC=+0.206 (n=610)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2851 (IC base=+0.141)

- **PATRÓN** `volumen_spike_ratio` < `1.4447` → IC=+0.169 (n=1506)

  - _Acción_: Kelly boost +0.85€ cuando `volumen_spike_ratio` < 1.4447 (IC base=+0.141)

- **PATRÓN** `volumen_spike_ratio` > `2.5383` → IC=+0.151 (n=1506)

  - _Acción_: Kelly boost +0.76€ cuando `volumen_spike_ratio` > 2.5383 (IC base=+0.141)

- **PATRÓN** `libro_liquidez` > `2630.7334` → IC=+0.230 (n=1572)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2630.7334 (IC base=+0.141)

### GBM_LATE_15M_TARDIO#XRP#15min
- **PATRÓN** `sigma_h` > `0.0106` → IC=+0.252 (n=4598)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0106 (IC base=+0.234)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.238 (n=4809)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.234)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.237 (n=4114)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.234)

- **PATRÓN** `ibs_20min` > `0.9873` → IC=+0.297 (n=1537)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9873 (IC base=+0.234)

- **PATRÓN** `dist_vwap_pct` > `0.2089` → IC=+0.248 (n=2270)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2089 (IC base=+0.234)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.848` → IC=+0.301 (n=848)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.848 (IC base=+0.234)

- **PATRÓN** `volumen_regimen` < `1.2131` → IC=+0.235 (n=4599)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.2131 (IC base=+0.234)

- **PATRÓN** `volumen_regimen` > `0.6377` → IC=+0.240 (n=4598)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6377 (IC base=+0.234)

- **PATRÓN** `volumen_pendiente_norm` > `0.2968` → IC=+0.264 (n=588)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2968 (IC base=+0.234)

- **PATRÓN** `volumen_spike_ratio` > `2.5684` → IC=+0.257 (n=1503)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.5684 (IC base=+0.234)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.235 (n=2771)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.234)

- **PATRÓN** `sigma_h` > `0.024` → IC=+0.268 (n=1604)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.024 (IC base=+0.246)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.251 (n=5035)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.246)

- **PATRÓN** `ibs_20min` < `0.1401` → IC=+0.302 (n=2113)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.1401 (IC base=+0.246)

- **PATRÓN** `dist_vwap_pct` > `1.2186` → IC=+0.251 (n=568)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.2186 (IC base=+0.246)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.745` → IC=+0.280 (n=866)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.745 (IC base=+0.246)

- **PATRÓN** `volumen_regimen` < `0.6352` → IC=+0.251 (n=1601)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6352 (IC base=+0.246)

- **PATRÓN** `volumen_regimen` > `1.2166` → IC=+0.270 (n=1601)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2166 (IC base=+0.246)

- **PATRÓN** `volumen_pendiente_norm` > `0.2911` → IC=+0.310 (n=656)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2911 (IC base=+0.246)

- **PATRÓN** `volumen_spike_ratio` > `1.5549` → IC=+0.250 (n=4092)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5549 (IC base=+0.246)

- **PATRÓN** `libro_liquidez` > `3010.5131` → IC=+0.251 (n=1601)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3010.5131 (IC base=+0.246)

### GBM_LATE_5M
- **PATRÓN** `sigma_h` < `0.011` → IC=+0.236 (n=7013)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.011 (IC base=+0.229)

- **PATRÓN** `drift_60min` |x|≤ `0.5556` → IC=+0.234 (n=7965)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.5556 (IC base=+0.229)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.235 (n=8016)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.229)

- **PATRÓN** `ibs_20min` > `0.9282` → IC=+0.261 (n=2655)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9282 (IC base=+0.229)

- **PATRÓN** `dist_vwap_pct` < `0.4658` → IC=+0.236 (n=5590)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.4658 (IC base=+0.229)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.427` → IC=+0.239 (n=2675)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.427 (IC base=+0.229)

- **PATRÓN** `volumen_regimen` < `0.7046` → IC=+0.238 (n=2460)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.7046 (IC base=+0.229)

- **PATRÓN** `volumen_regimen` > `0.8784` → IC=+0.233 (n=3727)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.8784 (IC base=+0.229)

- **PATRÓN** `volumen_pendiente_norm` > `0.1655` → IC=+0.242 (n=2229)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1655 (IC base=+0.229)

- **PATRÓN** `volumen_spike_ratio` < `1.4536` → IC=+0.238 (n=2613)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4536 (IC base=+0.229)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.233 (n=5526)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.229)

- **PATRÓN** `libro_liquidez` > `3749.97` → IC=+0.238 (n=5310)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3749.97 (IC base=+0.229)

- **PATRÓN** `sigma_h` < `0.0049` → IC=+0.228 (n=1955)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0049 (IC base=+0.212)

- **PATRÓN** `sigma_h` > `0.0078` → IC=+0.214 (n=3911)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0078 (IC base=+0.212)

- **PATRÓN** `drift_60min` |x|≤ `0.5491` → IC=+0.218 (n=5858)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.5491 (IC base=+0.212)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.226 (n=1988)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.212)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.220 (n=2640)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.212)

- **PATRÓN** `ibs_20min` < `0.7278` → IC=+0.217 (n=5856)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.7278 (IC base=+0.212)

- **PATRÓN** `dist_vwap_pct` > `0.7251` → IC=+0.214 (n=982)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7251 (IC base=+0.212)

- **PATRÓN** `dist_vwap_pct` < `0.1939` → IC=+0.202 (n=4790)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.1939 (IC base=+0.212)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.668` → IC=+0.224 (n=5351)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 3.668 (IC base=+0.212)

- **PATRÓN** `volumen_regimen` < `1.2546` → IC=+0.208 (n=5134)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.2546 (IC base=+0.212)

- **PATRÓN** `volumen_regimen` > `0.7257` → IC=+0.202 (n=4586)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.7257 (IC base=+0.212)

- **PATRÓN** `volumen_pendiente_norm` < `0.1001` → IC=+0.213 (n=5413)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1001 (IC base=+0.212)

- **PATRÓN** `volumen_pendiente_norm` > `0.2299` → IC=+0.215 (n=1178)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2299 (IC base=+0.212)

- **PATRÓN** `volumen_spike_ratio` < `1.5511` → IC=+0.216 (n=2539)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5511 (IC base=+0.212)

- **PATRÓN** `volumen_spike_ratio` > `1.8419` → IC=+0.221 (n=3846)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8419 (IC base=+0.212)

### GBM_LATE_5M#BTC#5min
- **PATRÓN** `sigma_h` < `0.0048` → IC=+0.287 (n=678)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0048 (IC base=+0.278)

- **PATRÓN** `drift_60min` |x|≤ `0.0893` → IC=+0.301 (n=339)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0893 (IC base=+0.278)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.286 (n=1019)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.278)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.279 (n=1020)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 17.0 (IC base=+0.278)

- **PATRÓN** `ibs_20min` < `0.2427` → IC=+0.296 (n=448)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.2427 (IC base=+0.278)

- **PATRÓN** `dist_vwap_pct` < `0.2022` → IC=+0.291 (n=943)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.2022 (IC base=+0.278)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.122` → IC=+0.302 (n=114)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 10.122 (IC base=+0.278)

- **PATRÓN** `volumen_regimen` < `1.2269` → IC=+0.287 (n=1015)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.2269 (IC base=+0.278)

- **PATRÓN** `volumen_regimen` > `0.8784` → IC=+0.288 (n=676)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.8784 (IC base=+0.278)

- **PATRÓN** `volumen_pendiente_norm` > `0.2846` → IC=+0.347 (n=148)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2846 (IC base=+0.278)

- **PATRÓN** `volumen_spike_ratio` < `2.4907` → IC=+0.288 (n=1009)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.4907 (IC base=+0.278)

- **PATRÓN** `libro_liquidez` > `16133.051` → IC=+0.288 (n=338)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 16133.051 (IC base=+0.278)

- **PATRÓN** `sigma_h` < `0.0033` → IC=+0.258 (n=535)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0033 (IC base=+0.169)

- **PATRÓN** `drift_60min` |x|≤ `0.3974` → IC=+0.185 (n=1600)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.93€ cuando `drift_60min` |x|≤ 0.3974 (IC base=+0.169)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.212 (n=591)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.169)

- **PATRÓN** `hora_utc` < `5.0` → IC=+0.170 (n=598)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.85€ cuando `hora_utc` < 5.0 (IC base=+0.169)

- **PATRÓN** `ibs_20min` < `0.138` → IC=+0.190 (n=704)

  - _Acción_: Kelly boost +0.95€ cuando `ibs_20min` < 0.138 (IC base=+0.169)

- **PATRÓN** `dist_vwap_pct` > `0.7189` → IC=+0.175 (n=149)

  - _Acción_: Kelly boost +0.88€ cuando `dist_vwap_pct` > 0.7189 (IC base=+0.169)

- **PATRÓN** `sigma_ewma_delta_pct` < `6.362` → IC=+0.189 (n=1576)

  - _Acción_: Kelly boost +0.94€ cuando `sigma_ewma_delta_pct` < 6.362 (IC base=+0.169)

- **PATRÓN** `volumen_regimen` < `1.0941` → IC=+0.184 (n=1409)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_regimen` < 1.0941 (IC base=+0.169)

- **PATRÓN** `volumen_pendiente_norm` > `0.1529` → IC=+0.189 (n=487)

  - _Acción_: Kelly boost +0.95€ cuando `volumen_pendiente_norm` > 0.1529 (IC base=+0.169)

- **PATRÓN** `volumen_spike_ratio` < `2.508` → IC=+0.176 (n=1592)

  - _Acción_: Kelly boost +0.88€ cuando `volumen_spike_ratio` < 2.508 (IC base=+0.169)

- **PATRÓN** `volumen_spike_ratio` > `1.8093` → IC=+0.174 (n=1061)

  - _Acción_: Kelly boost +0.87€ cuando `volumen_spike_ratio` > 1.8093 (IC base=+0.169)

- **PATRÓN** `ballena_activa_n` < `704.0` → IC=+0.186 (n=1554)

  - _Acción_: Kelly boost +0.93€ cuando `ballena_activa_n` < 704.0 (IC base=+0.169)

### GBM_LATE_5M#DOGE#5min
- **PATRÓN** `sigma_h` > `0.01` → IC=+0.216 (n=860)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.01 (IC base=+0.204)

- **PATRÓN** `drift_60min` |x|≤ `0.6379` → IC=+0.208 (n=1291)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.6379 (IC base=+0.204)

- **PATRÓN** `hora_utc` > `8.0` → IC=+0.217 (n=1164)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 8.0 (IC base=+0.204)

- **PATRÓN** `ibs_20min` < `0.6891` → IC=+0.211 (n=861)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6891 (IC base=+0.204)

- **PATRÓN** `ibs_20min` > `0.9743` → IC=+0.252 (n=430)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9743 (IC base=+0.204)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.303` → IC=+0.235 (n=474)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.303 (IC base=+0.204)

- **PATRÓN** `volumen_pendiente_norm` > `0.2058` → IC=+0.242 (n=362)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2058 (IC base=+0.204)

- **PATRÓN** `volumen_spike_ratio` < `1.6505` → IC=+0.203 (n=429)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.6505 (IC base=+0.204)

- **PATRÓN** `volumen_spike_ratio` > `2.8202` → IC=+0.208 (n=583)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.8202 (IC base=+0.204)

- **PATRÓN** `libro_liquidez` > `2777.3958` → IC=+0.210 (n=585)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2777.3958 (IC base=+0.204)

- **PATRÓN** `sigma_h` < `0.009` → IC=+0.302 (n=109)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.009 (IC base=+0.269)

- **PATRÓN** `sigma_h` > `0.0156` → IC=+0.275 (n=109)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0156 (IC base=+0.269)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.282 (n=333)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.269)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.274 (n=219)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 12.0 (IC base=+0.269)

- **PATRÓN** `ibs_20min` < `0.4051` → IC=+0.300 (n=218)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4051 (IC base=+0.269)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.891` → IC=+0.303 (n=59)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 6.891 (IC base=+0.269)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.339` → IC=+0.276 (n=315)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 3.339 (IC base=+0.269)

- **PATRÓN** `volumen_pendiente_norm` < `0.1375` → IC=+0.297 (n=298)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1375 (IC base=+0.269)

- **PATRÓN** `volumen_spike_ratio` > `2.8613` → IC=+0.300 (n=148)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.8613 (IC base=+0.269)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.278 (n=228)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.269)

- **PATRÓN** `libro_liquidez` > `3214.851` → IC=+0.307 (n=112)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3214.851 (IC base=+0.269)

### GBM_LATE_5M#ETH#5min
- **PATRÓN** `sigma_h` < `0.0077` → IC=+0.228 (n=1890)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0077 (IC base=+0.216)

- **PATRÓN** `drift_60min` |x|≤ `0.4825` → IC=+0.223 (n=2146)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.4825 (IC base=+0.216)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.241 (n=752)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.216)

- **PATRÓN** `ibs_20min` < `0.4702` → IC=+0.231 (n=1431)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4702 (IC base=+0.216)

- **PATRÓN** `dist_vwap_pct` < `0.4361` → IC=+0.228 (n=2156)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.4361 (IC base=+0.216)

- **PATRÓN** `sigma_ewma_delta_pct` < `6.23` → IC=+0.222 (n=2182)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 6.23 (IC base=+0.216)

- **PATRÓN** `volumen_regimen` < `0.8646` → IC=+0.219 (n=1431)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8646 (IC base=+0.216)

- **PATRÓN** `volumen_regimen` > `1.0654` → IC=+0.218 (n=973)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0654 (IC base=+0.216)

- **PATRÓN** `volumen_pendiente_norm` < `0.0984` → IC=+0.218 (n=1992)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0984 (IC base=+0.216)

- **PATRÓN** `volumen_pendiente_norm` > `0.1582` → IC=+0.221 (n=608)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1582 (IC base=+0.216)

- **PATRÓN** `volumen_spike_ratio` < `1.4004` → IC=+0.235 (n=699)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4004 (IC base=+0.216)

- **PATRÓN** `volumen_spike_ratio` > `1.4937` → IC=+0.217 (n=1872)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.4937 (IC base=+0.216)

- **PATRÓN** `sigma_h` < `0.0045` → IC=+0.244 (n=584)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0045 (IC base=+0.206)

- **PATRÓN** `drift_60min` |x|≤ `0.5215` → IC=+0.219 (n=1748)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.5215 (IC base=+0.206)

- **PATRÓN** `hora_utc` > `16.0` → IC=+0.216 (n=646)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 16.0 (IC base=+0.206)

- **PATRÓN** `hora_utc` < `10.0` → IC=+0.218 (n=1168)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 10.0 (IC base=+0.206)

- **PATRÓN** `ibs_20min` > `0.6214` → IC=+0.222 (n=793)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.6214 (IC base=+0.206)

- **PATRÓN** `dist_vwap_pct` > `0.7446` → IC=+0.227 (n=339)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7446 (IC base=+0.206)

- **PATRÓN** `sigma_ewma_delta_pct` < `4.175` → IC=+0.210 (n=1596)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 4.175 (IC base=+0.206)

- **PATRÓN** `volumen_regimen` < `1.2528` → IC=+0.211 (n=1748)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.2528 (IC base=+0.206)

- **PATRÓN** `volumen_regimen` > `0.7166` → IC=+0.210 (n=1562)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.7166 (IC base=+0.206)

- **PATRÓN** `volumen_pendiente_norm` > `0.0726` → IC=+0.227 (n=723)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0726 (IC base=+0.206)

- **PATRÓN** `volumen_spike_ratio` < `2.4631` → IC=+0.210 (n=1712)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.4631 (IC base=+0.206)

- **PATRÓN** `volumen_spike_ratio` > `1.7713` → IC=+0.207 (n=1141)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.7713 (IC base=+0.206)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.208 (n=2221)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.206)

- **PATRÓN** `libro_liquidez` > `7050.4562` → IC=+0.221 (n=1562)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 7050.4562 (IC base=+0.206)

### GBM_LATE_5M#SOL#5min
- **PATRÓN** `sigma_h` < `0.008` → IC=+0.246 (n=471)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.008 (IC base=+0.233)

- **PATRÓN** `sigma_h` > `0.0136` → IC=+0.246 (n=471)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0136 (IC base=+0.233)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.262 (n=1267)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.233)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.310 (n=472)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.233)

- **PATRÓN** `dist_vwap_pct` > `1.1022` → IC=+0.261 (n=287)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.1022 (IC base=+0.233)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.165` → IC=+0.289 (n=359)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.165 (IC base=+0.233)

- **PATRÓN** `volumen_regimen` < `0.6408` → IC=+0.259 (n=471)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6408 (IC base=+0.233)

- **PATRÓN** `volumen_regimen` > `1.2456` → IC=+0.233 (n=470)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2456 (IC base=+0.233)

- **PATRÓN** `volumen_pendiente_norm` < `0.1062` → IC=+0.234 (n=1297)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1062 (IC base=+0.233)

- **PATRÓN** `volumen_pendiente_norm` > `0.2784` → IC=+0.257 (n=204)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2784 (IC base=+0.233)

- **PATRÓN** `volumen_spike_ratio` < `2.5357` → IC=+0.239 (n=1376)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.5357 (IC base=+0.233)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.233 (n=1577)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.233)

- **PATRÓN** `libro_liquidez` > `3395.3571` → IC=+0.256 (n=1260)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3395.3571 (IC base=+0.233)

- **PATRÓN** `sigma_h` > `0.008` → IC=+0.247 (n=1100)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.008 (IC base=+0.236)

- **PATRÓN** `drift_60min` |x|≤ `0.6809` → IC=+0.246 (n=1100)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.6809 (IC base=+0.236)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.239 (n=1012)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.236)

- **PATRÓN** `hora_utc` < `10.0` → IC=+0.252 (n=761)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 10.0 (IC base=+0.236)

- **PATRÓN** `ibs_20min` < `0.6429` → IC=+0.263 (n=968)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6429 (IC base=+0.236)

- **PATRÓN** `dist_vwap_pct` < `1.2026` → IC=+0.243 (n=1249)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 1.2026 (IC base=+0.236)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.087` → IC=+0.255 (n=1041)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 3.087 (IC base=+0.236)

- **PATRÓN** `volumen_regimen` > `0.6582` → IC=+0.240 (n=1100)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6582 (IC base=+0.236)

- **PATRÓN** `volumen_pendiente_norm` < `0.0809` → IC=+0.244 (n=945)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0809 (IC base=+0.236)

- **PATRÓN** `volumen_spike_ratio` < `1.488` → IC=+0.247 (n=358)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.488 (IC base=+0.236)

- **PATRÓN** `volumen_spike_ratio` > `1.8762` → IC=+0.259 (n=715)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8762 (IC base=+0.236)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.247 (n=1237)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.236)

- **PATRÓN** `libro_liquidez` > `4648.1698` → IC=+0.270 (n=367)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 4648.1698 (IC base=+0.236)

### GBM_LATE_60M
- **PATRÓN** `hora_utc` > `17.0` → IC=+0.128 (n=1299)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.64€ cuando `hora_utc` > 17.0 (IC base=+0.089)

- **PATRÓN** `ibs_20min` > `0.4286` → IC=+0.148 (n=3238)

  - _Acción_: Kelly boost +0.74€ cuando `ibs_20min` > 0.4286 (IC base=+0.089)

- **PATRÓN** `dist_vwap_pct` > `0.8863` → IC=+0.199 (n=490)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.8863 (IC base=+0.089)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.205` → IC=+0.157 (n=695)

  - _Acción_: Kelly boost +0.79€ cuando `sigma_ewma_delta_pct` > 10.205 (IC base=+0.089)

- **PATRÓN** `volumen_pendiente_norm` > `0.2771` → IC=+0.134 (n=451)

  - _Acción_: Kelly boost +0.67€ cuando `volumen_pendiente_norm` > 0.2771 (IC base=+0.089)

- **PATRÓN** `sigma_h` > `0.0076` → IC=+0.157 (n=1880)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.78€ cuando `sigma_h` > 0.0076 (IC base=+0.129)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.145 (n=2574)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.72€ cuando `hora_utc` > 7.0 (IC base=+0.129)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.131 (n=2900)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.65€ cuando `hora_utc` < 17.0 (IC base=+0.129)

- **PATRÓN** `ibs_20min` < `0.5701` → IC=+0.204 (n=2739)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.5701 (IC base=+0.129)

- **PATRÓN** `dist_vwap_pct` < `0.169` → IC=+0.137 (n=2417)

  - _Acción_: Kelly boost +0.68€ cuando `dist_vwap_pct` < 0.169 (IC base=+0.129)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.538` → IC=+0.154 (n=1229)

  - _Acción_: Kelly boost +0.77€ cuando `sigma_ewma_delta_pct` > 2.538 (IC base=+0.129)

- **PATRÓN** `sigma_ewma_delta_pct` < `5.281` → IC=+0.145 (n=2780)

  - _Acción_: Kelly boost +0.73€ cuando `sigma_ewma_delta_pct` < 5.281 (IC base=+0.129)

- **PATRÓN** `volumen_regimen` > `1.1082` → IC=+0.157 (n=797)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_regimen` > 1.1082 (IC base=+0.129)

- **PATRÓN** `volumen_pendiente_norm` > `0.2261` → IC=+0.224 (n=538)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2261 (IC base=+0.129)

- **PATRÓN** `volumen_spike_ratio` < `1.4285` → IC=+0.150 (n=884)

  - _Acción_: Kelly boost +0.75€ cuando `volumen_spike_ratio` < 1.4285 (IC base=+0.129)

- **PATRÓN** `volumen_spike_ratio` > `1.8284` → IC=+0.153 (n=1767)

  - _Acción_: Kelly boost +0.76€ cuando `volumen_spike_ratio` > 1.8284 (IC base=+0.129)

### GBM_LATE_60M#BTC#60min
- **FILTRO** `ibs_20min` < `0.5698` → IC=-0.122 (n=368)

  - _Acción_: SKIP cuando `ibs_20min` < 0.5698
  - _Potencial_: sin este filtro IC_bueno=+0.156 (n=748)

- **PATRÓN** `sigma_h` < `0.0058` → IC=+0.123 (n=764)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.61€ cuando `sigma_h` < 0.0058 (IC base=+0.064)

- **PATRÓN** `ibs_20min` > `0.5698` → IC=+0.156 (n=748)

  - _Acción_: Kelly boost +0.78€ cuando `ibs_20min` > 0.5698 (IC base=+0.064)

- **PATRÓN** `dist_vwap_pct` > `0.3216` → IC=+0.182 (n=256)

  - _Acción_: Kelly boost +0.91€ cuando `dist_vwap_pct` > 0.3216 (IC base=+0.064)

- **PATRÓN** `ibs_20min` < `0.0617` → IC=+0.250 (n=362)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0617 (IC base=+0.066)

- **PATRÓN** `volumen_pendiente_norm` > `0.2121` → IC=+0.173 (n=166)

  - _Acción_: Kelly boost +0.86€ cuando `volumen_pendiente_norm` > 0.2121 (IC base=+0.066)

### GBM_LATE_60M#ETH#60min
- **PATRÓN** `sigma_h` < `0.0045` → IC=+0.150 (n=404)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.75€ cuando `sigma_h` < 0.0045 (IC base=+0.064)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.121 (n=454)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.60€ cuando `hora_utc` > 15.0 (IC base=+0.064)

- **PATRÓN** `ibs_20min` > `0.5137` → IC=+0.157 (n=792)

  - _Acción_: Kelly boost +0.79€ cuando `ibs_20min` > 0.5137 (IC base=+0.064)

- **PATRÓN** `dist_vwap_pct` > `0.1941` → IC=+0.161 (n=373)

  - _Acción_: Kelly boost +0.81€ cuando `dist_vwap_pct` > 0.1941 (IC base=+0.064)

- **PATRÓN** `sigma_ewma_delta_pct` > `12.029` → IC=+0.170 (n=192)

  - _Acción_: Kelly boost +0.85€ cuando `sigma_ewma_delta_pct` > 12.029 (IC base=+0.064)

- **PATRÓN** `ibs_20min` < `0.3011` → IC=+0.236 (n=453)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3011 (IC base=+0.063)

- **PATRÓN** `volumen_pendiente_norm` > `0.2076` → IC=+0.149 (n=132)

  - _Acción_: Kelly boost +0.75€ cuando `volumen_pendiente_norm` > 0.2076 (IC base=+0.063)

### GBM_LATE_60M#SOL#60min
- **PATRÓN** `ibs_20min` > `0.9861` → IC=+0.195 (n=342)

  - _Acción_: Kelly boost +0.97€ cuando `ibs_20min` > 0.9861 (IC base=+0.044)

- **PATRÓN** `dist_vwap_pct` > `0.7736` → IC=+0.173 (n=243)

  - _Acción_: Kelly boost +0.87€ cuando `dist_vwap_pct` > 0.7736 (IC base=+0.044)

- **PATRÓN** `sigma_h` < `0.0103` → IC=+0.179 (n=490)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.89€ cuando `sigma_h` < 0.0103 (IC base=+0.112)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.150 (n=261)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.75€ cuando `hora_utc` > 17.0 (IC base=+0.112)

- **PATRÓN** `ibs_20min` < `0.5116` → IC=+0.207 (n=702)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.5116 (IC base=+0.112)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.077` → IC=+0.239 (n=109)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 6.077 (IC base=+0.112)

- **PATRÓN** `volumen_regimen` > `1.126` → IC=+0.195 (n=234)

  - _Acción_: Kelly boost +0.97€ cuando `volumen_regimen` > 1.126 (IC base=+0.112)

- **PATRÓN** `volumen_pendiente_norm` > `0.2818` → IC=+0.206 (n=90)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2818 (IC base=+0.112)

- **PATRÓN** `volumen_spike_ratio` > `2.6098` → IC=+0.153 (n=223)

  - _Acción_: Kelly boost +0.77€ cuando `volumen_spike_ratio` > 2.6098 (IC base=+0.112)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.137 (n=384)

  - _Acción_: Kelly boost +0.69€ cuando `libro_spread` < 0.03 (IC base=+0.112)

### GBM_LATE_60M#XRP#60min
- **PATRÓN** `sigma_h` > `0.0157` → IC=+0.391 (n=53)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0157 (IC base=+0.280)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.373 (n=61)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.280)

- **PATRÓN** `ibs_20min` < `0.9239` → IC=+0.282 (n=140)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.9239 (IC base=+0.280)

- **PATRÓN** `ibs_20min` > `0.6044` → IC=+0.321 (n=143)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.6044 (IC base=+0.280)

- **PATRÓN** `dist_vwap_pct` > `0.3123` → IC=+0.382 (n=91)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.3123 (IC base=+0.280)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.112` → IC=+0.289 (n=121)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 2.112 (IC base=+0.280)

- **PATRÓN** `volumen_regimen` < `0.8518` → IC=+0.298 (n=107)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8518 (IC base=+0.280)

- **PATRÓN** `volumen_regimen` > `0.6767` → IC=+0.300 (n=143)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6767 (IC base=+0.280)

- **PATRÓN** `volumen_pendiente_norm` > `0.1806` → IC=+0.344 (n=43)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1806 (IC base=+0.280)

- **PATRÓN** `volumen_spike_ratio` < `2.4958` → IC=+0.314 (n=138)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.4958 (IC base=+0.280)

- **PATRÓN** `libro_spread` < `0.06` → IC=+0.312 (n=131)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.06 (IC base=+0.280)

- **PATRÓN** `libro_liquidez` > `1586.5936` → IC=+0.315 (n=106)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1586.5936 (IC base=+0.280)

- **PATRÓN** `sigma_h` < `0.0094` → IC=+0.357 (n=82)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0094 (IC base=+0.331)

- **PATRÓN** `sigma_h` > `0.0087` → IC=+0.330 (n=186)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0087 (IC base=+0.331)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.367 (n=186)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 7.0 (IC base=+0.331)

- **PATRÓN** `ibs_20min` < `0.0507` → IC=+0.359 (n=62)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0507 (IC base=+0.331)

- **PATRÓN** `ibs_20min` > `0.2853` → IC=+0.341 (n=124)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.2853 (IC base=+0.331)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.056` → IC=+0.395 (n=55)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.056 (IC base=+0.331)

- **PATRÓN** `volumen_regimen` > `0.8603` → IC=+0.373 (n=124)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.8603 (IC base=+0.331)

- **PATRÓN** `volumen_pendiente_norm` > `0.1743` → IC=+0.415 (n=57)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1743 (IC base=+0.331)

- **PATRÓN** `volumen_spike_ratio` < `1.5307` → IC=+0.359 (n=62)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5307 (IC base=+0.331)

- **PATRÓN** `volumen_spike_ratio` > `3.1184` → IC=+0.373 (n=61)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 3.1184 (IC base=+0.331)

- **PATRÓN** `libro_spread` < `0.05` → IC=+0.338 (n=103)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.05 (IC base=+0.331)

- **PATRÓN** `libro_liquidez` > `1619.4` → IC=+0.372 (n=84)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1619.4 (IC base=+0.331)

### GBM_LATE_60M_FADE
- **FILTRO** `hora_utc` > `7.0` → IC=-0.310 (n=98)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 7.0
  - _Potencial_: sin este filtro IC_bueno=-0.203 (n=352)

- **FILTRO** `dist_vwap_pct` > `0.2646` → IC=-0.289 (n=17)

  - _Acción_: SKIP cuando `dist_vwap_pct` > 0.2646
  - _Potencial_: sin este filtro IC_bueno=-0.224 (n=426)

- **FILTRO** `volumen_regimen` < `0.8876` → IC=-0.311 (n=146)

  - _Acción_: SKIP cuando `volumen_regimen` < 0.8876
  - _Potencial_: sin este filtro IC_bueno=-0.186 (n=297)

- **FILTRO** `libro_liquidez` < `891.5381` → IC=-0.246 (n=112)

  - _Acción_: SKIP cuando `libro_liquidez` < 891.5381
  - _Potencial_: sin este filtro IC_bueno=-0.221 (n=338)

- **FILTRO** `hora_utc` > `10.0` → IC=-0.301 (n=204)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 10.0
  - _Potencial_: sin este filtro IC_bueno=-0.207 (n=213)

- **FILTRO** `dist_vwap_pct` > `0.4707` → IC=-0.450 (n=18)

  - _Acción_: SKIP cuando `dist_vwap_pct` > 0.4707
  - _Potencial_: sin este filtro IC_bueno=-0.254 (n=380)

- **FILTRO** `sigma_ewma_delta_pct` > `8.876` → IC=-0.288 (n=31)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 8.876
  - _Potencial_: sin este filtro IC_bueno=-0.250 (n=386)

- **FILTRO** `volumen_pendiente_norm` > `0.0437` → IC=-0.382 (n=32)

  - _Acción_: SKIP cuando `volumen_pendiente_norm` > 0.0437
  - _Potencial_: sin este filtro IC_bueno=-0.232 (n=289)

### GBM_LATE_60M_FADE#BTC#60min
- **FILTRO** `hora_utc` > `8.0` → IC=-0.306 (n=34)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 8.0
  - _Potencial_: sin este filtro IC_bueno=-0.234 (n=111)

- **FILTRO** `ibs_20min` < `0.0648` → IC=-0.316 (n=36)

  - _Acción_: SKIP cuando `ibs_20min` < 0.0648
  - _Potencial_: sin este filtro IC_bueno=-0.230 (n=109)

- **FILTRO** `volumen_regimen` > `0.805` → IC=-0.314 (n=41)

  - _Acción_: SKIP cuando `volumen_regimen` > 0.805
  - _Potencial_: sin este filtro IC_bueno=-0.216 (n=125)

- **FILTRO** `volumen_spike_ratio` > `1.7629` → IC=-0.308 (n=45)

  - _Acción_: SKIP cuando `volumen_spike_ratio` > 1.7629
  - _Potencial_: sin este filtro IC_bueno=-0.211 (n=88)

### GBM_LATE_60M_FADE#ETH#60min
- **FILTRO** `sigma_h` < `0.0032` → IC=-0.257 (n=35)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0032
  - _Potencial_: sin este filtro IC_bueno=-0.142 (n=107)

- **FILTRO** `hora_utc` < `2.0` → IC=-0.190 (n=27)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 2.0
  - _Potencial_: sin este filtro IC_bueno=-0.167 (n=115)

- **FILTRO** `ibs_20min` < `0.6037` → IC=-0.446 (n=35)

  - _Acción_: SKIP cuando `ibs_20min` < 0.6037
  - _Potencial_: sin este filtro IC_bueno=-0.078 (n=107)

- **FILTRO** `hora_utc` < `8.0` → IC=-0.372 (n=37)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 8.0
  - _Potencial_: sin este filtro IC_bueno=-0.271 (n=107)

- **FILTRO** `volumen_spike_ratio` > `2.5392` → IC=-0.328 (n=27)

  - _Acción_: SKIP cuando `volumen_spike_ratio` > 2.5392
  - _Potencial_: sin este filtro IC_bueno=-0.298 (n=82)

- **FILTRO** `volumen_spike_ratio` < `1.4507` → IC=-0.362 (n=27)

  - _Acción_: SKIP cuando `volumen_spike_ratio` < 1.4507
  - _Potencial_: sin este filtro IC_bueno=-0.286 (n=82)

- **FILTRO** `libro_spread` > `0.02` → IC=-0.324 (n=15)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=-0.294 (n=129)

- **FILTRO** `libro_liquidez` < `2014.9221` → IC=-0.311 (n=72)

  - _Acción_: SKIP cuando `libro_liquidez` < 2014.9221
  - _Potencial_: sin este filtro IC_bueno=-0.284 (n=72)

### GBM_LATE_60M_FADE#SOL#60min
- **FILTRO** `drift_60min` |x|> `0.2366` → IC=-0.350 (n=38)
  - _Por qué funciona_: drift fuerte en 1h → el movimiento ya está priceado en Polymarket; edge agotado
  - _Acción_: SKIP cuando `drift_60min` |x|> 0.2366
  - _Potencial_: sin este filtro IC_bueno=-0.206 (n=117)

- **FILTRO** `dist_vwap_pct` > `0.196` → IC=-0.278 (n=16)

  - _Acción_: SKIP cuando `dist_vwap_pct` > 0.196
  - _Potencial_: sin este filtro IC_bueno=-0.239 (n=140)

- **FILTRO** `volumen_pendiente_norm` > `0.1299` → IC=-0.263 (n=36)

  - _Acción_: SKIP cuando `volumen_pendiente_norm` > 0.1299
  - _Potencial_: sin este filtro IC_bueno=-0.240 (n=94)

- **FILTRO** `dist_vwap_pct` > `0.2885` → IC=-0.357 (n=19)

  - _Acción_: SKIP cuando `dist_vwap_pct` > 0.2885
  - _Potencial_: sin este filtro IC_bueno=-0.187 (n=65)

- **FILTRO** `volumen_regimen` < `0.9175` → IC=-0.457 (n=21)

  - _Acción_: SKIP cuando `volumen_regimen` < 0.9175
  - _Potencial_: sin este filtro IC_bueno=-0.146 (n=63)

- **FILTRO** `libro_spread` > `0.06` → IC=-0.324 (n=15)

  - _Acción_: SKIP cuando `libro_spread` > 0.06
  - _Potencial_: sin este filtro IC_bueno=-0.204 (n=69)

### GBM_LATE_60M_PYCONFIRMADO
- **PATRÓN** `sigma_h` > `0.0109` → IC=+0.251 (n=356)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0109 (IC base=+0.161)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.177 (n=546)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.89€ cuando `hora_utc` > 15.0 (IC base=+0.161)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.170 (n=404)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.85€ cuando `hora_utc` < 6.0 (IC base=+0.161)

- **PATRÓN** `ibs_20min` > `0.6781` → IC=+0.199 (n=1068)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.6781 (IC base=+0.161)

- **PATRÓN** `dist_vwap_pct` > `0.9493` → IC=+0.307 (n=164)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.9493 (IC base=+0.161)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.025` → IC=+0.191 (n=254)

  - _Acción_: Kelly boost +0.96€ cuando `sigma_ewma_delta_pct` > 10.025 (IC base=+0.161)

- **PATRÓN** `volumen_regimen` < `0.6242` → IC=+0.178 (n=346)

  - _Acción_: Kelly boost +0.89€ cuando `volumen_regimen` < 0.6242 (IC base=+0.161)

- **PATRÓN** `volumen_regimen` > `1.1967` → IC=+0.175 (n=346)

  - _Acción_: Kelly boost +0.88€ cuando `volumen_regimen` > 1.1967 (IC base=+0.161)

- **PATRÓN** `volumen_pendiente_norm` < `0.0701` → IC=+0.183 (n=825)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_pendiente_norm` < 0.0701 (IC base=+0.161)

- **PATRÓN** `volumen_pendiente_norm` > `0.2717` → IC=+0.175 (n=158)

  - _Acción_: Kelly boost +0.88€ cuando `volumen_pendiente_norm` > 0.2717 (IC base=+0.161)

- **PATRÓN** `volumen_spike_ratio` < `1.5217` → IC=+0.198 (n=422)

  - _Acción_: Kelly boost +0.99€ cuando `volumen_spike_ratio` < 1.5217 (IC base=+0.161)

### GBM_LATE_60M_PYCONFIRMADO#BTC#60min
- **FILTRO** `ibs_20min` < `0.7198` → IC=-0.163 (n=90)

  - _Acción_: SKIP cuando `ibs_20min` < 0.7198
  - _Potencial_: sin este filtro IC_bueno=+0.129 (n=270)

- **PATRÓN** `ibs_20min` > `0.7198` → IC=+0.129 (n=270)

  - _Acción_: Kelly boost +0.64€ cuando `ibs_20min` > 0.7198 (IC base=+0.055)

- **PATRÓN** `dist_vwap_pct` > `0.3388` → IC=+0.228 (n=90)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.3388 (IC base=+0.055)

- **PATRÓN** `ibs_20min` < `0.2766` → IC=+0.138 (n=493)

  - _Acción_: Kelly boost +0.69€ cuando `ibs_20min` < 0.2766 (IC base=+0.078)

### GBM_LATE_60M_PYCONFIRMADO#ETH#60min
- **FILTRO** `ibs_20min` > `0.3042` → IC=-0.194 (n=119)

  - _Acción_: SKIP cuando `ibs_20min` > 0.3042
  - _Potencial_: sin este filtro IC_bueno=+0.062 (n=361)

- **PATRÓN** `sigma_h` > `0.003` → IC=+0.146 (n=275)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.73€ cuando `sigma_h` > 0.003 (IC base=+0.128)

- **PATRÓN** `drift_60min` |x|≤ `0.0845` → IC=+0.138 (n=92)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.69€ cuando `drift_60min` |x|≤ 0.0845 (IC base=+0.128)

- **PATRÓN** `hora_utc` > `18.0` → IC=+0.150 (n=101)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.75€ cuando `hora_utc` > 18.0 (IC base=+0.128)

- **PATRÓN** `hora_utc` < `5.0` → IC=+0.138 (n=92)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.69€ cuando `hora_utc` < 5.0 (IC base=+0.128)

- **PATRÓN** `ibs_20min` > `0.7994` → IC=+0.171 (n=247)

  - _Acción_: Kelly boost +0.85€ cuando `ibs_20min` > 0.7994 (IC base=+0.128)

- **PATRÓN** `dist_vwap_pct` > `0.8551` → IC=+0.167 (n=46)

  - _Acción_: Kelly boost +0.83€ cuando `dist_vwap_pct` > 0.8551 (IC base=+0.128)

- **PATRÓN** `dist_vwap_pct` < `0.1156` → IC=+0.147 (n=219)

  - _Acción_: Kelly boost +0.74€ cuando `dist_vwap_pct` < 0.1156 (IC base=+0.128)

- **PATRÓN** `sigma_ewma_delta_pct` < `8.903` → IC=+0.143 (n=284)

  - _Acción_: Kelly boost +0.72€ cuando `sigma_ewma_delta_pct` < 8.903 (IC base=+0.128)

- **PATRÓN** `volumen_regimen` < `0.6103` → IC=+0.160 (n=92)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_regimen` < 0.6103 (IC base=+0.128)

- **PATRÓN** `volumen_regimen` > `1.1774` → IC=+0.149 (n=92)

  - _Acción_: Kelly boost +0.74€ cuando `volumen_regimen` > 1.1774 (IC base=+0.128)

- **PATRÓN** `volumen_pendiente_norm` < `0.052` → IC=+0.180 (n=229)

  - _Acción_: Kelly boost +0.90€ cuando `volumen_pendiente_norm` < 0.052 (IC base=+0.128)

- **PATRÓN** `volumen_spike_ratio` < `1.7069` → IC=+0.171 (n=165)

  - _Acción_: Kelly boost +0.85€ cuando `volumen_spike_ratio` < 1.7069 (IC base=+0.128)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.139 (n=225)

  - _Acción_: Kelly boost +0.69€ cuando `libro_spread` < 0.01 (IC base=+0.128)

- **PATRÓN** `libro_liquidez` > `1704.1785` → IC=+0.172 (n=275)

  - _Acción_: Kelly boost +0.86€ cuando `libro_liquidez` > 1704.1785 (IC base=+0.128)

### GBM_LATE_60M_PYCONFIRMADO#SOL#60min
- **FILTRO** `dist_vwap_pct` > `0.1978` → IC=-0.160 (n=48)

  - _Acción_: SKIP cuando `dist_vwap_pct` > 0.1978
  - _Potencial_: sin este filtro IC_bueno=-0.051 (n=205)

- **FILTRO** `libro_spread` > `0.02` → IC=-0.128 (n=162)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=+0.027 (n=91)

- **PATRÓN** `sigma_h` > `0.013` → IC=+0.350 (n=125)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.013 (IC base=+0.278)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.293 (n=379)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.278)

- **PATRÓN** `ibs_20min` > `0.6132` → IC=+0.296 (n=375)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.6132 (IC base=+0.278)

- **PATRÓN** `dist_vwap_pct` > `0.8153` → IC=+0.403 (n=91)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.8153 (IC base=+0.278)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.055` → IC=+0.351 (n=112)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.055 (IC base=+0.278)

- **PATRÓN** `volumen_regimen` < `0.8228` → IC=+0.290 (n=250)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8228 (IC base=+0.278)

- **PATRÓN** `volumen_regimen` > `1.1641` → IC=+0.280 (n=125)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.1641 (IC base=+0.278)

- **PATRÓN** `volumen_pendiente_norm` > `0.0951` → IC=+0.316 (n=134)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0951 (IC base=+0.278)

- **PATRÓN** `volumen_spike_ratio` < `1.498` → IC=+0.331 (n=140)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.498 (IC base=+0.278)

- **PATRÓN** `volumen_spike_ratio` > `2.1062` → IC=+0.322 (n=144)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1062 (IC base=+0.278)

- **PATRÓN** `libro_spread` < `0.05` → IC=+0.281 (n=373)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.05 (IC base=+0.278)

### LATE_WINDOW_5MIN
- **FILTRO** `es_ntm_5min` < `1.0` → IC=-0.132 (n=17)

  - _Acción_: SKIP cuando `es_ntm_5min` < 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.315 (n=285)

- **PATRÓN** `drift_ventana_pct` |x|> `0.5741` → IC=+0.329 (n=68)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.5741 (IC base=+0.288)

- **PATRÓN** `elapsed_s` > `209.6` → IC=+0.320 (n=137)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 209.6 (IC base=+0.288)

- **PATRÓN** `drift_15min` |x|≤ `1.1372` → IC=+0.359 (n=69)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 1.1372 (IC base=+0.288)

- **PATRÓN** `drift_60min` |x|≤ `0.9795` → IC=+0.352 (n=180)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.9795 (IC base=+0.288)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.373 (n=218)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.288)

- **PATRÓN** `drift_ventana_pct` |x|> `0.3495` → IC=+0.305 (n=203)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.3495 (IC base=+0.289)

- **PATRÓN** `elapsed_s` > `233.1` → IC=+0.346 (n=76)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 233.1 (IC base=+0.289)

- **PATRÓN** `drift_15min` |x|≤ `2.9821` → IC=+0.325 (n=227)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 2.9821 (IC base=+0.289)

- **PATRÓN** `drift_60min` |x|≤ `0.7538` → IC=+0.331 (n=152)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.7538 (IC base=+0.289)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.315 (n=285)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.289)

### LATE_WINDOW_5MIN#BTC#5min
- **FILTRO** `es_ntm_5min` < `1.0` → IC=-0.132 (n=17)

  - _Acción_: SKIP cuando `es_ntm_5min` < 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.315 (n=285)

- **PATRÓN** `drift_ventana_pct` |x|> `0.5741` → IC=+0.329 (n=68)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.5741 (IC base=+0.288)

- **PATRÓN** `elapsed_s` > `209.6` → IC=+0.320 (n=137)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 209.6 (IC base=+0.288)

- **PATRÓN** `drift_15min` |x|≤ `1.1372` → IC=+0.359 (n=69)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 1.1372 (IC base=+0.288)

- **PATRÓN** `drift_60min` |x|≤ `0.9795` → IC=+0.352 (n=180)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.9795 (IC base=+0.288)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.373 (n=218)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.288)

- **PATRÓN** `drift_ventana_pct` |x|> `0.3495` → IC=+0.305 (n=203)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.3495 (IC base=+0.289)

- **PATRÓN** `elapsed_s` > `233.1` → IC=+0.346 (n=76)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 233.1 (IC base=+0.289)

- **PATRÓN** `drift_15min` |x|≤ `2.9821` → IC=+0.325 (n=227)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 2.9821 (IC base=+0.289)

- **PATRÓN** `drift_60min` |x|≤ `0.7538` → IC=+0.331 (n=152)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.7538 (IC base=+0.289)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.315 (n=285)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.289)

### LIQUIDACIONES_15M
- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.184 (n=17)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.087 (n=330)

- **FILTRO** `hora_utc` > `10.0` → IC=-0.135 (n=168)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 10.0
  - _Potencial_: sin este filtro IC_bueno=-0.052 (n=179)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.333 (n=16)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.080 (n=331)

- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.152 (n=21)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.050 (n=2269)

### LIQUIDACIONES_15M#BNB#15min
- **PATRÓN** `py_entrada` > `0.5` → IC=+0.133 (n=164)

  - _Acción_: Kelly boost +0.66€ cuando `py_entrada` > 0.5 (IC base=+0.080)

### LIQUIDACIONES_15M#DOGE#15min
- **FILTRO** `py_entrada` < `0.5` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `py_entrada` < 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.087 (n=281)

- **PATRÓN** `liq_n` > `2.0` → IC=+0.121 (n=114)

  - _Acción_: Kelly boost +0.60€ cuando `liq_n` > 2.0 (IC base=+0.074)

- **PATRÓN** `liq_usd_total` > `3353.51` → IC=+0.171 (n=74)

  - _Acción_: Kelly boost +0.86€ cuando `liq_usd_total` > 3353.51 (IC base=+0.074)

- **PATRÓN** `libro_liquidez` > `1992.4654` → IC=+0.184 (n=74)

  - _Acción_: Kelly boost +0.92€ cuando `libro_liquidez` > 1992.4654 (IC base=+0.074)

### LIQUIDACIONES_15M#ETH#15min
- **FILTRO** `liq_usd_total` < `1211.34` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_usd_total` < 1211.34
  - _Potencial_: sin este filtro IC_bueno=-0.104 (n=46)

- **FILTRO** `py_entrada` < `0.425` → IC=-0.309 (n=19)

  - _Acción_: SKIP cuando `py_entrada` < 0.425
  - _Potencial_: sin este filtro IC_bueno=-0.023 (n=42)

- **PATRÓN** `liq_usd_total` > `13498.57` → IC=+0.124 (n=163)

  - _Acción_: Kelly boost +0.62€ cuando `liq_usd_total` > 13498.57 (IC base=+0.059)

- **PATRÓN** `ballena_activa_n` < `44.0` → IC=+0.149 (n=152)

  - _Acción_: Kelly boost +0.75€ cuando `ballena_activa_n` < 44.0 (IC base=+0.059)

### LIQUIDACIONES_15M#SOL#15min
- **FILTRO** `liq_imbalance_60min` |x|≤ `0.9922` → IC=-0.206 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 0.9922
  - _Potencial_: sin este filtro IC_bueno=-0.059 (n=32)

- **FILTRO** `libro_spread` > `0.02` → IC=-0.125 (n=30)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=+0.007 (n=300)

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
  - _Potencial_: sin este filtro IC_bueno=+0.024 (n=4616)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.283 (n=21)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.038 (n=355)

- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.273 (n=64)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.080 (n=312)

### LIQUIDACIONES_5M#BTC#5min
- **FILTRO** `libro_liquidez` < `13988.6712` → IC=-0.200 (n=18)

  - _Acción_: SKIP cuando `libro_liquidez` < 13988.6712
  - _Potencial_: sin este filtro IC_bueno=-0.071 (n=19)

- **FILTRO** `ballena_activa_n` > `558.0` → IC=-0.227 (n=20)

  - _Acción_: SKIP cuando `ballena_activa_n` > 558.0
  - _Potencial_: sin este filtro IC_bueno=+0.200 (n=8)

- **PATRÓN** `py_entrada` < `0.495` → IC=+0.149 (n=380)

  - _Acción_: Kelly boost +0.75€ cuando `py_entrada` < 0.495 (IC base=+0.034)

### LIQUIDACIONES_5M#DOGE#5min
- **PATRÓN** `liq_n` > `3.0` → IC=+0.270 (n=72)

  - _Acción_: Kelly boost +1.00€ cuando `liq_n` > 3.0 (IC base=+0.123)

- **PATRÓN** `liq_usd_total` > `642.87` → IC=+0.196 (n=123)

  - _Acción_: Kelly boost +0.98€ cuando `liq_usd_total` > 642.87 (IC base=+0.123)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.159 (n=209)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.79€ cuando `hora_utc` < 15.0 (IC base=+0.123)

- **PATRÓN** `py_entrada` > `0.5` → IC=+0.131 (n=196)

  - _Acción_: Kelly boost +0.66€ cuando `py_entrada` > 0.5 (IC base=+0.123)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.158 (n=179)

  - _Acción_: Kelly boost +0.79€ cuando `libro_spread` < 0.04 (IC base=+0.123)

### LIQUIDACIONES_5M#ETH#5min
- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.167 (n=16)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.032 (n=1836)

- **FILTRO** `py_entrada` > `0.505` → IC=-0.125 (n=62)

  - _Acción_: SKIP cuando `py_entrada` > 0.505
  - _Potencial_: sin este filtro IC_bueno=+0.036 (n=1790)

- **FILTRO** `liq_n` < `3.0` → IC=-0.214 (n=26)

  - _Acción_: SKIP cuando `liq_n` < 3.0
  - _Potencial_: sin este filtro IC_bueno=-0.192 (n=11)

- **FILTRO** `liq_usd_total` < `9664.41` → IC=-0.231 (n=24)

  - _Acción_: SKIP cuando `liq_usd_total` < 9664.41
  - _Potencial_: sin este filtro IC_bueno=-0.167 (n=13)

- **FILTRO** `ballena_activa_n` > `118.0` → IC=-0.262 (n=19)

  - _Acción_: SKIP cuando `ballena_activa_n` > 118.0
  - _Potencial_: sin este filtro IC_bueno=-0.083 (n=10)

### LIQUIDACIONES_5M#SOL#5min
- **FILTRO** `py_entrada` > `0.505` → IC=-0.154 (n=24)

  - _Acción_: SKIP cuando `py_entrada` > 0.505
  - _Potencial_: sin este filtro IC_bueno=+0.024 (n=790)

- **FILTRO** `libro_spread` > `0.02` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=+0.022 (n=799)

- **FILTRO** `liq_usd_total` < `13082.51` → IC=-0.309 (n=19)

  - _Acción_: SKIP cuando `liq_usd_total` < 13082.51
  - _Potencial_: sin este filtro IC_bueno=-0.083 (n=10)

- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.300 (n=18)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.115 (n=11)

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
  - _Potencial_: sin este filtro IC_bueno=-0.067 (n=1296)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.122 (n=80)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.067 (n=1296)

- **FILTRO** `liq_imbalance` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.006 (n=1821)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.006 (n=1821)

### LIQUIDACIONES_60M#BTC#60min
- **FILTRO** `liq_imbalance` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.083 (n=384)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.083 (n=384)

- **FILTRO** `py_entrada` < `0.43` → IC=-0.159 (n=124)

  - _Acción_: SKIP cuando `py_entrada` < 0.43
  - _Potencial_: sin este filtro IC_bueno=-0.052 (n=275)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.006 (n=528)

### LIQUIDACIONES_60M#ETH#60min
- **FILTRO** `py_entrada` < `0.445` → IC=-0.135 (n=50)

  - _Acción_: SKIP cuando `py_entrada` < 0.445
  - _Potencial_: sin este filtro IC_bueno=-0.045 (n=372)

### LIQUIDACIONES_60M#SOL#60min
- **FILTRO** `liq_imbalance` |x|≤ `1.0` → IC=-0.125 (n=30)

  - _Acción_: SKIP cuando `liq_imbalance` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.066 (n=525)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.125 (n=30)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.066 (n=525)

- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.040 (n=483)

### LIQUIDACIONES_DEPTH_FASE0
- **FILTRO** `py_entrada` < `0.4` → IC=-0.132 (n=4432)

  - _Acción_: SKIP cuando `py_entrada` < 0.4
  - _Potencial_: sin este filtro IC_bueno=-0.015 (n=11484)

### LIQUIDACIONES_DEPTH_FASE0#BNB#5min
- **FILTRO** `py_entrada` < `0.52` → IC=-0.129 (n=243)

  - _Acción_: SKIP cuando `py_entrada` < 0.52
  - _Potencial_: sin este filtro IC_bueno=+0.091 (n=86)

- **FILTRO** `hora_utc` > `14.0` → IC=-0.146 (n=142)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 14.0
  - _Potencial_: sin este filtro IC_bueno=-0.013 (n=187)

- **FILTRO** `hora_utc` < `10.0` → IC=-0.176 (n=35)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 10.0
  - _Potencial_: sin este filtro IC_bueno=-0.012 (n=80)

### LIQUIDACIONES_DEPTH_FASE0#BTC#15min
- **FILTRO** `py_entrada` < `0.4` → IC=-0.163 (n=541)

  - _Acción_: SKIP cuando `py_entrada` < 0.4
  - _Potencial_: sin este filtro IC_bueno=-0.011 (n=1306)

### LIQUIDACIONES_DEPTH_FASE0#BTC#5min
- **FILTRO** `py_entrada` > `0.6` → IC=-0.145 (n=443)

  - _Acción_: SKIP cuando `py_entrada` > 0.6
  - _Potencial_: sin este filtro IC_bueno=+0.044 (n=1174)

- **PATRÓN** `py_entrada` < `0.51` → IC=+0.136 (n=550)

  - _Acción_: Kelly boost +0.68€ cuando `py_entrada` < 0.51 (IC base=-0.008)

### LIQUIDACIONES_DEPTH_FASE0#DOGE#15min
- **FILTRO** `py_entrada` < `0.4` → IC=-0.123 (n=234)

  - _Acción_: SKIP cuando `py_entrada` < 0.4
  - _Potencial_: sin este filtro IC_bueno=-0.003 (n=565)

### LIQUIDACIONES_DEPTH_FASE0#DOGE#5min
- **FILTRO** `py_entrada` < `0.43` → IC=-0.126 (n=380)

  - _Acción_: SKIP cuando `py_entrada` < 0.43
  - _Potencial_: sin este filtro IC_bueno=+0.037 (n=417)

### LIQUIDACIONES_DEPTH_FASE0#ETH#5min
- **FILTRO** `py_entrada` < `0.39` → IC=-0.153 (n=286)

  - _Acción_: SKIP cuando `py_entrada` < 0.39
  - _Potencial_: sin este filtro IC_bueno=-0.022 (n=1592)

- **PATRÓN** `py_entrada` < `0.51` → IC=+0.122 (n=427)

  - _Acción_: Kelly boost +0.61€ cuando `py_entrada` < 0.51 (IC base=-0.024)

### LIQUIDACIONES_DEPTH_FASE0#SOL#15min
- **FILTRO** `py_entrada` < `0.39` → IC=-0.159 (n=282)

  - _Acción_: SKIP cuando `py_entrada` < 0.39
  - _Potencial_: sin este filtro IC_bueno=-0.015 (n=1122)

### LIQUIDACIONES_DEPTH_FASE0#SOL#5min
- **FILTRO** `py_entrada` < `0.43` → IC=-0.123 (n=770)

  - _Acción_: SKIP cuando `py_entrada` < 0.43
  - _Potencial_: sin este filtro IC_bueno=+0.040 (n=800)

### LIQUIDACIONES_DEPTH_FASE0#XRP#15min
- **FILTRO** `py_entrada` < `0.49` → IC=-0.121 (n=953)

  - _Acción_: SKIP cuando `py_entrada` < 0.49
  - _Potencial_: sin este filtro IC_bueno=+0.064 (n=523)

### LIQUIDACIONES_DEPTH_FASE0#XRP#5min
- **FILTRO** `py_entrada` < `0.404` → IC=-0.154 (n=547)

  - _Acción_: SKIP cuando `py_entrada` < 0.404
  - _Potencial_: sin este filtro IC_bueno=-0.025 (n=1113)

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

- **FILTRO** `ballena_activa_n` > `45.0` → IC=-0.221 (n=267)

  - _Acción_: SKIP cuando `ballena_activa_n` > 45.0
  - _Potencial_: sin este filtro IC_bueno=-0.011 (n=802)

### MOMENTUM_IBS_15M#ETH#15min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.121 (n=27)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.017 (n=1413)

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
- **FILTRO** `py_entrada` > `0.57` → IC=-0.176 (n=1452)

  - _Acción_: SKIP cuando `py_entrada` > 0.57
  - _Potencial_: sin este filtro IC_bueno=+0.019 (n=4622)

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
  - _Potencial_: sin este filtro IC_bueno=-0.026 (n=2477)

- **FILTRO** `ballena_activa_n` > `9.0` → IC=-0.163 (n=787)

  - _Acción_: SKIP cuando `ballena_activa_n` > 9.0
  - _Potencial_: sin este filtro IC_bueno=-0.024 (n=2386)

- **FILTRO** `py_entrada` > `0.57` → IC=-0.155 (n=1173)

  - _Acción_: SKIP cuando `py_entrada` > 0.57
  - _Potencial_: sin este filtro IC_bueno=-0.005 (n=3628)

- **FILTRO** `py_entrada` < `0.505` → IC=-0.239 (n=21)

  - _Acción_: SKIP cuando `py_entrada` < 0.505
  - _Potencial_: sin este filtro IC_bueno=-0.041 (n=4780)

### MOMENTUM_IBS_15M_FADE#BTC#15min
- **FILTRO** `hora_utc` < `14.0` → IC=-0.157 (n=135)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 14.0
  - _Potencial_: sin este filtro IC_bueno=-0.083 (n=437)

- **FILTRO** `ballena_activa_n` > `221.0` → IC=-0.269 (n=141)

  - _Acción_: SKIP cuando `ballena_activa_n` > 221.0
  - _Potencial_: sin este filtro IC_bueno=-0.046 (n=430)

- **FILTRO** `ballena_activa_n` > `247.0` → IC=-0.146 (n=447)

  - _Acción_: SKIP cuando `ballena_activa_n` > 247.0
  - _Potencial_: sin este filtro IC_bueno=+0.002 (n=1349)

### MOMENTUM_IBS_15M_FADE#DOGE#15min
- **FILTRO** `ibs_20min` > `0.2992` → IC=-0.133 (n=28)

  - _Acción_: SKIP cuando `ibs_20min` > 0.2992
  - _Potencial_: sin este filtro IC_bueno=+0.052 (n=56)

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
  - _Potencial_: sin este filtro IC_bueno=-0.087 (n=395)

- **FILTRO** `ballena_activa_n` > `106.0` → IC=-0.177 (n=122)

  - _Acción_: SKIP cuando `ballena_activa_n` > 106.0
  - _Potencial_: sin este filtro IC_bueno=-0.095 (n=378)

- **FILTRO** `libro_liquidez` < `3289.6249` → IC=-0.180 (n=167)

  - _Acción_: SKIP cuando `libro_liquidez` < 3289.6249
  - _Potencial_: sin este filtro IC_bueno=-0.080 (n=341)

### MOMENTUM_IBS_15M_FADE#SOL#15min
- **FILTRO** `ballena_activa_n` > `6.0` → IC=-0.177 (n=339)

  - _Acción_: SKIP cuando `ballena_activa_n` > 6.0
  - _Potencial_: sin este filtro IC_bueno=-0.007 (n=668)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.192 (n=24)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.061 (n=983)

- **FILTRO** `py_entrada` > `0.585` → IC=-0.189 (n=355)

  - _Acción_: SKIP cuando `py_entrada` > 0.585
  - _Potencial_: sin este filtro IC_bueno=-0.009 (n=1089)

- **FILTRO** `ballena_activa_n` > `27.0` → IC=-0.182 (n=347)

  - _Acción_: SKIP cuando `ballena_activa_n` > 27.0
  - _Potencial_: sin este filtro IC_bueno=-0.011 (n=1088)

### MOMENTUM_IBS_5M#BNB#5min
- **FILTRO** `hora_utc` > `17.0` → IC=-0.157 (n=33)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 17.0
  - _Potencial_: sin este filtro IC_bueno=+0.053 (n=45)

- **PATRÓN** `drift_7min_pct` |x|≤ `0.0334` → IC=+0.182 (n=20)

  - _Acción_: Kelly boost +0.91€ cuando `drift_7min_pct` |x|≤ 0.0334 (IC base=-0.033)

### MOMENTUM_IBS_5M#DOGE#5min
- **FILTRO** `ibs_7min` < `1.0` → IC=-0.184 (n=17)

  - _Acción_: SKIP cuando `ibs_7min` < 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.071 (n=40)

- **FILTRO** `py_entrada` > `0.5` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `py_entrada` > 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.029 (n=68)

### MOMENTUM_IBS_5M#ETH#5min
- **FILTRO** `ibs_7min` < `1.0` → IC=-0.125 (n=30)

  - _Acción_: SKIP cuando `ibs_7min` < 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.002 (n=414)

### MOMENTUM_IBS_5M#XRP#5min
- **FILTRO** `py_entrada` < `0.5` → IC=-0.122 (n=35)

  - _Acción_: SKIP cuando `py_entrada` < 0.5
  - _Potencial_: sin este filtro IC_bueno=-0.035 (n=475)

### MOMENTUM_IBS_5M_BALLENA
- **FILTRO** `hora_utc` < `8.0` → IC=-0.137 (n=26575)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 8.0
  - _Potencial_: sin este filtro IC_bueno=-0.093 (n=60028)

- **FILTRO** `py_entrada` < `0.32` → IC=-0.301 (n=21068)

  - _Acción_: SKIP cuando `py_entrada` < 0.32
  - _Potencial_: sin este filtro IC_bueno=-0.043 (n=65535)

- **FILTRO** `ibs_7min` < `0.2105` → IC=-0.237 (n=21634)

  - _Acción_: SKIP cuando `ibs_7min` < 0.2105
  - _Potencial_: sin este filtro IC_bueno=-0.063 (n=64969)

- **FILTRO** `py_entrada` > `0.67` → IC=-0.247 (n=26658)

  - _Acción_: SKIP cuando `py_entrada` > 0.67
  - _Potencial_: sin este filtro IC_bueno=+0.007 (n=81110)

- **FILTRO** `ibs_7min` > `0.2778` → IC=-0.183 (n=26905)

  - _Acción_: SKIP cuando `ibs_7min` > 0.2778
  - _Potencial_: sin este filtro IC_bueno=-0.013 (n=80863)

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
- **FILTRO** `py_entrada` < `0.34` → IC=-0.266 (n=3697)

  - _Acción_: SKIP cuando `py_entrada` < 0.34
  - _Potencial_: sin este filtro IC_bueno=-0.057 (n=11332)

- **FILTRO** `ibs_7min` < `0.7092` → IC=-0.211 (n=3757)

  - _Acción_: SKIP cuando `ibs_7min` < 0.7092
  - _Potencial_: sin este filtro IC_bueno=-0.074 (n=11272)

- **FILTRO** `ballena_activa_n` > `157.0` → IC=-0.203 (n=3745)

  - _Acción_: SKIP cuando `ballena_activa_n` > 157.0
  - _Potencial_: sin este filtro IC_bueno=-0.077 (n=11284)

- **FILTRO** `py_entrada` > `0.67` → IC=-0.265 (n=3509)

  - _Acción_: SKIP cuando `py_entrada` > 0.67
  - _Potencial_: sin este filtro IC_bueno=-0.042 (n=11888)

- **FILTRO** `ibs_7min` > `0.2634` → IC=-0.189 (n=3847)

  - _Acción_: SKIP cuando `ibs_7min` > 0.2634
  - _Potencial_: sin este filtro IC_bueno=-0.061 (n=11550)

- **FILTRO** `ballena_activa_n` > `153.0` → IC=-0.178 (n=3826)

  - _Acción_: SKIP cuando `ballena_activa_n` > 153.0
  - _Potencial_: sin este filtro IC_bueno=-0.065 (n=11571)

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
- **FILTRO** `py_entrada` < `0.33` → IC=-0.276 (n=3397)

  - _Acción_: SKIP cuando `py_entrada` < 0.33
  - _Potencial_: sin este filtro IC_bueno=-0.059 (n=11351)

- **FILTRO** `ibs_7min` < `0.7107` → IC=-0.201 (n=3687)

  - _Acción_: SKIP cuando `ibs_7min` < 0.7107
  - _Potencial_: sin este filtro IC_bueno=-0.079 (n=11061)

- **FILTRO** `py_entrada` > `0.67` → IC=-0.261 (n=3542)

  - _Acción_: SKIP cuando `py_entrada` > 0.67
  - _Potencial_: sin este filtro IC_bueno=-0.041 (n=11694)

- **FILTRO** `ibs_7min` > `0.2703` → IC=-0.178 (n=3808)

  - _Acción_: SKIP cuando `ibs_7min` > 0.2703
  - _Potencial_: sin este filtro IC_bueno=-0.064 (n=11428)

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
- **FILTRO** `py_entrada` < `0.455` → IC=-0.173 (n=334)

  - _Acción_: SKIP cuando `py_entrada` < 0.455
  - _Potencial_: sin este filtro IC_bueno=-0.004 (n=1064)

- **FILTRO** `py_entrada` > `0.54` → IC=-0.140 (n=245)

  - _Acción_: SKIP cuando `py_entrada` > 0.54
  - _Potencial_: sin este filtro IC_bueno=-0.020 (n=761)

### MOMENTUM_IBS_5M_FADE#ETH#5min
- **FILTRO** `py_entrada` < `0.505` → IC=-0.129 (n=33)

  - _Acción_: SKIP cuando `py_entrada` < 0.505
  - _Potencial_: sin este filtro IC_bueno=-0.001 (n=1458)

### MOMENTUM_IBS_5M_FADE#SOL#5min
- **FILTRO** `ballena_activa_n` > `22.0` → IC=-0.135 (n=135)

  - _Acción_: SKIP cuando `ballena_activa_n` > 22.0
  - _Potencial_: sin este filtro IC_bueno=-0.030 (n=419)

- **FILTRO** `libro_spread` > `0.02` → IC=-0.231 (n=50)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=-0.036 (n=505)

- **FILTRO** `py_entrada` > `0.575` → IC=-0.211 (n=199)

  - _Acción_: SKIP cuando `py_entrada` > 0.575
  - _Potencial_: sin este filtro IC_bueno=-0.018 (n=621)

- **FILTRO** `ballena_activa_n` > `6.0` → IC=-0.164 (n=269)

  - _Acción_: SKIP cuando `ballena_activa_n` > 6.0
  - _Potencial_: sin este filtro IC_bueno=-0.014 (n=523)

- **FILTRO** `libro_liquidez` < `3322.8285` → IC=-0.138 (n=205)

  - _Acción_: SKIP cuando `libro_liquidez` < 3322.8285
  - _Potencial_: sin este filtro IC_bueno=-0.041 (n=615)

### MOMENTUM_IBS_5M_FADE#XRP#5min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.121 (n=56)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.028 (n=585)

### ORDER_FLOW_5M
- **PATRÓN** `delta_ratio` |x|> `0.4305` → IC=+0.140 (n=833)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +0.70€ cuando `delta_ratio` |x|> 0.4305 (IC base=+0.122)

- **PATRÓN** `hora_utc` < `4.0` → IC=+0.131 (n=661)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.65€ cuando `hora_utc` < 4.0 (IC base=+0.122)

- **PATRÓN** `total_vol_5m` < `476.726` → IC=+0.155 (n=613)

  - _Acción_: Kelly boost +0.78€ cuando `total_vol_5m` < 476.726 (IC base=+0.122)

- **PATRÓN** `libro_liquidez` > `3728.089` → IC=+0.126 (n=833)

  - _Acción_: Kelly boost +0.63€ cuando `libro_liquidez` > 3728.089 (IC base=+0.122)

### ORDER_FLOW_5M#BNB#5min
- **PATRÓN** `delta_ratio` |x|> `0.4393` → IC=+0.143 (n=141)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +0.72€ cuando `delta_ratio` |x|> 0.4393 (IC base=+0.134)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.177 (n=193)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.88€ cuando `hora_utc` > 15.0 (IC base=+0.134)

- **PATRÓN** `total_vol_5m` < `381.982` → IC=+0.158 (n=372)

  - _Acción_: Kelly boost +0.79€ cuando `total_vol_5m` < 381.982 (IC base=+0.134)

- **PATRÓN** `libro_spread` < `0.05` → IC=+0.141 (n=418)

  - _Acción_: Kelly boost +0.70€ cuando `libro_spread` < 0.05 (IC base=+0.134)

- **PATRÓN** `libro_liquidez` > `2641.0058` → IC=+0.220 (n=141)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2641.0058 (IC base=+0.134)

### ORDER_FLOW_5M#DOGE#5min
- **PATRÓN** `delta_ratio` |x|> `0.4373` → IC=+0.149 (n=129)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +0.74€ cuando `delta_ratio` |x|> 0.4373 (IC base=+0.121)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.136 (n=358)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.68€ cuando `hora_utc` < 15.0 (IC base=+0.121)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.122 (n=456)

  - _Acción_: Kelly boost +0.61€ cuando `libro_spread` < 0.04 (IC base=+0.121)

### ORDER_FLOW_5M#ETH#5min
- **PATRÓN** `delta_ratio` |x|> `0.4151` → IC=+0.162 (n=220)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +0.81€ cuando `delta_ratio` |x|> 0.4151 (IC base=+0.126)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.175 (n=112)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.88€ cuando `hora_utc` > 15.0 (IC base=+0.126)

- **PATRÓN** `total_vol_5m` < `729.2318` → IC=+0.168 (n=290)

  - _Acción_: Kelly boost +0.84€ cuando `total_vol_5m` < 729.2318 (IC base=+0.126)

- **PATRÓN** `ballena_activa_n` < `58.0` → IC=+0.181 (n=111)

  - _Acción_: Kelly boost +0.91€ cuando `ballena_activa_n` < 58.0 (IC base=+0.126)

### ORDER_FLOW_5M#SOL#5min
- **PATRÓN** `delta_ratio` |x|> `0.4312` → IC=+0.215 (n=142)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio` |x|> 0.4312 (IC base=+0.139)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.143 (n=110)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.71€ cuando `hora_utc` > 17.0 (IC base=+0.139)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.156 (n=213)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.78€ cuando `hora_utc` < 11.0 (IC base=+0.139)

- **PATRÓN** `total_vol_5m` < `4680.799` → IC=+0.187 (n=209)

  - _Acción_: Kelly boost +0.94€ cuando `total_vol_5m` < 4680.799 (IC base=+0.139)

### ORDER_FLOW_5M#XRP#5min
- **PATRÓN** `libro_spread` < `0.01` → IC=+0.131 (n=231)

  - _Acción_: Kelly boost +0.65€ cuando `libro_spread` < 0.01 (IC base=+0.091)

### PRICE_TARGET_GBM
- **PATRÓN** `sigma_h` < `0.005` → IC=+0.144 (n=391)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.72€ cuando `sigma_h` < 0.005 (IC base=-0.027)

### PRICE_TARGET_GBM#ETH#atexpiry
- **FILTRO** `pct_vs_K` |x|> `4.5957` → IC=-0.192 (n=89)

  - _Acción_: SKIP cuando `pct_vs_K` |x|> 4.5957
  - _Potencial_: sin este filtro IC_bueno=+0.074 (n=268)

- **PATRÓN** `sigma_h` < `0.0049` → IC=+0.293 (n=90)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0049 (IC base=+0.007)

- **PATRÓN** `pct_vs_K` |x|≤ `2.1541` → IC=+0.233 (n=118)

  - _Acción_: Kelly boost +1.00€ cuando `pct_vs_K` |x|≤ 2.1541 (IC base=+0.007)

### PRICE_TARGET_GBM#ETH#reach
- **FILTRO** `pct_vs_K` |x|> `7.0259` → IC=-0.286 (n=26)

  - _Acción_: SKIP cuando `pct_vs_K` |x|> 7.0259
  - _Potencial_: sin este filtro IC_bueno=-0.037 (n=80)

### PRICE_TARGET_GBM#SOL#atexpiry
- **FILTRO** `sigma_h` > `0.014` → IC=-0.205 (n=76)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.014
  - _Potencial_: sin este filtro IC_bueno=-0.013 (n=150)

### PRICE_TARGET_GBM#SOL#reach
- **FILTRO** `sigma_h` < `0.0156` → IC=-0.192 (n=24)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0156
  - _Potencial_: sin este filtro IC_bueno=+0.033 (n=13)

- **FILTRO** `T_h` < `232.4552` → IC=-0.154 (n=24)

  - _Acción_: SKIP cuando `T_h` < 232.4552
  - _Potencial_: sin este filtro IC_bueno=-0.033 (n=13)

### PRICE_TARGET_GBM_FADE
- **FILTRO** `sigma_h` < `0.0122` → IC=-0.263 (n=729)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0122
  - _Potencial_: sin este filtro IC_bueno=-0.251 (n=243)

- **FILTRO** `T_h` > `64.6277` → IC=-0.269 (n=651)

  - _Acción_: SKIP cuando `T_h` > 64.6277
  - _Potencial_: sin este filtro IC_bueno=-0.243 (n=321)

- **FILTRO** `sigma_h` < `0.0068` → IC=-0.173 (n=316)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0068
  - _Potencial_: sin este filtro IC_bueno=-0.084 (n=642)

- **FILTRO** `T_h` < `71.1632` → IC=-0.149 (n=314)

  - _Acción_: SKIP cuando `T_h` < 71.1632
  - _Potencial_: sin este filtro IC_bueno=-0.096 (n=644)

### PRICE_TARGET_GBM_FADE#BTC#atexpiry
- **FILTRO** `sigma_h` < `0.0095` → IC=-0.243 (n=212)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0095
  - _Potencial_: sin este filtro IC_bueno=-0.241 (n=110)

- **FILTRO** `T_h` > `120.5264` → IC=-0.268 (n=80)

  - _Acción_: SKIP cuando `T_h` > 120.5264
  - _Potencial_: sin este filtro IC_bueno=-0.234 (n=242)

- **FILTRO** `pct_vs_K` |x|> `2.4125` → IC=-0.311 (n=120)

  - _Acción_: SKIP cuando `pct_vs_K` |x|> 2.4125
  - _Potencial_: sin este filtro IC_bueno=+0.002 (n=237)

### PRICE_TARGET_GBM_FADE#BTC#reach
- **FILTRO** `T_h` < `144.7344` → IC=-0.263 (n=36)

  - _Acción_: SKIP cuando `T_h` < 144.7344
  - _Potencial_: sin este filtro IC_bueno=-0.100 (n=13)

- **FILTRO** `sigma_h` < `0.0081` → IC=-0.260 (n=23)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0081
  - _Potencial_: sin este filtro IC_bueno=-0.020 (n=23)

- **FILTRO** `T_h` > `148.7378` → IC=-0.265 (n=15)

  - _Acción_: SKIP cuando `T_h` > 148.7378
  - _Potencial_: sin este filtro IC_bueno=-0.076 (n=31)

### PRICE_TARGET_GBM_FADE#ETH#atexpiry
- **FILTRO** `sigma_h` < `0.0097` → IC=-0.338 (n=140)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0097
  - _Potencial_: sin este filtro IC_bueno=-0.297 (n=141)

- **FILTRO** `T_h` > `135.5844` → IC=-0.347 (n=70)

  - _Acción_: SKIP cuando `T_h` > 135.5844
  - _Potencial_: sin este filtro IC_bueno=-0.307 (n=211)

- **FILTRO** `T_h` < `69.3519` → IC=-0.330 (n=92)

  - _Acción_: SKIP cuando `T_h` < 69.3519
  - _Potencial_: sin este filtro IC_bueno=-0.311 (n=189)

- **FILTRO** `sigma_h` < `0.006` → IC=-0.130 (n=71)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.006
  - _Potencial_: sin este filtro IC_bueno=-0.076 (n=215)

- **PATRÓN** `pct_vs_K` |x|≤ `2.0379` → IC=+0.171 (n=147)

  - _Acción_: Kelly boost +0.86€ cuando `pct_vs_K` |x|≤ 2.0379 (IC base=-0.090)

### PRICE_TARGET_GBM_FADE#ETH#reach
- **FILTRO** `sigma_h` < `0.0111` → IC=-0.219 (n=30)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0111
  - _Potencial_: sin este filtro IC_bueno=-0.083 (n=10)

- **FILTRO** `T_h` < `145.848` → IC=-0.250 (n=30)

  - _Acción_: SKIP cuando `T_h` < 145.848
  - _Potencial_: sin este filtro IC_bueno=+0.000 (n=10)

- **FILTRO** `sigma_h` < `0.0097` → IC=-0.206 (n=15)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0097
  - _Potencial_: sin este filtro IC_bueno=-0.059 (n=32)

- **FILTRO** `T_h` > `174.6713` → IC=-0.206 (n=15)

  - _Acción_: SKIP cuando `T_h` > 174.6713
  - _Potencial_: sin este filtro IC_bueno=-0.059 (n=32)

### PRICE_TARGET_GBM_FADE#SOL#atexpiry
- **FILTRO** `sigma_h` > `0.0147` → IC=-0.238 (n=63)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0147
  - _Potencial_: sin este filtro IC_bueno=-0.220 (n=191)

- **FILTRO** `T_h` > `61.2181` → IC=-0.240 (n=190)

  - _Acción_: SKIP cuando `T_h` > 61.2181
  - _Potencial_: sin este filtro IC_bueno=-0.182 (n=64)

- **FILTRO** `sigma_h` > `0.0139` → IC=-0.319 (n=70)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0139
  - _Potencial_: sin este filtro IC_bueno=-0.050 (n=138)

- **FILTRO** `T_h` > `39.1242` → IC=-0.150 (n=155)

  - _Acción_: SKIP cuando `T_h` > 39.1242
  - _Potencial_: sin este filtro IC_bueno=-0.118 (n=53)

### PRICE_TARGET_GBM_FADE#SOL#reach
- **FILTRO** `T_h` < `139.5329` → IC=-0.289 (n=17)

  - _Acción_: SKIP cuando `T_h` < 139.5329
  - _Potencial_: sin este filtro IC_bueno=-0.136 (n=9)

### RESOLUTION_SNIPER
- **PATRÓN** `edge` > `0.102` → IC=+0.447 (n=130)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.102 (IC base=+0.334)

- **PATRÓN** `sigma_h` < `0.0148` → IC=+0.357 (n=145)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0148 (IC base=+0.334)

- **PATRÓN** `sigma_h` > `0.0115` → IC=+0.370 (n=98)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0115 (IC base=+0.334)

- **PATRÓN** `T_h` < `1.0637` → IC=+0.357 (n=145)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 1.0637 (IC base=+0.334)

- **PATRÓN** `dist_50` > `0.4692` → IC=+0.485 (n=66)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.4692 (IC base=+0.334)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.347 (n=155)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.334)

- **PATRÓN** `edge` > `0.098` → IC=+0.426 (n=321)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.098 (IC base=+0.387)

- **PATRÓN** `sigma_h` < `0.0144` → IC=+0.390 (n=324)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0144 (IC base=+0.387)

- **PATRÓN** `sigma_h` > `0.0101` → IC=+0.403 (n=214)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0101 (IC base=+0.387)

- **PATRÓN** `T_h` < `0.7218` → IC=+0.423 (n=141)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.7218 (IC base=+0.387)

- **PATRÓN** `T_h` > `1.4813` → IC=+0.390 (n=107)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 1.4813 (IC base=+0.387)

- **PATRÓN** `dist_50` > `0.3641` → IC=+0.441 (n=321)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.3641 (IC base=+0.387)

- **PATRÓN** `hora_utc` < `3.0` → IC=+0.473 (n=148)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 3.0 (IC base=+0.387)

### RESOLUTION_SNIPER#BTC#sniper
- **PATRÓN** `edge` > `0.0972` → IC=+0.291 (n=84)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.0972 (IC base=+0.219)

- **PATRÓN** `sigma_h` < `0.007` → IC=+0.295 (n=37)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.007 (IC base=+0.219)

- **PATRÓN** `sigma_h` > `0.0098` → IC=+0.281 (n=39)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0098 (IC base=+0.219)

- **PATRÓN** `T_h` < `0.7026` → IC=+0.274 (n=29)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.7026 (IC base=+0.219)

- **PATRÓN** `T_h` > `1.4764` → IC=+0.259 (n=56)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 1.4764 (IC base=+0.219)

- **PATRÓN** `dist_50` > `0.3328` → IC=+0.314 (n=84)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.3328 (IC base=+0.219)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.250 (n=82)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.219)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.247 (n=77)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.219)

### RESOLUTION_SNIPER#ETH#sniper
- **PATRÓN** `edge` > `0.1295` → IC=+0.444 (n=16)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.1295 (IC base=+0.288)

- **PATRÓN** `sigma_h` < `0.0087` → IC=+0.308 (n=24)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0087 (IC base=+0.288)

- **PATRÓN** `sigma_h` > `0.0074` → IC=+0.318 (n=31)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0074 (IC base=+0.288)

- **PATRÓN** `T_h` < `0.7719` → IC=+0.379 (n=31)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.7719 (IC base=+0.288)

- **PATRÓN** `dist_50` > `0.3298` → IC=+0.409 (n=31)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.3298 (IC base=+0.288)

- **PATRÓN** `edge` > `0.0992` → IC=+0.455 (n=64)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.0992 (IC base=+0.401)

- **PATRÓN** `sigma_h` < `0.0108` → IC=+0.419 (n=72)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0108 (IC base=+0.401)

- **PATRÓN** `T_h` < `1.2028` → IC=+0.446 (n=72)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 1.2028 (IC base=+0.401)

- **PATRÓN** `dist_50` > `0.4077` → IC=+0.485 (n=64)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.4077 (IC base=+0.401)

- **PATRÓN** `hora_utc` < `3.0` → IC=+0.444 (n=34)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 3.0 (IC base=+0.401)

### RESOLUTION_SNIPER#SOL#sniper
- **PATRÓN** `edge` > `0.1338` → IC=+0.488 (n=84)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.1338 (IC base=+0.422)

- **PATRÓN** `sigma_h` < `0.0155` → IC=+0.474 (n=74)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0155 (IC base=+0.422)

- **PATRÓN** `T_h` < `1.0173` → IC=+0.421 (n=74)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 1.0173 (IC base=+0.422)

- **PATRÓN** `T_h` > `0.5037` → IC=+0.422 (n=75)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 0.5037 (IC base=+0.422)

- **PATRÓN** `dist_50` > `0.3288` → IC=+0.477 (n=84)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.3288 (IC base=+0.422)

- **PATRÓN** `hora_utc` < `14.0` → IC=+0.441 (n=32)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 14.0 (IC base=+0.422)

- **PATRÓN** `edge` > `0.177` → IC=+0.473 (n=110)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.177 (IC base=+0.462)

- **PATRÓN** `sigma_h` < `0.0162` → IC=+0.470 (n=166)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0162 (IC base=+0.462)

- **PATRÓN** `T_h` < `0.7861` → IC=+0.460 (n=73)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.7861 (IC base=+0.462)

- **PATRÓN** `T_h` > `1.4841` → IC=+0.482 (n=55)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 1.4841 (IC base=+0.462)

- **PATRÓN** `dist_50` > `0.4455` → IC=+0.487 (n=149)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.4455 (IC base=+0.462)

- **PATRÓN** `hora_utc` < `14.0` → IC=+0.468 (n=154)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 14.0 (IC base=+0.462)

### STREAK_FADE_15M
- **FILTRO** `streak_len` > `5.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `streak_len` > 5.0
  - _Potencial_: sin este filtro IC_bueno=+0.013 (n=548)

- **FILTRO** `py_entrada` < `0.495` → IC=-0.180 (n=23)

  - _Acción_: SKIP cuando `py_entrada` < 0.495
  - _Potencial_: sin este filtro IC_bueno=+0.079 (n=563)

- **PATRÓN** `streak_estiramiento` < `0.3964` → IC=+0.130 (n=182)

  - _Acción_: Kelly boost +0.65€ cuando `streak_estiramiento` < 0.3964 (IC base=+0.008)

- **PATRÓN** `streak_estiramiento` < `0.3887` → IC=+0.220 (n=173)

  - _Acción_: Kelly boost +1.00€ cuando `streak_estiramiento` < 0.3887 (IC base=+0.068)

- **PATRÓN** `libro_liquidez` > `2282.2432` → IC=+0.120 (n=293)

  - _Acción_: Kelly boost +0.60€ cuando `libro_liquidez` > 2282.2432 (IC base=+0.068)

### STREAK_FADE_15M#ETH#15min
- **FILTRO** `py_entrada` < `0.505` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `py_entrada` < 0.505
  - _Potencial_: sin este filtro IC_bueno=+0.026 (n=17)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.141 (n=37)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.71€ cuando `hora_utc` < 15.0 (IC base=+0.107)

- **PATRÓN** `py_entrada` < `0.495` → IC=+0.152 (n=21)

  - _Acción_: Kelly boost +0.76€ cuando `py_entrada` < 0.495 (IC base=+0.107)

- **PATRÓN** `streak_estiramiento` < `0.5692` → IC=+0.184 (n=17)

  - _Acción_: Kelly boost +0.92€ cuando `streak_estiramiento` < 0.5692 (IC base=+0.107)

- **PATRÓN** `ballena_activa_n` < `68.0` → IC=+0.167 (n=28)

  - _Acción_: Kelly boost +0.83€ cuando `ballena_activa_n` < 68.0 (IC base=+0.107)

### STREAK_FADE_15M#SOL#15min
- **FILTRO** `py_entrada` < `0.505` → IC=-0.206 (n=15)

  - _Acción_: SKIP cuando `py_entrada` < 0.505
  - _Potencial_: sin este filtro IC_bueno=+0.106 (n=31)

- **FILTRO** `py_entrada` > `0.495` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `py_entrada` > 0.495
  - _Potencial_: sin este filtro IC_bueno=+0.167 (n=28)

- **PATRÓN** `py_entrada` < `0.495` → IC=+0.167 (n=28)

  - _Acción_: Kelly boost +0.83€ cuando `py_entrada` < 0.495 (IC base=+0.056)

- **PATRÓN** `libro_liquidez` > `2943.7538` → IC=+0.206 (n=15)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2943.7538 (IC base=+0.056)

### STREAK_FADE_15M#XRP#15min
- **FILTRO** `regimen_ma_toques` < `2.0` → IC=-0.122 (n=35)

  - _Acción_: SKIP cuando `regimen_ma_toques` < 2.0
  - _Potencial_: sin este filtro IC_bueno=+0.029 (n=276)

- **PATRÓN** `streak_estiramiento` < `0.4177` → IC=+0.126 (n=153)

  - _Acción_: Kelly boost +0.63€ cuando `streak_estiramiento` < 0.4177 (IC base=+0.011)

- **PATRÓN** `hora_utc` > `10.0` → IC=+0.138 (n=161)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.69€ cuando `hora_utc` > 10.0 (IC base=+0.091)

- **PATRÓN** `streak_estiramiento` < `0.3966` → IC=+0.198 (n=137)

  - _Acción_: Kelly boost +0.99€ cuando `streak_estiramiento` < 0.3966 (IC base=+0.091)

### STREAK_FADE_5M#ETH#5min
- **FILTRO** `hora_utc` > `7.0` → IC=-0.192 (n=50)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 7.0
  - _Potencial_: sin este filtro IC_bueno=+0.008 (n=118)

### STREAK_FADE_5M#SOL#5min
- **FILTRO** `py_entrada` > `0.5` → IC=-0.157 (n=33)

  - _Acción_: SKIP cuando `py_entrada` > 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.005 (n=103)

- **FILTRO** `streak_estiramiento` > `0.8285` → IC=-0.180 (n=23)

  - _Acción_: SKIP cuando `streak_estiramiento` > 0.8285
  - _Potencial_: sin este filtro IC_bueno=-0.041 (n=72)

- **FILTRO** `hora_utc` < `12.0` → IC=-0.167 (n=31)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 12.0
  - _Potencial_: sin este filtro IC_bueno=-0.033 (n=75)

- **FILTRO** `py_entrada` > `0.515` → IC=-0.167 (n=19)

  - _Acción_: SKIP cuando `py_entrada` > 0.515
  - _Potencial_: sin este filtro IC_bueno=-0.051 (n=87)

- **FILTRO** `streak_len` > `3.0` → IC=-0.222 (n=16)

  - _Acción_: SKIP cuando `streak_len` > 3.0
  - _Potencial_: sin este filtro IC_bueno=-0.043 (n=90)

### STREAK_FADE_5M#XRP#5min
- **FILTRO** `libro_spread` > `0.02` → IC=-0.152 (n=21)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=-0.042 (n=826)

- **FILTRO** `libro_spread` > `0.03` → IC=-0.122 (n=35)

  - _Acción_: SKIP cuando `libro_spread` > 0.03
  - _Potencial_: sin este filtro IC_bueno=+0.014 (n=891)

### STREAK_FADE_60M
- **FILTRO** `py_entrada` < `0.515` → IC=-0.214 (n=19)

  - _Acción_: SKIP cuando `py_entrada` < 0.515
  - _Potencial_: sin este filtro IC_bueno=+0.079 (n=55)

- **PATRÓN** `streak_estiramiento` < `0.5226` → IC=+0.227 (n=31)

  - _Acción_: Kelly boost +1.00€ cuando `streak_estiramiento` < 0.5226 (IC base=+0.019)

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
  - _Potencial_: sin este filtro IC_bueno=-0.026 (n=17)

- **PATRÓN** `streak_estiramiento` < `0.6439` → IC=+0.220 (n=23)

  - _Acción_: Kelly boost +1.00€ cuando `streak_estiramiento` < 0.6439 (IC base=+0.035)

### STREAK_MOM_5M#ETH#5min
- **FILTRO** `streak_len` > `3.0` → IC=-0.155 (n=27)

  - _Acción_: SKIP cuando `streak_len` > 3.0
  - _Potencial_: sin este filtro IC_bueno=+0.020 (n=1158)

### STREAK_MOM_5M#SOL#5min
- **FILTRO** `py_entrada` < `0.5` → IC=-0.128 (n=41)

  - _Acción_: SKIP cuando `py_entrada` < 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.004 (n=1447)

### STREAK_MOM_5M#XRP#5min
- **FILTRO** `streak_len` > `3.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `streak_len` > 3.0
  - _Potencial_: sin este filtro IC_bueno=+0.032 (n=1373)

### STRUCT_NO_15M
- **FILTRO** `hora_utc` > `4.0` → IC=-0.191 (n=40)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 4.0
  - _Potencial_: sin este filtro IC_bueno=-0.062 (n=14)

- **FILTRO** `py_entrada` < `0.455` → IC=-0.206 (n=15)

  - _Acción_: SKIP cuando `py_entrada` < 0.455
  - _Potencial_: sin este filtro IC_bueno=-0.134 (n=39)

### STRUCT_NO_15M#BTC#15min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.167 (n=19)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.020 (n=5988)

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
  - _Potencial_: sin este filtro IC_bueno=+0.016 (n=3688)

### UPDOWN_GBM#15min
- **PATRÓN** `sigma_h` < `0.006` → IC=+0.184 (n=2401)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.92€ cuando `sigma_h` < 0.006 (IC base=+0.128)

- **PATRÓN** `drift_60min` |x|≤ `0.2354` → IC=+0.155 (n=7204)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.78€ cuando `drift_60min` |x|≤ 0.2354 (IC base=+0.128)

- **PATRÓN** `drift_15min` |x|≤ `1.1383` → IC=+0.130 (n=7203)

  - _Acción_: Kelly boost +0.65€ cuando `drift_15min` |x|≤ 1.1383 (IC base=+0.128)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0645` → IC=+0.128 (n=7203)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.64€ cuando `delta_ratio_macro` |x|> 0.0645 (IC base=+0.128)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.0983` → IC=+0.137 (n=2278)

  - _Acción_: Kelly boost +0.68€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.0983 (IC base=+0.128)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.138 (n=6662)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.69€ cuando `hora_utc` > 6.0 (IC base=+0.128)

- **PATRÓN** `ibs_15` > `0.5455` → IC=+0.202 (n=6450)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.5455 (IC base=+0.128)

- **PATRÓN** `sigma_ewma_delta_pct` > `18.971` → IC=+0.218 (n=1337)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 18.971 (IC base=+0.128)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.150 (n=3682)

  - _Acción_: Kelly boost +0.75€ cuando `libro_spread` < 0.01 (IC base=+0.128)

- **PATRÓN** `libro_liquidez` > `4290.1274` → IC=+0.170 (n=2401)

  - _Acción_: Kelly boost +0.85€ cuando `libro_liquidez` > 4290.1274 (IC base=+0.128)

### UPDOWN_GBM#60min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.222 (n=16)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.023 (n=2903)

### UPDOWN_GBM#BTC#15min
- **PATRÓN** `sigma_h` < `0.0033` → IC=+0.248 (n=324)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0033 (IC base=+0.205)

- **PATRÓN** `drift_60min` |x|≤ `0.0763` → IC=+0.239 (n=427)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0763 (IC base=+0.205)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2623` → IC=+0.223 (n=323)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2623 (IC base=+0.205)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.2171` → IC=+0.213 (n=590)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.2171 (IC base=+0.205)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.229 (n=894)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.205)

- **PATRÓN** `ibs_15` > `0.6998` → IC=+0.271 (n=970)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.6998 (IC base=+0.205)

- **PATRÓN** `dist_vwap_pct` > `0.4131` → IC=+0.226 (n=268)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.4131 (IC base=+0.205)

- **PATRÓN** `dist_vwap_pct` < `0.5746` → IC=+0.208 (n=1096)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5746 (IC base=+0.205)

- **PATRÓN** `sigma_ewma_delta_pct` > `18.159` → IC=+0.281 (n=300)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 18.159 (IC base=+0.205)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.207 (n=1256)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.205)

- **PATRÓN** `libro_liquidez` > `11796.3974` → IC=+0.218 (n=647)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 11796.3974 (IC base=+0.205)

### UPDOWN_GBM#ETH#15min
- **PATRÓN** `sigma_h` < `0.0068` → IC=+0.146 (n=1097)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.73€ cuando `sigma_h` < 0.0068 (IC base=+0.132)

- **PATRÓN** `drift_60min` |x|≤ `0.0668` → IC=+0.149 (n=550)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.74€ cuando `drift_60min` |x|≤ 0.0668 (IC base=+0.132)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0807` → IC=+0.141 (n=1114)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.70€ cuando `delta_ratio_macro` |x|> 0.0807 (IC base=+0.132)

- **PATRÓN** `hora_utc` > `16.0` → IC=+0.145 (n=500)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.73€ cuando `hora_utc` > 16.0 (IC base=+0.132)

- **PATRÓN** `ibs_15` > `0.4753` → IC=+0.218 (n=1247)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.4753 (IC base=+0.132)

- **PATRÓN** `dist_vwap_pct` > `0.1262` → IC=+0.146 (n=769)

  - _Acción_: Kelly boost +0.73€ cuando `dist_vwap_pct` > 0.1262 (IC base=+0.132)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.04` → IC=+0.282 (n=209)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.04 (IC base=+0.132)

- **PATRÓN** `libro_liquidez` > `6086.5636` → IC=+0.178 (n=566)

  - _Acción_: Kelly boost +0.89€ cuando `libro_liquidez` > 6086.5636 (IC base=+0.132)

### UPDOWN_GBM#XRP#15min
- **PATRÓN** `sigma_h` > `0.0116` → IC=+0.140 (n=1786)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.70€ cuando `sigma_h` > 0.0116 (IC base=+0.131)

- **PATRÓN** `drift_60min` |x|≤ `0.24` → IC=+0.169 (n=1786)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.84€ cuando `drift_60min` |x|≤ 0.24 (IC base=+0.131)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0581` → IC=+0.133 (n=1786)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.66€ cuando `delta_ratio_macro` |x|> 0.0581 (IC base=+0.131)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.093` → IC=+0.177 (n=561)

  - _Acción_: Kelly boost +0.88€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.093 (IC base=+0.131)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.140 (n=607)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.70€ cuando `hora_utc` > 17.0 (IC base=+0.131)

- **PATRÓN** `hora_utc` < `14.0` → IC=+0.135 (n=1575)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.67€ cuando `hora_utc` < 14.0 (IC base=+0.131)

- **PATRÓN** `ibs_15` > `0.6923` → IC=+0.225 (n=1192)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.6923 (IC base=+0.131)

- **PATRÓN** `dist_vwap_pct` > `0.2149` → IC=+0.135 (n=807)

  - _Acción_: Kelly boost +0.68€ cuando `dist_vwap_pct` > 0.2149 (IC base=+0.131)

- **PATRÓN** `sigma_ewma_delta_pct` > `20.791` → IC=+0.182 (n=303)

  - _Acción_: Kelly boost +0.91€ cuando `sigma_ewma_delta_pct` > 20.791 (IC base=+0.131)

### UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD
- **PATRÓN** `sigma_h` > `0.0058` → IC=+0.377 (n=403)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0058 (IC base=+0.361)

- **PATRÓN** `drift_60min` |x|≤ `0.1504` → IC=+0.362 (n=782)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1504 (IC base=+0.361)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1417` → IC=+0.376 (n=593)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.1417 (IC base=+0.361)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.369 (n=930)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 4.0 (IC base=+0.361)

- **PATRÓN** `ibs_15` > `0.7856` → IC=+0.390 (n=888)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.7856 (IC base=+0.361)

- **PATRÓN** `dist_vwap_pct` > `0.157` → IC=+0.375 (n=526)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.157 (IC base=+0.361)

- **PATRÓN** `dist_vwap_pct` < `0.5715` → IC=+0.362 (n=1002)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5715 (IC base=+0.361)

- **PATRÓN** `sigma_ewma_delta_pct` > `18.725` → IC=+0.382 (n=286)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 18.725 (IC base=+0.361)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.363 (n=1070)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.361)

- **PATRÓN** `libro_liquidez` > `9867.9526` → IC=+0.369 (n=403)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 9867.9526 (IC base=+0.361)

### UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min
- **PATRÓN** `sigma_h` < `0.0028` → IC=+0.363 (n=144)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0028 (IC base=+0.357)

- **PATRÓN** `sigma_h` > `0.005` → IC=+0.379 (n=196)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.005 (IC base=+0.357)

- **PATRÓN** `drift_60min` |x|≤ `0.153` → IC=+0.363 (n=379)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.153 (IC base=+0.357)

- **PATRÓN** `drift_15min` |x|≤ `0.4242` → IC=+0.365 (n=190)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 0.4242 (IC base=+0.357)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2146` → IC=+0.368 (n=195)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2146 (IC base=+0.357)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1334` → IC=+0.378 (n=162)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1334 (IC base=+0.357)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.374 (n=395)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.357)

- **PATRÓN** `ibs_15` > `0.8021` → IC=+0.377 (n=430)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8021 (IC base=+0.357)

- **PATRÓN** `dist_vwap_pct` > `0.2565` → IC=+0.387 (n=193)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2565 (IC base=+0.357)

- **PATRÓN** `dist_vwap_pct` < `0.5123` → IC=+0.358 (n=484)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5123 (IC base=+0.357)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.536` → IC=+0.373 (n=265)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 6.536 (IC base=+0.357)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.361 (n=558)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.357)

- **PATRÓN** `libro_liquidez` > `8468.5183` → IC=+0.373 (n=430)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 8468.5183 (IC base=+0.357)

- **PATRÓN** `ballena_activa_n` < `395.0` → IC=+0.376 (n=255)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 395.0 (IC base=+0.357)

### UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min
- **PATRÓN** `sigma_h` < `0.007` → IC=+0.365 (n=459)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.007 (IC base=+0.363)

- **PATRÓN** `sigma_h` > `0.0055` → IC=+0.377 (n=306)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0055 (IC base=+0.363)

- **PATRÓN** `drift_60min` |x|≤ `0.1062` → IC=+0.364 (n=306)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1062 (IC base=+0.363)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1252` → IC=+0.384 (n=307)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.1252 (IC base=+0.363)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.102` → IC=+0.376 (n=143)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.102 (IC base=+0.363)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.371 (n=487)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 4.0 (IC base=+0.363)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.371 (n=215)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.363)

- **PATRÓN** `ibs_15` > `0.7557` → IC=+0.400 (n=459)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.7557 (IC base=+0.363)

- **PATRÓN** `dist_vwap_pct` > `0.4613` → IC=+0.371 (n=130)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.4613 (IC base=+0.363)

- **PATRÓN** `dist_vwap_pct` < `0.6628` → IC=+0.364 (n=522)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.6628 (IC base=+0.363)

- **PATRÓN** `sigma_ewma_delta_pct` > `21.848` → IC=+0.389 (n=106)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 21.848 (IC base=+0.363)

- **PATRÓN** `sigma_ewma_delta_pct` < `13.478` → IC=+0.366 (n=422)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 13.478 (IC base=+0.363)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.364 (n=512)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.363)

- **PATRÓN** `libro_liquidez` > `4451.5462` → IC=+0.367 (n=208)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 4451.5462 (IC base=+0.363)

### UPDOWN_GBM_15M_TARDIO
- **FILTRO** `sigma_h` > `0.0081` → IC=-0.208 (n=3276)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0081
  - _Potencial_: sin este filtro IC_bueno=+0.028 (n=3277)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.222 (n=2971)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.019 (n=3582)

- **PATRÓN** `ibs_15` > `0.6306` → IC=+0.276 (n=1415)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.6306 (IC base=-0.090)

- **PATRÓN** `dist_vwap_pct` > `0.117` → IC=+0.207 (n=835)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.117 (IC base=-0.090)

- **PATRÓN** `dist_vwap_pct` < `0.2672` → IC=+0.201 (n=1221)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.2672 (IC base=-0.090)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2266` → IC=+0.270 (n=2225)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2266 (IC base=+0.004)

- **PATRÓN** `ibs_15` < `0.288` → IC=+0.294 (n=5865)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.288 (IC base=+0.004)

- **PATRÓN** `dist_vwap_pct` > `0.7209` → IC=+0.268 (n=942)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7209 (IC base=+0.004)

- **PATRÓN** `ballena_activa_n` < `28.0` → IC=+0.257 (n=4495)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 28.0 (IC base=+0.004)

### UPDOWN_GBM_15M_TARDIO#BTC#15min
- **FILTRO** `sigma_h` < `0.0042` → IC=-0.197 (n=1127)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0042
  - _Potencial_: sin este filtro IC_bueno=-0.171 (n=3382)

- **FILTRO** `hora_utc` < `12.0` → IC=-0.187 (n=2105)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 12.0
  - _Potencial_: sin este filtro IC_bueno=-0.170 (n=2404)

- **FILTRO** `sigma_ewma_delta_pct` > `22.174` → IC=-0.232 (n=624)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 22.174
  - _Potencial_: sin este filtro IC_bueno=-0.169 (n=3885)

- **FILTRO** `libro_liquidez` < `10138.2421` → IC=-0.194 (n=1487)

  - _Acción_: SKIP cuando `libro_liquidez` < 10138.2421
  - _Potencial_: sin este filtro IC_bueno=-0.170 (n=3022)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1422` → IC=+0.280 (n=225)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1422 (IC base=+0.065)

- **PATRÓN** `ibs_15` > `0.8098` → IC=+0.322 (n=465)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8098 (IC base=+0.065)

- **PATRÓN** `dist_vwap_pct` > `0.1071` → IC=+0.280 (n=339)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1071 (IC base=+0.065)

- **PATRÓN** `dist_vwap_pct` < `0.5565` → IC=+0.286 (n=582)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5565 (IC base=+0.065)

- **PATRÓN** `sigma_ewma_delta_pct` > `17.383` → IC=+0.122 (n=329)

  - _Acción_: Kelly boost +0.61€ cuando `sigma_ewma_delta_pct` > 17.383 (IC base=+0.065)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1558` → IC=+0.226 (n=60)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.1558 (IC base=-0.178)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1389` → IC=+0.256 (n=39)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1389 (IC base=-0.178)

- **PATRÓN** `ibs_15` < `0.6445` → IC=+0.285 (n=91)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.6445 (IC base=-0.178)

- **PATRÓN** `dist_vwap_pct` < `0.0538` → IC=+0.250 (n=74)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.0538 (IC base=-0.178)

- **PATRÓN** `ballena_activa_n` < `381.0` → IC=+0.285 (n=91)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 381.0 (IC base=-0.178)

### UPDOWN_GBM_15M_TARDIO#ETH#15min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.132 (n=17)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.155 (n=928)

- **PATRÓN** `sigma_h` < `0.0067` → IC=+0.162 (n=709)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.81€ cuando `sigma_h` < 0.0067 (IC base=+0.149)

- **PATRÓN** `sigma_h` > `0.0053` → IC=+0.150 (n=473)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.75€ cuando `sigma_h` > 0.0053 (IC base=+0.149)

- **PATRÓN** `drift_60min` |x|≤ `0.0716` → IC=+0.175 (n=312)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.88€ cuando `drift_60min` |x|≤ 0.0716 (IC base=+0.149)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.2962` → IC=+0.181 (n=563)

  - _Acción_: Kelly boost +0.91€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.2962 (IC base=+0.149)

- **PATRÓN** `hora_utc` > `11.0` → IC=+0.174 (n=508)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.87€ cuando `hora_utc` > 11.0 (IC base=+0.149)

- **PATRÓN** `ibs_15` > `0.563` → IC=+0.241 (n=709)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.563 (IC base=+0.149)

- **PATRÓN** `dist_vwap_pct` > `0.6666` → IC=+0.164 (n=141)

  - _Acción_: Kelly boost +0.82€ cuando `dist_vwap_pct` > 0.6666 (IC base=+0.149)

- **PATRÓN** `dist_vwap_pct` < `0.1597` → IC=+0.149 (n=543)

  - _Acción_: Kelly boost +0.75€ cuando `dist_vwap_pct` < 0.1597 (IC base=+0.149)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.588` → IC=+0.246 (n=132)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.588 (IC base=+0.149)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.155 (n=928)

  - _Acción_: Kelly boost +0.77€ cuando `libro_spread` < 0.01 (IC base=+0.149)

- **PATRÓN** `libro_liquidez` > `5241.237` → IC=+0.172 (n=473)

  - _Acción_: Kelly boost +0.86€ cuando `libro_liquidez` > 5241.237 (IC base=+0.149)

- **PATRÓN** `sigma_h` < `0.0055` → IC=+0.259 (n=1172)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0055 (IC base=+0.237)

- **PATRÓN** `drift_60min` |x|≤ `0.4961` → IC=+0.245 (n=2663)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.4961 (IC base=+0.237)

- **PATRÓN** `drift_15min` |x|≤ `0.8517` → IC=+0.248 (n=2344)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 0.8517 (IC base=+0.237)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2343` → IC=+0.263 (n=888)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2343 (IC base=+0.237)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.245 (n=981)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.237)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.241 (n=1173)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.237)

- **PATRÓN** `ibs_15` < `0.3996` → IC=+0.266 (n=2663)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.3996 (IC base=+0.237)

- **PATRÓN** `dist_vwap_pct` > `0.2496` → IC=+0.250 (n=895)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2496 (IC base=+0.237)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.581` → IC=+0.246 (n=1150)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.581 (IC base=+0.237)

- **PATRÓN** `sigma_ewma_delta_pct` < `12.254` → IC=+0.240 (n=2794)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 12.254 (IC base=+0.237)

### UPDOWN_GBM_15M_TARDIO#SOL#15min
- **FILTRO** `pct_spot_vs_ref` |x|> `0.2013` → IC=-0.308 (n=393)
  - _Por qué funciona_: precio spot lejos de la referencia → señal GBM sobreextiende; riesgo de reversión
  - _Acción_: SKIP cuando `pct_spot_vs_ref` |x|> 0.2013
  - _Potencial_: sin este filtro IC_bueno=-0.176 (n=1186)

- **FILTRO** `sigma_h` > `0.0113` → IC=-0.240 (n=536)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0113
  - _Potencial_: sin este filtro IC_bueno=-0.193 (n=1043)

- **FILTRO** `drift_60min` |x|> `0.173` → IC=-0.281 (n=536)
  - _Por qué funciona_: drift fuerte en 1h → el movimiento ya está priceado en Polymarket; edge agotado
  - _Acción_: SKIP cuando `drift_60min` |x|> 0.173
  - _Potencial_: sin este filtro IC_bueno=-0.172 (n=1043)

- **FILTRO** `drift_15min` |x|> `1.0327` → IC=-0.308 (n=394)
  - _Por qué funciona_: drift fuerte en 15min → momentum reciente ya en el precio Polymarket
  - _Acción_: SKIP cuando `drift_15min` |x|> 1.0327
  - _Potencial_: sin este filtro IC_bueno=-0.176 (n=1185)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1478` → IC=+0.188 (n=46)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.94€ cuando `delta_ratio_macro` |x|> 0.1478 (IC base=-0.209)

- **PATRÓN** `ibs_15` > `0.9231` → IC=+0.380 (n=23)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.9231 (IC base=-0.209)

- **PATRÓN** `dist_vwap_pct` < `0.4298` → IC=+0.158 (n=77)

  - _Acción_: Kelly boost +0.79€ cuando `dist_vwap_pct` < 0.4298 (IC base=-0.209)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2163` → IC=+0.256 (n=363)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2163 (IC base=-0.023)

- **PATRÓN** `ibs_15` < `0.3793` → IC=+0.300 (n=1089)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.3793 (IC base=-0.023)

- **PATRÓN** `dist_vwap_pct` < `0.2848` → IC=+0.260 (n=1048)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.2848 (IC base=-0.023)

### UPDOWN_GBM_15M_TARDIO#XRP#15min
- **FILTRO** `pct_spot_vs_ref` |x|> `0.1211` → IC=-0.279 (n=908)
  - _Por qué funciona_: precio spot lejos de la referencia → señal GBM sobreextiende; riesgo de reversión
  - _Acción_: SKIP cuando `pct_spot_vs_ref` |x|> 0.1211
  - _Potencial_: sin este filtro IC_bueno=-0.162 (n=910)

- **FILTRO** `drift_60min` |x|> `0.1284` → IC=-0.243 (n=617)
  - _Por qué funciona_: drift fuerte en 1h → el movimiento ya está priceado en Polymarket; edge agotado
  - _Acción_: SKIP cuando `drift_60min` |x|> 0.1284
  - _Potencial_: sin este filtro IC_bueno=-0.209 (n=1201)

- **FILTRO** `libro_spread` > `0.04` → IC=-0.265 (n=32)

  - _Acción_: SKIP cuando `libro_spread` > 0.04
  - _Potencial_: sin este filtro IC_bueno=-0.220 (n=1786)

- **PATRÓN** `delta_ratio_macro` |x|> `0.132` → IC=+0.196 (n=21)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.98€ cuando `delta_ratio_macro` |x|> 0.132 (IC base=-0.221)

- **PATRÓN** `ibs_15` > `0.5856` → IC=+0.326 (n=21)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.5856 (IC base=-0.221)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0706` → IC=+0.281 (n=1334)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.0706 (IC base=-0.006)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.0933` → IC=+0.284 (n=493)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.0933 (IC base=-0.006)

- **PATRÓN** `ibs_15` < `0.3333` → IC=+0.296 (n=1496)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.3333 (IC base=-0.006)

- **PATRÓN** `dist_vwap_pct` > `1.0444` → IC=+0.325 (n=204)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.0444 (IC base=-0.006)

### UPDOWN_GBM_ETH_15M_HORA7
- **PATRÓN** `sigma_h` < `0.0064` → IC=+0.188 (n=62)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.94€ cuando `sigma_h` < 0.0064 (IC base=+0.111)

- **PATRÓN** `drift_60min` |x|≤ `0.1843` → IC=+0.139 (n=70)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.69€ cuando `drift_60min` |x|≤ 0.1843 (IC base=+0.111)

- **PATRÓN** `drift_15min` |x|≤ `0.7471` → IC=+0.167 (n=70)

  - _Acción_: Kelly boost +0.83€ cuando `drift_15min` |x|≤ 0.7471 (IC base=+0.111)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.235` → IC=+0.181 (n=45)

  - _Acción_: Kelly boost +0.90€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.235 (IC base=+0.111)

- **PATRÓN** `ibs_15` > `0.8357` → IC=+0.324 (n=32)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8357 (IC base=+0.111)

- **PATRÓN** `dist_vwap_pct` < `0.0951` → IC=+0.211 (n=43)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.0951 (IC base=+0.111)

- **PATRÓN** `sigma_ewma_delta_pct` > `20.341` → IC=+0.206 (n=15)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 20.341 (IC base=+0.111)

- **PATRÓN** `ballena_activa_n` < `52.0` → IC=+0.156 (n=30)

  - _Acción_: Kelly boost +0.78€ cuando `ballena_activa_n` < 52.0 (IC base=+0.111)

- **PATRÓN** `drift_60min` |x|≤ `0.0868` → IC=+0.163 (n=84)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.81€ cuando `drift_60min` |x|≤ 0.0868 (IC base=+0.054)

- **PATRÓN** `dist_vwap_pct` > `0.1952` → IC=+0.128 (n=100)

  - _Acción_: Kelly boost +0.64€ cuando `dist_vwap_pct` > 0.1952 (IC base=+0.054)

### UPDOWN_GBM_ETH_15M_HORA7#ETH#15min
- **PATRÓN** `sigma_h` < `0.0064` → IC=+0.188 (n=62)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.94€ cuando `sigma_h` < 0.0064 (IC base=+0.111)

- **PATRÓN** `drift_60min` |x|≤ `0.1843` → IC=+0.139 (n=70)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.69€ cuando `drift_60min` |x|≤ 0.1843 (IC base=+0.111)

- **PATRÓN** `drift_15min` |x|≤ `0.7471` → IC=+0.167 (n=70)

  - _Acción_: Kelly boost +0.83€ cuando `drift_15min` |x|≤ 0.7471 (IC base=+0.111)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.235` → IC=+0.181 (n=45)

  - _Acción_: Kelly boost +0.90€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.235 (IC base=+0.111)

- **PATRÓN** `ibs_15` > `0.8357` → IC=+0.324 (n=32)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8357 (IC base=+0.111)

- **PATRÓN** `dist_vwap_pct` < `0.0951` → IC=+0.211 (n=43)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.0951 (IC base=+0.111)

- **PATRÓN** `sigma_ewma_delta_pct` > `20.341` → IC=+0.206 (n=15)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 20.341 (IC base=+0.111)

- **PATRÓN** `ballena_activa_n` < `52.0` → IC=+0.156 (n=30)

  - _Acción_: Kelly boost +0.78€ cuando `ballena_activa_n` < 52.0 (IC base=+0.111)

- **PATRÓN** `drift_60min` |x|≤ `0.0868` → IC=+0.163 (n=84)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.81€ cuando `drift_60min` |x|≤ 0.0868 (IC base=+0.054)

- **PATRÓN** `dist_vwap_pct` > `0.1952` → IC=+0.128 (n=100)

  - _Acción_: Kelly boost +0.64€ cuando `dist_vwap_pct` > 0.1952 (IC base=+0.054)

### UPDOWN_GBM_IBS_ALTO
- **PATRÓN** `sigma_h` < `0.0036` → IC=+0.295 (n=535)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0036 (IC base=+0.284)

- **PATRÓN** `sigma_h` > `0.0068` → IC=+0.295 (n=535)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0068 (IC base=+0.284)

- **PATRÓN** `drift_60min` |x|≤ `0.0713` → IC=+0.304 (n=706)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0713 (IC base=+0.284)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0665` → IC=+0.287 (n=1605)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.0665 (IC base=+0.284)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.214` → IC=+0.286 (n=991)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.214 (IC base=+0.284)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.299 (n=1455)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.284)

- **PATRÓN** `ibs_15` > `0.835` → IC=+0.310 (n=1605)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.835 (IC base=+0.284)

- **PATRÓN** `dist_vwap_pct` > `0.2773` → IC=+0.312 (n=679)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2773 (IC base=+0.284)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.451` → IC=+0.377 (n=348)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.451 (IC base=+0.284)

- **PATRÓN** `libro_liquidez` > `12879.5491` → IC=+0.299 (n=535)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 12879.5491 (IC base=+0.284)

### UPDOWN_GBM_IBS_ALTO#BTC#15min
- **PATRÓN** `sigma_h` < `0.0032` → IC=+0.303 (n=283)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0032 (IC base=+0.275)

- **PATRÓN** `sigma_h` > `0.0061` → IC=+0.278 (n=282)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0061 (IC base=+0.275)

- **PATRÓN** `drift_60min` |x|≤ `0.076` → IC=+0.289 (n=373)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.076 (IC base=+0.275)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2673` → IC=+0.282 (n=282)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2673 (IC base=+0.275)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.2216` → IC=+0.281 (n=515)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.2216 (IC base=+0.275)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.297 (n=777)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.275)

- **PATRÓN** `ibs_15` > `0.8536` → IC=+0.305 (n=756)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8536 (IC base=+0.275)

- **PATRÓN** `dist_vwap_pct` > `0.2624` → IC=+0.300 (n=353)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2624 (IC base=+0.275)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.43` → IC=+0.375 (n=198)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.43 (IC base=+0.275)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.277 (n=1092)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.275)

- **PATRÓN** `libro_liquidez` > `14270.0308` → IC=+0.308 (n=384)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 14270.0308 (IC base=+0.275)

### UPDOWN_GBM_IBS_ALTO#ETH#15min
- **PATRÓN** `sigma_h` < `0.0046` → IC=+0.301 (n=334)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0046 (IC base=+0.294)

- **PATRÓN** `sigma_h` > `0.0056` → IC=+0.301 (n=506)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0056 (IC base=+0.294)

- **PATRÓN** `drift_60min` |x|≤ `0.0504` → IC=+0.324 (n=254)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0504 (IC base=+0.294)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0631` → IC=+0.296 (n=759)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.0631 (IC base=+0.294)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.101` → IC=+0.312 (n=238)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.101 (IC base=+0.294)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.300 (n=777)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 4.0 (IC base=+0.294)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.293 (n=380)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.294)

- **PATRÓN** `ibs_15` > `0.8444` → IC=+0.320 (n=759)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8444 (IC base=+0.294)

- **PATRÓN** `dist_vwap_pct` > `0.1265` → IC=+0.312 (n=509)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1265 (IC base=+0.294)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.521` → IC=+0.375 (n=150)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.521 (IC base=+0.294)

### UPDOWN_OU_5M
- **FILTRO** `divergencia_cvd_spot_perp` |x|> `0.1046` → IC=-0.169 (n=243)

  - _Acción_: SKIP cuando `divergencia_cvd_spot_perp` |x|> 0.1046
  - _Potencial_: sin este filtro IC_bueno=-0.082 (n=120)

- **FILTRO** `ballena_activa_n` > `40.0` → IC=-0.150 (n=252)

  - _Acción_: SKIP cuando `ballena_activa_n` > 40.0
  - _Potencial_: sin este filtro IC_bueno=-0.098 (n=125)

- **FILTRO** `pct_spot_vs_ref` |x|> `0.1237` → IC=-0.214 (n=131)
  - _Por qué funciona_: precio spot lejos de la referencia → señal GBM sobreextiende; riesgo de reversión
  - _Acción_: SKIP cuando `pct_spot_vs_ref` |x|> 0.1237
  - _Potencial_: sin este filtro IC_bueno=-0.082 (n=400)

### UPDOWN_OU_5M#BNB#5min
- **FILTRO** `sigma_h` < `0.0065` → IC=-0.450 (n=18)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0065
  - _Potencial_: sin este filtro IC_bueno=-0.375 (n=6)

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
  - _Potencial_: sin este filtro IC_bueno=-0.046 (n=172)

- **FILTRO** `drift_15min` |x|> `0.2798` → IC=-0.278 (n=25)
  - _Por qué funciona_: drift fuerte en 15min → momentum reciente ya en el precio Polymarket
  - _Acción_: SKIP cuando `drift_15min` |x|> 0.2798
  - _Potencial_: sin este filtro IC_bueno=-0.077 (n=50)

### UPDOWN_OU_5M#DOGE#5min
- **FILTRO** `delta_ratio_macro` |x|≤ `0.2236` → IC=-0.237 (n=17)
  - _Por qué funciona_: flow macro débil → el mercado no ha procesado aún la presión; lag explotable
  - _Acción_: SKIP cuando `delta_ratio_macro` |x|≤ 0.2236
  - _Potencial_: sin este filtro IC_bueno=-0.045 (n=9)

### UPDOWN_OU_5M#ETH#5min
- **FILTRO** `delta_ratio_macro` |x|≤ `0.1667` → IC=-0.167 (n=22)
  - _Por qué funciona_: flow macro débil → el mercado no ha procesado aún la presión; lag explotable
  - _Acción_: SKIP cuando `delta_ratio_macro` |x|≤ 0.1667
  - _Potencial_: sin este filtro IC_bueno=-0.074 (n=45)

- **FILTRO** `sigma_h` < `0.0052` → IC=-0.315 (n=25)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0052
  - _Potencial_: sin este filtro IC_bueno=-0.312 (n=14)

- **FILTRO** `ballena_activa_n` > `42.0` → IC=-0.382 (n=15)

  - _Acción_: SKIP cuando `ballena_activa_n` > 42.0
  - _Potencial_: sin este filtro IC_bueno=-0.200 (n=8)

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

- **FILTRO** `ballena_activa_n` > `3.0` → IC=-0.200 (n=38)

  - _Acción_: SKIP cuando `ballena_activa_n` > 3.0
  - _Potencial_: sin este filtro IC_bueno=-0.062 (n=14)

### WEEKLY_PRICE
- **PATRÓN** `ratio` < `0.9868` → IC=+0.250 (n=583)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` < 0.9868 (IC base=+0.121)

- **PATRÓN** `T_h` > `121.201` → IC=+0.346 (n=3692)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 121.201 (IC base=+0.326)

- **PATRÓN** `ratio` > `1.0002` → IC=+0.305 (n=1110)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` > 1.0002 (IC base=+0.326)

### WEEKLY_PRICE#BTC
- **PATRÓN** `ratio` < `0.9756` → IC=+0.190 (n=217)

  - _Acción_: Kelly boost +0.95€ cuando `ratio` < 0.9756 (IC base=+0.063)

- **PATRÓN** `T_h` > `111.9838` → IC=+0.313 (n=1392)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 111.9838 (IC base=+0.294)

- **PATRÓN** `ratio` > `1.0421` → IC=+0.450 (n=197)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` > 1.0421 (IC base=+0.294)

### WEEKLY_PRICE#ETH
- **PATRÓN** `ratio` < `0.9775` → IC=+0.361 (n=293)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` < 0.9775 (IC base=+0.185)

- **PATRÓN** `T_h` > `115.2222` → IC=+0.341 (n=1360)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 115.2222 (IC base=+0.310)

- **PATRÓN** `ratio` > `1.0206` → IC=+0.416 (n=344)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` > 1.0206 (IC base=+0.310)

### WEEKLY_PRICE#SOL
- **PATRÓN** `T_h` > `146.1062` → IC=+0.410 (n=319)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 146.1062 (IC base=+0.395)

## Estrategias nuevas sugeridas
_Derivadas de los patrones aprendidos:_

- **H-IBS-UPDOWN_GBM#15min**: dentro de BUY_YES, IBS > 0.5455 sube el IC de +0.128 a +0.202 en UPDOWN_GBM#15min (n=6450). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM#BTC#15min**: dentro de BUY_YES, IBS > 0.6998 sube el IC de +0.205 a +0.271 en UPDOWN_GBM#BTC#15min (n=970). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM#ETH#15min**: dentro de BUY_YES, IBS > 0.4753 sube el IC de +0.132 a +0.218 en UPDOWN_GBM#ETH#15min (n=1247). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM#XRP#15min**: dentro de BUY_YES, IBS > 0.6923 sube el IC de +0.131 a +0.225 en UPDOWN_GBM#XRP#15min (n=1192). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO**: dentro de BUY_YES, IBS > 0.6306 sube el IC de -0.090 a +0.276 en UPDOWN_GBM_15M_TARDIO (n=1415). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO**: dentro de BUY_NO, IBS < 0.288 sube el IC de +0.004 a +0.294 en UPDOWN_GBM_15M_TARDIO (n=5865). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#BTC#15min**: dentro de BUY_YES, IBS > 0.8098 sube el IC de +0.065 a +0.322 en UPDOWN_GBM_15M_TARDIO#BTC#15min (n=465). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#BTC#15min**: dentro de BUY_NO, IBS < 0.6445 sube el IC de -0.178 a +0.285 en UPDOWN_GBM_15M_TARDIO#BTC#15min (n=91). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#ETH#15min**: dentro de BUY_YES, IBS > 0.563 sube el IC de +0.149 a +0.241 en UPDOWN_GBM_15M_TARDIO#ETH#15min (n=709). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#ETH#15min**: dentro de BUY_NO, IBS < 0.3996 sube el IC de +0.237 a +0.266 en UPDOWN_GBM_15M_TARDIO#ETH#15min (n=2663). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#SOL#15min**: dentro de BUY_YES, IBS > 0.9231 sube el IC de -0.209 a +0.380 en UPDOWN_GBM_15M_TARDIO#SOL#15min (n=23). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#SOL#15min**: dentro de BUY_NO, IBS < 0.3793 sube el IC de -0.023 a +0.300 en UPDOWN_GBM_15M_TARDIO#SOL#15min (n=1089). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#XRP#15min**: dentro de BUY_YES, IBS > 0.5856 sube el IC de -0.221 a +0.326 en UPDOWN_GBM_15M_TARDIO#XRP#15min (n=21). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#XRP#15min**: dentro de BUY_NO, IBS < 0.3333 sube el IC de -0.006 a +0.296 en UPDOWN_GBM_15M_TARDIO#XRP#15min (n=1496). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_ETH_15M_HORA7**: dentro de BUY_YES, IBS > 0.8357 sube el IC de +0.111 a +0.324 en UPDOWN_GBM_ETH_15M_HORA7 (n=32). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_ETH_15M_HORA7#ETH#15min**: dentro de BUY_YES, IBS > 0.8357 sube el IC de +0.111 a +0.324 en UPDOWN_GBM_ETH_15M_HORA7#ETH#15min (n=32). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_IBS_ALTO**: dentro de BUY_YES, IBS > 0.835 sube el IC de +0.284 a +0.310 en UPDOWN_GBM_IBS_ALTO (n=1605). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_IBS_ALTO#BTC#15min**: dentro de BUY_YES, IBS > 0.8536 sube el IC de +0.275 a +0.305 en UPDOWN_GBM_IBS_ALTO#BTC#15min (n=756). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_IBS_ALTO#ETH#15min**: dentro de BUY_YES, IBS > 0.8444 sube el IC de +0.294 a +0.320 en UPDOWN_GBM_IBS_ALTO#ETH#15min (n=759). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD**: dentro de BUY_YES, IBS > 0.7856 sube el IC de +0.361 a +0.390 en UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD (n=888). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min**: dentro de BUY_YES, IBS > 0.8021 sube el IC de +0.357 a +0.377 en UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min (n=430). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min**: dentro de BUY_YES, IBS > 0.7557 sube el IC de +0.363 a +0.400 en UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min (n=459). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.

## Estado de aprendizaje por estrategia

| Estrategia | n | IC | PNL | Filtros | Patrones |
|---|---|---|---|---|---|
| ✅ BALLENAS_CONFIRMADAS_15M | 2422 | +0.084 | +261.05€ | 1 | 5 |
| ✅ BALLENAS_CONFIRMADAS_15M#15min | 2422 | +0.084 | +261.05€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M#DOGE | 31 | +0.045 | -0.33€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M#DOGE#15min | 31 | +0.045 | -0.33€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M#ETH | 2010 | +0.085 | +221.57€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M#ETH#15min | 2010 | +0.085 | +221.57€ | 1 | 7 |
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
| ✅ BALLENAS_TARDIAS | 52871 | -0.084 | -6774.05€ | 1 | 0 |
| ✅ BALLENAS_TARDIAS#15min | 3577 | +0.085 | -313.02€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS#5min | 49294 | -0.097 | -6461.03€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS#BNB | 5088 | -0.116 | -816.49€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS#BNB#5min | 5088 | -0.116 | -816.49€ | 1 | 0 |
| ✅ BALLENAS_TARDIAS#BTC | 3577 | +0.085 | -313.02€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS#BTC#15min | 3577 | +0.085 | -313.02€ | 0 | 1 |
| ✅ BALLENAS_TARDIAS#DOGE | 5129 | -0.108 | -957.76€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS#DOGE#5min | 5129 | -0.108 | -957.76€ | 1 | 0 |
| ✅ BALLENAS_TARDIAS#ETH | 15505 | -0.040 | -1516.31€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS#ETH#5min | 15505 | -0.040 | -1516.31€ | 1 | 0 |
| ✅ BALLENAS_TARDIAS#SOL | 14135 | -0.121 | -1627.38€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS#SOL#5min | 14135 | -0.121 | -1627.38€ | 1 | 0 |
| ✅ BALLENAS_TARDIAS#XRP | 9437 | -0.138 | -1543.09€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS#XRP#5min | 9437 | -0.138 | -1543.09€ | 1 | 0 |
| ✅ CANDIDATA10_CONFIRMACION_CRUZADA | 61662 | -0.011 | +2340.36€ | 0 | 0 |
| ✅ CANDIDATA10_CONFIRMACION_CRUZADA#15min | 15862 | +0.004 | +1432.98€ | 0 | 0 |
| ✅ CANDIDATA10_CONFIRMACION_CRUZADA#5min | 45800 | -0.016 | +907.39€ | 0 | 0 |
| ✅ CANDIDATA10_CONFIRMACION_CRUZADA#BTC | 61662 | -0.011 | +2340.36€ | 0 | 0 |
| ✅ CANDIDATA10_CONFIRMACION_CRUZADA#BTC#15min | 15862 | +0.004 | +1432.98€ | 0 | 0 |
| ✅ CANDIDATA10_CONFIRMACION_CRUZADA#BTC#5min | 45800 | -0.016 | +907.39€ | 0 | 0 |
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
| ✅ FAVORITO_CONFIRMADO | 232439 | +0.112 | -9456.98€ | 0 | 6 |
| ✅ FAVORITO_CONFIRMADO#15min | 24689 | +0.175 | -850.78€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#240min | 1094 | +0.029 | -80.65€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#5min | 193492 | +0.105 | -8063.96€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#60min | 13164 | +0.095 | -461.59€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BNB | 32065 | +0.101 | -2341.93€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO#BNB#15min | 92 | -0.202 | +7.23€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO#BNB#240min | 15 | -0.243 | -11.78€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BNB#5min | 31933 | +0.102 | -2359.85€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BNB#60min | 25 | +0.130 | +22.46€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC | 43261 | +0.120 | -789.81€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC#15min | 5884 | +0.171 | -278.37€ | 0 | 9 |
| ✅ FAVORITO_CONFIRMADO#BTC#240min | 42 | -0.114 | -22.23€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC#5min | 32025 | +0.118 | -302.50€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC#60min | 5310 | +0.082 | -186.71€ | 1 | 3 |
| ✅ FAVORITO_CONFIRMADO#DOGE | 32142 | +0.099 | -2142.38€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#DOGE#15min | 125 | -0.106 | +21.12€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO#DOGE#240min | 15 | -0.243 | -11.19€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#DOGE#5min | 31973 | +0.100 | -2165.34€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#DOGE#60min | 29 | -0.048 | +13.03€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH | 49706 | +0.122 | -1090.58€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH#15min | 12209 | +0.176 | -357.01€ | 1 | 6 |
| ✅ FAVORITO_CONFIRMADO#ETH#240min | 12 | -0.129 | -8.57€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH#5min | 32564 | +0.105 | -610.80€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH#60min | 4921 | +0.102 | -114.20€ | 0 | 6 |
| ✅ FAVORITO_CONFIRMADO#SOL | 43189 | +0.110 | -1739.86€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#SOL#15min | 6277 | +0.195 | -267.66€ | 0 | 7 |
| ✅ FAVORITO_CONFIRMADO#SOL#240min | 997 | +0.052 | -26.69€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#SOL#5min | 33040 | +0.096 | -1245.34€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#SOL#60min | 2875 | +0.110 | -200.17€ | 1 | 4 |
| ✅ FAVORITO_CONFIRMADO#XRP | 32076 | +0.107 | -1352.41€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#XRP#15min | 102 | -0.125 | +23.90€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#XRP#240min | 13 | -0.022 | -0.19€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#XRP#5min | 31957 | +0.108 | -1380.13€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION | 37939 | +0.185 | -3060.85€ | 1 | 5 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#15min | 37939 | +0.185 | -3060.85€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BNB | 8622 | +0.153 | -1138.30€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BNB#15min | 8622 | +0.153 | -1138.30€ | 0 | 2 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BTC | 5881 | +0.191 | -281.99€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BTC#15min | 5881 | +0.191 | -281.99€ | 2 | 3 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#DOGE | 8381 | +0.170 | -804.00€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#DOGE#15min | 8381 | +0.170 | -804.00€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#ETH | 6777 | +0.251 | -237.08€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#ETH#15min | 6777 | +0.251 | -237.08€ | 0 | 4 |
| 🚫 FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#SOL | 79 | -0.204 | +13.76€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#SOL#15min | 79 | -0.204 | +13.76€ | 3 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#XRP | 8199 | +0.180 | -613.23€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#XRP#15min | 8199 | +0.180 | -613.23€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO | 1438 | +0.425 | -54.79€ | 0 | 5 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#15min | 1438 | +0.425 | -54.79€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#BTC | 619 | +0.439 | -6.13€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#BTC#15min | 619 | +0.439 | -6.13€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#DOGE | 5 | +0.089 | +0.24€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#DOGE#15min | 5 | +0.089 | +0.24€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#ETH | 528 | +0.421 | -23.69€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#ETH#15min | 528 | +0.421 | -23.69€ | 0 | 5 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#SOL | 277 | +0.403 | -21.10€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#SOL#15min | 277 | +0.403 | -21.10€ | 0 | 2 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#XRP | 5 | +0.018 | -2.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#XRP#15min | 5 | +0.018 | -2.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION | 134463 | +0.198 | -9975.64€ | 2 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#5min | 134463 | +0.198 | -9975.64€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB | 23381 | +0.172 | -2870.45€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB#5min | 23381 | +0.172 | -2870.45€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BTC | 21665 | +0.223 | -715.97€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BTC#5min | 21665 | +0.223 | -715.97€ | 0 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#DOGE | 23027 | +0.180 | -2429.40€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#DOGE#5min | 23027 | +0.180 | -2429.40€ | 0 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#ETH | 21864 | +0.217 | -862.79€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#ETH#5min | 21864 | +0.217 | -862.79€ | 1 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#SOL | 22158 | +0.205 | -1302.10€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#SOL#5min | 22158 | +0.205 | -1302.10€ | 2 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#XRP | 22368 | +0.195 | -1794.94€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#XRP#5min | 22368 | +0.195 | -1794.94€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA | 52393 | +0.118 | +626.56€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#5min | 52393 | +0.118 | +626.56€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#DOGE | 26078 | +0.119 | +399.47€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#DOGE#5min | 26078 | +0.119 | +399.47€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#XRP | 26315 | +0.117 | +227.09€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#XRP#5min | 26315 | +0.117 | +227.09€ | 0 | 3 |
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
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0 | 2148 | +0.060 | -125.02€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#240min | 725 | +0.046 | -64.18€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#60min | 1423 | +0.067 | -60.83€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#BTC | 82 | +0.107 | +3.65€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#BTC#240min | 82 | +0.107 | +3.65€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#ETH | 1714 | +0.065 | -79.84€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#ETH#240min | 291 | +0.053 | -19.00€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#ETH#60min | 1423 | +0.067 | -60.83€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#SOL | 352 | +0.025 | -48.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#SOL#240min | 352 | +0.025 | -48.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0 | 107837 | +0.101 | -2162.32€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#15min | 8774 | +0.097 | +213.96€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#5min | 99063 | +0.101 | -2376.29€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#BTC | 58806 | +0.105 | -446.88€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#BTC#15min | 8774 | +0.097 | +213.96€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#BTC#5min | 50032 | +0.106 | -660.84€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#ETH | 23340 | +0.110 | -46.31€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#ETH#5min | 23340 | +0.110 | -46.31€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#SOL | 25691 | +0.082 | -1669.13€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#SOL#5min | 25691 | +0.082 | -1669.13€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION | 1020 | +0.149 | -104.13€ | 1 | 3 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#15min | 1020 | +0.149 | -104.13€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#SOL | 1020 | +0.149 | -104.13€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#SOL#15min | 1020 | +0.149 | -104.13€ | 1 | 3 |
| ✅ GBM_LATE_15M | 73383 | +0.103 | +41411.06€ | 0 | 17 |
| ✅ GBM_LATE_15M#15min | 73383 | +0.103 | +41411.06€ | 0 | 0 |
| ✅ GBM_LATE_15M#BNB | 12259 | +0.223 | +10441.11€ | 0 | 0 |
| ✅ GBM_LATE_15M#BNB#15min | 12259 | +0.223 | +10441.11€ | 0 | 20 |
| ✅ GBM_LATE_15M#BTC | 11503 | +0.177 | +9282.76€ | 0 | 0 |
| ✅ GBM_LATE_15M#BTC#15min | 11503 | +0.177 | +9282.76€ | 0 | 22 |
| ✅ GBM_LATE_15M#DOGE | 13149 | +0.206 | +10334.52€ | 0 | 0 |
| ✅ GBM_LATE_15M#DOGE#15min | 13149 | +0.206 | +10334.52€ | 0 | 20 |
| ✅ GBM_LATE_15M#ETH | 9674 | +0.068 | +3460.75€ | 0 | 0 |
| ✅ GBM_LATE_15M#ETH#15min | 9674 | +0.068 | +3460.75€ | 1 | 19 |
| ✅ GBM_LATE_15M#SOL | 10148 | -0.022 | +2658.99€ | 0 | 0 |
| ✅ GBM_LATE_15M#SOL#15min | 10148 | -0.022 | +2658.99€ | 3 | 12 |
| ✅ GBM_LATE_15M#XRP | 16650 | -0.019 | +5232.93€ | 0 | 0 |
| ✅ GBM_LATE_15M#XRP#15min | 16650 | -0.019 | +5232.93€ | 2 | 10 |
| ✅ GBM_LATE_15M_ESPACIO_ATR | 78385 | +0.089 | +46066.50€ | 0 | 15 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#15min | 78385 | +0.089 | +46066.50€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BNB | 15264 | -0.002 | +7970.09€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BNB#15min | 15264 | -0.002 | +7970.09€ | 3 | 8 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BTC | 16773 | +0.008 | +4680.16€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BTC#15min | 16773 | +0.008 | +4680.16€ | 0 | 12 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#DOGE | 10416 | +0.295 | +11916.82€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#DOGE#15min | 10416 | +0.295 | +11916.82€ | 0 | 22 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#ETH | 15083 | +0.022 | +4936.52€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#ETH#15min | 15083 | +0.022 | +4936.52€ | 0 | 17 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#SOL | 11863 | +0.054 | +5644.93€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#SOL#15min | 11863 | +0.054 | +5644.93€ | 3 | 13 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#XRP | 8986 | +0.312 | +10917.98€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#XRP#15min | 8986 | +0.312 | +10917.98€ | 0 | 21 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE | 57704 | +0.180 | +48295.45€ | 0 | 19 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#15min | 57704 | +0.180 | +48295.45€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BNB | 8773 | +0.239 | +8116.92€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BNB#15min | 8773 | +0.239 | +8116.92€ | 0 | 21 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BTC | 9254 | +0.142 | +7079.59€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BTC#15min | 9254 | +0.142 | +7079.59€ | 0 | 22 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#DOGE | 9272 | +0.223 | +8018.20€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#DOGE#15min | 9272 | +0.223 | +8018.20€ | 0 | 18 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#ETH | 9863 | +0.133 | +7873.05€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#ETH#15min | 9863 | +0.133 | +7873.05€ | 0 | 23 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#SOL | 10864 | +0.125 | +8545.86€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#SOL#15min | 10864 | +0.125 | +8545.86€ | 0 | 21 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#XRP | 9678 | +0.230 | +8661.83€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#XRP#15min | 9678 | +0.230 | +8661.83€ | 0 | 25 |
| ✅ GBM_LATE_15M_PYCONFIRMADO | 16081 | +0.127 | +8269.70€ | 0 | 15 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#15min | 16081 | +0.127 | +8269.70€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BNB | 693 | +0.162 | +453.29€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BNB#15min | 693 | +0.162 | +453.29€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BTC | 4343 | +0.128 | +2324.84€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BTC#15min | 4343 | +0.128 | +2324.84€ | 0 | 15 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#DOGE | 640 | +0.146 | +338.93€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#DOGE#15min | 640 | +0.146 | +338.93€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#ETH | 4578 | +0.125 | +2350.41€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#ETH#15min | 4578 | +0.125 | +2350.41€ | 0 | 16 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#SOL | 4312 | +0.103 | +1845.91€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#SOL#15min | 4312 | +0.103 | +1845.91€ | 0 | 14 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#XRP | 1515 | +0.166 | +956.33€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#XRP#15min | 1515 | +0.166 | +956.33€ | 0 | 21 |
| ✅ GBM_LATE_15M_TARDIO | 73923 | +0.190 | +61862.72€ | 0 | 16 |
| ✅ GBM_LATE_15M_TARDIO#15min | 73923 | +0.190 | +61862.72€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#BNB | 11713 | +0.248 | +11206.25€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#BNB#15min | 11713 | +0.248 | +11206.25€ | 0 | 20 |
| ✅ GBM_LATE_15M_TARDIO#BTC | 11859 | +0.144 | +8709.83€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#BTC#15min | 11859 | +0.144 | +8709.83€ | 0 | 24 |
| ✅ GBM_LATE_15M_TARDIO#DOGE | 12521 | +0.233 | +11215.54€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#DOGE#15min | 12521 | +0.233 | +11215.54€ | 0 | 20 |
| ✅ GBM_LATE_15M_TARDIO#ETH | 12290 | +0.146 | +9380.18€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#ETH#15min | 12290 | +0.146 | +9380.18€ | 0 | 24 |
| ✅ GBM_LATE_15M_TARDIO#SOL | 13009 | +0.132 | +9721.64€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#SOL#15min | 13009 | +0.132 | +9721.64€ | 0 | 20 |
| ✅ GBM_LATE_15M_TARDIO#XRP | 12531 | +0.240 | +11629.27€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#XRP#15min | 12531 | +0.240 | +11629.27€ | 0 | 21 |
| ✅ GBM_LATE_5M | 18425 | +0.221 | +15643.57€ | 0 | 27 |
| ✅ GBM_LATE_5M#5min | 18425 | +0.221 | +15643.57€ | 0 | 0 |
| ✅ GBM_LATE_5M#BNB | 1971 | +0.254 | +1924.00€ | 0 | 0 |
| ✅ GBM_LATE_5M#BNB#5min | 1971 | +0.254 | +1924.00€ | 0 | 0 |
| ✅ GBM_LATE_5M#BTC | 3484 | +0.211 | +2974.33€ | 0 | 0 |
| ✅ GBM_LATE_5M#BTC#5min | 3484 | +0.211 | +2974.33€ | 0 | 24 |
| ✅ GBM_LATE_5M#DOGE | 2155 | +0.217 | +1784.42€ | 0 | 0 |
| ✅ GBM_LATE_5M#DOGE#5min | 2155 | +0.217 | +1784.42€ | 0 | 21 |
| ✅ GBM_LATE_5M#ETH | 5190 | +0.212 | +4093.20€ | 0 | 0 |
| ✅ GBM_LATE_5M#ETH#5min | 5190 | +0.212 | +4093.20€ | 0 | 26 |
| ✅ GBM_LATE_5M#SOL | 3346 | +0.234 | +3018.26€ | 0 | 0 |
| ✅ GBM_LATE_5M#SOL#5min | 3346 | +0.234 | +3018.26€ | 0 | 26 |
| ✅ GBM_LATE_5M#XRP | 2279 | +0.215 | +1849.37€ | 0 | 0 |
| ✅ GBM_LATE_5M#XRP#5min | 2279 | +0.215 | +1849.37€ | 0 | 0 |
| ✅ GBM_LATE_60M | 8192 | +0.107 | +3577.72€ | 0 | 16 |
| ✅ GBM_LATE_60M#60min | 8192 | +0.107 | +3577.72€ | 0 | 0 |
| ✅ GBM_LATE_60M#BNB | 457 | +0.297 | +538.69€ | 0 | 0 |
| ✅ GBM_LATE_60M#BNB#60min | 457 | +0.297 | +538.69€ | 0 | 0 |
| ✅ GBM_LATE_60M#BTC | 2285 | +0.065 | +717.46€ | 0 | 0 |
| ✅ GBM_LATE_60M#BTC#60min | 2285 | +0.065 | +717.46€ | 1 | 5 |
| ✅ GBM_LATE_60M#DOGE | 454 | +0.311 | +551.25€ | 0 | 0 |
| ✅ GBM_LATE_60M#DOGE#60min | 454 | +0.311 | +551.25€ | 0 | 0 |
| ✅ GBM_LATE_60M#ETH | 2156 | +0.064 | +706.28€ | 0 | 0 |
| ✅ GBM_LATE_60M#ETH#60min | 2156 | +0.064 | +706.28€ | 0 | 7 |
| ✅ GBM_LATE_60M#SOL | 2381 | +0.072 | +523.30€ | 0 | 0 |
| ✅ GBM_LATE_60M#SOL#60min | 2381 | +0.072 | +523.30€ | 0 | 10 |
| ✅ GBM_LATE_60M#XRP | 459 | +0.309 | +540.74€ | 0 | 0 |
| ✅ GBM_LATE_60M#XRP#60min | 459 | +0.309 | +540.74€ | 0 | 24 |
| 🚫 GBM_LATE_60M_FADE | 867 | -0.241 | -28.38€ | 8 | 0 |
| 🚫 GBM_LATE_60M_FADE#60min | 867 | -0.241 | -28.38€ | 0 | 0 |
| ✅ GBM_LATE_60M_FADE#BNB | 13 | +0.022 | +5.13€ | 0 | 0 |
| ✅ GBM_LATE_60M_FADE#BNB#60min | 13 | +0.022 | +5.13€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#BTC | 311 | -0.251 | -14.89€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#BTC#60min | 311 | -0.251 | -14.89€ | 4 | 0 |
| ✅ GBM_LATE_60M_FADE#DOGE | 13 | -0.108 | +0.16€ | 0 | 0 |
| ✅ GBM_LATE_60M_FADE#DOGE#60min | 13 | -0.108 | +0.16€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#ETH | 286 | -0.240 | -7.32€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#ETH#60min | 286 | -0.240 | -7.32€ | 8 | 0 |
| 🚫 GBM_LATE_60M_FADE#SOL | 240 | -0.244 | -10.47€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#SOL#60min | 240 | -0.244 | -10.47€ | 6 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO | 3023 | +0.098 | +865.56€ | 0 | 11 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#60min | 3023 | +0.098 | +865.56€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#BNB | 6 | +0.037 | +0.36€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#BNB#60min | 6 | +0.037 | +0.36€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#BTC | 1017 | +0.070 | +290.03€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#BTC#60min | 1017 | +0.070 | +290.03€ | 1 | 3 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#DOGE | 80 | +0.207 | +50.78€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#DOGE#60min | 80 | +0.207 | +50.78€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#ETH | 846 | +0.054 | +158.71€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#ETH#60min | 846 | +0.054 | +158.71€ | 1 | 14 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#SOL | 752 | +0.161 | +256.44€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#SOL#60min | 752 | +0.161 | +256.44€ | 2 | 11 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#XRP | 322 | +0.123 | +109.24€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#XRP#60min | 322 | +0.123 | +109.24€ | 0 | 0 |
| ✅ LATE_WINDOW_5MIN | 574 | +0.290 | +651.38€ | 1 | 10 |
| ✅ LATE_WINDOW_5MIN#5min | 574 | +0.290 | +651.38€ | 0 | 0 |
| ✅ LATE_WINDOW_5MIN#BTC | 574 | +0.290 | +651.38€ | 0 | 0 |
| ✅ LATE_WINDOW_5MIN#BTC#5min | 574 | +0.290 | +651.38€ | 1 | 10 |
| ✅ LEADLAG_BTC_XRP_15M | 5645 | +0.096 | +1216.44€ | 0 | 0 |
| ✅ LEADLAG_BTC_XRP_15M#15min | 5645 | +0.096 | +1216.44€ | 0 | 0 |
| ✅ LEADLAG_BTC_XRP_15M#XRP | 5645 | +0.096 | +1216.44€ | 0 | 0 |
| ✅ LEADLAG_BTC_XRP_15M#XRP#15min | 5645 | +0.096 | +1216.44€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M | 2637 | +0.029 | +158.48€ | 4 | 0 |
| ✅ LIQUIDACIONES_15M#15min | 2637 | +0.029 | +158.48€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#BNB | 361 | +0.079 | +54.80€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#BNB#15min | 361 | +0.079 | +54.80€ | 0 | 1 |
| ✅ LIQUIDACIONES_15M#BTC | 449 | -0.014 | +10.06€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#BTC#15min | 449 | -0.014 | +10.06€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#DOGE | 306 | +0.058 | +33.99€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#DOGE#15min | 306 | +0.058 | +33.99€ | 1 | 3 |
| ✅ LIQUIDACIONES_15M#ETH | 538 | +0.039 | +40.14€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#ETH#15min | 538 | +0.039 | +40.14€ | 2 | 2 |
| ✅ LIQUIDACIONES_15M#SOL | 377 | -0.020 | +1.70€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#SOL#15min | 377 | -0.020 | +1.70€ | 2 | 0 |
| ✅ LIQUIDACIONES_15M#XRP | 606 | +0.038 | +17.79€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#XRP#15min | 606 | +0.038 | +17.79€ | 3 | 0 |
| ✅ LIQUIDACIONES_5M | 5077 | +0.021 | +251.44€ | 3 | 0 |
| ✅ LIQUIDACIONES_5M#5min | 5077 | +0.021 | +251.44€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BNB | 242 | +0.000 | -6.67€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BNB#5min | 242 | +0.000 | -6.67€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BTC | 1032 | +0.027 | +77.76€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BTC#5min | 1032 | +0.027 | +77.76€ | 2 | 1 |
| ✅ LIQUIDACIONES_5M#DOGE | 442 | +0.059 | +99.01€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#DOGE#5min | 442 | +0.059 | +99.01€ | 0 | 5 |
| ✅ LIQUIDACIONES_5M#ETH | 1889 | +0.025 | +46.37€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#ETH#5min | 1889 | +0.025 | +46.37€ | 5 | 0 |
| ✅ LIQUIDACIONES_5M#SOL | 843 | +0.009 | +1.74€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#SOL#5min | 843 | +0.009 | +1.74€ | 4 | 0 |
| ✅ LIQUIDACIONES_5M#XRP | 629 | -0.001 | +33.23€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#XRP#5min | 629 | -0.001 | +33.23€ | 2 | 1 |
| ✅ LIQUIDACIONES_60M | 3212 | -0.035 | -6.80€ | 4 | 0 |
| ✅ LIQUIDACIONES_60M#60min | 3212 | -0.035 | -6.80€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#BNB | 7 | +0.019 | +0.53€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#BNB#60min | 7 | +0.019 | +0.53€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#BTC | 942 | -0.036 | -17.84€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#BTC#60min | 942 | -0.036 | -17.84€ | 4 | 0 |
| ✅ LIQUIDACIONES_60M#DOGE | 6 | +0.037 | +1.02€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#DOGE#60min | 6 | +0.037 | +1.02€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#ETH | 1170 | -0.016 | +22.62€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#ETH#60min | 1170 | -0.016 | +22.62€ | 1 | 0 |
| ✅ LIQUIDACIONES_60M#SOL | 1053 | -0.057 | -13.50€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#SOL#60min | 1053 | -0.057 | -13.50€ | 3 | 0 |
| ✅ LIQUIDACIONES_60M#XRP | 34 | +0.028 | +0.37€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#XRP#60min | 34 | +0.028 | +0.37€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0 | 26034 | -0.033 | -315.95€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#15min | 12632 | -0.030 | -90.38€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#5min | 13402 | -0.034 | -225.57€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BNB | 903 | -0.055 | -51.02€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BNB#15min | 459 | -0.040 | -6.44€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BNB#5min | 444 | -0.070 | -44.58€ | 3 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BTC | 7262 | -0.026 | -29.98€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BTC#15min | 3427 | -0.023 | +6.55€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BTC#5min | 3835 | -0.029 | -36.53€ | 1 | 1 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#DOGE | 2304 | -0.029 | -0.19€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#DOGE#15min | 1194 | -0.027 | +5.94€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#DOGE#5min | 1110 | -0.032 | -6.13€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#ETH | 5986 | -0.031 | -74.78€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#ETH#15min | 2895 | -0.026 | -11.56€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#ETH#5min | 3091 | -0.035 | -63.22€ | 1 | 1 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#SOL | 4905 | -0.028 | +7.05€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#SOL#15min | 2405 | -0.030 | -0.81€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#SOL#5min | 2500 | -0.026 | +7.86€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#XRP | 4674 | -0.047 | -167.02€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#XRP#15min | 2252 | -0.048 | -84.06€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#XRP#5min | 2422 | -0.045 | -82.96€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M | 14662 | -0.012 | -218.19€ | 2 | 0 |
| ✅ MOMENTUM_IBS_15M#15min | 14662 | -0.012 | -218.19€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M#BNB | 578 | -0.010 | -0.50€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M#BNB#15min | 578 | -0.010 | -0.50€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M#BTC | 3379 | -0.021 | -71.38€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M#BTC#15min | 3379 | -0.021 | -71.38€ | 2 | 0 |
| ✅ MOMENTUM_IBS_15M#DOGE | 2562 | +0.007 | -17.72€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M#DOGE#15min | 2562 | +0.007 | -17.72€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M#ETH | 3075 | -0.015 | -29.21€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M#ETH#15min | 3075 | -0.015 | -29.21€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M#SOL | 3388 | -0.018 | -66.54€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M#SOL#15min | 3388 | -0.018 | -66.54€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M#XRP | 1680 | -0.005 | -32.85€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M#XRP#15min | 1680 | -0.005 | -32.85€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA | 79546 | -0.001 | +4135.75€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#15min | 79546 | -0.001 | +4135.75€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#BNB | 14119 | +0.027 | +1963.05€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#BNB#15min | 14119 | +0.027 | +1963.05€ | 2 | 4 |
| ✅ MOMENTUM_IBS_15M_BALLENA#BTC | 11747 | -0.038 | -164.72€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#BTC#15min | 11747 | -0.038 | -164.72€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#DOGE | 14267 | +0.026 | +1578.46€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#DOGE#15min | 14267 | +0.026 | +1578.46€ | 1 | 3 |
| ✅ MOMENTUM_IBS_15M_BALLENA#ETH | 11665 | -0.054 | -321.09€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#ETH#15min | 11665 | -0.054 | -321.09€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#SOL | 13237 | -0.004 | +377.63€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#SOL#15min | 13237 | -0.004 | +377.63€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#XRP | 14511 | +0.020 | +702.42€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#XRP#15min | 14511 | +0.020 | +702.42€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE | 7975 | -0.048 | -85.67€ | 4 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#15min | 7975 | -0.048 | -85.67€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BNB | 1272 | -0.002 | -14.14€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BNB#15min | 1272 | -0.002 | -14.14€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BTC | 2372 | -0.052 | -9.33€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BTC#15min | 2372 | -0.052 | -9.33€ | 3 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#DOGE | 114 | -0.026 | -0.94€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#DOGE#15min | 114 | -0.026 | -0.94€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#ETH | 842 | -0.113 | -30.79€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#ETH#15min | 842 | -0.113 | -30.79€ | 5 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#SOL | 2451 | -0.058 | +1.95€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#SOL#15min | 2451 | -0.058 | +1.95€ | 4 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#XRP | 924 | -0.022 | -32.42€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#XRP#15min | 924 | -0.022 | -32.42€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M | 5136 | +0.004 | -1.06€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#5min | 5136 | +0.004 | -1.06€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#BNB | 136 | -0.036 | -1.22€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#BNB#5min | 136 | -0.036 | -1.22€ | 1 | 1 |
| ✅ MOMENTUM_IBS_5M#BTC | 1015 | -0.011 | -22.92€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#BTC#5min | 1015 | -0.011 | -22.92€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#DOGE | 140 | -0.007 | -2.85€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#DOGE#5min | 140 | -0.007 | -2.85€ | 2 | 0 |
| ✅ MOMENTUM_IBS_5M#ETH | 1329 | +0.007 | +7.91€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#ETH#5min | 1329 | +0.007 | +7.91€ | 1 | 0 |
| ✅ MOMENTUM_IBS_5M#SOL | 1392 | +0.006 | -0.70€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#SOL#5min | 1392 | +0.006 | -0.70€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#XRP | 1124 | +0.017 | +18.71€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#XRP#5min | 1124 | +0.017 | +18.71€ | 1 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA | 194371 | -0.078 | +2071.32€ | 5 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#5min | 194371 | -0.078 | +2071.32€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#BNB | 33490 | -0.076 | +1909.17€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#BNB#5min | 33490 | -0.076 | +1909.17€ | 5 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#BTC | 30426 | -0.101 | -1426.20€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#BTC#5min | 30426 | -0.101 | -1426.20€ | 6 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#DOGE | 33894 | -0.067 | +1650.49€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#DOGE#5min | 33894 | -0.067 | +1650.49€ | 6 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#ETH | 29984 | -0.101 | -1061.61€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#ETH#5min | 29984 | -0.101 | -1061.61€ | 4 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#SOL | 33802 | -0.060 | +156.49€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#SOL#5min | 33802 | -0.060 | +156.49€ | 4 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#XRP | 32775 | -0.068 | +842.98€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#XRP#5min | 32775 | -0.068 | +842.98€ | 5 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE | 9782 | -0.035 | -180.29€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#5min | 9782 | -0.035 | -180.29€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BNB | 1016 | -0.016 | -17.41€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BNB#5min | 1016 | -0.016 | -17.41€ | 1 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BTC | 2404 | -0.047 | -29.51€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BTC#5min | 2404 | -0.047 | -29.51€ | 2 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#DOGE | 1046 | -0.027 | -36.66€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#DOGE#5min | 1046 | -0.027 | -36.66€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#ETH | 2720 | -0.023 | -29.85€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#ETH#5min | 2720 | -0.023 | -29.85€ | 1 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#SOL | 1375 | -0.061 | -28.94€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#SOL#5min | 1375 | -0.061 | -28.94€ | 5 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#XRP | 1221 | -0.035 | -37.92€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#XRP#5min | 1221 | -0.035 | -37.92€ | 1 | 0 |
| ✅ ORDER_FLOW_5M | 2585 | +0.118 | +1028.41€ | 0 | 4 |
| ✅ ORDER_FLOW_5M#5min | 2449 | +0.122 | +1015.82€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#BNB | 563 | +0.134 | +276.63€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#BNB#5min | 563 | +0.134 | +276.63€ | 0 | 5 |
| ✅ ORDER_FLOW_5M#DOGE | 510 | +0.121 | +188.36€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#DOGE#5min | 510 | +0.121 | +188.36€ | 0 | 3 |
| ✅ ORDER_FLOW_5M#ETH | 439 | +0.126 | +200.77€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#ETH#5min | 439 | +0.126 | +200.77€ | 0 | 4 |
| ✅ ORDER_FLOW_5M#SOL | 416 | +0.139 | +212.17€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#SOL#5min | 416 | +0.139 | +212.17€ | 0 | 4 |
| ✅ ORDER_FLOW_5M#XRP | 521 | +0.091 | +137.87€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#XRP#5min | 521 | +0.091 | +137.87€ | 0 | 1 |
| ✅ ORDER_FLOW_5M_REACTIVO | 2823 | -0.020 | -33.61€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#5min | 2823 | -0.020 | -33.61€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#BNB | 479 | -0.001 | +14.23€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#BNB#5min | 479 | -0.001 | +14.23€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#DOGE | 502 | -0.056 | -43.96€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#DOGE#5min | 502 | -0.056 | -43.96€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#ETH | 666 | -0.036 | -36.52€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#ETH#5min | 666 | -0.036 | -36.52€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#SOL | 583 | -0.009 | -4.18€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#SOL#5min | 583 | -0.009 | -4.18€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#XRP | 593 | +0.004 | +36.82€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#XRP#5min | 593 | +0.004 | +36.82€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM | 1539 | -0.039 | +149.55€ | 0 | 1 |
| ✅ PRICE_TARGET_GBM#BTC | 708 | -0.061 | +36.63€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#BTC#atexpiry | 551 | -0.057 | +62.20€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#BTC#reach | 157 | -0.072 | -25.57€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#ETH | 546 | +0.000 | +77.36€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#ETH#atexpiry | 391 | +0.011 | +90.14€ | 1 | 2 |
| ✅ PRICE_TARGET_GBM#ETH#reach | 155 | -0.029 | -12.78€ | 1 | 0 |
| ✅ PRICE_TARGET_GBM#SOL | 285 | -0.058 | +35.55€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#SOL#atexpiry | 244 | -0.057 | +32.08€ | 1 | 0 |
| ✅ PRICE_TARGET_GBM#SOL#reach | 41 | -0.058 | +3.47€ | 2 | 0 |
| ✅ PRICE_TARGET_GBM#atexpiry | 1186 | -0.035 | +184.42€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#reach | 353 | -0.052 | -34.88€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE | 1930 | -0.188 | -40.14€ | 4 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#BTC | 774 | -0.174 | -5.55€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#BTC#atexpiry | 679 | -0.171 | -1.26€ | 3 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#BTC#reach | 95 | -0.191 | -4.29€ | 3 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#ETH | 654 | -0.198 | -34.76€ | 0 | 0 |
| 🚫 PRICE_TARGET_GBM_FADE#ETH#atexpiry | 567 | -0.205 | -37.67€ | 4 | 1 |
| ✅ PRICE_TARGET_GBM_FADE#ETH#reach | 87 | -0.152 | +2.92€ | 4 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#SOL | 502 | -0.194 | +0.16€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#SOL#atexpiry | 462 | -0.190 | -1.11€ | 4 | 0 |
| 🚫 PRICE_TARGET_GBM_FADE#SOL#reach | 40 | -0.238 | +1.27€ | 1 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#atexpiry | 1708 | -0.188 | -40.04€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#reach | 222 | -0.188 | -0.10€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER | 654 | +0.372 | +565.39€ | 0 | 13 |
| ✅ RESOLUTION_SNIPER#BTC | 159 | +0.196 | +126.34€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER#BTC#sniper | 159 | +0.196 | +126.34€ | 0 | 8 |
| ✅ RESOLUTION_SNIPER#ETH | 149 | +0.367 | +107.66€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER#ETH#sniper | 149 | +0.367 | +107.66€ | 0 | 10 |
| ✅ RESOLUTION_SNIPER#SOL | 346 | +0.451 | +331.40€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER#SOL#sniper | 346 | +0.451 | +331.40€ | 0 | 12 |
| ✅ RESOLUTION_SNIPER#sniper | 654 | +0.372 | +565.39€ | 0 | 0 |
| 🚫 SMART_FLOW_1H | 29 | -0.274 | -13.82€ | 0 | 0 |
| ✅ SMART_FLOW_1H#BTC | 12 | -0.086 | -3.30€ | 0 | 0 |
| ✅ STREAK_FADE_15M | 1149 | +0.039 | +102.90€ | 2 | 3 |
| ✅ STREAK_FADE_15M#15min | 1149 | +0.039 | +102.90€ | 0 | 0 |
| ✅ STREAK_FADE_15M#DOGE | 367 | +0.020 | +5.82€ | 0 | 0 |
| ✅ STREAK_FADE_15M#DOGE#15min | 367 | +0.020 | +5.82€ | 0 | 0 |
| ✅ STREAK_FADE_15M#ETH | 86 | +0.045 | +7.59€ | 0 | 0 |
| ✅ STREAK_FADE_15M#ETH#15min | 86 | +0.045 | +7.59€ | 1 | 4 |
| ✅ STREAK_FADE_15M#SOL | 89 | +0.028 | +7.89€ | 0 | 0 |
| ✅ STREAK_FADE_15M#SOL#15min | 89 | +0.028 | +7.89€ | 2 | 2 |
| ✅ STREAK_FADE_15M#XRP | 607 | +0.050 | +81.60€ | 0 | 0 |
| ✅ STREAK_FADE_15M#XRP#15min | 607 | +0.050 | +81.60€ | 1 | 3 |
| ✅ STREAK_FADE_5M | 3826 | -0.023 | -146.19€ | 0 | 0 |
| ✅ STREAK_FADE_5M#5min | 3826 | -0.023 | -146.19€ | 0 | 0 |
| ✅ STREAK_FADE_5M#DOGE | 1142 | -0.024 | -41.52€ | 0 | 0 |
| ✅ STREAK_FADE_5M#DOGE#5min | 1142 | -0.024 | -41.52€ | 0 | 0 |
| ✅ STREAK_FADE_5M#ETH | 669 | -0.026 | -26.09€ | 0 | 0 |
| ✅ STREAK_FADE_5M#ETH#5min | 669 | -0.026 | -26.09€ | 1 | 0 |
| ✅ STREAK_FADE_5M#SOL | 242 | -0.053 | -20.57€ | 0 | 0 |
| ✅ STREAK_FADE_5M#SOL#5min | 242 | -0.053 | -20.57€ | 5 | 0 |
| ✅ STREAK_FADE_5M#XRP | 1773 | -0.017 | -58.01€ | 0 | 0 |
| ✅ STREAK_FADE_5M#XRP#5min | 1773 | -0.017 | -58.01€ | 2 | 0 |
| ✅ STREAK_FADE_60M | 203 | +0.012 | +1.40€ | 1 | 1 |
| ✅ STREAK_FADE_60M#60min | 203 | +0.012 | +1.40€ | 0 | 0 |
| ✅ STREAK_FADE_60M#BNB | 15 | +0.154 | +10.06€ | 0 | 0 |
| ✅ STREAK_FADE_60M#BNB#60min | 15 | +0.154 | +10.06€ | 0 | 0 |
| ✅ STREAK_FADE_60M#DOGE | 14 | +0.000 | -1.38€ | 0 | 0 |
| ✅ STREAK_FADE_60M#DOGE#60min | 14 | +0.000 | -1.38€ | 0 | 0 |
| ✅ STREAK_FADE_60M#ETH | 63 | -0.023 | -2.15€ | 0 | 0 |
| ✅ STREAK_FADE_60M#ETH#60min | 63 | -0.023 | -2.15€ | 4 | 0 |
| ✅ STREAK_FADE_60M#SOL | 101 | -0.005 | -6.20€ | 0 | 0 |
| ✅ STREAK_FADE_60M#SOL#60min | 101 | -0.005 | -6.20€ | 1 | 1 |
| ✅ STREAK_FADE_60M#XRP | 10 | +0.042 | +1.07€ | 0 | 0 |
| ✅ STREAK_FADE_60M#XRP#60min | 10 | +0.042 | +1.07€ | 0 | 0 |
| ✅ STREAK_MOM_5M | 12134 | +0.013 | +74.17€ | 0 | 0 |
| ✅ STREAK_MOM_5M#5min | 12134 | +0.013 | +74.17€ | 0 | 0 |
| ✅ STREAK_MOM_5M#DOGE | 3095 | +0.015 | +17.62€ | 0 | 0 |
| ✅ STREAK_MOM_5M#DOGE#5min | 3095 | +0.015 | +17.62€ | 0 | 0 |
| ✅ STREAK_MOM_5M#ETH | 3259 | +0.011 | +24.22€ | 0 | 0 |
| ✅ STREAK_MOM_5M#ETH#5min | 3259 | +0.011 | +24.22€ | 1 | 0 |
| ✅ STREAK_MOM_5M#SOL | 3118 | +0.009 | +4.31€ | 0 | 0 |
| ✅ STREAK_MOM_5M#SOL#5min | 3118 | +0.009 | +4.31€ | 1 | 0 |
| ✅ STREAK_MOM_5M#XRP | 2662 | +0.017 | +28.02€ | 0 | 0 |
| ✅ STREAK_MOM_5M#XRP#5min | 2662 | +0.017 | +28.02€ | 1 | 0 |
| ✅ STRUCT_NO_15M | 15346 | +0.019 | +12.16€ | 2 | 0 |
| ✅ STRUCT_NO_15M#15min | 15346 | +0.019 | +12.16€ | 0 | 0 |
| ✅ STRUCT_NO_15M#BTC | 6010 | +0.019 | -2.92€ | 0 | 0 |
| ✅ STRUCT_NO_15M#BTC#15min | 6010 | +0.019 | -2.92€ | 1 | 0 |
| ✅ STRUCT_NO_15M#ETH | 5609 | +0.022 | +19.31€ | 0 | 0 |
| ✅ STRUCT_NO_15M#ETH#15min | 5609 | +0.022 | +19.31€ | 4 | 0 |
| ✅ STRUCT_NO_15M#SOL | 3727 | +0.014 | -4.23€ | 0 | 0 |
| ✅ STRUCT_NO_15M#SOL#15min | 3727 | +0.014 | -4.23€ | 1 | 0 |
| ✅ UPDOWN_GBM | 138481 | +0.060 | +13331.04€ | 0 | 0 |
| ✅ UPDOWN_GBM#15min | 34760 | +0.078 | +6757.70€ | 0 | 10 |
| ✅ UPDOWN_GBM#240min | 3936 | -0.001 | +46.11€ | 0 | 0 |
| ✅ UPDOWN_GBM#5min | 90791 | +0.062 | +6381.88€ | 0 | 0 |
| ✅ UPDOWN_GBM#60min | 8511 | -0.002 | +154.88€ | 1 | 0 |
| ✅ UPDOWN_GBM#BNB | 12286 | +0.105 | +2351.20€ | 0 | 0 |
| ✅ UPDOWN_GBM#BNB#15min | 2468 | +0.164 | +1147.77€ | 0 | 0 |
| ✅ UPDOWN_GBM#BNB#240min | 90 | -0.011 | -2.00€ | 0 | 0 |
| ✅ UPDOWN_GBM#BNB#5min | 9728 | +0.091 | +1205.42€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC | 31761 | +0.056 | +2789.97€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#15min | 4783 | +0.077 | +1044.59€ | 0 | 11 |
| ✅ UPDOWN_GBM#BTC#240min | 1177 | +0.000 | +24.59€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#5min | 21785 | +0.065 | +1615.15€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#60min | 3842 | -0.002 | +102.85€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#daily | 174 | -0.062 | +2.79€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE | 15174 | +0.074 | +1679.04€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE#15min | 2208 | +0.158 | +956.54€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE#240min | 86 | +0.023 | -0.87€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE#5min | 12880 | +0.060 | +723.36€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH | 32703 | +0.049 | +2340.18€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#15min | 8131 | +0.071 | +1272.00€ | 0 | 8 |
| ✅ UPDOWN_GBM#ETH#240min | 1140 | +0.005 | +16.16€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#5min | 20138 | +0.051 | +1005.85€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#60min | 3132 | -0.003 | +45.82€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#daily | 162 | -0.098 | +0.36€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL | 28234 | +0.042 | +1675.02€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#15min | 9318 | +0.035 | +530.75€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#240min | 1046 | -0.011 | +9.84€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#5min | 16237 | +0.055 | +1140.39€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#60min | 1488 | +0.001 | +4.87€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#daily | 145 | -0.146 | -10.84€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP | 18321 | +0.074 | +2497.47€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP#15min | 7852 | +0.088 | +1806.03€ | 0 | 9 |
| ✅ UPDOWN_GBM#XRP#240min | 397 | +0.006 | -1.62€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP#5min | 10023 | +0.065 | +691.70€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP#60min | 49 | +0.010 | +1.35€ | 0 | 0 |
| ✅ UPDOWN_GBM#daily | 481 | -0.100 | -7.69€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD | 1184 | +0.361 | +451.90€ | 0 | 10 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#15min | 1184 | +0.361 | +451.90€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC | 573 | +0.357 | +203.88€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min | 573 | +0.357 | +203.88€ | 0 | 14 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH | 611 | +0.363 | +248.02€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min | 611 | +0.363 | +248.02€ | 0 | 14 |
| ✅ UPDOWN_GBM_15M_TARDIO | 32929 | -0.015 | +8396.95€ | 2 | 7 |
| ✅ UPDOWN_GBM_15M_TARDIO#15min | 32929 | -0.015 | +8396.95€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BNB | 2842 | -0.042 | +751.97€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BNB#15min | 2842 | -0.042 | +751.97€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BTC | 6103 | -0.114 | +392.31€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BTC#15min | 6103 | -0.114 | +392.31€ | 4 | 10 |
| ✅ UPDOWN_GBM_15M_TARDIO#DOGE | 1380 | +0.222 | +1156.39€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#DOGE#15min | 1380 | +0.222 | +1156.39€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#ETH | 4495 | +0.218 | +2842.62€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#ETH#15min | 4495 | +0.218 | +2842.62€ | 1 | 21 |
| ✅ UPDOWN_GBM_15M_TARDIO#SOL | 9164 | -0.055 | +1424.76€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#SOL#15min | 9164 | -0.055 | +1424.76€ | 4 | 6 |
| ✅ UPDOWN_GBM_15M_TARDIO#XRP | 8945 | -0.050 | +1828.92€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#XRP#15min | 8945 | -0.050 | +1828.92€ | 3 | 6 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7 | 425 | +0.067 | +51.53€ | 0 | 10 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7#15min | 425 | +0.067 | +51.53€ | 0 | 0 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7#ETH | 425 | +0.067 | +51.53€ | 0 | 0 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7#ETH#15min | 425 | +0.067 | +51.53€ | 0 | 10 |
| ✅ UPDOWN_GBM_IBS_ALTO | 2139 | +0.284 | +1836.54€ | 0 | 10 |
| ✅ UPDOWN_GBM_IBS_ALTO#15min | 2139 | +0.284 | +1836.54€ | 0 | 0 |
| ✅ UPDOWN_GBM_IBS_ALTO#BTC | 1128 | +0.275 | +895.49€ | 0 | 0 |
| ✅ UPDOWN_GBM_IBS_ALTO#BTC#15min | 1128 | +0.275 | +895.49€ | 0 | 11 |
| ✅ UPDOWN_GBM_IBS_ALTO#ETH | 1011 | +0.294 | +941.05€ | 0 | 0 |
| ✅ UPDOWN_GBM_IBS_ALTO#ETH#15min | 1011 | +0.294 | +941.05€ | 0 | 10 |
| ✅ UPDOWN_OU_5M | 940 | -0.122 | -97.65€ | 3 | 0 |
| ✅ UPDOWN_OU_5M#5min | 940 | -0.122 | -97.65€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#BNB | 313 | -0.081 | -36.53€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#BNB#5min | 313 | -0.081 | -36.53€ | 3 | 0 |
| ✅ UPDOWN_OU_5M#BTC | 304 | -0.095 | -27.01€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#BTC#5min | 304 | -0.095 | -27.01€ | 2 | 0 |
| ✅ UPDOWN_OU_5M#DOGE | 35 | -0.176 | -5.86€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#DOGE#5min | 35 | -0.176 | -5.86€ | 1 | 0 |
| ✅ UPDOWN_OU_5M#ETH | 106 | -0.194 | -15.34€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#ETH#5min | 106 | -0.194 | -15.34€ | 3 | 0 |
| ✅ UPDOWN_OU_5M#SOL | 143 | -0.183 | -6.96€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#SOL#5min | 143 | -0.183 | -6.96€ | 7 | 0 |
| ✅ UPDOWN_OU_5M#XRP | 39 | -0.159 | -5.96€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#XRP#5min | 39 | -0.159 | -5.96€ | 0 | 0 |
| ✅ WEEKLY_PRICE | 5946 | +0.289 | +2502.85€ | 0 | 3 |
| ✅ WEEKLY_PRICE#BTC | 2350 | +0.244 | +394.15€ | 0 | 3 |
| ✅ WEEKLY_PRICE#ETH | 2294 | +0.282 | +905.08€ | 0 | 3 |
| ✅ WEEKLY_PRICE#SOL | 1302 | +0.382 | +1203.62€ | 0 | 1 |