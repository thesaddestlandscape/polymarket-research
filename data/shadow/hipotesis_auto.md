# Hipótesis automáticas — 2026-12-02 00:27 UTC
_Generado por shadow_postmortem.py sobre 1571058 resoluciones (PNL=+225586.33€)_

## Patrones causales activos

### BALLENAS_CONFIRMADAS_15M
- **FILTRO** `py_entrada` > `0.495` → IC=-0.239 (n=236)

  - _Acción_: SKIP cuando `py_entrada` > 0.495
  - _Potencial_: sin este filtro IC_bueno=+0.111 (n=746)

- **PATRÓN** `py_entrada` > `0.505` → IC=+0.193 (n=1143)

  - _Acción_: Kelly boost +0.96€ cuando `py_entrada` > 0.505 (IC base=+0.123)

- **PATRÓN** `n_total_lado` > `61.0` → IC=+0.176 (n=362)

  - _Acción_: Kelly boost +0.88€ cuando `n_total_lado` > 61.0 (IC base=+0.123)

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

- **PATRÓN** `n_total_lado` > `63.0` → IC=+0.185 (n=319)

  - _Acción_: Kelly boost +0.93€ cuando `n_total_lado` > 63.0 (IC base=+0.124)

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
- **PATRÓN** `py_entrada` > `0.68` → IC=+0.208 (n=32417)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.68 (IC base=+0.102)

- **PATRÓN** `libro_liquidez` > `7516.9514` → IC=+0.146 (n=2625)

  - _Acción_: Kelly boost +0.73€ cuando `libro_liquidez` > 7516.9514 (IC base=+0.102)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.127 (n=29247)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.64€ cuando `hora_utc` > 17.0 (IC base=+0.123)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.127 (n=35235)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.63€ cuando `hora_utc` < 7.0 (IC base=+0.123)

- **PATRÓN** `py_entrada` < `0.35` → IC=+0.223 (n=26253)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.35 (IC base=+0.123)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.134 (n=9238)

  - _Acción_: Kelly boost +0.67€ cuando `libro_spread` < 0.01 (IC base=+0.123)

### FAVORITO_CONFIRMADO#BTC#15min
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.177 (n=2279)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.89€ cuando `hora_utc` > 5.0 (IC base=+0.170)

- **PATRÓN** `py_entrada` > `0.755` → IC=+0.358 (n=751)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.755 (IC base=+0.170)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.173 (n=2782)

  - _Acción_: Kelly boost +0.86€ cuando `libro_spread` < 0.01 (IC base=+0.170)

- **PATRÓN** `libro_liquidez` > `16120.1033` → IC=+0.180 (n=724)

  - _Acción_: Kelly boost +0.90€ cuando `libro_liquidez` > 16120.1033 (IC base=+0.170)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.183 (n=1993)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 7.0 (IC base=+0.175)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.178 (n=2226)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.89€ cuando `hora_utc` < 17.0 (IC base=+0.175)

- **PATRÓN** `py_entrada` < `0.265` → IC=+0.328 (n=764)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.265 (IC base=+0.175)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.178 (n=2849)

  - _Acción_: Kelly boost +0.89€ cuando `libro_spread` < 0.01 (IC base=+0.175)

- **PATRÓN** `libro_liquidez` > `15911.801` → IC=+0.182 (n=736)

  - _Acción_: Kelly boost +0.91€ cuando `libro_liquidez` > 15911.801 (IC base=+0.175)

### FAVORITO_CONFIRMADO#BTC#60min
- **FILTRO** `py_entrada` < `0.55` → IC=-0.337 (n=96)

  - _Acción_: SKIP cuando `py_entrada` < 0.55
  - _Potencial_: sin este filtro IC_bueno=+0.088 (n=2587)

- **PATRÓN** `py_entrada` > `0.615` → IC=+0.172 (n=675)

  - _Acción_: Kelly boost +0.86€ cuando `py_entrada` > 0.615 (IC base=+0.072)

- **PATRÓN** `py_entrada` < `0.45` → IC=+0.124 (n=2360)

  - _Acción_: Kelly boost +0.62€ cuando `py_entrada` < 0.45 (IC base=+0.089)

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

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.199 (n=2889)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.99€ cuando `hora_utc` > 7.0 (IC base=+0.189)

- **PATRÓN** `py_entrada` < `0.275` → IC=+0.332 (n=1040)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.275 (IC base=+0.189)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.194 (n=3326)

  - _Acción_: Kelly boost +0.97€ cuando `libro_spread` < 0.01 (IC base=+0.189)

### FAVORITO_CONFIRMADO#ETH#60min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.135 (n=516)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.68€ cuando `hora_utc` > 18.0 (IC base=+0.131)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.137 (n=1030)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.68€ cuando `hora_utc` < 11.0 (IC base=+0.131)

- **PATRÓN** `py_entrada` > `0.65` → IC=+0.240 (n=705)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.65 (IC base=+0.131)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.141 (n=1239)

  - _Acción_: Kelly boost +0.70€ cuando `libro_spread` < 0.01 (IC base=+0.131)

- **PATRÓN** `libro_liquidez` > `4398.6513` → IC=+0.154 (n=157)

  - _Acción_: Kelly boost +0.77€ cuando `libro_liquidez` > 4398.6513 (IC base=+0.078)

### FAVORITO_CONFIRMADO#SOL#15min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.247 (n=1017)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.226)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.227 (n=2074)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 12.0 (IC base=+0.226)

- **PATRÓN** `py_entrada` > `0.83` → IC=+0.421 (n=1425)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.83 (IC base=+0.226)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.142 (n=1533)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.71€ cuando `hora_utc` > 7.0 (IC base=+0.141)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.152 (n=779)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.76€ cuando `hora_utc` < 7.0 (IC base=+0.141)

- **PATRÓN** `py_entrada` < `0.315` → IC=+0.295 (n=558)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.315 (IC base=+0.141)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.141 (n=988)

  - _Acción_: Kelly boost +0.71€ cuando `libro_spread` < 0.01 (IC base=+0.141)

### FAVORITO_CONFIRMADO#SOL#60min
- **FILTRO** `py_entrada` < `0.55` → IC=-0.306 (n=153)

  - _Acción_: SKIP cuando `py_entrada` < 0.55
  - _Potencial_: sin este filtro IC_bueno=+0.167 (n=518)

- **PATRÓN** `py_entrada` > `0.55` → IC=+0.167 (n=518)

  - _Acción_: Kelly boost +0.84€ cuando `py_entrada` > 0.55 (IC base=+0.059)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.142 (n=590)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.71€ cuando `hora_utc` > 17.0 (IC base=+0.125)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.136 (n=1132)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.68€ cuando `hora_utc` < 12.0 (IC base=+0.125)

- **PATRÓN** `py_entrada` < `0.325` → IC=+0.258 (n=534)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.325 (IC base=+0.125)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION
- **FILTRO** `hora_utc` > `10.0` → IC=-0.295 (n=76)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 10.0
  - _Potencial_: sin este filtro IC_bueno=-0.237 (n=158)

- **FILTRO** `libro_liquidez` < `8957.4571` → IC=-0.263 (n=175)

  - _Acción_: SKIP cuando `libro_liquidez` < 8957.4571
  - _Potencial_: sin este filtro IC_bueno=-0.238 (n=59)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.195 (n=27774)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.98€ cuando `hora_utc` > 6.0 (IC base=+0.190)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.190 (n=24679)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.95€ cuando `hora_utc` < 15.0 (IC base=+0.190)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.216 (n=9403)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.190)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.336 (n=363)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.190)

- **PATRÓN** `libro_liquidez` > `5024.6381` → IC=+0.335 (n=258)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 5024.6381 (IC base=+0.190)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BNB#15min
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.159 (n=6683)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.80€ cuando `hora_utc` > 5.0 (IC base=+0.155)

- **PATRÓN** `py_entrada` < `0.75` → IC=+0.171 (n=6627)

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

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.208 (n=4221)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.203)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.206 (n=2806)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.203)

- **PATRÓN** `py_entrada` > `0.72` → IC=+0.245 (n=1960)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.72 (IC base=+0.203)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#DOGE#15min
- **PATRÓN** `hora_utc` > `6.0` → IC=+0.180 (n=6142)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.90€ cuando `hora_utc` > 6.0 (IC base=+0.172)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.173 (n=5466)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.86€ cuando `hora_utc` < 15.0 (IC base=+0.172)

- **PATRÓN** `py_entrada` < `0.73` → IC=+0.175 (n=6605)

  - _Acción_: Kelly boost +0.88€ cuando `py_entrada` < 0.73 (IC base=+0.172)

- **PATRÓN** `py_entrada` > `0.71` → IC=+0.181 (n=5111)

  - _Acción_: Kelly boost +0.91€ cuando `py_entrada` > 0.71 (IC base=+0.172)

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
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.185 (n=6326)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.93€ cuando `hora_utc` > 5.0 (IC base=+0.183)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.188 (n=4010)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.94€ cuando `hora_utc` < 11.0 (IC base=+0.183)

- **PATRÓN** `py_entrada` > `0.73` → IC=+0.197 (n=2019)

  - _Acción_: Kelly boost +0.99€ cuando `py_entrada` > 0.73 (IC base=+0.183)

### FAVORITO_CONFIRMADO_15MIN_EXTREMO
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.430 (n=1096)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.425)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.426 (n=1088)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 17.0 (IC base=+0.425)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.439 (n=1103)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.425)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.431 (n=1153)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.425)

- **PATRÓN** `libro_liquidez` > `14030.2627` → IC=+0.452 (n=354)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 14030.2627 (IC base=+0.425)

### FAVORITO_CONFIRMADO_15MIN_EXTREMO#BTC#15min
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.440 (n=479)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.439)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.443 (n=469)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 17.0 (IC base=+0.439)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.450 (n=502)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.439)

- **PATRÓN** `libro_liquidez` > `15193.7315` → IC=+0.448 (n=304)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 15193.7315 (IC base=+0.439)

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
- **PATRÓN** `hora_utc` > `7.0` → IC=+0.415 (n=187)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 7.0 (IC base=+0.403)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.401 (n=179)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.403)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.421 (n=188)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.403)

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

- **PATRÓN** `hora_utc` > `18.0` → IC=+0.210 (n=32863)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.199)

- **PATRÓN** `py_entrada` > `0.75` → IC=+0.237 (n=37296)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.75 (IC base=+0.199)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB#5min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.183 (n=5737)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 18.0 (IC base=+0.175)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.176 (n=12244)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.88€ cuando `hora_utc` < 12.0 (IC base=+0.175)

- **PATRÓN** `py_entrada` > `0.71` → IC=+0.185 (n=17719)

  - _Acción_: Kelly boost +0.92€ cuando `py_entrada` > 0.71 (IC base=+0.175)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BTC#5min
- **PATRÓN** `hora_utc` > `6.0` → IC=+0.226 (n=15934)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.223)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.277 (n=6631)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.223)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#DOGE#5min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.197 (n=5625)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.98€ cuando `hora_utc` > 18.0 (IC base=+0.180)

- **PATRÓN** `py_entrada` > `0.72` → IC=+0.196 (n=13449)

  - _Acción_: Kelly boost +0.98€ cuando `py_entrada` > 0.72 (IC base=+0.180)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#ETH#5min
- **FILTRO** `py_entrada` < `0.855` → IC=-0.357 (n=19)

  - _Acción_: SKIP cuando `py_entrada` < 0.855
  - _Potencial_: sin este filtro IC_bueno=-0.167 (n=7)

- **PATRÓN** `hora_utc` > `18.0` → IC=+0.228 (n=5360)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.218)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.222 (n=6130)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.218)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.260 (n=6438)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.218)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#SOL#5min
- **FILTRO** `py_entrada` < `0.775` → IC=-0.206 (n=15)

  - _Acción_: SKIP cuando `py_entrada` < 0.775
  - _Potencial_: sin este filtro IC_bueno=-0.167 (n=10)

- **FILTRO** `libro_liquidez` < `3197.0694` → IC=-0.278 (n=16)

  - _Acción_: SKIP cuando `libro_liquidez` < 3197.0694
  - _Potencial_: sin este filtro IC_bueno=-0.045 (n=9)

- **PATRÓN** `hora_utc` > `18.0` → IC=+0.218 (n=5411)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.206)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.253 (n=6748)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.206)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#XRP#5min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.203 (n=5471)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.196)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.200 (n=6350)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.196)

- **PATRÓN** `py_entrada` > `0.75` → IC=+0.242 (n=6416)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.75 (IC base=+0.196)

### FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA
- **PATRÓN** `py_entrada` < `0.38` → IC=+0.196 (n=13644)

  - _Acción_: Kelly boost +0.98€ cuando `py_entrada` < 0.38 (IC base=+0.117)

- **PATRÓN** `restante_min` > `4.96` → IC=+0.139 (n=15160)

  - _Acción_: Kelly boost +0.70€ cuando `restante_min` > 4.96 (IC base=+0.117)

- **PATRÓN** `lag_apertura_s` < `3.3` → IC=+0.139 (n=16878)

  - _Acción_: Kelly boost +0.70€ cuando `lag_apertura_s` < 3.3 (IC base=+0.117)

### FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#DOGE#5min
- **PATRÓN** `py_entrada` < `0.38` → IC=+0.197 (n=6613)

  - _Acción_: Kelly boost +0.98€ cuando `py_entrada` < 0.38 (IC base=+0.118)

- **PATRÓN** `restante_min` > `4.96` → IC=+0.143 (n=6910)

  - _Acción_: Kelly boost +0.72€ cuando `restante_min` > 4.96 (IC base=+0.118)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.126 (n=8471)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.63€ cuando `hora_utc` < 7.0 (IC base=+0.118)

- **PATRÓN** `lag_apertura_s` < `3.68` → IC=+0.142 (n=8392)

  - _Acción_: Kelly boost +0.71€ cuando `lag_apertura_s` < 3.68 (IC base=+0.118)

### FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#XRP#5min
- **PATRÓN** `py_entrada` < `0.38` → IC=+0.196 (n=7031)

  - _Acción_: Kelly boost +0.98€ cuando `py_entrada` < 0.38 (IC base=+0.116)

- **PATRÓN** `restante_min` > `4.95` → IC=+0.136 (n=9120)

  - _Acción_: Kelly boost +0.68€ cuando `restante_min` > 4.95 (IC base=+0.116)

- **PATRÓN** `lag_apertura_s` < `2.84` → IC=+0.136 (n=8464)

  - _Acción_: Kelly boost +0.68€ cuando `lag_apertura_s` < 2.84 (IC base=+0.116)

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
- **FILTRO** `hora_utc` < `5.0` → IC=-0.311 (n=35)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 5.0
  - _Potencial_: sin este filtro IC_bueno=-0.181 (n=180)

- **FILTRO** `py_entrada` > `0.745` → IC=-0.365 (n=50)

  - _Acción_: SKIP cuando `py_entrada` > 0.745
  - _Potencial_: sin este filtro IC_bueno=-0.153 (n=165)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.302 (n=225)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.255)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.272 (n=497)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.255)

- **PATRÓN** `libro_liquidez` > `1362.2836` → IC=+0.286 (n=391)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1362.2836 (IC base=+0.255)

### FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#SOL#15min
- **FILTRO** `hora_utc` < `5.0` → IC=-0.311 (n=35)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 5.0
  - _Potencial_: sin este filtro IC_bueno=-0.181 (n=180)

- **FILTRO** `py_entrada` > `0.745` → IC=-0.365 (n=50)

  - _Acción_: SKIP cuando `py_entrada` > 0.745
  - _Potencial_: sin este filtro IC_bueno=-0.153 (n=165)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.302 (n=225)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.255)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.272 (n=497)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.255)

- **PATRÓN** `libro_liquidez` > `1362.2836` → IC=+0.286 (n=391)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1362.2836 (IC base=+0.255)

### GBM_LATE_15M
- **PATRÓN** `drift_60min` |x|≤ `0.5115` → IC=+0.139 (n=22009)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.69€ cuando `drift_60min` |x|≤ 0.5115 (IC base=+0.124)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.127 (n=22308)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.64€ cuando `hora_utc` > 6.0 (IC base=+0.124)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.127 (n=15278)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.63€ cuando `hora_utc` < 12.0 (IC base=+0.124)

- **PATRÓN** `ibs_20min` > `0.9717` → IC=+0.245 (n=7336)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9717 (IC base=+0.124)

- **PATRÓN** `dist_vwap_pct` > `0.8904` → IC=+0.285 (n=1195)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.8904 (IC base=+0.124)

- **PATRÓN** `sigma_ewma_delta_pct` > `3.455` → IC=+0.188 (n=11054)

  - _Acción_: Kelly boost +0.94€ cuando `sigma_ewma_delta_pct` > 3.455 (IC base=+0.124)

- **PATRÓN** `volumen_regimen` > `0.6895` → IC=+0.263 (n=6038)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6895 (IC base=+0.124)

- **PATRÓN** `volumen_pendiente_norm` > `0.3057` → IC=+0.254 (n=2285)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3057 (IC base=+0.124)

- **PATRÓN** `volumen_spike_ratio` > `2.7678` → IC=+0.233 (n=5335)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7678 (IC base=+0.124)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.141 (n=10431)

  - _Acción_: Kelly boost +0.70€ cuando `libro_spread` < 0.01 (IC base=+0.124)

- **PATRÓN** `libro_liquidez` > `5180.3881` → IC=+0.147 (n=7336)

  - _Acción_: Kelly boost +0.74€ cuando `libro_liquidez` > 5180.3881 (IC base=+0.124)

- **PATRÓN** `sigma_h` < `0.0067` → IC=+0.123 (n=13929)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.61€ cuando `sigma_h` < 0.0067 (IC base=+0.087)

- **PATRÓN** `ibs_20min` < `0.564` → IC=+0.144 (n=27855)

  - _Acción_: Kelly boost +0.72€ cuando `ibs_20min` < 0.564 (IC base=+0.087)

- **PATRÓN** `dist_vwap_pct` > `0.6852` → IC=+0.193 (n=1871)

  - _Acción_: Kelly boost +0.97€ cuando `dist_vwap_pct` > 0.6852 (IC base=+0.087)

- **PATRÓN** `dist_vwap_pct` < `0.1809` → IC=+0.195 (n=11454)

  - _Acción_: Kelly boost +0.97€ cuando `dist_vwap_pct` < 0.1809 (IC base=+0.087)

- **PATRÓN** `volumen_regimen` < `0.6898` → IC=+0.200 (n=5114)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6898 (IC base=+0.087)

- **PATRÓN** `volumen_pendiente_norm` > `0.2981` → IC=+0.232 (n=2830)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2981 (IC base=+0.087)

- **PATRÓN** `volumen_spike_ratio` > `2.301` → IC=+0.213 (n=8962)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.301 (IC base=+0.087)

- **PATRÓN** `ballena_activa_n` < `99.0` → IC=+0.227 (n=19743)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 99.0 (IC base=+0.087)

### GBM_LATE_15M#BNB#15min
- **PATRÓN** `sigma_h` > `0.0085` → IC=+0.229 (n=3123)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0085 (IC base=+0.209)

- **PATRÓN** `drift_60min` |x|≤ `0.3065` → IC=+0.211 (n=4120)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.3065 (IC base=+0.209)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.219 (n=2293)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.209)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.212 (n=3123)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.209)

- **PATRÓN** `ibs_20min` > `0.9813` → IC=+0.269 (n=2122)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9813 (IC base=+0.209)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.8` → IC=+0.287 (n=1116)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.8 (IC base=+0.209)

- **PATRÓN** `volumen_pendiente_norm` > `0.2351` → IC=+0.256 (n=817)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2351 (IC base=+0.209)

- **PATRÓN** `volumen_spike_ratio` > `2.2962` → IC=+0.220 (n=2043)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2962 (IC base=+0.209)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.219 (n=4735)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.209)

- **PATRÓN** `libro_liquidez` > `2059.1674` → IC=+0.215 (n=1561)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2059.1674 (IC base=+0.209)

- **PATRÓN** `sigma_h` < `0.0083` → IC=+0.239 (n=2849)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0083 (IC base=+0.237)

- **PATRÓN** `sigma_h` > `0.0066` → IC=+0.239 (n=3813)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0066 (IC base=+0.237)

- **PATRÓN** `drift_60min` |x|≤ `0.0979` → IC=+0.269 (n=1424)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0979 (IC base=+0.237)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.240 (n=4452)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.237)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.241 (n=1947)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.237)

- **PATRÓN** `ibs_20min` < `0.4842` → IC=+0.253 (n=3754)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4842 (IC base=+0.237)

- **PATRÓN** `sigma_ewma_delta_pct` < `1.946` → IC=+0.241 (n=4383)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 1.946 (IC base=+0.237)

- **PATRÓN** `volumen_pendiente_norm` < `0.0733` → IC=+0.239 (n=3705)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0733 (IC base=+0.237)

- **PATRÓN** `volumen_pendiente_norm` > `0.2916` → IC=+0.256 (n=575)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2916 (IC base=+0.237)

- **PATRÓN** `volumen_spike_ratio` > `1.8636` → IC=+0.242 (n=2729)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8636 (IC base=+0.237)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.241 (n=4459)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.237)

### GBM_LATE_15M#BTC#15min
- **PATRÓN** `sigma_h` < `0.0038` → IC=+0.230 (n=1780)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0038 (IC base=+0.219)

- **PATRÓN** `drift_60min` |x|≤ `0.1195` → IC=+0.242 (n=1773)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1195 (IC base=+0.219)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.230 (n=4227)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.219)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.219 (n=2876)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 12.0 (IC base=+0.219)

- **PATRÓN** `ibs_20min` > `0.8834` → IC=+0.244 (n=1343)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8834 (IC base=+0.219)

- **PATRÓN** `dist_vwap_pct` > `0.7679` → IC=+0.227 (n=693)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7679 (IC base=+0.219)

- **PATRÓN** `dist_vwap_pct` < `0.3704` → IC=+0.219 (n=4076)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.3704 (IC base=+0.219)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.639` → IC=+0.263 (n=567)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 10.639 (IC base=+0.219)

- **PATRÓN** `volumen_regimen` > `0.623` → IC=+0.224 (n=4027)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.623 (IC base=+0.219)

- **PATRÓN** `volumen_pendiente_norm` > `0.2782` → IC=+0.261 (n=555)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2782 (IC base=+0.219)

- **PATRÓN** `volumen_spike_ratio` > `2.4483` → IC=+0.239 (n=1327)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.4483 (IC base=+0.219)

- **PATRÓN** `sigma_h` < `0.0072` → IC=+0.153 (n=4381)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.76€ cuando `sigma_h` < 0.0072 (IC base=+0.137)

- **PATRÓN** `drift_60min` |x|≤ `0.0856` → IC=+0.161 (n=1460)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.81€ cuando `drift_60min` |x|≤ 0.0856 (IC base=+0.137)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.153 (n=1642)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.76€ cuando `hora_utc` > 17.0 (IC base=+0.137)

- **PATRÓN** `ibs_20min` < `0.3629` → IC=+0.202 (n=2920)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3629 (IC base=+0.137)

- **PATRÓN** `dist_vwap_pct` < `0.1581` → IC=+0.152 (n=4312)

  - _Acción_: Kelly boost +0.76€ cuando `dist_vwap_pct` < 0.1581 (IC base=+0.137)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.571` → IC=+0.145 (n=683)

  - _Acción_: Kelly boost +0.73€ cuando `sigma_ewma_delta_pct` > 10.571 (IC base=+0.137)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.942` → IC=+0.141 (n=4045)

  - _Acción_: Kelly boost +0.71€ cuando `sigma_ewma_delta_pct` < 3.942 (IC base=+0.137)

- **PATRÓN** `volumen_regimen` < `0.6244` → IC=+0.161 (n=1460)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_regimen` < 0.6244 (IC base=+0.137)

- **PATRÓN** `volumen_pendiente_norm` > `0.098` → IC=+0.161 (n=1581)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_pendiente_norm` > 0.098 (IC base=+0.137)

- **PATRÓN** `volumen_spike_ratio` < `2.4576` → IC=+0.143 (n=4247)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_spike_ratio` < 2.4576 (IC base=+0.137)

- **PATRÓN** `volumen_spike_ratio` > `1.7966` → IC=+0.139 (n=2832)

  - _Acción_: Kelly boost +0.70€ cuando `volumen_spike_ratio` > 1.7966 (IC base=+0.137)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.137 (n=5672)

  - _Acción_: Kelly boost +0.68€ cuando `libro_spread` < 0.01 (IC base=+0.137)

- **PATRÓN** `ballena_activa_n` < `165.0` → IC=+0.184 (n=1411)

  - _Acción_: Kelly boost +0.92€ cuando `ballena_activa_n` < 165.0 (IC base=+0.137)

### GBM_LATE_15M#DOGE#15min
- **PATRÓN** `sigma_h` > `0.0119` → IC=+0.213 (n=2248)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0119 (IC base=+0.195)

- **PATRÓN** `drift_60min` |x|≤ `0.5875` → IC=+0.195 (n=4952)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.97€ cuando `drift_60min` |x|≤ 0.5875 (IC base=+0.195)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.203 (n=4951)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.195)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.252 (n=1922)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.195)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.873` → IC=+0.277 (n=1103)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.873 (IC base=+0.195)

- **PATRÓN** `volumen_pendiente_norm` > `0.352` → IC=+0.228 (n=644)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.352 (IC base=+0.195)

- **PATRÓN** `volumen_spike_ratio` > `2.7512` → IC=+0.210 (n=2198)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7512 (IC base=+0.195)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.198 (n=5662)

  - _Acción_: Kelly boost +0.99€ cuando `libro_spread` < 0.04 (IC base=+0.195)

- **PATRÓN** `libro_liquidez` > `1904.2584` → IC=+0.202 (n=2244)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1904.2584 (IC base=+0.195)

- **PATRÓN** `sigma_h` < `0.0083` → IC=+0.226 (n=2054)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0083 (IC base=+0.218)

- **PATRÓN** `sigma_h` > `0.0075` → IC=+0.219 (n=4658)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0075 (IC base=+0.218)

- **PATRÓN** `drift_60min` |x|≤ `0.1848` → IC=+0.231 (n=2047)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1848 (IC base=+0.218)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.238 (n=1759)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.218)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.225 (n=2107)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.218)

- **PATRÓN** `ibs_20min` < `0.0566` → IC=+0.264 (n=1551)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0566 (IC base=+0.218)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.581` → IC=+0.268 (n=494)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.581 (IC base=+0.218)

- **PATRÓN** `volumen_pendiente_norm` > `0.346` → IC=+0.247 (n=677)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.346 (IC base=+0.218)

- **PATRÓN** `volumen_spike_ratio` > `3.318` → IC=+0.238 (n=1502)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 3.318 (IC base=+0.218)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.224 (n=2045)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.218)

- **PATRÓN** `libro_liquidez` > `1993.0376` → IC=+0.219 (n=1550)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1993.0376 (IC base=+0.218)

### GBM_LATE_15M#ETH#15min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.174 (n=302)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.073 (n=5955)

- **PATRÓN** `sigma_h` < `0.0041` → IC=+0.138 (n=812)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.69€ cuando `sigma_h` < 0.0041 (IC base=+0.071)

- **PATRÓN** `ibs_20min` > `0.9373` → IC=+0.244 (n=810)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9373 (IC base=+0.071)

- **PATRÓN** `dist_vwap_pct` > `0.1646` → IC=+0.351 (n=556)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1646 (IC base=+0.071)

- **PATRÓN** `dist_vwap_pct` < `0.3818` → IC=+0.343 (n=964)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.3818 (IC base=+0.071)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.174` → IC=+0.216 (n=1788)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.174 (IC base=+0.071)

- **PATRÓN** `volumen_regimen` < `0.8639` → IC=+0.345 (n=669)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8639 (IC base=+0.071)

- **PATRÓN** `volumen_regimen` > `1.0882` → IC=+0.362 (n=455)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0882 (IC base=+0.071)

- **PATRÓN** `volumen_pendiente_norm` < `0.1682` → IC=+0.344 (n=824)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1682 (IC base=+0.071)

- **PATRÓN** `volumen_pendiente_norm` > `0.3052` → IC=+0.362 (n=273)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3052 (IC base=+0.071)

- **PATRÓN** `volumen_spike_ratio` < `1.4249` → IC=+0.360 (n=327)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4249 (IC base=+0.071)

- **PATRÓN** `volumen_spike_ratio` > `2.2976` → IC=+0.355 (n=445)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2976 (IC base=+0.071)

- **PATRÓN** `ballena_activa_n` < `144.0` → IC=+0.349 (n=995)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 144.0 (IC base=+0.071)

- **PATRÓN** `ibs_20min` < `0.0871` → IC=+0.186 (n=1565)

  - _Acción_: Kelly boost +0.93€ cuando `ibs_20min` < 0.0871 (IC base=+0.061)

- **PATRÓN** `dist_vwap_pct` > `0.3746` → IC=+0.162 (n=756)

  - _Acción_: Kelly boost +0.81€ cuando `dist_vwap_pct` > 0.3746 (IC base=+0.061)

- **PATRÓN** `dist_vwap_pct` < `0.1583` → IC=+0.158 (n=2955)

  - _Acción_: Kelly boost +0.79€ cuando `dist_vwap_pct` < 0.1583 (IC base=+0.061)

- **PATRÓN** `volumen_regimen` < `0.8211` → IC=+0.165 (n=2052)

  - _Acción_: Kelly boost +0.82€ cuando `volumen_regimen` < 0.8211 (IC base=+0.061)

- **PATRÓN** `volumen_regimen` > `0.6669` → IC=+0.156 (n=2751)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_regimen` > 0.6669 (IC base=+0.061)

- **PATRÓN** `volumen_pendiente_norm` > `0.2783` → IC=+0.200 (n=388)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2783 (IC base=+0.061)

- **PATRÓN** `volumen_spike_ratio` > `2.1466` → IC=+0.171 (n=1347)

  - _Acción_: Kelly boost +0.85€ cuando `volumen_spike_ratio` > 2.1466 (IC base=+0.061)

### GBM_LATE_15M#SOL#15min
- **FILTRO** `hora_utc` < `17.0` → IC=-0.171 (n=171)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 17.0
  - _Potencial_: sin este filtro IC_bueno=+0.059 (n=973)

- **FILTRO** `ibs_20min` > `0.1905` → IC=-0.124 (n=5849)

  - _Acción_: SKIP cuando `ibs_20min` > 0.1905
  - _Potencial_: sin este filtro IC_bueno=+0.160 (n=2898)

- **FILTRO** `sigma_ewma_delta_pct` > `8.351` → IC=-0.228 (n=949)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 8.351
  - _Potencial_: sin este filtro IC_bueno=-0.006 (n=7798)

- **PATRÓN** `ibs_20min` > `0.75` → IC=+0.179 (n=391)

  - _Acción_: Kelly boost +0.90€ cuando `ibs_20min` > 0.75 (IC base=+0.024)

- **PATRÓN** `dist_vwap_pct` > `0.9797` → IC=+0.273 (n=108)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.9797 (IC base=+0.024)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.668` → IC=+0.172 (n=178)

  - _Acción_: Kelly boost +0.86€ cuando `sigma_ewma_delta_pct` > 6.668 (IC base=+0.024)

- **PATRÓN** `volumen_regimen` > `1.0006` → IC=+0.318 (n=119)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0006 (IC base=+0.024)

- **PATRÓN** `volumen_pendiente_norm` < `0.1622` → IC=+0.272 (n=388)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1622 (IC base=+0.024)

