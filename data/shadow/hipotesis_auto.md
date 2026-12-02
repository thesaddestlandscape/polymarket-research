# Hipótesis automáticas — 2026-12-02 23:37 UTC
_Generado por shadow_postmortem.py sobre 1581354 resoluciones (PNL=+228124.68€)_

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
- **PATRÓN** `py_entrada` > `0.68` → IC=+0.207 (n=32621)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.68 (IC base=+0.102)

- **PATRÓN** `libro_liquidez` > `7456.5677` → IC=+0.145 (n=2648)

  - _Acción_: Kelly boost +0.73€ cuando `libro_liquidez` > 7456.5677 (IC base=+0.102)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.127 (n=29493)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.64€ cuando `hora_utc` > 17.0 (IC base=+0.123)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.127 (n=35558)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.63€ cuando `hora_utc` < 7.0 (IC base=+0.123)

- **PATRÓN** `py_entrada` < `0.35` → IC=+0.224 (n=26483)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.35 (IC base=+0.123)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.134 (n=9289)

  - _Acción_: Kelly boost +0.67€ cuando `libro_spread` < 0.01 (IC base=+0.123)

### FAVORITO_CONFIRMADO#BTC#15min
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.176 (n=2288)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.88€ cuando `hora_utc` > 5.0 (IC base=+0.169)

- **PATRÓN** `py_entrada` > `0.755` → IC=+0.358 (n=751)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.755 (IC base=+0.169)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.172 (n=2791)

  - _Acción_: Kelly boost +0.86€ cuando `libro_spread` < 0.01 (IC base=+0.169)

- **PATRÓN** `libro_liquidez` > `16107.9712` → IC=+0.180 (n=726)

  - _Acción_: Kelly boost +0.90€ cuando `libro_liquidez` > 16107.9712 (IC base=+0.169)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.183 (n=1997)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 7.0 (IC base=+0.175)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.178 (n=2231)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.89€ cuando `hora_utc` < 17.0 (IC base=+0.175)

- **PATRÓN** `py_entrada` < `0.265` → IC=+0.328 (n=764)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.265 (IC base=+0.175)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.178 (n=2855)

  - _Acción_: Kelly boost +0.89€ cuando `libro_spread` < 0.01 (IC base=+0.175)

- **PATRÓN** `libro_liquidez` > `15900.7734` → IC=+0.182 (n=738)

  - _Acción_: Kelly boost +0.91€ cuando `libro_liquidez` > 15900.7734 (IC base=+0.175)

### FAVORITO_CONFIRMADO#BTC#60min
- **FILTRO** `py_entrada` < `0.55` → IC=-0.337 (n=96)

  - _Acción_: SKIP cuando `py_entrada` < 0.55
  - _Potencial_: sin este filtro IC_bueno=+0.088 (n=2601)

- **PATRÓN** `py_entrada` > `0.62` → IC=+0.175 (n=675)

  - _Acción_: Kelly boost +0.88€ cuando `py_entrada` > 0.62 (IC base=+0.073)

- **PATRÓN** `py_entrada` < `0.45` → IC=+0.124 (n=2379)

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

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.199 (n=2917)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.99€ cuando `hora_utc` > 7.0 (IC base=+0.189)

- **PATRÓN** `py_entrada` < `0.275` → IC=+0.333 (n=1045)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.275 (IC base=+0.189)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.194 (n=3356)

  - _Acción_: Kelly boost +0.97€ cuando `libro_spread` < 0.01 (IC base=+0.189)

### FAVORITO_CONFIRMADO#ETH#60min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.135 (n=518)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.67€ cuando `hora_utc` > 18.0 (IC base=+0.132)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.138 (n=1039)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.69€ cuando `hora_utc` < 11.0 (IC base=+0.132)

- **PATRÓN** `py_entrada` > `0.65` → IC=+0.239 (n=711)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.65 (IC base=+0.132)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.141 (n=1244)

  - _Acción_: Kelly boost +0.71€ cuando `libro_spread` < 0.01 (IC base=+0.132)

- **PATRÓN** `libro_liquidez` > `2034.214` → IC=+0.132 (n=1034)

  - _Acción_: Kelly boost +0.66€ cuando `libro_liquidez` > 2034.214 (IC base=+0.132)

- **PATRÓN** `libro_liquidez` > `4398.6513` → IC=+0.150 (n=158)

  - _Acción_: Kelly boost +0.75€ cuando `libro_liquidez` > 4398.6513 (IC base=+0.078)

### FAVORITO_CONFIRMADO#SOL#15min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.246 (n=1018)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.226)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.227 (n=2078)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 12.0 (IC base=+0.226)

- **PATRÓN** `py_entrada` > `0.83` → IC=+0.421 (n=1425)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.83 (IC base=+0.226)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.142 (n=766)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.71€ cuando `hora_utc` > 15.0 (IC base=+0.140)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.150 (n=782)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.75€ cuando `hora_utc` < 7.0 (IC base=+0.140)

- **PATRÓN** `py_entrada` < `0.315` → IC=+0.295 (n=558)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.315 (IC base=+0.140)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.141 (n=989)

  - _Acción_: Kelly boost +0.70€ cuando `libro_spread` < 0.01 (IC base=+0.140)

### FAVORITO_CONFIRMADO#SOL#60min
- **FILTRO** `py_entrada` < `0.55` → IC=-0.306 (n=153)

  - _Acción_: SKIP cuando `py_entrada` < 0.55
  - _Potencial_: sin este filtro IC_bueno=+0.169 (n=532)

- **PATRÓN** `py_entrada` > `0.55` → IC=+0.169 (n=532)

  - _Acción_: Kelly boost +0.84€ cuando `py_entrada` > 0.55 (IC base=+0.062)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.144 (n=596)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.72€ cuando `hora_utc` > 17.0 (IC base=+0.124)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.134 (n=1144)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.67€ cuando `hora_utc` < 12.0 (IC base=+0.124)

- **PATRÓN** `py_entrada` < `0.325` → IC=+0.257 (n=537)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.325 (IC base=+0.124)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION
- **FILTRO** `hora_utc` > `10.0` → IC=-0.295 (n=76)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 10.0
  - _Potencial_: sin este filtro IC_bueno=-0.237 (n=158)

- **FILTRO** `libro_liquidez` < `8957.4571` → IC=-0.263 (n=175)

  - _Acción_: SKIP cuando `libro_liquidez` < 8957.4571
  - _Potencial_: sin este filtro IC_bueno=-0.238 (n=59)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.195 (n=27972)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.97€ cuando `hora_utc` > 6.0 (IC base=+0.190)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.190 (n=24869)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.95€ cuando `hora_utc` < 15.0 (IC base=+0.190)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.216 (n=9443)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.190)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.336 (n=363)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.190)

- **PATRÓN** `libro_liquidez` > `5024.6381` → IC=+0.335 (n=258)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 5024.6381 (IC base=+0.190)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BNB#15min
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.159 (n=6737)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.80€ cuando `hora_utc` > 5.0 (IC base=+0.155)

- **PATRÓN** `py_entrada` < `0.75` → IC=+0.171 (n=6688)

  - _Acción_: Kelly boost +0.85€ cuando `py_entrada` < 0.75 (IC base=+0.155)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BTC#15min
- **FILTRO** `hora_utc` > `11.0` → IC=-0.380 (n=23)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 11.0
  - _Potencial_: sin este filtro IC_bueno=-0.247 (n=89)

- **FILTRO** `py_entrada` > `0.805` → IC=-0.417 (n=22)

  - _Acción_: SKIP cuando `py_entrada` > 0.805
  - _Potencial_: sin este filtro IC_bueno=-0.239 (n=90)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.207 (n=4269)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.202)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.206 (n=2840)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.202)

- **PATRÓN** `py_entrada` > `0.72` → IC=+0.244 (n=1984)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.72 (IC base=+0.202)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#DOGE#15min
- **PATRÓN** `hora_utc` > `6.0` → IC=+0.180 (n=6192)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.90€ cuando `hora_utc` > 6.0 (IC base=+0.172)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.172 (n=5516)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.86€ cuando `hora_utc` < 15.0 (IC base=+0.172)

- **PATRÓN** `py_entrada` < `0.73` → IC=+0.174 (n=6662)

  - _Acción_: Kelly boost +0.87€ cuando `py_entrada` < 0.73 (IC base=+0.172)

- **PATRÓN** `py_entrada` > `0.71` → IC=+0.180 (n=5150)

  - _Acción_: Kelly boost +0.90€ cuando `py_entrada` > 0.71 (IC base=+0.172)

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
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.185 (n=6377)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.92€ cuando `hora_utc` > 5.0 (IC base=+0.183)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.187 (n=4045)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.94€ cuando `hora_utc` < 11.0 (IC base=+0.183)

- **PATRÓN** `py_entrada` > `0.73` → IC=+0.198 (n=2029)

  - _Acción_: Kelly boost +0.99€ cuando `py_entrada` > 0.73 (IC base=+0.183)

### FAVORITO_CONFIRMADO_15MIN_EXTREMO
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.430 (n=1102)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.426)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.426 (n=1094)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 17.0 (IC base=+0.426)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.439 (n=1109)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.426)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.431 (n=1159)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.426)

- **PATRÓN** `libro_liquidez` > `14062.3523` → IC=+0.453 (n=356)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 14062.3523 (IC base=+0.426)

### FAVORITO_CONFIRMADO_15MIN_EXTREMO#BTC#15min
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.440 (n=484)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.440)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.443 (n=473)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 17.0 (IC base=+0.440)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.451 (n=507)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.440)

- **PATRÓN** `libro_liquidez` > `15264.989` → IC=+0.448 (n=306)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 15264.989 (IC base=+0.440)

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
- **PATRÓN** `hora_utc` > `7.0` → IC=+0.416 (n=188)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 7.0 (IC base=+0.404)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.402 (n=181)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.404)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.421 (n=189)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.404)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION
- **FILTRO** `hora_utc` > `14.0` → IC=-0.324 (n=15)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 14.0
  - _Potencial_: sin este filtro IC_bueno=-0.250 (n=38)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.333 (n=16)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.244 (n=37)

- **FILTRO** `libro_liquidez` < `6428.7632` → IC=-0.281 (n=39)

  - _Acción_: SKIP cuando `libro_liquidez` < 6428.7632
  - _Potencial_: sin este filtro IC_bueno=-0.250 (n=14)

- **PATRÓN** `hora_utc` > `18.0` → IC=+0.209 (n=33125)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.199)

- **PATRÓN** `py_entrada` > `0.75` → IC=+0.237 (n=37585)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.75 (IC base=+0.199)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB#5min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.181 (n=5785)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 18.0 (IC base=+0.174)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.175 (n=12360)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.87€ cuando `hora_utc` < 12.0 (IC base=+0.174)

- **PATRÓN** `py_entrada` > `0.71` → IC=+0.183 (n=17904)

  - _Acción_: Kelly boost +0.92€ cuando `py_entrada` > 0.71 (IC base=+0.174)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BTC#5min
- **PATRÓN** `hora_utc` > `6.0` → IC=+0.227 (n=16064)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.224)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.277 (n=6669)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.224)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#DOGE#5min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.197 (n=5671)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.98€ cuando `hora_utc` > 18.0 (IC base=+0.180)

- **PATRÓN** `py_entrada` > `0.72` → IC=+0.196 (n=13560)

  - _Acción_: Kelly boost +0.98€ cuando `py_entrada` > 0.72 (IC base=+0.180)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#ETH#5min
- **FILTRO** `py_entrada` < `0.855` → IC=-0.357 (n=19)

  - _Acción_: SKIP cuando `py_entrada` < 0.855
  - _Potencial_: sin este filtro IC_bueno=-0.167 (n=7)

- **PATRÓN** `hora_utc` > `18.0` → IC=+0.228 (n=5402)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.218)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.223 (n=6184)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.218)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.259 (n=6487)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.218)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#SOL#5min
- **FILTRO** `py_entrada` < `0.775` → IC=-0.206 (n=15)

  - _Acción_: SKIP cuando `py_entrada` < 0.775
  - _Potencial_: sin este filtro IC_bueno=-0.167 (n=10)

- **FILTRO** `libro_liquidez` < `3197.0694` → IC=-0.278 (n=16)

  - _Acción_: SKIP cuando `libro_liquidez` < 3197.0694
  - _Potencial_: sin este filtro IC_bueno=-0.045 (n=9)

- **PATRÓN** `hora_utc` > `18.0` → IC=+0.217 (n=5454)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.206)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.252 (n=6789)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.206)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#XRP#5min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.204 (n=5513)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.196)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.199 (n=6404)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.196)

- **PATRÓN** `py_entrada` > `0.75` → IC=+0.243 (n=6453)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.75 (IC base=+0.196)

### FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA
- **PATRÓN** `py_entrada` < `0.38` → IC=+0.196 (n=13786)

  - _Acción_: Kelly boost +0.98€ cuando `py_entrada` < 0.38 (IC base=+0.117)

- **PATRÓN** `restante_min` > `4.96` → IC=+0.140 (n=15316)

  - _Acción_: Kelly boost +0.70€ cuando `restante_min` > 4.96 (IC base=+0.117)

- **PATRÓN** `lag_apertura_s` < `2.28` → IC=+0.142 (n=12939)

  - _Acción_: Kelly boost +0.71€ cuando `lag_apertura_s` < 2.28 (IC base=+0.117)

### FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#DOGE#5min
- **PATRÓN** `py_entrada` < `0.38` → IC=+0.197 (n=6679)

  - _Acción_: Kelly boost +0.98€ cuando `py_entrada` < 0.38 (IC base=+0.118)

- **PATRÓN** `restante_min` > `4.96` → IC=+0.144 (n=6986)

  - _Acción_: Kelly boost +0.72€ cuando `restante_min` > 4.96 (IC base=+0.118)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.126 (n=8548)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.63€ cuando `hora_utc` < 7.0 (IC base=+0.118)

- **PATRÓN** `lag_apertura_s` < `3.67` → IC=+0.143 (n=8469)

  - _Acción_: Kelly boost +0.72€ cuando `lag_apertura_s` < 3.67 (IC base=+0.118)

### FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#XRP#5min
- **PATRÓN** `py_entrada` < `0.38` → IC=+0.196 (n=7107)

  - _Acción_: Kelly boost +0.98€ cuando `py_entrada` < 0.38 (IC base=+0.116)

- **PATRÓN** `restante_min` > `4.95` → IC=+0.136 (n=9206)

  - _Acción_: Kelly boost +0.68€ cuando `restante_min` > 4.95 (IC base=+0.116)

- **PATRÓN** `lag_apertura_s` < `2.83` → IC=+0.136 (n=8540)

  - _Acción_: Kelly boost +0.68€ cuando `lag_apertura_s` < 2.83 (IC base=+0.116)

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
  - _Potencial_: sin este filtro IC_bueno=-0.153 (n=168)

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
  - _Potencial_: sin este filtro IC_bueno=-0.153 (n=168)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.302 (n=225)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.255)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.272 (n=497)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.255)

- **PATRÓN** `libro_liquidez` > `1362.2836` → IC=+0.286 (n=391)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1362.2836 (IC base=+0.255)

### GBM_LATE_15M
- **PATRÓN** `drift_60min` |x|≤ `0.5114` → IC=+0.139 (n=22202)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.69€ cuando `drift_60min` |x|≤ 0.5114 (IC base=+0.124)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.128 (n=22503)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.64€ cuando `hora_utc` > 6.0 (IC base=+0.124)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.127 (n=15416)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.63€ cuando `hora_utc` < 12.0 (IC base=+0.124)

- **PATRÓN** `ibs_20min` > `0.9712` → IC=+0.245 (n=7403)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9712 (IC base=+0.124)

- **PATRÓN** `dist_vwap_pct` > `0.8852` → IC=+0.286 (n=1205)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.8852 (IC base=+0.124)

- **PATRÓN** `sigma_ewma_delta_pct` > `3.454` → IC=+0.189 (n=11169)

  - _Acción_: Kelly boost +0.94€ cuando `sigma_ewma_delta_pct` > 3.454 (IC base=+0.124)

- **PATRÓN** `volumen_regimen` > `0.691` → IC=+0.263 (n=6100)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.691 (IC base=+0.124)

- **PATRÓN** `volumen_pendiente_norm` > `0.3056` → IC=+0.253 (n=2317)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3056 (IC base=+0.124)

- **PATRÓN** `volumen_spike_ratio` > `2.7696` → IC=+0.232 (n=5387)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7696 (IC base=+0.124)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.141 (n=10492)

  - _Acción_: Kelly boost +0.70€ cuando `libro_spread` < 0.01 (IC base=+0.124)

- **PATRÓN** `libro_liquidez` > `5183.0343` → IC=+0.148 (n=7401)

  - _Acción_: Kelly boost +0.74€ cuando `libro_liquidez` > 5183.0343 (IC base=+0.124)

- **PATRÓN** `sigma_h` < `0.0057` → IC=+0.127 (n=10663)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.64€ cuando `sigma_h` < 0.0057 (IC base=+0.088)

- **PATRÓN** `ibs_20min` < `0.5638` → IC=+0.144 (n=28096)

  - _Acción_: Kelly boost +0.72€ cuando `ibs_20min` < 0.5638 (IC base=+0.088)

- **PATRÓN** `dist_vwap_pct` > `0.6824` → IC=+0.193 (n=1881)

  - _Acción_: Kelly boost +0.97€ cuando `dist_vwap_pct` > 0.6824 (IC base=+0.088)

- **PATRÓN** `dist_vwap_pct` < `0.181` → IC=+0.195 (n=11586)

  - _Acción_: Kelly boost +0.97€ cuando `dist_vwap_pct` < 0.181 (IC base=+0.088)

- **PATRÓN** `volumen_regimen` < `0.6902` → IC=+0.200 (n=5164)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6902 (IC base=+0.088)

- **PATRÓN** `volumen_pendiente_norm` > `0.2981` → IC=+0.232 (n=2861)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2981 (IC base=+0.088)

- **PATRÓN** `volumen_spike_ratio` > `2.3037` → IC=+0.215 (n=9053)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.3037 (IC base=+0.088)

- **PATRÓN** `ballena_activa_n` < `98.0` → IC=+0.228 (n=19982)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 98.0 (IC base=+0.088)

### GBM_LATE_15M#BNB#15min
- **PATRÓN** `sigma_h` > `0.0085` → IC=+0.230 (n=3148)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0085 (IC base=+0.209)

- **PATRÓN** `drift_60min` |x|≤ `0.3065` → IC=+0.211 (n=4151)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.3065 (IC base=+0.209)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.220 (n=2309)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.209)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.212 (n=3146)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.209)

- **PATRÓN** `ibs_20min` > `0.981` → IC=+0.269 (n=2140)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.981 (IC base=+0.209)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.806` → IC=+0.288 (n=1124)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.806 (IC base=+0.209)

- **PATRÓN** `volumen_pendiente_norm` > `0.2352` → IC=+0.254 (n=823)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2352 (IC base=+0.209)

- **PATRÓN** `volumen_spike_ratio` > `2.2962` → IC=+0.221 (n=2059)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2962 (IC base=+0.209)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.220 (n=4777)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.209)

- **PATRÓN** `libro_liquidez` > `2060.3986` → IC=+0.216 (n=1573)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2060.3986 (IC base=+0.209)

- **PATRÓN** `sigma_h` < `0.0083` → IC=+0.240 (n=2884)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0083 (IC base=+0.237)

- **PATRÓN** `sigma_h` > `0.0066` → IC=+0.239 (n=3851)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0066 (IC base=+0.237)

- **PATRÓN** `drift_60min` |x|≤ `0.0979` → IC=+0.269 (n=1439)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0979 (IC base=+0.237)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.246 (n=1610)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.237)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.240 (n=1969)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.237)

- **PATRÓN** `ibs_20min` < `0.4841` → IC=+0.253 (n=3792)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4841 (IC base=+0.237)

- **PATRÓN** `volumen_pendiente_norm` < `0.0731` → IC=+0.240 (n=3741)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0731 (IC base=+0.237)

- **PATRÓN** `volumen_pendiente_norm` > `0.2917` → IC=+0.256 (n=580)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2917 (IC base=+0.237)

- **PATRÓN** `volumen_spike_ratio` > `1.8641` → IC=+0.243 (n=2756)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8641 (IC base=+0.237)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.240 (n=4507)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.237)

### GBM_LATE_15M#BTC#15min
- **PATRÓN** `sigma_h` < `0.0033` → IC=+0.231 (n=1361)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0033 (IC base=+0.218)

- **PATRÓN** `drift_60min` |x|≤ `0.1196` → IC=+0.240 (n=1792)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1196 (IC base=+0.218)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.229 (n=4270)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.218)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.219 (n=2908)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 12.0 (IC base=+0.218)

- **PATRÓN** `ibs_20min` > `0.8839` → IC=+0.247 (n=1357)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8839 (IC base=+0.218)

- **PATRÓN** `dist_vwap_pct` > `0.2081` → IC=+0.224 (n=1746)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2081 (IC base=+0.218)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.634` → IC=+0.263 (n=575)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 10.634 (IC base=+0.218)

- **PATRÓN** `volumen_regimen` < `0.854` → IC=+0.219 (n=2713)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.854 (IC base=+0.218)

- **PATRÓN** `volumen_regimen` > `0.6246` → IC=+0.223 (n=4069)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6246 (IC base=+0.218)

- **PATRÓN** `volumen_pendiente_norm` > `0.2785` → IC=+0.264 (n=562)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2785 (IC base=+0.218)

- **PATRÓN** `volumen_spike_ratio` > `2.455` → IC=+0.239 (n=1341)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.455 (IC base=+0.218)

- **PATRÓN** `libro_liquidez` > `14108.3511` → IC=+0.219 (n=1845)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 14108.3511 (IC base=+0.218)

- **PATRÓN** `sigma_h` < `0.0039` → IC=+0.179 (n=1950)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.90€ cuando `sigma_h` < 0.0039 (IC base=+0.137)

- **PATRÓN** `drift_60min` |x|≤ `0.0859` → IC=+0.163 (n=1475)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.81€ cuando `drift_60min` |x|≤ 0.0859 (IC base=+0.137)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.153 (n=1657)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.77€ cuando `hora_utc` > 17.0 (IC base=+0.137)

- **PATRÓN** `ibs_20min` < `0.3632` → IC=+0.202 (n=2946)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3632 (IC base=+0.137)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.593` → IC=+0.148 (n=694)

  - _Acción_: Kelly boost +0.74€ cuando `sigma_ewma_delta_pct` > 10.593 (IC base=+0.137)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.949` → IC=+0.142 (n=4075)

  - _Acción_: Kelly boost +0.71€ cuando `sigma_ewma_delta_pct` < 3.949 (IC base=+0.137)

- **PATRÓN** `volumen_regimen` < `0.6251` → IC=+0.159 (n=1473)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_regimen` < 0.6251 (IC base=+0.137)

- **PATRÓN** `volumen_pendiente_norm` > `0.0981` → IC=+0.162 (n=1593)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_pendiente_norm` > 0.0981 (IC base=+0.137)

- **PATRÓN** `volumen_spike_ratio` < `2.4604` → IC=+0.143 (n=4285)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_spike_ratio` < 2.4604 (IC base=+0.137)

- **PATRÓN** `volumen_spike_ratio` > `1.7966` → IC=+0.140 (n=2857)

  - _Acción_: Kelly boost +0.70€ cuando `volumen_spike_ratio` > 1.7966 (IC base=+0.137)

- **PATRÓN** `ballena_activa_n` < `163.0` → IC=+0.190 (n=1422)

  - _Acción_: Kelly boost +0.95€ cuando `ballena_activa_n` < 163.0 (IC base=+0.137)

### GBM_LATE_15M#DOGE#15min
- **PATRÓN** `sigma_h` > `0.0119` → IC=+0.213 (n=2268)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0119 (IC base=+0.194)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.202 (n=5265)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.194)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.250 (n=1941)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.194)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.871` → IC=+0.277 (n=1112)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.871 (IC base=+0.194)

- **PATRÓN** `volumen_pendiente_norm` > `0.3519` → IC=+0.226 (n=652)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3519 (IC base=+0.194)

- **PATRÓN** `volumen_spike_ratio` > `2.7535` → IC=+0.208 (n=2217)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7535 (IC base=+0.194)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.198 (n=5694)

  - _Acción_: Kelly boost +0.99€ cuando `libro_spread` < 0.04 (IC base=+0.194)

- **PATRÓN** `libro_liquidez` > `1906.3184` → IC=+0.200 (n=2264)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1906.3184 (IC base=+0.194)

- **PATRÓN** `sigma_h` < `0.0083` → IC=+0.225 (n=2070)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0083 (IC base=+0.218)

- **PATRÓN** `sigma_h` > `0.0075` → IC=+0.220 (n=4701)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0075 (IC base=+0.218)

- **PATRÓN** `drift_60min` |x|≤ `0.1852` → IC=+0.230 (n=2068)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1852 (IC base=+0.218)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.240 (n=1775)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.218)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.225 (n=2129)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.218)

- **PATRÓN** `ibs_20min` < `0.0578` → IC=+0.263 (n=1566)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0578 (IC base=+0.218)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.553` → IC=+0.267 (n=496)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.553 (IC base=+0.218)

- **PATRÓN** `volumen_pendiente_norm` > `0.346` → IC=+0.248 (n=684)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.346 (IC base=+0.218)

- **PATRÓN** `volumen_spike_ratio` > `3.324` → IC=+0.238 (n=1516)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 3.324 (IC base=+0.218)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.224 (n=2048)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.218)

- **PATRÓN** `libro_liquidez` > `1994.7576` → IC=+0.219 (n=1566)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1994.7576 (IC base=+0.218)

### GBM_LATE_15M#ETH#15min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.174 (n=302)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.074 (n=5994)

- **PATRÓN** `sigma_h` < `0.0048` → IC=+0.128 (n=1077)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.64€ cuando `sigma_h` < 0.0048 (IC base=+0.072)

- **PATRÓN** `ibs_20min` > `0.9396` → IC=+0.247 (n=815)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9396 (IC base=+0.072)

- **PATRÓN** `dist_vwap_pct` > `0.165` → IC=+0.350 (n=565)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.165 (IC base=+0.072)

- **PATRÓN** `dist_vwap_pct` < `0.3807` → IC=+0.342 (n=977)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.3807 (IC base=+0.072)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.218` → IC=+0.217 (n=1805)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.218 (IC base=+0.072)

- **PATRÓN** `volumen_regimen` < `0.8639` → IC=+0.341 (n=679)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8639 (IC base=+0.072)

- **PATRÓN** `volumen_regimen` > `1.0882` → IC=+0.362 (n=462)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0882 (IC base=+0.072)

- **PATRÓN** `volumen_pendiente_norm` < `0.1677` → IC=+0.341 (n=835)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1677 (IC base=+0.072)

- **PATRÓN** `volumen_pendiente_norm` > `0.3054` → IC=+0.361 (n=278)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3054 (IC base=+0.072)

- **PATRÓN** `volumen_spike_ratio` < `1.4257` → IC=+0.359 (n=332)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4257 (IC base=+0.072)

- **PATRÓN** `volumen_spike_ratio` > `2.3001` → IC=+0.352 (n=452)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.3001 (IC base=+0.072)

- **PATRÓN** `ballena_activa_n` < `143.0` → IC=+0.347 (n=1006)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 143.0 (IC base=+0.072)

- **PATRÓN** `ibs_20min` < `0.0871` → IC=+0.187 (n=1575)

  - _Acción_: Kelly boost +0.93€ cuando `ibs_20min` < 0.0871 (IC base=+0.062)

- **PATRÓN** `dist_vwap_pct` > `0.373` → IC=+0.164 (n=762)

  - _Acción_: Kelly boost +0.82€ cuando `dist_vwap_pct` > 0.373 (IC base=+0.062)

- **PATRÓN** `dist_vwap_pct` < `0.1585` → IC=+0.158 (n=2981)

  - _Acción_: Kelly boost +0.79€ cuando `dist_vwap_pct` < 0.1585 (IC base=+0.062)

- **PATRÓN** `volumen_regimen` < `0.8234` → IC=+0.164 (n=2072)

  - _Acción_: Kelly boost +0.82€ cuando `volumen_regimen` < 0.8234 (IC base=+0.062)

- **PATRÓN** `volumen_regimen` > `0.6682` → IC=+0.157 (n=2776)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_regimen` > 0.6682 (IC base=+0.062)

- **PATRÓN** `volumen_pendiente_norm` > `0.2783` → IC=+0.203 (n=392)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2783 (IC base=+0.062)

- **PATRÓN** `volumen_spike_ratio` > `2.1513` → IC=+0.171 (n=1359)

  - _Acción_: Kelly boost +0.85€ cuando `volumen_spike_ratio` > 2.1513 (IC base=+0.062)

### GBM_LATE_15M#SOL#15min
- **FILTRO** `hora_utc` < `17.0` → IC=-0.165 (n=174)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 17.0
  - _Potencial_: sin este filtro IC_bueno=+0.059 (n=981)

- **FILTRO** `ibs_20min` > `0.1892` → IC=-0.124 (n=5911)

  - _Acción_: SKIP cuando `ibs_20min` > 0.1892
  - _Potencial_: sin este filtro IC_bueno=+0.160 (n=2912)

- **FILTRO** `sigma_ewma_delta_pct` > `8.348` → IC=-0.228 (n=957)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 8.348
  - _Potencial_: sin este filtro IC_bueno=-0.006 (n=7866)

- **PATRÓN** `ibs_20min` > `0.75` → IC=+0.181 (n=396)

  - _Acción_: Kelly boost +0.90€ cuando `ibs_20min` > 0.75 (IC base=+0.025)

- **PATRÓN** `dist_vwap_pct` > `0.9734` → IC=+0.273 (n=108)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.9734 (IC base=+0.025)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.158` → IC=+0.138 (n=393)

  - _Acción_: Kelly boost +0.69€ cuando `sigma_ewma_delta_pct` > 2.158 (IC base=+0.025)

- **PATRÓN** `volumen_regimen` > `0.9981` → IC=+0.320 (n=120)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.9981 (IC base=+0.025)

- **PATRÓN** `volumen_pendiente_norm` < `0.1624` → IC=+0.271 (n=391)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1624 (IC base=+0.025)

- **PATRÓN** `volumen_spike_ratio` < `1.8068` → IC=+0.281 (n=236)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.8068 (IC base=+0.025)

- **PATRÓN** `volumen_spike_ratio` > `1.4528` → IC=+0.258 (n=353)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.4528 (IC base=+0.025)

- **PATRÓN** `ibs_20min` < `0.1892` → IC=+0.160 (n=2912)

  - _Acción_: Kelly boost +0.80€ cuando `ibs_20min` < 0.1892 (IC base=-0.030)

- **PATRÓN** `dist_vwap_pct` > `0.8302` → IC=+0.301 (n=169)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.8302 (IC base=-0.030)

- **PATRÓN** `volumen_regimen` < `0.6921` → IC=+0.309 (n=594)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6921 (IC base=-0.030)

- **PATRÓN** `volumen_pendiente_norm` > `0.0789` → IC=+0.322 (n=616)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0789 (IC base=-0.030)

- **PATRÓN** `volumen_spike_ratio` < `1.8171` → IC=+0.309 (n=852)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.8171 (IC base=-0.030)

- **PATRÓN** `volumen_spike_ratio` > `1.536` → IC=+0.303 (n=1141)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.536 (IC base=-0.030)

### GBM_LATE_15M#XRP#15min
- **FILTRO** `libro_spread` > `0.03` → IC=-0.178 (n=1549)

  - _Acción_: SKIP cuando `libro_spread` > 0.03
  - _Potencial_: sin este filtro IC_bueno=-0.023 (n=5266)

- **FILTRO** `ibs_20min` > `0.7156` → IC=-0.186 (n=2387)

  - _Acción_: SKIP cuando `ibs_20min` > 0.7156
  - _Potencial_: sin este filtro IC_bueno=+0.073 (n=7166)

- **PATRÓN** `ibs_20min` > `0.7879` → IC=+0.146 (n=2318)

  - _Acción_: Kelly boost +0.73€ cuando `ibs_20min` > 0.7879 (IC base=-0.058)

- **PATRÓN** `dist_vwap_pct` > `0.4566` → IC=+0.332 (n=475)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.4566 (IC base=-0.058)

- **PATRÓN** `volumen_regimen` > `0.7043` → IC=+0.307 (n=1235)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.7043 (IC base=-0.058)

- **PATRÓN** `volumen_pendiente_norm` > `0.3091` → IC=+0.310 (n=182)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3091 (IC base=-0.058)

- **PATRÓN** `volumen_spike_ratio` > `1.9098` → IC=+0.300 (n=904)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.9098 (IC base=-0.058)

- **PATRÓN** `dist_vwap_pct` > `1.1009` → IC=+0.292 (n=330)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.1009 (IC base=+0.008)

- **PATRÓN** `volumen_regimen` < `0.7115` → IC=+0.271 (n=1260)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.7115 (IC base=+0.008)

- **PATRÓN** `volumen_regimen` > `1.2102` → IC=+0.277 (n=954)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2102 (IC base=+0.008)

- **PATRÓN** `volumen_pendiente_norm` > `0.2421` → IC=+0.282 (n=521)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2421 (IC base=+0.008)

- **PATRÓN** `volumen_spike_ratio` > `1.8578` → IC=+0.266 (n=1819)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8578 (IC base=+0.008)

### GBM_LATE_15M_ESPACIO_ATR
- **PATRÓN** `sigma_h` > `0.0112` → IC=+0.185 (n=9754)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.93€ cuando `sigma_h` > 0.0112 (IC base=+0.087)

- **PATRÓN** `ibs_20min` > `0.8664` → IC=+0.285 (n=13242)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8664 (IC base=+0.087)

- **PATRÓN** `dist_vwap_pct` > `0.9985` → IC=+0.302 (n=2009)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.9985 (IC base=+0.087)

- **PATRÓN** `sigma_ewma_delta_pct` > `3.439` → IC=+0.168 (n=13201)

  - _Acción_: Kelly boost +0.84€ cuando `sigma_ewma_delta_pct` > 3.439 (IC base=+0.087)

- **PATRÓN** `volumen_regimen` > `0.69` → IC=+0.278 (n=9827)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.69 (IC base=+0.087)

- **PATRÓN** `volumen_pendiente_norm` > `0.2965` → IC=+0.297 (n=2457)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2965 (IC base=+0.087)

- **PATRÓN** `volumen_spike_ratio` > `2.687` → IC=+0.290 (n=5684)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.687 (IC base=+0.087)

- **PATRÓN** `ballena_activa_n` < `87.0` → IC=+0.309 (n=16713)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 87.0 (IC base=+0.087)

- **PATRÓN** `sigma_h` > `0.0073` → IC=+0.135 (n=18989)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.67€ cuando `sigma_h` > 0.0073 (IC base=+0.089)

- **PATRÓN** `ibs_20min` < `0.5149` → IC=+0.175 (n=25054)

  - _Acción_: Kelly boost +0.87€ cuando `ibs_20min` < 0.5149 (IC base=+0.089)

- **PATRÓN** `volumen_regimen` < `0.6887` → IC=+0.279 (n=4330)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6887 (IC base=+0.089)

- **PATRÓN** `volumen_regimen` > `1.1855` → IC=+0.287 (n=3280)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.1855 (IC base=+0.089)

- **PATRÓN** `volumen_pendiente_norm` > `0.2983` → IC=+0.319 (n=2156)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2983 (IC base=+0.089)

- **PATRÓN** `volumen_spike_ratio` < `1.461` → IC=+0.300 (n=4890)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.461 (IC base=+0.089)

- **PATRÓN** `volumen_spike_ratio` > `2.2982` → IC=+0.305 (n=6651)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2982 (IC base=+0.089)

- **PATRÓN** `ballena_activa_n` < `69.0` → IC=+0.311 (n=14692)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 69.0 (IC base=+0.089)

### GBM_LATE_15M_ESPACIO_ATR#BNB#15min
- **FILTRO** `ibs_20min` < `0.8279` → IC=-0.156 (n=5144)

  - _Acción_: SKIP cuando `ibs_20min` < 0.8279
  - _Potencial_: sin este filtro IC_bueno=+0.321 (n=2651)

- **FILTRO** `ibs_20min` > `0.6977` → IC=-0.245 (n=1791)

  - _Acción_: SKIP cuando `ibs_20min` > 0.6977
  - _Potencial_: sin este filtro IC_bueno=+0.065 (n=5377)

- **FILTRO** `sigma_ewma_delta_pct` > `4.051` → IC=-0.244 (n=1496)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 4.051
  - _Potencial_: sin este filtro IC_bueno=+0.049 (n=5672)