- **PATRÓN** `volumen_spike_ratio` < `1.7895` → IC=+0.279 (n=233)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.7895 (IC base=+0.024)

- **PATRÓN** `volumen_spike_ratio` > `1.5438` → IC=+0.258 (n=312)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5438 (IC base=+0.024)

- **PATRÓN** `ibs_20min` < `0.1905` → IC=+0.160 (n=2898)

  - _Acción_: Kelly boost +0.80€ cuando `ibs_20min` < 0.1905 (IC base=-0.030)

- **PATRÓN** `dist_vwap_pct` > `0.8323` → IC=+0.301 (n=169)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.8323 (IC base=-0.030)

- **PATRÓN** `volumen_regimen` < `0.6892` → IC=+0.308 (n=588)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6892 (IC base=-0.030)

- **PATRÓN** `volumen_pendiente_norm` > `0.0793` → IC=+0.323 (n=607)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0793 (IC base=-0.030)

- **PATRÓN** `volumen_spike_ratio` < `1.8115` → IC=+0.311 (n=843)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.8115 (IC base=-0.030)

- **PATRÓN** `volumen_spike_ratio` > `1.5322` → IC=+0.302 (n=1129)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5322 (IC base=-0.030)

### GBM_LATE_15M#XRP#15min
- **FILTRO** `libro_spread` > `0.03` → IC=-0.179 (n=1519)

  - _Acción_: SKIP cuando `libro_spread` > 0.03
  - _Potencial_: sin este filtro IC_bueno=-0.024 (n=5230)

- **FILTRO** `ibs_20min` > `0.7173` → IC=-0.187 (n=2366)

  - _Acción_: SKIP cuando `ibs_20min` > 0.7173
  - _Potencial_: sin este filtro IC_bueno=+0.073 (n=7101)

- **PATRÓN** `ibs_20min` > `0.79` → IC=+0.145 (n=2297)

  - _Acción_: Kelly boost +0.73€ cuando `ibs_20min` > 0.79 (IC base=-0.059)

- **PATRÓN** `dist_vwap_pct` > `0.455` → IC=+0.332 (n=474)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.455 (IC base=-0.059)

- **PATRÓN** `volumen_regimen` > `0.7038` → IC=+0.308 (n=1225)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.7038 (IC base=-0.059)

- **PATRÓN** `volumen_pendiente_norm` > `0.3087` → IC=+0.307 (n=179)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3087 (IC base=-0.059)

- **PATRÓN** `volumen_spike_ratio` > `1.9073` → IC=+0.302 (n=896)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.9073 (IC base=-0.059)

- **PATRÓN** `dist_vwap_pct` > `1.1056` → IC=+0.290 (n=326)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.1056 (IC base=+0.008)

- **PATRÓN** `volumen_regimen` < `0.6347` → IC=+0.274 (n=943)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6347 (IC base=+0.008)

- **PATRÓN** `volumen_regimen` > `1.2102` → IC=+0.278 (n=943)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2102 (IC base=+0.008)

- **PATRÓN** `volumen_pendiente_norm` > `0.2422` → IC=+0.282 (n=516)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2422 (IC base=+0.008)

- **PATRÓN** `volumen_spike_ratio` > `1.5637` → IC=+0.263 (n=2410)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5637 (IC base=+0.008)

### GBM_LATE_15M_ESPACIO_ATR
- **PATRÓN** `sigma_h` > `0.0113` → IC=+0.186 (n=9645)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.93€ cuando `sigma_h` > 0.0113 (IC base=+0.088)

- **PATRÓN** `ibs_20min` > `0.8664` → IC=+0.284 (n=13115)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8664 (IC base=+0.088)

- **PATRÓN** `dist_vwap_pct` > `1.0063` → IC=+0.303 (n=1992)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.0063 (IC base=+0.088)

- **PATRÓN** `sigma_ewma_delta_pct` > `3.442` → IC=+0.168 (n=13059)

  - _Acción_: Kelly boost +0.84€ cuando `sigma_ewma_delta_pct` > 3.442 (IC base=+0.088)

- **PATRÓN** `volumen_regimen` > `0.6893` → IC=+0.278 (n=9734)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6893 (IC base=+0.088)

- **PATRÓN** `volumen_pendiente_norm` > `0.296` → IC=+0.298 (n=2430)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.296 (IC base=+0.088)

- **PATRÓN** `volumen_spike_ratio` > `2.6831` → IC=+0.290 (n=5632)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6831 (IC base=+0.088)

- **PATRÓN** `ballena_activa_n` < `89.0` → IC=+0.309 (n=16588)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 89.0 (IC base=+0.088)

- **PATRÓN** `sigma_h` > `0.0073` → IC=+0.135 (n=18798)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.67€ cuando `sigma_h` > 0.0073 (IC base=+0.089)

- **PATRÓN** `ibs_20min` < `0.5152` → IC=+0.174 (n=24815)

  - _Acción_: Kelly boost +0.87€ cuando `ibs_20min` < 0.5152 (IC base=+0.089)

- **PATRÓN** `dist_vwap_pct` < `0.2868` → IC=+0.281 (n=10134)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.2868 (IC base=+0.089)

- **PATRÓN** `volumen_regimen` < `0.6881` → IC=+0.280 (n=4287)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6881 (IC base=+0.089)

- **PATRÓN** `volumen_regimen` > `1.1856` → IC=+0.286 (n=3247)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.1856 (IC base=+0.089)

- **PATRÓN** `volumen_pendiente_norm` > `0.2978` → IC=+0.320 (n=2130)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2978 (IC base=+0.089)

- **PATRÓN** `volumen_spike_ratio` < `1.5854` → IC=+0.299 (n=6384)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5854 (IC base=+0.089)

- **PATRÓN** `volumen_spike_ratio` > `2.2953` → IC=+0.305 (n=6577)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2953 (IC base=+0.089)

- **PATRÓN** `ballena_activa_n` < `70.0` → IC=+0.311 (n=14528)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 70.0 (IC base=+0.089)

### GBM_LATE_15M_ESPACIO_ATR#BNB#15min
- **FILTRO** `ibs_20min` < `0.8278` → IC=-0.155 (n=5096)

  - _Acción_: SKIP cuando `ibs_20min` < 0.8278
  - _Potencial_: sin este filtro IC_bueno=+0.321 (n=2627)

- **FILTRO** `ibs_20min` > `0.6978` → IC=-0.245 (n=1772)

  - _Acción_: SKIP cuando `ibs_20min` > 0.6978
  - _Potencial_: sin este filtro IC_bueno=+0.065 (n=5319)

- **FILTRO** `sigma_ewma_delta_pct` > `4.051` → IC=-0.243 (n=1478)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 4.051
  - _Potencial_: sin este filtro IC_bueno=+0.048 (n=5613)

- **PATRÓN** `ibs_20min` > `0.8278` → IC=+0.321 (n=2627)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8278 (IC base=+0.007)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.153` → IC=+0.176 (n=2876)

  - _Acción_: Kelly boost +0.88€ cuando `sigma_ewma_delta_pct` > 2.153 (IC base=+0.007)

- **PATRÓN** `volumen_pendiente_norm` > `0.2313` → IC=+0.333 (n=495)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2313 (IC base=+0.007)

- **PATRÓN** `volumen_spike_ratio` < `1.4503` → IC=+0.296 (n=810)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4503 (IC base=+0.007)

- **PATRÓN** `volumen_spike_ratio` > `2.2425` → IC=+0.319 (n=1101)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2425 (IC base=+0.007)

- **PATRÓN** `ibs_20min` < `0.1693` → IC=+0.171 (n=1773)

  - _Acción_: Kelly boost +0.85€ cuando `ibs_20min` < 0.1693 (IC base=-0.013)

- **PATRÓN** `volumen_pendiente_norm` < `0.0763` → IC=+0.387 (n=1428)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0763 (IC base=-0.013)

- **PATRÓN** `volumen_spike_ratio` < `1.4368` → IC=+0.402 (n=528)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4368 (IC base=-0.013)

### GBM_LATE_15M_ESPACIO_ATR#BTC#15min
- **PATRÓN** `dist_vwap_pct` > `0.1869` → IC=+0.229 (n=1170)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1869 (IC base=+0.011)

- **PATRÓN** `dist_vwap_pct` < `0.5388` → IC=+0.215 (n=3143)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5388 (IC base=+0.011)

- **PATRÓN** `volumen_regimen` < `1.1937` → IC=+0.216 (n=2829)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.1937 (IC base=+0.011)

- **PATRÓN** `volumen_regimen` > `0.6921` → IC=+0.223 (n=2526)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6921 (IC base=+0.011)

- **PATRÓN** `volumen_pendiente_norm` < `0.0738` → IC=+0.216 (n=2589)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0738 (IC base=+0.011)

- **PATRÓN** `volumen_pendiente_norm` > `0.2741` → IC=+0.242 (n=378)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2741 (IC base=+0.011)

- **PATRÓN** `volumen_spike_ratio` < `1.4174` → IC=+0.235 (n=932)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4174 (IC base=+0.011)

- **PATRÓN** `volumen_spike_ratio` > `2.4674` → IC=+0.223 (n=932)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.4674 (IC base=+0.011)

- **PATRÓN** `ballena_activa_n` < `362.0` → IC=+0.232 (n=2796)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 362.0 (IC base=+0.011)

- **PATRÓN** `dist_vwap_pct` < `0.2121` → IC=+0.263 (n=2250)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.2121 (IC base=+0.004)

- **PATRÓN** `volumen_regimen` < `0.676` → IC=+0.252 (n=926)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.676 (IC base=+0.004)

- **PATRÓN** `volumen_regimen` > `1.0128` → IC=+0.266 (n=954)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0128 (IC base=+0.004)

- **PATRÓN** `volumen_pendiente_norm` > `0.2723` → IC=+0.285 (n=273)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2723 (IC base=+0.004)

- **PATRÓN** `volumen_spike_ratio` < `1.5381` → IC=+0.253 (n=902)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5381 (IC base=+0.004)

- **PATRÓN** `volumen_spike_ratio` > `2.161` → IC=+0.267 (n=929)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.161 (IC base=+0.004)

- **PATRÓN** `ballena_activa_n` < `195.0` → IC=+0.269 (n=908)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 195.0 (IC base=+0.004)

### GBM_LATE_15M_ESPACIO_ATR#DOGE#15min
- **PATRÓN** `sigma_h` > `0.0099` → IC=+0.317 (n=2621)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0099 (IC base=+0.286)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.294 (n=3953)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.286)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.287 (n=3479)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.286)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.325 (n=2141)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.286)

- **PATRÓN** `sigma_ewma_delta_pct` > `3.357` → IC=+0.308 (n=2457)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 3.357 (IC base=+0.286)

- **PATRÓN** `volumen_pendiente_norm` < `0.1314` → IC=+0.294 (n=3655)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1314 (IC base=+0.286)

- **PATRÓN** `volumen_pendiente_norm` > `0.2015` → IC=+0.288 (n=1065)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2015 (IC base=+0.286)

- **PATRÓN** `volumen_spike_ratio` > `1.6018` → IC=+0.292 (n=3834)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.6018 (IC base=+0.286)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.293 (n=4481)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.286)

- **PATRÓN** `libro_liquidez` > `1999.299` → IC=+0.302 (n=1311)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1999.299 (IC base=+0.286)

- **PATRÓN** `sigma_h` > `0.0072` → IC=+0.322 (n=3669)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0072 (IC base=+0.305)

- **PATRÓN** `drift_60min` |x|≤ `0.1895` → IC=+0.326 (n=1615)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1895 (IC base=+0.305)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.320 (n=1410)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.305)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.312 (n=1650)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.305)

- **PATRÓN** `ibs_20min` < `0.4` → IC=+0.305 (n=3669)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4 (IC base=+0.305)

- **PATRÓN** `ibs_20min` > `0.1628` → IC=+0.317 (n=2447)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.1628 (IC base=+0.305)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.94` → IC=+0.323 (n=410)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.94 (IC base=+0.305)

- **PATRÓN** `volumen_pendiente_norm` < `0.1999` → IC=+0.306 (n=3655)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1999 (IC base=+0.305)

- **PATRÓN** `volumen_pendiente_norm` > `0.3457` → IC=+0.313 (n=587)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3457 (IC base=+0.305)

- **PATRÓN** `volumen_spike_ratio` > `2.7588` → IC=+0.326 (n=1615)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7588 (IC base=+0.305)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.309 (n=1628)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.305)

- **PATRÓN** `libro_liquidez` > `1991.8648` → IC=+0.319 (n=1223)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1991.8648 (IC base=+0.305)

### GBM_LATE_15M_ESPACIO_ATR#ETH#15min
- **PATRÓN** `dist_vwap_pct` > `0.1647` → IC=+0.237 (n=1315)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1647 (IC base=+0.028)

- **PATRÓN** `dist_vwap_pct` < `0.3944` → IC=+0.231 (n=2744)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.3944 (IC base=+0.028)

- **PATRÓN** `volumen_regimen` < `1.1757` → IC=+0.232 (n=2716)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.1757 (IC base=+0.028)

- **PATRÓN** `volumen_regimen` > `0.6714` → IC=+0.232 (n=2427)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6714 (IC base=+0.028)

- **PATRÓN** `volumen_pendiente_norm` < `0.1634` → IC=+0.233 (n=2858)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1634 (IC base=+0.028)

- **PATRÓN** `volumen_pendiente_norm` > `0.2733` → IC=+0.245 (n=343)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2733 (IC base=+0.028)

- **PATRÓN** `volumen_spike_ratio` < `2.4695` → IC=+0.236 (n=2642)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.4695 (IC base=+0.028)

- **PATRÓN** `volumen_spike_ratio` > `1.5009` → IC=+0.234 (n=2360)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5009 (IC base=+0.028)

- **PATRÓN** `ballena_activa_n` < `119.0` → IC=+0.247 (n=2693)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 119.0 (IC base=+0.028)

- **PATRÓN** `ibs_20min` < `0.0904` → IC=+0.152 (n=1833)

  - _Acción_: Kelly boost +0.76€ cuando `ibs_20min` < 0.0904 (IC base=+0.016)

- **PATRÓN** `dist_vwap_pct` < `0.2428` → IC=+0.259 (n=2083)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.2428 (IC base=+0.016)

- **PATRÓN** `volumen_regimen` < `1.1728` → IC=+0.262 (n=2003)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.1728 (IC base=+0.016)

- **PATRÓN** `volumen_regimen` > `0.6047` → IC=+0.258 (n=2003)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6047 (IC base=+0.016)

- **PATRÓN** `volumen_pendiente_norm` < `0.1008` → IC=+0.264 (n=1881)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1008 (IC base=+0.016)

- **PATRÓN** `volumen_pendiente_norm` > `0.2312` → IC=+0.278 (n=354)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2312 (IC base=+0.016)

- **PATRÓN** `volumen_spike_ratio` < `1.7947` → IC=+0.282 (n=1289)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.7947 (IC base=+0.016)

- **PATRÓN** `ballena_activa_n` < `118.0` → IC=+0.280 (n=1966)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 118.0 (IC base=+0.016)

### GBM_LATE_15M_ESPACIO_ATR#SOL#15min
- **FILTRO** `ibs_20min` < `0.7568` → IC=-0.244 (n=2970)

  - _Acción_: SKIP cuando `ibs_20min` < 0.7568
  - _Potencial_: sin este filtro IC_bueno=+0.317 (n=2977)

- **FILTRO** `ibs_20min` > `0.6` → IC=-0.235 (n=1375)

  - _Acción_: SKIP cuando `ibs_20min` > 0.6
  - _Potencial_: sin este filtro IC_bueno=+0.169 (n=4232)

- **FILTRO** `sigma_ewma_delta_pct` > `8.207` → IC=-0.254 (n=641)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 8.207
  - _Potencial_: sin este filtro IC_bueno=+0.112 (n=4966)

- **PATRÓN** `ibs_20min` > `0.7568` → IC=+0.317 (n=2977)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.7568 (IC base=+0.037)

- **PATRÓN** `dist_vwap_pct` > `0.2337` → IC=+0.345 (n=1234)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2337 (IC base=+0.037)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.436` → IC=+0.162 (n=2441)

  - _Acción_: Kelly boost +0.81€ cuando `sigma_ewma_delta_pct` > 2.436 (IC base=+0.037)

- **PATRÓN** `volumen_regimen` < `0.8392` → IC=+0.349 (n=1472)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8392 (IC base=+0.037)

- **PATRÓN** `volumen_pendiente_norm` > `0.2771` → IC=+0.366 (n=318)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2771 (IC base=+0.037)

- **PATRÓN** `volumen_spike_ratio` < `1.803` → IC=+0.356 (n=1433)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.803 (IC base=+0.037)

- **PATRÓN** `ibs_20min` < `0.6` → IC=+0.169 (n=4232)

  - _Acción_: Kelly boost +0.84€ cuando `ibs_20min` < 0.6 (IC base=+0.070)

- **PATRÓN** `dist_vwap_pct` < `0.3277` → IC=+0.274 (n=2333)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.3277 (IC base=+0.070)

- **PATRÓN** `sigma_ewma_delta_pct` < `4.714` → IC=+0.137 (n=4391)

  - _Acción_: Kelly boost +0.69€ cuando `sigma_ewma_delta_pct` < 4.714 (IC base=+0.070)

- **PATRÓN** `volumen_regimen` < `0.679` → IC=+0.283 (n=990)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.679 (IC base=+0.070)

- **PATRÓN** `volumen_pendiente_norm` > `0.0732` → IC=+0.300 (n=908)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0732 (IC base=+0.070)

- **PATRÓN** `volumen_spike_ratio` < `2.4641` → IC=+0.276 (n=2188)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.4641 (IC base=+0.070)

### GBM_LATE_15M_ESPACIO_ATR#XRP#15min
- **PATRÓN** `sigma_h` > `0.0093` → IC=+0.342 (n=3146)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0093 (IC base=+0.312)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.313 (n=3174)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.312)

- **PATRÓN** `hora_utc` < `18.0` → IC=+0.314 (n=3301)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 18.0 (IC base=+0.312)

- **PATRÓN** `ibs_20min` > `0.6496` → IC=+0.333 (n=3146)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.6496 (IC base=+0.312)

- **PATRÓN** `dist_vwap_pct` > `0.2226` → IC=+0.336 (n=1654)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2226 (IC base=+0.312)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.71` → IC=+0.342 (n=1272)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.71 (IC base=+0.312)

- **PATRÓN** `volumen_regimen` > `0.7009` → IC=+0.326 (n=2810)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.7009 (IC base=+0.312)

- **PATRÓN** `volumen_pendiente_norm` > `0.2918` → IC=+0.343 (n=449)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2918 (IC base=+0.312)

- **PATRÓN** `volumen_spike_ratio` > `1.8382` → IC=+0.330 (n=2031)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8382 (IC base=+0.312)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.312 (n=3864)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.312)

- **PATRÓN** `libro_liquidez` > `3007.7146` → IC=+0.320 (n=1049)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3007.7146 (IC base=+0.312)

- **PATRÓN** `sigma_h` > `0.0132` → IC=+0.342 (n=2259)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0132 (IC base=+0.311)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.315 (n=3409)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.311)

- **PATRÓN** `ibs_20min` < `0.3922` → IC=+0.324 (n=3386)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3922 (IC base=+0.311)

- **PATRÓN** `dist_vwap_pct` > `1.2912` → IC=+0.326 (n=395)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.2912 (IC base=+0.311)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.541` → IC=+0.330 (n=451)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.541 (IC base=+0.311)

- **PATRÓN** `volumen_regimen` < `0.6323` → IC=+0.315 (n=1129)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6323 (IC base=+0.311)

- **PATRÓN** `volumen_regimen` > `1.2074` → IC=+0.343 (n=1129)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2074 (IC base=+0.311)

- **PATRÓN** `volumen_pendiente_norm` > `0.2934` → IC=+0.352 (n=470)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2934 (IC base=+0.311)

- **PATRÓN** `volumen_spike_ratio` < `1.4259` → IC=+0.324 (n=1065)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4259 (IC base=+0.311)

- **PATRÓN** `volumen_spike_ratio` > `2.1831` → IC=+0.316 (n=1448)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1831 (IC base=+0.311)

### GBM_LATE_15M_MULTIHORIZONTE
- **PATRÓN** `sigma_h` > `0.0128` → IC=+0.218 (n=7043)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0128 (IC base=+0.172)

- **PATRÓN** `drift_60min` |x|≤ `0.1291` → IC=+0.193 (n=9287)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.96€ cuando `drift_60min` |x|≤ 0.1291 (IC base=+0.172)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.182 (n=21922)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 5.0 (IC base=+0.172)

- **PATRÓN** `ibs_20min` > `0.5323` → IC=+0.228 (n=21107)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.5323 (IC base=+0.172)

- **PATRÓN** `dist_vwap_pct` > `0.1737` → IC=+0.203 (n=7872)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1737 (IC base=+0.172)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.672` → IC=+0.260 (n=4134)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.672 (IC base=+0.172)

- **PATRÓN** `volumen_regimen` < `1.1717` → IC=+0.151 (n=14079)

  - _Acción_: Kelly boost +0.76€ cuando `volumen_regimen` < 1.1717 (IC base=+0.172)

- **PATRÓN** `volumen_regimen` > `0.6169` → IC=+0.150 (n=14077)

  - _Acción_: Kelly boost +0.75€ cuando `volumen_regimen` > 0.6169 (IC base=+0.172)

- **PATRÓN** `volumen_pendiente_norm` > `0.2967` → IC=+0.211 (n=3052)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2967 (IC base=+0.172)

- **PATRÓN** `volumen_spike_ratio` > `2.6314` → IC=+0.186 (n=6861)

  - _Acción_: Kelly boost +0.93€ cuando `volumen_spike_ratio` > 2.6314 (IC base=+0.172)

- **PATRÓN** `ballena_activa_n` < `85.0` → IC=+0.191 (n=20049)

  - _Acción_: Kelly boost +0.96€ cuando `ballena_activa_n` < 85.0 (IC base=+0.172)

- **PATRÓN** `sigma_h` < `0.0063` → IC=+0.194 (n=9278)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.97€ cuando `sigma_h` < 0.0063 (IC base=+0.185)

- **PATRÓN** `drift_60min` |x|≤ `0.0868` → IC=+0.225 (n=7028)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0868 (IC base=+0.185)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.209 (n=7883)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.185)

- **PATRÓN** `ibs_20min` < `0.5294` → IC=+0.237 (n=21085)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.5294 (IC base=+0.185)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.351` → IC=+0.192 (n=3301)

  - _Acción_: Kelly boost +0.96€ cuando `sigma_ewma_delta_pct` > 9.351 (IC base=+0.185)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.483` → IC=+0.191 (n=18870)

  - _Acción_: Kelly boost +0.96€ cuando `sigma_ewma_delta_pct` < 2.483 (IC base=+0.185)

- **PATRÓN** `volumen_regimen` < `0.6969` → IC=+0.174 (n=6562)

  - _Acción_: Kelly boost +0.87€ cuando `volumen_regimen` < 0.6969 (IC base=+0.185)

- **PATRÓN** `volumen_pendiente_norm` > `0.2988` → IC=+0.217 (n=3185)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2988 (IC base=+0.185)

- **PATRÓN** `volumen_spike_ratio` > `2.6621` → IC=+0.197 (n=6735)

  - _Acción_: Kelly boost +0.98€ cuando `volumen_spike_ratio` > 2.6621 (IC base=+0.185)

- **PATRÓN** `ballena_activa_n` < `90.0` → IC=+0.199 (n=20055)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 90.0 (IC base=+0.185)

### GBM_LATE_15M_MULTIHORIZONTE#BNB#15min
- **PATRÓN** `sigma_h` > `0.0087` → IC=+0.247 (n=2313)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0087 (IC base=+0.227)

- **PATRÓN** `drift_60min` |x|≤ `0.0765` → IC=+0.263 (n=1159)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0765 (IC base=+0.227)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.233 (n=3623)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.227)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.228 (n=2343)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.227)

- **PATRÓN** `ibs_20min` > `0.9406` → IC=+0.288 (n=2313)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9406 (IC base=+0.227)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.476` → IC=+0.325 (n=1136)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 6.476 (IC base=+0.227)

- **PATRÓN** `volumen_pendiente_norm` > `0.2333` → IC=+0.280 (n=672)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2333 (IC base=+0.227)

- **PATRÓN** `volumen_spike_ratio` < `1.84` → IC=+0.224 (n=2219)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.84 (IC base=+0.227)

- **PATRÓN** `volumen_spike_ratio` > `1.4401` → IC=+0.227 (n=3328)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.4401 (IC base=+0.227)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.235 (n=3522)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.227)

- **PATRÓN** `sigma_h` < `0.0105` → IC=+0.255 (n=2947)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0105 (IC base=+0.251)

- **PATRÓN** `drift_60min` |x|≤ `0.1021` → IC=+0.308 (n=1296)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1021 (IC base=+0.251)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.255 (n=3052)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.251)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.253 (n=2691)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.251)

- **PATRÓN** `ibs_20min` < `0.0096` → IC=+0.305 (n=982)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0096 (IC base=+0.251)

- **PATRÓN** `sigma_ewma_delta_pct` < `1.952` → IC=+0.256 (n=2924)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 1.952 (IC base=+0.251)

- **PATRÓN** `volumen_pendiente_norm` < `0.1017` → IC=+0.255 (n=2611)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1017 (IC base=+0.251)

- **PATRÓN** `volumen_pendiente_norm` > `0.3028` → IC=+0.269 (n=448)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3028 (IC base=+0.251)

- **PATRÓN** `volumen_spike_ratio` < `1.555` → IC=+0.264 (n=1247)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.555 (IC base=+0.251)

- **PATRÓN** `volumen_spike_ratio` > `2.6917` → IC=+0.259 (n=945)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6917 (IC base=+0.251)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.260 (n=1896)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.03 (IC base=+0.251)

### GBM_LATE_15M_MULTIHORIZONTE#BTC#15min
- **PATRÓN** `sigma_h` < `0.0034` → IC=+0.189 (n=1084)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.94€ cuando `sigma_h` < 0.0034 (IC base=+0.125)

- **PATRÓN** `drift_60min` |x|≤ `0.0695` → IC=+0.172 (n=1083)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.86€ cuando `drift_60min` |x|≤ 0.0695 (IC base=+0.125)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.142 (n=3376)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.71€ cuando `hora_utc` > 5.0 (IC base=+0.125)

- **PATRÓN** `ibs_20min` > `0.2407` → IC=+0.199 (n=3244)

  - _Acción_: Kelly boost +0.99€ cuando `ibs_20min` > 0.2407 (IC base=+0.125)

- **PATRÓN** `dist_vwap_pct` > `0.2021` → IC=+0.205 (n=1550)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2021 (IC base=+0.125)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.483` → IC=+0.199 (n=579)

  - _Acción_: Kelly boost +0.99€ cuando `sigma_ewma_delta_pct` > 11.483 (IC base=+0.125)

- **PATRÓN** `volumen_regimen` < `0.8481` → IC=+0.134 (n=2163)

  - _Acción_: Kelly boost +0.67€ cuando `volumen_regimen` < 0.8481 (IC base=+0.125)

- **PATRÓN** `volumen_regimen` > `1.1874` → IC=+0.129 (n=1082)

  - _Acción_: Kelly boost +0.65€ cuando `volumen_regimen` > 1.1874 (IC base=+0.125)

- **PATRÓN** `volumen_pendiente_norm` > `0.2781` → IC=+0.171 (n=500)

  - _Acción_: Kelly boost +0.86€ cuando `volumen_pendiente_norm` > 0.2781 (IC base=+0.125)

- **PATRÓN** `volumen_spike_ratio` < `1.413` → IC=+0.132 (n=1067)

  - _Acción_: Kelly boost +0.66€ cuando `volumen_spike_ratio` < 1.413 (IC base=+0.125)

- **PATRÓN** `volumen_spike_ratio` > `2.4689` → IC=+0.139 (n=1066)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_spike_ratio` > 2.4689 (IC base=+0.125)

- **PATRÓN** `ballena_activa_n` < `377.0` → IC=+0.128 (n=3167)

  - _Acción_: Kelly boost +0.64€ cuando `ballena_activa_n` < 377.0 (IC base=+0.125)

- **PATRÓN** `sigma_h` < `0.0062` → IC=+0.181 (n=3086)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.91€ cuando `sigma_h` < 0.0062 (IC base=+0.155)

- **PATRÓN** `drift_60min` |x|≤ `0.2648` → IC=+0.177 (n=3086)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.89€ cuando `drift_60min` |x|≤ 0.2648 (IC base=+0.155)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.181 (n=1316)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 17.0 (IC base=+0.155)

- **PATRÓN** `ibs_20min` < `0.6162` → IC=+0.212 (n=3507)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6162 (IC base=+0.155)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.817` → IC=+0.181 (n=648)

  - _Acción_: Kelly boost +0.91€ cuando `sigma_ewma_delta_pct` > 10.817 (IC base=+0.155)

- **PATRÓN** `sigma_ewma_delta_pct` < `4.009` → IC=+0.157 (n=3087)

  - _Acción_: Kelly boost +0.79€ cuando `sigma_ewma_delta_pct` < 4.009 (IC base=+0.155)

- **PATRÓN** `volumen_regimen` < `1.2077` → IC=+0.165 (n=3507)

  - _Acción_: Kelly boost +0.82€ cuando `volumen_regimen` < 1.2077 (IC base=+0.155)

- **PATRÓN** `volumen_pendiente_norm` < `0.0976` → IC=+0.156 (n=3096)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_pendiente_norm` < 0.0976 (IC base=+0.155)

- **PATRÓN** `volumen_spike_ratio` < `2.5035` → IC=+0.158 (n=3379)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_spike_ratio` < 2.5035 (IC base=+0.155)

- **PATRÓN** `ballena_activa_n` < `200.0` → IC=+0.195 (n=1461)

  - _Acción_: Kelly boost +0.98€ cuando `ballena_activa_n` < 200.0 (IC base=+0.155)

### GBM_LATE_15M_MULTIHORIZONTE#DOGE#15min
- **PATRÓN** `sigma_h` > `0.012` → IC=+0.231 (n=1614)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.012 (IC base=+0.211)

- **PATRÓN** `drift_60min` |x|≤ `0.2624` → IC=+0.235 (n=2374)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.2624 (IC base=+0.211)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.219 (n=3727)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.211)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.286 (n=1893)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.211)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.97` → IC=+0.304 (n=846)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.97 (IC base=+0.211)

- **PATRÓN** `volumen_pendiente_norm` > `0.3518` → IC=+0.239 (n=507)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3518 (IC base=+0.211)

- **PATRÓN** `volumen_spike_ratio` > `2.1845` → IC=+0.220 (n=2324)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1845 (IC base=+0.211)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.213 (n=4075)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.211)

- **PATRÓN** `libro_liquidez` > `1998.7622` → IC=+0.226 (n=1188)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1998.7622 (IC base=+0.211)

- **PATRÓN** `sigma_h` < `0.0123` → IC=+0.241 (n=3220)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0123 (IC base=+0.236)

- **PATRÓN** `sigma_h` > `0.0073` → IC=+0.236 (n=3224)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0073 (IC base=+0.236)

- **PATRÓN** `drift_60min` |x|≤ `0.1418` → IC=+0.275 (n=1418)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1418 (IC base=+0.236)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.269 (n=1217)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.236)

- **PATRÓN** `ibs_20min` < `0.0493` → IC=+0.290 (n=1417)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0493 (IC base=+0.236)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.636` → IC=+0.280 (n=421)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.636 (IC base=+0.236)

- **PATRÓN** `volumen_pendiente_norm` > `0.3536` → IC=+0.274 (n=538)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3536 (IC base=+0.236)

- **PATRÓN** `volumen_spike_ratio` < `1.7741` → IC=+0.235 (n=1376)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.7741 (IC base=+0.236)

- **PATRÓN** `volumen_spike_ratio` > `2.1953` → IC=+0.250 (n=2085)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1953 (IC base=+0.236)

- **PATRÓN** `libro_liquidez` > `1881.0154` → IC=+0.243 (n=1460)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1881.0154 (IC base=+0.236)

### GBM_LATE_15M_MULTIHORIZONTE#ETH#15min
- **PATRÓN** `sigma_h` < `0.004` → IC=+0.191 (n=1165)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.95€ cuando `sigma_h` < 0.004 (IC base=+0.127)

- **PATRÓN** `drift_60min` |x|≤ `0.083` → IC=+0.169 (n=1163)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.84€ cuando `drift_60min` |x|≤ 0.083 (IC base=+0.127)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.136 (n=3603)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.68€ cuando `hora_utc` > 5.0 (IC base=+0.127)

- **PATRÓN** `ibs_20min` > `0.2356` → IC=+0.187 (n=3486)

  - _Acción_: Kelly boost +0.94€ cuando `ibs_20min` > 0.2356 (IC base=+0.127)

- **PATRÓN** `dist_vwap_pct` > `0.1543` → IC=+0.187 (n=1942)

  - _Acción_: Kelly boost +0.94€ cuando `dist_vwap_pct` > 0.1543 (IC base=+0.127)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.201` → IC=+0.203 (n=591)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 11.201 (IC base=+0.127)

- **PATRÓN** `volumen_regimen` < `0.8324` → IC=+0.138 (n=2324)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_regimen` < 0.8324 (IC base=+0.127)

- **PATRÓN** `volumen_pendiente_norm` > `0.2887` → IC=+0.184 (n=527)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_pendiente_norm` > 0.2887 (IC base=+0.127)

- **PATRÓN** `volumen_spike_ratio` < `1.52` → IC=+0.124 (n=1502)

  - _Acción_: Kelly boost +0.62€ cuando `volumen_spike_ratio` < 1.52 (IC base=+0.127)

- **PATRÓN** `volumen_spike_ratio` > `2.5163` → IC=+0.140 (n=1138)

  - _Acción_: Kelly boost +0.70€ cuando `volumen_spike_ratio` > 2.5163 (IC base=+0.127)

- **PATRÓN** `libro_liquidez` > `6908.9474` → IC=+0.197 (n=1580)

  - _Acción_: Kelly boost +0.99€ cuando `libro_liquidez` > 6908.9474 (IC base=+0.127)

- **PATRÓN** `ballena_activa_n` < `125.0` → IC=+0.127 (n=3425)

  - _Acción_: Kelly boost +0.63€ cuando `ballena_activa_n` < 125.0 (IC base=+0.127)

- **PATRÓN** `sigma_h` < `0.0058` → IC=+0.174 (n=2488)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.87€ cuando `sigma_h` < 0.0058 (IC base=+0.135)

- **PATRÓN** `drift_60min` |x|≤ `0.4382` → IC=+0.154 (n=3728)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.77€ cuando `drift_60min` |x|≤ 0.4382 (IC base=+0.135)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.167 (n=1794)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.83€ cuando `hora_utc` > 15.0 (IC base=+0.135)

- **PATRÓN** `ibs_20min` < `0.6687` → IC=+0.191 (n=3728)

  - _Acción_: Kelly boost +0.95€ cuando `ibs_20min` < 0.6687 (IC base=+0.135)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.483` → IC=+0.148 (n=1272)

  - _Acción_: Kelly boost +0.74€ cuando `sigma_ewma_delta_pct` > 6.483 (IC base=+0.135)

- **PATRÓN** `volumen_regimen` < `0.6851` → IC=+0.159 (n=1641)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_regimen` < 0.6851 (IC base=+0.135)

- **PATRÓN** `volumen_pendiente_norm` > `0.2958` → IC=+0.168 (n=561)

  - _Acción_: Kelly boost +0.84€ cuando `volumen_pendiente_norm` > 0.2958 (IC base=+0.135)

- **PATRÓN** `volumen_spike_ratio` < `2.2056` → IC=+0.136 (n=3130)

  - _Acción_: Kelly boost +0.68€ cuando `volumen_spike_ratio` < 2.2056 (IC base=+0.135)

- **PATRÓN** `volumen_spike_ratio` > `1.523` → IC=+0.137 (n=3178)

  - _Acción_: Kelly boost +0.68€ cuando `volumen_spike_ratio` > 1.523 (IC base=+0.135)

- **PATRÓN** `libro_liquidez` > `6657.7276` → IC=+0.190 (n=1690)

  - _Acción_: Kelly boost +0.95€ cuando `libro_liquidez` > 6657.7276 (IC base=+0.135)

- **PATRÓN** `ballena_activa_n` < `79.0` → IC=+0.149 (n=2367)

  - _Acción_: Kelly boost +0.75€ cuando `ballena_activa_n` < 79.0 (IC base=+0.135)

### GBM_LATE_15M_MULTIHORIZONTE#SOL#15min
- **PATRÓN** `sigma_h` > `0.01` → IC=+0.157 (n=2587)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.78€ cuando `sigma_h` > 0.01 (IC base=+0.123)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.136 (n=3982)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.68€ cuando `hora_utc` > 5.0 (IC base=+0.123)

- **PATRÓN** `ibs_20min` > `0.5926` → IC=+0.225 (n=3467)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.5926 (IC base=+0.123)

- **PATRÓN** `dist_vwap_pct` > `0.7979` → IC=+0.211 (n=975)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7979 (IC base=+0.123)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.849` → IC=+0.280 (n=810)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.849 (IC base=+0.123)

- **PATRÓN** `volumen_regimen` < `1.1669` → IC=+0.132 (n=3877)

  - _Acción_: Kelly boost +0.66€ cuando `volumen_regimen` < 1.1669 (IC base=+0.123)

- **PATRÓN** `volumen_regimen` > `0.6208` → IC=+0.125 (n=3878)

  - _Acción_: Kelly boost +0.63€ cuando `volumen_regimen` > 0.6208 (IC base=+0.123)

- **PATRÓN** `volumen_pendiente_norm` < `0.1643` → IC=+0.124 (n=3957)

  - _Acción_: Kelly boost +0.62€ cuando `volumen_pendiente_norm` < 0.1643 (IC base=+0.123)

- **PATRÓN** `volumen_pendiente_norm` > `0.286` → IC=+0.138 (n=540)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_pendiente_norm` > 0.286 (IC base=+0.123)

- **PATRÓN** `volumen_spike_ratio` < `1.8125` → IC=+0.127 (n=2512)

  - _Acción_: Kelly boost +0.64€ cuando `volumen_spike_ratio` < 1.8125 (IC base=+0.123)

- **PATRÓN** `libro_liquidez` > `2698.4352` → IC=+0.198 (n=1758)

  - _Acción_: Kelly boost +0.99€ cuando `libro_liquidez` > 2698.4352 (IC base=+0.123)

- **PATRÓN** `sigma_h` < `0.0112` → IC=+0.153 (n=3582)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.77€ cuando `sigma_h` < 0.0112 (IC base=+0.125)

- **PATRÓN** `drift_60min` |x|≤ `0.1196` → IC=+0.173 (n=1357)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.86€ cuando `drift_60min` |x|≤ 0.1196 (IC base=+0.125)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.140 (n=4161)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.70€ cuando `hora_utc` > 5.0 (IC base=+0.125)

- **PATRÓN** `ibs_20min` < `0.6471` → IC=+0.220 (n=4074)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6471 (IC base=+0.125)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.213` → IC=+0.147 (n=3599)

  - _Acción_: Kelly boost +0.74€ cuando `sigma_ewma_delta_pct` < 2.213 (IC base=+0.125)

- **PATRÓN** `volumen_regimen` < `1.1834` → IC=+0.130 (n=4069)

  - _Acción_: Kelly boost +0.65€ cuando `volumen_regimen` < 1.1834 (IC base=+0.125)

- **PATRÓN** `volumen_pendiente_norm` > `0.282` → IC=+0.157 (n=584)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_pendiente_norm` > 0.282 (IC base=+0.125)

- **PATRÓN** `volumen_spike_ratio` < `1.4467` → IC=+0.142 (n=1293)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_spike_ratio` < 1.4467 (IC base=+0.125)

- **PATRÓN** `volumen_spike_ratio` > `2.5078` → IC=+0.136 (n=1293)

  - _Acción_: Kelly boost +0.68€ cuando `volumen_spike_ratio` > 2.5078 (IC base=+0.125)

- **PATRÓN** `libro_liquidez` > `2591.4738` → IC=+0.195 (n=1845)

  - _Acción_: Kelly boost +0.97€ cuando `libro_liquidez` > 2591.4738 (IC base=+0.125)

### GBM_LATE_15M_MULTIHORIZONTE#XRP#15min
- **PATRÓN** `sigma_h` > `0.0119` → IC=+0.249 (n=3102)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0119 (IC base=+0.223)

- **PATRÓN** `drift_60min` |x|≤ `0.1696` → IC=+0.234 (n=1528)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1696 (IC base=+0.223)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.227 (n=3611)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.223)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.225 (n=3125)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.223)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.294 (n=1622)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.223)

- **PATRÓN** `dist_vwap_pct` > `0.1881` → IC=+0.231 (n=2121)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1881 (IC base=+0.223)

- **PATRÓN** `dist_vwap_pct` < `0.8421` → IC=+0.225 (n=3599)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.8421 (IC base=+0.223)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.337` → IC=+0.274 (n=865)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.337 (IC base=+0.223)

- **PATRÓN** `volumen_regimen` > `0.6153` → IC=+0.231 (n=3472)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6153 (IC base=+0.223)

- **PATRÓN** `volumen_pendiente_norm` > `0.2393` → IC=+0.262 (n=650)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2393 (IC base=+0.223)

- **PATRÓN** `volumen_spike_ratio` > `2.5348` → IC=+0.238 (n=1131)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.5348 (IC base=+0.223)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.224 (n=4325)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.223)

- **PATRÓN** `libro_liquidez` > `2637.2449` → IC=+0.226 (n=2314)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2637.2449 (IC base=+0.223)

- **PATRÓN** `sigma_h` > `0.0238` → IC=+0.254 (n=1204)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0238 (IC base=+0.236)

- **PATRÓN** `drift_60min` |x|≤ `0.6125` → IC=+0.246 (n=3607)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.6125 (IC base=+0.236)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.249 (n=1772)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.236)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.238 (n=1608)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.236)

- **PATRÓN** `ibs_20min` < `0.0412` → IC=+0.296 (n=1587)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0412 (IC base=+0.236)

- **PATRÓN** `dist_vwap_pct` > `1.1899` → IC=+0.254 (n=311)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.1899 (IC base=+0.236)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.926` → IC=+0.271 (n=678)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.926 (IC base=+0.236)

- **PATRÓN** `volumen_regimen` < `0.7022` → IC=+0.243 (n=1587)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.7022 (IC base=+0.236)

- **PATRÓN** `volumen_regimen` > `1.0472` → IC=+0.239 (n=1636)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0472 (IC base=+0.236)

- **PATRÓN** `volumen_pendiente_norm` > `0.2921` → IC=+0.291 (n=515)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2921 (IC base=+0.236)

- **PATRÓN** `volumen_spike_ratio` < `2.5858` → IC=+0.234 (n=3430)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.5858 (IC base=+0.236)

- **PATRÓN** `volumen_spike_ratio` > `1.5702` → IC=+0.236 (n=3064)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5702 (IC base=+0.236)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.237 (n=4447)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.236)

### GBM_LATE_15M_PYCONFIRMADO
- **PATRÓN** `sigma_h` < `0.0044` → IC=+0.199 (n=1840)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.99€ cuando `sigma_h` < 0.0044 (IC base=+0.154)

- **PATRÓN** `drift_60min` |x|≤ `0.1466` → IC=+0.170 (n=2423)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.85€ cuando `drift_60min` |x|≤ 0.1466 (IC base=+0.154)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.187 (n=2684)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.94€ cuando `hora_utc` > 15.0 (IC base=+0.154)

- **PATRÓN** `ibs_20min` > `0.2967` → IC=+0.190 (n=5503)

  - _Acción_: Kelly boost +0.95€ cuando `ibs_20min` > 0.2967 (IC base=+0.154)

- **PATRÓN** `dist_vwap_pct` > `0.9192` → IC=+0.178 (n=841)

  - _Acción_: Kelly boost +0.89€ cuando `dist_vwap_pct` > 0.9192 (IC base=+0.154)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.473` → IC=+0.214 (n=880)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.473 (IC base=+0.154)

- **PATRÓN** `volumen_regimen` < `0.8504` → IC=+0.165 (n=3357)

  - _Acción_: Kelly boost +0.83€ cuando `volumen_regimen` < 0.8504 (IC base=+0.154)

- **PATRÓN** `volumen_regimen` > `1.1876` → IC=+0.159 (n=1679)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_regimen` > 1.1876 (IC base=+0.154)

- **PATRÓN** `volumen_pendiente_norm` > `0.1561` → IC=+0.169 (n=1419)

  - _Acción_: Kelly boost +0.84€ cuando `volumen_pendiente_norm` > 0.1561 (IC base=+0.154)

- **PATRÓN** `volumen_spike_ratio` < `2.4965` → IC=+0.156 (n=5378)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_spike_ratio` < 2.4965 (IC base=+0.154)

- **PATRÓN** `volumen_spike_ratio` > `1.4221` → IC=+0.155 (n=5378)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_spike_ratio` > 1.4221 (IC base=+0.154)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.155 (n=6028)

  - _Acción_: Kelly boost +0.78€ cuando `libro_spread` < 0.02 (IC base=+0.154)

- **PATRÓN** `libro_liquidez` > `7366.5495` → IC=+0.183 (n=2495)

  - _Acción_: Kelly boost +0.92€ cuando `libro_liquidez` > 7366.5495 (IC base=+0.154)

- **PATRÓN** `ibs_20min` < `0.393` → IC=+0.177 (n=4025)

  - _Acción_: Kelly boost +0.88€ cuando `ibs_20min` < 0.393 (IC base=+0.098)

- **PATRÓN** `ballena_activa_n` < `46.0` → IC=+0.124 (n=3942)

  - _Acción_: Kelly boost +0.62€ cuando `ballena_activa_n` < 46.0 (IC base=+0.098)

### GBM_LATE_15M_PYCONFIRMADO#BTC#15min
- **PATRÓN** `sigma_h` < `0.003` → IC=+0.214 (n=466)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.003 (IC base=+0.183)

- **PATRÓN** `drift_60min` |x|≤ `0.084` → IC=+0.224 (n=466)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.084 (IC base=+0.183)

- **PATRÓN** `hora_utc` > `8.0` → IC=+0.212 (n=1268)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 8.0 (IC base=+0.183)

- **PATRÓN** `ibs_20min` > `0.2079` → IC=+0.216 (n=1397)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.2079 (IC base=+0.183)

- **PATRÓN** `dist_vwap_pct` > `0.1933` → IC=+0.211 (n=544)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1933 (IC base=+0.183)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.735` → IC=+0.218 (n=264)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.735 (IC base=+0.183)

- **PATRÓN** `volumen_regimen` < `0.8568` → IC=+0.201 (n=932)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8568 (IC base=+0.183)

- **PATRÓN** `volumen_pendiente_norm` > `0.09` → IC=+0.197 (n=483)

  - _Acción_: Kelly boost +0.98€ cuando `volumen_pendiente_norm` > 0.09 (IC base=+0.183)

- **PATRÓN** `volumen_spike_ratio` < `2.1596` → IC=+0.198 (n=1209)

  - _Acción_: Kelly boost +0.99€ cuando `volumen_spike_ratio` < 2.1596 (IC base=+0.183)

- **PATRÓN** `volumen_spike_ratio` > `1.4026` → IC=+0.185 (n=1374)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_spike_ratio` > 1.4026 (IC base=+0.183)

- **PATRÓN** `libro_liquidez` > `15355.0509` → IC=+0.207 (n=634)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 15355.0509 (IC base=+0.183)

- **PATRÓN** `sigma_h` < `0.0033` → IC=+0.160 (n=577)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.80€ cuando `sigma_h` < 0.0033 (IC base=+0.081)

- **PATRÓN** `ibs_20min` < `0.2092` → IC=+0.194 (n=757)

  - _Acción_: Kelly boost +0.97€ cuando `ibs_20min` < 0.2092 (IC base=+0.081)

- **PATRÓN** `ballena_activa_n` < `162.0` → IC=+0.167 (n=745)

  - _Acción_: Kelly boost +0.83€ cuando `ballena_activa_n` < 162.0 (IC base=+0.081)

### GBM_LATE_15M_PYCONFIRMADO#ETH#15min
- **PATRÓN** `sigma_h` < `0.0038` → IC=+0.237 (n=557)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0038 (IC base=+0.147)

- **PATRÓN** `drift_60min` |x|≤ `0.1349` → IC=+0.163 (n=734)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.82€ cuando `drift_60min` |x|≤ 0.1349 (IC base=+0.147)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.164 (n=1732)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.82€ cuando `hora_utc` > 5.0 (IC base=+0.147)

- **PATRÓN** `ibs_20min` > `0.7657` → IC=+0.264 (n=755)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.7657 (IC base=+0.147)

- **PATRÓN** `dist_vwap_pct` > `0.9136` → IC=+0.177 (n=261)

  - _Acción_: Kelly boost +0.88€ cuando `dist_vwap_pct` > 0.9136 (IC base=+0.147)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.089` → IC=+0.192 (n=238)

  - _Acción_: Kelly boost +0.96€ cuando `sigma_ewma_delta_pct` > 10.089 (IC base=+0.147)

- **PATRÓN** `volumen_regimen` < `0.6756` → IC=+0.163 (n=733)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_regimen` < 0.6756 (IC base=+0.147)

- **PATRÓN** `volumen_pendiente_norm` > `0.269` → IC=+0.192 (n=225)

  - _Acción_: Kelly boost +0.96€ cuando `volumen_pendiente_norm` > 0.269 (IC base=+0.147)

- **PATRÓN** `volumen_spike_ratio` > `1.7739` → IC=+0.161 (n=1095)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_spike_ratio` > 1.7739 (IC base=+0.147)

- **PATRÓN** `libro_liquidez` > `7649.0435` → IC=+0.174 (n=755)

  - _Acción_: Kelly boost +0.87€ cuando `libro_liquidez` > 7649.0435 (IC base=+0.147)

- **PATRÓN** `ballena_activa_n` < `31.0` → IC=+0.148 (n=560)

  - _Acción_: Kelly boost +0.74€ cuando `ballena_activa_n` < 31.0 (IC base=+0.147)

- **PATRÓN** `sigma_h` < `0.0045` → IC=+0.139 (n=737)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.69€ cuando `sigma_h` < 0.0045 (IC base=+0.102)

- **PATRÓN** `ibs_20min` < `0.1913` → IC=+0.206 (n=736)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.1913 (IC base=+0.102)

- **PATRÓN** `volumen_regimen` < `0.6736` → IC=+0.130 (n=736)

  - _Acción_: Kelly boost +0.65€ cuando `volumen_regimen` < 0.6736 (IC base=+0.102)

- **PATRÓN** `libro_liquidez` > `7599.267` → IC=+0.157 (n=758)

  - _Acción_: Kelly boost +0.78€ cuando `libro_liquidez` > 7599.267 (IC base=+0.102)

- **PATRÓN** `ballena_activa_n` < `41.0` → IC=+0.144 (n=717)

  - _Acción_: Kelly boost +0.72€ cuando `ballena_activa_n` < 41.0 (IC base=+0.102)

### GBM_LATE_15M_PYCONFIRMADO#SOL#15min
- **PATRÓN** `sigma_h` < `0.0073` → IC=+0.159 (n=493)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.79€ cuando `sigma_h` < 0.0073 (IC base=+0.128)

- **PATRÓN** `sigma_h` > `0.0129` → IC=+0.134 (n=493)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.67€ cuando `sigma_h` > 0.0129 (IC base=+0.128)

- **PATRÓN** `drift_60min` |x|≤ `0.1345` → IC=+0.130 (n=492)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.65€ cuando `drift_60min` |x|≤ 0.1345 (IC base=+0.128)

- **PATRÓN** `hora_utc` > `11.0` → IC=+0.162 (n=1046)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.81€ cuando `hora_utc` > 11.0 (IC base=+0.128)

- **PATRÓN** `ibs_20min` > `0.7292` → IC=+0.226 (n=984)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.7292 (IC base=+0.128)

- **PATRÓN** `dist_vwap_pct` > `1.0405` → IC=+0.157 (n=263)

  - _Acción_: Kelly boost +0.78€ cuando `dist_vwap_pct` > 1.0405 (IC base=+0.128)

- **PATRÓN** `sigma_ewma_delta_pct` > `4.88` → IC=+0.226 (n=556)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 4.88 (IC base=+0.128)

- **PATRÓN** `volumen_regimen` < `1.0445` → IC=+0.139 (n=1299)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_regimen` < 1.0445 (IC base=+0.128)

- **PATRÓN** `volumen_regimen` > `0.6978` → IC=+0.131 (n=1318)

  - _Acción_: Kelly boost +0.66€ cuando `volumen_regimen` > 0.6978 (IC base=+0.128)

- **PATRÓN** `volumen_pendiente_norm` > `0.2252` → IC=+0.154 (n=258)

  - _Acción_: Kelly boost +0.77€ cuando `volumen_pendiente_norm` > 0.2252 (IC base=+0.128)

- **PATRÓN** `volumen_spike_ratio` < `1.4296` → IC=+0.155 (n=479)

  - _Acción_: Kelly boost +0.77€ cuando `volumen_spike_ratio` < 1.4296 (IC base=+0.128)

- **PATRÓN** `volumen_spike_ratio` > `2.1586` → IC=+0.129 (n=651)

  - _Acción_: Kelly boost +0.65€ cuando `volumen_spike_ratio` > 2.1586 (IC base=+0.128)

- **PATRÓN** `libro_liquidez` > `3047.4604` → IC=+0.152 (n=492)

  - _Acción_: Kelly boost +0.76€ cuando `libro_liquidez` > 3047.4604 (IC base=+0.128)

- **PATRÓN** `ibs_20min` < `0.6983` → IC=+0.140 (n=1647)

  - _Acción_: Kelly boost +0.70€ cuando `ibs_20min` < 0.6983 (IC base=+0.076)

- **PATRÓN** `libro_liquidez` > `2733.0184` → IC=+0.164 (n=747)

  - _Acción_: Kelly boost +0.82€ cuando `libro_liquidez` > 2733.0184 (IC base=+0.076)

### GBM_LATE_15M_PYCONFIRMADO#XRP#15min
- **PATRÓN** `sigma_h` > `0.0142` → IC=+0.237 (n=333)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0142 (IC base=+0.169)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.220 (n=230)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.169)

- **PATRÓN** `ibs_20min` < `0.8554` → IC=+0.176 (n=439)

  - _Acción_: Kelly boost +0.88€ cuando `ibs_20min` < 0.8554 (IC base=+0.169)

- **PATRÓN** `ibs_20min` > `0.9523` → IC=+0.192 (n=167)

  - _Acción_: Kelly boost +0.96€ cuando `ibs_20min` > 0.9523 (IC base=+0.169)

- **PATRÓN** `dist_vwap_pct` > `0.578` → IC=+0.172 (n=169)

  - _Acción_: Kelly boost +0.86€ cuando `dist_vwap_pct` > 0.578 (IC base=+0.169)

- **PATRÓN** `dist_vwap_pct` < `0.3345` → IC=+0.168 (n=441)

  - _Acción_: Kelly boost +0.84€ cuando `dist_vwap_pct` < 0.3345 (IC base=+0.169)

- **PATRÓN** `sigma_ewma_delta_pct` < `5.507` → IC=+0.182 (n=501)

  - _Acción_: Kelly boost +0.91€ cuando `sigma_ewma_delta_pct` < 5.507 (IC base=+0.169)

- **PATRÓN** `volumen_regimen` > `1.2017` → IC=+0.252 (n=167)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2017 (IC base=+0.169)

- **PATRÓN** `volumen_pendiente_norm` < `0.3009` → IC=+0.185 (n=554)

  - _Acción_: Kelly boost +0.93€ cuando `volumen_pendiente_norm` < 0.3009 (IC base=+0.169)

- **PATRÓN** `volumen_pendiente_norm` > `0.0812` → IC=+0.181 (n=183)

  - _Acción_: Kelly boost +0.91€ cuando `volumen_pendiente_norm` > 0.0812 (IC base=+0.169)

- **PATRÓN** `volumen_spike_ratio` < `2.5376` → IC=+0.188 (n=469)

  - _Acción_: Kelly boost +0.94€ cuando `volumen_spike_ratio` < 2.5376 (IC base=+0.169)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.183 (n=499)

  - _Acción_: Kelly boost +0.91€ cuando `libro_spread` < 0.03 (IC base=+0.169)

- **PATRÓN** `sigma_h` > `0.0103` → IC=+0.183 (n=554)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.92€ cuando `sigma_h` > 0.0103 (IC base=+0.165)

- **PATRÓN** `drift_60min` |x|≤ `0.3554` → IC=+0.172 (n=370)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.86€ cuando `drift_60min` |x|≤ 0.3554 (IC base=+0.165)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.208 (n=282)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.165)

- **PATRÓN** `ibs_20min` < `0.3471` → IC=+0.167 (n=370)

  - _Acción_: Kelly boost +0.83€ cuando `ibs_20min` < 0.3471 (IC base=+0.165)

- **PATRÓN** `ibs_20min` > `0.0909` → IC=+0.168 (n=555)

  - _Acción_: Kelly boost +0.84€ cuando `ibs_20min` > 0.0909 (IC base=+0.165)

- **PATRÓN** `dist_vwap_pct` > `1.209` → IC=+0.273 (n=73)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.209 (IC base=+0.165)

- **PATRÓN** `volumen_regimen` < `0.8755` → IC=+0.202 (n=370)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8755 (IC base=+0.165)

- **PATRÓN** `volumen_pendiente_norm` < `0.1143` → IC=+0.181 (n=519)

  - _Acción_: Kelly boost +0.91€ cuando `volumen_pendiente_norm` < 0.1143 (IC base=+0.165)

- **PATRÓN** `volumen_pendiente_norm` > `0.2399` → IC=+0.194 (n=96)

  - _Acción_: Kelly boost +0.97€ cuando `volumen_pendiente_norm` > 0.2399 (IC base=+0.165)

- **PATRÓN** `volumen_spike_ratio` < `1.4819` → IC=+0.217 (n=178)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4819 (IC base=+0.165)

- **PATRÓN** `volumen_spike_ratio` > `2.6637` → IC=+0.178 (n=178)

  - _Acción_: Kelly boost +0.89€ cuando `volumen_spike_ratio` > 2.6637 (IC base=+0.165)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.165 (n=690)

  - _Acción_: Kelly boost +0.82€ cuando `libro_spread` < 0.04 (IC base=+0.165)

### GBM_LATE_15M_TARDIO
- **PATRÓN** `sigma_h` > `0.0128` → IC=+0.226 (n=9331)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0128 (IC base=+0.181)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.190 (n=29225)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.95€ cuando `hora_utc` > 5.0 (IC base=+0.181)

- **PATRÓN** `ibs_20min` > `0.9649` → IC=+0.298 (n=9319)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9649 (IC base=+0.181)

- **PATRÓN** `dist_vwap_pct` > `0.9593` → IC=+0.214 (n=3189)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.9593 (IC base=+0.181)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.851` → IC=+0.260 (n=6862)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.851 (IC base=+0.181)

- **PATRÓN** `volumen_regimen` < `0.8619` → IC=+0.163 (n=12570)

  - _Acción_: Kelly boost +0.82€ cuando `volumen_regimen` < 0.8619 (IC base=+0.181)

- **PATRÓN** `volumen_pendiente_norm` > `0.2959` → IC=+0.222 (n=3670)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2959 (IC base=+0.181)

- **PATRÓN** `volumen_spike_ratio` > `2.6659` → IC=+0.194 (n=9124)

  - _Acción_: Kelly boost +0.97€ cuando `volumen_spike_ratio` > 2.6659 (IC base=+0.181)

- **PATRÓN** `libro_liquidez` > `1776.6384` → IC=+0.181 (n=27957)

  - _Acción_: Kelly boost +0.91€ cuando `libro_liquidez` > 1776.6384 (IC base=+0.181)

- **PATRÓN** `ballena_activa_n` < `100.0` → IC=+0.200 (n=26597)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 100.0 (IC base=+0.181)

- **PATRÓN** `sigma_h` < `0.0056` → IC=+0.200 (n=8690)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0056 (IC base=+0.199)

- **PATRÓN** `sigma_h` > `0.0124` → IC=+0.205 (n=8686)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0124 (IC base=+0.199)

- **PATRÓN** `drift_60min` |x|≤ `0.115` → IC=+0.204 (n=8676)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.115 (IC base=+0.199)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.219 (n=9723)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.199)

- **PATRÓN** `ibs_20min` < `0.4904` → IC=+0.251 (n=22892)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4904 (IC base=+0.199)

- **PATRÓN** `dist_vwap_pct` < `0.1975` → IC=+0.182 (n=16712)

  - _Acción_: Kelly boost +0.91€ cuando `dist_vwap_pct` < 0.1975 (IC base=+0.199)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.325` → IC=+0.204 (n=25537)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 3.325 (IC base=+0.199)

- **PATRÓN** `volumen_regimen` < `0.624` → IC=+0.184 (n=5814)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_regimen` < 0.624 (IC base=+0.199)

- **PATRÓN** `volumen_pendiente_norm` > `0.2964` → IC=+0.253 (n=3583)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2964 (IC base=+0.199)

- **PATRÓN** `volumen_spike_ratio` > `2.6529` → IC=+0.212 (n=8363)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6529 (IC base=+0.199)

- **PATRÓN** `ballena_activa_n` < `57.0` → IC=+0.220 (n=21921)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 57.0 (IC base=+0.199)

### GBM_LATE_15M_TARDIO#BNB#15min
- **PATRÓN** `sigma_h` > `0.0103` → IC=+0.263 (n=2021)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0103 (IC base=+0.233)

- **PATRÓN** `drift_60min` |x|≤ `0.3111` → IC=+0.233 (n=3919)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.3111 (IC base=+0.233)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.237 (n=4682)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.233)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.235 (n=2984)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.233)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.312 (n=1771)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.233)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.035` → IC=+0.298 (n=2926)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 2.035 (IC base=+0.233)

- **PATRÓN** `volumen_pendiente_norm` > `0.2331` → IC=+0.287 (n=786)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2331 (IC base=+0.233)

- **PATRÓN** `volumen_spike_ratio` > `2.2994` → IC=+0.243 (n=1959)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2994 (IC base=+0.233)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.245 (n=4488)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.233)

- **PATRÓN** `libro_liquidez` > `2059.4978` → IC=+0.238 (n=1485)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2059.4978 (IC base=+0.233)