- **PATRÓN** `ibs_20min` > `0.8279` → IC=+0.321 (n=2651)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8279 (IC base=+0.006)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.155` → IC=+0.176 (n=2902)

  - _Acción_: Kelly boost +0.88€ cuando `sigma_ewma_delta_pct` > 2.155 (IC base=+0.006)

- **PATRÓN** `volumen_pendiente_norm` > `0.2317` → IC=+0.333 (n=500)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2317 (IC base=+0.006)

- **PATRÓN** `volumen_spike_ratio` < `1.4503` → IC=+0.297 (n=817)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4503 (IC base=+0.006)

- **PATRÓN** `volumen_spike_ratio` > `2.2425` → IC=+0.319 (n=1110)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2425 (IC base=+0.006)

- **PATRÓN** `ibs_20min` < `0.1702` → IC=+0.172 (n=1797)

  - _Acción_: Kelly boost +0.86€ cuando `ibs_20min` < 0.1702 (IC base=-0.013)

- **PATRÓN** `volumen_pendiente_norm` < `0.1581` → IC=+0.386 (n=1678)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1581 (IC base=-0.013)

- **PATRÓN** `volumen_spike_ratio` < `1.4368` → IC=+0.404 (n=537)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4368 (IC base=-0.013)

### GBM_LATE_15M_ESPACIO_ATR#BTC#15min
- **PATRÓN** `dist_vwap_pct` > `0.1864` → IC=+0.230 (n=1178)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1864 (IC base=+0.011)

- **PATRÓN** `volumen_regimen` < `1.1951` → IC=+0.215 (n=2854)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.1951 (IC base=+0.011)

- **PATRÓN** `volumen_regimen` > `0.6925` → IC=+0.222 (n=2551)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6925 (IC base=+0.011)

- **PATRÓN** `volumen_pendiente_norm` > `0.2748` → IC=+0.246 (n=384)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2748 (IC base=+0.011)

- **PATRÓN** `volumen_spike_ratio` < `1.4188` → IC=+0.232 (n=941)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4188 (IC base=+0.011)

- **PATRÓN** `volumen_spike_ratio` > `2.473` → IC=+0.223 (n=941)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.473 (IC base=+0.011)

- **PATRÓN** `ballena_activa_n` < `361.0` → IC=+0.231 (n=2824)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 361.0 (IC base=+0.011)

- **PATRÓN** `dist_vwap_pct` < `0.2118` → IC=+0.262 (n=2274)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.2118 (IC base=+0.005)

- **PATRÓN** `volumen_regimen` > `1.0128` → IC=+0.266 (n=964)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0128 (IC base=+0.005)

- **PATRÓN** `volumen_pendiente_norm` > `0.2728` → IC=+0.285 (n=277)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2728 (IC base=+0.005)

- **PATRÓN** `volumen_spike_ratio` > `2.1619` → IC=+0.266 (n=939)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1619 (IC base=+0.005)

- **PATRÓN** `ballena_activa_n` < `194.0` → IC=+0.266 (n=922)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 194.0 (IC base=+0.005)

### GBM_LATE_15M_ESPACIO_ATR#DOGE#15min
- **PATRÓN** `sigma_h` > `0.0099` → IC=+0.316 (n=2648)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0099 (IC base=+0.286)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.294 (n=3984)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.286)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.287 (n=3509)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.286)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.325 (n=2160)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.286)

- **PATRÓN** `sigma_ewma_delta_pct` > `3.364` → IC=+0.307 (n=2479)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 3.364 (IC base=+0.286)

- **PATRÓN** `volumen_pendiente_norm` < `0.1313` → IC=+0.294 (n=3685)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1313 (IC base=+0.286)

- **PATRÓN** `volumen_spike_ratio` > `2.1761` → IC=+0.295 (n=2577)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1761 (IC base=+0.286)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.293 (n=4505)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.286)

- **PATRÓN** `libro_liquidez` > `2000.2476` → IC=+0.299 (n=1321)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2000.2476 (IC base=+0.286)

- **PATRÓN** `sigma_h` > `0.0079` → IC=+0.327 (n=3310)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0079 (IC base=+0.305)

- **PATRÓN** `drift_60min` |x|≤ `0.1895` → IC=+0.325 (n=1631)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1895 (IC base=+0.305)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.321 (n=1425)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.305)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.311 (n=1667)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.305)

- **PATRÓN** `ibs_20min` > `0.1638` → IC=+0.318 (n=2470)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.1638 (IC base=+0.305)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.923` → IC=+0.322 (n=413)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.923 (IC base=+0.305)

- **PATRÓN** `volumen_pendiente_norm` < `0.2005` → IC=+0.306 (n=3690)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.2005 (IC base=+0.305)

- **PATRÓN** `volumen_pendiente_norm` > `0.346` → IC=+0.310 (n=589)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.346 (IC base=+0.305)

- **PATRÓN** `volumen_spike_ratio` > `2.7609` → IC=+0.326 (n=1632)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7609 (IC base=+0.305)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.309 (n=1630)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.305)

- **PATRÓN** `libro_liquidez` > `1993.5362` → IC=+0.318 (n=1235)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1993.5362 (IC base=+0.305)

### GBM_LATE_15M_ESPACIO_ATR#ETH#15min
- **PATRÓN** `dist_vwap_pct` > `0.1646` → IC=+0.238 (n=1330)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1646 (IC base=+0.028)

- **PATRÓN** `dist_vwap_pct` < `0.3917` → IC=+0.231 (n=2774)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.3917 (IC base=+0.028)

- **PATRÓN** `volumen_regimen` < `1.1762` → IC=+0.232 (n=2745)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.1762 (IC base=+0.028)

- **PATRÓN** `volumen_regimen` > `0.6723` → IC=+0.232 (n=2452)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6723 (IC base=+0.028)

- **PATRÓN** `volumen_pendiente_norm` < `0.1634` → IC=+0.233 (n=2886)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1634 (IC base=+0.028)

- **PATRÓN** `volumen_pendiente_norm` > `0.2743` → IC=+0.244 (n=350)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2743 (IC base=+0.028)

- **PATRÓN** `volumen_spike_ratio` < `2.4726` → IC=+0.235 (n=2671)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.4726 (IC base=+0.028)

- **PATRÓN** `volumen_spike_ratio` > `1.5022` → IC=+0.234 (n=2387)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5022 (IC base=+0.028)

- **PATRÓN** `ballena_activa_n` < `118.0` → IC=+0.248 (n=2719)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 118.0 (IC base=+0.028)

- **PATRÓN** `ibs_20min` < `0.0906` → IC=+0.153 (n=1853)

  - _Acción_: Kelly boost +0.76€ cuando `ibs_20min` < 0.0906 (IC base=+0.016)

- **PATRÓN** `volumen_regimen` < `1.1719` → IC=+0.262 (n=2024)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.1719 (IC base=+0.016)

- **PATRÓN** `volumen_regimen` > `0.6058` → IC=+0.259 (n=2024)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6058 (IC base=+0.016)

- **PATRÓN** `volumen_pendiente_norm` < `0.101` → IC=+0.264 (n=1906)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.101 (IC base=+0.016)

- **PATRÓN** `volumen_pendiente_norm` > `0.2317` → IC=+0.280 (n=357)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2317 (IC base=+0.016)

- **PATRÓN** `volumen_spike_ratio` < `1.7954` → IC=+0.283 (n=1303)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.7954 (IC base=+0.016)

- **PATRÓN** `ballena_activa_n` < `99.0` → IC=+0.285 (n=1756)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 99.0 (IC base=+0.016)

### GBM_LATE_15M_ESPACIO_ATR#SOL#15min
- **FILTRO** `ibs_20min` < `0.7568` → IC=-0.245 (n=3000)

  - _Acción_: SKIP cuando `ibs_20min` < 0.7568
  - _Potencial_: sin este filtro IC_bueno=+0.318 (n=3004)

- **FILTRO** `ibs_20min` > `0.6` → IC=-0.235 (n=1383)

  - _Acción_: SKIP cuando `ibs_20min` > 0.6
  - _Potencial_: sin este filtro IC_bueno=+0.171 (n=4268)

- **FILTRO** `sigma_ewma_delta_pct` > `8.217` → IC=-0.255 (n=647)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 8.217
  - _Potencial_: sin este filtro IC_bueno=+0.114 (n=5004)

- **PATRÓN** `ibs_20min` > `0.7568` → IC=+0.318 (n=3004)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.7568 (IC base=+0.037)

- **PATRÓN** `dist_vwap_pct` > `0.2326` → IC=+0.346 (n=1244)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2326 (IC base=+0.037)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.438` → IC=+0.161 (n=2470)

  - _Acción_: Kelly boost +0.80€ cuando `sigma_ewma_delta_pct` > 2.438 (IC base=+0.037)

- **PATRÓN** `volumen_regimen` < `0.8409` → IC=+0.349 (n=1485)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8409 (IC base=+0.037)

- **PATRÓN** `volumen_pendiente_norm` > `0.2779` → IC=+0.361 (n=322)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2779 (IC base=+0.037)

- **PATRÓN** `volumen_spike_ratio` < `1.8034` → IC=+0.356 (n=1446)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.8034 (IC base=+0.037)

- **PATRÓN** `ibs_20min` < `0.6` → IC=+0.171 (n=4268)

  - _Acción_: Kelly boost +0.85€ cuando `ibs_20min` < 0.6 (IC base=+0.071)

- **PATRÓN** `sigma_ewma_delta_pct` < `4.725` → IC=+0.139 (n=4423)

  - _Acción_: Kelly boost +0.69€ cuando `sigma_ewma_delta_pct` < 4.725 (IC base=+0.071)

- **PATRÓN** `volumen_regimen` < `0.6803` → IC=+0.284 (n=1001)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6803 (IC base=+0.071)

- **PATRÓN** `volumen_pendiente_norm` > `0.0729` → IC=+0.301 (n=919)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0729 (IC base=+0.071)

- **PATRÓN** `volumen_spike_ratio` < `2.4762` → IC=+0.276 (n=2212)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.4762 (IC base=+0.071)

- **PATRÓN** `volumen_spike_ratio` > `1.5585` → IC=+0.272 (n=1977)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5585 (IC base=+0.071)

### GBM_LATE_15M_ESPACIO_ATR#XRP#15min
- **PATRÓN** `sigma_h` > `0.0092` → IC=+0.343 (n=3176)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0092 (IC base=+0.312)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.313 (n=3202)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.312)

- **PATRÓN** `hora_utc` < `18.0` → IC=+0.314 (n=3334)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 18.0 (IC base=+0.312)

- **PATRÓN** `ibs_20min` > `0.6471` → IC=+0.333 (n=3174)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.6471 (IC base=+0.312)

- **PATRÓN** `dist_vwap_pct` > `0.2225` → IC=+0.336 (n=1660)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2225 (IC base=+0.312)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.684` → IC=+0.342 (n=1284)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.684 (IC base=+0.312)

- **PATRÓN** `volumen_regimen` > `0.7012` → IC=+0.326 (n=2835)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.7012 (IC base=+0.312)

- **PATRÓN** `volumen_pendiente_norm` > `0.2918` → IC=+0.342 (n=454)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2918 (IC base=+0.312)

- **PATRÓN** `volumen_spike_ratio` > `1.8416` → IC=+0.330 (n=2050)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8416 (IC base=+0.312)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.313 (n=3889)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.312)

- **PATRÓN** `libro_liquidez` > `3012.7394` → IC=+0.322 (n=1058)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3012.7394 (IC base=+0.312)

- **PATRÓN** `sigma_h` > `0.0131` → IC=+0.342 (n=2280)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0131 (IC base=+0.312)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.316 (n=3442)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.312)

- **PATRÓN** `ibs_20min` < `0.3922` → IC=+0.324 (n=3420)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3922 (IC base=+0.312)

- **PATRÓN** `dist_vwap_pct` > `1.2759` → IC=+0.325 (n=397)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.2759 (IC base=+0.312)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.518` → IC=+0.331 (n=453)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.518 (IC base=+0.312)

- **PATRÓN** `volumen_regimen` < `0.6325` → IC=+0.315 (n=1141)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6325 (IC base=+0.312)

- **PATRÓN** `volumen_regimen` > `1.2074` → IC=+0.344 (n=1140)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2074 (IC base=+0.312)

- **PATRÓN** `volumen_pendiente_norm` > `0.2937` → IC=+0.354 (n=478)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2937 (IC base=+0.312)

- **PATRÓN** `volumen_spike_ratio` < `1.4272` → IC=+0.324 (n=1076)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4272 (IC base=+0.312)

- **PATRÓN** `volumen_spike_ratio` > `2.1862` → IC=+0.317 (n=1463)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1862 (IC base=+0.312)

### GBM_LATE_15M_MULTIHORIZONTE
- **PATRÓN** `sigma_h` > `0.0127` → IC=+0.218 (n=7102)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0127 (IC base=+0.172)

- **PATRÓN** `drift_60min` |x|≤ `0.1291` → IC=+0.193 (n=9365)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.96€ cuando `drift_60min` |x|≤ 0.1291 (IC base=+0.172)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.182 (n=22097)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 5.0 (IC base=+0.172)

- **PATRÓN** `ibs_20min` > `0.5323` → IC=+0.228 (n=21283)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.5323 (IC base=+0.172)

- **PATRÓN** `dist_vwap_pct` > `0.1732` → IC=+0.203 (n=7922)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1732 (IC base=+0.172)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.673` → IC=+0.260 (n=4173)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.673 (IC base=+0.172)

- **PATRÓN** `volumen_regimen` < `1.1715` → IC=+0.152 (n=14195)

  - _Acción_: Kelly boost +0.76€ cuando `volumen_regimen` < 1.1715 (IC base=+0.172)

- **PATRÓN** `volumen_regimen` > `0.6173` → IC=+0.150 (n=14196)

  - _Acción_: Kelly boost +0.75€ cuando `volumen_regimen` > 0.6173 (IC base=+0.172)

- **PATRÓN** `volumen_pendiente_norm` > `0.2969` → IC=+0.211 (n=3080)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2969 (IC base=+0.172)

- **PATRÓN** `volumen_spike_ratio` > `2.6345` → IC=+0.187 (n=6920)

  - _Acción_: Kelly boost +0.93€ cuando `volumen_spike_ratio` > 2.6345 (IC base=+0.172)

- **PATRÓN** `ballena_activa_n` < `84.0` → IC=+0.191 (n=20217)

  - _Acción_: Kelly boost +0.96€ cuando `ballena_activa_n` < 84.0 (IC base=+0.172)

- **PATRÓN** `sigma_h` < `0.0063` → IC=+0.195 (n=9383)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.97€ cuando `sigma_h` < 0.0063 (IC base=+0.186)

- **PATRÓN** `drift_60min` |x|≤ `0.0869` → IC=+0.225 (n=7097)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0869 (IC base=+0.186)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.210 (n=7958)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.186)

- **PATRÓN** `ibs_20min` < `0.5294` → IC=+0.237 (n=21290)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.5294 (IC base=+0.186)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.343` → IC=+0.193 (n=3336)

  - _Acción_: Kelly boost +0.96€ cuando `sigma_ewma_delta_pct` > 9.343 (IC base=+0.186)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.477` → IC=+0.192 (n=19047)

  - _Acción_: Kelly boost +0.96€ cuando `sigma_ewma_delta_pct` < 2.477 (IC base=+0.186)

- **PATRÓN** `volumen_regimen` < `0.6973` → IC=+0.174 (n=6625)

  - _Acción_: Kelly boost +0.87€ cuando `volumen_regimen` < 0.6973 (IC base=+0.186)

- **PATRÓN** `volumen_pendiente_norm` > `0.2989` → IC=+0.218 (n=3217)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2989 (IC base=+0.186)

- **PATRÓN** `volumen_spike_ratio` > `2.6645` → IC=+0.197 (n=6803)

  - _Acción_: Kelly boost +0.99€ cuando `volumen_spike_ratio` > 2.6645 (IC base=+0.186)

- **PATRÓN** `ballena_activa_n` < `89.0` → IC=+0.199 (n=20294)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 89.0 (IC base=+0.186)

### GBM_LATE_15M_MULTIHORIZONTE#BNB#15min
- **PATRÓN** `sigma_h` > `0.0087` → IC=+0.246 (n=2333)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0087 (IC base=+0.227)

- **PATRÓN** `drift_60min` |x|≤ `0.0765` → IC=+0.263 (n=1166)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0765 (IC base=+0.227)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.233 (n=3649)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.227)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.228 (n=2362)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.227)

- **PATRÓN** `ibs_20min` > `0.9405` → IC=+0.288 (n=2331)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9405 (IC base=+0.227)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.476` → IC=+0.325 (n=1147)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 6.476 (IC base=+0.227)

- **PATRÓN** `volumen_pendiente_norm` > `0.2847` → IC=+0.282 (n=517)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2847 (IC base=+0.227)

- **PATRÓN** `volumen_spike_ratio` < `1.8402` → IC=+0.223 (n=2237)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.8402 (IC base=+0.227)

- **PATRÓN** `volumen_spike_ratio` > `1.4411` → IC=+0.227 (n=3354)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.4411 (IC base=+0.227)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.235 (n=3555)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.227)

- **PATRÓN** `libro_liquidez` > `2064.2878` → IC=+0.228 (n=1166)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2064.2878 (IC base=+0.227)

- **PATRÓN** `sigma_h` < `0.0094` → IC=+0.253 (n=2618)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0094 (IC base=+0.250)

- **PATRÓN** `drift_60min` |x|≤ `0.1018` → IC=+0.305 (n=1309)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1018 (IC base=+0.250)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.253 (n=2740)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 7.0 (IC base=+0.250)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.253 (n=2720)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.250)

- **PATRÓN** `ibs_20min` < `0.0103` → IC=+0.303 (n=993)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0103 (IC base=+0.250)

- **PATRÓN** `sigma_ewma_delta_pct` < `1.953` → IC=+0.256 (n=2955)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 1.953 (IC base=+0.250)

- **PATRÓN** `volumen_pendiente_norm` < `0.1011` → IC=+0.255 (n=2635)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1011 (IC base=+0.250)

- **PATRÓN** `volumen_pendiente_norm` > `0.3027` → IC=+0.268 (n=450)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3027 (IC base=+0.250)

- **PATRÓN** `volumen_spike_ratio` < `1.555` → IC=+0.262 (n=1259)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.555 (IC base=+0.250)

- **PATRÓN** `volumen_spike_ratio` > `2.6917` → IC=+0.259 (n=954)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6917 (IC base=+0.250)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.260 (n=1927)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.03 (IC base=+0.250)

### GBM_LATE_15M_MULTIHORIZONTE#BTC#15min
- **PATRÓN** `sigma_h` < `0.0034` → IC=+0.189 (n=1093)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.94€ cuando `sigma_h` < 0.0034 (IC base=+0.125)

- **PATRÓN** `drift_60min` |x|≤ `0.0695` → IC=+0.170 (n=1092)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.85€ cuando `drift_60min` |x|≤ 0.0695 (IC base=+0.125)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.142 (n=3403)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.71€ cuando `hora_utc` > 5.0 (IC base=+0.125)

- **PATRÓN** `ibs_20min` > `0.2411` → IC=+0.199 (n=3274)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.2411 (IC base=+0.125)

- **PATRÓN** `dist_vwap_pct` > `0.2011` → IC=+0.206 (n=1560)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2011 (IC base=+0.125)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.474` → IC=+0.199 (n=583)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 11.474 (IC base=+0.125)

- **PATRÓN** `volumen_regimen` < `0.8498` → IC=+0.134 (n=2183)

  - _Acción_: Kelly boost +0.67€ cuando `volumen_regimen` < 0.8498 (IC base=+0.125)

- **PATRÓN** `volumen_regimen` > `1.1889` → IC=+0.128 (n=1092)

  - _Acción_: Kelly boost +0.64€ cuando `volumen_regimen` > 1.1889 (IC base=+0.125)

- **PATRÓN** `volumen_pendiente_norm` > `0.2782` → IC=+0.173 (n=503)

  - _Acción_: Kelly boost +0.87€ cuando `volumen_pendiente_norm` > 0.2782 (IC base=+0.125)

- **PATRÓN** `volumen_spike_ratio` < `1.4133` → IC=+0.133 (n=1076)

  - _Acción_: Kelly boost +0.66€ cuando `volumen_spike_ratio` < 1.4133 (IC base=+0.125)

- **PATRÓN** `volumen_spike_ratio` > `2.4724` → IC=+0.141 (n=1076)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_spike_ratio` > 2.4724 (IC base=+0.125)

- **PATRÓN** `ballena_activa_n` < `375.0` → IC=+0.129 (n=3199)

  - _Acción_: Kelly boost +0.64€ cuando `ballena_activa_n` < 375.0 (IC base=+0.125)

- **PATRÓN** `sigma_h` < `0.0062` → IC=+0.182 (n=3123)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.91€ cuando `sigma_h` < 0.0062 (IC base=+0.156)

- **PATRÓN** `drift_60min` |x|≤ `0.2652` → IC=+0.178 (n=3118)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.89€ cuando `drift_60min` |x|≤ 0.2652 (IC base=+0.156)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.182 (n=1329)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 17.0 (IC base=+0.156)

- **PATRÓN** `ibs_20min` < `0.6145` → IC=+0.212 (n=3543)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6145 (IC base=+0.156)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.837` → IC=+0.185 (n=656)

  - _Acción_: Kelly boost +0.93€ cuando `sigma_ewma_delta_pct` > 10.837 (IC base=+0.156)

- **PATRÓN** `sigma_ewma_delta_pct` < `4.021` → IC=+0.158 (n=3115)

  - _Acción_: Kelly boost +0.79€ cuando `sigma_ewma_delta_pct` < 4.021 (IC base=+0.156)

- **PATRÓN** `volumen_regimen` < `1.2077` → IC=+0.165 (n=3543)

  - _Acción_: Kelly boost +0.83€ cuando `volumen_regimen` < 1.2077 (IC base=+0.156)

- **PATRÓN** `volumen_pendiente_norm` < `0.0978` → IC=+0.157 (n=3133)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_pendiente_norm` < 0.0978 (IC base=+0.156)

- **PATRÓN** `volumen_pendiente_norm` > `0.1602` → IC=+0.156 (n=1070)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_pendiente_norm` > 0.1602 (IC base=+0.156)

- **PATRÓN** `volumen_spike_ratio` < `2.1671` → IC=+0.159 (n=3004)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_spike_ratio` < 2.1671 (IC base=+0.156)

- **PATRÓN** `ballena_activa_n` < `197.0` → IC=+0.195 (n=1477)

  - _Acción_: Kelly boost +0.98€ cuando `ballena_activa_n` < 197.0 (IC base=+0.156)

### GBM_LATE_15M_MULTIHORIZONTE#DOGE#15min
- **PATRÓN** `sigma_h` > `0.012` → IC=+0.232 (n=1632)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.012 (IC base=+0.211)

- **PATRÓN** `drift_60min` |x|≤ `0.2624` → IC=+0.235 (n=2395)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.2624 (IC base=+0.211)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.219 (n=3759)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.211)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.285 (n=1915)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.211)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.981` → IC=+0.303 (n=854)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.981 (IC base=+0.211)

- **PATRÓN** `volumen_pendiente_norm` > `0.3513` → IC=+0.237 (n=512)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3513 (IC base=+0.211)

- **PATRÓN** `volumen_spike_ratio` > `2.1845` → IC=+0.220 (n=2345)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1845 (IC base=+0.211)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.213 (n=4098)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.211)

- **PATRÓN** `libro_liquidez` > `1999.3876` → IC=+0.225 (n=1198)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1999.3876 (IC base=+0.211)

- **PATRÓN** `sigma_h` < `0.0112` → IC=+0.241 (n=2868)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0112 (IC base=+0.236)

- **PATRÓN** `sigma_h` > `0.0073` → IC=+0.236 (n=3255)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0073 (IC base=+0.236)

- **PATRÓN** `drift_60min` |x|≤ `0.0948` → IC=+0.280 (n=1085)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0948 (IC base=+0.236)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.271 (n=1231)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.236)

- **PATRÓN** `ibs_20min` < `0.0503` → IC=+0.289 (n=1432)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0503 (IC base=+0.236)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.61` → IC=+0.282 (n=424)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.61 (IC base=+0.236)

- **PATRÓN** `volumen_pendiente_norm` > `0.3533` → IC=+0.277 (n=544)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3533 (IC base=+0.236)

- **PATRÓN** `volumen_spike_ratio` > `2.189` → IC=+0.251 (n=2107)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.189 (IC base=+0.236)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.236 (n=1442)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.236)

- **PATRÓN** `libro_liquidez` > `1992.0176` → IC=+0.247 (n=1085)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1992.0176 (IC base=+0.236)

### GBM_LATE_15M_MULTIHORIZONTE#ETH#15min
- **PATRÓN** `sigma_h` < `0.004` → IC=+0.188 (n=1174)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.94€ cuando `sigma_h` < 0.004 (IC base=+0.127)

- **PATRÓN** `drift_60min` |x|≤ `0.0834` → IC=+0.168 (n=1173)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.84€ cuando `drift_60min` |x|≤ 0.0834 (IC base=+0.127)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.137 (n=3633)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.68€ cuando `hora_utc` > 5.0 (IC base=+0.127)

- **PATRÓN** `ibs_20min` > `0.2368` → IC=+0.187 (n=3516)

  - _Acción_: Kelly boost +0.94€ cuando `ibs_20min` > 0.2368 (IC base=+0.127)

- **PATRÓN** `dist_vwap_pct` > `0.1543` → IC=+0.188 (n=1962)

  - _Acción_: Kelly boost +0.94€ cuando `dist_vwap_pct` > 0.1543 (IC base=+0.127)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.235` → IC=+0.205 (n=598)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 11.235 (IC base=+0.127)

- **PATRÓN** `volumen_regimen` < `0.8329` → IC=+0.139 (n=2344)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_regimen` < 0.8329 (IC base=+0.127)

- **PATRÓN** `volumen_pendiente_norm` > `0.2887` → IC=+0.187 (n=532)

  - _Acción_: Kelly boost +0.94€ cuando `volumen_pendiente_norm` > 0.2887 (IC base=+0.127)

- **PATRÓN** `volumen_spike_ratio` > `2.5205` → IC=+0.142 (n=1148)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_spike_ratio` > 2.5205 (IC base=+0.127)

- **PATRÓN** `libro_liquidez` > `6884.2177` → IC=+0.198 (n=1594)

  - _Acción_: Kelly boost +0.99€ cuando `libro_liquidez` > 6884.2177 (IC base=+0.127)

- **PATRÓN** `ballena_activa_n` < `125.0` → IC=+0.127 (n=3465)

  - _Acción_: Kelly boost +0.64€ cuando `ballena_activa_n` < 125.0 (IC base=+0.127)

- **PATRÓN** `sigma_h` < `0.0058` → IC=+0.176 (n=2510)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.88€ cuando `sigma_h` < 0.0058 (IC base=+0.136)

- **PATRÓN** `drift_60min` |x|≤ `0.4382` → IC=+0.154 (n=3763)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.77€ cuando `drift_60min` |x|≤ 0.4382 (IC base=+0.136)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.167 (n=1811)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.84€ cuando `hora_utc` > 15.0 (IC base=+0.136)

- **PATRÓN** `ibs_20min` < `0.6686` → IC=+0.191 (n=3763)

  - _Acción_: Kelly boost +0.96€ cuando `ibs_20min` < 0.6686 (IC base=+0.136)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.496` → IC=+0.148 (n=1285)

  - _Acción_: Kelly boost +0.74€ cuando `sigma_ewma_delta_pct` > 6.496 (IC base=+0.136)

- **PATRÓN** `volumen_regimen` < `0.851` → IC=+0.153 (n=2509)

  - _Acción_: Kelly boost +0.77€ cuando `volumen_regimen` < 0.851 (IC base=+0.136)

- **PATRÓN** `volumen_pendiente_norm` > `0.296` → IC=+0.168 (n=570)

  - _Acción_: Kelly boost +0.84€ cuando `volumen_pendiente_norm` > 0.296 (IC base=+0.136)

- **PATRÓN** `volumen_spike_ratio` < `1.8086` → IC=+0.138 (n=2395)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_spike_ratio` < 1.8086 (IC base=+0.136)

- **PATRÓN** `volumen_spike_ratio` > `1.5243` → IC=+0.137 (n=3208)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_spike_ratio` > 1.5243 (IC base=+0.136)

- **PATRÓN** `libro_liquidez` > `6655.0926` → IC=+0.192 (n=1706)

  - _Acción_: Kelly boost +0.96€ cuando `libro_liquidez` > 6655.0926 (IC base=+0.136)

- **PATRÓN** `ballena_activa_n` < `48.0` → IC=+0.162 (n=1213)

  - _Acción_: Kelly boost +0.81€ cuando `ballena_activa_n` < 48.0 (IC base=+0.136)

### GBM_LATE_15M_MULTIHORIZONTE#SOL#15min
- **PATRÓN** `sigma_h` > `0.01` → IC=+0.157 (n=2607)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.79€ cuando `sigma_h` > 0.01 (IC base=+0.123)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.135 (n=4016)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.68€ cuando `hora_utc` > 5.0 (IC base=+0.123)

- **PATRÓN** `ibs_20min` > `0.4722` → IC=+0.206 (n=3909)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.4722 (IC base=+0.123)

- **PATRÓN** `dist_vwap_pct` > `0.7928` → IC=+0.212 (n=983)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7928 (IC base=+0.123)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.849` → IC=+0.279 (n=817)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.849 (IC base=+0.123)

- **PATRÓN** `volumen_regimen` < `1.1688` → IC=+0.132 (n=3910)

  - _Acción_: Kelly boost +0.66€ cuando `volumen_regimen` < 1.1688 (IC base=+0.123)

- **PATRÓN** `volumen_regimen` > `0.6211` → IC=+0.126 (n=3909)

  - _Acción_: Kelly boost +0.63€ cuando `volumen_regimen` > 0.6211 (IC base=+0.123)

- **PATRÓN** `volumen_pendiente_norm` < `0.1649` → IC=+0.125 (n=3989)

  - _Acción_: Kelly boost +0.62€ cuando `volumen_pendiente_norm` < 0.1649 (IC base=+0.123)

- **PATRÓN** `volumen_pendiente_norm` > `0.2863` → IC=+0.135 (n=548)

  - _Acción_: Kelly boost +0.67€ cuando `volumen_pendiente_norm` > 0.2863 (IC base=+0.123)

- **PATRÓN** `volumen_spike_ratio` < `1.814` → IC=+0.128 (n=2534)

  - _Acción_: Kelly boost +0.64€ cuando `volumen_spike_ratio` < 1.814 (IC base=+0.123)

- **PATRÓN** `libro_liquidez` > `2696.6704` → IC=+0.198 (n=1773)

  - _Acción_: Kelly boost +0.99€ cuando `libro_liquidez` > 2696.6704 (IC base=+0.123)

- **PATRÓN** `sigma_h` < `0.0112` → IC=+0.154 (n=3615)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.77€ cuando `sigma_h` < 0.0112 (IC base=+0.126)

- **PATRÓN** `drift_60min` |x|≤ `0.1197` → IC=+0.173 (n=1370)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.87€ cuando `drift_60min` |x|≤ 0.1197 (IC base=+0.126)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.141 (n=4198)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.71€ cuando `hora_utc` > 5.0 (IC base=+0.126)

- **PATRÓN** `ibs_20min` < `0.6442` → IC=+0.221 (n=4105)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6442 (IC base=+0.126)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.203` → IC=+0.148 (n=3631)

  - _Acción_: Kelly boost +0.74€ cuando `sigma_ewma_delta_pct` < 2.203 (IC base=+0.126)

- **PATRÓN** `volumen_regimen` < `1.1845` → IC=+0.131 (n=4106)

  - _Acción_: Kelly boost +0.65€ cuando `volumen_regimen` < 1.1845 (IC base=+0.126)

- **PATRÓN** `volumen_pendiente_norm` > `0.2823` → IC=+0.158 (n=588)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_pendiente_norm` > 0.2823 (IC base=+0.126)

- **PATRÓN** `volumen_spike_ratio` < `1.4476` → IC=+0.141 (n=1305)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_spike_ratio` < 1.4476 (IC base=+0.126)

- **PATRÓN** `volumen_spike_ratio` > `2.5133` → IC=+0.136 (n=1305)

  - _Acción_: Kelly boost +0.68€ cuando `volumen_spike_ratio` > 2.5133 (IC base=+0.126)

- **PATRÓN** `libro_liquidez` > `2591.446` → IC=+0.195 (n=1861)

  - _Acción_: Kelly boost +0.98€ cuando `libro_liquidez` > 2591.446 (IC base=+0.126)

### GBM_LATE_15M_MULTIHORIZONTE#XRP#15min
- **PATRÓN** `sigma_h` > `0.0104` → IC=+0.242 (n=3497)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0104 (IC base=+0.223)

- **PATRÓN** `drift_60min` |x|≤ `0.1693` → IC=+0.235 (n=1539)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1693 (IC base=+0.223)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.226 (n=3637)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.223)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.225 (n=3147)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.223)

- **PATRÓN** `ibs_20min` > `0.6667` → IC=+0.250 (n=3498)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.6667 (IC base=+0.223)

- **PATRÓN** `dist_vwap_pct` > `0.1878` → IC=+0.230 (n=2128)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1878 (IC base=+0.223)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.326` → IC=+0.275 (n=874)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.326 (IC base=+0.223)

- **PATRÓN** `volumen_regimen` > `0.6153` → IC=+0.231 (n=3498)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6153 (IC base=+0.223)

- **PATRÓN** `volumen_pendiente_norm` > `0.2935` → IC=+0.263 (n=483)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2935 (IC base=+0.223)

- **PATRÓN** `volumen_spike_ratio` > `2.5348` → IC=+0.238 (n=1140)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.5348 (IC base=+0.223)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.224 (n=4347)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.223)

- **PATRÓN** `libro_liquidez` > `2642.1577` → IC=+0.227 (n=2331)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2642.1577 (IC base=+0.223)

- **PATRÓN** `sigma_h` > `0.0237` → IC=+0.251 (n=1215)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0237 (IC base=+0.235)

- **PATRÓN** `drift_60min` |x|≤ `0.4484` → IC=+0.246 (n=3206)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.4484 (IC base=+0.235)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.248 (n=1791)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.235)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.236 (n=1626)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.235)

- **PATRÓN** `ibs_20min` < `0.0435` → IC=+0.296 (n=1605)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0435 (IC base=+0.235)

- **PATRÓN** `dist_vwap_pct` > `1.1794` → IC=+0.254 (n=311)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.1794 (IC base=+0.235)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.869` → IC=+0.269 (n=685)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.869 (IC base=+0.235)

- **PATRÓN** `volumen_regimen` < `0.7021` → IC=+0.240 (n=1603)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.7021 (IC base=+0.235)

- **PATRÓN** `volumen_regimen` > `1.0483` → IC=+0.240 (n=1652)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0483 (IC base=+0.235)

- **PATRÓN** `volumen_pendiente_norm` > `0.2923` → IC=+0.290 (n=521)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2923 (IC base=+0.235)

- **PATRÓN** `volumen_spike_ratio` < `1.8647` → IC=+0.233 (n=2311)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.8647 (IC base=+0.235)

- **PATRÓN** `volumen_spike_ratio` > `1.5712` → IC=+0.236 (n=3097)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5712 (IC base=+0.235)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.237 (n=4479)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.235)

### GBM_LATE_15M_PYCONFIRMADO
- **PATRÓN** `sigma_h` < `0.0044` → IC=+0.196 (n=1868)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.98€ cuando `sigma_h` < 0.0044 (IC base=+0.154)

- **PATRÓN** `drift_60min` |x|≤ `0.147` → IC=+0.169 (n=2458)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.84€ cuando `drift_60min` |x|≤ 0.147 (IC base=+0.154)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.186 (n=2719)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.93€ cuando `hora_utc` > 15.0 (IC base=+0.154)

- **PATRÓN** `ibs_20min` > `0.4133` → IC=+0.199 (n=4989)

  - _Acción_: Kelly boost +0.99€ cuando `ibs_20min` > 0.4133 (IC base=+0.154)

- **PATRÓN** `dist_vwap_pct` > `0.913` → IC=+0.179 (n=853)

  - _Acción_: Kelly boost +0.90€ cuando `dist_vwap_pct` > 0.913 (IC base=+0.154)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.445` → IC=+0.213 (n=891)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.445 (IC base=+0.154)

- **PATRÓN** `volumen_regimen` < `0.8525` → IC=+0.165 (n=3402)

  - _Acción_: Kelly boost +0.82€ cuando `volumen_regimen` < 0.8525 (IC base=+0.154)

- **PATRÓN** `volumen_regimen` > `1.187` → IC=+0.161 (n=1701)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_regimen` > 1.187 (IC base=+0.154)

- **PATRÓN** `volumen_pendiente_norm` > `0.1567` → IC=+0.169 (n=1442)

  - _Acción_: Kelly boost +0.84€ cuando `volumen_pendiente_norm` > 0.1567 (IC base=+0.154)

- **PATRÓN** `volumen_spike_ratio` < `2.5137` → IC=+0.155 (n=5458)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_spike_ratio` < 2.5137 (IC base=+0.154)

- **PATRÓN** `volumen_spike_ratio` > `1.8197` → IC=+0.156 (n=3638)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_spike_ratio` > 1.8197 (IC base=+0.154)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.155 (n=6083)

  - _Acción_: Kelly boost +0.78€ cuando `libro_spread` < 0.02 (IC base=+0.154)

- **PATRÓN** `libro_liquidez` > `7338.742` → IC=+0.182 (n=2531)

  - _Acción_: Kelly boost +0.91€ cuando `libro_liquidez` > 7338.742 (IC base=+0.154)

- **PATRÓN** `ibs_20min` < `0.5957` → IC=+0.154 (n=5387)

  - _Acción_: Kelly boost +0.77€ cuando `ibs_20min` < 0.5957 (IC base=+0.100)

- **PATRÓN** `ballena_activa_n` < `45.0` → IC=+0.127 (n=4014)

  - _Acción_: Kelly boost +0.63€ cuando `ballena_activa_n` < 45.0 (IC base=+0.100)

### GBM_LATE_15M_PYCONFIRMADO#BTC#15min
- **PATRÓN** `sigma_h` < `0.003` → IC=+0.213 (n=475)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.003 (IC base=+0.182)

- **PATRÓN** `drift_60min` |x|≤ `0.0835` → IC=+0.222 (n=473)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0835 (IC base=+0.182)

- **PATRÓN** `hora_utc` > `8.0` → IC=+0.211 (n=1286)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 8.0 (IC base=+0.182)

- **PATRÓN** `ibs_20min` > `0.2062` → IC=+0.213 (n=1418)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.2062 (IC base=+0.182)

- **PATRÓN** `dist_vwap_pct` > `0.1922` → IC=+0.207 (n=551)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1922 (IC base=+0.182)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.735` → IC=+0.221 (n=267)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.735 (IC base=+0.182)

- **PATRÓN** `volumen_regimen` < `0.8584` → IC=+0.199 (n=946)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8584 (IC base=+0.182)

- **PATRÓN** `volumen_pendiente_norm` < `0.1488` → IC=+0.184 (n=1502)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_pendiente_norm` < 0.1488 (IC base=+0.182)

- **PATRÓN** `volumen_pendiente_norm` > `0.0897` → IC=+0.199 (n=489)

  - _Acción_: Kelly boost +0.99€ cuando `volumen_pendiente_norm` > 0.0897 (IC base=+0.182)

- **PATRÓN** `volumen_spike_ratio` < `2.1625` → IC=+0.195 (n=1227)

  - _Acción_: Kelly boost +0.97€ cuando `volumen_spike_ratio` < 2.1625 (IC base=+0.182)

- **PATRÓN** `libro_liquidez` > `15318.3416` → IC=+0.208 (n=643)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 15318.3416 (IC base=+0.182)

- **PATRÓN** `sigma_h` < `0.0033` → IC=+0.162 (n=581)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.81€ cuando `sigma_h` < 0.0033 (IC base=+0.083)

- **PATRÓN** `ibs_20min` < `0.2092` → IC=+0.196 (n=767)

  - _Acción_: Kelly boost +0.98€ cuando `ibs_20min` < 0.2092 (IC base=+0.083)

- **PATRÓN** `ballena_activa_n` < `225.0` → IC=+0.145 (n=1147)

  - _Acción_: Kelly boost +0.72€ cuando `ballena_activa_n` < 225.0 (IC base=+0.083)

### GBM_LATE_15M_PYCONFIRMADO#ETH#15min
- **PATRÓN** `sigma_h` < `0.0038` → IC=+0.234 (n=561)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0038 (IC base=+0.147)

- **PATRÓN** `drift_60min` |x|≤ `0.1349` → IC=+0.165 (n=738)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.82€ cuando `drift_60min` |x|≤ 0.1349 (IC base=+0.147)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.164 (n=1739)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.82€ cuando `hora_utc` > 5.0 (IC base=+0.147)

- **PATRÓN** `ibs_20min` > `0.7658` → IC=+0.265 (n=759)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.7658 (IC base=+0.147)

- **PATRÓN** `dist_vwap_pct` > `0.9082` → IC=+0.178 (n=262)

  - _Acción_: Kelly boost +0.89€ cuando `dist_vwap_pct` > 0.9082 (IC base=+0.147)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.086` → IC=+0.194 (n=240)

  - _Acción_: Kelly boost +0.97€ cuando `sigma_ewma_delta_pct` > 10.086 (IC base=+0.147)

- **PATRÓN** `volumen_regimen` < `0.6756` → IC=+0.161 (n=736)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_regimen` < 0.6756 (IC base=+0.147)

- **PATRÓN** `volumen_pendiente_norm` > `0.27` → IC=+0.194 (n=227)

  - _Acción_: Kelly boost +0.97€ cuando `volumen_pendiente_norm` > 0.27 (IC base=+0.147)

- **PATRÓN** `volumen_spike_ratio` > `1.7751` → IC=+0.163 (n=1100)

  - _Acción_: Kelly boost +0.82€ cuando `volumen_spike_ratio` > 1.7751 (IC base=+0.147)

- **PATRÓN** `libro_liquidez` > `7641.989` → IC=+0.174 (n=759)

  - _Acción_: Kelly boost +0.87€ cuando `libro_liquidez` > 7641.989 (IC base=+0.147)

- **PATRÓN** `sigma_h` < `0.0045` → IC=+0.138 (n=743)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.69€ cuando `sigma_h` < 0.0045 (IC base=+0.100)

- **PATRÓN** `ibs_20min` < `0.1918` → IC=+0.203 (n=740)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.1918 (IC base=+0.100)

- **PATRÓN** `volumen_regimen` < `0.6743` → IC=+0.127 (n=740)

  - _Acción_: Kelly boost +0.63€ cuando `volumen_regimen` < 0.6743 (IC base=+0.100)

- **PATRÓN** `libro_liquidez` > `7566.5955` → IC=+0.154 (n=762)

  - _Acción_: Kelly boost +0.77€ cuando `libro_liquidez` > 7566.5955 (IC base=+0.100)

- **PATRÓN** `ballena_activa_n` < `41.0` → IC=+0.138 (n=729)

  - _Acción_: Kelly boost +0.69€ cuando `ballena_activa_n` < 41.0 (IC base=+0.100)

### GBM_LATE_15M_PYCONFIRMADO#SOL#15min
- **PATRÓN** `sigma_h` < `0.0074` → IC=+0.157 (n=500)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.79€ cuando `sigma_h` < 0.0074 (IC base=+0.128)

- **PATRÓN** `sigma_h` > `0.0129` → IC=+0.138 (n=500)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.69€ cuando `sigma_h` > 0.0129 (IC base=+0.128)

- **PATRÓN** `drift_60min` |x|≤ `0.1345` → IC=+0.129 (n=499)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.64€ cuando `drift_60min` |x|≤ 0.1345 (IC base=+0.128)

- **PATRÓN** `hora_utc` > `11.0` → IC=+0.161 (n=1058)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.81€ cuando `hora_utc` > 11.0 (IC base=+0.128)

- **PATRÓN** `ibs_20min` > `0.5385` → IC=+0.198 (n=1341)

  - _Acción_: Kelly boost +0.99€ cuando `ibs_20min` > 0.5385 (IC base=+0.128)

- **PATRÓN** `dist_vwap_pct` > `1.0362` → IC=+0.158 (n=264)

  - _Acción_: Kelly boost +0.79€ cuando `dist_vwap_pct` > 1.0362 (IC base=+0.128)

- **PATRÓN** `sigma_ewma_delta_pct` > `4.882` → IC=+0.228 (n=561)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 4.882 (IC base=+0.128)

- **PATRÓN** `volumen_regimen` < `1.0462` → IC=+0.136 (n=1318)

  - _Acción_: Kelly boost +0.68€ cuando `volumen_regimen` < 1.0462 (IC base=+0.128)

- **PATRÓN** `volumen_regimen` > `0.6991` → IC=+0.132 (n=1337)

  - _Acción_: Kelly boost +0.66€ cuando `volumen_regimen` > 0.6991 (IC base=+0.128)

- **PATRÓN** `volumen_pendiente_norm` > `0.2257` → IC=+0.157 (n=263)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_pendiente_norm` > 0.2257 (IC base=+0.128)

- **PATRÓN** `volumen_spike_ratio` < `1.4312` → IC=+0.155 (n=485)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_spike_ratio` < 1.4312 (IC base=+0.128)

- **PATRÓN** `volumen_spike_ratio` > `1.8208` → IC=+0.130 (n=970)

  - _Acción_: Kelly boost +0.65€ cuando `volumen_spike_ratio` > 1.8208 (IC base=+0.128)

- **PATRÓN** `libro_liquidez` > `3046.3244` → IC=+0.153 (n=499)

  - _Acción_: Kelly boost +0.76€ cuando `libro_liquidez` > 3046.3244 (IC base=+0.128)

- **PATRÓN** `ibs_20min` < `0.5821` → IC=+0.159 (n=1468)

  - _Acción_: Kelly boost +0.80€ cuando `ibs_20min` < 0.5821 (IC base=+0.079)

- **PATRÓN** `libro_liquidez` > `2736.0261` → IC=+0.168 (n=756)

  - _Acción_: Kelly boost +0.84€ cuando `libro_liquidez` > 2736.0261 (IC base=+0.079)

### GBM_LATE_15M_PYCONFIRMADO#XRP#15min
- **PATRÓN** `sigma_h` > `0.0139` → IC=+0.231 (n=344)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0139 (IC base=+0.168)

- **PATRÓN** `drift_60min` |x|≤ `0.3212` → IC=+0.168 (n=344)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.84€ cuando `drift_60min` |x|≤ 0.3212 (IC base=+0.168)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.226 (n=235)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.168)

- **PATRÓN** `ibs_20min` < `0.7059` → IC=+0.171 (n=344)

  - _Acción_: Kelly boost +0.85€ cuando `ibs_20min` < 0.7059 (IC base=+0.168)

- **PATRÓN** `ibs_20min` > `0.95` → IC=+0.191 (n=173)

  - _Acción_: Kelly boost +0.96€ cuando `ibs_20min` > 0.95 (IC base=+0.168)

- **PATRÓN** `dist_vwap_pct` > `0.2509` → IC=+0.174 (n=256)

  - _Acción_: Kelly boost +0.87€ cuando `dist_vwap_pct` > 0.2509 (IC base=+0.168)

- **PATRÓN** `sigma_ewma_delta_pct` < `5.507` → IC=+0.180 (n=520)

  - _Acción_: Kelly boost +0.90€ cuando `sigma_ewma_delta_pct` < 5.507 (IC base=+0.168)

- **PATRÓN** `volumen_regimen` > `1.1939` → IC=+0.247 (n=172)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.1939 (IC base=+0.168)

- **PATRÓN** `volumen_pendiente_norm` < `0.2974` → IC=+0.185 (n=573)

  - _Acción_: Kelly boost +0.93€ cuando `volumen_pendiente_norm` < 0.2974 (IC base=+0.168)

- **PATRÓN** `volumen_pendiente_norm` > `0.1044` → IC=+0.178 (n=175)

  - _Acción_: Kelly boost +0.89€ cuando `volumen_pendiente_norm` > 0.1044 (IC base=+0.168)

- **PATRÓN** `volumen_spike_ratio` < `2.5389` → IC=+0.186 (n=485)

  - _Acción_: Kelly boost +0.93€ cuando `volumen_spike_ratio` < 2.5389 (IC base=+0.168)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.176 (n=646)

  - _Acción_: Kelly boost +0.88€ cuando `libro_spread` < 0.04 (IC base=+0.168)

- **PATRÓN** `sigma_h` > `0.01` → IC=+0.184 (n=574)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.92€ cuando `sigma_h` > 0.01 (IC base=+0.166)

- **PATRÓN** `drift_60min` |x|≤ `0.3452` → IC=+0.168 (n=383)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.84€ cuando `drift_60min` |x|≤ 0.3452 (IC base=+0.166)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.207 (n=292)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.166)

- **PATRÓN** `ibs_20min` < `0.35` → IC=+0.168 (n=383)

  - _Acción_: Kelly boost +0.84€ cuando `ibs_20min` < 0.35 (IC base=+0.166)

- **PATRÓN** `ibs_20min` > `0.0909` → IC=+0.168 (n=576)

  - _Acción_: Kelly boost +0.84€ cuando `ibs_20min` > 0.0909 (IC base=+0.166)

- **PATRÓN** `dist_vwap_pct` > `1.1744` → IC=+0.272 (n=77)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.1744 (IC base=+0.166)

- **PATRÓN** `volumen_regimen` < `1.0568` → IC=+0.186 (n=505)

  - _Acción_: Kelly boost +0.93€ cuando `volumen_regimen` < 1.0568 (IC base=+0.166)

- **PATRÓN** `volumen_pendiente_norm` < `0.113` → IC=+0.180 (n=539)

  - _Acción_: Kelly boost +0.90€ cuando `volumen_pendiente_norm` < 0.113 (IC base=+0.166)

- **PATRÓN** `volumen_pendiente_norm` > `0.2399` → IC=+0.203 (n=99)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2399 (IC base=+0.166)

- **PATRÓN** `volumen_spike_ratio` < `1.4933` → IC=+0.217 (n=185)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4933 (IC base=+0.166)

- **PATRÓN** `volumen_spike_ratio` > `2.6637` → IC=+0.184 (n=185)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_spike_ratio` > 2.6637 (IC base=+0.166)

### GBM_LATE_15M_TARDIO
- **PATRÓN** `sigma_h` > `0.0128` → IC=+0.226 (n=9414)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0128 (IC base=+0.181)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.190 (n=29469)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.95€ cuando `hora_utc` > 5.0 (IC base=+0.181)

- **PATRÓN** `ibs_20min` > `0.9645` → IC=+0.298 (n=9404)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9645 (IC base=+0.181)

- **PATRÓN** `dist_vwap_pct` > `0.953` → IC=+0.214 (n=3213)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.953 (IC base=+0.181)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.845` → IC=+0.259 (n=6925)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.845 (IC base=+0.181)

- **PATRÓN** `volumen_regimen` < `0.862` → IC=+0.163 (n=12685)

  - _Acción_: Kelly boost +0.82€ cuando `volumen_regimen` < 0.862 (IC base=+0.181)

- **PATRÓN** `volumen_pendiente_norm` > `0.2959` → IC=+0.222 (n=3712)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2959 (IC base=+0.181)

- **PATRÓN** `volumen_spike_ratio` > `2.6692` → IC=+0.194 (n=9205)

  - _Acción_: Kelly boost +0.97€ cuando `volumen_spike_ratio` > 2.6692 (IC base=+0.181)

- **PATRÓN** `ballena_activa_n` < `98.0` → IC=+0.199 (n=26838)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 98.0 (IC base=+0.181)

- **PATRÓN** `sigma_h` < `0.0056` → IC=+0.201 (n=8765)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0056 (IC base=+0.199)

- **PATRÓN** `sigma_h` > `0.0124` → IC=+0.206 (n=8763)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0124 (IC base=+0.199)

- **PATRÓN** `drift_60min` |x|≤ `0.115` → IC=+0.204 (n=8760)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.115 (IC base=+0.199)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.220 (n=9808)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.199)

- **PATRÓN** `ibs_20min` < `0.4902` → IC=+0.251 (n=23116)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4902 (IC base=+0.199)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.317` → IC=+0.205 (n=25791)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 3.317 (IC base=+0.199)

- **PATRÓN** `volumen_regimen` < `0.6241` → IC=+0.183 (n=5865)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_regimen` < 0.6241 (IC base=+0.199)

- **PATRÓN** `volumen_pendiente_norm` > `0.2966` → IC=+0.252 (n=3623)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2966 (IC base=+0.199)

- **PATRÓN** `volumen_spike_ratio` > `2.6573` → IC=+0.212 (n=8446)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6573 (IC base=+0.199)

- **PATRÓN** `ballena_activa_n` < `57.0` → IC=+0.221 (n=22254)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 57.0 (IC base=+0.199)

### GBM_LATE_15M_TARDIO#BNB#15min
- **PATRÓN** `sigma_h` > `0.0114` → IC=+0.268 (n=1499)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0114 (IC base=+0.234)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.238 (n=4717)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.234)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.236 (n=3005)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.234)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.313 (n=1786)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.234)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.038` → IC=+0.298 (n=2954)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 2.038 (IC base=+0.234)

- **PATRÓN** `volumen_pendiente_norm` > `0.2332` → IC=+0.283 (n=794)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2332 (IC base=+0.234)

- **PATRÓN** `volumen_spike_ratio` < `1.4522` → IC=+0.232 (n=1452)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4522 (IC base=+0.234)

- **PATRÓN** `volumen_spike_ratio` > `2.2998` → IC=+0.244 (n=1974)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2998 (IC base=+0.234)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.246 (n=4527)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.234)

- **PATRÓN** `libro_liquidez` > `2060.665` → IC=+0.240 (n=1496)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2060.665 (IC base=+0.234)

- **PATRÓN** `sigma_h` < `0.0098` → IC=+0.265 (n=3640)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0098 (IC base=+0.263)

- **PATRÓN** `drift_60min` |x|≤ `0.1298` → IC=+0.290 (n=1821)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1298 (IC base=+0.263)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.273 (n=1536)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.263)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.264 (n=3736)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.263)

- **PATRÓN** `ibs_20min` < `0.4727` → IC=+0.285 (n=3641)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4727 (IC base=+0.263)

- **PATRÓN** `volumen_pendiente_norm` < `0.1009` → IC=+0.265 (n=3797)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1009 (IC base=+0.263)

- **PATRÓN** `volumen_pendiente_norm` > `0.2933` → IC=+0.288 (n=574)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2933 (IC base=+0.263)

- **PATRÓN** `volumen_spike_ratio` > `2.6526` → IC=+0.276 (n=1331)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6526 (IC base=+0.263)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.270 (n=2662)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.03 (IC base=+0.263)

### GBM_LATE_15M_TARDIO#BTC#15min
- **PATRÓN** `sigma_h` < `0.004` → IC=+0.170 (n=2055)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.85€ cuando `sigma_h` < 0.004 (IC base=+0.139)

- **PATRÓN** `drift_60min` |x|≤ `0.0867` → IC=+0.142 (n=1553)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.71€ cuando `drift_60min` |x|≤ 0.0867 (IC base=+0.139)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.152 (n=4850)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.76€ cuando `hora_utc` > 5.0 (IC base=+0.139)

- **PATRÓN** `ibs_20min` > `0.2876` → IC=+0.199 (n=4161)

  - _Acción_: Kelly boost +0.99€ cuando `ibs_20min` > 0.2876 (IC base=+0.139)

- **PATRÓN** `dist_vwap_pct` > `0.7513` → IC=+0.206 (n=778)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7513 (IC base=+0.139)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.987` → IC=+0.174 (n=722)

  - _Acción_: Kelly boost +0.87€ cuando `sigma_ewma_delta_pct` > 10.987 (IC base=+0.139)

- **PATRÓN** `volumen_regimen` < `0.629` → IC=+0.155 (n=1553)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_regimen` < 0.629 (IC base=+0.139)

- **PATRÓN** `volumen_regimen` > `1.0602` → IC=+0.143 (n=2112)

  - _Acción_: Kelly boost +0.72€ cuando `volumen_regimen` > 1.0602 (IC base=+0.139)

- **PATRÓN** `volumen_pendiente_norm` > `0.2748` → IC=+0.192 (n=651)

  - _Acción_: Kelly boost +0.96€ cuando `volumen_pendiente_norm` > 0.2748 (IC base=+0.139)

- **PATRÓN** `volumen_spike_ratio` < `2.1808` → IC=+0.145 (n=4036)

  - _Acción_: Kelly boost +0.72€ cuando `volumen_spike_ratio` < 2.1808 (IC base=+0.139)

- **PATRÓN** `volumen_spike_ratio` > `1.525` → IC=+0.145 (n=4099)

  - _Acción_: Kelly boost +0.72€ cuando `volumen_spike_ratio` > 1.525 (IC base=+0.139)

- **PATRÓN** `ballena_activa_n` < `206.0` → IC=+0.159 (n=1511)

  - _Acción_: Kelly boost +0.79€ cuando `ballena_activa_n` < 206.0 (IC base=+0.139)

- **PATRÓN** `sigma_h` < `0.0062` → IC=+0.172 (n=3596)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.86€ cuando `sigma_h` < 0.0062 (IC base=+0.149)

- **PATRÓN** `drift_60min` |x|≤ `0.0863` → IC=+0.175 (n=1363)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.88€ cuando `drift_60min` |x|≤ 0.0863 (IC base=+0.149)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.172 (n=1510)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.86€ cuando `hora_utc` > 17.0 (IC base=+0.149)

- **PATRÓN** `ibs_20min` < `0.3211` → IC=+0.234 (n=2725)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3211 (IC base=+0.149)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.989` → IC=+0.151 (n=1920)

  - _Acción_: Kelly boost +0.75€ cuando `sigma_ewma_delta_pct` > 2.989 (IC base=+0.149)

- **PATRÓN** `sigma_ewma_delta_pct` < `6.188` → IC=+0.151 (n=4177)

  - _Acción_: Kelly boost +0.75€ cuando `sigma_ewma_delta_pct` < 6.188 (IC base=+0.149)

- **PATRÓN** `volumen_regimen` < `1.0377` → IC=+0.158 (n=3596)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_regimen` < 1.0377 (IC base=+0.149)

- **PATRÓN** `volumen_pendiente_norm` > `0.2224` → IC=+0.205 (n=750)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2224 (IC base=+0.149)

- **PATRÓN** `volumen_spike_ratio` > `2.1434` → IC=+0.162 (n=1801)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_spike_ratio` > 2.1434 (IC base=+0.149)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.150 (n=5289)

  - _Acción_: Kelly boost +0.75€ cuando `libro_spread` < 0.01 (IC base=+0.149)

- **PATRÓN** `ballena_activa_n` < `208.0` → IC=+0.188 (n=1307)

  - _Acción_: Kelly boost +0.94€ cuando `ballena_activa_n` < 208.0 (IC base=+0.149)

### GBM_LATE_15M_TARDIO#DOGE#15min
- **PATRÓN** `sigma_h` > `0.0121` → IC=+0.241 (n=2131)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0121 (IC base=+0.223)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.233 (n=4936)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.223)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.224 (n=4182)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.223)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.297 (n=1745)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.223)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.84` → IC=+0.310 (n=1054)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.84 (IC base=+0.223)

- **PATRÓN** `volumen_pendiente_norm` > `0.3517` → IC=+0.239 (n=614)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3517 (IC base=+0.223)

- **PATRÓN** `volumen_spike_ratio` > `2.7843` → IC=+0.240 (n=2088)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7843 (IC base=+0.223)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.229 (n=5334)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.223)

- **PATRÓN** `libro_liquidez` > `2000.92` → IC=+0.236 (n=1565)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2000.92 (IC base=+0.223)

- **PATRÓN** `sigma_h` < `0.0083` → IC=+0.247 (n=1996)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0083 (IC base=+0.242)

- **PATRÓN** `drift_60min` |x|≤ `0.1871` → IC=+0.259 (n=1996)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1871 (IC base=+0.242)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.264 (n=1714)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.242)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.246 (n=2066)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.242)

- **PATRÓN** `ibs_20min` < `0.0741` → IC=+0.295 (n=1517)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0741 (IC base=+0.242)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.825` → IC=+0.304 (n=463)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.825 (IC base=+0.242)

- **PATRÓN** `volumen_pendiente_norm` > `0.3495` → IC=+0.289 (n=677)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3495 (IC base=+0.242)

- **PATRÓN** `volumen_spike_ratio` > `2.1892` → IC=+0.253 (n=2934)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1892 (IC base=+0.242)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.249 (n=1992)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.242)

- **PATRÓN** `libro_liquidez` > `1992.8754` → IC=+0.253 (n=1512)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1992.8754 (IC base=+0.242)

### GBM_LATE_15M_TARDIO#ETH#15min
- **PATRÓN** `sigma_h` < `0.004` → IC=+0.185 (n=1632)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.93€ cuando `sigma_h` < 0.004 (IC base=+0.139)

- **PATRÓN** `drift_60min` |x|≤ `0.3648` → IC=+0.146 (n=4295)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.73€ cuando `drift_60min` |x|≤ 0.3648 (IC base=+0.139)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.150 (n=5070)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.75€ cuando `hora_utc` > 5.0 (IC base=+0.139)

- **PATRÓN** `ibs_20min` > `0.8731` → IC=+0.264 (n=1627)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8731 (IC base=+0.139)

- **PATRÓN** `dist_vwap_pct` > `0.1552` → IC=+0.168 (n=2374)

  - _Acción_: Kelly boost +0.84€ cuando `dist_vwap_pct` > 0.1552 (IC base=+0.139)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.066` → IC=+0.174 (n=716)

  - _Acción_: Kelly boost +0.87€ cuando `sigma_ewma_delta_pct` > 11.066 (IC base=+0.139)

- **PATRÓN** `volumen_regimen` < `0.6126` → IC=+0.160 (n=1627)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_regimen` < 0.6126 (IC base=+0.139)

- **PATRÓN** `volumen_pendiente_norm` > `0.2826` → IC=+0.206 (n=647)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2826 (IC base=+0.139)

- **PATRÓN** `volumen_spike_ratio` < `1.5226` → IC=+0.152 (n=2103)

  - _Acción_: Kelly boost +0.76€ cuando `volumen_spike_ratio` < 1.5226 (IC base=+0.139)

- **PATRÓN** `volumen_spike_ratio` > `2.1702` → IC=+0.147 (n=2167)

  - _Acción_: Kelly boost +0.73€ cuando `volumen_spike_ratio` > 2.1702 (IC base=+0.139)

- **PATRÓN** `libro_liquidez` > `5945.8793` → IC=+0.228 (n=2213)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 5945.8793 (IC base=+0.139)

- **PATRÓN** `ballena_activa_n` < `86.0` → IC=+0.143 (n=3207)

  - _Acción_: Kelly boost +0.71€ cuando `ballena_activa_n` < 86.0 (IC base=+0.139)

- **PATRÓN** `sigma_h` < `0.0083` → IC=+0.171 (n=4175)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.85€ cuando `sigma_h` < 0.0083 (IC base=+0.153)

- **PATRÓN** `drift_60min` |x|≤ `0.4666` → IC=+0.163 (n=4173)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.82€ cuando `drift_60min` |x|≤ 0.4666 (IC base=+0.153)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.179 (n=1535)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.90€ cuando `hora_utc` > 17.0 (IC base=+0.153)

- **PATRÓN** `ibs_20min` < `0.3476` → IC=+0.239 (n=2783)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3476 (IC base=+0.153)

- **PATRÓN** `dist_vwap_pct` < `0.1739` → IC=+0.159 (n=3999)

  - _Acción_: Kelly boost +0.80€ cuando `dist_vwap_pct` < 0.1739 (IC base=+0.153)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.022` → IC=+0.157 (n=837)

  - _Acción_: Kelly boost +0.78€ cuando `sigma_ewma_delta_pct` > 9.022 (IC base=+0.153)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.043` → IC=+0.155 (n=3648)

  - _Acción_: Kelly boost +0.78€ cuando `sigma_ewma_delta_pct` < 3.043 (IC base=+0.153)

- **PATRÓN** `volumen_regimen` < `1.0398` → IC=+0.160 (n=3672)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_regimen` < 1.0398 (IC base=+0.153)

- **PATRÓN** `volumen_pendiente_norm` > `0.2932` → IC=+0.198 (n=541)

  - _Acción_: Kelly boost +0.99€ cuando `volumen_pendiente_norm` > 0.2932 (IC base=+0.153)

- **PATRÓN** `volumen_spike_ratio` < `2.22` → IC=+0.157 (n=3564)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_spike_ratio` < 2.22 (IC base=+0.153)

- **PATRÓN** `volumen_spike_ratio` > `1.5337` → IC=+0.158 (n=3618)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_spike_ratio` > 1.5337 (IC base=+0.153)

- **PATRÓN** `libro_liquidez` > `6734.0692` → IC=+0.218 (n=1391)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 6734.0692 (IC base=+0.153)

- **PATRÓN** `ballena_activa_n` < `89.0` → IC=+0.167 (n=2769)

  - _Acción_: Kelly boost +0.84€ cuando `ballena_activa_n` < 89.0 (IC base=+0.153)

### GBM_LATE_15M_TARDIO#SOL#15min
- **PATRÓN** `sigma_h` > `0.01` → IC=+0.145 (n=3312)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.73€ cuando `sigma_h` > 0.01 (IC base=+0.123)

- **PATRÓN** `hora_utc` > `11.0` → IC=+0.150 (n=3525)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.75€ cuando `hora_utc` > 11.0 (IC base=+0.123)

- **PATRÓN** `ibs_20min` > `0.5179` → IC=+0.210 (n=4434)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.5179 (IC base=+0.123)

- **PATRÓN** `dist_vwap_pct` > `1.051` → IC=+0.198 (n=807)

  - _Acción_: Kelly boost +0.99€ cuando `dist_vwap_pct` > 1.051 (IC base=+0.123)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.196` → IC=+0.269 (n=1264)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.196 (IC base=+0.123)

- **PATRÓN** `volumen_regimen` < `1.2099` → IC=+0.129 (n=4962)

  - _Acción_: Kelly boost +0.64€ cuando `volumen_regimen` < 1.2099 (IC base=+0.123)

- **PATRÓN** `volumen_pendiente_norm` < `0.0775` → IC=+0.124 (n=4501)

  - _Acción_: Kelly boost +0.62€ cuando `volumen_pendiente_norm` < 0.0775 (IC base=+0.123)

- **PATRÓN** `volumen_pendiente_norm` > `0.2827` → IC=+0.163 (n=624)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_pendiente_norm` > 0.2827 (IC base=+0.123)

- **PATRÓN** `volumen_spike_ratio` < `2.5405` → IC=+0.128 (n=4850)

  - _Acción_: Kelly boost +0.64€ cuando `volumen_spike_ratio` < 2.5405 (IC base=+0.123)

- **PATRÓN** `libro_liquidez` > `2764.7951` → IC=+0.238 (n=1654)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2764.7951 (IC base=+0.123)

- **PATRÓN** `sigma_h` < `0.0113` → IC=+0.162 (n=4080)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.81€ cuando `sigma_h` < 0.0113 (IC base=+0.140)

- **PATRÓN** `drift_60min` |x|≤ `0.1433` → IC=+0.153 (n=1545)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.77€ cuando `drift_60min` |x|≤ 0.1433 (IC base=+0.140)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.152 (n=4789)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.76€ cuando `hora_utc` > 5.0 (IC base=+0.140)

- **PATRÓN** `ibs_20min` < `0.5394` → IC=+0.248 (n=4079)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.5394 (IC base=+0.140)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.03` → IC=+0.165 (n=4507)

  - _Acción_: Kelly boost +0.82€ cuando `sigma_ewma_delta_pct` < 3.03 (IC base=+0.140)

- **PATRÓN** `volumen_regimen` < `1.193` → IC=+0.146 (n=4636)

  - _Acción_: Kelly boost +0.73€ cuando `volumen_regimen` < 1.193 (IC base=+0.140)

- **PATRÓN** `volumen_pendiente_norm` > `0.2853` → IC=+0.203 (n=598)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2853 (IC base=+0.140)

- **PATRÓN** `volumen_spike_ratio` < `1.4481` → IC=+0.165 (n=1480)

  - _Acción_: Kelly boost +0.83€ cuando `volumen_spike_ratio` < 1.4481 (IC base=+0.140)

- **PATRÓN** `volumen_spike_ratio` > `2.5387` → IC=+0.150 (n=1480)

  - _Acción_: Kelly boost +0.75€ cuando `volumen_spike_ratio` > 2.5387 (IC base=+0.140)

- **PATRÓN** `libro_liquidez` > `2628.2019` → IC=+0.228 (n=1545)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2628.2019 (IC base=+0.140)

### GBM_LATE_15M_TARDIO#XRP#15min
- **PATRÓN** `sigma_h` > `0.0105` → IC=+0.253 (n=4529)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0105 (IC base=+0.236)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.240 (n=4739)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.236)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.239 (n=4045)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.236)

- **PATRÓN** `ibs_20min` > `0.988` → IC=+0.297 (n=1510)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.988 (IC base=+0.236)

- **PATRÓN** `dist_vwap_pct` > `0.2063` → IC=+0.248 (n=2267)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2063 (IC base=+0.236)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.839` → IC=+0.298 (n=831)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.839 (IC base=+0.236)

- **PATRÓN** `volumen_regimen` < `1.2131` → IC=+0.237 (n=4528)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.2131 (IC base=+0.236)

- **PATRÓN** `volumen_regimen` > `0.6372` → IC=+0.242 (n=4528)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6372 (IC base=+0.236)

- **PATRÓN** `volumen_pendiente_norm` > `0.2985` → IC=+0.263 (n=580)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2985 (IC base=+0.236)

- **PATRÓN** `volumen_spike_ratio` > `2.573` → IC=+0.259 (n=1481)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.573 (IC base=+0.236)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.236 (n=2755)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.236)

- **PATRÓN** `libro_liquidez` > `2658.282` → IC=+0.238 (n=3019)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2658.282 (IC base=+0.236)

- **PATRÓN** `sigma_h` > `0.0241` → IC=+0.268 (n=1569)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0241 (IC base=+0.244)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.251 (n=4433)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 7.0 (IC base=+0.244)

- **PATRÓN** `ibs_20min` < `0.1422` → IC=+0.301 (n=2070)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.1422 (IC base=+0.244)

- **PATRÓN** `dist_vwap_pct` > `1.1797` → IC=+0.252 (n=586)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.1797 (IC base=+0.244)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.755` → IC=+0.279 (n=854)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.755 (IC base=+0.244)

- **PATRÓN** `volumen_regimen` < `0.6343` → IC=+0.247 (n=1569)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6343 (IC base=+0.244)

- **PATRÓN** `volumen_regimen` > `1.2178` → IC=+0.268 (n=1567)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2178 (IC base=+0.244)

- **PATRÓN** `volumen_pendiente_norm` > `0.2918` → IC=+0.309 (n=646)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2918 (IC base=+0.244)

- **PATRÓN** `volumen_spike_ratio` > `1.5574` → IC=+0.248 (n=4004)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5574 (IC base=+0.244)

### GBM_LATE_5M
- **PATRÓN** `sigma_h` < `0.0109` → IC=+0.236 (n=6926)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0109 (IC base=+0.229)

- **PATRÓN** `drift_60min` |x|≤ `0.5487` → IC=+0.235 (n=7870)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.5487 (IC base=+0.229)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.236 (n=7908)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.229)

- **PATRÓN** `ibs_20min` > `0.9284` → IC=+0.262 (n=2623)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9284 (IC base=+0.229)

- **PATRÓN** `dist_vwap_pct` < `0.4615` → IC=+0.235 (n=5545)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.4615 (IC base=+0.229)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.427` → IC=+0.239 (n=2641)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.427 (IC base=+0.229)

- **PATRÓN** `volumen_regimen` < `0.7044` → IC=+0.238 (n=2440)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.7044 (IC base=+0.229)

- **PATRÓN** `volumen_regimen` > `0.8782` → IC=+0.232 (n=3693)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.8782 (IC base=+0.229)

- **PATRÓN** `volumen_pendiente_norm` > `0.1655` → IC=+0.241 (n=2202)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1655 (IC base=+0.229)

- **PATRÓN** `volumen_spike_ratio` < `1.4538` → IC=+0.238 (n=2582)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4538 (IC base=+0.229)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.233 (n=5493)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.229)

- **PATRÓN** `libro_liquidez` > `3756.0694` → IC=+0.239 (n=5246)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3756.0694 (IC base=+0.229)

- **PATRÓN** `ballena_activa_n` < `7.0` → IC=+0.230 (n=2663)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 7.0 (IC base=+0.229)

- **PATRÓN** `sigma_h` < `0.0048` → IC=+0.229 (n=1913)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0048 (IC base=+0.211)

- **PATRÓN** `sigma_h` > `0.0077` → IC=+0.213 (n=3826)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0077 (IC base=+0.211)

- **PATRÓN** `drift_60min` |x|≤ `0.5384` → IC=+0.217 (n=5737)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.5384 (IC base=+0.211)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.225 (n=1950)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.211)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.218 (n=2597)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.211)

- **PATRÓN** `ibs_20min` < `0.6124` → IC=+0.215 (n=5049)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6124 (IC base=+0.211)

- **PATRÓN** `dist_vwap_pct` > `0.7166` → IC=+0.216 (n=978)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7166 (IC base=+0.211)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.667` → IC=+0.223 (n=5236)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 3.667 (IC base=+0.211)

- **PATRÓN** `volumen_regimen` < `1.2546` → IC=+0.207 (n=5082)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.2546 (IC base=+0.211)

- **PATRÓN** `volumen_regimen` > `0.7257` → IC=+0.201 (n=4541)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.7257 (IC base=+0.211)

- **PATRÓN** `volumen_pendiente_norm` < `0.1` → IC=+0.212 (n=5303)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1 (IC base=+0.211)

- **PATRÓN** `volumen_pendiente_norm` > `0.2294` → IC=+0.213 (n=1155)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2294 (IC base=+0.211)

- **PATRÓN** `volumen_spike_ratio` < `1.5506` → IC=+0.213 (n=2487)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5506 (IC base=+0.211)

- **PATRÓN** `volumen_spike_ratio` > `1.8394` → IC=+0.220 (n=3768)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8394 (IC base=+0.211)

### GBM_LATE_5M#BTC#5min
- **PATRÓN** `sigma_h` < `0.0048` → IC=+0.286 (n=677)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0048 (IC base=+0.278)

- **PATRÓN** `drift_60min` |x|≤ `0.089` → IC=+0.305 (n=337)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.089 (IC base=+0.278)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.286 (n=508)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.278)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.279 (n=1015)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 17.0 (IC base=+0.278)

- **PATRÓN** `ibs_20min` < `0.1392` → IC=+0.299 (n=337)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.1392 (IC base=+0.278)

- **PATRÓN** `dist_vwap_pct` < `0.2023` → IC=+0.291 (n=939)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.2023 (IC base=+0.278)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.118` → IC=+0.302 (n=114)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 10.118 (IC base=+0.278)

- **PATRÓN** `volumen_regimen` < `1.2271` → IC=+0.287 (n=1011)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.2271 (IC base=+0.278)

- **PATRÓN** `volumen_regimen` > `0.8784` → IC=+0.288 (n=674)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.8784 (IC base=+0.278)

- **PATRÓN** `volumen_pendiente_norm` > `0.2844` → IC=+0.346 (n=147)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2844 (IC base=+0.278)

- **PATRÓN** `volumen_spike_ratio` < `2.4928` → IC=+0.289 (n=1006)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.4928 (IC base=+0.278)

- **PATRÓN** `volumen_spike_ratio` > `1.4169` → IC=+0.278 (n=1005)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.4169 (IC base=+0.278)

- **PATRÓN** `libro_liquidez` > `15090.3367` → IC=+0.287 (n=458)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 15090.3367 (IC base=+0.278)

- **PATRÓN** `sigma_h` < `0.0033` → IC=+0.258 (n=535)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0033 (IC base=+0.170)

- **PATRÓN** `drift_60min` |x|≤ `0.3956` → IC=+0.185 (n=1595)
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

- **PATRÓN** `dist_vwap_pct` < `0.2156` → IC=+0.170 (n=1664)

  - _Acción_: Kelly boost +0.85€ cuando `dist_vwap_pct` < 0.2156 (IC base=+0.170)