- **PATRÓN** `sigma_h` < `0.0109` → IC=+0.266 (n=4095)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0109 (IC base=+0.263)

- **PATRÓN** `drift_60min` |x|≤ `0.1301` → IC=+0.291 (n=1804)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1301 (IC base=+0.263)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.273 (n=1523)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.263)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.265 (n=1883)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.263)

- **PATRÓN** `ibs_20min` < `0.4727` → IC=+0.284 (n=3603)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4727 (IC base=+0.263)

- **PATRÓN** `volumen_pendiente_norm` < `0.101` → IC=+0.265 (n=3760)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.101 (IC base=+0.263)

- **PATRÓN** `volumen_pendiente_norm` > `0.2933` → IC=+0.289 (n=568)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2933 (IC base=+0.263)

- **PATRÓN** `volumen_spike_ratio` > `2.6495` → IC=+0.275 (n=1318)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6495 (IC base=+0.263)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.270 (n=2616)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.03 (IC base=+0.263)

### GBM_LATE_15M_TARDIO#BTC#15min
- **PATRÓN** `sigma_h` < `0.0039` → IC=+0.170 (n=2034)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.85€ cuando `sigma_h` < 0.0039 (IC base=+0.139)

- **PATRÓN** `drift_60min` |x|≤ `0.0866` → IC=+0.143 (n=1537)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.72€ cuando `drift_60min` |x|≤ 0.0866 (IC base=+0.139)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.152 (n=4805)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.76€ cuando `hora_utc` > 5.0 (IC base=+0.139)

- **PATRÓN** `ibs_20min` > `0.2873` → IC=+0.199 (n=4118)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.2873 (IC base=+0.139)

- **PATRÓN** `dist_vwap_pct` > `0.7538` → IC=+0.207 (n=772)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7538 (IC base=+0.139)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.003` → IC=+0.174 (n=717)

  - _Acción_: Kelly boost +0.87€ cuando `sigma_ewma_delta_pct` > 11.003 (IC base=+0.139)

- **PATRÓN** `volumen_regimen` < `0.6282` → IC=+0.155 (n=1538)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_regimen` < 0.6282 (IC base=+0.139)

- **PATRÓN** `volumen_regimen` > `1.0602` → IC=+0.143 (n=2090)

  - _Acción_: Kelly boost +0.72€ cuando `volumen_regimen` > 1.0602 (IC base=+0.139)

- **PATRÓN** `volumen_pendiente_norm` > `0.2744` → IC=+0.188 (n=642)

  - _Acción_: Kelly boost +0.94€ cuando `volumen_pendiente_norm` > 0.2744 (IC base=+0.139)

- **PATRÓN** `volumen_spike_ratio` < `2.179` → IC=+0.145 (n=3994)

  - _Acción_: Kelly boost +0.72€ cuando `volumen_spike_ratio` < 2.179 (IC base=+0.139)

- **PATRÓN** `volumen_spike_ratio` > `1.5248` → IC=+0.145 (n=4055)

  - _Acción_: Kelly boost +0.72€ cuando `volumen_spike_ratio` > 1.5248 (IC base=+0.139)

- **PATRÓN** `ballena_activa_n` < `393.0` → IC=+0.146 (n=4490)

  - _Acción_: Kelly boost +0.73€ cuando `ballena_activa_n` < 393.0 (IC base=+0.139)

- **PATRÓN** `sigma_h` < `0.0062` → IC=+0.171 (n=3566)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.86€ cuando `sigma_h` < 0.0062 (IC base=+0.148)

- **PATRÓN** `drift_60min` |x|≤ `0.0862` → IC=+0.174 (n=1353)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.87€ cuando `drift_60min` |x|≤ 0.0862 (IC base=+0.148)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.171 (n=1495)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.86€ cuando `hora_utc` > 17.0 (IC base=+0.148)

- **PATRÓN** `ibs_20min` < `0.3214` → IC=+0.233 (n=2702)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3214 (IC base=+0.148)

- **PATRÓN** `dist_vwap_pct` < `0.1603` → IC=+0.164 (n=3996)

  - _Acción_: Kelly boost +0.82€ cuando `dist_vwap_pct` < 0.1603 (IC base=+0.148)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.989` → IC=+0.149 (n=1902)

  - _Acción_: Kelly boost +0.75€ cuando `sigma_ewma_delta_pct` > 2.989 (IC base=+0.148)

- **PATRÓN** `sigma_ewma_delta_pct` < `6.173` → IC=+0.150 (n=4143)

  - _Acción_: Kelly boost +0.75€ cuando `sigma_ewma_delta_pct` < 6.173 (IC base=+0.148)

- **PATRÓN** `volumen_regimen` < `1.0382` → IC=+0.158 (n=3566)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_regimen` < 1.0382 (IC base=+0.148)

- **PATRÓN** `volumen_pendiente_norm` > `0.2225` → IC=+0.203 (n=740)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2225 (IC base=+0.148)

- **PATRÓN** `volumen_spike_ratio` > `2.1407` → IC=+0.160 (n=1785)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_spike_ratio` > 2.1407 (IC base=+0.148)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.149 (n=5246)

  - _Acción_: Kelly boost +0.75€ cuando `libro_spread` < 0.01 (IC base=+0.148)

- **PATRÓN** `ballena_activa_n` < `210.0` → IC=+0.185 (n=1295)

  - _Acción_: Kelly boost +0.92€ cuando `ballena_activa_n` < 210.0 (IC base=+0.148)

### GBM_LATE_15M_TARDIO#DOGE#15min
- **PATRÓN** `sigma_h` > `0.0121` → IC=+0.242 (n=2115)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0121 (IC base=+0.224)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.233 (n=4895)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.224)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.224 (n=4144)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.224)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.297 (n=1727)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.224)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.839` → IC=+0.313 (n=1044)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.839 (IC base=+0.224)

- **PATRÓN** `volumen_pendiente_norm` > `0.3517` → IC=+0.240 (n=606)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3517 (IC base=+0.224)

- **PATRÓN** `volumen_spike_ratio` > `2.7835` → IC=+0.241 (n=2070)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7835 (IC base=+0.224)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.229 (n=5304)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.224)

- **PATRÓN** `libro_liquidez` > `1902.1784` → IC=+0.235 (n=2110)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1902.1784 (IC base=+0.224)

- **PATRÓN** `sigma_h` < `0.0083` → IC=+0.248 (n=1982)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0083 (IC base=+0.242)

- **PATRÓN** `drift_60min` |x|≤ `0.187` → IC=+0.260 (n=1976)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.187 (IC base=+0.242)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.262 (n=1698)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.242)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.246 (n=2044)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.242)

- **PATRÓN** `ibs_20min` < `0.073` → IC=+0.294 (n=1496)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.073 (IC base=+0.242)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.847` → IC=+0.303 (n=461)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.847 (IC base=+0.242)

- **PATRÓN** `volumen_pendiente_norm` > `0.349` → IC=+0.289 (n=670)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.349 (IC base=+0.242)

- **PATRÓN** `volumen_spike_ratio` > `3.3154` → IC=+0.260 (n=1452)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 3.3154 (IC base=+0.242)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.249 (n=1989)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.242)

- **PATRÓN** `libro_liquidez` > `1991.0984` → IC=+0.253 (n=1496)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1991.0984 (IC base=+0.242)

### GBM_LATE_15M_TARDIO#ETH#15min
- **PATRÓN** `sigma_h` < `0.004` → IC=+0.189 (n=1620)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.94€ cuando `sigma_h` < 0.004 (IC base=+0.140)

- **PATRÓN** `drift_60min` |x|≤ `0.3644` → IC=+0.148 (n=4255)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.74€ cuando `drift_60min` |x|≤ 0.3644 (IC base=+0.140)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.150 (n=5024)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.75€ cuando `hora_utc` > 5.0 (IC base=+0.140)

- **PATRÓN** `ibs_20min` > `0.8732` → IC=+0.263 (n=1611)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8732 (IC base=+0.140)

- **PATRÓN** `dist_vwap_pct` > `0.1554` → IC=+0.169 (n=2348)

  - _Acción_: Kelly boost +0.84€ cuando `dist_vwap_pct` > 0.1554 (IC base=+0.140)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.175` → IC=+0.170 (n=949)

  - _Acción_: Kelly boost +0.85€ cuando `sigma_ewma_delta_pct` > 9.175 (IC base=+0.140)

- **PATRÓN** `volumen_regimen` < `0.6123` → IC=+0.161 (n=1612)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_regimen` < 0.6123 (IC base=+0.140)

- **PATRÓN** `volumen_pendiente_norm` > `0.2826` → IC=+0.207 (n=639)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2826 (IC base=+0.140)

- **PATRÓN** `volumen_spike_ratio` < `1.5219` → IC=+0.153 (n=2082)

  - _Acción_: Kelly boost +0.77€ cuando `volumen_spike_ratio` < 1.5219 (IC base=+0.140)

- **PATRÓN** `volumen_spike_ratio` > `2.1691` → IC=+0.147 (n=2145)

  - _Acción_: Kelly boost +0.74€ cuando `volumen_spike_ratio` > 2.1691 (IC base=+0.140)

- **PATRÓN** `libro_liquidez` > `5942.5222` → IC=+0.227 (n=2191)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 5942.5222 (IC base=+0.140)

- **PATRÓN** `ballena_activa_n` < `86.0` → IC=+0.143 (n=3144)

  - _Acción_: Kelly boost +0.72€ cuando `ballena_activa_n` < 86.0 (IC base=+0.140)

- **PATRÓN** `sigma_h` < `0.0083` → IC=+0.171 (n=4132)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.86€ cuando `sigma_h` < 0.0083 (IC base=+0.153)

- **PATRÓN** `drift_60min` |x|≤ `0.4668` → IC=+0.164 (n=4131)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.82€ cuando `drift_60min` |x|≤ 0.4668 (IC base=+0.153)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.180 (n=1524)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.90€ cuando `hora_utc` > 17.0 (IC base=+0.153)

- **PATRÓN** `ibs_20min` < `0.3476` → IC=+0.239 (n=2754)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3476 (IC base=+0.153)

- **PATRÓN** `dist_vwap_pct` < `0.1746` → IC=+0.160 (n=3961)

  - _Acción_: Kelly boost +0.80€ cuando `dist_vwap_pct` < 0.1746 (IC base=+0.153)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.033` → IC=+0.158 (n=829)

  - _Acción_: Kelly boost +0.79€ cuando `sigma_ewma_delta_pct` > 9.033 (IC base=+0.153)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.044` → IC=+0.156 (n=3609)

  - _Acción_: Kelly boost +0.78€ cuando `sigma_ewma_delta_pct` < 3.044 (IC base=+0.153)

- **PATRÓN** `volumen_regimen` < `0.6808` → IC=+0.168 (n=1819)

  - _Acción_: Kelly boost +0.84€ cuando `volumen_regimen` < 0.6808 (IC base=+0.153)

- **PATRÓN** `volumen_pendiente_norm` > `0.2929` → IC=+0.199 (n=536)

  - _Acción_: Kelly boost +0.99€ cuando `volumen_pendiente_norm` > 0.2929 (IC base=+0.153)

- **PATRÓN** `volumen_spike_ratio` < `2.2134` → IC=+0.157 (n=3528)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_spike_ratio` < 2.2134 (IC base=+0.153)

- **PATRÓN** `volumen_spike_ratio` > `1.5327` → IC=+0.159 (n=3582)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_spike_ratio` > 1.5327 (IC base=+0.153)

- **PATRÓN** `libro_liquidez` > `6736.6684` → IC=+0.218 (n=1377)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 6736.6684 (IC base=+0.153)

- **PATRÓN** `ballena_activa_n` < `89.0` → IC=+0.168 (n=2714)

  - _Acción_: Kelly boost +0.84€ cuando `ballena_activa_n` < 89.0 (IC base=+0.153)

### GBM_LATE_15M_TARDIO#SOL#15min
- **PATRÓN** `sigma_h` > `0.0132` → IC=+0.155 (n=1643)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.78€ cuando `sigma_h` > 0.0132 (IC base=+0.123)

- **PATRÓN** `hora_utc` > `11.0` → IC=+0.150 (n=3497)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.75€ cuando `hora_utc` > 11.0 (IC base=+0.123)

- **PATRÓN** `ibs_20min` > `0.5185` → IC=+0.210 (n=4395)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.5185 (IC base=+0.123)

- **PATRÓN** `dist_vwap_pct` > `1.0577` → IC=+0.199 (n=804)

  - _Acción_: Kelly boost +0.99€ cuando `dist_vwap_pct` > 1.0577 (IC base=+0.123)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.204` → IC=+0.270 (n=1253)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.204 (IC base=+0.123)

- **PATRÓN** `volumen_regimen` < `1.2099` → IC=+0.129 (n=4920)

  - _Acción_: Kelly boost +0.64€ cuando `volumen_regimen` < 1.2099 (IC base=+0.123)

- **PATRÓN** `volumen_pendiente_norm` < `0.0769` → IC=+0.124 (n=4469)

  - _Acción_: Kelly boost +0.62€ cuando `volumen_pendiente_norm` < 0.0769 (IC base=+0.123)

- **PATRÓN** `volumen_pendiente_norm` > `0.2827` → IC=+0.165 (n=616)

  - _Acción_: Kelly boost +0.83€ cuando `volumen_pendiente_norm` > 0.2827 (IC base=+0.123)

- **PATRÓN** `volumen_spike_ratio` < `2.5373` → IC=+0.128 (n=4809)

  - _Acción_: Kelly boost +0.64€ cuando `volumen_spike_ratio` < 2.5373 (IC base=+0.123)

- **PATRÓN** `libro_liquidez` > `2461.2569` → IC=+0.224 (n=2231)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2461.2569 (IC base=+0.123)

- **PATRÓN** `sigma_h` < `0.0113` → IC=+0.161 (n=4051)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.80€ cuando `sigma_h` < 0.0113 (IC base=+0.138)

- **PATRÓN** `drift_60min` |x|≤ `0.1435` → IC=+0.153 (n=1532)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.77€ cuando `drift_60min` |x|≤ 0.1435 (IC base=+0.138)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.150 (n=4745)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.75€ cuando `hora_utc` > 5.0 (IC base=+0.138)

- **PATRÓN** `ibs_20min` < `0.5417` → IC=+0.247 (n=4046)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.5417 (IC base=+0.138)

- **PATRÓN** `dist_vwap_pct` < `0.2291` → IC=+0.152 (n=4263)

  - _Acción_: Kelly boost +0.76€ cuando `dist_vwap_pct` < 0.2291 (IC base=+0.138)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.033` → IC=+0.163 (n=4466)

  - _Acción_: Kelly boost +0.82€ cuando `sigma_ewma_delta_pct` < 3.033 (IC base=+0.138)

- **PATRÓN** `volumen_regimen` < `1.193` → IC=+0.145 (n=4595)

  - _Acción_: Kelly boost +0.72€ cuando `volumen_regimen` < 1.193 (IC base=+0.138)

- **PATRÓN** `volumen_pendiente_norm` > `0.2851` → IC=+0.203 (n=593)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2851 (IC base=+0.138)

- **PATRÓN** `volumen_spike_ratio` < `1.4469` → IC=+0.166 (n=1467)

  - _Acción_: Kelly boost +0.83€ cuando `volumen_spike_ratio` < 1.4469 (IC base=+0.138)

- **PATRÓN** `volumen_spike_ratio` > `2.5316` → IC=+0.148 (n=1468)

  - _Acción_: Kelly boost +0.74€ cuando `volumen_spike_ratio` > 2.5316 (IC base=+0.138)

- **PATRÓN** `libro_liquidez` > `2630.3387` → IC=+0.227 (n=1532)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2630.3387 (IC base=+0.138)

### GBM_LATE_15M_TARDIO#XRP#15min
- **PATRÓN** `sigma_h` > `0.0106` → IC=+0.253 (n=4491)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0106 (IC base=+0.235)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.239 (n=4703)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.235)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.238 (n=4011)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.235)

- **PATRÓN** `ibs_20min` > `0.99` → IC=+0.297 (n=1499)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.99 (IC base=+0.235)

- **PATRÓN** `dist_vwap_pct` > `0.2063` → IC=+0.248 (n=2262)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2063 (IC base=+0.235)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.86` → IC=+0.297 (n=822)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.86 (IC base=+0.235)

- **PATRÓN** `volumen_regimen` < `1.2135` → IC=+0.236 (n=4492)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.2135 (IC base=+0.235)

- **PATRÓN** `volumen_regimen` > `0.6372` → IC=+0.241 (n=4491)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6372 (IC base=+0.235)

- **PATRÓN** `volumen_pendiente_norm` > `0.2989` → IC=+0.263 (n=575)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2989 (IC base=+0.235)

- **PATRÓN** `volumen_spike_ratio` > `2.57` → IC=+0.258 (n=1469)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.57 (IC base=+0.235)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.236 (n=2753)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.235)

- **PATRÓN** `libro_liquidez` > `2652.1154` → IC=+0.237 (n=2994)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2652.1154 (IC base=+0.235)

- **PATRÓN** `sigma_h` > `0.0242` → IC=+0.269 (n=1553)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0242 (IC base=+0.244)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.251 (n=4394)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 7.0 (IC base=+0.244)

- **PATRÓN** `ibs_20min` < `0.1412` → IC=+0.301 (n=2050)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.1412 (IC base=+0.244)

- **PATRÓN** `dist_vwap_pct` > `1.1899` → IC=+0.253 (n=584)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.1899 (IC base=+0.244)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.791` → IC=+0.280 (n=845)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.791 (IC base=+0.244)

- **PATRÓN** `volumen_regimen` < `0.6342` → IC=+0.247 (n=1554)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6342 (IC base=+0.244)

- **PATRÓN** `volumen_regimen` > `1.2185` → IC=+0.267 (n=1553)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2185 (IC base=+0.244)

- **PATRÓN** `volumen_pendiente_norm` > `0.2914` → IC=+0.308 (n=640)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2914 (IC base=+0.244)

- **PATRÓN** `volumen_spike_ratio` > `1.5569` → IC=+0.247 (n=3965)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5569 (IC base=+0.244)

### GBM_LATE_5M
- **PATRÓN** `sigma_h` < `0.0109` → IC=+0.236 (n=6904)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0109 (IC base=+0.229)

- **PATRÓN** `drift_60min` |x|≤ `0.5487` → IC=+0.235 (n=7844)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.5487 (IC base=+0.229)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.236 (n=7874)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.229)

- **PATRÓN** `ibs_20min` > `0.9277` → IC=+0.260 (n=2616)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9277 (IC base=+0.229)

- **PATRÓN** `dist_vwap_pct` < `0.4647` → IC=+0.234 (n=5521)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.4647 (IC base=+0.229)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.432` → IC=+0.240 (n=2632)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.432 (IC base=+0.229)

- **PATRÓN** `volumen_regimen` < `0.704` → IC=+0.238 (n=2429)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.704 (IC base=+0.229)

- **PATRÓN** `volumen_regimen` > `0.8778` → IC=+0.232 (n=3679)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.8778 (IC base=+0.229)

- **PATRÓN** `volumen_pendiente_norm` > `0.1654` → IC=+0.242 (n=2197)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1654 (IC base=+0.229)

- **PATRÓN** `volumen_spike_ratio` < `1.4533` → IC=+0.239 (n=2574)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4533 (IC base=+0.229)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.233 (n=5481)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.229)

- **PATRÓN** `libro_liquidez` > `3752.2865` → IC=+0.239 (n=5229)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3752.2865 (IC base=+0.229)

- **PATRÓN** `ballena_activa_n` < `7.0` → IC=+0.230 (n=2628)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 7.0 (IC base=+0.229)

- **PATRÓN** `sigma_h` < `0.0048` → IC=+0.229 (n=1913)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0048 (IC base=+0.211)

- **PATRÓN** `sigma_h` > `0.0077` → IC=+0.213 (n=3813)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0077 (IC base=+0.211)

- **PATRÓN** `drift_60min` |x|≤ `0.5379` → IC=+0.217 (n=5716)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.5379 (IC base=+0.211)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.225 (n=1939)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.211)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.218 (n=2595)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.211)

- **PATRÓN** `ibs_20min` < `0.6124` → IC=+0.215 (n=5030)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6124 (IC base=+0.211)

- **PATRÓN** `dist_vwap_pct` > `0.7183` → IC=+0.215 (n=975)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7183 (IC base=+0.211)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.761` → IC=+0.224 (n=4930)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 2.761 (IC base=+0.211)

- **PATRÓN** `volumen_regimen` < `1.255` → IC=+0.207 (n=5064)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.255 (IC base=+0.211)

- **PATRÓN** `volumen_pendiente_norm` < `0.1001` → IC=+0.212 (n=5286)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1001 (IC base=+0.211)

- **PATRÓN** `volumen_pendiente_norm` > `0.2294` → IC=+0.213 (n=1150)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2294 (IC base=+0.211)

- **PATRÓN** `volumen_spike_ratio` < `1.5497` → IC=+0.213 (n=2478)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5497 (IC base=+0.211)

- **PATRÓN** `volumen_spike_ratio` > `1.8348` → IC=+0.221 (n=3755)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8348 (IC base=+0.211)

- **PATRÓN** `ballena_activa_n` < `46.0` → IC=+0.235 (n=3800)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 46.0 (IC base=+0.211)

### GBM_LATE_5M#BTC#5min
- **PATRÓN** `sigma_h` < `0.0048` → IC=+0.285 (n=673)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0048 (IC base=+0.277)

- **PATRÓN** `drift_60min` |x|≤ `0.0885` → IC=+0.305 (n=336)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0885 (IC base=+0.277)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.286 (n=1012)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.277)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.278 (n=1012)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 17.0 (IC base=+0.277)

- **PATRÓN** `ibs_20min` < `0.242` → IC=+0.298 (n=444)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.242 (IC base=+0.277)

- **PATRÓN** `dist_vwap_pct` < `0.2023` → IC=+0.290 (n=936)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.2023 (IC base=+0.277)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.118` → IC=+0.302 (n=114)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 10.118 (IC base=+0.277)

- **PATRÓN** `volumen_regimen` < `1.2303` → IC=+0.286 (n=1008)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.2303 (IC base=+0.277)

- **PATRÓN** `volumen_regimen` > `0.8786` → IC=+0.289 (n=672)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.8786 (IC base=+0.277)

- **PATRÓN** `volumen_pendiente_norm` > `0.2844` → IC=+0.345 (n=146)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2844 (IC base=+0.277)

- **PATRÓN** `volumen_spike_ratio` < `2.4928` → IC=+0.288 (n=1003)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.4928 (IC base=+0.277)

- **PATRÓN** `volumen_spike_ratio` > `1.4169` → IC=+0.277 (n=1002)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.4169 (IC base=+0.277)

- **PATRÓN** `libro_liquidez` > `15029.1328` → IC=+0.286 (n=457)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 15029.1328 (IC base=+0.277)

- **PATRÓN** `sigma_h` < `0.0033` → IC=+0.258 (n=535)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0033 (IC base=+0.170)

- **PATRÓN** `drift_60min` |x|≤ `0.3956` → IC=+0.185 (n=1594)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.93€ cuando `drift_60min` |x|≤ 0.3956 (IC base=+0.170)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.212 (n=588)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.170)

- **PATRÓN** `hora_utc` < `5.0` → IC=+0.171 (n=597)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.86€ cuando `hora_utc` < 5.0 (IC base=+0.170)

- **PATRÓN** `ibs_20min` < `0.1376` → IC=+0.189 (n=702)

  - _Acción_: Kelly boost +0.94€ cuando `ibs_20min` < 0.1376 (IC base=+0.170)

- **PATRÓN** `dist_vwap_pct` > `0.7085` → IC=+0.175 (n=149)

  - _Acción_: Kelly boost +0.88€ cuando `dist_vwap_pct` > 0.7085 (IC base=+0.170)

- **PATRÓN** `sigma_ewma_delta_pct` < `6.361` → IC=+0.190 (n=1568)

  - _Acción_: Kelly boost +0.95€ cuando `sigma_ewma_delta_pct` < 6.361 (IC base=+0.170)

- **PATRÓN** `volumen_regimen` < `1.0941` → IC=+0.185 (n=1404)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_regimen` < 1.0941 (IC base=+0.170)

- **PATRÓN** `volumen_pendiente_norm` > `0.1524` → IC=+0.189 (n=487)

  - _Acción_: Kelly boost +0.95€ cuando `volumen_pendiente_norm` > 0.1524 (IC base=+0.170)

- **PATRÓN** `volumen_spike_ratio` < `2.5044` → IC=+0.176 (n=1586)

  - _Acción_: Kelly boost +0.88€ cuando `volumen_spike_ratio` < 2.5044 (IC base=+0.170)

- **PATRÓN** `volumen_spike_ratio` > `1.8093` → IC=+0.175 (n=1057)

  - _Acción_: Kelly boost +0.88€ cuando `volumen_spike_ratio` > 1.8093 (IC base=+0.170)

- **PATRÓN** `ballena_activa_n` < `705.0` → IC=+0.187 (n=1550)

  - _Acción_: Kelly boost +0.93€ cuando `ballena_activa_n` < 705.0 (IC base=+0.170)

### GBM_LATE_5M#DOGE#5min
- **PATRÓN** `sigma_h` > `0.013` → IC=+0.223 (n=416)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.013 (IC base=+0.204)

- **PATRÓN** `drift_60min` |x|≤ `0.626` → IC=+0.210 (n=1246)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.626 (IC base=+0.204)

- **PATRÓN** `hora_utc` > `8.0` → IC=+0.217 (n=1122)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 8.0 (IC base=+0.204)

- **PATRÓN** `ibs_20min` < `0.6939` → IC=+0.215 (n=831)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6939 (IC base=+0.204)

- **PATRÓN** `ibs_20min` > `0.9743` → IC=+0.253 (n=415)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9743 (IC base=+0.204)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.311` → IC=+0.237 (n=458)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.311 (IC base=+0.204)

- **PATRÓN** `volumen_pendiente_norm` > `0.2062` → IC=+0.239 (n=347)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2062 (IC base=+0.204)

- **PATRÓN** `volumen_spike_ratio` < `3.35` → IC=+0.208 (n=1242)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 3.35 (IC base=+0.204)

- **PATRÓN** `volumen_spike_ratio` > `1.8004` → IC=+0.207 (n=1109)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8004 (IC base=+0.204)

- **PATRÓN** `libro_liquidez` > `2772.182` → IC=+0.214 (n=569)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2772.182 (IC base=+0.204)

- **PATRÓN** `sigma_h` < `0.0091` → IC=+0.295 (n=115)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0091 (IC base=+0.277)

- **PATRÓN** `sigma_h` > `0.0138` → IC=+0.309 (n=87)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0138 (IC base=+0.277)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.306 (n=276)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 4.0 (IC base=+0.277)

- **PATRÓN** `ibs_20min` < `0.4286` → IC=+0.324 (n=174)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4286 (IC base=+0.277)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.629` → IC=+0.316 (n=47)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 6.629 (IC base=+0.277)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.246` → IC=+0.283 (n=252)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 3.246 (IC base=+0.277)

- **PATRÓN** `volumen_pendiente_norm` < `0.1432` → IC=+0.302 (n=236)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1432 (IC base=+0.277)

- **PATRÓN** `volumen_spike_ratio` > `1.7023` → IC=+0.290 (n=260)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.7023 (IC base=+0.277)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.283 (n=215)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.277)

- **PATRÓN** `libro_liquidez` > `2957.1288` → IC=+0.325 (n=118)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2957.1288 (IC base=+0.277)

### GBM_LATE_5M#ETH#5min
- **PATRÓN** `sigma_h` < `0.0087` → IC=+0.224 (n=2105)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0087 (IC base=+0.217)

- **PATRÓN** `drift_60min` |x|≤ `0.4741` → IC=+0.224 (n=2103)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.4741 (IC base=+0.217)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.247 (n=732)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.217)

- **PATRÓN** `ibs_20min` < `0.4661` → IC=+0.233 (n=1402)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4661 (IC base=+0.217)

- **PATRÓN** `ibs_20min` > `0.8303` → IC=+0.217 (n=701)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8303 (IC base=+0.217)

- **PATRÓN** `sigma_ewma_delta_pct` < `6.23` → IC=+0.223 (n=2139)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 6.23 (IC base=+0.217)

- **PATRÓN** `volumen_regimen` < `0.861` → IC=+0.219 (n=1402)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.861 (IC base=+0.217)

- **PATRÓN** `volumen_regimen` > `1.0641` → IC=+0.222 (n=954)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0641 (IC base=+0.217)

- **PATRÓN** `volumen_pendiente_norm` < `0.098` → IC=+0.219 (n=1954)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.098 (IC base=+0.217)

- **PATRÓN** `volumen_pendiente_norm` > `0.1581` → IC=+0.219 (n=596)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1581 (IC base=+0.217)

- **PATRÓN** `volumen_spike_ratio` < `1.4017` → IC=+0.235 (n=686)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4017 (IC base=+0.217)

- **PATRÓN** `volumen_spike_ratio` > `1.4929` → IC=+0.217 (n=1835)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.4929 (IC base=+0.217)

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
- **PATRÓN** `sigma_h` < `0.0105` → IC=+0.242 (n=926)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0105 (IC base=+0.230)

- **PATRÓN** `sigma_h` > `0.0135` → IC=+0.240 (n=463)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0135 (IC base=+0.230)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.260 (n=1243)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.230)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.307 (n=464)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.230)

- **PATRÓN** `dist_vwap_pct` > `1.0956` → IC=+0.251 (n=287)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.0956 (IC base=+0.230)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.166` → IC=+0.286 (n=353)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.166 (IC base=+0.230)

- **PATRÓN** `volumen_regimen` < `0.6408` → IC=+0.259 (n=463)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6408 (IC base=+0.230)

- **PATRÓN** `volumen_regimen` > `1.2487` → IC=+0.231 (n=463)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2487 (IC base=+0.230)

- **PATRÓN** `volumen_pendiente_norm` > `0.2775` → IC=+0.257 (n=204)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2775 (IC base=+0.230)

- **PATRÓN** `volumen_spike_ratio` < `2.5258` → IC=+0.238 (n=1355)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.5258 (IC base=+0.230)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.231 (n=1565)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.230)

- **PATRÓN** `libro_liquidez` > `3398.8602` → IC=+0.255 (n=1241)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3398.8602 (IC base=+0.230)

- **PATRÓN** `sigma_h` > `0.008` → IC=+0.246 (n=1086)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.008 (IC base=+0.235)

- **PATRÓN** `drift_60min` |x|≤ `0.537` → IC=+0.238 (n=956)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.537 (IC base=+0.235)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.237 (n=995)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.235)

- **PATRÓN** `hora_utc` < `10.0` → IC=+0.252 (n=759)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 10.0 (IC base=+0.235)

- **PATRÓN** `ibs_20min` < `0.6463` → IC=+0.260 (n=956)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6463 (IC base=+0.235)

- **PATRÓN** `dist_vwap_pct` > `0.555` → IC=+0.237 (n=386)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.555 (IC base=+0.235)

- **PATRÓN** `dist_vwap_pct` < `0.3181` → IC=+0.240 (n=956)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.3181 (IC base=+0.235)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.089` → IC=+0.254 (n=1026)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 3.089 (IC base=+0.235)

- **PATRÓN** `volumen_regimen` < `0.7416` → IC=+0.237 (n=478)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.7416 (IC base=+0.235)

- **PATRÓN** `volumen_regimen` > `0.6582` → IC=+0.237 (n=1086)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6582 (IC base=+0.235)