- **PATRÓN** `sigma_ewma_delta_pct` < `6.361` → IC=+0.189 (n=1569)

  - _Acción_: Kelly boost +0.95€ cuando `sigma_ewma_delta_pct` < 6.361 (IC base=+0.170)

- **PATRÓN** `volumen_regimen` < `1.0941` → IC=+0.184 (n=1405)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_regimen` < 1.0941 (IC base=+0.170)

- **PATRÓN** `volumen_pendiente_norm` > `0.1524` → IC=+0.189 (n=487)

  - _Acción_: Kelly boost +0.95€ cuando `volumen_pendiente_norm` > 0.1524 (IC base=+0.170)

- **PATRÓN** `volumen_spike_ratio` < `2.508` → IC=+0.176 (n=1588)

  - _Acción_: Kelly boost +0.88€ cuando `volumen_spike_ratio` < 2.508 (IC base=+0.170)

- **PATRÓN** `volumen_spike_ratio` > `1.8093` → IC=+0.174 (n=1058)

  - _Acción_: Kelly boost +0.87€ cuando `volumen_spike_ratio` > 1.8093 (IC base=+0.170)

- **PATRÓN** `ballena_activa_n` < `705.0` → IC=+0.186 (n=1551)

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
- **PATRÓN** `sigma_h` < `0.0076` → IC=+0.226 (n=1861)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0076 (IC base=+0.217)

- **PATRÓN** `drift_60min` |x|≤ `0.4741` → IC=+0.224 (n=2111)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.4741 (IC base=+0.217)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.247 (n=734)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.217)

- **PATRÓN** `ibs_20min` < `0.4681` → IC=+0.232 (n=1408)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4681 (IC base=+0.217)

- **PATRÓN** `ibs_20min` > `0.832` → IC=+0.220 (n=704)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.832 (IC base=+0.217)

- **PATRÓN** `sigma_ewma_delta_pct` < `6.228` → IC=+0.223 (n=2147)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 6.228 (IC base=+0.217)

- **PATRÓN** `volumen_regimen` < `0.8625` → IC=+0.220 (n=1408)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8625 (IC base=+0.217)

- **PATRÓN** `volumen_regimen` > `1.0645` → IC=+0.222 (n=957)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0645 (IC base=+0.217)

- **PATRÓN** `volumen_pendiente_norm` < `0.2261` → IC=+0.218 (n=2340)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.2261 (IC base=+0.217)

- **PATRÓN** `volumen_pendiente_norm` > `0.0729` → IC=+0.219 (n=885)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0729 (IC base=+0.217)

- **PATRÓN** `volumen_spike_ratio` < `1.4027` → IC=+0.235 (n=688)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4027 (IC base=+0.217)

- **PATRÓN** `volumen_spike_ratio` > `1.4939` → IC=+0.217 (n=1842)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.4939 (IC base=+0.217)

- **PATRÓN** `sigma_h` < `0.0045` → IC=+0.247 (n=571)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0045 (IC base=+0.203)

- **PATRÓN** `drift_60min` |x|≤ `0.4042` → IC=+0.218 (n=1503)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.4042 (IC base=+0.203)

- **PATRÓN** `hora_utc` > `16.0` → IC=+0.213 (n=633)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 16.0 (IC base=+0.203)

- **PATRÓN** `hora_utc` < `10.0` → IC=+0.212 (n=1141)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 10.0 (IC base=+0.203)

- **PATRÓN** `ibs_20min` > `0.0863` → IC=+0.210 (n=1706)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.0863 (IC base=+0.203)

- **PATRÓN** `dist_vwap_pct` > `0.7251` → IC=+0.217 (n=334)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7251 (IC base=+0.203)

- **PATRÓN** `volumen_regimen` < `0.6375` → IC=+0.216 (n=569)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6375 (IC base=+0.203)

- **PATRÓN** `volumen_regimen` > `0.7185` → IC=+0.207 (n=1523)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.7185 (IC base=+0.203)

- **PATRÓN** `volumen_pendiente_norm` > `0.0728` → IC=+0.224 (n=704)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0728 (IC base=+0.203)

- **PATRÓN** `volumen_spike_ratio` < `2.1637` → IC=+0.206 (n=1470)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.1637 (IC base=+0.203)

- **PATRÓN** `volumen_spike_ratio` > `1.7716` → IC=+0.205 (n=1113)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.7716 (IC base=+0.203)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.207 (n=2199)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.203)

- **PATRÓN** `libro_liquidez` > `5242.202` → IC=+0.216 (n=1705)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 5242.202 (IC base=+0.203)

- **PATRÓN** `ballena_activa_n` < `96.0` → IC=+0.208 (n=1699)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 96.0 (IC base=+0.203)

### GBM_LATE_5M#SOL#5min
- **PATRÓN** `sigma_h` < `0.0106` → IC=+0.242 (n=934)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0106 (IC base=+0.230)

- **PATRÓN** `sigma_h` > `0.0135` → IC=+0.239 (n=466)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0135 (IC base=+0.230)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.260 (n=1255)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.230)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.308 (n=468)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.230)

- **PATRÓN** `dist_vwap_pct` > `1.0928` → IC=+0.253 (n=289)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.0928 (IC base=+0.230)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.124` → IC=+0.287 (n=355)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.124 (IC base=+0.230)

- **PATRÓN** `volumen_regimen` < `0.6408` → IC=+0.257 (n=468)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6408 (IC base=+0.230)

- **PATRÓN** `volumen_regimen` > `1.2465` → IC=+0.231 (n=466)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2465 (IC base=+0.230)

- **PATRÓN** `volumen_pendiente_norm` < `0.1064` → IC=+0.232 (n=1287)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1064 (IC base=+0.230)

- **PATRÓN** `volumen_pendiente_norm` > `0.2787` → IC=+0.256 (n=203)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2787 (IC base=+0.230)

- **PATRÓN** `volumen_spike_ratio` < `2.5383` → IC=+0.237 (n=1365)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.5383 (IC base=+0.230)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.232 (n=1568)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.230)

- **PATRÓN** `libro_liquidez` > `4304.3654` → IC=+0.275 (n=634)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 4304.3654 (IC base=+0.230)

- **PATRÓN** `sigma_h` > `0.008` → IC=+0.247 (n=1095)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.008 (IC base=+0.236)

- **PATRÓN** `drift_60min` |x|≤ `0.5376` → IC=+0.240 (n=963)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.5376 (IC base=+0.236)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.238 (n=1006)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.236)

- **PATRÓN** `hora_utc` < `10.0` → IC=+0.252 (n=760)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 10.0 (IC base=+0.236)

- **PATRÓN** `ibs_20min` < `0.6429` → IC=+0.262 (n=963)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6429 (IC base=+0.236)

- **PATRÓN** `dist_vwap_pct` > `0.5601` → IC=+0.237 (n=386)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.5601 (IC base=+0.236)

- **PATRÓN** `dist_vwap_pct` < `0.3181` → IC=+0.241 (n=967)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.3181 (IC base=+0.236)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.089` → IC=+0.254 (n=1035)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 3.089 (IC base=+0.236)

- **PATRÓN** `volumen_regimen` < `0.7429` → IC=+0.235 (n=482)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.7429 (IC base=+0.236)

- **PATRÓN** `volumen_regimen` > `0.6576` → IC=+0.238 (n=1095)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6576 (IC base=+0.236)

- **PATRÓN** `volumen_pendiente_norm` < `0.0805` → IC=+0.244 (n=939)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0805 (IC base=+0.236)

- **PATRÓN** `volumen_spike_ratio` < `1.487` → IC=+0.246 (n=356)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.487 (IC base=+0.236)

- **PATRÓN** `volumen_spike_ratio` > `1.8746` → IC=+0.257 (n=711)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8746 (IC base=+0.236)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.247 (n=1236)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.236)

- **PATRÓN** `libro_liquidez` > `4650.3581` → IC=+0.268 (n=365)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 4650.3581 (IC base=+0.236)

### GBM_LATE_60M
- **PATRÓN** `sigma_h` < `0.0045` → IC=+0.134 (n=1082)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.67€ cuando `sigma_h` < 0.0045 (IC base=+0.089)

- **PATRÓN** `hora_utc` > `16.0` → IC=+0.122 (n=1481)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.61€ cuando `hora_utc` > 16.0 (IC base=+0.089)

- **PATRÓN** `ibs_20min` > `0.5559` → IC=+0.167 (n=2815)

  - _Acción_: Kelly boost +0.84€ cuando `ibs_20min` > 0.5559 (IC base=+0.089)

- **PATRÓN** `dist_vwap_pct` > `0.4071` → IC=+0.180 (n=953)

  - _Acción_: Kelly boost +0.90€ cuando `dist_vwap_pct` > 0.4071 (IC base=+0.089)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.186` → IC=+0.159 (n=688)

  - _Acción_: Kelly boost +0.80€ cuando `sigma_ewma_delta_pct` > 10.186 (IC base=+0.089)

- **PATRÓN** `volumen_pendiente_norm` > `0.2779` → IC=+0.131 (n=445)

  - _Acción_: Kelly boost +0.65€ cuando `volumen_pendiente_norm` > 0.2779 (IC base=+0.089)

- **PATRÓN** `sigma_h` > `0.0073` → IC=+0.134 (n=1800)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.67€ cuando `sigma_h` > 0.0073 (IC base=+0.117)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.133 (n=2459)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.66€ cuando `hora_utc` > 7.0 (IC base=+0.117)

- **PATRÓN** `ibs_20min` < `0.5714` → IC=+0.196 (n=2623)

  - _Acción_: Kelly boost +0.98€ cuando `ibs_20min` < 0.5714 (IC base=+0.117)

- **PATRÓN** `dist_vwap_pct` < `0.1621` → IC=+0.127 (n=2319)

  - _Acción_: Kelly boost +0.64€ cuando `dist_vwap_pct` < 0.1621 (IC base=+0.117)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.522` → IC=+0.141 (n=1165)

  - _Acción_: Kelly boost +0.70€ cuando `sigma_ewma_delta_pct` > 2.522 (IC base=+0.117)

- **PATRÓN** `sigma_ewma_delta_pct` < `5.259` → IC=+0.135 (n=2666)

  - _Acción_: Kelly boost +0.68€ cuando `sigma_ewma_delta_pct` < 5.259 (IC base=+0.117)

- **PATRÓN** `volumen_regimen` > `1.1082` → IC=+0.149 (n=770)

  - _Acción_: Kelly boost +0.74€ cuando `volumen_regimen` > 1.1082 (IC base=+0.117)

- **PATRÓN** `volumen_pendiente_norm` > `0.225` → IC=+0.207 (n=510)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.225 (IC base=+0.117)

- **PATRÓN** `volumen_spike_ratio` < `1.4292` → IC=+0.141 (n=845)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_spike_ratio` < 1.4292 (IC base=+0.117)

- **PATRÓN** `volumen_spike_ratio` > `1.8281` → IC=+0.139 (n=1689)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_spike_ratio` > 1.8281 (IC base=+0.117)

### GBM_LATE_60M#BTC#60min
- **FILTRO** `ibs_20min` < `0.569` → IC=-0.120 (n=364)

  - _Acción_: SKIP cuando `ibs_20min` < 0.569
  - _Potencial_: sin este filtro IC_bueno=+0.157 (n=741)

- **PATRÓN** `sigma_h` < `0.0058` → IC=+0.122 (n=757)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.61€ cuando `sigma_h` < 0.0058 (IC base=+0.065)

- **PATRÓN** `ibs_20min` > `0.569` → IC=+0.157 (n=741)

  - _Acción_: Kelly boost +0.78€ cuando `ibs_20min` > 0.569 (IC base=+0.065)

- **PATRÓN** `dist_vwap_pct` > `0.3197` → IC=+0.185 (n=255)

  - _Acción_: Kelly boost +0.92€ cuando `dist_vwap_pct` > 0.3197 (IC base=+0.065)

- **PATRÓN** `ibs_20min` < `0.0612` → IC=+0.249 (n=353)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0612 (IC base=+0.060)

- **PATRÓN** `volumen_pendiente_norm` > `0.2132` → IC=+0.169 (n=164)

  - _Acción_: Kelly boost +0.84€ cuando `volumen_pendiente_norm` > 0.2132 (IC base=+0.060)

### GBM_LATE_60M#ETH#60min
- **PATRÓN** `sigma_h` < `0.0044` → IC=+0.155 (n=398)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.78€ cuando `sigma_h` < 0.0044 (IC base=+0.067)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.122 (n=451)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.61€ cuando `hora_utc` > 15.0 (IC base=+0.067)

- **PATRÓN** `ibs_20min` > `0.5196` → IC=+0.161 (n=780)

  - _Acción_: Kelly boost +0.81€ cuando `ibs_20min` > 0.5196 (IC base=+0.067)

- **PATRÓN** `dist_vwap_pct` > `0.1925` → IC=+0.161 (n=370)

  - _Acción_: Kelly boost +0.81€ cuando `dist_vwap_pct` > 0.1925 (IC base=+0.067)

- **PATRÓN** `sigma_ewma_delta_pct` > `12.029` → IC=+0.174 (n=191)

  - _Acción_: Kelly boost +0.87€ cuando `sigma_ewma_delta_pct` > 12.029 (IC base=+0.067)

- **PATRÓN** `ibs_20min` < `0.3043` → IC=+0.230 (n=442)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3043 (IC base=+0.056)

- **PATRÓN** `volumen_pendiente_norm` > `0.2047` → IC=+0.139 (n=128)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_pendiente_norm` > 0.2047 (IC base=+0.056)

- **PATRÓN** `volumen_spike_ratio` < `1.3904` → IC=+0.131 (n=212)

  - _Acción_: Kelly boost +0.65€ cuando `volumen_spike_ratio` < 1.3904 (IC base=+0.056)

### GBM_LATE_60M#SOL#60min
- **PATRÓN** `ibs_20min` > `0.7143` → IC=+0.145 (n=677)

  - _Acción_: Kelly boost +0.73€ cuando `ibs_20min` > 0.7143 (IC base=+0.046)

- **PATRÓN** `dist_vwap_pct` > `0.7614` → IC=+0.168 (n=239)

  - _Acción_: Kelly boost +0.84€ cuando `dist_vwap_pct` > 0.7614 (IC base=+0.046)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.006` → IC=+0.122 (n=284)

  - _Acción_: Kelly boost +0.61€ cuando `sigma_ewma_delta_pct` > 7.006 (IC base=+0.046)

- **PATRÓN** `sigma_h` < `0.0102` → IC=+0.180 (n=476)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.90€ cuando `sigma_h` < 0.0102 (IC base=+0.103)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.142 (n=255)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.71€ cuando `hora_utc` > 17.0 (IC base=+0.103)

- **PATRÓN** `ibs_20min` < `0.5098` → IC=+0.200 (n=682)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.5098 (IC base=+0.103)

- **PATRÓN** `dist_vwap_pct` < `0.2261` → IC=+0.151 (n=681)

  - _Acción_: Kelly boost +0.76€ cuando `dist_vwap_pct` < 0.2261 (IC base=+0.103)

- **PATRÓN** `sigma_ewma_delta_pct` > `4.112` → IC=+0.227 (n=170)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 4.112 (IC base=+0.103)

- **PATRÓN** `volumen_regimen` > `1.1218` → IC=+0.187 (n=228)

  - _Acción_: Kelly boost +0.93€ cuando `volumen_regimen` > 1.1218 (IC base=+0.103)

- **PATRÓN** `volumen_pendiente_norm` > `0.281` → IC=+0.193 (n=86)

  - _Acción_: Kelly boost +0.97€ cuando `volumen_pendiente_norm` > 0.281 (IC base=+0.103)

- **PATRÓN** `volumen_spike_ratio` > `1.8873` → IC=+0.139 (n=433)

  - _Acción_: Kelly boost +0.70€ cuando `volumen_spike_ratio` > 1.8873 (IC base=+0.103)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.131 (n=372)

  - _Acción_: Kelly boost +0.66€ cuando `libro_spread` < 0.03 (IC base=+0.103)

### GBM_LATE_60M#XRP#60min
- **PATRÓN** `sigma_h` > `0.0118` → IC=+0.369 (n=97)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0118 (IC base=+0.289)

- **PATRÓN** `hora_utc` < `18.0` → IC=+0.309 (n=155)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 18.0 (IC base=+0.289)

- **PATRÓN** `ibs_20min` < `0.9402` → IC=+0.298 (n=127)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.9402 (IC base=+0.289)

- **PATRÓN** `ibs_20min` > `0.5696` → IC=+0.315 (n=144)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.5696 (IC base=+0.289)

- **PATRÓN** `dist_vwap_pct` > `0.6432` → IC=+0.405 (n=61)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.6432 (IC base=+0.289)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.04` → IC=+0.313 (n=105)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 2.04 (IC base=+0.289)

- **PATRÓN** `volumen_regimen` < `0.8717` → IC=+0.298 (n=97)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8717 (IC base=+0.289)

- **PATRÓN** `volumen_regimen` > `0.6768` → IC=+0.301 (n=129)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6768 (IC base=+0.289)

- **PATRÓN** `volumen_pendiente_norm` < `0.2898` → IC=+0.294 (n=168)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.2898 (IC base=+0.289)

- **PATRÓN** `volumen_pendiente_norm` > `0.1895` → IC=+0.325 (n=38)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1895 (IC base=+0.289)

- **PATRÓN** `volumen_spike_ratio` < `3.0062` → IC=+0.319 (n=142)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 3.0062 (IC base=+0.289)

- **PATRÓN** `libro_spread` < `0.07` → IC=+0.299 (n=167)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.07 (IC base=+0.289)

- **PATRÓN** `libro_liquidez` > `1597.88` → IC=+0.338 (n=66)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1597.88 (IC base=+0.289)

- **PATRÓN** `sigma_h` < `0.0091` → IC=+0.338 (n=72)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0091 (IC base=+0.323)

- **PATRÓN** `sigma_h` > `0.0106` → IC=+0.329 (n=109)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0106 (IC base=+0.323)

- **PATRÓN** `drift_60min` |x|≤ `0.1499` → IC=+0.342 (n=55)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1499 (IC base=+0.323)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.362 (n=165)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 7.0 (IC base=+0.323)

- **PATRÓN** `ibs_20min` < `0.0558` → IC=+0.360 (n=55)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0558 (IC base=+0.323)

- **PATRÓN** `ibs_20min` > `0.2914` → IC=+0.338 (n=109)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.2914 (IC base=+0.323)

- **PATRÓN** `sigma_ewma_delta_pct` > `4.836` → IC=+0.372 (n=45)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 4.836 (IC base=+0.323)

- **PATRÓN** `volumen_regimen` > `1.0586` → IC=+0.370 (n=75)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0586 (IC base=+0.323)

- **PATRÓN** `volumen_pendiente_norm` > `0.1743` → IC=+0.404 (n=50)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1743 (IC base=+0.323)

- **PATRÓN** `volumen_spike_ratio` < `1.5421` → IC=+0.357 (n=54)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5421 (IC base=+0.323)

- **PATRÓN** `volumen_spike_ratio` > `3.2641` → IC=+0.357 (n=54)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 3.2641 (IC base=+0.323)

- **PATRÓN** `libro_spread` < `0.05` → IC=+0.335 (n=101)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.05 (IC base=+0.323)

- **PATRÓN** `libro_liquidez` > `1673.8982` → IC=+0.360 (n=55)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1673.8982 (IC base=+0.323)

### GBM_LATE_60M_FADE
- **FILTRO** `hora_utc` > `7.0` → IC=-0.310 (n=98)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 7.0
  - _Potencial_: sin este filtro IC_bueno=-0.199 (n=347)

- **FILTRO** `volumen_regimen` < `0.8856` → IC=-0.308 (n=144)

  - _Acción_: SKIP cuando `volumen_regimen` < 0.8856
  - _Potencial_: sin este filtro IC_bueno=-0.183 (n=295)

- **FILTRO** `libro_liquidez` < `888.9132` → IC=-0.243 (n=111)

  - _Acción_: SKIP cuando `libro_liquidez` < 888.9132
  - _Potencial_: sin este filtro IC_bueno=-0.217 (n=334)

- **FILTRO** `hora_utc` > `10.0` → IC=-0.304 (n=202)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 10.0
  - _Potencial_: sin este filtro IC_bueno=-0.216 (n=206)

- **FILTRO** `dist_vwap_pct` > `0.4614` → IC=-0.405 (n=19)

  - _Acción_: SKIP cuando `dist_vwap_pct` > 0.4614
  - _Potencial_: sin este filtro IC_bueno=-0.262 (n=372)

- **FILTRO** `volumen_pendiente_norm` > `0.0448` → IC=-0.379 (n=31)

  - _Acción_: SKIP cuando `volumen_pendiente_norm` > 0.0448
  - _Potencial_: sin este filtro IC_bueno=-0.242 (n=281)

### GBM_LATE_60M_FADE#BTC#60min
- **FILTRO** `hora_utc` > `8.0` → IC=-0.306 (n=34)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 8.0
  - _Potencial_: sin este filtro IC_bueno=-0.225 (n=107)

- **FILTRO** `ibs_20min` < `0.0588` → IC=-0.311 (n=35)

  - _Acción_: SKIP cuando `ibs_20min` < 0.0588
  - _Potencial_: sin este filtro IC_bueno=-0.222 (n=106)

- **FILTRO** `drift_60min` |x|> `0.0903` → IC=-0.315 (n=79)
  - _Por qué funciona_: drift fuerte en 1h → el movimiento ya está priceado en Polymarket; edge agotado
  - _Acción_: SKIP cuando `drift_60min` |x|> 0.0903
  - _Potencial_: sin este filtro IC_bueno=-0.171 (n=80)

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

- **FILTRO** `volumen_regimen` > `1.0845` → IC=-0.180 (n=48)

  - _Acción_: SKIP cuando `volumen_regimen` > 1.0845
  - _Potencial_: sin este filtro IC_bueno=-0.167 (n=94)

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
- **FILTRO** `drift_60min` |x|> `0.2366` → IC=-0.350 (n=38)
  - _Por qué funciona_: drift fuerte en 1h → el movimiento ya está priceado en Polymarket; edge agotado
  - _Acción_: SKIP cuando `drift_60min` |x|> 0.2366
  - _Potencial_: sin este filtro IC_bueno=-0.206 (n=117)

- **FILTRO** `ibs_20min` < `0.6863` → IC=-0.281 (n=117)

  - _Acción_: SKIP cuando `ibs_20min` < 0.6863
  - _Potencial_: sin este filtro IC_bueno=-0.134 (n=39)

- **FILTRO** `volumen_pendiente_norm` > `0.1299` → IC=-0.263 (n=36)

  - _Acción_: SKIP cuando `volumen_pendiente_norm` > 0.1299
  - _Potencial_: sin este filtro IC_bueno=-0.240 (n=94)

- **FILTRO** `dist_vwap_pct` > `0.2836` → IC=-0.357 (n=19)

  - _Acción_: SKIP cuando `dist_vwap_pct` > 0.2836
  - _Potencial_: sin este filtro IC_bueno=-0.197 (n=64)

- **FILTRO** `volumen_regimen` < `0.9792` → IC=-0.431 (n=27)

  - _Acción_: SKIP cuando `volumen_regimen` < 0.9792
  - _Potencial_: sin este filtro IC_bueno=-0.138 (n=56)

### GBM_LATE_60M_PYCONFIRMADO
- **PATRÓN** `sigma_h` > `0.0105` → IC=+0.269 (n=344)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0105 (IC base=+0.167)

- **PATRÓN** `hora_utc` > `16.0` → IC=+0.186 (n=473)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.93€ cuando `hora_utc` > 16.0 (IC base=+0.167)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.171 (n=390)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.85€ cuando `hora_utc` < 6.0 (IC base=+0.167)

- **PATRÓN** `ibs_20min` > `0.68` → IC=+0.204 (n=1032)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.68 (IC base=+0.167)

- **PATRÓN** `dist_vwap_pct` > `0.8933` → IC=+0.312 (n=168)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.8933 (IC base=+0.167)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.025` → IC=+0.192 (n=248)

  - _Acción_: Kelly boost +0.96€ cuando `sigma_ewma_delta_pct` > 10.025 (IC base=+0.167)

- **PATRÓN** `volumen_regimen` < `0.6229` → IC=+0.188 (n=335)

  - _Acción_: Kelly boost +0.94€ cuando `volumen_regimen` < 0.6229 (IC base=+0.167)

- **PATRÓN** `volumen_regimen` > `1.1961` → IC=+0.188 (n=334)

  - _Acción_: Kelly boost +0.94€ cuando `volumen_regimen` > 1.1961 (IC base=+0.167)

- **PATRÓN** `volumen_pendiente_norm` < `0.0701` → IC=+0.189 (n=792)

  - _Acción_: Kelly boost +0.94€ cuando `volumen_pendiente_norm` < 0.0701 (IC base=+0.167)

- **PATRÓN** `volumen_spike_ratio` < `1.5276` → IC=+0.196 (n=406)

  - _Acción_: Kelly boost +0.98€ cuando `volumen_spike_ratio` < 1.5276 (IC base=+0.167)

### GBM_LATE_60M_PYCONFIRMADO#BTC#60min
- **FILTRO** `ibs_20min` < `0.7198` → IC=-0.159 (n=89)

  - _Acción_: SKIP cuando `ibs_20min` < 0.7198
  - _Potencial_: sin este filtro IC_bueno=+0.128 (n=267)

- **PATRÓN** `ibs_20min` > `0.7198` → IC=+0.128 (n=267)

  - _Acción_: Kelly boost +0.64€ cuando `ibs_20min` > 0.7198 (IC base=+0.056)

- **PATRÓN** `dist_vwap_pct` > `0.3381` → IC=+0.236 (n=89)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.3381 (IC base=+0.056)

- **PATRÓN** `ibs_20min` < `0.2587` → IC=+0.141 (n=486)

  - _Acción_: Kelly boost +0.71€ cuando `ibs_20min` < 0.2587 (IC base=+0.078)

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
- **FILTRO** `dist_vwap_pct` > `0.1955` → IC=-0.160 (n=48)

  - _Acción_: SKIP cuando `dist_vwap_pct` > 0.1955
  - _Potencial_: sin este filtro IC_bueno=-0.054 (n=200)

- **FILTRO** `volumen_regimen` < `0.9456` → IC=-0.143 (n=124)

  - _Acción_: SKIP cuando `volumen_regimen` < 0.9456
  - _Potencial_: sin este filtro IC_bueno=-0.008 (n=124)

- **PATRÓN** `sigma_h` > `0.0127` → IC=+0.356 (n=123)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0127 (IC base=+0.282)

- **PATRÓN** `hora_utc` > `8.0` → IC=+0.302 (n=332)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 8.0 (IC base=+0.282)

- **PATRÓN** `ibs_20min` > `0.6132` → IC=+0.299 (n=367)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.6132 (IC base=+0.282)

- **PATRÓN** `dist_vwap_pct` > `1.0182` → IC=+0.401 (n=69)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.0182 (IC base=+0.282)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.006` → IC=+0.358 (n=111)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.006 (IC base=+0.282)

- **PATRÓN** `volumen_regimen` < `0.6195` → IC=+0.300 (n=123)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6195 (IC base=+0.282)

- **PATRÓN** `volumen_regimen` > `1.163` → IC=+0.292 (n=123)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.163 (IC base=+0.282)

- **PATRÓN** `volumen_pendiente_norm` < `0.2182` → IC=+0.309 (n=343)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.2182 (IC base=+0.282)

- **PATRÓN** `volumen_pendiente_norm` > `0.0911` → IC=+0.316 (n=134)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0911 (IC base=+0.282)

- **PATRÓN** `volumen_spike_ratio` < `1.498` → IC=+0.333 (n=136)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.498 (IC base=+0.282)

- **PATRÓN** `volumen_spike_ratio` > `2.4648` → IC=+0.338 (n=103)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.4648 (IC base=+0.282)

### LATE_WINDOW_5MIN
- **FILTRO** `es_ntm_5min` < `1.0` → IC=-0.132 (n=17)

  - _Acción_: SKIP cuando `es_ntm_5min` < 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.325 (n=232)

- **PATRÓN** `drift_ventana_pct` |x|> `0.558` → IC=+0.385 (n=59)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.558 (IC base=+0.322)

- **PATRÓN** `elapsed_s` > `232.8` → IC=+0.369 (n=59)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 232.8 (IC base=+0.322)

- **PATRÓN** `drift_15min` |x|≤ `1.1372` → IC=+0.369 (n=59)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 1.1372 (IC base=+0.322)

- **PATRÓN** `drift_60min` |x|≤ `0.6648` → IC=+0.400 (n=118)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.6648 (IC base=+0.322)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.375 (n=198)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.322)

- **PATRÓN** `ballena_activa_n` < `1642.0` → IC=+0.354 (n=176)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 1642.0 (IC base=+0.322)

- **PATRÓN** `drift_ventana_pct` |x|> `0.4517` → IC=+0.331 (n=63)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.4517 (IC base=+0.293)

- **PATRÓN** `elapsed_s` > `226.1` → IC=+0.364 (n=86)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 226.1 (IC base=+0.293)

- **PATRÓN** `drift_15min` |x|≤ `2.354` → IC=+0.320 (n=165)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 2.354 (IC base=+0.293)

- **PATRÓN** `drift_60min` |x|≤ `0.6801` → IC=+0.327 (n=125)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.6801 (IC base=+0.293)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.325 (n=232)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.293)

- **PATRÓN** `ballena_activa_n` < `1261.0` → IC=+0.382 (n=125)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 1261.0 (IC base=+0.293)

### LATE_WINDOW_5MIN#BTC#5min
- **FILTRO** `es_ntm_5min` < `1.0` → IC=-0.132 (n=17)

  - _Acción_: SKIP cuando `es_ntm_5min` < 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.325 (n=232)

- **PATRÓN** `drift_ventana_pct` |x|> `0.558` → IC=+0.385 (n=59)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.558 (IC base=+0.322)

- **PATRÓN** `elapsed_s` > `232.8` → IC=+0.369 (n=59)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 232.8 (IC base=+0.322)

- **PATRÓN** `drift_15min` |x|≤ `1.1372` → IC=+0.369 (n=59)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 1.1372 (IC base=+0.322)

- **PATRÓN** `drift_60min` |x|≤ `0.6648` → IC=+0.400 (n=118)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.6648 (IC base=+0.322)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.375 (n=198)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.322)

- **PATRÓN** `ballena_activa_n` < `1642.0` → IC=+0.354 (n=176)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 1642.0 (IC base=+0.322)

- **PATRÓN** `drift_ventana_pct` |x|> `0.4517` → IC=+0.331 (n=63)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.4517 (IC base=+0.293)

- **PATRÓN** `elapsed_s` > `226.1` → IC=+0.364 (n=86)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 226.1 (IC base=+0.293)

- **PATRÓN** `drift_15min` |x|≤ `2.354` → IC=+0.320 (n=165)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 2.354 (IC base=+0.293)

- **PATRÓN** `drift_60min` |x|≤ `0.6801` → IC=+0.327 (n=125)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.6801 (IC base=+0.293)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.325 (n=232)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.293)

- **PATRÓN** `ballena_activa_n` < `1261.0` → IC=+0.382 (n=125)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 1261.0 (IC base=+0.293)

### LIQUIDACIONES_15M
- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.184 (n=17)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.079 (n=321)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.333 (n=16)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.071 (n=322)

- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.152 (n=21)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.039 (n=2091)

### LIQUIDACIONES_15M#BNB#15min
- **PATRÓN** `liq_n` > `2.0` → IC=+0.173 (n=108)

  - _Acción_: Kelly boost +0.86€ cuando `liq_n` > 2.0 (IC base=+0.072)

### LIQUIDACIONES_15M#DOGE#15min
- **FILTRO** `py_entrada` < `0.5` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `py_entrada` < 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.071 (n=243)

### LIQUIDACIONES_15M#ETH#15min
- **FILTRO** `liq_usd_total` < `1211.34` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_usd_total` < 1211.34
  - _Potencial_: sin este filtro IC_bueno=-0.104 (n=46)

- **FILTRO** `py_entrada` < `0.425` → IC=-0.309 (n=19)

  - _Acción_: SKIP cuando `py_entrada` < 0.425
  - _Potencial_: sin este filtro IC_bueno=-0.023 (n=42)

### LIQUIDACIONES_15M#SOL#15min
- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.132 (n=17)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.067 (n=28)

- **FILTRO** `libro_spread` > `0.02` → IC=-0.125 (n=30)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=+0.007 (n=298)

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
  - _Potencial_: sin este filtro IC_bueno=+0.026 (n=4555)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.283 (n=21)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.035 (n=323)

- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.273 (n=64)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.082 (n=280)

- **FILTRO** `ballena_activa_n` > `61.0` → IC=-0.183 (n=77)

  - _Acción_: SKIP cuando `ballena_activa_n` > 61.0
  - _Potencial_: sin este filtro IC_bueno=+0.117 (n=233)

### LIQUIDACIONES_5M#BTC#5min
- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.324 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.000 (n=22)

- **FILTRO** `hora_utc` > `10.0` → IC=-0.167 (n=22)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 10.0
  - _Potencial_: sin este filtro IC_bueno=-0.088 (n=15)

- **FILTRO** `libro_liquidez` < `13988.6712` → IC=-0.200 (n=18)

  - _Acción_: SKIP cuando `libro_liquidez` < 13988.6712
  - _Potencial_: sin este filtro IC_bueno=-0.071 (n=19)

- **FILTRO** `ballena_activa_n` > `558.0` → IC=-0.227 (n=20)

  - _Acción_: SKIP cuando `ballena_activa_n` > 558.0
  - _Potencial_: sin este filtro IC_bueno=+0.200 (n=8)

- **PATRÓN** `py_entrada` < `0.495` → IC=+0.148 (n=367)

  - _Acción_: Kelly boost +0.74€ cuando `py_entrada` < 0.495 (IC base=+0.037)

### LIQUIDACIONES_5M#DOGE#5min
- **PATRÓN** `liq_n` > `3.0` → IC=+0.258 (n=64)

  - _Acción_: Kelly boost +1.00€ cuando `liq_n` > 3.0 (IC base=+0.123)

- **PATRÓN** `liq_usd_total` > `642.87` → IC=+0.194 (n=109)

  - _Acción_: Kelly boost +0.97€ cuando `liq_usd_total` > 642.87 (IC base=+0.123)

- **PATRÓN** `hora_utc` < `9.0` → IC=+0.158 (n=115)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.79€ cuando `hora_utc` < 9.0 (IC base=+0.123)

- **PATRÓN** `py_entrada` > `0.5` → IC=+0.130 (n=171)

  - _Acción_: Kelly boost +0.65€ cuando `py_entrada` > 0.5 (IC base=+0.123)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.157 (n=173)

  - _Acción_: Kelly boost +0.79€ cuando `libro_spread` < 0.04 (IC base=+0.123)

### LIQUIDACIONES_5M#ETH#5min
- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.167 (n=16)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.033 (n=1814)

- **FILTRO** `py_entrada` > `0.505` → IC=-0.125 (n=62)

  - _Acción_: SKIP cuando `py_entrada` > 0.505
  - _Potencial_: sin este filtro IC_bueno=+0.037 (n=1768)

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
  - _Potencial_: sin este filtro IC_bueno=+0.025 (n=789)

- **FILTRO** `libro_spread` > `0.02` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=+0.022 (n=798)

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
  - _Potencial_: sin este filtro IC_bueno=-0.061 (n=1271)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.122 (n=80)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.061 (n=1271)

- **FILTRO** `liq_imbalance` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.012 (n=1778)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.012 (n=1778)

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
  - _Potencial_: sin este filtro IC_bueno=+0.005 (n=521)

### LIQUIDACIONES_60M#ETH#60min
- **FILTRO** `py_entrada` < `0.445` → IC=-0.135 (n=50)

  - _Acción_: SKIP cuando `py_entrada` < 0.445
  - _Potencial_: sin este filtro IC_bueno=-0.041 (n=366)

### LIQUIDACIONES_60M#SOL#60min
- **FILTRO** `liq_imbalance` |x|≤ `1.0` → IC=-0.125 (n=30)

  - _Acción_: SKIP cuando `liq_imbalance` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.055 (n=508)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.125 (n=30)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.055 (n=508)

- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.043 (n=477)

### LIQUIDACIONES_DEPTH_FASE0
- **FILTRO** `py_entrada` < `0.4` → IC=-0.129 (n=4125)

  - _Acción_: SKIP cuando `py_entrada` < 0.4
  - _Potencial_: sin este filtro IC_bueno=-0.010 (n=10650)

### LIQUIDACIONES_DEPTH_FASE0#BNB#5min
- **FILTRO** `hora_utc` > `14.0` → IC=-0.146 (n=125)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 14.0
  - _Potencial_: sin este filtro IC_bueno=+0.006 (n=164)

- **FILTRO** `py_entrada` > `0.61` → IC=-0.184 (n=17)

  - _Acción_: SKIP cuando `py_entrada` > 0.61
  - _Potencial_: sin este filtro IC_bueno=-0.057 (n=95)

- **FILTRO** `hora_utc` < `17.0` → IC=-0.123 (n=83)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 17.0
  - _Potencial_: sin este filtro IC_bueno=+0.048 (n=29)

### LIQUIDACIONES_DEPTH_FASE0#BTC#15min
- **FILTRO** `py_entrada` < `0.4` → IC=-0.158 (n=510)

  - _Acción_: SKIP cuando `py_entrada` < 0.4
  - _Potencial_: sin este filtro IC_bueno=-0.003 (n=1218)

### LIQUIDACIONES_DEPTH_FASE0#BTC#5min
- **FILTRO** `py_entrada` > `0.6` → IC=-0.151 (n=413)

  - _Acción_: SKIP cuando `py_entrada` > 0.6
  - _Potencial_: sin este filtro IC_bueno=+0.038 (n=1067)

- **PATRÓN** `py_entrada` < `0.51` → IC=+0.134 (n=500)

  - _Acción_: Kelly boost +0.67€ cuando `py_entrada` < 0.51 (IC base=-0.015)

### LIQUIDACIONES_DEPTH_FASE0#DOGE#15min
- **FILTRO** `py_entrada` < `0.39` → IC=-0.144 (n=130)

  - _Acción_: SKIP cuando `py_entrada` < 0.39
  - _Potencial_: sin este filtro IC_bueno=-0.011 (n=622)

### LIQUIDACIONES_DEPTH_FASE0#DOGE#5min
- **FILTRO** `py_entrada` < `0.41` → IC=-0.133 (n=243)

  - _Acción_: SKIP cuando `py_entrada` < 0.41
  - _Potencial_: sin este filtro IC_bueno=+0.001 (n=499)

### LIQUIDACIONES_DEPTH_FASE0#ETH#5min
- **PATRÓN** `py_entrada` < `0.51` → IC=+0.129 (n=402)

  - _Acción_: Kelly boost +0.64€ cuando `py_entrada` < 0.51 (IC base=-0.026)

### LIQUIDACIONES_DEPTH_FASE0#SOL#15min
- **FILTRO** `py_entrada` < `0.4` → IC=-0.134 (n=427)

  - _Acción_: SKIP cuando `py_entrada` < 0.4
  - _Potencial_: sin este filtro IC_bueno=+0.008 (n=889)

### LIQUIDACIONES_DEPTH_FASE0#SOL#5min
- **FILTRO** `py_entrada` < `0.43` → IC=-0.121 (n=715)

  - _Acción_: SKIP cuando `py_entrada` < 0.43
  - _Potencial_: sin este filtro IC_bueno=+0.041 (n=737)

### LIQUIDACIONES_DEPTH_FASE0#XRP#15min
- **FILTRO** `py_entrada` < `0.43` → IC=-0.123 (n=674)

  - _Acción_: SKIP cuando `py_entrada` < 0.43
  - _Potencial_: sin este filtro IC_bueno=+0.027 (n=706)

### LIQUIDACIONES_DEPTH_FASE0#XRP#5min
- **FILTRO** `py_entrada` < `0.41` → IC=-0.162 (n=512)

  - _Acción_: SKIP cuando `py_entrada` < 0.41
  - _Potencial_: sin este filtro IC_bueno=-0.017 (n=1042)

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

- **FILTRO** `py_entrada` > `0.57` → IC=-0.155 (n=1173)

  - _Acción_: SKIP cuando `py_entrada` > 0.57
  - _Potencial_: sin este filtro IC_bueno=-0.011 (n=3521)

- **FILTRO** `py_entrada` < `0.505` → IC=-0.239 (n=21)

  - _Acción_: SKIP cuando `py_entrada` < 0.505
  - _Potencial_: sin este filtro IC_bueno=-0.046 (n=4673)

### MOMENTUM_IBS_15M_FADE#BTC#15min
- **FILTRO** `hora_utc` > `20.0` → IC=-0.146 (n=125)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 20.0
  - _Potencial_: sin este filtro IC_bueno=-0.088 (n=447)

- **FILTRO** `ballena_activa_n` > `221.0` → IC=-0.269 (n=141)

  - _Acción_: SKIP cuando `ballena_activa_n` > 221.0
  - _Potencial_: sin este filtro IC_bueno=-0.046 (n=430)

- **FILTRO** `ballena_activa_n` > `253.0` → IC=-0.149 (n=437)

  - _Acción_: SKIP cuando `ballena_activa_n` > 253.0
  - _Potencial_: sin este filtro IC_bueno=-0.002 (n=1325)

### MOMENTUM_IBS_15M_FADE#DOGE#15min
- **FILTRO** `ibs_20min` > `0.7714` → IC=-0.167 (n=19)

  - _Acción_: SKIP cuando `ibs_20min` > 0.7714
  - _Potencial_: sin este filtro IC_bueno=+0.025 (n=59)

### MOMENTUM_IBS_15M_FADE#ETH#15min
- **FILTRO** `py_entrada` < `0.395` → IC=-0.230 (n=72)

  - _Acción_: SKIP cuando `py_entrada` < 0.395
  - _Potencial_: sin este filtro IC_bueno=-0.076 (n=262)

- **FILTRO** `libro_liquidez` < `3613.7014` → IC=-0.152 (n=110)

  - _Acción_: SKIP cuando `libro_liquidez` < 3613.7014
  - _Potencial_: sin este filtro IC_bueno=-0.088 (n=224)

- **FILTRO** `hora_utc` < `7.0` → IC=-0.204 (n=113)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 7.0
  - _Potencial_: sin este filtro IC_bueno=-0.091 (n=392)

- **FILTRO** `ballena_activa_n` > `106.0` → IC=-0.177 (n=122)

  - _Acción_: SKIP cuando `ballena_activa_n` > 106.0
  - _Potencial_: sin este filtro IC_bueno=-0.100 (n=375)

- **FILTRO** `libro_liquidez` < `3284.2423` → IC=-0.179 (n=166)

  - _Acción_: SKIP cuando `libro_liquidez` < 3284.2423
  - _Potencial_: sin este filtro IC_bueno=-0.086 (n=339)

### MOMENTUM_IBS_15M_FADE#SOL#15min
- **FILTRO** `ballena_activa_n` > `6.0` → IC=-0.177 (n=339)

  - _Acción_: SKIP cuando `ballena_activa_n` > 6.0
  - _Potencial_: sin este filtro IC_bueno=-0.007 (n=668)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.192 (n=24)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.061 (n=983)

- **FILTRO** `ibs_20min` > `0.84` → IC=-0.123 (n=695)

  - _Acción_: SKIP cuando `ibs_20min` > 0.84
  - _Potencial_: sin este filtro IC_bueno=+0.005 (n=707)

- **FILTRO** `ballena_activa_n` > `27.0` → IC=-0.182 (n=347)

  - _Acción_: SKIP cuando `ballena_activa_n` > 27.0
  - _Potencial_: sin este filtro IC_bueno=-0.016 (n=1046)

### MOMENTUM_IBS_15M_FADE#XRP#15min
- **FILTRO** `hora_utc` < `14.0` → IC=-0.141 (n=76)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 14.0
  - _Potencial_: sin este filtro IC_bueno=+0.006 (n=237)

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

### MOMENTUM_IBS_5M#XRP#5min
- **FILTRO** `py_entrada` < `0.5` → IC=-0.122 (n=35)

  - _Acción_: SKIP cuando `py_entrada` < 0.5
  - _Potencial_: sin este filtro IC_bueno=-0.013 (n=257)

- **FILTRO** `py_entrada` > `0.505` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `py_entrada` > 0.505
  - _Potencial_: sin este filtro IC_bueno=+0.033 (n=289)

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
  - _Potencial_: sin este filtro IC_bueno=-0.042 (n=1375)

- **FILTRO** `py_entrada` > `0.54` → IC=-0.143 (n=239)

  - _Acción_: SKIP cuando `py_entrada` > 0.54
  - _Potencial_: sin este filtro IC_bueno=-0.025 (n=737)

### MOMENTUM_IBS_5M_FADE#ETH#5min
- **FILTRO** `py_entrada` < `0.505` → IC=-0.129 (n=33)

  - _Acción_: SKIP cuando `py_entrada` < 0.505
  - _Potencial_: sin este filtro IC_bueno=-0.001 (n=1458)

- **FILTRO** `py_entrada` > `0.56` → IC=-0.152 (n=303)

  - _Acción_: SKIP cuando `py_entrada` > 0.56
  - _Potencial_: sin este filtro IC_bueno=-0.013 (n=916)

### MOMENTUM_IBS_5M_FADE#SOL#5min
- **FILTRO** `ballena_activa_n` > `24.0` → IC=-0.141 (n=129)

  - _Acción_: SKIP cuando `ballena_activa_n` > 24.0
  - _Potencial_: sin este filtro IC_bueno=-0.032 (n=404)

- **FILTRO** `libro_spread` > `0.02` → IC=-0.231 (n=50)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=-0.039 (n=484)

- **FILTRO** `py_entrada` > `0.575` → IC=-0.211 (n=199)

  - _Acción_: SKIP cuando `py_entrada` > 0.575
  - _Potencial_: sin este filtro IC_bueno=-0.019 (n=612)

- **FILTRO** `ballena_activa_n` > `7.0` → IC=-0.164 (n=266)

  - _Acción_: SKIP cuando `ballena_activa_n` > 7.0
  - _Potencial_: sin este filtro IC_bueno=-0.016 (n=517)

- **FILTRO** `libro_liquidez` < `3319.6727` → IC=-0.147 (n=202)

  - _Acción_: SKIP cuando `libro_liquidez` < 3319.6727
  - _Potencial_: sin este filtro IC_bueno=-0.040 (n=609)

### MOMENTUM_IBS_5M_FADE#XRP#5min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.121 (n=56)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.029 (n=582)

### ORDER_FLOW_5M
- **PATRÓN** `delta_ratio` |x|> `0.4305` → IC=+0.140 (n=823)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +0.70€ cuando `delta_ratio` |x|> 0.4305 (IC base=+0.122)

- **PATRÓN** `hora_utc` < `4.0` → IC=+0.131 (n=653)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.65€ cuando `hora_utc` < 4.0 (IC base=+0.122)

- **PATRÓN** `total_vol_5m` < `464.449` → IC=+0.159 (n=605)

  - _Acción_: Kelly boost +0.79€ cuando `total_vol_5m` < 464.449 (IC base=+0.122)

- **PATRÓN** `libro_liquidez` > `4291.9162` → IC=+0.127 (n=604)

  - _Acción_: Kelly boost +0.64€ cuando `libro_liquidez` > 4291.9162 (IC base=+0.122)

### ORDER_FLOW_5M#BNB#5min
- **PATRÓN** `delta_ratio` |x|> `0.4393` → IC=+0.138 (n=139)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +0.69€ cuando `delta_ratio` |x|> 0.4393 (IC base=+0.138)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.181 (n=189)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.90€ cuando `hora_utc` > 15.0 (IC base=+0.138)

- **PATRÓN** `total_vol_5m` < `285.595` → IC=+0.167 (n=277)

  - _Acción_: Kelly boost +0.83€ cuando `total_vol_5m` < 285.595 (IC base=+0.138)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.143 (n=368)

  - _Acción_: Kelly boost +0.72€ cuando `libro_spread` < 0.04 (IC base=+0.138)

### ORDER_FLOW_5M#DOGE#5min
- **PATRÓN** `delta_ratio` |x|> `0.4373` → IC=+0.143 (n=127)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +0.72€ cuando `delta_ratio` |x|> 0.4373 (IC base=+0.119)

- **PATRÓN** `hora_utc` < `4.0` → IC=+0.156 (n=155)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.78€ cuando `hora_utc` < 4.0 (IC base=+0.119)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.121 (n=455)

  - _Acción_: Kelly boost +0.61€ cuando `libro_spread` < 0.04 (IC base=+0.119)

### ORDER_FLOW_5M#ETH#5min
- **PATRÓN** `delta_ratio` |x|> `0.4156` → IC=+0.159 (n=218)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +0.80€ cuando `delta_ratio` |x|> 0.4156 (IC base=+0.125)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.181 (n=111)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 15.0 (IC base=+0.125)

- **PATRÓN** `total_vol_5m` < `720.2228` → IC=+0.169 (n=288)

  - _Acción_: Kelly boost +0.84€ cuando `total_vol_5m` < 720.2228 (IC base=+0.125)

- **PATRÓN** `ballena_activa_n` < `59.0` → IC=+0.181 (n=117)

  - _Acción_: Kelly boost +0.90€ cuando `ballena_activa_n` < 59.0 (IC base=+0.125)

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
- **PATRÓN** `libro_spread` < `0.01` → IC=+0.130 (n=225)

  - _Acción_: Kelly boost +0.65€ cuando `libro_spread` < 0.01 (IC base=+0.088)

### PRICE_TARGET_GBM
- **FILTRO** `pct_vs_K` |x|> `7.0259` → IC=-0.240 (n=71)

  - _Acción_: SKIP cuando `pct_vs_K` |x|> 7.0259
  - _Potencial_: sin este filtro IC_bueno=-0.048 (n=217)

- **FILTRO** `sigma_h` > `0.0106` → IC=-0.179 (n=288)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0106
  - _Potencial_: sin este filtro IC_bueno=+0.017 (n=866)

- **PATRÓN** `sigma_h` < `0.0044` → IC=+0.170 (n=289)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.85€ cuando `sigma_h` < 0.0044 (IC base=-0.032)

### PRICE_TARGET_GBM#ETH#atexpiry
- **FILTRO** `sigma_h` > `0.0079` → IC=-0.155 (n=117)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0079
  - _Potencial_: sin este filtro IC_bueno=+0.090 (n=230)

- **PATRÓN** `sigma_h` < `0.0049` → IC=+0.286 (n=87)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0049 (IC base=+0.007)

- **PATRÓN** `pct_vs_K` |x|≤ `2.1287` → IC=+0.235 (n=115)

  - _Acción_: Kelly boost +1.00€ cuando `pct_vs_K` |x|≤ 2.1287 (IC base=+0.007)

### PRICE_TARGET_GBM#ETH#reach
- **FILTRO** `pct_vs_K` |x|> `7.0259` → IC=-0.286 (n=26)

  - _Acción_: SKIP cuando `pct_vs_K` |x|> 7.0259
  - _Potencial_: sin este filtro IC_bueno=-0.037 (n=80)

### PRICE_TARGET_GBM#SOL#atexpiry
- **FILTRO** `sigma_h` > `0.0141` → IC=-0.214 (n=75)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0141
  - _Potencial_: sin este filtro IC_bueno=-0.017 (n=147)

- **FILTRO** `T_h` < `66.362` → IC=-0.167 (n=55)

  - _Acción_: SKIP cuando `T_h` < 66.362
  - _Potencial_: sin este filtro IC_bueno=-0.056 (n=167)

### PRICE_TARGET_GBM#SOL#reach
- **FILTRO** `T_h` < `232.4552` → IC=-0.154 (n=24)

  - _Acción_: SKIP cuando `T_h` < 232.4552
  - _Potencial_: sin este filtro IC_bueno=-0.033 (n=13)

### PRICE_TARGET_GBM_FADE
- **FILTRO** `sigma_h` > `0.0068` → IC=-0.276 (n=642)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0068
  - _Potencial_: sin este filtro IC_bueno=-0.218 (n=317)

- **FILTRO** `sigma_h` < `0.0068` → IC=-0.173 (n=307)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0068
  - _Potencial_: sin este filtro IC_bueno=-0.092 (n=628)

### PRICE_TARGET_GBM_FADE#BTC#atexpiry
- **FILTRO** `sigma_h` > `0.007` → IC=-0.247 (n=156)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.007
  - _Potencial_: sin este filtro IC_bueno=-0.225 (n=158)

- **FILTRO** `T_h` > `47.8584` → IC=-0.255 (n=235)

  - _Acción_: SKIP cuando `T_h` > 47.8584
  - _Potencial_: sin este filtro IC_bueno=-0.179 (n=79)

- **FILTRO** `sigma_h` < `0.0071` → IC=-0.172 (n=172)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0071
  - _Potencial_: sin este filtro IC_bueno=-0.054 (n=173)

### PRICE_TARGET_GBM_FADE#BTC#reach
- **FILTRO** `sigma_h` > `0.0067` → IC=-0.346 (n=24)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0067
  - _Potencial_: sin este filtro IC_bueno=-0.093 (n=25)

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
- **FILTRO** `sigma_h` > `0.0069` → IC=-0.327 (n=183)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0069
  - _Potencial_: sin este filtro IC_bueno=-0.289 (n=93)

- **FILTRO** `T_h` > `135.7558` → IC=-0.343 (n=68)

  - _Acción_: SKIP cuando `T_h` > 135.7558
  - _Potencial_: sin este filtro IC_bueno=-0.305 (n=208)

- **FILTRO** `sigma_h` < `0.0065` → IC=-0.138 (n=92)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0065
  - _Potencial_: sin este filtro IC_bueno=-0.066 (n=187)

- **PATRÓN** `pct_vs_K` |x|≤ `1.9861` → IC=+0.176 (n=140)

  - _Acción_: Kelly boost +0.88€ cuando `pct_vs_K` |x|≤ 1.9861 (IC base=-0.091)

### PRICE_TARGET_GBM_FADE#ETH#reach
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

- **FILTRO** `sigma_h` < `0.0116` → IC=-0.236 (n=127)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0116
  - _Potencial_: sin este filtro IC_bueno=-0.213 (n=127)

- **FILTRO** `T_h` > `61.2181` → IC=-0.240 (n=190)

  - _Acción_: SKIP cuando `T_h` > 61.2181
  - _Potencial_: sin este filtro IC_bueno=-0.182 (n=64)

- **FILTRO** `sigma_h` > `0.0139` → IC=-0.317 (n=69)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0139
  - _Potencial_: sin este filtro IC_bueno=-0.062 (n=135)

- **FILTRO** `sigma_h` < `0.0104` → IC=-0.255 (n=51)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0104
  - _Potencial_: sin este filtro IC_bueno=-0.113 (n=153)

- **FILTRO** `T_h` < `84.9421` → IC=-0.173 (n=102)

  - _Acción_: SKIP cuando `T_h` < 84.9421
  - _Potencial_: sin este filtro IC_bueno=-0.125 (n=102)

### PRICE_TARGET_GBM_FADE#SOL#reach
- **FILTRO** `T_h` < `139.5329` → IC=-0.289 (n=17)

  - _Acción_: SKIP cuando `T_h` < 139.5329
  - _Potencial_: sin este filtro IC_bueno=-0.136 (n=9)

### RESOLUTION_SNIPER
- **PATRÓN** `edge` > `0.106` → IC=+0.454 (n=127)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.106 (IC base=+0.336)

- **PATRÓN** `sigma_h` < `0.0148` → IC=+0.354 (n=142)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0148 (IC base=+0.336)

- **PATRÓN** `sigma_h` > `0.0114` → IC=+0.376 (n=95)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0114 (IC base=+0.336)

- **PATRÓN** `T_h` < `0.3439` → IC=+0.400 (n=48)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.3439 (IC base=+0.336)

- **PATRÓN** `T_h` > `0.4216` → IC=+0.346 (n=128)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 0.4216 (IC base=+0.336)

- **PATRÓN** `dist_50` > `0.4666` → IC=+0.485 (n=65)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.4666 (IC base=+0.336)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.347 (n=155)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.336)

- **PATRÓN** `edge` > `0.098` → IC=+0.424 (n=316)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.098 (IC base=+0.388)

- **PATRÓN** `sigma_h` < `0.0136` → IC=+0.390 (n=316)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0136 (IC base=+0.388)

- **PATRÓN** `sigma_h` > `0.0085` → IC=+0.402 (n=283)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0085 (IC base=+0.388)

- **PATRÓN** `T_h` < `0.7119` → IC=+0.422 (n=139)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.7119 (IC base=+0.388)

- **PATRÓN** `T_h` > `1.4813` → IC=+0.390 (n=107)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 1.4813 (IC base=+0.388)

- **PATRÓN** `dist_50` > `0.3641` → IC=+0.440 (n=316)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.3641 (IC base=+0.388)

- **PATRÓN** `hora_utc` < `3.0` → IC=+0.473 (n=148)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 3.0 (IC base=+0.388)

### RESOLUTION_SNIPER#BTC#sniper
- **PATRÓN** `edge` > `0.1235` → IC=+0.273 (n=73)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.1235 (IC base=+0.209)

- **PATRÓN** `sigma_h` < `0.0069` → IC=+0.289 (n=36)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0069 (IC base=+0.209)

- **PATRÓN** `sigma_h` > `0.0126` → IC=+0.259 (n=27)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0126 (IC base=+0.209)

- **PATRÓN** `T_h` < `0.659` → IC=+0.300 (n=28)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.659 (IC base=+0.209)

- **PATRÓN** `T_h` > `1.3612` → IC=+0.232 (n=54)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 1.3612 (IC base=+0.209)

- **PATRÓN** `dist_50` > `0.47` → IC=+0.272 (n=55)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.47 (IC base=+0.209)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.237 (n=78)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.209)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.233 (n=73)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.209)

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
- **PATRÓN** `edge` > `0.1338` → IC=+0.488 (n=83)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.1338 (IC base=+0.421)

- **PATRÓN** `sigma_h` < `0.0155` → IC=+0.473 (n=73)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0155 (IC base=+0.421)

- **PATRÓN** `T_h` < `1.0173` → IC=+0.420 (n=73)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 1.0173 (IC base=+0.421)

- **PATRÓN** `T_h` > `0.5264` → IC=+0.421 (n=74)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 0.5264 (IC base=+0.421)

- **PATRÓN** `dist_50` > `0.3288` → IC=+0.476 (n=83)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.3288 (IC base=+0.421)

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
  - _Potencial_: sin este filtro IC_bueno=+0.023 (n=526)

- **FILTRO** `py_entrada` < `0.495` → IC=-0.180 (n=23)

  - _Acción_: SKIP cuando `py_entrada` < 0.495
  - _Potencial_: sin este filtro IC_bueno=+0.077 (n=561)

- **PATRÓN** `streak_estiramiento` < `0.3854` → IC=+0.133 (n=175)

  - _Acción_: Kelly boost +0.66€ cuando `streak_estiramiento` < 0.3854 (IC base=+0.018)

- **PATRÓN** `streak_estiramiento` < `0.8382` → IC=+0.126 (n=391)

  - _Acción_: Kelly boost +0.63€ cuando `streak_estiramiento` < 0.8382 (IC base=+0.067)

### STREAK_FADE_15M#ETH#15min
- **FILTRO** `py_entrada` < `0.505` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `py_entrada` < 0.505
  - _Potencial_: sin este filtro IC_bueno=+0.026 (n=17)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.141 (n=37)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.71€ cuando `hora_utc` < 15.0 (IC base=+0.100)

- **PATRÓN** `py_entrada` < `0.495` → IC=+0.152 (n=21)

  - _Acción_: Kelly boost +0.76€ cuando `py_entrada` < 0.495 (IC base=+0.100)

- **PATRÓN** `streak_estiramiento` < `0.5692` → IC=+0.184 (n=17)

  - _Acción_: Kelly boost +0.92€ cuando `streak_estiramiento` < 0.5692 (IC base=+0.100)

- **PATRÓN** `ballena_activa_n` < `68.0` → IC=+0.155 (n=27)

  - _Acción_: Kelly boost +0.78€ cuando `ballena_activa_n` < 68.0 (IC base=+0.100)

### STREAK_FADE_15M#SOL#15min
- **FILTRO** `py_entrada` > `0.495` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `py_entrada` > 0.495
  - _Potencial_: sin este filtro IC_bueno=+0.167 (n=28)

- **PATRÓN** `py_entrada` < `0.495` → IC=+0.167 (n=28)

  - _Acción_: Kelly boost +0.83€ cuando `py_entrada` < 0.495 (IC base=+0.056)

- **PATRÓN** `libro_liquidez` > `2943.7538` → IC=+0.206 (n=15)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2943.7538 (IC base=+0.056)

### STREAK_FADE_15M#XRP#15min
- **PATRÓN** `streak_estiramiento` < `0.2936` → IC=+0.139 (n=95)

  - _Acción_: Kelly boost +0.70€ cuando `streak_estiramiento` < 0.2936 (IC base=+0.029)

- **PATRÓN** `streak_estiramiento` < `0.3915` → IC=+0.203 (n=136)

  - _Acción_: Kelly boost +1.00€ cuando `streak_estiramiento` < 0.3915 (IC base=+0.089)

### STREAK_FADE_5M#ETH#5min
- **FILTRO** `hora_utc` > `7.0` → IC=-0.192 (n=50)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 7.0
  - _Potencial_: sin este filtro IC_bueno=+0.017 (n=116)

### STREAK_FADE_5M#SOL#5min
- **FILTRO** `py_entrada` > `0.5` → IC=-0.157 (n=33)

  - _Acción_: SKIP cuando `py_entrada` > 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.051 (n=76)

- **FILTRO** `libro_liquidez` < `3685.0104` → IC=-0.190 (n=27)

  - _Acción_: SKIP cuando `libro_liquidez` < 3685.0104
  - _Potencial_: sin este filtro IC_bueno=+0.048 (n=82)

- **FILTRO** `hora_utc` < `12.0` → IC=-0.167 (n=31)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 12.0
  - _Potencial_: sin este filtro IC_bueno=-0.051 (n=67)

- **FILTRO** `py_entrada` > `0.515` → IC=-0.167 (n=19)

  - _Acción_: SKIP cuando `py_entrada` > 0.515
  - _Potencial_: sin este filtro IC_bueno=-0.068 (n=79)

- **FILTRO** `streak_len` > `3.0` → IC=-0.222 (n=16)

  - _Acción_: SKIP cuando `streak_len` > 3.0
  - _Potencial_: sin este filtro IC_bueno=-0.059 (n=82)

### STREAK_FADE_5M#XRP#5min
- **FILTRO** `libro_spread` > `0.02` → IC=-0.152 (n=21)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=-0.042 (n=826)

- **FILTRO** `libro_spread` > `0.03` → IC=-0.122 (n=35)

  - _Acción_: SKIP cuando `libro_spread` > 0.03
  - _Potencial_: sin este filtro IC_bueno=+0.014 (n=882)

### STREAK_FADE_60M
- **FILTRO** `py_entrada` < `0.515` → IC=-0.214 (n=19)

  - _Acción_: SKIP cuando `py_entrada` < 0.515
  - _Potencial_: sin este filtro IC_bueno=+0.140 (n=48)

- **PATRÓN** `py_entrada` > `0.515` → IC=+0.140 (n=48)

  - _Acción_: Kelly boost +0.70€ cuando `py_entrada` > 0.515 (IC base=+0.036)

- **PATRÓN** `volumen_racha` < `4057.5956` → IC=+0.140 (n=23)

  - _Acción_: Kelly boost +0.70€ cuando `volumen_racha` < 4057.5956 (IC base=+0.036)

- **PATRÓN** `streak_estiramiento` < `0.5226` → IC=+0.227 (n=31)

  - _Acción_: Kelly boost +1.00€ cuando `streak_estiramiento` < 0.5226 (IC base=+0.012)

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
  - _Potencial_: sin este filtro IC_bueno=+0.020 (n=1147)

### STREAK_MOM_5M#SOL#5min
- **FILTRO** `py_entrada` < `0.5` → IC=-0.128 (n=41)

  - _Acción_: SKIP cuando `py_entrada` < 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.007 (n=1412)

### STREAK_MOM_5M#XRP#5min
- **FILTRO** `py_entrada` < `0.5` → IC=-0.121 (n=27)

  - _Acción_: SKIP cuando `py_entrada` < 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.007 (n=1244)

- **FILTRO** `streak_len` > `3.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `streak_len` > 3.0
  - _Potencial_: sin este filtro IC_bueno=+0.026 (n=1343)

### STRUCT_NO_15M
- **FILTRO** `hora_utc` < `15.0` → IC=-0.179 (n=26)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 15.0
  - _Potencial_: sin este filtro IC_bueno=-0.133 (n=28)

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
  - _Potencial_: sin este filtro IC_bueno=+0.015 (n=3617)

### UPDOWN_GBM#15min
- **PATRÓN** `sigma_h` < `0.006` → IC=+0.184 (n=2366)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.92€ cuando `sigma_h` < 0.006 (IC base=+0.130)

- **PATRÓN** `drift_60min` |x|≤ `0.2339` → IC=+0.155 (n=7100)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.78€ cuando `drift_60min` |x|≤ 0.2339 (IC base=+0.130)

- **PATRÓN** `drift_15min` |x|≤ `1.124` → IC=+0.131 (n=7097)

  - _Acción_: Kelly boost +0.65€ cuando `drift_15min` |x|≤ 1.124 (IC base=+0.130)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0645` → IC=+0.131 (n=7099)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.65€ cuando `delta_ratio_macro` |x|> 0.0645 (IC base=+0.130)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.0987` → IC=+0.138 (n=2243)

  - _Acción_: Kelly boost +0.69€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.0987 (IC base=+0.130)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.141 (n=6569)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.70€ cuando `hora_utc` > 6.0 (IC base=+0.130)

- **PATRÓN** `ibs_15` > `0.5484` → IC=+0.205 (n=6341)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.5484 (IC base=+0.130)

- **PATRÓN** `sigma_ewma_delta_pct` > `18.923` → IC=+0.220 (n=1322)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 18.923 (IC base=+0.130)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.151 (n=3656)

  - _Acción_: Kelly boost +0.76€ cuando `libro_spread` < 0.01 (IC base=+0.130)

- **PATRÓN** `libro_liquidez` > `4322.4027` → IC=+0.172 (n=2366)

  - _Acción_: Kelly boost +0.86€ cuando `libro_liquidez` > 4322.4027 (IC base=+0.130)

### UPDOWN_GBM#60min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.222 (n=16)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.017 (n=2818)

### UPDOWN_GBM#BTC#15min
- **PATRÓN** `sigma_h` < `0.0033` → IC=+0.247 (n=322)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0033 (IC base=+0.205)

- **PATRÓN** `drift_60min` |x|≤ `0.0763` → IC=+0.238 (n=425)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0763 (IC base=+0.205)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2638` → IC=+0.222 (n=322)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2638 (IC base=+0.205)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.2178` → IC=+0.213 (n=587)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.2178 (IC base=+0.205)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.229 (n=890)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.205)

- **PATRÓN** `ibs_15` > `0.7002` → IC=+0.272 (n=965)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.7002 (IC base=+0.205)

- **PATRÓN** `dist_vwap_pct` > `0.4105` → IC=+0.227 (n=269)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.4105 (IC base=+0.205)

- **PATRÓN** `dist_vwap_pct` < `0.5699` → IC=+0.209 (n=1088)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5699 (IC base=+0.205)

- **PATRÓN** `sigma_ewma_delta_pct` > `18.095` → IC=+0.280 (n=298)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 18.095 (IC base=+0.205)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.207 (n=1249)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.205)

- **PATRÓN** `libro_liquidez` > `11797.5924` → IC=+0.218 (n=643)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 11797.5924 (IC base=+0.205)

### UPDOWN_GBM#ETH#15min
- **PATRÓN** `sigma_h` < `0.0068` → IC=+0.148 (n=1088)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.74€ cuando `sigma_h` < 0.0068 (IC base=+0.131)

- **PATRÓN** `drift_60min` |x|≤ `0.0668` → IC=+0.147 (n=545)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.74€ cuando `drift_60min` |x|≤ 0.0668 (IC base=+0.131)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0809` → IC=+0.140 (n=1105)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.70€ cuando `delta_ratio_macro` |x|> 0.0809 (IC base=+0.131)

- **PATRÓN** `hora_utc` > `16.0` → IC=+0.148 (n=498)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.74€ cuando `hora_utc` > 16.0 (IC base=+0.131)

- **PATRÓN** `ibs_15` > `0.4733` → IC=+0.217 (n=1236)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.4733 (IC base=+0.131)

- **PATRÓN** `dist_vwap_pct` > `0.1258` → IC=+0.144 (n=763)

  - _Acción_: Kelly boost +0.72€ cuando `dist_vwap_pct` > 0.1258 (IC base=+0.131)

- **PATRÓN** `sigma_ewma_delta_pct` > `21.949` → IC=+0.277 (n=209)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 21.949 (IC base=+0.131)

- **PATRÓN** `libro_liquidez` > `6089.1003` → IC=+0.177 (n=561)

  - _Acción_: Kelly boost +0.88€ cuando `libro_liquidez` > 6089.1003 (IC base=+0.131)

### UPDOWN_GBM#SOL#15min
- **PATRÓN** `ibs_15` > `0.8333` → IC=+0.143 (n=743)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +0.71€ cuando `ibs_15` > 0.8333 (IC base=+0.046)

### UPDOWN_GBM#XRP#15min
- **PATRÓN** `sigma_h` > `0.0116` → IC=+0.141 (n=1763)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.71€ cuando `sigma_h` > 0.0116 (IC base=+0.133)

- **PATRÓN** `drift_60min` |x|≤ `0.2399` → IC=+0.169 (n=1762)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.84€ cuando `drift_60min` |x|≤ 0.2399 (IC base=+0.133)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0582` → IC=+0.135 (n=1762)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.67€ cuando `delta_ratio_macro` |x|> 0.0582 (IC base=+0.133)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.093` → IC=+0.178 (n=554)

  - _Acción_: Kelly boost +0.89€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.093 (IC base=+0.133)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.137 (n=1610)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.69€ cuando `hora_utc` > 6.0 (IC base=+0.133)

- **PATRÓN** `hora_utc` < `14.0` → IC=+0.137 (n=1552)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.69€ cuando `hora_utc` < 14.0 (IC base=+0.133)

- **PATRÓN** `ibs_15` > `0.6923` → IC=+0.228 (n=1177)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.6923 (IC base=+0.133)

- **PATRÓN** `dist_vwap_pct` > `0.2145` → IC=+0.136 (n=806)

  - _Acción_: Kelly boost +0.68€ cuando `dist_vwap_pct` > 0.2145 (IC base=+0.133)

- **PATRÓN** `dist_vwap_pct` < `0.1486` → IC=+0.133 (n=1425)

  - _Acción_: Kelly boost +0.66€ cuando `dist_vwap_pct` < 0.1486 (IC base=+0.133)

- **PATRÓN** `sigma_ewma_delta_pct` > `16.758` → IC=+0.181 (n=406)

  - _Acción_: Kelly boost +0.91€ cuando `sigma_ewma_delta_pct` > 16.758 (IC base=+0.133)

- **PATRÓN** `libro_liquidez` > `2955.3913` → IC=+0.168 (n=799)

  - _Acción_: Kelly boost +0.84€ cuando `libro_liquidez` > 2955.3913 (IC base=+0.133)

### UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD
- **PATRÓN** `sigma_h` > `0.0058` → IC=+0.376 (n=401)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0058 (IC base=+0.360)

- **PATRÓN** `drift_60min` |x|≤ `0.1504` → IC=+0.361 (n=777)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1504 (IC base=+0.360)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1417` → IC=+0.375 (n=589)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.1417 (IC base=+0.360)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.369 (n=927)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 4.0 (IC base=+0.360)

- **PATRÓN** `ibs_15` > `0.7856` → IC=+0.389 (n=883)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.7856 (IC base=+0.360)

- **PATRÓN** `dist_vwap_pct` > `0.273` → IC=+0.376 (n=385)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.273 (IC base=+0.360)

- **PATRÓN** `dist_vwap_pct` < `0.5715` → IC=+0.362 (n=995)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5715 (IC base=+0.360)

- **PATRÓN** `sigma_ewma_delta_pct` > `18.766` → IC=+0.382 (n=285)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 18.766 (IC base=+0.360)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.362 (n=1065)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.360)

- **PATRÓN** `libro_liquidez` > `9867.9526` → IC=+0.368 (n=401)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 9867.9526 (IC base=+0.360)

### UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min
- **PATRÓN** `sigma_h` < `0.0028` → IC=+0.362 (n=143)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0028 (IC base=+0.357)

- **PATRÓN** `sigma_h` > `0.005` → IC=+0.378 (n=194)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.005 (IC base=+0.357)

- **PATRÓN** `drift_60min` |x|≤ `0.153` → IC=+0.363 (n=377)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.153 (IC base=+0.357)

- **PATRÓN** `drift_15min` |x|≤ `0.4231` → IC=+0.364 (n=189)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 0.4231 (IC base=+0.357)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2147` → IC=+0.372 (n=194)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2147 (IC base=+0.357)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.373 (n=393)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.357)

- **PATRÓN** `ibs_15` > `0.8021` → IC=+0.377 (n=428)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8021 (IC base=+0.357)

- **PATRÓN** `dist_vwap_pct` > `0.2573` → IC=+0.387 (n=192)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2573 (IC base=+0.357)

- **PATRÓN** `dist_vwap_pct` < `0.5123` → IC=+0.357 (n=481)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5123 (IC base=+0.357)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.506` → IC=+0.372 (n=264)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 6.506 (IC base=+0.357)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.360 (n=555)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.357)

- **PATRÓN** `libro_liquidez` > `9641.0136` → IC=+0.375 (n=382)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 9641.0136 (IC base=+0.357)

- **PATRÓN** `ballena_activa_n` < `396.0` → IC=+0.374 (n=253)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 396.0 (IC base=+0.357)

### UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min
- **PATRÓN** `sigma_h` < `0.007` → IC=+0.365 (n=456)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.007 (IC base=+0.362)

- **PATRÓN** `sigma_h` > `0.0055` → IC=+0.376 (n=304)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0055 (IC base=+0.362)

- **PATRÓN** `drift_60min` |x|≤ `0.1062` → IC=+0.363 (n=304)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1062 (IC base=+0.362)