- **PATRÓN** `volumen_pendiente_norm` < `0.0805` → IC=+0.244 (n=934)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0805 (IC base=+0.235)

- **PATRÓN** `volumen_spike_ratio` < `1.4835` → IC=+0.244 (n=353)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4835 (IC base=+0.235)

- **PATRÓN** `volumen_spike_ratio` > `1.8739` → IC=+0.254 (n=706)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8739 (IC base=+0.235)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.247 (n=1234)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.235)

- **PATRÓN** `libro_liquidez` > `4650.3581` → IC=+0.269 (n=362)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 4650.3581 (IC base=+0.235)

### GBM_LATE_60M
- **PATRÓN** `sigma_h` < `0.0045` → IC=+0.135 (n=1067)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.68€ cuando `sigma_h` < 0.0045 (IC base=+0.088)

- **PATRÓN** `hora_utc` > `16.0` → IC=+0.123 (n=1464)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.61€ cuando `hora_utc` > 16.0 (IC base=+0.088)

- **PATRÓN** `ibs_20min` > `0.5547` → IC=+0.165 (n=2771)

  - _Acción_: Kelly boost +0.83€ cuando `ibs_20min` > 0.5547 (IC base=+0.088)

- **PATRÓN** `dist_vwap_pct` > `0.8724` → IC=+0.197 (n=490)

  - _Acción_: Kelly boost +0.99€ cuando `dist_vwap_pct` > 0.8724 (IC base=+0.088)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.216` → IC=+0.159 (n=675)

  - _Acción_: Kelly boost +0.79€ cuando `sigma_ewma_delta_pct` > 10.216 (IC base=+0.088)

- **PATRÓN** `volumen_pendiente_norm` > `0.2779` → IC=+0.129 (n=440)

  - _Acción_: Kelly boost +0.64€ cuando `volumen_pendiente_norm` > 0.2779 (IC base=+0.088)

- **PATRÓN** `sigma_h` > `0.0072` → IC=+0.130 (n=1754)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.65€ cuando `sigma_h` > 0.0072 (IC base=+0.113)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.127 (n=2390)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.64€ cuando `hora_utc` > 7.0 (IC base=+0.113)

- **PATRÓN** `ibs_20min` < `0.5748` → IC=+0.190 (n=2554)

  - _Acción_: Kelly boost +0.95€ cuando `ibs_20min` < 0.5748 (IC base=+0.113)

- **PATRÓN** `dist_vwap_pct` < `0.1619` → IC=+0.126 (n=2264)

  - _Acción_: Kelly boost +0.63€ cuando `dist_vwap_pct` < 0.1619 (IC base=+0.113)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.539` → IC=+0.141 (n=1141)

  - _Acción_: Kelly boost +0.71€ cuando `sigma_ewma_delta_pct` > 2.539 (IC base=+0.113)

- **PATRÓN** `sigma_ewma_delta_pct` < `5.282` → IC=+0.129 (n=2591)

  - _Acción_: Kelly boost +0.65€ cuando `sigma_ewma_delta_pct` < 5.282 (IC base=+0.113)

- **PATRÓN** `volumen_regimen` > `1.106` → IC=+0.147 (n=755)

  - _Acción_: Kelly boost +0.74€ cuando `volumen_regimen` > 1.106 (IC base=+0.113)

- **PATRÓN** `volumen_pendiente_norm` > `0.2243` → IC=+0.206 (n=498)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2243 (IC base=+0.113)

- **PATRÓN** `volumen_spike_ratio` < `1.4268` → IC=+0.140 (n=823)

  - _Acción_: Kelly boost +0.70€ cuando `volumen_spike_ratio` < 1.4268 (IC base=+0.113)

- **PATRÓN** `volumen_spike_ratio` > `2.6035` → IC=+0.134 (n=823)

  - _Acción_: Kelly boost +0.67€ cuando `volumen_spike_ratio` > 2.6035 (IC base=+0.113)

### GBM_LATE_60M#BTC#60min
- **FILTRO** `ibs_20min` < `0.5686` → IC=-0.121 (n=362)

  - _Acción_: SKIP cuando `ibs_20min` < 0.5686
  - _Potencial_: sin este filtro IC_bueno=+0.157 (n=735)

- **PATRÓN** `sigma_h` < `0.0058` → IC=+0.122 (n=753)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.61€ cuando `sigma_h` < 0.0058 (IC base=+0.065)

- **PATRÓN** `ibs_20min` > `0.5686` → IC=+0.157 (n=735)

  - _Acción_: Kelly boost +0.78€ cuando `ibs_20min` > 0.5686 (IC base=+0.065)

- **PATRÓN** `dist_vwap_pct` > `0.3216` → IC=+0.185 (n=255)

  - _Acción_: Kelly boost +0.92€ cuando `dist_vwap_pct` > 0.3216 (IC base=+0.065)

- **PATRÓN** `ibs_20min` < `0.0612` → IC=+0.246 (n=349)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0612 (IC base=+0.058)

- **PATRÓN** `volumen_pendiente_norm` > `0.2132` → IC=+0.171 (n=162)

  - _Acción_: Kelly boost +0.85€ cuando `volumen_pendiente_norm` > 0.2132 (IC base=+0.058)

### GBM_LATE_60M#ETH#60min
- **PATRÓN** `sigma_h` < `0.0044` → IC=+0.157 (n=397)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.78€ cuando `sigma_h` < 0.0044 (IC base=+0.067)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.134 (n=342)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.67€ cuando `hora_utc` > 17.0 (IC base=+0.067)

- **PATRÓN** `ibs_20min` > `0.52` → IC=+0.161 (n=773)

  - _Acción_: Kelly boost +0.80€ cuando `ibs_20min` > 0.52 (IC base=+0.067)

- **PATRÓN** `dist_vwap_pct` > `0.1928` → IC=+0.161 (n=367)

  - _Acción_: Kelly boost +0.81€ cuando `dist_vwap_pct` > 0.1928 (IC base=+0.067)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.996` → IC=+0.170 (n=189)

  - _Acción_: Kelly boost +0.85€ cuando `sigma_ewma_delta_pct` > 11.996 (IC base=+0.067)

- **PATRÓN** `ibs_20min` < `0.3045` → IC=+0.230 (n=435)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3045 (IC base=+0.054)

- **PATRÓN** `volumen_pendiente_norm` > `0.204` → IC=+0.146 (n=125)

  - _Acción_: Kelly boost +0.73€ cuando `volumen_pendiente_norm` > 0.204 (IC base=+0.054)

### GBM_LATE_60M#SOL#60min
- **PATRÓN** `ibs_20min` > `0.7174` → IC=+0.146 (n=665)

  - _Acción_: Kelly boost +0.73€ cuando `ibs_20min` > 0.7174 (IC base=+0.044)

- **PATRÓN** `dist_vwap_pct` > `0.7657` → IC=+0.170 (n=237)

  - _Acción_: Kelly boost +0.85€ cuando `dist_vwap_pct` > 0.7657 (IC base=+0.044)

- **PATRÓN** `sigma_h` < `0.0102` → IC=+0.181 (n=468)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.90€ cuando `sigma_h` < 0.0102 (IC base=+0.102)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.136 (n=251)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.68€ cuando `hora_utc` > 17.0 (IC base=+0.102)

- **PATRÓN** `ibs_20min` < `0.5152` → IC=+0.198 (n=671)

  - _Acción_: Kelly boost +0.99€ cuando `ibs_20min` < 0.5152 (IC base=+0.102)

- **PATRÓN** `dist_vwap_pct` < `0.2265` → IC=+0.152 (n=665)

  - _Acción_: Kelly boost +0.76€ cuando `dist_vwap_pct` < 0.2265 (IC base=+0.102)

- **PATRÓN** `sigma_ewma_delta_pct` > `4.111` → IC=+0.229 (n=168)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 4.111 (IC base=+0.102)

- **PATRÓN** `volumen_regimen` > `1.1221` → IC=+0.184 (n=223)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_regimen` > 1.1221 (IC base=+0.102)

- **PATRÓN** `volumen_pendiente_norm` > `0.2808` → IC=+0.193 (n=86)

  - _Acción_: Kelly boost +0.97€ cuando `volumen_pendiente_norm` > 0.2808 (IC base=+0.102)

- **PATRÓN** `volumen_spike_ratio` > `2.5984` → IC=+0.145 (n=212)

  - _Acción_: Kelly boost +0.72€ cuando `volumen_spike_ratio` > 2.5984 (IC base=+0.102)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.128 (n=361)

  - _Acción_: Kelly boost +0.64€ cuando `libro_spread` < 0.03 (IC base=+0.102)

### GBM_LATE_60M#XRP#60min
- **PATRÓN** `sigma_h` > `0.0118` → IC=+0.380 (n=90)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0118 (IC base=+0.296)

- **PATRÓN** `hora_utc` < `18.0` → IC=+0.315 (n=144)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 18.0 (IC base=+0.296)

- **PATRÓN** `ibs_20min` < `0.9231` → IC=+0.310 (n=119)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.9231 (IC base=+0.296)

- **PATRÓN** `ibs_20min` > `0.55` → IC=+0.325 (n=135)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.55 (IC base=+0.296)

- **PATRÓN** `dist_vwap_pct` > `0.4579` → IC=+0.396 (n=75)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.4579 (IC base=+0.296)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.737` → IC=+0.304 (n=105)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 2.737 (IC base=+0.296)

- **PATRÓN** `volumen_regimen` < `0.8518` → IC=+0.304 (n=90)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8518 (IC base=+0.296)

- **PATRÓN** `volumen_regimen` > `0.6677` → IC=+0.311 (n=120)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6677 (IC base=+0.296)

- **PATRÓN** `volumen_pendiente_norm` > `0.1914` → IC=+0.365 (n=35)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1914 (IC base=+0.296)

- **PATRÓN** `volumen_spike_ratio` < `2.9416` → IC=+0.321 (n=132)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.9416 (IC base=+0.296)

- **PATRÓN** `libro_spread` < `0.07` → IC=+0.308 (n=154)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.07 (IC base=+0.296)

- **PATRÓN** `libro_liquidez` > `1598.6154` → IC=+0.325 (n=61)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1598.6154 (IC base=+0.296)

- **PATRÓN** `sigma_h` < `0.0107` → IC=+0.327 (n=102)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0107 (IC base=+0.328)

- **PATRÓN** `sigma_h` > `0.0091` → IC=+0.326 (n=136)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0091 (IC base=+0.328)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.364 (n=153)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 7.0 (IC base=+0.328)

- **PATRÓN** `ibs_20min` < `0.0507` → IC=+0.349 (n=51)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0507 (IC base=+0.328)

- **PATRÓN** `ibs_20min` > `0.2914` → IC=+0.345 (n=101)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.2914 (IC base=+0.328)

- **PATRÓN** `sigma_ewma_delta_pct` > `4.769` → IC=+0.386 (n=42)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 4.769 (IC base=+0.328)

- **PATRÓN** `volumen_regimen` > `1.0585` → IC=+0.401 (n=69)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0585 (IC base=+0.328)

- **PATRÓN** `volumen_pendiente_norm` > `0.2966` → IC=+0.417 (n=22)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2966 (IC base=+0.328)

- **PATRÓN** `volumen_spike_ratio` < `1.6292` → IC=+0.368 (n=66)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.6292 (IC base=+0.328)

- **PATRÓN** `volumen_spike_ratio` > `3.2641` → IC=+0.365 (n=50)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 3.2641 (IC base=+0.328)

- **PATRÓN** `libro_spread` < `0.05` → IC=+0.342 (n=99)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.05 (IC base=+0.328)

- **PATRÓN** `libro_liquidez` > `1703.4908` → IC=+0.368 (n=51)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1703.4908 (IC base=+0.328)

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
  - _Potencial_: sin este filtro IC_bueno=-0.215 (n=205)

- **FILTRO** `dist_vwap_pct` > `0.4614` → IC=-0.405 (n=19)

  - _Acción_: SKIP cuando `dist_vwap_pct` > 0.4614
  - _Potencial_: sin este filtro IC_bueno=-0.261 (n=370)

- **FILTRO** `sigma_ewma_delta_pct` > `9.288` → IC=-0.281 (n=30)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 9.288
  - _Potencial_: sin este filtro IC_bueno=-0.257 (n=376)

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

- **FILTRO** `libro_liquidez` < `5591.6696` → IC=-0.262 (n=120)

  - _Acción_: SKIP cuando `libro_liquidez` < 5591.6696
  - _Potencial_: sin este filtro IC_bueno=-0.198 (n=41)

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

- **FILTRO** `dist_vwap_pct` > `0.2836` → IC=-0.357 (n=19)

  - _Acción_: SKIP cuando `dist_vwap_pct` > 0.2836
  - _Potencial_: sin este filtro IC_bueno=-0.188 (n=62)

- **FILTRO** `volumen_regimen` < `0.9169` → IC=-0.455 (n=20)

  - _Acción_: SKIP cuando `volumen_regimen` < 0.9169
  - _Potencial_: sin este filtro IC_bueno=-0.151 (n=61)

- **FILTRO** `libro_spread` > `0.06` → IC=-0.324 (n=15)

  - _Acción_: SKIP cuando `libro_spread` > 0.06
  - _Potencial_: sin este filtro IC_bueno=-0.206 (n=66)

### GBM_LATE_60M_PYCONFIRMADO
- **PATRÓN** `sigma_h` > `0.0104` → IC=+0.274 (n=338)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0104 (IC base=+0.168)

- **PATRÓN** `hora_utc` > `16.0` → IC=+0.189 (n=468)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.95€ cuando `hora_utc` > 16.0 (IC base=+0.168)

- **PATRÓN** `ibs_20min` > `0.68` → IC=+0.205 (n=1013)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.68 (IC base=+0.168)

- **PATRÓN** `dist_vwap_pct` > `0.8982` → IC=+0.308 (n=165)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.8982 (IC base=+0.168)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.046` → IC=+0.194 (n=243)

  - _Acción_: Kelly boost +0.97€ cuando `sigma_ewma_delta_pct` > 10.046 (IC base=+0.168)

- **PATRÓN** `volumen_regimen` < `0.6225` → IC=+0.190 (n=330)

  - _Acción_: Kelly boost +0.95€ cuando `volumen_regimen` < 0.6225 (IC base=+0.168)

- **PATRÓN** `volumen_regimen` > `1.1943` → IC=+0.187 (n=330)

  - _Acción_: Kelly boost +0.93€ cuando `volumen_regimen` > 1.1943 (IC base=+0.168)

- **PATRÓN** `volumen_pendiente_norm` < `0.069` → IC=+0.189 (n=780)

  - _Acción_: Kelly boost +0.95€ cuando `volumen_pendiente_norm` < 0.069 (IC base=+0.168)

- **PATRÓN** `volumen_spike_ratio` < `1.5264` → IC=+0.200 (n=398)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5264 (IC base=+0.168)

### GBM_LATE_60M_PYCONFIRMADO#BTC#60min
- **FILTRO** `ibs_20min` < `0.7184` → IC=-0.156 (n=88)

  - _Acción_: SKIP cuando `ibs_20min` < 0.7184
  - _Potencial_: sin este filtro IC_bueno=+0.129 (n=265)

- **PATRÓN** `ibs_20min` > `0.7184` → IC=+0.129 (n=265)

  - _Acción_: Kelly boost +0.65€ cuando `ibs_20min` > 0.7184 (IC base=+0.058)

- **PATRÓN** `dist_vwap_pct` > `0.336` → IC=+0.236 (n=89)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.336 (IC base=+0.058)

- **PATRÓN** `ibs_20min` < `0.2543` → IC=+0.138 (n=481)

  - _Acción_: Kelly boost +0.69€ cuando `ibs_20min` < 0.2543 (IC base=+0.076)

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
- **FILTRO** `ibs_20min` > `0.2258` → IC=-0.262 (n=61)

  - _Acción_: SKIP cuando `ibs_20min` > 0.2258
  - _Potencial_: sin este filtro IC_bueno=-0.013 (n=187)

- **FILTRO** `dist_vwap_pct` > `0.1955` → IC=-0.160 (n=48)

  - _Acción_: SKIP cuando `dist_vwap_pct` > 0.1955
  - _Potencial_: sin este filtro IC_bueno=-0.054 (n=200)

- **PATRÓN** `sigma_h` > `0.0127` → IC=+0.355 (n=122)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0127 (IC base=+0.282)

- **PATRÓN** `hora_utc` > `8.0` → IC=+0.302 (n=332)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 8.0 (IC base=+0.282)

- **PATRÓN** `ibs_20min` > `0.6132` → IC=+0.299 (n=366)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.6132 (IC base=+0.282)

- **PATRÓN** `dist_vwap_pct` > `1.023` → IC=+0.401 (n=69)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.023 (IC base=+0.282)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.017` → IC=+0.357 (n=110)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.017 (IC base=+0.282)

- **PATRÓN** `volumen_regimen` < `0.6195` → IC=+0.300 (n=123)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6195 (IC base=+0.282)

- **PATRÓN** `volumen_regimen` > `1.163` → IC=+0.290 (n=122)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.163 (IC base=+0.282)

- **PATRÓN** `volumen_pendiente_norm` < `0.2183` → IC=+0.308 (n=342)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.2183 (IC base=+0.282)

- **PATRÓN** `volumen_pendiente_norm` > `0.092` → IC=+0.316 (n=134)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.092 (IC base=+0.282)

- **PATRÓN** `volumen_spike_ratio` < `1.498` → IC=+0.333 (n=136)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.498 (IC base=+0.282)

- **PATRÓN** `volumen_spike_ratio` > `2.4648` → IC=+0.338 (n=103)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.4648 (IC base=+0.282)

- **PATRÓN** `libro_spread` < `0.05` → IC=+0.284 (n=363)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.05 (IC base=+0.282)

### LATE_WINDOW_5MIN
- **FILTRO** `es_ntm_5min` < `1.0` → IC=-0.132 (n=17)

  - _Acción_: SKIP cuando `es_ntm_5min` < 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.322 (n=228)

- **PATRÓN** `drift_ventana_pct` |x|> `0.5572` → IC=+0.364 (n=57)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.5572 (IC base=+0.326)

- **PATRÓN** `elapsed_s` > `232.8` → IC=+0.398 (n=57)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 232.8 (IC base=+0.326)

- **PATRÓN** `drift_15min` |x|≤ `1.1431` → IC=+0.367 (n=58)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 1.1431 (IC base=+0.326)

- **PATRÓN** `drift_60min` |x|≤ `0.6616` → IC=+0.397 (n=115)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.6616 (IC base=+0.326)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.377 (n=193)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.326)

- **PATRÓN** `ballena_activa_n` < `1033.0` → IC=+0.433 (n=58)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 1033.0 (IC base=+0.326)

- **PATRÓN** `drift_ventana_pct` |x|> `0.4517` → IC=+0.328 (n=62)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.4517 (IC base=+0.289)

- **PATRÓN** `elapsed_s` > `226.9` → IC=+0.360 (n=84)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 226.9 (IC base=+0.289)

- **PATRÓN** `drift_15min` |x|≤ `2.354` → IC=+0.317 (n=162)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 2.354 (IC base=+0.289)

- **PATRÓN** `drift_60min` |x|≤ `0.947` → IC=+0.311 (n=162)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.947 (IC base=+0.289)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.322 (n=228)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.289)

- **PATRÓN** `ballena_activa_n` < `1273.0` → IC=+0.372 (n=123)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 1273.0 (IC base=+0.289)

### LATE_WINDOW_5MIN#BTC#5min
- **FILTRO** `es_ntm_5min` < `1.0` → IC=-0.132 (n=17)

  - _Acción_: SKIP cuando `es_ntm_5min` < 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.322 (n=228)

- **PATRÓN** `drift_ventana_pct` |x|> `0.5572` → IC=+0.364 (n=57)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.5572 (IC base=+0.326)

- **PATRÓN** `elapsed_s` > `232.8` → IC=+0.398 (n=57)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 232.8 (IC base=+0.326)

- **PATRÓN** `drift_15min` |x|≤ `1.1431` → IC=+0.367 (n=58)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 1.1431 (IC base=+0.326)

- **PATRÓN** `drift_60min` |x|≤ `0.6616` → IC=+0.397 (n=115)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.6616 (IC base=+0.326)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.377 (n=193)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.326)

- **PATRÓN** `ballena_activa_n` < `1033.0` → IC=+0.433 (n=58)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 1033.0 (IC base=+0.326)

- **PATRÓN** `drift_ventana_pct` |x|> `0.4517` → IC=+0.328 (n=62)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.4517 (IC base=+0.289)

- **PATRÓN** `elapsed_s` > `226.9` → IC=+0.360 (n=84)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 226.9 (IC base=+0.289)

- **PATRÓN** `drift_15min` |x|≤ `2.354` → IC=+0.317 (n=162)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 2.354 (IC base=+0.289)

- **PATRÓN** `drift_60min` |x|≤ `0.947` → IC=+0.311 (n=162)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.947 (IC base=+0.289)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.322 (n=228)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.289)

- **PATRÓN** `ballena_activa_n` < `1273.0` → IC=+0.372 (n=123)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 1273.0 (IC base=+0.289)

### LIQUIDACIONES_15M
- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.184 (n=17)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.083 (n=317)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.333 (n=16)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.075 (n=318)

- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.152 (n=21)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.037 (n=2027)

### LIQUIDACIONES_15M#BNB#15min
- **PATRÓN** `liq_n` > `2.0` → IC=+0.179 (n=107)

  - _Acción_: Kelly boost +0.89€ cuando `liq_n` > 2.0 (IC base=+0.081)

### LIQUIDACIONES_15M#DOGE#15min
- **FILTRO** `py_entrada` < `0.5` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `py_entrada` < 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.067 (n=231)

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
  - _Potencial_: sin este filtro IC_bueno=+0.005 (n=297)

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
  - _Potencial_: sin este filtro IC_bueno=+0.025 (n=4516)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.283 (n=21)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.039 (n=315)

- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.273 (n=64)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.088 (n=272)

- **FILTRO** `ballena_activa_n` > `69.0` → IC=-0.175 (n=75)

  - _Acción_: SKIP cuando `ballena_activa_n` > 69.0
  - _Potencial_: sin este filtro IC_bueno=+0.120 (n=227)

- **PATRÓN** `ballena_activa_n` < `69.0` → IC=+0.120 (n=227)

  - _Acción_: Kelly boost +0.60€ cuando `ballena_activa_n` < 69.0 (IC base=+0.018)

### LIQUIDACIONES_5M#BTC#5min
- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.324 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.000 (n=22)

- **FILTRO** `libro_liquidez` < `13988.6712` → IC=-0.200 (n=18)

  - _Acción_: SKIP cuando `libro_liquidez` < 13988.6712
  - _Potencial_: sin este filtro IC_bueno=-0.071 (n=19)

- **PATRÓN** `py_entrada` < `0.495` → IC=+0.147 (n=355)

  - _Acción_: Kelly boost +0.74€ cuando `py_entrada` < 0.495 (IC base=+0.036)

### LIQUIDACIONES_5M#DOGE#5min
- **PATRÓN** `liq_n` > `3.0` → IC=+0.266 (n=62)

  - _Acción_: Kelly boost +1.00€ cuando `liq_n` > 3.0 (IC base=+0.132)

- **PATRÓN** `liq_usd_total` > `642.87` → IC=+0.201 (n=105)

  - _Acción_: Kelly boost +1.00€ cuando `liq_usd_total` > 642.87 (IC base=+0.132)

- **PATRÓN** `hora_utc` < `9.0` → IC=+0.176 (n=109)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.88€ cuando `hora_utc` < 9.0 (IC base=+0.132)

- **PATRÓN** `py_entrada` > `0.5` → IC=+0.131 (n=166)

  - _Acción_: Kelly boost +0.65€ cuando `py_entrada` > 0.5 (IC base=+0.132)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.159 (n=171)

  - _Acción_: Kelly boost +0.79€ cuando `libro_spread` < 0.04 (IC base=+0.132)

- **PATRÓN** `libro_liquidez` > `3283.066` → IC=+0.154 (n=53)

  - _Acción_: Kelly boost +0.77€ cuando `libro_liquidez` > 3283.066 (IC base=+0.132)

### LIQUIDACIONES_5M#ETH#5min
- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.167 (n=16)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.032 (n=1798)

- **FILTRO** `py_entrada` > `0.505` → IC=-0.125 (n=62)

  - _Acción_: SKIP cuando `py_entrada` > 0.505
  - _Potencial_: sin este filtro IC_bueno=+0.035 (n=1752)

- **FILTRO** `liq_n` < `3.0` → IC=-0.214 (n=26)

  - _Acción_: SKIP cuando `liq_n` < 3.0
  - _Potencial_: sin este filtro IC_bueno=-0.192 (n=11)

- **FILTRO** `liq_usd_total` < `9664.41` → IC=-0.231 (n=24)

  - _Acción_: SKIP cuando `liq_usd_total` < 9664.41
  - _Potencial_: sin este filtro IC_bueno=-0.167 (n=13)

### LIQUIDACIONES_5M#SOL#5min
- **FILTRO** `py_entrada` > `0.505` → IC=-0.154 (n=24)

  - _Acción_: SKIP cuando `py_entrada` > 0.505
  - _Potencial_: sin este filtro IC_bueno=+0.024 (n=788)

- **FILTRO** `libro_spread` > `0.02` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=+0.022 (n=797)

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
  - _Potencial_: sin este filtro IC_bueno=-0.060 (n=1253)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.122 (n=80)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.060 (n=1253)

- **FILTRO** `liq_imbalance` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.010 (n=1760)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.010 (n=1760)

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
  - _Potencial_: sin este filtro IC_bueno=+0.009 (n=515)

### LIQUIDACIONES_60M#ETH#60min
- **FILTRO** `py_entrada` < `0.445` → IC=-0.135 (n=50)

  - _Acción_: SKIP cuando `py_entrada` < 0.445
  - _Potencial_: sin este filtro IC_bueno=-0.041 (n=360)

### LIQUIDACIONES_60M#SOL#60min
- **FILTRO** `liq_imbalance` |x|≤ `1.0` → IC=-0.125 (n=30)

  - _Acción_: SKIP cuando `liq_imbalance` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.052 (n=496)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.125 (n=30)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.052 (n=496)

- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.042 (n=474)

### LIQUIDACIONES_DEPTH_FASE0
- **FILTRO** `py_entrada` < `0.4` → IC=-0.130 (n=4082)

  - _Acción_: SKIP cuando `py_entrada` < 0.4
  - _Potencial_: sin este filtro IC_bueno=-0.011 (n=10523)

### LIQUIDACIONES_DEPTH_FASE0#BNB#5min
- **FILTRO** `hora_utc` > `14.0` → IC=-0.143 (n=124)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 14.0
  - _Potencial_: sin este filtro IC_bueno=+0.000 (n=162)

- **FILTRO** `py_entrada` > `0.61` → IC=-0.184 (n=17)

  - _Acción_: SKIP cuando `py_entrada` > 0.61
  - _Potencial_: sin este filtro IC_bueno=-0.062 (n=94)

- **FILTRO** `hora_utc` < `10.0` → IC=-0.194 (n=34)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 10.0
  - _Potencial_: sin este filtro IC_bueno=-0.032 (n=77)

### LIQUIDACIONES_DEPTH_FASE0#BTC#15min
- **FILTRO** `py_entrada` < `0.4` → IC=-0.157 (n=499)

  - _Acción_: SKIP cuando `py_entrada` < 0.4
  - _Potencial_: sin este filtro IC_bueno=-0.003 (n=1202)

### LIQUIDACIONES_DEPTH_FASE0#BTC#5min
- **FILTRO** `py_entrada` > `0.6` → IC=-0.147 (n=406)

  - _Acción_: SKIP cuando `py_entrada` > 0.6
  - _Potencial_: sin este filtro IC_bueno=+0.036 (n=1053)

- **PATRÓN** `py_entrada` < `0.51` → IC=+0.133 (n=494)

  - _Acción_: Kelly boost +0.67€ cuando `py_entrada` < 0.51 (IC base=-0.015)

### LIQUIDACIONES_DEPTH_FASE0#DOGE#15min
- **FILTRO** `py_entrada` < `0.39` → IC=-0.141 (n=129)

  - _Acción_: SKIP cuando `py_entrada` < 0.39
  - _Potencial_: sin este filtro IC_bueno=-0.014 (n=615)

### LIQUIDACIONES_DEPTH_FASE0#DOGE#5min
- **FILTRO** `py_entrada` < `0.41` → IC=-0.134 (n=241)

  - _Acción_: SKIP cuando `py_entrada` < 0.41
  - _Potencial_: sin este filtro IC_bueno=-0.001 (n=493)

### LIQUIDACIONES_DEPTH_FASE0#ETH#5min
- **PATRÓN** `py_entrada` < `0.51` → IC=+0.124 (n=397)

  - _Acción_: Kelly boost +0.62€ cuando `py_entrada` < 0.51 (IC base=-0.026)

### LIQUIDACIONES_DEPTH_FASE0#SOL#15min
- **FILTRO** `py_entrada` < `0.4` → IC=-0.132 (n=419)

  - _Acción_: SKIP cuando `py_entrada` < 0.4
  - _Potencial_: sin este filtro IC_bueno=+0.011 (n=875)

### LIQUIDACIONES_DEPTH_FASE0#SOL#5min
- **FILTRO** `py_entrada` < `0.43` → IC=-0.124 (n=710)

  - _Acción_: SKIP cuando `py_entrada` < 0.43
  - _Potencial_: sin este filtro IC_bueno=+0.035 (n=720)

### LIQUIDACIONES_DEPTH_FASE0#XRP#15min
- **FILTRO** `py_entrada` < `0.43` → IC=-0.125 (n=667)

  - _Acción_: SKIP cuando `py_entrada` < 0.43
  - _Potencial_: sin este filtro IC_bueno=+0.026 (n=697)

### LIQUIDACIONES_DEPTH_FASE0#XRP#5min
- **FILTRO** `py_entrada` < `0.41` → IC=-0.163 (n=508)

  - _Acción_: SKIP cuando `py_entrada` < 0.41
  - _Potencial_: sin este filtro IC_bueno=-0.019 (n=1035)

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

### MOMENTUM_IBS_15M_BALLENA#ETH#15min
- **FILTRO** `py_entrada` > `0.575` → IC=-0.180 (n=1498)

  - _Acción_: SKIP cuando `py_entrada` > 0.575
  - _Potencial_: sin este filtro IC_bueno=-0.007 (n=4583)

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
  - _Potencial_: sin este filtro IC_bueno=-0.013 (n=3683)

- **FILTRO** `py_entrada` < `0.505` → IC=-0.239 (n=21)

  - _Acción_: SKIP cuando `py_entrada` < 0.505
  - _Potencial_: sin este filtro IC_bueno=-0.047 (n=4635)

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

- **FILTRO** `libro_liquidez` < `3613.7014` → IC=-0.152 (n=110)

  - _Acción_: SKIP cuando `libro_liquidez` < 3613.7014
  - _Potencial_: sin este filtro IC_bueno=-0.088 (n=224)

- **FILTRO** `hora_utc` < `7.0` → IC=-0.204 (n=113)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 7.0
  - _Potencial_: sin este filtro IC_bueno=-0.091 (n=389)

- **FILTRO** `drift_20min_pct` |x|> `0.1997` → IC=-0.130 (n=125)

  - _Acción_: SKIP cuando `drift_20min_pct` |x|> 0.1997
  - _Potencial_: sin este filtro IC_bueno=-0.112 (n=377)

- **FILTRO** `libro_liquidez` < `3279.8669` → IC=-0.177 (n=165)

  - _Acción_: SKIP cuando `libro_liquidez` < 3279.8669
  - _Potencial_: sin este filtro IC_bueno=-0.087 (n=337)

### MOMENTUM_IBS_15M_FADE#SOL#15min
- **FILTRO** `ballena_activa_n` > `6.0` → IC=-0.177 (n=339)

  - _Acción_: SKIP cuando `ballena_activa_n` > 6.0
  - _Potencial_: sin este filtro IC_bueno=-0.007 (n=668)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.192 (n=24)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.061 (n=983)

- **FILTRO** `ibs_20min` > `0.8413` → IC=-0.122 (n=693)

  - _Acción_: SKIP cuando `ibs_20min` > 0.8413
  - _Potencial_: sin este filtro IC_bueno=+0.001 (n=695)

- **FILTRO** `ballena_activa_n` > `28.0` → IC=-0.185 (n=335)

  - _Acción_: SKIP cuando `ballena_activa_n` > 28.0
  - _Potencial_: sin este filtro IC_bueno=-0.019 (n=1044)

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
- **FILTRO** `libro_spread` > `0.01` → IC=-0.324 (n=15)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.040 (n=1363)

- **FILTRO** `py_entrada` > `0.54` → IC=-0.143 (n=239)

  - _Acción_: SKIP cuando `py_entrada` > 0.54
  - _Potencial_: sin este filtro IC_bueno=-0.024 (n=727)

### MOMENTUM_IBS_5M_FADE#ETH#5min
- **FILTRO** `py_entrada` < `0.505` → IC=-0.129 (n=33)

  - _Acción_: SKIP cuando `py_entrada` < 0.505
  - _Potencial_: sin este filtro IC_bueno=-0.001 (n=1458)

- **FILTRO** `py_entrada` > `0.56` → IC=-0.152 (n=303)

  - _Acción_: SKIP cuando `py_entrada` > 0.56
  - _Potencial_: sin este filtro IC_bueno=-0.013 (n=912)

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
  - _Potencial_: sin este filtro IC_bueno=-0.019 (n=609)

- **FILTRO** `ballena_activa_n` > `8.0` → IC=-0.165 (n=264)

  - _Acción_: SKIP cuando `ballena_activa_n` > 8.0
  - _Potencial_: sin este filtro IC_bueno=-0.015 (n=516)

- **FILTRO** `libro_liquidez` < `3319.6727` → IC=-0.147 (n=202)

  - _Acción_: SKIP cuando `libro_liquidez` < 3319.6727
  - _Potencial_: sin este filtro IC_bueno=-0.040 (n=606)

### MOMENTUM_IBS_5M_FADE#XRP#5min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.121 (n=56)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.028 (n=581)

### ORDER_FLOW_5M
- **PATRÓN** `delta_ratio` |x|> `0.4305` → IC=+0.139 (n=821)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +0.70€ cuando `delta_ratio` |x|> 0.4305 (IC base=+0.121)

- **PATRÓN** `hora_utc` < `4.0` → IC=+0.130 (n=650)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.65€ cuando `hora_utc` < 4.0 (IC base=+0.121)

- **PATRÓN** `total_vol_5m` < `463.855` → IC=+0.160 (n=601)

  - _Acción_: Kelly boost +0.80€ cuando `total_vol_5m` < 463.855 (IC base=+0.121)

- **PATRÓN** `libro_liquidez` > `4274.0633` → IC=+0.125 (n=601)

  - _Acción_: Kelly boost +0.63€ cuando `libro_liquidez` > 4274.0633 (IC base=+0.121)

### ORDER_FLOW_5M#BNB#5min
- **PATRÓN** `hora_utc` > `14.0` → IC=+0.179 (n=207)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.90€ cuando `hora_utc` > 14.0 (IC base=+0.138)

- **PATRÓN** `total_vol_5m` < `287.685` → IC=+0.169 (n=276)

  - _Acción_: Kelly boost +0.85€ cuando `total_vol_5m` < 287.685 (IC base=+0.138)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.145 (n=367)

  - _Acción_: Kelly boost +0.72€ cuando `libro_spread` < 0.04 (IC base=+0.138)

### ORDER_FLOW_5M#DOGE#5min
- **PATRÓN** `delta_ratio` |x|> `0.4373` → IC=+0.143 (n=127)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +0.72€ cuando `delta_ratio` |x|> 0.4373 (IC base=+0.117)

- **PATRÓN** `hora_utc` < `4.0` → IC=+0.156 (n=155)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.78€ cuando `hora_utc` < 4.0 (IC base=+0.117)

### ORDER_FLOW_5M#ETH#5min
- **PATRÓN** `delta_ratio` |x|> `0.4156` → IC=+0.162 (n=217)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +0.81€ cuando `delta_ratio` |x|> 0.4156 (IC base=+0.126)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.181 (n=111)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 15.0 (IC base=+0.126)

- **PATRÓN** `total_vol_5m` < `708.8777` → IC=+0.168 (n=287)

  - _Acción_: Kelly boost +0.84€ cuando `total_vol_5m` < 708.8777 (IC base=+0.126)

- **PATRÓN** `ballena_activa_n` < `59.0` → IC=+0.186 (n=116)

  - _Acción_: Kelly boost +0.93€ cuando `ballena_activa_n` < 59.0 (IC base=+0.126)

### ORDER_FLOW_5M#SOL#5min
- **PATRÓN** `delta_ratio` |x|> `0.4312` → IC=+0.213 (n=141)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio` |x|> 0.4312 (IC base=+0.136)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.143 (n=110)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.71€ cuando `hora_utc` > 17.0 (IC base=+0.136)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.153 (n=211)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.76€ cuando `hora_utc` < 11.0 (IC base=+0.136)