- **PATRÓN** `delta_ratio_macro` |x|> `0.125` → IC=+0.382 (n=304)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.125 (IC base=+0.362)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1013` → IC=+0.375 (n=142)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1013 (IC base=+0.362)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.371 (n=486)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 4.0 (IC base=+0.362)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.369 (n=212)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.362)

- **PATRÓN** `ibs_15` > `0.7537` → IC=+0.400 (n=456)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.7537 (IC base=+0.362)

- **PATRÓN** `dist_vwap_pct` > `0.4658` → IC=+0.371 (n=130)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.4658 (IC base=+0.362)

- **PATRÓN** `sigma_ewma_delta_pct` > `21.854` → IC=+0.388 (n=105)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 21.854 (IC base=+0.362)

- **PATRÓN** `sigma_ewma_delta_pct` < `13.532` → IC=+0.365 (n=419)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 13.532 (IC base=+0.362)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.363 (n=510)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.362)

- **PATRÓN** `libro_liquidez` > `4442.5032` → IC=+0.366 (n=207)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 4442.5032 (IC base=+0.362)

### UPDOWN_GBM_15M_TARDIO
- **FILTRO** `drift_15min` |x|> `0.9487` → IC=-0.158 (n=1621)
  - _Por qué funciona_: drift fuerte en 15min → momentum reciente ya en el precio Polymarket
  - _Acción_: SKIP cuando `drift_15min` |x|> 0.9487
  - _Potencial_: sin este filtro IC_bueno=-0.064 (n=4867)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.220 (n=2923)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.021 (n=3566)

- **FILTRO** `libro_liquidez` < `4436.9386` → IC=-0.175 (n=4282)

  - _Acción_: SKIP cuando `libro_liquidez` < 4436.9386
  - _Potencial_: sin este filtro IC_bueno=+0.081 (n=2207)

- **PATRÓN** `ibs_15` > `0.6306` → IC=+0.276 (n=1414)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.6306 (IC base=-0.088)

- **PATRÓN** `dist_vwap_pct` > `0.117` → IC=+0.207 (n=834)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.117 (IC base=-0.088)

- **PATRÓN** `dist_vwap_pct` < `0.4335` → IC=+0.201 (n=1407)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.4335 (IC base=-0.088)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2279` → IC=+0.270 (n=2165)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2279 (IC base=+0.001)

- **PATRÓN** `ibs_15` < `0.3786` → IC=+0.283 (n=6495)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.3786 (IC base=+0.001)

- **PATRÓN** `dist_vwap_pct` > `0.7032` → IC=+0.263 (n=939)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7032 (IC base=+0.001)

- **PATRÓN** `ballena_activa_n` < `29.0` → IC=+0.251 (n=4375)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 29.0 (IC base=+0.001)

### UPDOWN_GBM_15M_TARDIO#BTC#15min
- **FILTRO** `pct_spot_vs_ref` |x|> `0.0343` → IC=-0.215 (n=3311)
  - _Por qué funciona_: precio spot lejos de la referencia → señal GBM sobreextiende; riesgo de reversión
  - _Acción_: SKIP cuando `pct_spot_vs_ref` |x|> 0.0343
  - _Potencial_: sin este filtro IC_bueno=-0.075 (n=1112)

- **FILTRO** `sigma_ewma_delta_pct` > `22.171` → IC=-0.234 (n=615)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 22.171
  - _Potencial_: sin este filtro IC_bueno=-0.171 (n=3808)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1422` → IC=+0.280 (n=225)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1422 (IC base=+0.067)

- **PATRÓN** `ibs_15` > `0.8095` → IC=+0.322 (n=465)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8095 (IC base=+0.067)

- **PATRÓN** `dist_vwap_pct` > `0.1071` → IC=+0.279 (n=338)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1071 (IC base=+0.067)

- **PATRÓN** `dist_vwap_pct` < `0.5565` → IC=+0.286 (n=581)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5565 (IC base=+0.067)

- **PATRÓN** `sigma_ewma_delta_pct` > `17.372` → IC=+0.125 (n=329)

  - _Acción_: Kelly boost +0.63€ cuando `sigma_ewma_delta_pct` > 17.372 (IC base=+0.067)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1558` → IC=+0.226 (n=60)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.1558 (IC base=-0.180)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1389` → IC=+0.256 (n=39)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1389 (IC base=-0.180)

- **PATRÓN** `ibs_15` < `0.6445` → IC=+0.285 (n=91)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.6445 (IC base=-0.180)

- **PATRÓN** `dist_vwap_pct` < `0.0538` → IC=+0.250 (n=74)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.0538 (IC base=-0.180)

- **PATRÓN** `ballena_activa_n` < `381.0` → IC=+0.285 (n=91)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 381.0 (IC base=-0.180)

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

- **PATRÓN** `sigma_h` < `0.0055` → IC=+0.262 (n=1143)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0055 (IC base=+0.234)

- **PATRÓN** `drift_60min` |x|≤ `0.4821` → IC=+0.243 (n=2597)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.4821 (IC base=+0.234)

- **PATRÓN** `drift_15min` |x|≤ `0.8367` → IC=+0.249 (n=2285)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 0.8367 (IC base=+0.234)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2355` → IC=+0.262 (n=867)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2355 (IC base=+0.234)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.242 (n=960)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.234)

- **PATRÓN** `hora_utc` < `5.0` → IC=+0.238 (n=977)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 5.0 (IC base=+0.234)

- **PATRÓN** `ibs_15` < `0.1964` → IC=+0.295 (n=1733)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.1964 (IC base=+0.234)

- **PATRÓN** `dist_vwap_pct` > `0.242` → IC=+0.251 (n=878)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.242 (IC base=+0.234)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.581` → IC=+0.242 (n=1119)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.581 (IC base=+0.234)

- **PATRÓN** `sigma_ewma_delta_pct` < `12.254` → IC=+0.238 (n=2724)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 12.254 (IC base=+0.234)

### UPDOWN_GBM_15M_TARDIO#SOL#15min
- **FILTRO** `pct_spot_vs_ref` |x|> `0.1562` → IC=-0.293 (n=530)
  - _Por qué funciona_: precio spot lejos de la referencia → señal GBM sobreextiende; riesgo de reversión
  - _Acción_: SKIP cuando `pct_spot_vs_ref` |x|> 0.1562
  - _Potencial_: sin este filtro IC_bueno=-0.162 (n=1034)

- **FILTRO** `sigma_h` > `0.0113` → IC=-0.237 (n=531)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0113
  - _Potencial_: sin este filtro IC_bueno=-0.191 (n=1033)

- **FILTRO** `drift_60min` |x|> `0.2008` → IC=-0.288 (n=390)
  - _Por qué funciona_: drift fuerte en 1h → el movimiento ya está priceado en Polymarket; edge agotado
  - _Acción_: SKIP cuando `drift_60min` |x|> 0.2008
  - _Potencial_: sin este filtro IC_bueno=-0.179 (n=1174)

- **FILTRO** `drift_15min` |x|> `1.0221` → IC=-0.304 (n=390)
  - _Por qué funciona_: drift fuerte en 15min → momentum reciente ya en el precio Polymarket
  - _Acción_: SKIP cuando `drift_15min` |x|> 1.0221
  - _Potencial_: sin este filtro IC_bueno=-0.174 (n=1174)

- **FILTRO** `libro_spread` > `0.03` → IC=-0.271 (n=164)

  - _Acción_: SKIP cuando `libro_spread` > 0.03
  - _Potencial_: sin este filtro IC_bueno=-0.199 (n=1400)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1478` → IC=+0.188 (n=46)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.94€ cuando `delta_ratio_macro` |x|> 0.1478 (IC base=-0.207)

- **PATRÓN** `ibs_15` > `0.9231` → IC=+0.380 (n=23)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.9231 (IC base=-0.207)

- **PATRÓN** `dist_vwap_pct` < `0.4298` → IC=+0.158 (n=77)

  - _Acción_: Kelly boost +0.79€ cuando `dist_vwap_pct` < 0.4298 (IC base=-0.207)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2167` → IC=+0.257 (n=356)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2167 (IC base=-0.025)

- **PATRÓN** `ibs_15` < `0.3793` → IC=+0.300 (n=1069)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.3793 (IC base=-0.025)

- **PATRÓN** `dist_vwap_pct` < `0.1989` → IC=+0.260 (n=974)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.1989 (IC base=-0.025)

### UPDOWN_GBM_15M_TARDIO#XRP#15min
- **FILTRO** `pct_spot_vs_ref` |x|> `0.1206` → IC=-0.278 (n=897)
  - _Por qué funciona_: precio spot lejos de la referencia → señal GBM sobreextiende; riesgo de reversión
  - _Acción_: SKIP cuando `pct_spot_vs_ref` |x|> 0.1206
  - _Potencial_: sin este filtro IC_bueno=-0.164 (n=900)

- **FILTRO** `drift_60min` |x|> `0.1277` → IC=-0.245 (n=610)
  - _Por qué funciona_: drift fuerte en 1h → el movimiento ya está priceado en Polymarket; edge agotado
  - _Acción_: SKIP cuando `drift_60min` |x|> 0.1277
  - _Potencial_: sin este filtro IC_bueno=-0.208 (n=1187)

- **FILTRO** `drift_15min` |x|> `1.2754` → IC=-0.281 (n=449)
  - _Por qué funciona_: drift fuerte en 15min → momentum reciente ya en el precio Polymarket
  - _Acción_: SKIP cuando `drift_15min` |x|> 1.2754
  - _Potencial_: sin este filtro IC_bueno=-0.201 (n=1348)

- **FILTRO** `libro_spread` > `0.04` → IC=-0.274 (n=29)

  - _Acción_: SKIP cuando `libro_spread` > 0.04
  - _Potencial_: sin este filtro IC_bueno=-0.220 (n=1768)

- **PATRÓN** `delta_ratio_macro` |x|> `0.132` → IC=+0.196 (n=21)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.98€ cuando `delta_ratio_macro` |x|> 0.132 (IC base=-0.221)

- **PATRÓN** `ibs_15` > `0.5856` → IC=+0.326 (n=21)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.5856 (IC base=-0.221)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0706` → IC=+0.280 (n=1315)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.0706 (IC base=-0.008)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.0927` → IC=+0.281 (n=486)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.0927 (IC base=-0.008)

- **PATRÓN** `ibs_15` < `0.3333` → IC=+0.295 (n=1475)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.3333 (IC base=-0.008)

- **PATRÓN** `dist_vwap_pct` > `0.7759` → IC=+0.321 (n=278)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7759 (IC base=-0.008)

### UPDOWN_GBM_ETH_15M_HORA7
- **PATRÓN** `sigma_h` < `0.0068` → IC=+0.167 (n=70)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.83€ cuando `sigma_h` < 0.0068 (IC base=+0.117)

- **PATRÓN** `drift_60min` |x|≤ `0.1106` → IC=+0.173 (n=47)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.87€ cuando `drift_60min` |x|≤ 0.1106 (IC base=+0.117)

- **PATRÓN** `drift_15min` |x|≤ `0.7471` → IC=+0.167 (n=70)

  - _Acción_: Kelly boost +0.83€ cuando `drift_15min` |x|≤ 0.7471 (IC base=+0.117)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.2338` → IC=+0.196 (n=44)

  - _Acción_: Kelly boost +0.98€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.2338 (IC base=+0.117)

- **PATRÓN** `ibs_15` > `0.8357` → IC=+0.324 (n=32)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8357 (IC base=+0.117)

- **PATRÓN** `dist_vwap_pct` < `0.0951` → IC=+0.227 (n=42)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.0951 (IC base=+0.117)

- **PATRÓN** `sigma_ewma_delta_pct` > `19.991` → IC=+0.206 (n=15)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 19.991 (IC base=+0.117)

- **PATRÓN** `libro_liquidez` > `3883.2733` → IC=+0.134 (n=69)

  - _Acción_: Kelly boost +0.67€ cuando `libro_liquidez` > 3883.2733 (IC base=+0.117)

- **PATRÓN** `ballena_activa_n` < `52.0` → IC=+0.177 (n=29)

  - _Acción_: Kelly boost +0.89€ cuando `ballena_activa_n` < 52.0 (IC base=+0.117)

- **PATRÓN** `drift_60min` |x|≤ `0.0856` → IC=+0.163 (n=81)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.81€ cuando `drift_60min` |x|≤ 0.0856 (IC base=+0.046)

- **PATRÓN** `dist_vwap_pct` > `0.1918` → IC=+0.135 (n=102)

  - _Acción_: Kelly boost +0.67€ cuando `dist_vwap_pct` > 0.1918 (IC base=+0.046)

### UPDOWN_GBM_ETH_15M_HORA7#ETH#15min
- **PATRÓN** `sigma_h` < `0.0068` → IC=+0.167 (n=70)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.83€ cuando `sigma_h` < 0.0068 (IC base=+0.117)

- **PATRÓN** `drift_60min` |x|≤ `0.1106` → IC=+0.173 (n=47)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.87€ cuando `drift_60min` |x|≤ 0.1106 (IC base=+0.117)

- **PATRÓN** `drift_15min` |x|≤ `0.7471` → IC=+0.167 (n=70)

  - _Acción_: Kelly boost +0.83€ cuando `drift_15min` |x|≤ 0.7471 (IC base=+0.117)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.2338` → IC=+0.196 (n=44)

  - _Acción_: Kelly boost +0.98€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.2338 (IC base=+0.117)

- **PATRÓN** `ibs_15` > `0.8357` → IC=+0.324 (n=32)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8357 (IC base=+0.117)

- **PATRÓN** `dist_vwap_pct` < `0.0951` → IC=+0.227 (n=42)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.0951 (IC base=+0.117)

- **PATRÓN** `sigma_ewma_delta_pct` > `19.991` → IC=+0.206 (n=15)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 19.991 (IC base=+0.117)

- **PATRÓN** `libro_liquidez` > `3883.2733` → IC=+0.134 (n=69)

  - _Acción_: Kelly boost +0.67€ cuando `libro_liquidez` > 3883.2733 (IC base=+0.117)

- **PATRÓN** `ballena_activa_n` < `52.0` → IC=+0.177 (n=29)

  - _Acción_: Kelly boost +0.89€ cuando `ballena_activa_n` < 52.0 (IC base=+0.117)

- **PATRÓN** `drift_60min` |x|≤ `0.0856` → IC=+0.163 (n=81)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.81€ cuando `drift_60min` |x|≤ 0.0856 (IC base=+0.046)

- **PATRÓN** `dist_vwap_pct` > `0.1918` → IC=+0.135 (n=102)

  - _Acción_: Kelly boost +0.67€ cuando `dist_vwap_pct` > 0.1918 (IC base=+0.046)

### UPDOWN_GBM_IBS_ALTO
- **PATRÓN** `sigma_h` < `0.0035` → IC=+0.296 (n=533)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0035 (IC base=+0.284)

- **PATRÓN** `sigma_h` > `0.0068` → IC=+0.296 (n=532)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0068 (IC base=+0.284)

- **PATRÓN** `drift_60min` |x|≤ `0.0715` → IC=+0.304 (n=706)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0715 (IC base=+0.284)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0665` → IC=+0.287 (n=1596)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.0665 (IC base=+0.284)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.299 (n=1451)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.284)

- **PATRÓN** `ibs_15` > `0.8354` → IC=+0.310 (n=1596)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8354 (IC base=+0.284)

- **PATRÓN** `dist_vwap_pct` > `0.2773` → IC=+0.311 (n=677)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2773 (IC base=+0.284)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.521` → IC=+0.376 (n=346)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.521 (IC base=+0.284)

- **PATRÓN** `libro_liquidez` > `12909.8374` → IC=+0.300 (n=532)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 12909.8374 (IC base=+0.284)

### UPDOWN_GBM_IBS_ALTO#BTC#15min
- **PATRÓN** `sigma_h` < `0.0032` → IC=+0.303 (n=282)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0032 (IC base=+0.275)

- **PATRÓN** `sigma_h` > `0.0061` → IC=+0.277 (n=281)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0061 (IC base=+0.275)

- **PATRÓN** `drift_60min` |x|≤ `0.076` → IC=+0.288 (n=371)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.076 (IC base=+0.275)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2673` → IC=+0.282 (n=282)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2673 (IC base=+0.275)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.2224` → IC=+0.282 (n=513)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.2224 (IC base=+0.275)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.297 (n=776)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.275)

- **PATRÓN** `ibs_15` > `0.8535` → IC=+0.303 (n=754)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8535 (IC base=+0.275)

- **PATRÓN** `dist_vwap_pct` > `0.2624` → IC=+0.300 (n=353)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2624 (IC base=+0.275)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.54` → IC=+0.374 (n=197)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.54 (IC base=+0.275)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.277 (n=1088)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.275)

- **PATRÓN** `libro_liquidez` > `14270.0308` → IC=+0.310 (n=383)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 14270.0308 (IC base=+0.275)

### UPDOWN_GBM_IBS_ALTO#ETH#15min
- **PATRÓN** `sigma_h` < `0.0046` → IC=+0.299 (n=332)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0046 (IC base=+0.293)

- **PATRÓN** `sigma_h` > `0.0056` → IC=+0.302 (n=502)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0056 (IC base=+0.293)

- **PATRÓN** `drift_60min` |x|≤ `0.0506` → IC=+0.327 (n=252)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0506 (IC base=+0.293)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0631` → IC=+0.296 (n=753)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.0631 (IC base=+0.293)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.101` → IC=+0.311 (n=236)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.101 (IC base=+0.293)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.300 (n=774)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 4.0 (IC base=+0.293)

- **PATRÓN** `ibs_15` > `0.845` → IC=+0.320 (n=753)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.845 (IC base=+0.293)

- **PATRÓN** `dist_vwap_pct` > `0.2919` → IC=+0.318 (n=327)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2919 (IC base=+0.293)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.521` → IC=+0.374 (n=149)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.521 (IC base=+0.293)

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
  - _Potencial_: sin este filtro IC_bueno=-0.081 (n=399)

- **FILTRO** `sigma_h` > `0.007` → IC=-0.179 (n=132)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.007
  - _Potencial_: sin este filtro IC_bueno=-0.092 (n=398)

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
  - _Potencial_: sin este filtro IC_bueno=-0.077 (n=50)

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
- **PATRÓN** `ratio` < `0.9868` → IC=+0.250 (n=583)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` < 0.9868 (IC base=+0.121)

- **PATRÓN** `T_h` > `120.7727` → IC=+0.347 (n=3622)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 120.7727 (IC base=+0.326)

- **PATRÓN** `ratio` > `1.0003` → IC=+0.305 (n=1083)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` > 1.0003 (IC base=+0.326)

### WEEKLY_PRICE#BTC
- **PATRÓN** `ratio` < `0.9756` → IC=+0.190 (n=217)

  - _Acción_: Kelly boost +0.95€ cuando `ratio` < 0.9756 (IC base=+0.063)

- **PATRÓN** `T_h` > `111.9836` → IC=+0.311 (n=1360)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 111.9836 (IC base=+0.293)

- **PATRÓN** `ratio` > `1.0012` → IC=+0.306 (n=519)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` > 1.0012 (IC base=+0.293)

### WEEKLY_PRICE#ETH
- **PATRÓN** `ratio` < `0.9775` → IC=+0.361 (n=293)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` < 0.9775 (IC base=+0.185)

- **PATRÓN** `T_h` > `115.1205` → IC=+0.343 (n=1332)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 115.1205 (IC base=+0.311)

- **PATRÓN** `ratio` > `1.0206` → IC=+0.414 (n=337)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` > 1.0206 (IC base=+0.311)

### WEEKLY_PRICE#SOL
- **PATRÓN** `T_h` > `146.1003` → IC=+0.410 (n=319)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 146.1003 (IC base=+0.395)

## Estrategias nuevas sugeridas
_Derivadas de los patrones aprendidos:_