- **PATRÓN** `total_vol_5m` < `4761.643` → IC=+0.183 (n=206)

  - _Acción_: Kelly boost +0.91€ cuando `total_vol_5m` < 4761.643 (IC base=+0.136)

- **PATRÓN** `libro_liquidez` > `3878.7027` → IC=+0.138 (n=205)

  - _Acción_: Kelly boost +0.69€ cuando `libro_liquidez` > 3878.7027 (IC base=+0.136)

### ORDER_FLOW_5M#XRP#5min
- **PATRÓN** `libro_spread` < `0.01` → IC=+0.130 (n=225)

  - _Acción_: Kelly boost +0.65€ cuando `libro_spread` < 0.01 (IC base=+0.087)

### PRICE_TARGET_GBM
- **FILTRO** `pct_vs_K` |x|> `4.3182` → IC=-0.210 (n=143)

  - _Acción_: SKIP cuando `pct_vs_K` |x|> 4.3182
  - _Potencial_: sin este filtro IC_bueno=+0.017 (n=145)

- **FILTRO** `sigma_h` > `0.0106` → IC=-0.176 (n=285)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0106
  - _Potencial_: sin este filtro IC_bueno=+0.015 (n=856)

- **PATRÓN** `sigma_h` < `0.0044` → IC=+0.174 (n=286)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.87€ cuando `sigma_h` < 0.0044 (IC base=-0.033)

### PRICE_TARGET_GBM#ETH#atexpiry
- **FILTRO** `sigma_h` > `0.0079` → IC=-0.152 (n=116)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0079
  - _Potencial_: sin este filtro IC_bueno=+0.088 (n=226)

- **PATRÓN** `sigma_h` < `0.0049` → IC=+0.284 (n=86)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0049 (IC base=+0.006)

- **PATRÓN** `pct_vs_K` |x|≤ `2.1117` → IC=+0.230 (n=113)

  - _Acción_: Kelly boost +1.00€ cuando `pct_vs_K` |x|≤ 2.1117 (IC base=+0.006)

### PRICE_TARGET_GBM#ETH#reach
- **FILTRO** `pct_vs_K` |x|> `2.3656` → IC=-0.199 (n=71)

  - _Acción_: SKIP cuando `pct_vs_K` |x|> 2.3656
  - _Potencial_: sin este filtro IC_bueno=+0.095 (n=35)

### PRICE_TARGET_GBM#SOL#atexpiry
- **FILTRO** `sigma_h` > `0.0141` → IC=-0.210 (n=74)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0141
  - _Potencial_: sin este filtro IC_bueno=-0.017 (n=145)

- **FILTRO** `T_h` < `66.2576` → IC=-0.179 (n=54)

  - _Acción_: SKIP cuando `T_h` < 66.2576
  - _Potencial_: sin este filtro IC_bueno=-0.051 (n=165)

### PRICE_TARGET_GBM_FADE
- **FILTRO** `sigma_h` > `0.0068` → IC=-0.275 (n=639)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0068
  - _Potencial_: sin este filtro IC_bueno=-0.217 (n=316)

- **FILTRO** `sigma_h` < `0.0068` → IC=-0.177 (n=305)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0068
  - _Potencial_: sin este filtro IC_bueno=-0.089 (n=621)

### PRICE_TARGET_GBM_FADE#BTC#atexpiry
- **FILTRO** `sigma_h` > `0.007` → IC=-0.245 (n=155)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.007
  - _Potencial_: sin este filtro IC_bueno=-0.223 (n=157)

- **FILTRO** `T_h` > `48.8172` → IC=-0.257 (n=233)

  - _Acción_: SKIP cuando `T_h` > 48.8172
  - _Potencial_: sin este filtro IC_bueno=-0.167 (n=79)

- **FILTRO** `sigma_h` < `0.0071` → IC=-0.180 (n=170)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0071
  - _Potencial_: sin este filtro IC_bueno=-0.049 (n=171)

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
- **FILTRO** `sigma_h` > `0.0069` → IC=-0.327 (n=183)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0069
  - _Potencial_: sin este filtro IC_bueno=-0.287 (n=92)

- **FILTRO** `T_h` > `135.7558` → IC=-0.343 (n=68)

  - _Acción_: SKIP cuando `T_h` > 135.7558
  - _Potencial_: sin este filtro IC_bueno=-0.304 (n=207)

- **FILTRO** `sigma_h` < `0.0065` → IC=-0.145 (n=91)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0065
  - _Potencial_: sin este filtro IC_bueno=-0.061 (n=185)

- **PATRÓN** `pct_vs_K` |x|≤ `1.9861` → IC=+0.174 (n=139)

  - _Acción_: Kelly boost +0.87€ cuando `pct_vs_K` |x|≤ 1.9861 (IC base=-0.090)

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
- **FILTRO** `sigma_h` > `0.0147` → IC=-0.238 (n=63)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0147
  - _Potencial_: sin este filtro IC_bueno=-0.219 (n=190)

- **FILTRO** `T_h` > `61.2181` → IC=-0.238 (n=189)

  - _Acción_: SKIP cuando `T_h` > 61.2181
  - _Potencial_: sin este filtro IC_bueno=-0.182 (n=64)

- **FILTRO** `sigma_h` > `0.0139` → IC=-0.314 (n=68)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0139
  - _Potencial_: sin este filtro IC_bueno=-0.059 (n=134)

- **FILTRO** `sigma_h` < `0.0104` → IC=-0.269 (n=50)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0104
  - _Potencial_: sin este filtro IC_bueno=-0.104 (n=152)

### RESOLUTION_SNIPER
- **PATRÓN** `edge` > `0.106` → IC=+0.453 (n=126)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.106 (IC base=+0.334)

- **PATRÓN** `sigma_h` < `0.0148` → IC=+0.353 (n=141)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0148 (IC base=+0.334)

- **PATRÓN** `sigma_h` > `0.0114` → IC=+0.375 (n=94)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0114 (IC base=+0.334)

- **PATRÓN** `T_h` < `0.3439` → IC=+0.398 (n=47)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.3439 (IC base=+0.334)

- **PATRÓN** `T_h` > `0.4216` → IC=+0.345 (n=127)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 0.4216 (IC base=+0.334)

- **PATRÓN** `dist_50` > `0.4666` → IC=+0.485 (n=64)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.4666 (IC base=+0.334)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.347 (n=155)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.334)

- **PATRÓN** `edge` > `0.099` → IC=+0.424 (n=314)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.099 (IC base=+0.390)

- **PATRÓN** `sigma_h` < `0.0138` → IC=+0.392 (n=314)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0138 (IC base=+0.390)

- **PATRÓN** `sigma_h` > `0.0085` → IC=+0.405 (n=282)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0085 (IC base=+0.390)

- **PATRÓN** `T_h` < `0.7218` → IC=+0.421 (n=138)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.7218 (IC base=+0.390)

- **PATRÓN** `dist_50` > `0.3641` → IC=+0.440 (n=314)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.3641 (IC base=+0.390)

- **PATRÓN** `hora_utc` < `3.0` → IC=+0.473 (n=148)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 3.0 (IC base=+0.390)

### RESOLUTION_SNIPER#BTC#sniper
- **PATRÓN** `edge` > `0.0972` → IC=+0.278 (n=79)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.0972 (IC base=+0.210)

- **PATRÓN** `sigma_h` < `0.0069` → IC=+0.284 (n=35)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0069 (IC base=+0.210)

- **PATRÓN** `sigma_h` > `0.0126` → IC=+0.259 (n=27)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0126 (IC base=+0.210)

- **PATRÓN** `T_h` < `0.7026` → IC=+0.259 (n=27)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.7026 (IC base=+0.210)

- **PATRÓN** `T_h` > `1.4441` → IC=+0.245 (n=53)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 1.4441 (IC base=+0.210)

- **PATRÓN** `dist_50` > `0.3487` → IC=+0.281 (n=71)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.3487 (IC base=+0.210)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.240 (n=75)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.210)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.243 (n=72)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.210)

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

- **PATRÓN** `edge` > `0.0997` → IC=+0.469 (n=63)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.0997 (IC base=+0.410)

- **PATRÓN** `sigma_h` < `0.0106` → IC=+0.418 (n=71)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0106 (IC base=+0.410)

- **PATRÓN** `T_h` < `1.178` → IC=+0.445 (n=71)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 1.178 (IC base=+0.410)

- **PATRÓN** `dist_50` > `0.4084` → IC=+0.485 (n=63)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.4084 (IC base=+0.410)

- **PATRÓN** `hora_utc` < `3.0` → IC=+0.444 (n=34)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 3.0 (IC base=+0.410)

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

- **PATRÓN** `dist_50` > `0.4467` → IC=+0.482 (n=55)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.4467 (IC base=+0.420)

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
  - _Potencial_: sin este filtro IC_bueno=+0.024 (n=521)

- **FILTRO** `py_entrada` < `0.495` → IC=-0.180 (n=23)

  - _Acción_: SKIP cuando `py_entrada` < 0.495
  - _Potencial_: sin este filtro IC_bueno=+0.077 (n=559)

- **PATRÓN** `streak_estiramiento` < `0.3813` → IC=+0.134 (n=173)

  - _Acción_: Kelly boost +0.67€ cuando `streak_estiramiento` < 0.3813 (IC base=+0.019)

- **PATRÓN** `streak_estiramiento` < `0.5614` → IC=+0.183 (n=260)

  - _Acción_: Kelly boost +0.92€ cuando `streak_estiramiento` < 0.5614 (IC base=+0.067)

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
- **FILTRO** `libro_spread` > `0.01` → IC=-0.206 (n=15)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.125 (n=30)

- **FILTRO** `py_entrada` > `0.495` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `py_entrada` > 0.495
  - _Potencial_: sin este filtro IC_bueno=+0.190 (n=27)

- **PATRÓN** `py_entrada` < `0.495` → IC=+0.190 (n=27)

  - _Acción_: Kelly boost +0.95€ cuando `py_entrada` < 0.495 (IC base=+0.068)

- **PATRÓN** `libro_liquidez` > `2474.7486` → IC=+0.196 (n=21)

  - _Acción_: Kelly boost +0.98€ cuando `libro_liquidez` > 2474.7486 (IC base=+0.068)

### STREAK_FADE_15M#XRP#15min
- **PATRÓN** `streak_estiramiento` < `0.293` → IC=+0.146 (n=94)

  - _Acción_: Kelly boost +0.73€ cuando `streak_estiramiento` < 0.293 (IC base=+0.031)

- **PATRÓN** `streak_estiramiento` < `0.3915` → IC=+0.203 (n=136)

  - _Acción_: Kelly boost +1.00€ cuando `streak_estiramiento` < 0.3915 (IC base=+0.089)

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
  - _Potencial_: sin este filtro IC_bueno=-0.052 (n=65)

- **FILTRO** `py_entrada` > `0.515` → IC=-0.167 (n=19)

  - _Acción_: SKIP cuando `py_entrada` > 0.515
  - _Potencial_: sin este filtro IC_bueno=-0.070 (n=77)

- **FILTRO** `streak_len` > `3.0` → IC=-0.222 (n=16)

  - _Acción_: SKIP cuando `streak_len` > 3.0
  - _Potencial_: sin este filtro IC_bueno=-0.061 (n=80)

### STREAK_FADE_5M#XRP#5min
- **FILTRO** `libro_spread` > `0.02` → IC=-0.152 (n=21)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=-0.042 (n=826)

- **FILTRO** `libro_spread` > `0.03` → IC=-0.122 (n=35)

  - _Acción_: SKIP cuando `libro_spread` > 0.03
  - _Potencial_: sin este filtro IC_bueno=+0.014 (n=881)

### STREAK_FADE_60M
- **FILTRO** `py_entrada` < `0.515` → IC=-0.214 (n=19)

  - _Acción_: SKIP cuando `py_entrada` < 0.515
  - _Potencial_: sin este filtro IC_bueno=+0.133 (n=47)

- **PATRÓN** `py_entrada` > `0.515` → IC=+0.133 (n=47)

  - _Acción_: Kelly boost +0.66€ cuando `py_entrada` > 0.515 (IC base=+0.029)

- **PATRÓN** `streak_estiramiento` < `0.5044` → IC=+0.219 (n=30)

  - _Acción_: Kelly boost +1.00€ cuando `streak_estiramiento` < 0.5044 (IC base=+0.012)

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

- **PATRÓN** `streak_estiramiento` < `0.6279` → IC=+0.250 (n=22)

  - _Acción_: Kelly boost +1.00€ cuando `streak_estiramiento` < 0.6279 (IC base=+0.029)

### STREAK_MOM_5M#ETH#5min
- **FILTRO** `streak_len` > `3.0` → IC=-0.155 (n=27)

  - _Acción_: SKIP cuando `streak_len` > 3.0
  - _Potencial_: sin este filtro IC_bueno=+0.018 (n=1143)

### STREAK_MOM_5M#SOL#5min
- **FILTRO** `py_entrada` < `0.5` → IC=-0.128 (n=41)

  - _Acción_: SKIP cuando `py_entrada` < 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.005 (n=1396)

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
  - _Potencial_: sin este filtro IC_bueno=+0.015 (n=3578)

### UPDOWN_GBM#15min
- **PATRÓN** `sigma_h` < `0.0059` → IC=+0.184 (n=2340)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.92€ cuando `sigma_h` < 0.0059 (IC base=+0.130)

- **PATRÓN** `drift_60min` |x|≤ `0.2339` → IC=+0.156 (n=7021)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.78€ cuando `drift_60min` |x|≤ 0.2339 (IC base=+0.130)

- **PATRÓN** `drift_15min` |x|≤ `1.1234` → IC=+0.131 (n=7018)

  - _Acción_: Kelly boost +0.65€ cuando `drift_15min` |x|≤ 1.1234 (IC base=+0.130)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0645` → IC=+0.131 (n=7017)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.65€ cuando `delta_ratio_macro` |x|> 0.0645 (IC base=+0.130)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.0986` → IC=+0.140 (n=2220)

  - _Acción_: Kelly boost +0.70€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.0986 (IC base=+0.130)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.140 (n=6502)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.70€ cuando `hora_utc` > 6.0 (IC base=+0.130)

- **PATRÓN** `ibs_15` > `0.55` → IC=+0.204 (n=6274)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.55 (IC base=+0.130)

- **PATRÓN** `sigma_ewma_delta_pct` > `18.957` → IC=+0.221 (n=1308)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 18.957 (IC base=+0.130)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.152 (n=3632)

  - _Acción_: Kelly boost +0.76€ cuando `libro_spread` < 0.01 (IC base=+0.130)

- **PATRÓN** `libro_liquidez` > `4334.3972` → IC=+0.171 (n=2340)

  - _Acción_: Kelly boost +0.86€ cuando `libro_liquidez` > 4334.3972 (IC base=+0.130)

### UPDOWN_GBM#60min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.222 (n=16)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.017 (n=2787)

### UPDOWN_GBM#BTC#15min
- **PATRÓN** `sigma_h` < `0.0032` → IC=+0.251 (n=319)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0032 (IC base=+0.207)

- **PATRÓN** `drift_60min` |x|≤ `0.0769` → IC=+0.242 (n=421)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0769 (IC base=+0.207)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2621` → IC=+0.226 (n=319)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2621 (IC base=+0.207)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.2191` → IC=+0.215 (n=581)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.2191 (IC base=+0.207)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.229 (n=884)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.207)

- **PATRÓN** `ibs_15` > `0.702` → IC=+0.271 (n=956)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.702 (IC base=+0.207)

- **PATRÓN** `dist_vwap_pct` > `0.4159` → IC=+0.225 (n=267)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.4159 (IC base=+0.207)

- **PATRÓN** `dist_vwap_pct` < `0.5753` → IC=+0.210 (n=1079)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5753 (IC base=+0.207)

- **PATRÓN** `sigma_ewma_delta_pct` > `17.959` → IC=+0.288 (n=295)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 17.959 (IC base=+0.207)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.209 (n=1239)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.207)

- **PATRÓN** `libro_liquidez` > `11807.429` → IC=+0.218 (n=637)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 11807.429 (IC base=+0.207)

### UPDOWN_GBM#ETH#15min
- **PATRÓN** `sigma_h` < `0.0068` → IC=+0.146 (n=1078)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.73€ cuando `sigma_h` < 0.0068 (IC base=+0.131)

- **PATRÓN** `drift_60min` |x|≤ `0.0668` → IC=+0.149 (n=540)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.75€ cuando `drift_60min` |x|≤ 0.0668 (IC base=+0.131)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0818` → IC=+0.140 (n=1094)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.70€ cuando `delta_ratio_macro` |x|> 0.0818 (IC base=+0.131)

- **PATRÓN** `hora_utc` > `16.0` → IC=+0.146 (n=490)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.73€ cuando `hora_utc` > 16.0 (IC base=+0.131)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.131 (n=584)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.66€ cuando `hora_utc` < 6.0 (IC base=+0.131)

- **PATRÓN** `ibs_15` > `0.4733` → IC=+0.217 (n=1224)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.4733 (IC base=+0.131)

- **PATRÓN** `dist_vwap_pct` > `0.1264` → IC=+0.143 (n=755)

  - _Acción_: Kelly boost +0.72€ cuando `dist_vwap_pct` > 0.1264 (IC base=+0.131)

- **PATRÓN** `dist_vwap_pct` < `0.4735` → IC=+0.132 (n=1293)

  - _Acción_: Kelly boost +0.66€ cuando `dist_vwap_pct` < 0.4735 (IC base=+0.131)

- **PATRÓN** `sigma_ewma_delta_pct` > `21.949` → IC=+0.276 (n=208)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 21.949 (IC base=+0.131)

- **PATRÓN** `libro_liquidez` > `6107.0908` → IC=+0.173 (n=555)

  - _Acción_: Kelly boost +0.87€ cuando `libro_liquidez` > 6107.0908 (IC base=+0.131)

### UPDOWN_GBM#SOL#15min
- **PATRÓN** `ibs_15` > `0.8333` → IC=+0.142 (n=736)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +0.71€ cuando `ibs_15` > 0.8333 (IC base=+0.045)

### UPDOWN_GBM#XRP#15min
- **PATRÓN** `sigma_h` > `0.0116` → IC=+0.141 (n=1748)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.71€ cuando `sigma_h` > 0.0116 (IC base=+0.133)

- **PATRÓN** `drift_60min` |x|≤ `0.24` → IC=+0.169 (n=1751)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.85€ cuando `drift_60min` |x|≤ 0.24 (IC base=+0.133)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0585` → IC=+0.134 (n=1748)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.67€ cuando `delta_ratio_macro` |x|> 0.0585 (IC base=+0.133)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.0929` → IC=+0.180 (n=548)

  - _Acción_: Kelly boost +0.90€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.0929 (IC base=+0.133)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.137 (n=1598)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.68€ cuando `hora_utc` > 6.0 (IC base=+0.133)

- **PATRÓN** `hora_utc` < `14.0` → IC=+0.138 (n=1538)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.69€ cuando `hora_utc` < 14.0 (IC base=+0.133)

- **PATRÓN** `ibs_15` > `0.6923` → IC=+0.229 (n=1168)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.6923 (IC base=+0.133)

- **PATRÓN** `dist_vwap_pct` > `0.2145` → IC=+0.137 (n=804)

  - _Acción_: Kelly boost +0.68€ cuando `dist_vwap_pct` > 0.2145 (IC base=+0.133)

- **PATRÓN** `dist_vwap_pct` < `0.1486` → IC=+0.132 (n=1410)

  - _Acción_: Kelly boost +0.66€ cuando `dist_vwap_pct` < 0.1486 (IC base=+0.133)

- **PATRÓN** `sigma_ewma_delta_pct` > `16.799` → IC=+0.179 (n=403)

  - _Acción_: Kelly boost +0.90€ cuando `sigma_ewma_delta_pct` > 16.799 (IC base=+0.133)

- **PATRÓN** `libro_liquidez` > `2949.9633` → IC=+0.169 (n=793)

  - _Acción_: Kelly boost +0.85€ cuando `libro_liquidez` > 2949.9633 (IC base=+0.133)

### UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD
- **PATRÓN** `sigma_h` > `0.0058` → IC=+0.377 (n=397)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0058 (IC base=+0.361)

- **PATRÓN** `drift_60min` |x|≤ `0.151` → IC=+0.362 (n=771)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.151 (IC base=+0.361)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1417` → IC=+0.375 (n=583)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.1417 (IC base=+0.361)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.369 (n=919)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 4.0 (IC base=+0.361)

- **PATRÓN** `ibs_15` > `0.7856` → IC=+0.390 (n=876)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.7856 (IC base=+0.361)

- **PATRÓN** `dist_vwap_pct` > `0.1579` → IC=+0.373 (n=519)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1579 (IC base=+0.361)

- **PATRÓN** `dist_vwap_pct` < `0.5796` → IC=+0.362 (n=987)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5796 (IC base=+0.361)

- **PATRÓN** `sigma_ewma_delta_pct` > `18.766` → IC=+0.383 (n=281)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 18.766 (IC base=+0.361)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.362 (n=1060)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.361)

- **PATRÓN** `libro_liquidez` > `9881.1452` → IC=+0.370 (n=397)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 9881.1452 (IC base=+0.361)

### UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min
- **PATRÓN** `sigma_h` < `0.0028` → IC=+0.361 (n=142)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0028 (IC base=+0.359)

- **PATRÓN** `sigma_h` > `0.005` → IC=+0.381 (n=192)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.005 (IC base=+0.359)

- **PATRÓN** `drift_60min` |x|≤ `0.1547` → IC=+0.367 (n=373)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1547 (IC base=+0.359)

- **PATRÓN** `drift_15min` |x|≤ `0.4202` → IC=+0.368 (n=187)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 0.4202 (IC base=+0.359)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2137` → IC=+0.371 (n=192)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2137 (IC base=+0.359)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.375 (n=389)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.359)

- **PATRÓN** `ibs_15` > `0.8036` → IC=+0.378 (n=423)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8036 (IC base=+0.359)

- **PATRÓN** `dist_vwap_pct` > `0.2607` → IC=+0.387 (n=192)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2607 (IC base=+0.359)

- **PATRÓN** `dist_vwap_pct` < `0.5153` → IC=+0.358 (n=477)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5153 (IC base=+0.359)

- **PATRÓN** `sigma_ewma_delta_pct` > `13.404` → IC=+0.378 (n=186)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 13.404 (IC base=+0.359)

- **PATRÓN** `libro_liquidez` > `9681.5596` → IC=+0.376 (n=378)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 9681.5596 (IC base=+0.359)

- **PATRÓN** `ballena_activa_n` < `474.0` → IC=+0.383 (n=330)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 474.0 (IC base=+0.359)

### UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min
- **PATRÓN** `sigma_h` < `0.007` → IC=+0.364 (n=453)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.007 (IC base=+0.361)

- **PATRÓN** `sigma_h` > `0.0055` → IC=+0.375 (n=302)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0055 (IC base=+0.361)

- **PATRÓN** `drift_60min` |x|≤ `0.1058` → IC=+0.362 (n=302)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1058 (IC base=+0.361)

- **PATRÓN** `delta_ratio_macro` |x|> `0.125` → IC=+0.382 (n=302)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.125 (IC base=+0.361)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1013` → IC=+0.374 (n=141)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1013 (IC base=+0.361)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.370 (n=482)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 4.0 (IC base=+0.361)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.368 (n=211)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.361)

- **PATRÓN** `ibs_15` > `0.7537` → IC=+0.399 (n=453)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.7537 (IC base=+0.361)

- **PATRÓN** `dist_vwap_pct` > `0.4673` → IC=+0.371 (n=130)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.4673 (IC base=+0.361)

- **PATRÓN** `dist_vwap_pct` < `0.6782` → IC=+0.363 (n=515)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.6782 (IC base=+0.361)

- **PATRÓN** `sigma_ewma_delta_pct` > `21.854` → IC=+0.387 (n=104)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 21.854 (IC base=+0.361)

- **PATRÓN** `sigma_ewma_delta_pct` < `13.587` → IC=+0.364 (n=416)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 13.587 (IC base=+0.361)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.363 (n=508)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.361)

- **PATRÓN** `libro_liquidez` > `3754.9604` → IC=+0.362 (n=302)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3754.9604 (IC base=+0.361)

### UPDOWN_GBM_15M_TARDIO
- **FILTRO** `sigma_h` > `0.008` → IC=-0.204 (n=3212)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.008
  - _Potencial_: sin este filtro IC_bueno=+0.030 (n=3215)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.220 (n=2879)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.021 (n=3548)

- **FILTRO** `libro_liquidez` < `4438.7632` → IC=-0.174 (n=4241)

  - _Acción_: SKIP cuando `libro_liquidez` < 4438.7632
  - _Potencial_: sin este filtro IC_bueno=+0.082 (n=2186)

- **PATRÓN** `ibs_15` > `0.6306` → IC=+0.276 (n=1408)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.6306 (IC base=-0.087)

- **PATRÓN** `dist_vwap_pct` > `0.117` → IC=+0.206 (n=832)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.117 (IC base=-0.087)

- **PATRÓN** `dist_vwap_pct` < `0.6103` → IC=+0.200 (n=1496)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.6103 (IC base=-0.087)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2276` → IC=+0.269 (n=2142)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2276 (IC base=+0.001)

- **PATRÓN** `ibs_15` < `0.3781` → IC=+0.282 (n=6424)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.3781 (IC base=+0.001)

- **PATRÓN** `dist_vwap_pct` > `0.7093` → IC=+0.265 (n=932)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7093 (IC base=+0.001)

- **PATRÓN** `ballena_activa_n` < `29.0` → IC=+0.251 (n=4281)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 29.0 (IC base=+0.001)

### UPDOWN_GBM_15M_TARDIO#BTC#15min
- **FILTRO** `pct_spot_vs_ref` |x|> `0.0343` → IC=-0.215 (n=3281)
  - _Por qué funciona_: precio spot lejos de la referencia → señal GBM sobreextiende; riesgo de reversión
  - _Acción_: SKIP cuando `pct_spot_vs_ref` |x|> 0.0343
  - _Potencial_: sin este filtro IC_bueno=-0.075 (n=1101)

- **FILTRO** `sigma_ewma_delta_pct` > `22.158` → IC=-0.236 (n=609)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 22.158
  - _Potencial_: sin este filtro IC_bueno=-0.170 (n=3773)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1422` → IC=+0.277 (n=222)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1422 (IC base=+0.067)

- **PATRÓN** `ibs_15` > `0.7503` → IC=+0.309 (n=516)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.7503 (IC base=+0.067)

- **PATRÓN** `dist_vwap_pct` > `0.1068` → IC=+0.279 (n=337)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1068 (IC base=+0.067)

- **PATRÓN** `dist_vwap_pct` < `0.5665` → IC=+0.286 (n=577)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5665 (IC base=+0.067)

- **PATRÓN** `sigma_ewma_delta_pct` > `21.44` → IC=+0.129 (n=257)

  - _Acción_: Kelly boost +0.65€ cuando `sigma_ewma_delta_pct` > 21.44 (IC base=+0.067)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0659` → IC=+0.217 (n=90)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.0659 (IC base=-0.179)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1404` → IC=+0.281 (n=39)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1404 (IC base=-0.179)

- **PATRÓN** `ibs_15` < `0.6353` → IC=+0.283 (n=90)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.6353 (IC base=-0.179)

- **PATRÓN** `dist_vwap_pct` < `0.052` → IC=+0.260 (n=73)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.052 (IC base=-0.179)

- **PATRÓN** `ballena_activa_n` < `381.0` → IC=+0.293 (n=90)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 381.0 (IC base=-0.179)

### UPDOWN_GBM_15M_TARDIO#ETH#15min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.132 (n=17)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.155 (n=925)

- **PATRÓN** `sigma_h` < `0.0067` → IC=+0.162 (n=707)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.81€ cuando `sigma_h` < 0.0067 (IC base=+0.149)

- **PATRÓN** `sigma_h` > `0.0053` → IC=+0.151 (n=471)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.76€ cuando `sigma_h` > 0.0053 (IC base=+0.149)

- **PATRÓN** `drift_60min` |x|≤ `0.0718` → IC=+0.175 (n=312)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.88€ cuando `drift_60min` |x|≤ 0.0718 (IC base=+0.149)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.2962` → IC=+0.182 (n=561)

  - _Acción_: Kelly boost +0.91€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.2962 (IC base=+0.149)

- **PATRÓN** `hora_utc` > `11.0` → IC=+0.175 (n=505)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.87€ cuando `hora_utc` > 11.0 (IC base=+0.149)

- **PATRÓN** `ibs_15` > `0.563` → IC=+0.240 (n=707)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.563 (IC base=+0.149)

- **PATRÓN** `dist_vwap_pct` > `0.6745` → IC=+0.169 (n=140)

  - _Acción_: Kelly boost +0.85€ cuando `dist_vwap_pct` > 0.6745 (IC base=+0.149)

- **PATRÓN** `dist_vwap_pct` < `0.1598` → IC=+0.150 (n=541)

  - _Acción_: Kelly boost +0.75€ cuando `dist_vwap_pct` < 0.1598 (IC base=+0.149)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.577` → IC=+0.244 (n=131)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.577 (IC base=+0.149)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.155 (n=925)

  - _Acción_: Kelly boost +0.77€ cuando `libro_spread` < 0.01 (IC base=+0.149)

- **PATRÓN** `libro_liquidez` > `5252.8024` → IC=+0.172 (n=471)

  - _Acción_: Kelly boost +0.86€ cuando `libro_liquidez` > 5252.8024 (IC base=+0.149)

- **PATRÓN** `sigma_h` < `0.0055` → IC=+0.261 (n=1133)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0055 (IC base=+0.234)

- **PATRÓN** `drift_60min` |x|≤ `0.4834` → IC=+0.243 (n=2575)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.4834 (IC base=+0.234)

- **PATRÓN** `drift_15min` |x|≤ `0.8375` → IC=+0.248 (n=2266)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 0.8375 (IC base=+0.234)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1952` → IC=+0.258 (n=1169)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.1952 (IC base=+0.234)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.241 (n=953)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.234)

- **PATRÓN** `hora_utc` < `5.0` → IC=+0.237 (n=968)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 5.0 (IC base=+0.234)

- **PATRÓN** `ibs_15` < `0.196` → IC=+0.295 (n=1719)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.196 (IC base=+0.234)

- **PATRÓN** `dist_vwap_pct` > `0.2443` → IC=+0.250 (n=867)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2443 (IC base=+0.234)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.574` → IC=+0.240 (n=1108)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.574 (IC base=+0.234)

- **PATRÓN** `sigma_ewma_delta_pct` < `12.254` → IC=+0.237 (n=2702)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 12.254 (IC base=+0.234)

### UPDOWN_GBM_15M_TARDIO#SOL#15min
- **FILTRO** `pct_spot_vs_ref` |x|> `0.1562` → IC=-0.292 (n=526)
  - _Por qué funciona_: precio spot lejos de la referencia → señal GBM sobreextiende; riesgo de reversión
  - _Acción_: SKIP cuando `pct_spot_vs_ref` |x|> 0.1562
  - _Potencial_: sin este filtro IC_bueno=-0.163 (n=1025)

- **FILTRO** `drift_60min` |x|> `0.2008` → IC=-0.287 (n=387)
  - _Por qué funciona_: drift fuerte en 1h → el movimiento ya está priceado en Polymarket; edge agotado
  - _Acción_: SKIP cuando `drift_60min` |x|> 0.2008
  - _Potencial_: sin este filtro IC_bueno=-0.180 (n=1164)

- **FILTRO** `drift_15min` |x|> `1.0228` → IC=-0.305 (n=387)
  - _Por qué funciona_: drift fuerte en 15min → momentum reciente ya en el precio Polymarket
  - _Acción_: SKIP cuando `drift_15min` |x|> 1.0228
  - _Potencial_: sin este filtro IC_bueno=-0.174 (n=1164)

- **FILTRO** `sigma_ewma_delta_pct` > `6.094` → IC=-0.218 (n=335)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 6.094
  - _Potencial_: sin este filtro IC_bueno=-0.204 (n=1216)

- **FILTRO** `libro_spread` > `0.03` → IC=-0.277 (n=155)

  - _Acción_: SKIP cuando `libro_spread` > 0.03
  - _Potencial_: sin este filtro IC_bueno=-0.199 (n=1396)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1478` → IC=+0.188 (n=46)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.94€ cuando `delta_ratio_macro` |x|> 0.1478 (IC base=-0.207)

- **PATRÓN** `ibs_15` > `0.9231` → IC=+0.380 (n=23)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.9231 (IC base=-0.207)

- **PATRÓN** `dist_vwap_pct` < `0.4298` → IC=+0.158 (n=77)

  - _Acción_: Kelly boost +0.79€ cuando `dist_vwap_pct` < 0.4298 (IC base=-0.207)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2158` → IC=+0.255 (n=353)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2158 (IC base=-0.025)

- **PATRÓN** `ibs_15` < `0.38` → IC=+0.298 (n=1058)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.38 (IC base=-0.025)

- **PATRÓN** `dist_vwap_pct` < `0.2872` → IC=+0.258 (n=1015)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.2872 (IC base=-0.025)

### UPDOWN_GBM_15M_TARDIO#XRP#15min
- **FILTRO** `pct_spot_vs_ref` |x|> `0.1211` → IC=-0.275 (n=888)
  - _Por qué funciona_: precio spot lejos de la referencia → señal GBM sobreextiende; riesgo de reversión
  - _Acción_: SKIP cuando `pct_spot_vs_ref` |x|> 0.1211
  - _Potencial_: sin este filtro IC_bueno=-0.166 (n=890)

- **FILTRO** `drift_60min` |x|> `0.1268` → IC=-0.244 (n=603)
  - _Por qué funciona_: drift fuerte en 1h → el movimiento ya está priceado en Polymarket; edge agotado
  - _Acción_: SKIP cuando `drift_60min` |x|> 0.1268
  - _Potencial_: sin este filtro IC_bueno=-0.209 (n=1175)

- **FILTRO** `drift_15min` |x|> `1.2816` → IC=-0.280 (n=443)
  - _Por qué funciona_: drift fuerte en 15min → momentum reciente ya en el precio Polymarket
  - _Acción_: SKIP cuando `drift_15min` |x|> 1.2816
  - _Potencial_: sin este filtro IC_bueno=-0.201 (n=1335)

- **FILTRO** `libro_spread` > `0.04` → IC=-0.250 (n=26)

  - _Acción_: SKIP cuando `libro_spread` > 0.04
  - _Potencial_: sin este filtro IC_bueno=-0.220 (n=1752)

- **PATRÓN** `delta_ratio_macro` |x|> `0.132` → IC=+0.196 (n=21)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.98€ cuando `delta_ratio_macro` |x|> 0.132 (IC base=-0.221)

- **PATRÓN** `ibs_15` > `0.5856` → IC=+0.326 (n=21)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.5856 (IC base=-0.221)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0706` → IC=+0.280 (n=1302)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.0706 (IC base=-0.008)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.0935` → IC=+0.283 (n=482)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.0935 (IC base=-0.008)

- **PATRÓN** `ibs_15` < `0.3333` → IC=+0.294 (n=1462)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.3333 (IC base=-0.008)

- **PATRÓN** `dist_vwap_pct` > `1.0446` → IC=+0.324 (n=203)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.0446 (IC base=-0.008)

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
  - _Acción_: Kelly boost +0.79€ cuando `drift_60min` |x|≤ 0.0854 (IC base=+0.048)

- **PATRÓN** `dist_vwap_pct` > `0.1943` → IC=+0.131 (n=101)

  - _Acción_: Kelly boost +0.66€ cuando `dist_vwap_pct` > 0.1943 (IC base=+0.048)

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
  - _Acción_: Kelly boost +0.79€ cuando `drift_60min` |x|≤ 0.0854 (IC base=+0.048)

- **PATRÓN** `dist_vwap_pct` > `0.1943` → IC=+0.131 (n=101)

  - _Acción_: Kelly boost +0.66€ cuando `dist_vwap_pct` > 0.1943 (IC base=+0.048)

### UPDOWN_GBM_IBS_ALTO
- **PATRÓN** `sigma_h` < `0.0035` → IC=+0.295 (n=529)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0035 (IC base=+0.284)

- **PATRÓN** `sigma_h` > `0.0068` → IC=+0.295 (n=529)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0068 (IC base=+0.284)

- **PATRÓN** `drift_60min` |x|≤ `0.0714` → IC=+0.304 (n=698)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0714 (IC base=+0.284)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0665` → IC=+0.286 (n=1585)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.0665 (IC base=+0.284)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.2147` → IC=+0.286 (n=976)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.2147 (IC base=+0.284)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.298 (n=1442)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.284)

- **PATRÓN** `ibs_15` > `0.8357` → IC=+0.310 (n=1585)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8357 (IC base=+0.284)

- **PATRÓN** `dist_vwap_pct` > `0.2788` → IC=+0.311 (n=671)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2788 (IC base=+0.284)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.521` → IC=+0.378 (n=343)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.521 (IC base=+0.284)

- **PATRÓN** `libro_liquidez` > `12924.9386` → IC=+0.300 (n=529)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 12924.9386 (IC base=+0.284)

### UPDOWN_GBM_IBS_ALTO#BTC#15min
- **PATRÓN** `sigma_h` < `0.0031` → IC=+0.301 (n=280)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0031 (IC base=+0.276)

- **PATRÓN** `sigma_h` > `0.0061` → IC=+0.283 (n=279)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0061 (IC base=+0.276)

- **PATRÓN** `drift_60min` |x|≤ `0.0762` → IC=+0.290 (n=369)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0762 (IC base=+0.276)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2673` → IC=+0.280 (n=280)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2673 (IC base=+0.276)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.223` → IC=+0.285 (n=509)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.223 (IC base=+0.276)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.297 (n=772)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.276)

- **PATRÓN** `ibs_15` > `0.8536` → IC=+0.304 (n=748)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8536 (IC base=+0.276)

- **PATRÓN** `dist_vwap_pct` > `0.2631` → IC=+0.298 (n=350)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2631 (IC base=+0.276)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.43` → IC=+0.378 (n=195)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.43 (IC base=+0.276)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.277 (n=1083)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.276)

- **PATRÓN** `libro_liquidez` > `14276.8575` → IC=+0.314 (n=380)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 14276.8575 (IC base=+0.276)

### UPDOWN_GBM_IBS_ALTO#ETH#15min
- **PATRÓN** `sigma_h` < `0.0046` → IC=+0.298 (n=330)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0046 (IC base=+0.292)

- **PATRÓN** `sigma_h` > `0.0056` → IC=+0.300 (n=499)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0056 (IC base=+0.292)

- **PATRÓN** `drift_60min` |x|≤ `0.0504` → IC=+0.325 (n=250)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0504 (IC base=+0.292)

- **PATRÓN** `delta_ratio_macro` |x|> `0.087` → IC=+0.294 (n=668)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.087 (IC base=+0.292)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.101` → IC=+0.309 (n=234)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.101 (IC base=+0.292)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.299 (n=768)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 4.0 (IC base=+0.292)

- **PATRÓN** `ibs_15` > `0.845` → IC=+0.319 (n=748)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.845 (IC base=+0.292)

- **PATRÓN** `dist_vwap_pct` > `0.2924` → IC=+0.319 (n=324)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2924 (IC base=+0.292)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.577` → IC=+0.373 (n=148)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.577 (IC base=+0.292)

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

- **FILTRO** `drift_15min` |x|> `0.2372` → IC=-0.352 (n=25)
  - _Por qué funciona_: drift fuerte en 15min → momentum reciente ya en el precio Polymarket
  - _Acción_: SKIP cuando `drift_15min` |x|> 0.2372
  - _Potencial_: sin este filtro IC_bueno=-0.233 (n=13)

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

- **PATRÓN** `T_h` > `120.0264` → IC=+0.348 (n=3588)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 120.0264 (IC base=+0.327)

- **PATRÓN** `ratio` > `1.0005` → IC=+0.302 (n=1070)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` > 1.0005 (IC base=+0.327)

### WEEKLY_PRICE#BTC
- **PATRÓN** `ratio` < `0.9756` → IC=+0.190 (n=217)

  - _Acción_: Kelly boost +0.95€ cuando `ratio` < 0.9756 (IC base=+0.064)

- **PATRÓN** `T_h` > `111.89` → IC=+0.315 (n=1347)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 111.89 (IC base=+0.294)

- **PATRÓN** `ratio` > `1.0001` → IC=+0.285 (n=570)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` > 1.0001 (IC base=+0.294)

### WEEKLY_PRICE#ETH
- **PATRÓN** `ratio` < `0.9775` → IC=+0.361 (n=293)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` < 0.9775 (IC base=+0.185)

- **PATRÓN** `T_h` > `114.6313` → IC=+0.345 (n=1317)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 114.6313 (IC base=+0.312)

- **PATRÓN** `ratio` > `1.0221` → IC=+0.413 (n=332)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` > 1.0221 (IC base=+0.312)

### WEEKLY_PRICE#SOL
- **PATRÓN** `T_h` > `146.1003` → IC=+0.410 (n=310)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 146.1003 (IC base=+0.396)

## Estrategias nuevas sugeridas
_Derivadas de los patrones aprendidos:_

- **H-IBS-UPDOWN_GBM#15min**: dentro de BUY_YES, IBS > 0.55 sube el IC de +0.130 a +0.204 en UPDOWN_GBM#15min (n=6274). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM#BTC#15min**: dentro de BUY_YES, IBS > 0.702 sube el IC de +0.207 a +0.271 en UPDOWN_GBM#BTC#15min (n=956). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM#ETH#15min**: dentro de BUY_YES, IBS > 0.4733 sube el IC de +0.131 a +0.217 en UPDOWN_GBM#ETH#15min (n=1224). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM#XRP#15min**: dentro de BUY_YES, IBS > 0.6923 sube el IC de +0.133 a +0.229 en UPDOWN_GBM#XRP#15min (n=1168). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO**: dentro de BUY_YES, IBS > 0.6306 sube el IC de -0.087 a +0.276 en UPDOWN_GBM_15M_TARDIO (n=1408). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO**: dentro de BUY_NO, IBS < 0.3781 sube el IC de +0.001 a +0.282 en UPDOWN_GBM_15M_TARDIO (n=6424). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#BTC#15min**: dentro de BUY_YES, IBS > 0.7503 sube el IC de +0.067 a +0.309 en UPDOWN_GBM_15M_TARDIO#BTC#15min (n=516). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#BTC#15min**: dentro de BUY_NO, IBS < 0.6353 sube el IC de -0.179 a +0.283 en UPDOWN_GBM_15M_TARDIO#BTC#15min (n=90). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#ETH#15min**: dentro de BUY_YES, IBS > 0.563 sube el IC de +0.149 a +0.240 en UPDOWN_GBM_15M_TARDIO#ETH#15min (n=707). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#ETH#15min**: dentro de BUY_NO, IBS < 0.196 sube el IC de +0.234 a +0.295 en UPDOWN_GBM_15M_TARDIO#ETH#15min (n=1719). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#SOL#15min**: dentro de BUY_YES, IBS > 0.9231 sube el IC de -0.207 a +0.380 en UPDOWN_GBM_15M_TARDIO#SOL#15min (n=23). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#SOL#15min**: dentro de BUY_NO, IBS < 0.38 sube el IC de -0.025 a +0.298 en UPDOWN_GBM_15M_TARDIO#SOL#15min (n=1058). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#XRP#15min**: dentro de BUY_YES, IBS > 0.5856 sube el IC de -0.221 a +0.326 en UPDOWN_GBM_15M_TARDIO#XRP#15min (n=21). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#XRP#15min**: dentro de BUY_NO, IBS < 0.3333 sube el IC de -0.008 a +0.294 en UPDOWN_GBM_15M_TARDIO#XRP#15min (n=1462). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_ETH_15M_HORA7**: dentro de BUY_YES, IBS > 0.8357 sube el IC de +0.113 a +0.318 en UPDOWN_GBM_ETH_15M_HORA7 (n=31). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_ETH_15M_HORA7#ETH#15min**: dentro de BUY_YES, IBS > 0.8357 sube el IC de +0.113 a +0.318 en UPDOWN_GBM_ETH_15M_HORA7#ETH#15min (n=31). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_IBS_ALTO**: dentro de BUY_YES, IBS > 0.8357 sube el IC de +0.284 a +0.310 en UPDOWN_GBM_IBS_ALTO (n=1585). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_IBS_ALTO#BTC#15min**: dentro de BUY_YES, IBS > 0.8536 sube el IC de +0.276 a +0.304 en UPDOWN_GBM_IBS_ALTO#BTC#15min (n=748). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_IBS_ALTO#ETH#15min**: dentro de BUY_YES, IBS > 0.845 sube el IC de +0.292 a +0.319 en UPDOWN_GBM_IBS_ALTO#ETH#15min (n=748). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD**: dentro de BUY_YES, IBS > 0.7856 sube el IC de +0.361 a +0.390 en UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD (n=876). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min**: dentro de BUY_YES, IBS > 0.8036 sube el IC de +0.359 a +0.378 en UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min (n=423). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min**: dentro de BUY_YES, IBS > 0.7537 sube el IC de +0.361 a +0.399 en UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min (n=453). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.

## Estado de aprendizaje por estrategia