- **H-IBS-UPDOWN_GBM#15min**: dentro de BUY_YES, IBS > 0.5484 sube el IC de +0.130 a +0.205 en UPDOWN_GBM#15min (n=6341). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM#BTC#15min**: dentro de BUY_YES, IBS > 0.7002 sube el IC de +0.205 a +0.272 en UPDOWN_GBM#BTC#15min (n=965). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM#ETH#15min**: dentro de BUY_YES, IBS > 0.4733 sube el IC de +0.131 a +0.217 en UPDOWN_GBM#ETH#15min (n=1236). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM#XRP#15min**: dentro de BUY_YES, IBS > 0.6923 sube el IC de +0.133 a +0.228 en UPDOWN_GBM#XRP#15min (n=1177). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO**: dentro de BUY_YES, IBS > 0.6306 sube el IC de -0.088 a +0.276 en UPDOWN_GBM_15M_TARDIO (n=1414). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO**: dentro de BUY_NO, IBS < 0.3786 sube el IC de +0.001 a +0.283 en UPDOWN_GBM_15M_TARDIO (n=6495). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#BTC#15min**: dentro de BUY_YES, IBS > 0.8095 sube el IC de +0.067 a +0.322 en UPDOWN_GBM_15M_TARDIO#BTC#15min (n=465). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#BTC#15min**: dentro de BUY_NO, IBS < 0.6445 sube el IC de -0.180 a +0.285 en UPDOWN_GBM_15M_TARDIO#BTC#15min (n=91). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#ETH#15min**: dentro de BUY_YES, IBS > 0.563 sube el IC de +0.149 a +0.241 en UPDOWN_GBM_15M_TARDIO#ETH#15min (n=709). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#ETH#15min**: dentro de BUY_NO, IBS < 0.1964 sube el IC de +0.234 a +0.295 en UPDOWN_GBM_15M_TARDIO#ETH#15min (n=1733). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#SOL#15min**: dentro de BUY_YES, IBS > 0.9231 sube el IC de -0.207 a +0.380 en UPDOWN_GBM_15M_TARDIO#SOL#15min (n=23). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#SOL#15min**: dentro de BUY_NO, IBS < 0.3793 sube el IC de -0.025 a +0.300 en UPDOWN_GBM_15M_TARDIO#SOL#15min (n=1069). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#XRP#15min**: dentro de BUY_YES, IBS > 0.5856 sube el IC de -0.221 a +0.326 en UPDOWN_GBM_15M_TARDIO#XRP#15min (n=21). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#XRP#15min**: dentro de BUY_NO, IBS < 0.3333 sube el IC de -0.008 a +0.295 en UPDOWN_GBM_15M_TARDIO#XRP#15min (n=1475). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_ETH_15M_HORA7**: dentro de BUY_YES, IBS > 0.8357 sube el IC de +0.117 a +0.324 en UPDOWN_GBM_ETH_15M_HORA7 (n=32). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_ETH_15M_HORA7#ETH#15min**: dentro de BUY_YES, IBS > 0.8357 sube el IC de +0.117 a +0.324 en UPDOWN_GBM_ETH_15M_HORA7#ETH#15min (n=32). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_IBS_ALTO**: dentro de BUY_YES, IBS > 0.8354 sube el IC de +0.284 a +0.310 en UPDOWN_GBM_IBS_ALTO (n=1596). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_IBS_ALTO#BTC#15min**: dentro de BUY_YES, IBS > 0.8535 sube el IC de +0.275 a +0.303 en UPDOWN_GBM_IBS_ALTO#BTC#15min (n=754). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_IBS_ALTO#ETH#15min**: dentro de BUY_YES, IBS > 0.845 sube el IC de +0.293 a +0.320 en UPDOWN_GBM_IBS_ALTO#ETH#15min (n=753). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD**: dentro de BUY_YES, IBS > 0.7856 sube el IC de +0.360 a +0.389 en UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD (n=883). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min**: dentro de BUY_YES, IBS > 0.8021 sube el IC de +0.357 a +0.377 en UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min (n=428). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min**: dentro de BUY_YES, IBS > 0.7537 sube el IC de +0.362 a +0.400 en UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min (n=456). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.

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
| ✅ FAVORITO_CONFIRMADO | 228986 | +0.112 | -9359.23€ | 0 | 6 |
| ✅ FAVORITO_CONFIRMADO#15min | 24556 | +0.176 | -868.88€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#240min | 1075 | +0.028 | -81.31€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#5min | 190398 | +0.105 | -7947.68€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#60min | 12957 | +0.094 | -461.36€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BNB | 31554 | +0.101 | -2284.92€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO#BNB#15min | 92 | -0.202 | +7.23€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO#BNB#240min | 15 | -0.243 | -11.78€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BNB#5min | 31424 | +0.102 | -2300.85€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BNB#60min | 23 | +0.140 | +20.47€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC | 42653 | +0.121 | -747.66€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC#15min | 5853 | +0.172 | -271.90€ | 0 | 9 |
| ✅ FAVORITO_CONFIRMADO#BTC#240min | 42 | -0.114 | -22.23€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC#5min | 31513 | +0.119 | -266.39€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC#60min | 5245 | +0.081 | -187.14€ | 1 | 2 |
| ✅ FAVORITO_CONFIRMADO#DOGE | 31629 | +0.099 | -2133.40€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#DOGE#15min | 123 | -0.108 | +19.39€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO#DOGE#240min | 15 | -0.243 | -11.19€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#DOGE#5min | 31464 | +0.100 | -2156.95€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#DOGE#60min | 27 | -0.017 | +15.34€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH | 49057 | +0.122 | -1092.48€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH#15min | 12153 | +0.176 | -368.03€ | 1 | 6 |
| ✅ FAVORITO_CONFIRMADO#ETH#240min | 12 | -0.129 | -8.57€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH#5min | 32041 | +0.105 | -607.17€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH#60min | 4851 | +0.101 | -108.70€ | 0 | 6 |
| ✅ FAVORITO_CONFIRMADO#SOL | 42529 | +0.110 | -1745.80€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#SOL#15min | 6234 | +0.196 | -273.10€ | 0 | 7 |
| ✅ FAVORITO_CONFIRMADO#SOL#240min | 978 | +0.051 | -27.34€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#SOL#5min | 32509 | +0.096 | -1241.20€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#SOL#60min | 2808 | +0.109 | -204.15€ | 1 | 4 |
| ✅ FAVORITO_CONFIRMADO#XRP | 31564 | +0.107 | -1354.97€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#XRP#15min | 101 | -0.131 | +17.52€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#XRP#240min | 13 | -0.022 | -0.19€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#XRP#5min | 31447 | +0.107 | -1375.12€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION | 37506 | +0.187 | -2959.79€ | 2 | 5 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#15min | 37506 | +0.187 | -2959.79€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BNB | 8515 | +0.154 | -1112.95€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BNB#15min | 8515 | +0.154 | -1112.95€ | 0 | 2 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BTC | 5780 | +0.193 | -261.73€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BTC#15min | 5780 | +0.193 | -261.73€ | 2 | 3 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#DOGE | 8261 | +0.171 | -774.39€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#DOGE#15min | 8261 | +0.171 | -774.39€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#ETH | 6777 | +0.251 | -237.08€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#ETH#15min | 6777 | +0.251 | -237.08€ | 0 | 4 |
| 🚫 FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#SOL | 79 | -0.204 | +13.76€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#SOL#15min | 79 | -0.204 | +13.76€ | 3 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#XRP | 8094 | +0.182 | -587.38€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#XRP#15min | 8094 | +0.182 | -587.38€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO | 1423 | +0.426 | -52.39€ | 0 | 5 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#15min | 1423 | +0.426 | -52.39€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#BTC | 612 | +0.440 | -4.83€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#BTC#15min | 612 | +0.440 | -4.83€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#DOGE | 5 | +0.089 | +0.24€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#DOGE#15min | 5 | +0.089 | +0.24€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#ETH | 528 | +0.421 | -23.69€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#ETH#15min | 528 | +0.421 | -23.69€ | 0 | 5 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#SOL | 269 | +0.404 | -20.00€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#SOL#15min | 269 | +0.404 | -20.00€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#XRP | 5 | +0.018 | -2.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#XRP#15min | 5 | +0.018 | -2.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION | 132394 | +0.199 | -9691.28€ | 3 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#5min | 132394 | +0.199 | -9691.28€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB | 22997 | +0.174 | -2769.25€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB#5min | 22997 | +0.174 | -2769.25€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BTC | 21333 | +0.224 | -686.84€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BTC#5min | 21333 | +0.224 | -686.84€ | 0 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#DOGE | 22680 | +0.180 | -2380.71€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#DOGE#5min | 22680 | +0.180 | -2380.71€ | 0 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#ETH | 21520 | +0.217 | -830.33€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#ETH#5min | 21520 | +0.217 | -830.33€ | 1 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#SOL | 21828 | +0.205 | -1276.27€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#SOL#5min | 21828 | +0.205 | -1276.27€ | 2 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#XRP | 22036 | +0.196 | -1747.88€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#XRP#5min | 22036 | +0.196 | -1747.88€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA | 51516 | +0.117 | +514.15€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#5min | 51516 | +0.117 | +514.15€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#DOGE | 25643 | +0.118 | +348.57€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#DOGE#5min | 25643 | +0.118 | +348.57€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#XRP | 25873 | +0.116 | +165.58€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#XRP#5min | 25873 | +0.116 | +165.58€ | 0 | 3 |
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
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0 | 2126 | +0.062 | -113.97€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#240min | 725 | +0.046 | -64.18€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#60min | 1401 | +0.071 | -49.79€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#BTC | 82 | +0.107 | +3.65€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#BTC#240min | 82 | +0.107 | +3.65€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#ETH | 1692 | +0.068 | -68.79€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#ETH#240min | 291 | +0.053 | -19.00€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#ETH#60min | 1401 | +0.071 | -49.79€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#SOL | 352 | +0.025 | -48.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#SOL#240min | 352 | +0.025 | -48.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0 | 105926 | +0.101 | -2164.68€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#15min | 8609 | +0.095 | +176.31€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#5min | 97317 | +0.101 | -2341.00€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#BTC | 57752 | +0.105 | -462.34€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#BTC#15min | 8609 | +0.095 | +176.31€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#BTC#5min | 49143 | +0.106 | -638.65€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#ETH | 22904 | +0.110 | -79.78€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#ETH#5min | 22904 | +0.110 | -79.78€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#SOL | 25270 | +0.083 | -1622.57€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#SOL#5min | 25270 | +0.083 | -1622.57€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION | 1003 | +0.153 | -107.42€ | 1 | 3 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#15min | 1003 | +0.153 | -107.42€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#SOL | 1003 | +0.153 | -107.42€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#SOL#15min | 1003 | +0.153 | -107.42€ | 1 | 3 |
| ✅ GBM_LATE_15M | 72168 | +0.103 | +40649.42€ | 0 | 19 |
| ✅ GBM_LATE_15M#15min | 72168 | +0.103 | +40649.42€ | 0 | 0 |
| ✅ GBM_LATE_15M#BNB | 12033 | +0.223 | +10243.90€ | 0 | 0 |
| ✅ GBM_LATE_15M#BNB#15min | 12033 | +0.223 | +10243.90€ | 0 | 20 |
| ✅ GBM_LATE_15M#BTC | 11315 | +0.176 | +9137.18€ | 0 | 0 |
| ✅ GBM_LATE_15M#BTC#15min | 11315 | +0.176 | +9137.18€ | 0 | 23 |
| ✅ GBM_LATE_15M#DOGE | 12919 | +0.206 | +10156.15€ | 0 | 0 |
| ✅ GBM_LATE_15M#DOGE#15min | 12919 | +0.206 | +10156.15€ | 0 | 19 |
| ✅ GBM_LATE_15M#ETH | 9555 | +0.065 | +3349.85€ | 0 | 0 |
| ✅ GBM_LATE_15M#ETH#15min | 9555 | +0.065 | +3349.85€ | 1 | 19 |
| ✅ GBM_LATE_15M#SOL | 9978 | -0.024 | +2615.82€ | 0 | 0 |
| ✅ GBM_LATE_15M#SOL#15min | 9978 | -0.024 | +2615.82€ | 3 | 13 |
| ✅ GBM_LATE_15M#XRP | 16368 | -0.019 | +5146.53€ | 0 | 0 |
| ✅ GBM_LATE_15M#XRP#15min | 16368 | -0.019 | +5146.53€ | 2 | 10 |
| ✅ GBM_LATE_15M_ESPACIO_ATR | 76892 | +0.088 | +45208.60€ | 0 | 16 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#15min | 76892 | +0.088 | +45208.60€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BNB | 14963 | -0.003 | +7839.24€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BNB#15min | 14963 | -0.003 | +7839.24€ | 3 | 8 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BTC | 16481 | +0.008 | +4612.49€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BTC#15min | 16481 | +0.008 | +4612.49€ | 0 | 12 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#DOGE | 10223 | +0.295 | +11707.18€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#DOGE#15min | 10223 | +0.295 | +11707.18€ | 0 | 20 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#ETH | 14780 | +0.022 | +4838.62€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#ETH#15min | 14780 | +0.022 | +4838.62€ | 0 | 16 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#SOL | 11655 | +0.053 | +5556.05€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#SOL#15min | 11655 | +0.053 | +5556.05€ | 3 | 12 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#XRP | 8790 | +0.312 | +10655.02€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#XRP#15min | 8790 | +0.312 | +10655.02€ | 0 | 21 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE | 56749 | +0.179 | +47302.32€ | 0 | 21 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#15min | 56749 | +0.179 | +47302.32€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BNB | 8627 | +0.237 | +7943.43€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BNB#15min | 8627 | +0.237 | +7943.43€ | 0 | 22 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BTC | 9088 | +0.141 | +6908.48€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BTC#15min | 9088 | +0.141 | +6908.48€ | 0 | 23 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#DOGE | 9127 | +0.223 | +7883.99€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#DOGE#15min | 9127 | +0.223 | +7883.99€ | 0 | 19 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#ETH | 9703 | +0.132 | +7692.39€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#ETH#15min | 9703 | +0.132 | +7692.39€ | 0 | 22 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#SOL | 10685 | +0.124 | +8393.67€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#SOL#15min | 10685 | +0.124 | +8393.67€ | 0 | 21 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#XRP | 9519 | +0.229 | +8480.36€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#XRP#15min | 9519 | +0.229 | +8480.36€ | 0 | 25 |
| ✅ GBM_LATE_15M_PYCONFIRMADO | 15606 | +0.126 | +7985.27€ | 0 | 15 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#15min | 15606 | +0.126 | +7985.27€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BNB | 681 | +0.160 | +441.77€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BNB#15min | 681 | +0.160 | +441.77€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BTC | 4212 | +0.127 | +2261.16€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BTC#15min | 4212 | +0.127 | +2261.16€ | 0 | 14 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#DOGE | 572 | +0.150 | +310.51€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#DOGE#15min | 572 | +0.150 | +310.51€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#ETH | 4471 | +0.123 | +2248.94€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#ETH#15min | 4471 | +0.123 | +2248.94€ | 0 | 15 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#SOL | 4218 | +0.102 | +1800.79€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#SOL#15min | 4218 | +0.102 | +1800.79€ | 0 | 15 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#XRP | 1452 | +0.167 | +922.10€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#XRP#15min | 1452 | +0.167 | +922.10€ | 0 | 23 |
| ✅ GBM_LATE_15M_TARDIO | 72623 | +0.190 | +60759.31€ | 0 | 19 |
| ✅ GBM_LATE_15M_TARDIO#15min | 72623 | +0.190 | +60759.31€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#BNB | 11496 | +0.248 | +10995.26€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#BNB#15min | 11496 | +0.248 | +10995.26€ | 0 | 19 |
| ✅ GBM_LATE_15M_TARDIO#BTC | 11657 | +0.144 | +8587.79€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#BTC#15min | 11657 | +0.144 | +8587.79€ | 0 | 23 |
| ✅ GBM_LATE_15M_TARDIO#DOGE | 12302 | +0.233 | +11015.16€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#DOGE#15min | 12302 | +0.233 | +11015.16€ | 0 | 19 |
| ✅ GBM_LATE_15M_TARDIO#ETH | 12069 | +0.145 | +9190.48€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#ETH#15min | 12069 | +0.145 | +9190.48€ | 0 | 25 |
| ✅ GBM_LATE_15M_TARDIO#SOL | 12794 | +0.131 | +9575.45€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#SOL#15min | 12794 | +0.131 | +9575.45€ | 0 | 20 |
| ✅ GBM_LATE_15M_TARDIO#XRP | 12305 | +0.240 | +11395.17€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#XRP#15min | 12305 | +0.240 | +11395.17€ | 0 | 21 |
| ✅ GBM_LATE_5M | 18140 | +0.221 | +15353.39€ | 0 | 27 |
| ✅ GBM_LATE_5M#5min | 18140 | +0.221 | +15353.39€ | 0 | 0 |
| ✅ GBM_LATE_5M#BNB | 1971 | +0.254 | +1924.00€ | 0 | 0 |
| ✅ GBM_LATE_5M#BNB#5min | 1971 | +0.254 | +1924.00€ | 0 | 0 |
| ✅ GBM_LATE_5M#BTC | 3473 | +0.212 | +2964.06€ | 0 | 0 |
| ✅ GBM_LATE_5M#BTC#5min | 3473 | +0.212 | +2964.06€ | 0 | 26 |
| ✅ GBM_LATE_5M#DOGE | 2007 | +0.217 | +1657.50€ | 0 | 0 |
| ✅ GBM_LATE_5M#DOGE#5min | 2007 | +0.217 | +1657.50€ | 0 | 20 |
| ✅ GBM_LATE_5M#ETH | 5087 | +0.211 | +3988.85€ | 0 | 0 |
| ✅ GBM_LATE_5M#ETH#5min | 5087 | +0.211 | +3988.85€ | 0 | 26 |
| ✅ GBM_LATE_5M#SOL | 3323 | +0.233 | +2969.61€ | 0 | 0 |
| ✅ GBM_LATE_5M#SOL#5min | 3323 | +0.233 | +2969.61€ | 0 | 28 |
| ✅ GBM_LATE_5M#XRP | 2279 | +0.215 | +1849.37€ | 0 | 0 |
| ✅ GBM_LATE_5M#XRP#5min | 2279 | +0.215 | +1849.37€ | 0 | 0 |
| ✅ GBM_LATE_60M | 7919 | +0.102 | +3293.45€ | 0 | 16 |
| ✅ GBM_LATE_60M#60min | 7919 | +0.102 | +3293.45€ | 0 | 0 |
| ✅ GBM_LATE_60M#BNB | 410 | +0.291 | +472.04€ | 0 | 0 |
| ✅ GBM_LATE_60M#BNB#60min | 410 | +0.291 | +472.04€ | 0 | 0 |
| ✅ GBM_LATE_60M#BTC | 2247 | +0.063 | +689.47€ | 0 | 0 |
| ✅ GBM_LATE_60M#BTC#60min | 2247 | +0.063 | +689.47€ | 1 | 5 |
| ✅ GBM_LATE_60M#DOGE | 405 | +0.308 | +489.39€ | 0 | 0 |
| ✅ GBM_LATE_60M#DOGE#60min | 405 | +0.308 | +489.39€ | 0 | 0 |
| ✅ GBM_LATE_60M#ETH | 2116 | +0.062 | +687.96€ | 0 | 0 |
| ✅ GBM_LATE_60M#ETH#60min | 2116 | +0.062 | +687.96€ | 0 | 8 |
| ✅ GBM_LATE_60M#SOL | 2331 | +0.069 | +473.97€ | 0 | 0 |
| ✅ GBM_LATE_60M#SOL#60min | 2331 | +0.069 | +473.97€ | 0 | 12 |
| ✅ GBM_LATE_60M#XRP | 410 | +0.308 | +480.61€ | 0 | 0 |
| ✅ GBM_LATE_60M#XRP#60min | 410 | +0.308 | +480.61€ | 0 | 26 |
| 🚫 GBM_LATE_60M_FADE | 853 | -0.243 | -31.11€ | 6 | 0 |
| 🚫 GBM_LATE_60M_FADE#60min | 853 | -0.243 | -31.11€ | 0 | 0 |
| ✅ GBM_LATE_60M_FADE#BNB | 12 | +0.000 | +4.05€ | 0 | 0 |
| ✅ GBM_LATE_60M_FADE#BNB#60min | 12 | +0.000 | +4.05€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#BTC | 302 | -0.250 | -15.70€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#BTC#60min | 302 | -0.250 | -15.70€ | 3 | 0 |
| ✅ GBM_LATE_60M_FADE#DOGE | 11 | -0.064 | +1.18€ | 0 | 0 |
| ✅ GBM_LATE_60M_FADE#DOGE#60min | 11 | -0.064 | +1.18€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#ETH | 285 | -0.242 | -8.11€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#ETH#60min | 285 | -0.242 | -8.11€ | 8 | 0 |
| 🚫 GBM_LATE_60M_FADE#SOL | 239 | -0.247 | -11.55€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#SOL#60min | 239 | -0.247 | -11.55€ | 5 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO | 2921 | +0.097 | +825.70€ | 0 | 10 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#60min | 2921 | +0.097 | +825.70€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#BTC | 1003 | +0.070 | +269.94€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#BTC#60min | 1003 | +0.070 | +269.94€ | 1 | 3 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#DOGE | 80 | +0.207 | +50.78€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#DOGE#60min | 80 | +0.207 | +50.78€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#ETH | 834 | +0.054 | +160.87€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#ETH#60min | 834 | +0.054 | +160.87€ | 1 | 14 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#SOL | 737 | +0.162 | +257.30€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#SOL#60min | 737 | +0.162 | +257.30€ | 2 | 11 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#XRP | 267 | +0.121 | +86.82€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#XRP#60min | 267 | +0.121 | +86.82€ | 0 | 0 |
| ✅ LATE_WINDOW_5MIN | 483 | +0.308 | +582.41€ | 1 | 12 |
| ✅ LATE_WINDOW_5MIN#5min | 483 | +0.308 | +582.41€ | 0 | 0 |
| ✅ LATE_WINDOW_5MIN#BTC | 483 | +0.308 | +582.41€ | 0 | 0 |
| ✅ LATE_WINDOW_5MIN#BTC#5min | 483 | +0.308 | +582.41€ | 1 | 12 |
| ✅ LEADLAG_BTC_XRP_15M | 5526 | +0.095 | +1177.20€ | 0 | 0 |
| ✅ LEADLAG_BTC_XRP_15M#15min | 5526 | +0.095 | +1177.20€ | 0 | 0 |
| ✅ LEADLAG_BTC_XRP_15M#XRP | 5526 | +0.095 | +1177.20€ | 0 | 0 |
| ✅ LEADLAG_BTC_XRP_15M#XRP#15min | 5526 | +0.095 | +1177.20€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M | 2450 | +0.020 | +113.30€ | 3 | 0 |
| ✅ LIQUIDACIONES_15M#15min | 2450 | +0.020 | +113.30€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#BNB | 317 | +0.070 | +43.89€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#BNB#15min | 317 | +0.070 | +43.89€ | 0 | 1 |
| ✅ LIQUIDACIONES_15M#BTC | 433 | -0.013 | +10.73€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#BTC#15min | 433 | -0.013 | +10.73€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#DOGE | 268 | +0.041 | +21.43€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#DOGE#15min | 268 | +0.041 | +21.43€ | 1 | 0 |
| ✅ LIQUIDACIONES_15M#ETH | 507 | +0.030 | +26.78€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#ETH#15min | 507 | +0.030 | +26.78€ | 2 | 0 |
| ✅ LIQUIDACIONES_15M#SOL | 373 | -0.017 | +2.74€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#SOL#15min | 373 | -0.017 | +2.74€ | 2 | 0 |
| ✅ LIQUIDACIONES_15M#XRP | 552 | +0.024 | +7.73€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#XRP#15min | 552 | +0.024 | +7.73€ | 3 | 0 |
| ✅ LIQUIDACIONES_5M | 4984 | +0.022 | +238.76€ | 4 | 0 |
| ✅ LIQUIDACIONES_5M#5min | 4984 | +0.022 | +238.76€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BNB | 241 | +0.002 | -6.16€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BNB#5min | 241 | +0.002 | -6.16€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BTC | 995 | +0.031 | +77.66€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BTC#5min | 995 | +0.031 | +77.66€ | 4 | 1 |
| ✅ LIQUIDACIONES_5M#DOGE | 415 | +0.054 | +83.08€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#DOGE#5min | 415 | +0.054 | +83.08€ | 0 | 5 |
| ✅ LIQUIDACIONES_5M#ETH | 1867 | +0.026 | +47.19€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#ETH#5min | 1867 | +0.026 | +47.19€ | 5 | 0 |
| ✅ LIQUIDACIONES_5M#SOL | 839 | +0.011 | +3.78€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#SOL#5min | 839 | +0.011 | +3.78€ | 3 | 0 |
| ✅ LIQUIDACIONES_5M#XRP | 627 | -0.001 | +33.19€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#XRP#5min | 627 | -0.001 | +33.19€ | 2 | 1 |
| ✅ LIQUIDACIONES_60M | 3144 | -0.035 | -9.80€ | 4 | 0 |
| ✅ LIQUIDACIONES_60M#60min | 3144 | -0.035 | -9.80€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#BTC | 933 | -0.036 | -17.49€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#BTC#60min | 933 | -0.036 | -17.49€ | 4 | 0 |
| ✅ LIQUIDACIONES_60M#ETH | 1141 | -0.021 | +16.12€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#ETH#60min | 1141 | -0.021 | +16.12€ | 1 | 0 |
| ✅ LIQUIDACIONES_60M#SOL | 1030 | -0.053 | -8.82€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#SOL#60min | 1030 | -0.053 | -8.82€ | 3 | 0 |
| ✅ LIQUIDACIONES_60M#XRP | 33 | +0.014 | -0.15€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#XRP#60min | 33 | +0.014 | -0.15€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0 | 24326 | -0.032 | -232.95€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#15min | 11893 | -0.029 | -31.63€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#5min | 12433 | -0.034 | -201.33€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BNB | 830 | -0.052 | -41.13€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BNB#15min | 429 | -0.038 | -5.50€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BNB#5min | 401 | -0.066 | -35.63€ | 3 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BTC | 6704 | -0.025 | -19.78€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BTC#15min | 3212 | -0.021 | +24.89€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BTC#5min | 3492 | -0.030 | -44.67€ | 1 | 1 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#DOGE | 2169 | -0.029 | +5.18€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#DOGE#15min | 1129 | -0.026 | +7.14€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#DOGE#5min | 1040 | -0.032 | -1.97€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#ETH | 5612 | -0.031 | -57.34€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#ETH#15min | 2732 | -0.025 | +3.02€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#ETH#5min | 2880 | -0.036 | -60.36€ | 0 | 1 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#SOL | 4604 | -0.028 | +15.12€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#SOL#15min | 2271 | -0.030 | +0.05€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#SOL#5min | 2333 | -0.025 | +15.08€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#XRP | 4407 | -0.045 | -135.00€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#XRP#15min | 2120 | -0.045 | -61.22€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#XRP#5min | 2287 | -0.044 | -73.79€ | 1 | 0 |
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
| ✅ MOMENTUM_IBS_15M_BALLENA#ETH#15min | 11665 | -0.054 | -321.09€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#SOL | 13237 | -0.004 | +377.63€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#SOL#15min | 13237 | -0.004 | +377.63€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#XRP | 14511 | +0.020 | +702.42€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#XRP#15min | 14511 | +0.020 | +702.42€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE | 7843 | -0.051 | -100.82€ | 4 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#15min | 7843 | -0.051 | -100.82€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BNB | 1271 | -0.002 | -14.77€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BNB#15min | 1271 | -0.002 | -14.77€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BTC | 2338 | -0.055 | -15.70€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BTC#15min | 2338 | -0.055 | -15.70€ | 3 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#DOGE | 108 | -0.036 | -2.22€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#DOGE#15min | 108 | -0.036 | -2.22€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#ETH | 839 | -0.115 | -32.72€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#ETH#15min | 839 | -0.115 | -32.72€ | 5 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#SOL | 2409 | -0.061 | -4.55€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#SOL#15min | 2409 | -0.061 | -4.55€ | 4 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#XRP | 878 | -0.022 | -30.87€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#XRP#15min | 878 | -0.022 | -30.87€ | 1 | 0 |
| ✅ MOMENTUM_IBS_5M | 4603 | +0.000 | -22.00€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#5min | 4603 | +0.000 | -22.00€ | 0 | 0 |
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
| ✅ MOMENTUM_IBS_5M#XRP | 596 | -0.002 | -2.74€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#XRP#5min | 596 | -0.002 | -2.74€ | 2 | 0 |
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
| ✅ MOMENTUM_IBS_5M_FADE | 9680 | -0.036 | -192.51€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#5min | 9680 | -0.036 | -192.51€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BNB | 1015 | -0.016 | -18.00€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BNB#5min | 1015 | -0.016 | -18.00€ | 1 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BTC | 2366 | -0.049 | -35.92€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BTC#5min | 2366 | -0.049 | -35.92€ | 2 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#DOGE | 1032 | -0.027 | -36.94€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#DOGE#5min | 1032 | -0.027 | -36.94€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#ETH | 2710 | -0.024 | -31.41€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#ETH#5min | 2710 | -0.024 | -31.41€ | 2 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#SOL | 1345 | -0.064 | -31.47€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#SOL#5min | 1345 | -0.064 | -31.47€ | 5 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#XRP | 1212 | -0.035 | -38.77€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#XRP#5min | 1212 | -0.035 | -38.77€ | 1 | 0 |
| ✅ ORDER_FLOW_5M | 2552 | +0.118 | +1014.93€ | 0 | 4 |
| ✅ ORDER_FLOW_5M#5min | 2416 | +0.122 | +1002.34€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#BNB | 553 | +0.138 | +280.27€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#BNB#5min | 553 | +0.138 | +280.27€ | 0 | 4 |
| ✅ ORDER_FLOW_5M#DOGE | 507 | +0.119 | +182.69€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#DOGE#5min | 507 | +0.119 | +182.69€ | 0 | 3 |
| ✅ ORDER_FLOW_5M#ETH | 435 | +0.125 | +196.50€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#ETH#5min | 435 | +0.125 | +196.50€ | 0 | 4 |
| ✅ ORDER_FLOW_5M#SOL | 416 | +0.139 | +212.17€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#SOL#5min | 416 | +0.139 | +212.17€ | 0 | 4 |
| ✅ ORDER_FLOW_5M#XRP | 505 | +0.088 | +130.71€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#XRP#5min | 505 | +0.088 | +130.71€ | 0 | 1 |
| ✅ ORDER_FLOW_5M_REACTIVO | 2764 | -0.021 | -41.75€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#5min | 2764 | -0.021 | -41.75€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#BNB | 466 | +0.000 | +13.95€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#BNB#5min | 466 | +0.000 | +13.95€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#DOGE | 492 | -0.053 | -39.28€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#DOGE#5min | 492 | -0.053 | -39.28€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#ETH | 662 | -0.039 | -40.06€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#ETH#5min | 662 | -0.039 | -40.06€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#SOL | 582 | -0.010 | -5.94€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#SOL#5min | 582 | -0.010 | -5.94€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#XRP | 562 | +0.002 | +29.59€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#XRP#5min | 562 | +0.002 | +29.59€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM | 1509 | -0.043 | +133.11€ | 2 | 1 |
| ✅ PRICE_TARGET_GBM#BTC | 692 | -0.068 | +24.90€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#BTC#atexpiry | 535 | -0.066 | +50.47€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#BTC#reach | 157 | -0.072 | -25.57€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#ETH | 536 | +0.000 | +77.42€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#ETH#atexpiry | 381 | +0.012 | +90.19€ | 1 | 2 |
| ✅ PRICE_TARGET_GBM#ETH#reach | 155 | -0.029 | -12.78€ | 1 | 0 |
| ✅ PRICE_TARGET_GBM#SOL | 281 | -0.062 | +30.79€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#SOL#atexpiry | 240 | -0.062 | +27.32€ | 2 | 0 |
| ✅ PRICE_TARGET_GBM#SOL#reach | 41 | -0.058 | +3.47€ | 1 | 0 |
| ✅ PRICE_TARGET_GBM#atexpiry | 1156 | -0.040 | +167.98€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#reach | 353 | -0.052 | -34.88€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE | 1894 | -0.189 | -53.20€ | 2 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#BTC | 754 | -0.176 | -13.51€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#BTC#atexpiry | 659 | -0.173 | -9.22€ | 3 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#BTC#reach | 95 | -0.191 | -4.29€ | 4 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#ETH | 642 | -0.197 | -34.65€ | 0 | 0 |
| 🚫 PRICE_TARGET_GBM_FADE#ETH#atexpiry | 555 | -0.204 | -37.57€ | 3 | 1 |
| ✅ PRICE_TARGET_GBM_FADE#ETH#reach | 87 | -0.152 | +2.92€ | 3 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#SOL | 498 | -0.198 | -5.04€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#SOL#atexpiry | 458 | -0.194 | -6.31€ | 6 | 0 |
| 🚫 PRICE_TARGET_GBM_FADE#SOL#reach | 40 | -0.238 | +1.27€ | 1 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#atexpiry | 1672 | -0.189 | -53.10€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#reach | 222 | -0.188 | -0.10€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER | 644 | +0.373 | +560.20€ | 0 | 14 |
| ✅ RESOLUTION_SNIPER#BTC | 152 | +0.188 | +120.25€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER#BTC#sniper | 152 | +0.188 | +120.25€ | 0 | 8 |
| ✅ RESOLUTION_SNIPER#ETH | 148 | +0.373 | +109.70€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER#ETH#sniper | 148 | +0.373 | +109.70€ | 0 | 10 |
| ✅ RESOLUTION_SNIPER#SOL | 344 | +0.451 | +330.25€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER#SOL#sniper | 344 | +0.451 | +330.25€ | 0 | 11 |
| ✅ RESOLUTION_SNIPER#sniper | 644 | +0.373 | +560.20€ | 0 | 0 |
| 🚫 SMART_FLOW_1H | 29 | -0.274 | -13.82€ | 0 | 0 |
| ✅ SMART_FLOW_1H#BTC | 12 | -0.086 | -3.30€ | 0 | 0 |
| ✅ STREAK_FADE_15M | 1125 | +0.043 | +104.51€ | 2 | 2 |
| ✅ STREAK_FADE_15M#15min | 1125 | +0.043 | +104.51€ | 0 | 0 |
| ✅ STREAK_FADE_15M#DOGE | 364 | +0.019 | +5.38€ | 0 | 0 |
| ✅ STREAK_FADE_15M#DOGE#15min | 364 | +0.019 | +5.38€ | 0 | 0 |
| ✅ STREAK_FADE_15M#ETH | 85 | +0.040 | +5.74€ | 0 | 0 |
| ✅ STREAK_FADE_15M#ETH#15min | 85 | +0.040 | +5.74€ | 1 | 4 |
| ✅ STREAK_FADE_15M#SOL | 88 | +0.033 | +8.40€ | 0 | 0 |
| ✅ STREAK_FADE_15M#SOL#15min | 88 | +0.033 | +8.40€ | 1 | 2 |
| ✅ STREAK_FADE_15M#XRP | 588 | +0.059 | +85.00€ | 0 | 0 |
| ✅ STREAK_FADE_15M#XRP#15min | 588 | +0.059 | +85.00€ | 0 | 2 |
| ✅ STREAK_FADE_5M | 3777 | -0.022 | -141.37€ | 0 | 0 |
| ✅ STREAK_FADE_5M#5min | 3777 | -0.022 | -141.37€ | 0 | 0 |
| ✅ STREAK_FADE_5M#DOGE | 1141 | -0.023 | -41.01€ | 0 | 0 |
| ✅ STREAK_FADE_5M#DOGE#5min | 1141 | -0.023 | -41.01€ | 0 | 0 |
| ✅ STREAK_FADE_5M#ETH | 665 | -0.023 | -24.05€ | 0 | 0 |
| ✅ STREAK_FADE_5M#ETH#5min | 665 | -0.023 | -24.05€ | 1 | 0 |
| ✅ STREAK_FADE_5M#SOL | 207 | -0.050 | -17.67€ | 0 | 0 |
| ✅ STREAK_FADE_5M#SOL#5min | 207 | -0.050 | -17.67€ | 5 | 0 |
| ✅ STREAK_FADE_5M#XRP | 1764 | -0.018 | -58.64€ | 0 | 0 |
| ✅ STREAK_FADE_5M#XRP#5min | 1764 | -0.018 | -58.64€ | 2 | 0 |
| ✅ STREAK_FADE_60M | 194 | +0.020 | +5.00€ | 1 | 3 |
| ✅ STREAK_FADE_60M#60min | 194 | +0.020 | +5.00€ | 0 | 0 |
| ✅ STREAK_FADE_60M#BNB | 14 | +0.131 | +8.80€ | 0 | 0 |
| ✅ STREAK_FADE_60M#BNB#60min | 14 | +0.131 | +8.80€ | 0 | 0 |
| ✅ STREAK_FADE_60M#DOGE | 14 | +0.000 | -1.38€ | 0 | 0 |
| ✅ STREAK_FADE_60M#DOGE#60min | 14 | +0.000 | -1.38€ | 0 | 0 |
| ✅ STREAK_FADE_60M#ETH | 58 | +0.000 | +1.47€ | 0 | 0 |
| ✅ STREAK_FADE_60M#ETH#60min | 58 | +0.000 | +1.47€ | 4 | 0 |
| ✅ STREAK_FADE_60M#SOL | 98 | +0.000 | -4.95€ | 0 | 0 |
| ✅ STREAK_FADE_60M#SOL#60min | 98 | +0.000 | -4.95€ | 1 | 1 |
| ✅ STREAK_FADE_60M#XRP | 10 | +0.042 | +1.07€ | 0 | 0 |
| ✅ STREAK_FADE_60M#XRP#60min | 10 | +0.042 | +1.07€ | 0 | 0 |
| ✅ STREAK_MOM_5M | 11999 | +0.013 | +70.73€ | 0 | 0 |
| ✅ STREAK_MOM_5M#5min | 11999 | +0.013 | +70.73€ | 0 | 0 |
| ✅ STREAK_MOM_5M#DOGE | 3069 | +0.016 | +20.62€ | 0 | 0 |
| ✅ STREAK_MOM_5M#DOGE#5min | 3069 | +0.016 | +20.62€ | 0 | 0 |
| ✅ STREAK_MOM_5M#ETH | 3234 | +0.011 | +21.37€ | 0 | 0 |
| ✅ STREAK_MOM_5M#ETH#5min | 3234 | +0.011 | +21.37€ | 1 | 0 |
| ✅ STREAK_MOM_5M#SOL | 3067 | +0.011 | +8.27€ | 0 | 0 |
| ✅ STREAK_MOM_5M#SOL#5min | 3067 | +0.011 | +8.27€ | 1 | 0 |
| ✅ STREAK_MOM_5M#XRP | 2629 | +0.014 | +20.48€ | 0 | 0 |
| ✅ STREAK_MOM_5M#XRP#5min | 2629 | +0.014 | +20.48€ | 2 | 0 |
| ✅ STRUCT_NO_15M | 15160 | +0.018 | -1.31€ | 2 | 0 |
| ✅ STRUCT_NO_15M#15min | 15160 | +0.018 | -1.31€ | 0 | 0 |
| ✅ STRUCT_NO_15M#BTC | 6010 | +0.019 | -2.92€ | 0 | 0 |
| ✅ STRUCT_NO_15M#BTC#15min | 6010 | +0.019 | -2.92€ | 1 | 0 |
| ✅ STRUCT_NO_15M#ETH | 5494 | +0.021 | +10.22€ | 0 | 0 |
| ✅ STRUCT_NO_15M#ETH#15min | 5494 | +0.021 | +10.22€ | 4 | 0 |
| ✅ STRUCT_NO_15M#SOL | 3656 | +0.013 | -8.61€ | 0 | 0 |
| ✅ STRUCT_NO_15M#SOL#15min | 3656 | +0.013 | -8.61€ | 1 | 0 |
| ✅ UPDOWN_GBM | 136621 | +0.060 | +13098.59€ | 0 | 0 |
| ✅ UPDOWN_GBM#15min | 34035 | +0.077 | +6609.00€ | 0 | 10 |
| ✅ UPDOWN_GBM#240min | 3873 | -0.001 | +45.06€ | 0 | 0 |
| ✅ UPDOWN_GBM#5min | 89909 | +0.062 | +6307.56€ | 0 | 0 |
| ✅ UPDOWN_GBM#60min | 8332 | -0.002 | +145.03€ | 1 | 0 |
| ✅ UPDOWN_GBM#BNB | 12025 | +0.105 | +2288.85€ | 0 | 0 |
| ✅ UPDOWN_GBM#BNB#15min | 2372 | +0.164 | +1107.86€ | 0 | 0 |
| ✅ UPDOWN_GBM#BNB#240min | 90 | -0.011 | -2.00€ | 0 | 0 |
| ✅ UPDOWN_GBM#BNB#5min | 9563 | +0.091 | +1182.99€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC | 31361 | +0.056 | +2743.95€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#15min | 4685 | +0.077 | +1026.68€ | 0 | 11 |
| ✅ UPDOWN_GBM#BTC#240min | 1155 | +0.000 | +24.69€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#5min | 21590 | +0.065 | +1595.68€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#60min | 3761 | -0.003 | +93.31€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#daily | 170 | -0.064 | +3.58€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE | 15003 | +0.073 | +1639.60€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE#15min | 2132 | +0.156 | +918.63€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE#240min | 86 | +0.023 | -0.87€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE#5min | 12785 | +0.060 | +721.83€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH | 32253 | +0.048 | +2296.54€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#15min | 7983 | +0.069 | +1232.44€ | 0 | 8 |
| ✅ UPDOWN_GBM#ETH#240min | 1118 | +0.005 | +16.28€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#5min | 19936 | +0.052 | +1002.56€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#60min | 3058 | -0.003 | +44.63€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#daily | 158 | -0.100 | +0.63€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL | 27885 | +0.042 | +1670.88€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#15min | 9129 | +0.035 | +540.10€ | 0 | 1 |
| ✅ UPDOWN_GBM#SOL#240min | 1027 | -0.012 | +8.57€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#5min | 16123 | +0.055 | +1126.89€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#60min | 1464 | +0.002 | +5.74€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#daily | 142 | -0.146 | -10.43€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP | 18092 | +0.073 | +2460.62€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP#15min | 7734 | +0.087 | +1783.29€ | 0 | 11 |
| ✅ UPDOWN_GBM#XRP#240min | 397 | +0.006 | -1.62€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP#5min | 9912 | +0.065 | +677.61€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP#60min | 49 | +0.010 | +1.35€ | 0 | 0 |
| ✅ UPDOWN_GBM#daily | 470 | -0.102 | -6.22€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD | 1177 | +0.360 | +445.60€ | 0 | 10 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#15min | 1177 | +0.360 | +445.60€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC | 570 | +0.357 | +200.73€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min | 570 | +0.357 | +200.73€ | 0 | 13 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH | 607 | +0.362 | +244.87€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min | 607 | +0.362 | +244.87€ | 0 | 13 |
| ✅ UPDOWN_GBM_15M_TARDIO | 32249 | -0.017 | +8118.56€ | 3 | 7 |
| ✅ UPDOWN_GBM_15M_TARDIO#15min | 32249 | -0.017 | +8118.56€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BNB | 2694 | -0.044 | +712.42€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BNB#15min | 2694 | -0.044 | +712.42€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BTC | 6007 | -0.115 | +383.12€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BTC#15min | 6007 | -0.115 | +383.12€ | 2 | 10 |
| ✅ UPDOWN_GBM_15M_TARDIO#DOGE | 1326 | +0.218 | +1088.88€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#DOGE#15min | 1326 | +0.218 | +1088.88€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#ETH | 4407 | +0.216 | +2751.92€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#ETH#15min | 4407 | +0.216 | +2751.92€ | 1 | 21 |
| ✅ UPDOWN_GBM_15M_TARDIO#SOL | 9010 | -0.057 | +1399.52€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#SOL#15min | 9010 | -0.057 | +1399.52€ | 5 | 6 |
| ✅ UPDOWN_GBM_15M_TARDIO#XRP | 8805 | -0.052 | +1782.70€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#XRP#15min | 8805 | -0.052 | +1782.70€ | 4 | 6 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7 | 414 | +0.062 | +50.38€ | 0 | 11 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7#15min | 414 | +0.062 | +50.38€ | 0 | 0 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7#ETH | 414 | +0.062 | +50.38€ | 0 | 0 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7#ETH#15min | 414 | +0.062 | +50.38€ | 0 | 11 |
| ✅ UPDOWN_GBM_IBS_ALTO | 2128 | +0.284 | +1819.50€ | 0 | 9 |
| ✅ UPDOWN_GBM_IBS_ALTO#15min | 2128 | +0.284 | +1819.50€ | 0 | 0 |
| ✅ UPDOWN_GBM_IBS_ALTO#BTC | 1124 | +0.275 | +890.68€ | 0 | 0 |
| ✅ UPDOWN_GBM_IBS_ALTO#BTC#15min | 1124 | +0.275 | +890.68€ | 0 | 11 |
| ✅ UPDOWN_GBM_IBS_ALTO#ETH | 1004 | +0.293 | +928.82€ | 0 | 0 |
| ✅ UPDOWN_GBM_IBS_ALTO#ETH#15min | 1004 | +0.293 | +928.82€ | 0 | 9 |
| ✅ UPDOWN_OU_5M | 937 | -0.122 | -97.28€ | 4 | 0 |
| ✅ UPDOWN_OU_5M#5min | 937 | -0.122 | -97.28€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#BNB | 313 | -0.081 | -36.53€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#BNB#5min | 313 | -0.081 | -36.53€ | 4 | 0 |
| ✅ UPDOWN_OU_5M#BTC | 303 | -0.093 | -26.50€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#BTC#5min | 303 | -0.093 | -26.50€ | 2 | 0 |
| ✅ UPDOWN_OU_5M#DOGE | 35 | -0.176 | -5.86€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#DOGE#5min | 35 | -0.176 | -5.86€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#ETH | 105 | -0.192 | -14.83€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#ETH#5min | 105 | -0.192 | -14.83€ | 2 | 0 |
| ✅ UPDOWN_OU_5M#SOL | 143 | -0.183 | -6.96€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#SOL#5min | 143 | -0.183 | -6.96€ | 9 | 0 |
| ✅ UPDOWN_OU_5M#XRP | 38 | -0.175 | -6.61€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#XRP#5min | 38 | -0.175 | -6.61€ | 0 | 0 |
| ✅ WEEKLY_PRICE | 5854 | +0.289 | +2427.59€ | 0 | 3 |
| ✅ WEEKLY_PRICE#BTC | 2309 | +0.242 | +329.41€ | 0 | 3 |
| ✅ WEEKLY_PRICE#ETH | 2261 | +0.283 | +896.70€ | 0 | 3 |
| ✅ WEEKLY_PRICE#SOL | 1284 | +0.382 | +1201.48€ | 0 | 1 |
## Hipótesis pendientes — tracking automático


### 🟡 Listas para evaluar

**✅ H-GBM-18H** — Bloquear hora 18h UTC en GBM
  - _Umbral_: n≥15 y IC<-0.05
  - _Acción_: Añadir 18 a GBM_BLACKLIST_HOURS en shadow_predict.py
  - _Estado_: IC=+0.025 n=1681 — no justifica filtro, seguir monitorizando
  - _Datos_: n=1681 IC=+0.025 PNL=+79.61€