| Estrategia | n | IC | PNL | Filtros | Patrones |
|---|---|---|---|---|---|
| ✅ BALLENAS_CONFIRMADAS_15M | 2422 | +0.084 | +261.05€ | 1 | 6 |
| ✅ BALLENAS_CONFIRMADAS_15M#15min | 2422 | +0.084 | +261.05€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M#DOGE | 31 | +0.045 | -0.33€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M#DOGE#15min | 31 | +0.045 | -0.33€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M#ETH | 2010 | +0.085 | +221.57€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M#ETH#15min | 2010 | +0.085 | +221.57€ | 1 | 8 |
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
| ✅ FAVORITO_CONFIRMADO | 227156 | +0.112 | -9308.51€ | 0 | 6 |
| ✅ FAVORITO_CONFIRMADO#15min | 24484 | +0.176 | -857.21€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#240min | 1065 | +0.028 | -77.92€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#5min | 188753 | +0.105 | -7915.92€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#60min | 12854 | +0.094 | -457.46€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BNB | 31283 | +0.101 | -2264.61€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO#BNB#15min | 92 | -0.202 | +7.23€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO#BNB#240min | 15 | -0.243 | -11.78€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BNB#5min | 31153 | +0.102 | -2280.53€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BNB#60min | 23 | +0.140 | +20.47€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC | 42331 | +0.121 | -743.13€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC#15min | 5837 | +0.173 | -264.64€ | 0 | 9 |
| ✅ FAVORITO_CONFIRMADO#BTC#240min | 42 | -0.114 | -22.23€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC#5min | 31240 | +0.118 | -272.02€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC#60min | 5212 | +0.081 | -184.24€ | 1 | 2 |
| ✅ FAVORITO_CONFIRMADO#DOGE | 31358 | +0.099 | -2123.18€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#DOGE#15min | 123 | -0.108 | +19.39€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO#DOGE#240min | 15 | -0.243 | -11.19€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#DOGE#5min | 31193 | +0.100 | -2146.73€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#DOGE#60min | 27 | -0.017 | +15.34€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH | 48700 | +0.123 | -1083.09€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH#15min | 12109 | +0.176 | -369.13€ | 1 | 6 |
| ✅ FAVORITO_CONFIRMADO#ETH#240min | 12 | -0.129 | -8.57€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH#5min | 31762 | +0.106 | -592.00€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH#60min | 4817 | +0.100 | -113.38€ | 0 | 5 |
| ✅ FAVORITO_CONFIRMADO#SOL | 42192 | +0.111 | -1730.20€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#SOL#15min | 6222 | +0.196 | -267.59€ | 0 | 7 |
| ✅ FAVORITO_CONFIRMADO#SOL#240min | 968 | +0.051 | -23.95€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#SOL#5min | 32230 | +0.096 | -1240.19€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#SOL#60min | 2772 | +0.109 | -198.47€ | 1 | 4 |
| ✅ FAVORITO_CONFIRMADO#XRP | 31292 | +0.106 | -1364.30€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#XRP#15min | 101 | -0.131 | +17.52€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#XRP#240min | 13 | -0.022 | -0.19€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#XRP#5min | 31175 | +0.107 | -1384.46€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION | 37238 | +0.187 | -2925.70€ | 2 | 5 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#15min | 37238 | +0.187 | -2925.70€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BNB | 8446 | +0.154 | -1104.39€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BNB#15min | 8446 | +0.154 | -1104.39€ | 0 | 2 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BTC | 5716 | +0.193 | -256.31€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BTC#15min | 5716 | +0.193 | -256.31€ | 3 | 3 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#DOGE | 8192 | +0.172 | -760.34€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#DOGE#15min | 8192 | +0.172 | -760.34€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#ETH | 6777 | +0.251 | -237.08€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#ETH#15min | 6777 | +0.251 | -237.08€ | 0 | 4 |
| 🚫 FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#SOL | 79 | -0.204 | +13.76€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#SOL#15min | 79 | -0.204 | +13.76€ | 3 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#XRP | 8028 | +0.182 | -581.33€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#XRP#15min | 8028 | +0.182 | -581.33€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO | 1415 | +0.425 | -53.38€ | 0 | 5 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#15min | 1415 | +0.425 | -53.38€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#BTC | 607 | +0.439 | -5.35€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#BTC#15min | 607 | +0.439 | -5.35€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#DOGE | 5 | +0.089 | +0.24€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#DOGE#15min | 5 | +0.089 | +0.24€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#ETH | 528 | +0.421 | -23.69€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#ETH#15min | 528 | +0.421 | -23.69€ | 0 | 5 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#SOL | 266 | +0.403 | -20.48€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#SOL#15min | 266 | +0.403 | -20.48€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#XRP | 5 | +0.018 | -2.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#XRP#15min | 5 | +0.018 | -2.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION | 131287 | +0.199 | -9598.50€ | 3 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#5min | 131287 | +0.199 | -9598.50€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB | 22791 | +0.175 | -2717.67€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB#5min | 22791 | +0.175 | -2717.67€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BTC | 21154 | +0.223 | -692.36€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BTC#5min | 21154 | +0.223 | -692.36€ | 0 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#DOGE | 22496 | +0.180 | -2368.51€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#DOGE#5min | 22496 | +0.180 | -2368.51€ | 0 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#ETH | 21340 | +0.217 | -824.10€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#ETH#5min | 21340 | +0.217 | -824.10€ | 1 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#SOL | 21647 | +0.205 | -1263.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#SOL#5min | 21647 | +0.205 | -1263.82€ | 2 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#XRP | 21859 | +0.196 | -1732.05€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#XRP#5min | 21859 | +0.196 | -1732.05€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA | 51067 | +0.117 | +479.46€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#5min | 51067 | +0.117 | +479.46€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#DOGE | 25424 | +0.118 | +331.19€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#DOGE#5min | 25424 | +0.118 | +331.19€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#XRP | 25643 | +0.116 | +148.27€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#XRP#5min | 25643 | +0.116 | +148.27€ | 0 | 3 |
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
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0 | 2119 | +0.062 | -113.98€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#240min | 725 | +0.046 | -64.18€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#60min | 1394 | +0.071 | -49.80€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#BTC | 82 | +0.107 | +3.65€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#BTC#240min | 82 | +0.107 | +3.65€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#ETH | 1685 | +0.068 | -68.80€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#ETH#240min | 291 | +0.053 | -19.00€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#ETH#60min | 1394 | +0.071 | -49.80€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#SOL | 352 | +0.025 | -48.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#SOL#240min | 352 | +0.025 | -48.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0 | 104954 | +0.101 | -2171.05€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#15min | 8530 | +0.095 | +170.05€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#5min | 96424 | +0.101 | -2341.09€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#BTC | 57235 | +0.105 | -478.08€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#BTC#15min | 8530 | +0.095 | +170.05€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#BTC#5min | 48705 | +0.106 | -648.13€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#ETH | 22674 | +0.110 | -89.57€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#ETH#5min | 22674 | +0.110 | -89.57€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#SOL | 25045 | +0.083 | -1603.39€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#SOL#5min | 25045 | +0.083 | -1603.39€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION | 996 | +0.155 | -107.33€ | 2 | 3 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#15min | 996 | +0.155 | -107.33€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#SOL | 996 | +0.155 | -107.33€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#SOL#15min | 996 | +0.155 | -107.33€ | 2 | 3 |
| ✅ GBM_LATE_15M | 71537 | +0.102 | +40241.40€ | 0 | 19 |
| ✅ GBM_LATE_15M#15min | 71537 | +0.102 | +40241.40€ | 0 | 0 |
| ✅ GBM_LATE_15M#BNB | 11928 | +0.223 | +10145.83€ | 0 | 0 |
| ✅ GBM_LATE_15M#BNB#15min | 11928 | +0.223 | +10145.83€ | 0 | 21 |
| ✅ GBM_LATE_15M#BTC | 11208 | +0.176 | +9033.14€ | 0 | 0 |
| ✅ GBM_LATE_15M#BTC#15min | 11208 | +0.176 | +9033.14€ | 0 | 24 |
| ✅ GBM_LATE_15M#DOGE | 12798 | +0.206 | +10071.37€ | 0 | 0 |
| ✅ GBM_LATE_15M#DOGE#15min | 12798 | +0.206 | +10071.37€ | 0 | 20 |
| ✅ GBM_LATE_15M#ETH | 9496 | +0.064 | +3302.26€ | 0 | 0 |
| ✅ GBM_LATE_15M#ETH#15min | 9496 | +0.064 | +3302.26€ | 1 | 19 |
| ✅ GBM_LATE_15M#SOL | 9891 | -0.024 | +2593.20€ | 0 | 0 |
| ✅ GBM_LATE_15M#SOL#15min | 9891 | -0.024 | +2593.20€ | 3 | 13 |
| ✅ GBM_LATE_15M#XRP | 16216 | -0.020 | +5095.60€ | 0 | 0 |
| ✅ GBM_LATE_15M#XRP#15min | 16216 | -0.020 | +5095.60€ | 2 | 10 |
| ✅ GBM_LATE_15M_ESPACIO_ATR | 76161 | +0.088 | +44743.86€ | 0 | 17 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#15min | 76161 | +0.088 | +44743.86€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BNB | 14814 | -0.002 | +7772.88€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BNB#15min | 14814 | -0.002 | +7772.88€ | 3 | 8 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BTC | 16329 | +0.008 | +4561.17€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BTC#15min | 16329 | +0.008 | +4561.17€ | 0 | 16 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#DOGE | 10133 | +0.296 | +11607.38€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#DOGE#15min | 10133 | +0.296 | +11607.38€ | 0 | 22 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#ETH | 14623 | +0.022 | +4785.77€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#ETH#15min | 14623 | +0.022 | +4785.77€ | 0 | 17 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#SOL | 11554 | +0.053 | +5474.68€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#SOL#15min | 11554 | +0.053 | +5474.68€ | 3 | 12 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#XRP | 8708 | +0.312 | +10541.99€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#XRP#15min | 8708 | +0.312 | +10541.99€ | 0 | 21 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE | 56240 | +0.179 | +46759.93€ | 0 | 21 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#15min | 56240 | +0.179 | +46759.93€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BNB | 8552 | +0.238 | +7884.01€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BNB#15min | 8552 | +0.238 | +7884.01€ | 0 | 21 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BTC | 9000 | +0.141 | +6783.53€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BTC#15min | 9000 | +0.141 | +6783.53€ | 0 | 22 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#DOGE | 9040 | +0.223 | +7812.97€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#DOGE#15min | 9040 | +0.223 | +7812.97€ | 0 | 19 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#ETH | 9617 | +0.131 | +7590.80€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#ETH#15min | 9617 | +0.131 | +7590.80€ | 0 | 23 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#SOL | 10594 | +0.124 | +8270.47€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#SOL#15min | 10594 | +0.124 | +8270.47€ | 0 | 21 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#XRP | 9437 | +0.230 | +8418.15€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#XRP#15min | 9437 | +0.230 | +8418.15€ | 0 | 26 |
| ✅ GBM_LATE_15M_PYCONFIRMADO | 15386 | +0.125 | +7821.58€ | 0 | 15 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#15min | 15386 | +0.125 | +7821.58€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BNB | 681 | +0.160 | +441.77€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BNB#15min | 681 | +0.160 | +441.77€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BTC | 4152 | +0.127 | +2218.28€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BTC#15min | 4152 | +0.127 | +2218.28€ | 0 | 14 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#DOGE | 540 | +0.151 | +295.68€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#DOGE#15min | 540 | +0.151 | +295.68€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#ETH | 4448 | +0.124 | +2236.59€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#ETH#15min | 4448 | +0.124 | +2236.59€ | 0 | 16 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#SOL | 4162 | +0.100 | +1738.69€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#SOL#15min | 4162 | +0.100 | +1738.69€ | 0 | 15 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#XRP | 1403 | +0.167 | +890.57€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#XRP#15min | 1403 | +0.167 | +890.57€ | 0 | 24 |
| ✅ GBM_LATE_15M_TARDIO | 71959 | +0.190 | +60120.05€ | 0 | 21 |
| ✅ GBM_LATE_15M_TARDIO#15min | 71959 | +0.190 | +60120.05€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#BNB | 11395 | +0.248 | +10893.07€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#BNB#15min | 11395 | +0.248 | +10893.07€ | 0 | 19 |
| ✅ GBM_LATE_15M_TARDIO#BTC | 11545 | +0.143 | +8456.06€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#BTC#15min | 11545 | +0.143 | +8456.06€ | 0 | 24 |
| ✅ GBM_LATE_15M_TARDIO#DOGE | 12185 | +0.233 | +10926.34€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#DOGE#15min | 12185 | +0.233 | +10926.34€ | 0 | 19 |
| ✅ GBM_LATE_15M_TARDIO#ETH | 11951 | +0.146 | +9117.06€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#ETH#15min | 11951 | +0.146 | +9117.06€ | 0 | 25 |
| ✅ GBM_LATE_15M_TARDIO#SOL | 12685 | +0.131 | +9445.98€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#SOL#15min | 12685 | +0.131 | +9445.98€ | 0 | 21 |
| ✅ GBM_LATE_15M_TARDIO#XRP | 12198 | +0.240 | +11281.54€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#XRP#15min | 12198 | +0.240 | +11281.54€ | 0 | 21 |
| ✅ GBM_LATE_5M | 18077 | +0.221 | +15327.76€ | 0 | 27 |
| ✅ GBM_LATE_5M#5min | 18077 | +0.221 | +15327.76€ | 0 | 0 |
| ✅ GBM_LATE_5M#BNB | 1960 | +0.255 | +1922.19€ | 0 | 0 |
| ✅ GBM_LATE_5M#BNB#5min | 1960 | +0.255 | +1922.19€ | 0 | 0 |
| ✅ GBM_LATE_5M#BTC | 3468 | +0.211 | +2964.81€ | 0 | 0 |
| ✅ GBM_LATE_5M#BTC#5min | 3468 | +0.211 | +2964.81€ | 0 | 25 |
| ✅ GBM_LATE_5M#DOGE | 2007 | +0.217 | +1657.50€ | 0 | 0 |
| ✅ GBM_LATE_5M#DOGE#5min | 2007 | +0.217 | +1657.50€ | 0 | 20 |
| ✅ GBM_LATE_5M#ETH | 5064 | +0.211 | +3979.29€ | 0 | 0 |
| ✅ GBM_LATE_5M#ETH#5min | 5064 | +0.211 | +3979.29€ | 0 | 27 |
| ✅ GBM_LATE_5M#SOL | 3299 | +0.233 | +2954.61€ | 0 | 0 |
| ✅ GBM_LATE_5M#SOL#5min | 3299 | +0.233 | +2954.61€ | 0 | 27 |
| ✅ GBM_LATE_5M#XRP | 2279 | +0.215 | +1849.37€ | 0 | 0 |
| ✅ GBM_LATE_5M#XRP#5min | 2279 | +0.215 | +1849.37€ | 0 | 0 |
| ✅ GBM_LATE_60M | 7764 | +0.099 | +3153.51€ | 0 | 16 |
| ✅ GBM_LATE_60M#60min | 7764 | +0.099 | +3153.51€ | 0 | 0 |
| ✅ GBM_LATE_60M#BNB | 383 | +0.290 | +439.04€ | 0 | 0 |
| ✅ GBM_LATE_60M#BNB#60min | 383 | +0.290 | +439.04€ | 0 | 0 |
| ✅ GBM_LATE_60M#BTC | 2227 | +0.062 | +663.54€ | 0 | 0 |
| ✅ GBM_LATE_60M#BTC#60min | 2227 | +0.062 | +663.54€ | 1 | 5 |
| ✅ GBM_LATE_60M#DOGE | 379 | +0.306 | +452.46€ | 0 | 0 |
| ✅ GBM_LATE_60M#DOGE#60min | 379 | +0.306 | +452.46€ | 0 | 0 |
| ✅ GBM_LATE_60M#ETH | 2091 | +0.061 | +678.47€ | 0 | 0 |
| ✅ GBM_LATE_60M#ETH#60min | 2091 | +0.061 | +678.47€ | 0 | 7 |
| ✅ GBM_LATE_60M#SOL | 2303 | +0.068 | +464.23€ | 0 | 0 |
| ✅ GBM_LATE_60M#SOL#60min | 2303 | +0.068 | +464.23€ | 0 | 11 |
| ✅ GBM_LATE_60M#XRP | 381 | +0.315 | +455.77€ | 0 | 0 |
| ✅ GBM_LATE_60M#XRP#60min | 381 | +0.315 | +455.77€ | 0 | 24 |
| 🚫 GBM_LATE_60M_FADE | 842 | -0.245 | -34.89€ | 7 | 0 |
| 🚫 GBM_LATE_60M_FADE#60min | 842 | -0.245 | -34.89€ | 0 | 0 |
| ✅ GBM_LATE_60M_FADE#BNB | 12 | +0.000 | +4.05€ | 0 | 0 |
| ✅ GBM_LATE_60M_FADE#BNB#60min | 12 | +0.000 | +4.05€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#BTC | 298 | -0.253 | -17.21€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#BTC#60min | 298 | -0.253 | -17.21€ | 4 | 0 |
| ✅ GBM_LATE_60M_FADE#DOGE | 10 | -0.083 | +0.19€ | 0 | 0 |
| ✅ GBM_LATE_60M_FADE#DOGE#60min | 10 | -0.083 | +0.19€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#ETH | 283 | -0.244 | -8.10€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#ETH#60min | 283 | -0.244 | -8.10€ | 7 | 0 |
| 🚫 GBM_LATE_60M_FADE#SOL | 235 | -0.247 | -12.84€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#SOL#60min | 235 | -0.247 | -12.84€ | 5 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO | 2860 | +0.096 | +800.63€ | 0 | 9 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#60min | 2860 | +0.096 | +800.63€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#BTC | 993 | +0.070 | +268.49€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#BTC#60min | 993 | +0.070 | +268.49€ | 1 | 3 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#DOGE | 64 | +0.197 | +38.87€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#DOGE#60min | 64 | +0.197 | +38.87€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#ETH | 834 | +0.054 | +160.87€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#ETH#60min | 834 | +0.054 | +160.87€ | 1 | 14 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#SOL | 736 | +0.161 | +256.58€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#SOL#60min | 736 | +0.161 | +256.58€ | 2 | 12 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#XRP | 233 | +0.121 | +75.82€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#XRP#60min | 233 | +0.121 | +75.82€ | 0 | 0 |
| ✅ LATE_WINDOW_5MIN | 473 | +0.308 | +570.85€ | 1 | 12 |
| ✅ LATE_WINDOW_5MIN#5min | 473 | +0.308 | +570.85€ | 0 | 0 |
| ✅ LATE_WINDOW_5MIN#BTC | 473 | +0.308 | +570.85€ | 0 | 0 |
| ✅ LATE_WINDOW_5MIN#BTC#5min | 473 | +0.308 | +570.85€ | 1 | 12 |
| ✅ LEADLAG_BTC_XRP_15M | 5460 | +0.096 | +1176.67€ | 0 | 0 |
| ✅ LEADLAG_BTC_XRP_15M#15min | 5460 | +0.096 | +1176.67€ | 0 | 0 |
| ✅ LEADLAG_BTC_XRP_15M#XRP | 5460 | +0.096 | +1176.67€ | 0 | 0 |
| ✅ LEADLAG_BTC_XRP_15M#XRP#15min | 5460 | +0.096 | +1176.67€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M | 2382 | +0.018 | +105.71€ | 3 | 0 |
| ✅ LIQUIDACIONES_15M#15min | 2382 | +0.018 | +105.71€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#BNB | 309 | +0.079 | +47.14€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#BNB#15min | 309 | +0.079 | +47.14€ | 0 | 1 |
| ✅ LIQUIDACIONES_15M#BTC | 421 | -0.018 | +7.67€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#BTC#15min | 421 | -0.018 | +7.67€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#DOGE | 256 | +0.035 | +19.43€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#DOGE#15min | 256 | +0.035 | +19.43€ | 1 | 0 |
| ✅ LIQUIDACIONES_15M#ETH | 497 | +0.025 | +24.00€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#ETH#15min | 497 | +0.025 | +24.00€ | 2 | 0 |
| ✅ LIQUIDACIONES_15M#SOL | 372 | -0.019 | +2.18€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#SOL#15min | 372 | -0.019 | +2.18€ | 2 | 0 |
| ✅ LIQUIDACIONES_15M#XRP | 527 | +0.020 | +5.29€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#XRP#15min | 527 | +0.020 | +5.29€ | 3 | 0 |
| ✅ LIQUIDACIONES_5M | 4937 | +0.022 | +236.29€ | 4 | 1 |
| ✅ LIQUIDACIONES_5M#5min | 4937 | +0.022 | +236.29€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BNB | 241 | +0.002 | -6.16€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BNB#5min | 241 | +0.002 | -6.16€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BTC | 973 | +0.029 | +74.96€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BTC#5min | 973 | +0.029 | +74.96€ | 2 | 1 |
| ✅ LIQUIDACIONES_5M#DOGE | 407 | +0.058 | +87.36€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#DOGE#5min | 407 | +0.058 | +87.36€ | 0 | 6 |
| ✅ LIQUIDACIONES_5M#ETH | 1851 | +0.025 | +43.71€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#ETH#5min | 1851 | +0.025 | +43.71€ | 4 | 0 |
| ✅ LIQUIDACIONES_5M#SOL | 838 | +0.011 | +3.22€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#SOL#5min | 838 | +0.011 | +3.22€ | 3 | 0 |
| ✅ LIQUIDACIONES_5M#XRP | 627 | -0.001 | +33.19€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#XRP#5min | 627 | -0.001 | +33.19€ | 2 | 1 |
| ✅ LIQUIDACIONES_60M | 3108 | -0.034 | -4.74€ | 4 | 0 |
| ✅ LIQUIDACIONES_60M#60min | 3108 | -0.034 | -4.74€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#BTC | 927 | -0.034 | -15.42€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#BTC#60min | 927 | -0.034 | -15.42€ | 4 | 0 |
| ✅ LIQUIDACIONES_60M#ETH | 1126 | -0.019 | +17.32€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#ETH#60min | 1126 | -0.019 | +17.32€ | 1 | 0 |
| ✅ LIQUIDACIONES_60M#SOL | 1015 | -0.052 | -7.03€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#SOL#60min | 1015 | -0.052 | -7.03€ | 3 | 0 |
| ✅ LIQUIDACIONES_60M#XRP | 33 | +0.014 | -0.15€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#XRP#60min | 33 | +0.014 | -0.15€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0 | 24053 | -0.032 | -237.43€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#15min | 11743 | -0.029 | -15.96€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#5min | 12310 | -0.035 | -221.47€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BNB | 820 | -0.053 | -44.42€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BNB#15min | 423 | -0.039 | -6.25€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BNB#5min | 397 | -0.069 | -38.17€ | 3 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BTC | 6615 | -0.025 | -14.86€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BTC#15min | 3162 | -0.020 | +32.02€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BTC#5min | 3453 | -0.030 | -46.88€ | 1 | 1 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#DOGE | 2145 | -0.030 | +1.05€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#DOGE#15min | 1117 | -0.028 | +2.59€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#DOGE#5min | 1028 | -0.032 | -1.53€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#ETH | 5553 | -0.030 | -52.61€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#ETH#15min | 2700 | -0.024 | +7.31€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#ETH#5min | 2853 | -0.036 | -59.92€ | 0 | 1 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#SOL | 4546 | -0.029 | +13.68€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#SOL#15min | 2241 | -0.028 | +11.09€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#SOL#5min | 2305 | -0.029 | +2.59€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#XRP | 4374 | -0.045 | -140.27€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#XRP#15min | 2100 | -0.046 | -62.72€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#XRP#5min | 2274 | -0.045 | -77.56€ | 1 | 0 |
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
| ✅ MOMENTUM_IBS_15M_BALLENA | 79546 | -0.001 | +4135.75€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#15min | 79546 | -0.001 | +4135.75€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#BNB | 14119 | +0.027 | +1963.05€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#BNB#15min | 14119 | +0.027 | +1963.05€ | 2 | 4 |
| ✅ MOMENTUM_IBS_15M_BALLENA#BTC | 11747 | -0.038 | -164.72€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#BTC#15min | 11747 | -0.038 | -164.72€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#DOGE | 14267 | +0.026 | +1578.46€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#DOGE#15min | 14267 | +0.026 | +1578.46€ | 1 | 3 |
| ✅ MOMENTUM_IBS_15M_BALLENA#ETH | 11665 | -0.054 | -321.09€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#ETH#15min | 11665 | -0.054 | -321.09€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#SOL | 13237 | -0.004 | +377.63€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#SOL#15min | 13237 | -0.004 | +377.63€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#XRP | 14511 | +0.020 | +702.42€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#XRP#15min | 14511 | +0.020 | +702.42€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE | 7805 | -0.051 | -106.68€ | 4 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#15min | 7805 | -0.051 | -106.68€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BNB | 1271 | -0.002 | -14.77€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BNB#15min | 1271 | -0.002 | -14.77€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BTC | 2318 | -0.057 | -19.88€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BTC#15min | 2318 | -0.057 | -19.88€ | 2 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#DOGE | 108 | -0.036 | -2.22€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#DOGE#15min | 108 | -0.036 | -2.22€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#ETH | 836 | -0.115 | -32.34€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#ETH#15min | 836 | -0.115 | -32.34€ | 6 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#SOL | 2395 | -0.062 | -7.11€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#SOL#15min | 2395 | -0.062 | -7.11€ | 4 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#XRP | 877 | -0.021 | -30.36€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#XRP#15min | 877 | -0.021 | -30.36€ | 1 | 0 |
| ✅ MOMENTUM_IBS_5M | 4327 | -0.001 | -25.18€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#5min | 4327 | -0.001 | -25.18€ | 0 | 0 |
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
| ✅ MOMENTUM_IBS_5M#XRP | 320 | -0.022 | -5.92€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#XRP#5min | 320 | -0.022 | -5.92€ | 0 | 0 |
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
| ✅ MOMENTUM_IBS_5M_FADE | 9630 | -0.035 | -184.43€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#5min | 9630 | -0.035 | -184.43€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BNB | 1014 | -0.017 | -18.55€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BNB#5min | 1014 | -0.017 | -18.55€ | 1 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BTC | 2344 | -0.048 | -34.05€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BTC#5min | 2344 | -0.048 | -34.05€ | 2 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#DOGE | 1018 | -0.022 | -30.85€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#DOGE#5min | 1018 | -0.022 | -30.85€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#ETH | 2706 | -0.024 | -31.58€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#ETH#5min | 2706 | -0.024 | -31.58€ | 2 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#SOL | 1338 | -0.063 | -31.65€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#SOL#5min | 1338 | -0.063 | -31.65€ | 6 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#XRP | 1210 | -0.035 | -37.75€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#XRP#5min | 1210 | -0.035 | -37.75€ | 1 | 0 |
| ✅ ORDER_FLOW_5M | 2539 | +0.117 | +1002.28€ | 0 | 4 |
| ✅ ORDER_FLOW_5M#5min | 2403 | +0.121 | +989.69€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#BNB | 550 | +0.138 | +278.39€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#BNB#5min | 550 | +0.138 | +278.39€ | 0 | 3 |
| ✅ ORDER_FLOW_5M#DOGE | 505 | +0.117 | +179.04€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#DOGE#5min | 505 | +0.117 | +179.04€ | 0 | 2 |
| ✅ ORDER_FLOW_5M#ETH | 434 | +0.126 | +198.54€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#ETH#5min | 434 | +0.126 | +198.54€ | 0 | 4 |
| ✅ ORDER_FLOW_5M#SOL | 410 | +0.136 | +204.48€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#SOL#5min | 410 | +0.136 | +204.48€ | 0 | 5 |
| ✅ ORDER_FLOW_5M#XRP | 504 | +0.087 | +129.24€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#XRP#5min | 504 | +0.087 | +129.24€ | 0 | 1 |
| ✅ ORDER_FLOW_5M_REACTIVO | 2739 | -0.021 | -45.34€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#5min | 2739 | -0.021 | -45.34€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#BNB | 463 | +0.001 | +15.18€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#BNB#5min | 463 | +0.001 | +15.18€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#DOGE | 490 | -0.051 | -37.14€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#DOGE#5min | 490 | -0.051 | -37.14€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#ETH | 659 | -0.039 | -39.18€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#ETH#5min | 659 | -0.039 | -39.18€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#SOL | 573 | -0.010 | -7.62€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#SOL#5min | 573 | -0.010 | -7.62€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#XRP | 554 | -0.002 | +23.43€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#XRP#5min | 554 | -0.002 | +23.43€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM | 1496 | -0.043 | +133.49€ | 2 | 1 |
| ✅ PRICE_TARGET_GBM#BTC | 687 | -0.069 | +24.88€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#BTC#atexpiry | 530 | -0.068 | +50.45€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#BTC#reach | 157 | -0.072 | -25.57€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#ETH | 531 | -0.001 | +76.91€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#ETH#atexpiry | 376 | +0.011 | +89.69€ | 1 | 2 |
| ✅ PRICE_TARGET_GBM#ETH#reach | 155 | -0.029 | -12.78€ | 1 | 0 |
| ✅ PRICE_TARGET_GBM#SOL | 278 | -0.061 | +31.70€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#SOL#atexpiry | 237 | -0.061 | +28.23€ | 2 | 0 |
| ✅ PRICE_TARGET_GBM#SOL#reach | 41 | -0.058 | +3.47€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#atexpiry | 1143 | -0.041 | +168.37€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#reach | 353 | -0.052 | -34.88€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE | 1881 | -0.189 | -50.48€ | 2 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#BTC | 748 | -0.176 | -12.54€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#BTC#atexpiry | 653 | -0.173 | -8.25€ | 3 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#BTC#reach | 95 | -0.191 | -4.29€ | 4 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#ETH | 638 | -0.197 | -34.43€ | 0 | 0 |
| 🚫 PRICE_TARGET_GBM_FADE#ETH#atexpiry | 551 | -0.203 | -37.35€ | 3 | 1 |
| ✅ PRICE_TARGET_GBM_FADE#ETH#reach | 87 | -0.152 | +2.92€ | 3 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#SOL | 495 | -0.196 | -3.51€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#SOL#atexpiry | 455 | -0.192 | -4.78€ | 4 | 0 |
| 🚫 PRICE_TARGET_GBM_FADE#SOL#reach | 40 | -0.238 | +1.27€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#atexpiry | 1659 | -0.189 | -50.37€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#reach | 222 | -0.188 | -0.10€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER | 639 | +0.374 | +560.70€ | 0 | 13 |
| ✅ RESOLUTION_SNIPER#BTC | 148 | +0.187 | +121.37€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER#BTC#sniper | 148 | +0.187 | +121.37€ | 0 | 8 |
| ✅ RESOLUTION_SNIPER#ETH | 148 | +0.373 | +109.70€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER#ETH#sniper | 148 | +0.373 | +109.70€ | 0 | 10 |
| ✅ RESOLUTION_SNIPER#SOL | 343 | +0.451 | +329.64€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER#SOL#sniper | 343 | +0.451 | +329.64€ | 0 | 11 |
| ✅ RESOLUTION_SNIPER#sniper | 639 | +0.374 | +560.70€ | 0 | 0 |
| 🚫 SMART_FLOW_1H | 29 | -0.274 | -13.82€ | 0 | 0 |
| ✅ SMART_FLOW_1H#BTC | 12 | -0.086 | -3.30€ | 0 | 0 |
| ✅ STREAK_FADE_15M | 1118 | +0.044 | +104.31€ | 2 | 2 |
| ✅ STREAK_FADE_15M#15min | 1118 | +0.044 | +104.31€ | 0 | 0 |
| ✅ STREAK_FADE_15M#DOGE | 364 | +0.019 | +5.38€ | 0 | 0 |
| ✅ STREAK_FADE_15M#DOGE#15min | 364 | +0.019 | +5.38€ | 0 | 0 |
| ✅ STREAK_FADE_15M#ETH | 84 | +0.035 | +4.01€ | 0 | 0 |
| ✅ STREAK_FADE_15M#ETH#15min | 84 | +0.035 | +4.01€ | 1 | 4 |
| ✅ STREAK_FADE_15M#SOL | 87 | +0.039 | +10.03€ | 0 | 0 |
| ✅ STREAK_FADE_15M#SOL#15min | 87 | +0.039 | +10.03€ | 2 | 2 |
| ✅ STREAK_FADE_15M#XRP | 583 | +0.061 | +84.89€ | 0 | 0 |
| ✅ STREAK_FADE_15M#XRP#15min | 583 | +0.061 | +84.89€ | 0 | 2 |
| ✅ STREAK_FADE_5M | 3752 | -0.022 | -140.22€ | 0 | 0 |
| ✅ STREAK_FADE_5M#5min | 3752 | -0.022 | -140.22€ | 0 | 0 |
| ✅ STREAK_FADE_5M#DOGE | 1132 | -0.022 | -39.60€ | 0 | 0 |
| ✅ STREAK_FADE_5M#DOGE#5min | 1132 | -0.022 | -39.60€ | 0 | 0 |
| ✅ STREAK_FADE_5M#ETH | 657 | -0.025 | -25.29€ | 0 | 0 |
| ✅ STREAK_FADE_5M#ETH#5min | 657 | -0.025 | -25.29€ | 1 | 0 |
| ✅ STREAK_FADE_5M#SOL | 200 | -0.050 | -17.21€ | 0 | 0 |
| ✅ STREAK_FADE_5M#SOL#5min | 200 | -0.050 | -17.21€ | 5 | 0 |
| ✅ STREAK_FADE_5M#XRP | 1763 | -0.017 | -58.13€ | 0 | 0 |
| ✅ STREAK_FADE_5M#XRP#5min | 1763 | -0.017 | -58.13€ | 2 | 0 |
| ✅ STREAK_FADE_60M | 191 | +0.018 | +3.34€ | 1 | 2 |
| ✅ STREAK_FADE_60M#60min | 191 | +0.018 | +3.34€ | 0 | 0 |
| ✅ STREAK_FADE_60M#BNB | 14 | +0.131 | +8.80€ | 0 | 0 |
| ✅ STREAK_FADE_60M#BNB#60min | 14 | +0.131 | +8.80€ | 0 | 0 |
| ✅ STREAK_FADE_60M#DOGE | 12 | +0.000 | -1.36€ | 0 | 0 |
| ✅ STREAK_FADE_60M#DOGE#60min | 12 | +0.000 | -1.36€ | 0 | 0 |
| ✅ STREAK_FADE_60M#ETH | 57 | -0.009 | -0.21€ | 0 | 0 |
| ✅ STREAK_FADE_60M#ETH#60min | 57 | -0.009 | -0.21€ | 4 | 0 |
| ✅ STREAK_FADE_60M#SOL | 98 | +0.000 | -4.95€ | 0 | 0 |
| ✅ STREAK_FADE_60M#SOL#60min | 98 | +0.000 | -4.95€ | 1 | 1 |
| ✅ STREAK_FADE_60M#XRP | 10 | +0.042 | +1.07€ | 0 | 0 |
| ✅ STREAK_FADE_60M#XRP#60min | 10 | +0.042 | +1.07€ | 0 | 0 |
| ✅ STREAK_MOM_5M | 11943 | +0.013 | +66.66€ | 0 | 0 |
| ✅ STREAK_MOM_5M#5min | 11943 | +0.013 | +66.66€ | 0 | 0 |
| ✅ STREAK_MOM_5M#DOGE | 3054 | +0.017 | +23.01€ | 0 | 0 |
| ✅ STREAK_MOM_5M#DOGE#5min | 3054 | +0.017 | +23.01€ | 0 | 0 |
| ✅ STREAK_MOM_5M#ETH | 3220 | +0.010 | +17.98€ | 0 | 0 |
| ✅ STREAK_MOM_5M#ETH#5min | 3220 | +0.010 | +17.98€ | 1 | 0 |
| ✅ STREAK_MOM_5M#SOL | 3041 | +0.010 | +5.73€ | 0 | 0 |
| ✅ STREAK_MOM_5M#SOL#5min | 3041 | +0.010 | +5.73€ | 1 | 0 |
| ✅ STREAK_MOM_5M#XRP | 2628 | +0.014 | +19.94€ | 0 | 0 |
| ✅ STREAK_MOM_5M#XRP#5min | 2628 | +0.014 | +19.94€ | 2 | 0 |
| ✅ STRUCT_NO_15M | 15059 | +0.018 | -0.12€ | 4 | 0 |
| ✅ STRUCT_NO_15M#15min | 15059 | +0.018 | -0.12€ | 0 | 0 |
| ✅ STRUCT_NO_15M#BTC | 6007 | +0.020 | -1.34€ | 0 | 0 |
| ✅ STRUCT_NO_15M#BTC#15min | 6007 | +0.020 | -1.34€ | 1 | 0 |
| ✅ STRUCT_NO_15M#ETH | 5435 | +0.020 | +7.76€ | 0 | 0 |
| ✅ STRUCT_NO_15M#ETH#15min | 5435 | +0.020 | +7.76€ | 4 | 0 |
| ✅ STRUCT_NO_15M#SOL | 3617 | +0.013 | -6.55€ | 0 | 0 |
| ✅ STRUCT_NO_15M#SOL#15min | 3617 | +0.013 | -6.55€ | 1 | 0 |
| ✅ UPDOWN_GBM | 135536 | +0.060 | +12961.68€ | 0 | 0 |
| ✅ UPDOWN_GBM#15min | 33691 | +0.077 | +6524.85€ | 0 | 10 |
| ✅ UPDOWN_GBM#240min | 3840 | -0.001 | +45.04€ | 0 | 0 |
| ✅ UPDOWN_GBM#5min | 89294 | +0.062 | +6254.61€ | 0 | 0 |
| ✅ UPDOWN_GBM#60min | 8242 | -0.002 | +143.70€ | 1 | 0 |
| ✅ UPDOWN_GBM#BNB | 11929 | +0.104 | +2259.42€ | 0 | 0 |
| ✅ UPDOWN_GBM#BNB#15min | 2329 | +0.165 | +1091.18€ | 0 | 0 |
| ✅ UPDOWN_GBM#BNB#240min | 90 | -0.011 | -2.00€ | 0 | 0 |
| ✅ UPDOWN_GBM#BNB#5min | 9510 | +0.091 | +1170.23€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC | 31062 | +0.056 | +2722.22€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#15min | 4636 | +0.078 | +1026.90€ | 0 | 11 |
| ✅ UPDOWN_GBM#BTC#240min | 1143 | +0.000 | +24.74€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#5min | 21396 | +0.065 | +1573.17€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#60min | 3718 | -0.003 | +93.33€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#daily | 169 | -0.061 | +4.09€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE | 14910 | +0.074 | +1625.84€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE#15min | 2102 | +0.155 | +901.40€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE#240min | 86 | +0.023 | -0.87€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE#5min | 12722 | +0.061 | +725.30€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH | 32001 | +0.048 | +2274.75€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#15min | 7908 | +0.069 | +1217.57€ | 0 | 10 |
| ✅ UPDOWN_GBM#ETH#240min | 1106 | +0.005 | +16.38€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#5min | 19801 | +0.052 | +996.67€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#60min | 3029 | -0.003 | +42.99€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#daily | 157 | -0.098 | +1.14€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL | 27681 | +0.042 | +1643.89€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#15min | 9043 | +0.034 | +518.45€ | 0 | 1 |
| ✅ UPDOWN_GBM#SOL#240min | 1018 | -0.012 | +8.41€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#5min | 16033 | +0.055 | +1120.92€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#60min | 1446 | +0.002 | +6.03€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#daily | 141 | -0.143 | -9.92€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP | 17951 | +0.073 | +2437.39€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP#15min | 7673 | +0.087 | +1769.36€ | 0 | 11 |
| ✅ UPDOWN_GBM#XRP#240min | 397 | +0.006 | -1.62€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP#5min | 9832 | +0.064 | +668.31€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP#60min | 49 | +0.010 | +1.35€ | 0 | 0 |
| ✅ UPDOWN_GBM#daily | 467 | -0.099 | -4.69€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD | 1167 | +0.361 | +443.82€ | 0 | 10 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#15min | 1167 | +0.361 | +443.82€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC | 564 | +0.359 | +202.05€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min | 564 | +0.359 | +202.05€ | 0 | 12 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH | 603 | +0.361 | +241.77€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min | 603 | +0.361 | +241.77€ | 0 | 14 |
| ✅ UPDOWN_GBM_15M_TARDIO | 31934 | -0.016 | +8049.33€ | 3 | 7 |
| ✅ UPDOWN_GBM_15M_TARDIO#15min | 31934 | -0.016 | +8049.33€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BNB | 2637 | -0.043 | +705.59€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BNB#15min | 2637 | -0.043 | +705.59€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BTC | 5951 | -0.115 | +381.06€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BTC#15min | 5951 | -0.115 | +381.06€ | 2 | 10 |
| ✅ UPDOWN_GBM_15M_TARDIO#DOGE | 1308 | +0.218 | +1073.87€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#DOGE#15min | 1308 | +0.218 | +1073.87€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#ETH | 4374 | +0.216 | +2730.53€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#ETH#15min | 4374 | +0.216 | +2730.53€ | 1 | 21 |
| ✅ UPDOWN_GBM_15M_TARDIO#SOL | 8938 | -0.057 | +1381.52€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#SOL#15min | 8938 | -0.057 | +1381.52€ | 5 | 6 |
| ✅ UPDOWN_GBM_15M_TARDIO#XRP | 8726 | -0.052 | +1776.77€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#XRP#15min | 8726 | -0.052 | +1776.77€ | 4 | 6 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7 | 410 | +0.063 | +48.55€ | 0 | 10 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7#15min | 410 | +0.063 | +48.55€ | 0 | 0 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7#ETH | 410 | +0.063 | +48.55€ | 0 | 0 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7#ETH#15min | 410 | +0.063 | +48.55€ | 0 | 10 |
| ✅ UPDOWN_GBM_IBS_ALTO | 2113 | +0.284 | +1795.24€ | 0 | 10 |
| ✅ UPDOWN_GBM_IBS_ALTO#15min | 2113 | +0.284 | +1795.24€ | 0 | 0 |
| ✅ UPDOWN_GBM_IBS_ALTO#BTC | 1116 | +0.276 | +882.66€ | 0 | 0 |
| ✅ UPDOWN_GBM_IBS_ALTO#BTC#15min | 1116 | +0.276 | +882.66€ | 0 | 11 |
| ✅ UPDOWN_GBM_IBS_ALTO#ETH | 997 | +0.292 | +912.58€ | 0 | 0 |
| ✅ UPDOWN_GBM_IBS_ALTO#ETH#15min | 997 | +0.292 | +912.58€ | 0 | 9 |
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
| ✅ WEEKLY_PRICE | 5806 | +0.290 | +2438.43€ | 0 | 3 |
| ✅ WEEKLY_PRICE#BTC | 2289 | +0.244 | +336.80€ | 0 | 3 |
| ✅ WEEKLY_PRICE#ETH | 2242 | +0.283 | +900.74€ | 0 | 3 |
| ✅ WEEKLY_PRICE#SOL | 1275 | +0.382 | +1200.89€ | 0 | 1 |