**🟡 H-KELLY-HORA** — Kelly boost ×1.2 por celda (estrategia#subtype#dirección#hora)
  - _Umbral_: n≥40 por celda + gate riguroso completo (Wilson+shuffle+PnL bootstrap)
  - _Acción_: Añadir claves 'ESTRATEGIA#SUBTYPE#DIRECCION#HORA':1.2 a meta.hora_boost_factor, solo por celda confirmada
  - _Estado_: 883 celda(s) pasan gate riguroso completo de 3156 evaluadas (n>=40) y 4288 trackeadas (n>=15). Detalle: kelly_hora_segmentado.json

**⚠️ H-SOL-15MIN** — SOL#15min → umbral live (IC≥0.08 n≥40)
  - _Umbral_: IC≥0.08 y n≥40
  - _Acción_: Activar live cuando haya credenciales Polymarket API
  - _Estado_: SOL#15min: n≥40 pero IC=+0.035 < 0.08 — monitorear
  - _Datos_: n=9127 IC=+0.035 PNL=+539.04€

**🟡 H-WEEKLY** — Predicciones semanales de precio por par
  - _Umbral_: n≥15 por par con IC≥+0.05
  - _Acción_: Si confirma IC≥+0.10 n≥15 en SOL → considerar live semanal
  - _Estado_: ETH: n=2261/15 IC=+0.283 PNL=+896.70€ | BTC: n=2309/15 IC=+0.242 PNL=+329.41€ | SOL: n=1284/15 IC=+0.382 PNL=+1201.48€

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
  - _Estado_: alineada_con_outcome_prev IC=+0.140 n=1286/60 | contraria IC=+0.182 n=1361 | gap=-0.042 (umbral 0.08) — verificar independencia de drift_15min/60min antes de actuar

**⏳ H-CROSS-ASSET** — Cross-asset confirmation GBM+OF BUY_NO
  - _Umbral_: n_overlaps≥20 y IC_overlap > IC_base + 0.05
  - _Acción_: Cambiar _aplicar_kelly_compuesto: match por activo, no market_id
  - _Estado_: n_overlaps=697, boost estimado=+0.009. Necesita 0 más y boost>0.05

**⏳ H-OF-PAR** — ORDER_FLOW per-pair delta_ratio ranges
  - _Umbral_: n≥200 por par con delta_ratio feature en shadow
  - _Acción_: Añadir DELTA_MIN/MAX por par dict en shadow_predict.py
  - _Estado_: BTC: 0/50 ops con delta_ratio feature | SOL: 0/50 ops con delta_ratio feature

**⏳ H-60MIN-LIVE** — Estrategias 60min → umbral live (IC≥0.08 n≥40)
  - _Umbral_: IC≥0.08 y n≥40 en cualquier subtipo 60min
  - _Acción_: Activar live cuando haya credenciales Polymarket API
  - _Estado_: ETH#60min: n=3056/40 IC=-0.003 PNL=+42.20€ | BTC#60min: n=3759/40 IC=-0.003 PNL=+93.32€ | SOL#60min: n=1464/40 IC=+0.002 PNL=+5.74€ | XRP#60min: n=49/40 IC=+0.010 PNL=+1.35€

**⏳ H-STREAK-COOLDOWN** — Cooldown tras 2 derrotas consecutivas (mismo subtype)
  - _Umbral_: n≥40 tras 2 losses y gap(IC_tras_win - IC_tras_2loss)≥0.05
  - _Acción_: Reducir stake (no desactivar) 1-2h tras 2 derrotas consecutivas en el mismo subtype
  - _Estado_: tras_win IC=+0.045 n=902471 | tras_1loss IC=+0.105 n=678310 | tras_2loss IC=+0.076 n=267848/40 | gap=-0.031 (umbral 0.05)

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
  - _Estado_: SEÑAL POSITIVA confirmada: IC=+0.143 > 0.08 con n=1403 PNL=+774.26€
  - _Datos_: n=1403 IC=+0.143 PNL=+774.26€

**🟡 H-24H-GBM-BUYYES-TARDE** — GBM BUY_YES en tarde europea (15-19h UTC) — señal alcista sostenida
  - _Hipótesis_: Patrón detectado 2026-06-30: GBM BUY_YES funciona consistentemente en 15-19h UTC (17-21h Madrid). IC=+0.136 n=7 a las 17h, +0.097 n=7 a las 19h, +0.080 n=8 a las 15h. Franja de sesión americana donde el mercado tiende a subir. Complementa BUY_NO de las 13-14h. Objetivo: cubrir tarde completa 15-19h UTC.
  - _Umbral_: n≥40 en franja 15-19h y IC>+0.08
  - _Acción_: Si IC>+0.08 con n≥40 → habilitar GBM BUY_YES en live para horas 15-19h UTC (además del BUY_NO actual)
  - _Estado_: SEÑAL POSITIVA confirmada: IC=+0.127 > 0.08 con n=1670 PNL=+747.95€
  - _Datos_: n=1670 IC=+0.127 PNL=+747.95€

**🟡 H-24H-OF-18H** — ORDER_FLOW BUY_NO a las 18h UTC — GBM bloqueado pero OF funciona
  - _Hipótesis_: GBM está en blacklist a las 18h UTC (IC muy negativo). Pero ORDER_FLOW BUY_NO BTC+SOL a las 18h: IC=+0.106 n=11. El blacklist de GBM no debería afectar a OF. Hipótesis: son señales independientes — OF captura flujo real de órdenes mientras GBM falla con el modelo de precios en esa hora. Objetivo: activar OF BUY_NO específicamente a las 18h sin tocar blacklist GBM.
  - _Umbral_: n≥25 y IC>+0.08
  - _Acción_: Si IC>+0.08 con n≥25 → eliminar 18h del blacklist ORDER_FLOW (no del GBM) para recuperar esa hora
  - _Estado_: SEÑAL POSITIVA confirmada: IC=+0.108 > 0.08 con n=100 PNL=+35.20€
  - _Datos_: n=100 IC=+0.108 PNL=+35.20€

**🟡 H-WEEKLY-BUYNO** — WEEKLY_PRICE BUY_NO — dirección dominante con IC muy alto
  - _Hipótesis_: Split por dirección en WEEKLY_PRICE: BUY_NO n=38 WR=66% IC=+0.316 vs BUY_YES n=19 WR=21% IC=-0.579. El mercado semanal de precios tiende a NO cumplir el target → BUY_NO tiene edge estructural fuerte. PNL negativo por apuestas pequeñas y slippage, no por dirección. Candidata live si se confirma con n≥50.
  - _Umbral_: n≥50 y IC>+0.10
  - _Acción_: Si IC>+0.10 con n≥50 → activar WEEKLY_PRICE BUY_NO en live (filtrar BUY_YES). Si IC cae <+0.05 con n≥50 → el edge se ha erosionado.
  - _Estado_: SEÑAL POSITIVA confirmada: IC=+0.324 > 0.1 con n=4873 PNL=+2573.25€
  - _Datos_: n=4873 IC=+0.324 PNL=+2573.25€

**〰️ H-CUSTOM-GBM-17H-BTC** — GBM BTC a las 17h UTC — ¿edge real?
  - _Hipótesis_: La hora 17h UTC aparece como la mejor en historial. ¿Se confirma solo en BTC?
  - _Umbral_: n≥15 y IC>+0.08
  - _Acción_: Boost ×1.2 en GBM BTC a las 17h si se confirma
  - _Estado_: n=1420 IC=+0.053 PNL=+125.42€ — sin señal clara aún (umbral IC: min=0.08 max=None)
  - _Datos_: n=1420 IC=+0.053 PNL=+125.42€

**〰️ H-CUSTOM-OF-MADRUGADA** — ORDER_FLOW de madrugada (0h-6h UTC) BTC+SOL — ¿neutralizar?
  - _Hipótesis_: Las horas 0-6h UTC en ORDER_FLOW. El blacklist fue calculado con todos los pares incluyendo los negativos (ETH/XRP/DOGE). ¿Con BTC+SOL sigue siendo negativo?
  - _Umbral_: n≥30 y IC<-0.05
  - _Acción_: Mantener bloqueo si IC<-0.05; desbloquear si IC>0 con n≥30
  - _Estado_: n=126 IC=+0.156 PNL=+71.67€ — sin señal clara aún (umbral IC: min=None max=-0.05)
  - _Datos_: n=126 IC=+0.156 PNL=+71.67€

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
  - _Estado_: n=5458 IC=-0.011 PNL=-80.60€ — sin señal clara aún (umbral IC: min=0.08 max=None)
  - _Datos_: n=5458 IC=-0.011 PNL=-80.60€

**〰️ H-CUSTOM-GBM-60MIN-BUYNO** — GBM 60min BUY_NO — tracking por separado
  - _Hipótesis_: En 15min BUY_NO tiene IC=+0.119. ¿Se repite en 60min? Datos actuales: 8/14 (57%) IC=+0.044 — positivo pero débil. Puede ser que 60min requiera dirección alcista (BUY_YES) y no bajista.
  - _Umbral_: n≥30 para confirmar dirección
  - _Acción_: Si IC<0.05 con n≥30 → en 60min priorizar solo BUY_YES; si IC>0.08 → igualar al BUY_YES
  - _Estado_: n=2870 IC=+0.015 PNL=+223.21€ — sin señal clara aún (umbral IC: min=0.05 max=None)
  - _Datos_: n=2870 IC=+0.015 PNL=+223.21€

**〰️ H-CUSTOM-GBM-18H** — GBM a las 18h UTC — ¿blacklist necesario?
  - _Hipótesis_: IC=-0.148 con n=11 en GBM a las 18h UTC. P5 del roadmap: bloquear cuando n≥15. Esta hipótesis hace el tracking automático.
  - _Umbral_: n≥15 y IC<-0.08
  - _Acción_: Auto-añadir 18h a GBM_BLACKLIST cuando IC<-0.08 con n≥15 (P5 roadmap)
  - _Estado_: n=1681 IC=+0.025 PNL=+79.61€ — sin señal clara aún (umbral IC: min=None max=-0.08)
  - _Datos_: n=1681 IC=+0.025 PNL=+79.61€

**🟡 H-CUSTOM-BUYYES-15MIN-POSTFILTRO** — BUY_YES #15min con filtro drift_60min activo — ¿funciona en forward?
  - _Hipótesis_: El filtro drift_60min ∈ [0,+0.5%) se implementó el 2026-06-26. Datos forward desde 2026-06-27: 8/18 (44%) IC=-0.045. Aún n pequeño. Monitorear si el IC sube a +0.10 con n≥40. ACTUALIZADO 2026-07-05: el filtro NO funciona en forward (27jun-05jul): [0,0.25) IC=-0.018 n=195, [0.25,0.5) IC=-0.071 n=82. Se estrecha DRIFT_60_BUY_YES_15M_HI de 0.5 a 0.25 (quita el tramo peor). Ninguna zona drift es positiva — si el IC forward de [0,0.25) no mejora con n≥250, considerar cerrar BUY_YES #15min por completo (coherente con H-CUSTOM-GBM-BUYYES-GLOBAL-MALO).
  - _Umbral_: n≥40 y IC>+0.10 para confirmar el filtro funciona en forward
  - _Acción_: Filtro estrechado a [0,0.25) el 2026-07-05. Si IC forward sigue <0 con n≥250 en la zona restante → proponer cierre total de BUY_YES #15min en shadow_predict.
  - _Estado_: SEÑAL POSITIVA confirmada: IC=+0.130 > 0.1 con n=9459 PNL=+4403.32€
  - _Datos_: n=9459 IC=+0.130 PNL=+4403.32€

**⏳ H-CUSTOM-GBM-SIGMA-BAJO** — GBM con sigma_h muy bajo (<0.0018/h, p1 real) — ¿mercado dormido = más predecible?
  - _Hipótesis_: Hipótesis opuesta a sigma_alto: cuando el mercado está muy quieto, ¿el GBM captura mejor la señal porque hay menos ruido? RECALIBRADO 06-Ago (checkpoint 05-Ago, 'sin verificar todavía'): el umbral original (<0.0008) no era imposible (mínimo real 0.000046) pero SÍ prácticamente congelado -- solo 2/7438 filas de UPDOWN_GBM lo cruzan (p0.1 real ya es 0.001068), a ese ritmo n≥30 tardaría ~100+ días. Recalibrado a p1 real (0.0018, n=68 ya disponibles, >>umbral_n=30) -- mismo espíritu 'sigma muy bajo' pero anclado a un percentil real en vez de un número arbitrario.
  - _Umbral_: 30
  - _Acción_: Si IC>0.10 con n≥30 → boost ×1.2 en señales GBM con sigma_h<0.0018
  - _Estado_: 0/30 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**〰️ H-CUSTOM-BTC15-TENDENCIA** — BTC#15min — ¿el edge está decayendo?
  - _Hipótesis_: Análisis split: primeras 20 ops IC=+0.136 (65%); últimas 20 ops IC=-0.091 (40%). El edge era real pero puede estar desapareciendo. n=43 actual con IC=+0.056 ya bajo umbral. Tracking continuo. ACTUALIZADO 2026-07-02: el agregado IC=-0.022 n=159 mezcla historia pre-filtros. Supervivientes a filtros causales actuales: IC=+0.008 n=131 (break-even). Tercio reciente (30jun-2jul): IC=+0.057. NO desactivar por el agregado — ver H-CUSTOM-BTC15-TARDE para el bolsillo rentable (hora>=16).
  - _Umbral_: n≥50 — si IC<0.04 con n≥50 considerar desactivar BTC#15min
  - _Acción_: NO desactivar por el agregado (confundido por historia pre-filtros). Evaluar sobre supervivientes post-filtro: si IC post-filtro <0 con n>=60 forward → desactivar; si H-CUSTOM-BTC15-TARDE confirma → acotar a tarde en vez de matar.
  - _Estado_: n=4685 IC=+0.077 PNL=+1026.68€ — sin señal clara aún (umbral IC: min=None max=0.02)
  - _Datos_: n=4685 IC=+0.077 PNL=+1026.68€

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
  - _Estado_: n=1900 IC=+0.042 PNL=+152.67€ — sin señal clara aún (umbral IC: min=None max=-0.1)
  - _Datos_: n=1900 IC=+0.042 PNL=+152.67€

**〰️ H-CUSTOM-GBM-10H** — GBM a las 10h UTC — ¿blacklist necesario?
  - _Hipótesis_: IC=-0.175 n=14 PNL=-7.70€. Muy cercano al umbral n≥15 para bloquear. Si IC<-0.08 con n≥15, considerar añadir al blacklist (igual que se hizo con 09h).
  - _Umbral_: n≥15 y IC<-0.08
  - _Acción_: Si IC<-0.08 con n≥15 → añadir 10h a meta.gbm_blacklist_hours_auto en strategy_params.json
  - _Estado_: n=240 IC=-0.017 PNL=-5.04€ — sin señal clara aún (umbral IC: min=None max=-0.08)
  - _Datos_: n=240 IC=-0.017 PNL=-5.04€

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
  - _Estado_: SEÑAL POSITIVA en BTC (IC=+0.308 n=483) pero sin cruzar ≥2 pares más — sin otros pares con datos
  - _Datos_: n=483 IC=+0.308 PNL=+582.41€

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
  - _Estado_: SEÑAL POSITIVA confirmada: IC=+0.116 > 0.02 con n=1494 PNL=+600.03€
  - _Datos_: n=1494 IC=+0.116 PNL=+600.03€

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
  - _Estado_: n=56646 IC=+0.068 PNL=+7523.01€ — sin señal clara aún (umbral IC: min=None max=-0.05)
  - _Datos_: n=56646 IC=+0.068 PNL=+7523.01€

**⏳ H-CUSTOM-LATE-ENTRY-15MIN** — Entrada tardía en ventanas 15min (T_h<0.2) — el edge vive al final de la ventana
  - _Hipótesis_: Detectado 2026-07-02 sobre results.csv: GBM#15min con T_h<0.2 (≤12min restantes al predecir) IC=+0.279 n=61 PNL=+6.38€, vs entrada temprana (T_h≥0.2) IC=-0.024 n=123. Por buckets: T_h 0.15-0.2 (9-12min) IC=+0.353 n=34; T_h 0.08-0.15 (5-9min) IC=+0.217 n=23. Sin confound aparente: las 61 ops tardías están repartidas entre 5 pares, 19 horas distintas y 8 fechas. Mecanismo: con menos tiempo restante la varianza residual cae y el drift observado pesa más en el outcome, pero Polymarket sigue cotizando cerca de 50/50 — mismo mecanismo que el bot VyvanseWithMarijuana explota en ventanas de 5min (H-LATE-WINDOW-5MIN), aplicado a 15min donde hay menos competencia. Hoy las entradas tardías solo ocurren por accidente (mercado descubierto tarde); si confirma, hacerlas deliberadas.
  - _Umbral_: 120
  - _Acción_: Si confirma → segunda pasada deliberada en shadow_predict a mitad de ventana 15min (re-evaluar mercados ya vistos con T_h<0.2), y considerar variante live con la misma barra IC≥0.08 n≥40
  - _Estado_: 0/120 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**🔴 H-CUSTOM-BUYNO-LONGSHOT-15MIN** — BUY_NO longshot en 15min (py_mkt≥0.55) — comprar NO barato pierde
  - _Hipótesis_: Detectado 2026-07-02: GBM#15min BUY_NO con precio_yes_mercado≥0.55 (NO cotiza <0.45, es underdog) IC=-0.333 n=21 PNL=-9.03€, mientras BUY_NO en zona moneda py∈[0.45,0.55) IC=+0.162 n=167 PNL=+31.94€. Es el mismo favorite-longshot bias que documenta Jon-Becker, pero aplicado a nuestro lado NO: cuando el mercado ya cree que sube, comprar NO barato es apostar contra el favorito y pierde sistemáticamente. Complementa H-CUSTOM-LONGSHOT-BIAS (que mide el lado py<0.20 y va mal: IC=-0.133 n=16 — coherente con esta).
  - _Umbral_: n≥40 y IC<-0.10
  - _Acción_: Si confirma → filtro causal en shadow_predict: skip BUY_NO en #15min cuando py_mkt≥0.55 (equivale a exigir que NO sea favorito o moneda justa)
  - _Estado_: SEÑAL NEGATIVA confirmada: IC=-0.116 < -0.1 con n=955 PNL=+173.94€
  - _Datos_: n=955 IC=-0.116 PNL=+173.94€

**〰️ H-CUSTOM-XRP15-BUYNO-LIVE** — XRP#15min BUY_NO — candidato live nº2 (detrás de ETH#15min)
  - _Hipótesis_: Detectado 2026-07-02: XRP#15min BUY_NO IC=+0.257 n=35 PNL=+8.53€ (vs BUY_YES IC=-0.143 n=21 — mismo patrón direccional que ETH). Además el postmortem ya le descubrió patrón ganador propio: sigma_h<0.0125 → IC=+0.200 n=18. XRP es el único par además de ETH con IC positivo sostenido en 15min. Objetivo: segundo subtype live para diversificar — ETH#15min es hoy la única señal con dinero real y un solo subtype es fragilidad estructural (si su edge decae como pasó con BTC#15min, live se queda a cero).
  - _Umbral_: n≥50 y IC>+0.10 (barra live es n≥40 IC≥0.08; se exige margen porque el n=35 del descubrimiento está incluido)
  - _Acción_: Si confirma con n≥50 → proponer añadir XRP#15min a la operativa live (ya cumple estrategias_permitidas_live=UPDOWN_GBM; revisar liquidez del libro XRP antes)
  - _Estado_: n=5384 IC=+0.068 PNL=+633.63€ — sin señal clara aún (umbral IC: min=0.1 max=None)
  - _Datos_: n=5384 IC=+0.068 PNL=+633.63€

**〰️ H-CUSTOM-DAILY-BUYNO** — UPDOWN_GBM#daily BUY_NO — el sesgo anti-YES amplificado en ventanas diarias
  - _Hipótesis_: Detectado 2026-07-02: BUY_NO en ventanas daily va 7/8 (BTC 3/3, ETH 2/2, SOL 2/3), IC=+0.750 n=8 PNL=+11.64€ — el agregado daily completo (IC=+0.110 n=15, único subtipo-ventana de GBM en verde) lo sostiene íntegramente la pata BUY_NO. Mecanismo: extensión de H-CUSTOM-GBM-BUYYES-GLOBAL-MALO — el sesgo retail 'Up' debería ser MÁS fuerte en daily que en 15min (la apuesta optimista direccional de largo plazo es la apuesta retail típica), y en daily el drift damping del GBM importa menos. n mínimo, pero el prior direccional viene de n=507 del patrón global confirmado.
  - _Umbral_: n≥20 y IC>+0.10
  - _Acción_: Si confirma con n≥20 → subir apuesta_kelly del subtipo daily en shadow y trackear hacia barra live (n≥40); daily genera ~1 op/día/par — considerar añadir pares (XRP/DOGE/BNB) para acumular más rápido
  - _Estado_: n=237 IC=-0.090 PNL=+1.83€ — sin señal clara aún (umbral IC: min=0.1 max=None)
  - _Datos_: n=237 IC=-0.090 PNL=+1.83€

**〰️ H-CUSTOM-BTC15-TARDE** — BTC#15min en tarde UTC (hora>=16) — el bolsillo rentable dentro de un subtipo mediocre
  - _Hipótesis_: Detectado 2026-07-02 al analizar si BTC#15min es rescatable en vez de desactivarla: sobre los supervivientes a los filtros causales actuales, hora_utc>=16 da IC=+0.385 n=26 PNL=+4.16€, mientras el agregado del subtipo es IC=-0.044 n=159. Convergen 3 señales independientes: el patron ganador del postmortem (BUY_YES hora>17 IC=+0.125 n=22), H-KELLY-HORA (17h IC=+0.221 n=41 global) y este split. Ademas el tercio temporal reciente (30-jun a 2-jul, ya con filtros activos) esta en IC=+0.057 — el 'declive' de H-CUSTOM-BTC15-TENDENCIA mezclaba historia pre-filtros. CAVEAT: n=26 y encontrado explorando varios splits (riesgo de comparaciones multiples) — la convergencia con las otras 2 señales mitiga pero no elimina; exigir confirmacion forward.
  - _Umbral_: n>=50 y IC>+0.10 en forward
  - _Acción_: Si confirma con n>=50 → candidato live acotado a horas 16-23 UTC (la ventana 15:00-21:30 Madrid ya cubre 14-19:30 UTC, encaja); si ademas H-KELLY-HORA confirma → boost conjunto
  - _Estado_: n=1521 IC=+0.094 PNL=+351.78€ — sin señal clara aún (umbral IC: min=0.1 max=None)
  - _Datos_: n=1521 IC=+0.094 PNL=+351.78€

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
  - _Estado_: n=53266 IC=-0.136 PNL=+3710.85€ — sin señal clara aún (umbral IC: min=0.08 max=None)
  - _Datos_: n=53266 IC=-0.136 PNL=+3710.85€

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
  - _Estado_: n=5888 IC=+0.137 PNL=+4191.36€ — sin señal clara aún (umbral IC: min=None max=0.03)
  - _Datos_: n=5888 IC=+0.137 PNL=+4191.36€

**⏳ H-CUSTOM-BUYYES15-SOLO-TARDIO** — UPDOWN_GBM BUY_YES #15min solo tardío (T_h<0.2) — gate forward hacia live
  - _Hipótesis_: Implementado 2026-07-06 (BUY_YES_15M_TH_MAX=0.2 en shadow_predict): BUY_YES #15min solo se permite en zona tardía. Motivo medido: temprana IC=-0.062 n=404 PNL=-46.2€ vs tardía IC=+0.123 n=51 — el sesgo retail 'Up' infla el YES al inicio de la ventana y se disuelve cerca del cierre (mismo mecanismo que GBM_LATE_15M BUY_YES +0.119 n=672, y coherente con H-CUSTOM-GBM-BUYYES-GLOBAL-MALO y H-CUSTOM-LATE-ENTRY-15MIN). El skip temprano deja el mercado sin predecir y el loop lo re-evalúa → la entrada tardía es deliberada, no accidental. CAVEAT: el n=51 tardío es retrospectivo y multi-par; esta hipótesis mide el FORWARD post-implementación con la barra live (n≥40 IC≥0.08). No proponer live sin además comprobar solapamiento con GBM_LATE_15M (misma ventana/mercados → correlación, techo 2 posiciones misma dirección).
  - _Umbral_: 40
  - _Acción_: Si confirma forward con n≥40 IC≥0.08 → discutir whitelist live SOLO si aporta algo que GBM_LATE_15M no cubre (franja T_h u ocasiones distintas); si IC<0 con n≥40 → cerrar BUY_YES #15min por completo (culmina H-CUSTOM-BUYYES-15MIN-POSTFILTRO).
  - _Estado_: 0/40 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**〰️ H-CUSTOM-GBM-04H-ASIA** — UPDOWN_GBM 04h-05h UTC — media sesión asiática, ¿mejor franja nocturna?
  - _Hipótesis_: Detectado 2026-07-06 al evaluar si la apertura china (01:30 UTC) merece ventana: la apertura en sí es NEGATIVA (01h IC=0.000, 02h IC=-0.066 — mismo mecanismo que los opens US 9/10/18h: flujo informado rompe el GBM), pero la media sesión asiática 04h-05h UTC es la mejor franja nocturna sin ventana: UPDOWN_GBM+GBM_LATE 04h IC=+0.112 n=96, 05h IC=+0.067 n=125, +63€. Mecanismo: mercado tranquilo, sigma baja — coherente con el patrón causal sigma_h<0.0084→IC=+0.125 confirmado el mismo día. CAVEATS: (1) mejor-de-9-horas mirado a posteriori — sesgo de selección, por eso barra n≥40 forward; (2) el shadow no mide fill-ability y a las 04h UTC los libros pueden estar vacíos — medir profundidad con libro_snapshots (motivo fuera_ventana, 24/7) antes de proponer ventana live 06:00-07:00 Madrid. Ver gemela H-CUSTOM-LATE-04H-ASIA. BASELINE 2026-07-06: n=62 IC=-0.016 — en UPDOWN_GBM la franja es PLANA (el edge agregado que motivó la hipótesis era de GBM_LATE); umbral_n=102 para que la evaluación sea forward (+40 sobre baseline).
  - _Umbral_: n≥102 (baseline 62 + 40 forward) y IC>+0.08
  - _Acción_: Si confirma IC≥0.08 n≥40 forward Y la profundidad de libro a 04-05h es viable → proponer a Javi ventana live 06:00-07:00 Madrid (decisión suya, dinero real). Si IC<0 con n≥40 → archivar y no volver a mirar horas sueltas sin mecanismo.
  - _Estado_: n=14277 IC=+0.057 PNL=+1263.64€ — sin señal clara aún (umbral IC: min=0.08 max=None)
  - _Datos_: n=14277 IC=+0.057 PNL=+1263.64€

**🟡 H-CUSTOM-LATE-04H-ASIA** — GBM_LATE_15M 04h-05h UTC — media sesión asiática (gemela de GBM-04H-ASIA)
  - _Hipótesis_: Gemela de H-CUSTOM-GBM-04H-ASIA para la estrategia live principal (GBM_LATE_15M). El tracker no soporta dos strategy_prefix en un filtro — mismas horas, misma barra, misma acción. Se evalúan por separado y solo se propone ventana si AMBAS confirman o la que confirme tiene n≥40 propio. BASELINE 2026-07-06: n=112 IC=+0.123 PNL=+40.09€ — retrospectivo ya positivo, pero es el mismo dato que generó la hipótesis (sesgo de selección). umbral_n=152 exige 40 resoluciones forward antes de confirmar. El edge 04-05h es de GBM_LATE, no de UPDOWN_GBM (ver gemela: plana).
  - _Umbral_: n≥152 (baseline 112 + 40 forward) y IC>+0.08
  - _Acción_: Ver H-CUSTOM-GBM-04H-ASIA — misma decisión conjunta.
  - _Estado_: SEÑAL POSITIVA confirmada: IC=+0.104 > 0.08 con n=5963 PNL=+3439.45€
  - _Datos_: n=5963 IC=+0.104 PNL=+3439.45€

**⏳ H-CUSTOM-UPDOWNGBM-BTC15-TARDIO** — UPDOWN_GBM BTC#15min BUY_YES tardío (T_h<0.2) — lane nueva, no cubierta por GBM_LATE_15M
  - _Hipótesis_: Detectado 2026-07-09 al recalcular el checklist del item 13 (el análisis previo de esa misma sesión, n=510 IC=-0.0195, estaba mal filtrado — mezclaba entrada temprana+tardía; el filtro T_h<0.2 real da n=120 IC=+0.164 agregado, coincidiendo con H-CUSTOM-BUYYES15-SOLO-TARDIO). Aislando BTC: n=49 IC=+0.225 hit 73.5% PNL=+16.68€. BTC no está en pares_permitidos_live en ninguna tupla hoy (GBM_LATE_15M live es solo SOL/XRP/ETH BUY_YES), así que no hay riesgo de duplicar posición real. Comprobado solapamiento con GBM_LATE_15M (misma ventana/mercado): de los 49, 23 son mercados donde GBM_LATE_15M no dispara nada (IC=+0.260 ahí, el edge no depende de colarse en mercados ya cubiertos) y 26 solapan con un BTC BUY_YES de GBM_LATE_15M que existe en shadow pero no está whitelisted (IC=+0.179 en ese subconjunto). CAVEAT: n=49 es un recorte por-par posterior al hallazgo agregado (multiple comparisons) — por eso el umbral aquí es más exigente que el estándar (n≥80, no 40). CAVEAT 2: cero datos de fill-ability — libro_snapshots solo captura tuplas ya en pares_permitidos_live, y esta nunca lo estuvo (12 filas UPDOWN_GBM en todo el histórico, ninguna BTC#15min#BUY_YES). No proponer whitelist sin eso, ver tarea de instrumentación en dev.
  - _Umbral_: 80
  - _Acción_: Si confirma con n≥80 IC≥0.08 Y hay datos de fill-ability viables (pendiente instrumentar) → proponer a Javi añadir UPDOWN_GBM#BTC#15min#BUY_YES a pares_permitidos_live con stake mínimo (dinero real, decisión suya). Si IC cae <0.05 con n≥80 → archivar, era ruido del recorte por-par.
  - _Estado_: 0/80 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**🔴 H-CUSTOM-GBMLATE-PYBAJO-LONGSHOT** — GBM_LATE_15M BUY_YES con prob_yes_modelo<0.53 — mismo sesgo favorito-longshot que el resto del sistema. IMPLEMENTADO 21-Jul
  - _Hipótesis_: Detectado 2026-07-09 buscando por qué correlacionan las pérdidas en la misma ventana (no se encontró causa cruzada limpia — ver H-CUSTOM-GBMLATE-ANCHURA-MERCADO — pero apareció esto por otra vía). Deciles de prob_yes_modelo en GBM_LATE_15M BUY_YES (n=1257, 4 pares): relación MONÓTONA fuerte (decil1 hit 28.8% IC=-0.209 → decil10 hit 81.0% IC=+0.305), el modelo SÍ está bien calibrado en general. Pero por debajo de ≈0.53 el signo es negativo y consistente en los 4 pares (BTC IC=-0.185, ETH -0.171, SOL -0.153, XRP -0.015), n=249, PNL=-32.89€, y EMPEORANDO con el tiempo (1ª mitad IC=-0.095, 2ª mitad IC=-0.209) — no es un efecto que se esté corrigiendo solo. Comprobado el mecanismo: precio_yes_mercado medio en esta zona es 0.35 (min 0.105), el 76% por debajo de 0.45 — es comprar un YES que el propio mercado ya trata de longshot, y GBM_LATE dispara solo porque su estimación (aun siendo <0.53) queda por encima del precio aún más barato del mercado (edge técnico +0.10 de media). Es el MISMO sesgo favorito-longshot que el sistema ya filtra en otros sitios (H-CUSTOM-BUYNO-LONGSHOT-15MIN, PY_MKT_MAX_BUY_NO_ETH15). CAVEAT histórico (ya resuelto, ver ACTUALIZACIÓN 21-Jul): en LIVE (dinero real) la misma zona daba +14.03€ en n=27 — no confirmaba el signo negativo. Cruzado con H-CUSTOM-GBMLATE-ANCHURA-MERCADO (n=802, 05-09jul): esta señal (prob_yes_modelo) es la DOMINANTE — con conviccion sana (>=0.53) la anchura baja no hunde el resultado (sigue en +41.81€); con conviccion baja Y anchura baja juntas es la peor celda (n=86, hit 24.4%, IC=-0.250, PNL=-29.63€); con solo conviccion baja (anchura ok) ya es negativo por sí solo (n=37, IC=-0.090). Tratar como filtro PRIMARIO, la anchura como agravante secundario. ACTUALIZACIÓN 21-Jul (gate cruzado 11-Jul por vigia_pybajo.py, n=290 IC=-0.154; refrescado hoy n=520 IC=-0.190 PNL=-82.41€, reforzado no diluido): filtro IMPLEMENTADO en shadow_predict.py::main() (GBM_LATE_PYBAJO_LONGSHOT_MIN=0.53, aprobado Javi), tras /code-review que exigió el test de permutación que faltaba. Test corrido (analisis_shuffle_pybajo_longshot_21jul.py, reusa sp._shuffle_pvalue): zona baja n=524 hit=30.7% IC=-0.1920 PNL=-87.63€, shuffle p=0.0000/20000 (cola baja) — sobrevive holgadamente, NO es ruido de partición. Split temporal 1ª/2ª mitad ambas negativas y empeorando (-0.159→-0.223), consistente. El caveat live QUEDA RESUELTO: recalculado con metodología del shuffle sobre n=21 trades reales en la zona (join trades.csv↔predictions por market_id), IC=-0.0217, shuffle p=0.4944 — el antiguo +14.03€/n=27 era ruido de muestra pequeña, no una señal real contraria; no hay contradicción entre shadow y live, solo falta de potencia estadística en live. Vigilar forward n del bucket filtrado (ahora congelado, no seguirá creciendo salvo que se reactive) por si el mecanismo cambia.
  - _Umbral_: n≥289 (baseline 249 + 40 forward) e IC<-0.10 en las 4 monedas conjuntas para confirmar — CUMPLIDO, ver ACTUALIZACIÓN 21-Jul
  - _Acción_: IMPLEMENTADO 21-Jul: filtro causal decision==BUY_YES + prob_yes_modelo<0.53 → skip en GBM_LATE_15M, activo en shadow_predict.py (afecta a GBM_LATE_15M#ETH#15min#BUY_YES, live hoy). Validado con shuffle test (p=0.0000, n=524) tras el gap de rigor detectado en /code-review — ya no queda ninguna condición pendiente para archivar.
  - _Estado_: SEÑAL NEGATIVA confirmada: IC=-0.214 < -0.1 con n=6017 PNL=-417.11€
  - _Datos_: n=6017 IC=-0.214 PNL=-417.11€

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
  - _Estado_: n=143 IC=+0.072 PNL=+22.14€ — sin señal clara aún (umbral IC: min=0.08 max=None)
  - _Datos_: n=143 IC=+0.072 PNL=+22.14€

**🔶 H-CUSTOM-LEADLAG-XRP-BUYNO** — LEADLAG_BTC_XRP_15M -- la señal se concentra en BUY_NO, BUY_YES está plano
  - _Hipótesis_: 12-Jul: revisando dead/tracking ideas por petición Javi. El tracker agregado (activa=True, ic_bayes=+0.1154 n=63) ya cruza el umbral histórico de gate n>=40 IC>=0.08, pero mezclaba direcciones. Desagregado: BUY_NO hit=71.9% n=32 z=+2.47 (fuerte); BUY_YES hit=51.6% n=31 z=+0.18 (plano, sin señal). Coherente con el hallazgo offline previo (idea_leadlag_btc_xrp_revive_parcial: BTC-momentum-fills predice BTC->XRP estable en split-half, mecanismo distinto del spot-drift ya refutado). No confirmado a nivel BH-FDR (K=223, z individual no llega a 2.677), pero es la única sub-hipotesis de LEADLAG con dirección consistente con el hallazgo offline. Shadow puro, LEADLAG no esta en pares_permitidos_live ni candidatos_evaluacion_live -- cero riesgo, cero dato de fill-ability todavia.
  - _Umbral_: n>=40 y IC>0.08 (en BUY_NO especificamente, no agregado)
  - _Acción_: Si BUY_NO confirma n>=40 IC>=0.08 sostenido -> considerar instrumentar fill-ability (candidatos_evaluacion_live) antes de cualquier propuesta de whitelist, dado el patron ya conocido de selección adversa en BUY_NO
  - _Estado_: SEÑAL POSITIVA en XRP (IC=+0.097 n=2825) pero sin cruzar ≥2 pares más — sin otros pares con datos
  - _Datos_: n=2825 IC=+0.097 PNL=+552.71€

**⏳ H-CUSTOM-ETH15-BUYNO-TARDIO** — UPDOWN_GBM ETH#15min BUY_NO tardío (T_h<0.2) -- edge fuerte no capturado por el aprendizaje causal automático
  - _Hipótesis_: 12-Jul: desagregando por (activo, dirección) la hipótesis agregada H-CUSTOM-LATE-ENTRY-15MIN (T_h<0.2, sin filtro de dirección, n=261 ic+0.173 agregado). Split por dirección: BTC BUY_YES n=81 ic=+0.235 z=+4.33 (fuerte, coincide con el mecanismo ya conocido/implementado en GBM_LATE_15M#BTC BUY_YES); BTC BUY_NO n=12 z=+0.58 (débil, n insuficiente). ETH BUY_YES n=102 ic=+0.144 z=+2.97 (fuerte); **ETH BUY_NO n=38 ic=+0.250 z=+3.24 -- tan fuerte como el BUY_YES, y NUNCA se había mirado por separado**. Verificado contra strategy_params.json: UPDOWN_GBM#ETH#15min tiene ic_BUY_NO agregado=+0.038 (n=249, sin filtro T_h) -- el aprendizaje causal automático (FEATURE_RULES) no ha encontrado todavía este corte T_h<0.2 específico pese a tener la feature T_h en su base. UPDOWN_GBM no está en pares_permitidos_live en ninguna tupla BUY_NO -- shadow puro, cero riesgo. Casi cruza el gate estándar (n=38 de 40).
  - _Umbral_: 40
  - _Acción_: Si confirma con n>=40 (2 resoluciones más) -> vigilar si el postmortem automático lo descubre solo vía FEATURE_RULES; si no, considerar patrón manual. Dado que BUY_NO ya tiene selección adversa conocida en otras estrategias (GBM_LATE_15M), NO proponer para whitelist sin antes medir fill-ability (candidatos_evaluacion_live) -- mismo patrón de cautela que el resto de hallazgos BUY_NO de esta sesión.
  - _Estado_: 0/40 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**🔶 H-CUSTOM-WEEKLY-SOL-BUYNO-PRECIO-ALTO** — WEEKLY_PRICE SOL BUY_NO -- edge fuerte concentrado en precio alto (py>=0.45), posible pero sin fill-ability medida
  - _Hipótesis_: 06-Ago: hallazgo al minar gate_bucket_propio.json tras extender su cobertura a TODA estrategia en shadow (antes WEEKLY_PRICE era invisible para este mecanismo -- su formato de 3 segmentos, sin marco, no lo soportaba el parseo original). WEEKLY_PRICE#SOL#BUY_NO ya tenia IC agregado fuerte (ic_bayes=0.3605 global, ic_BUY_NO=0.4159 n=224, strategy_params.json) pero JAMAS se habia desagregado por precio. Al hacerlo: el edge NO es uniforme -- buckets bajos [0.20,0.25)/[0.40,0.45) dan pnl/trade positivo pero modesto (+0.459/+0.445, marcados malo_confirmado por quedar muy por debajo del resto, shuffle p=0.000/0.001) mientras [0.45,0.50) (n=133, el bucket mas grande) da pnl/trade +1.249 y [0.50,0.55) (n=19, gate riguroso completo: shuffle p=0.000, split-half consistente ambas mitades) da +1.878, veredicto bueno_confirmado. CAVEAT SERIO -- bucket 0.45 (n=133, el de mas peso) NO pasa split-half: primera mitad diff=-0.006 (nula), segunda mitad diff=+1.123 -- el edge podria ser reciente/emergente, no necesariamente estructural, sin mas n no se puede afirmar que sea estable. CAVEAT MAS SERIO -- WEEKLY_PRICE NUNCA ha estado en pares_permitidos_live ni ha pasado por el camino de ejecucion real: las 429 filas en libro_snapshots.csv son TODAS motivo=candidato_evaluacion (solo observacion de libro), CERO intentos de fill real -- fill-ability completamente desconocida. Antes de proponer cualquier promocion hace falta (1) que bucket 0.45 pase split-half con mas n, (2) medir fill-ability real (requiere activarlo primero solo como observador de ejecucion, sin dinero), (3) cruzar contra ballenas (no aplica directo -- mercados semanales de precio, no UP/DOWN, el timing de ballenas de corto plazo no es la fuente natural aqui).
  - _Umbral_: bucket [0.45,0.55) con n>=200 y split-half consistente en ambas mitades antes de considerar promocion
  - _Acción_: Vigilar crecimiento de gate_bucket_propio.json (cron diario) para este par exacto. Si bucket 0.45 pasa split-half con mas n, siguiente paso es medir fill-ability real (instrumentar solo observacion de libro, cero riesgo) antes de cualquier propuesta de whitelist.
  - _Estado_: SEÑAL POSITIVA en SOL (IC=+0.409 n=704) pero sin cruzar ≥2 pares más — sin otros pares con datos
  - _Datos_: n=704 IC=+0.409 PNL=+1021.79€

**〰️ H-CUSTOM-FAVALTACONV-BNB5M-PAYOUT-NEGATIVO** — ALERTA -- FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB#5min#BUY_YES pierde dinero en TODOS los buckets de precio pese a IC positivo
  - _Hipótesis_: 06-Ago: hallazgo al barrer gate_bucket_propio.json completo tras la extension de hoy. strategy_params.json muestra ic_bayes=+0.158 (n=1448, activa=True) -- a primera vista parece una candidata razonable. Desagregado por precio (gate_bucket_propio.json): pnl/trade NEGATIVO en 5 de 6 buckets (0.70:-0.071 bueno_confirmado[relativo, sigue siendo negativo]/0.75:-0.212 malo_confirmado/0.80:-0.263/0.85:-0.506 malo_confirmado/0.90:-0.090), solo 0.95 (n=6, ruido) da +0.025. pnl/trade ponderado por n en TODO el rango = -0.132EUR/trade sobre n=1447. Mismo patron payout-asimetrico ya conocido en el proyecto (hit-rate alto, breakeven=precio de entrada, entra caro 0.70-0.95 -> paga poco cuando gana, pierde el stake completo cuando falla). IC positivo mide correlacion/direccion, NO mide si el payout deja margen -- exactamente el gap que motivo kelly_precio_gate.py en su dia. Esta hipotesis es una ALERTA, no una oportunidad: documentar para que nadie proponga esta tupla a whitelist guiandose solo por el ic_bayes agregado.
  - _Umbral_: NO promocionar sin resolver el payout asimetrico -- ningun n adicional lo arregla si el mecanismo de precio de entrada no cambia
  - _Acción_: Bloqueo informativo -- si alguna sesion futura propone FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB#5min#BUY_YES para pares_permitidos_live, releer esta nota antes de aprobar. No requiere accion de codigo, es memoria del hallazgo.
  - _Estado_: n=22993 IC=+0.174 PNL=-2765.68€ — sin señal clara aún (umbral IC: min=999 max=None)
  - _Datos_: n=22993 IC=+0.174 PNL=-2765.68€

**🟡 H-CUSTOM-GBMLATE15M-SOL-RESCATE-PRECIO** — GBM_LATE_15M#SOL#15min#BUY_YES (pausada 05-Ago) -- posible rescate con filtro py en [0.45,0.55)
  - _Hipótesis_: 06-Ago: hallazgo al barrer gate_bucket_propio.json. GBM_LATE_15M#SOL#15min#BUY_YES fue PAUSADA el 05-Ago por veto sigma_ewma_delta_pct (ver project_veto_sigma_ewma_gbmlate_05ago). Desagregando por precio: bucket [0.50,0.55) tiene n=411, pnl/trade +0.498, gate riguroso COMPLETO (bueno_confirmado, split-half consistente ambas mitades [0.305,0.273]). El bucket vecino [0.45,0.50) (n=356, sin_concluir todavia) tambien da pnl positivo +0.323. Juntos (0.45-0.55) suman n=767, la mayoria del volumen de la tupla. En cambio [0.20,0.25) (n=20) da pnl=-0.866, malo_confirmado -- el problema parece concentrado en precio bajo, no en toda la tupla. HIPOTESIS: restringir la reactivacion a un filtro de precio py en [0.45,0.55) en vez de mantener la pausa total podria rescatar la mayor parte del edge sin el drenaje que motivo la pausa -- pero el veto sigma_ewma que causo la pausa es una dimension DISTINTA (volatilidad reciente, no precio), asi que ambos filtros podrian ser complementarios, no sustitutos. NO proponer reactivacion sin cruzar este hallazgo con el analisis original de sigma_ewma que motivo la pausa. ACTUALIZADO 06-Ago mismo dia, cruce con sigma_ewma pedido por Javi: filtros COMPLEMENTARIOS confirmado, no redundantes. 4 grupos (n con sigma_ewma disponible, n=1169 total, 767 filtrado a py[0.45,0.55)): solo_precio n=348 hit=59.8% pnl=+0.266; solo_sigma n=41 hit=63.4% pnl=+0.322; AMBOS n=92 hit=75.0% pnl=+0.755 (shuffle p=0.0014, split-half CONSISTENTE ambas mitades +0.511/+0.632); ninguno n=226 hit=42.5% pnl=+0.033 (casi breakeven). El filtro combinado casi TRIPLICA el pnl/trade del filtro de precio solo y confirma con rigor completo -- el edge real de esta tupla esta concentrado en la interseccion de ambos filtros, no en cualquiera de los dos por separado. Sigue pendiente medir fill-ability real antes de proponer reactivacion (mismo caveat que siempre).
  - _Umbral_: YA CONFIRMADO con rigor (shuffle p=0.0014, split-half OK, n=92) -- falta fill-ability real antes de proponer reactivacion
  - _Acción_: Investigacion pendiente: cruzar bucket de precio con el estado de sigma_ewma_delta_pct en las mismas filas. Si son independientes, un filtro combinado (precio Y sigma_ewma) podria ser mas preciso que cualquiera de los dos solo.
  - _Estado_: SEÑAL POSITIVA confirmada: IC=+0.225 > 0.1 con n=383 PNL=+261.36€
  - _Datos_: n=383 IC=+0.225 PNL=+261.36€
