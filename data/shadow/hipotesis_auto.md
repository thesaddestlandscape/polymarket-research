# Hipótesis automáticas — 2026-12-04 00:51 UTC
_Generado por shadow_postmortem.py sobre 1593213 resoluciones (PNL=+230639.47€)_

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
- **PATRÓN** `py_entrada` > `0.68` → IC=+0.207 (n=32851)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.68 (IC base=+0.101)

- **PATRÓN** `libro_liquidez` > `7396.9658` → IC=+0.145 (n=2677)

  - _Acción_: Kelly boost +0.73€ cuando `libro_liquidez` > 7396.9658 (IC base=+0.101)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.128 (n=29716)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.64€ cuando `hora_utc` > 17.0 (IC base=+0.124)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.127 (n=35909)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.63€ cuando `hora_utc` < 7.0 (IC base=+0.124)

- **PATRÓN** `py_entrada` < `0.35` → IC=+0.224 (n=26659)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.35 (IC base=+0.124)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.134 (n=9337)

  - _Acción_: Kelly boost +0.67€ cuando `libro_spread` < 0.01 (IC base=+0.124)

### FAVORITO_CONFIRMADO#BTC#15min
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.175 (n=2290)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.88€ cuando `hora_utc` > 5.0 (IC base=+0.168)

- **PATRÓN** `py_entrada` > `0.755` → IC=+0.358 (n=751)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.755 (IC base=+0.168)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.171 (n=2794)

  - _Acción_: Kelly boost +0.86€ cuando `libro_spread` < 0.01 (IC base=+0.168)

- **PATRÓN** `libro_liquidez` > `16105.2516` → IC=+0.180 (n=727)

  - _Acción_: Kelly boost +0.90€ cuando `libro_liquidez` > 16105.2516 (IC base=+0.168)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.182 (n=2004)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 7.0 (IC base=+0.175)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.177 (n=2240)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.89€ cuando `hora_utc` < 17.0 (IC base=+0.175)

- **PATRÓN** `py_entrada` < `0.265` → IC=+0.328 (n=764)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.265 (IC base=+0.175)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.177 (n=2863)

  - _Acción_: Kelly boost +0.89€ cuando `libro_spread` < 0.01 (IC base=+0.175)

- **PATRÓN** `libro_liquidez` > `15892.8673` → IC=+0.182 (n=740)

  - _Acción_: Kelly boost +0.91€ cuando `libro_liquidez` > 15892.8673 (IC base=+0.175)

### FAVORITO_CONFIRMADO#BTC#60min
- **FILTRO** `py_entrada` < `0.55` → IC=-0.337 (n=96)

  - _Acción_: SKIP cuando `py_entrada` < 0.55
  - _Potencial_: sin este filtro IC_bueno=+0.088 (n=2617)

- **PATRÓN** `py_entrada` > `0.62` → IC=+0.175 (n=685)

  - _Acción_: Kelly boost +0.88€ cuando `py_entrada` > 0.62 (IC base=+0.073)

- **PATRÓN** `libro_liquidez` > `6809.0484` → IC=+0.131 (n=166)

  - _Acción_: Kelly boost +0.65€ cuando `libro_liquidez` > 6809.0484 (IC base=+0.073)

- **PATRÓN** `py_entrada` < `0.45` → IC=+0.124 (n=2400)

  - _Acción_: Kelly boost +0.62€ cuando `py_entrada` < 0.45 (IC base=+0.090)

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

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.198 (n=2936)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.99€ cuando `hora_utc` > 7.0 (IC base=+0.189)

- **PATRÓN** `py_entrada` < `0.28` → IC=+0.329 (n=1064)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.28 (IC base=+0.189)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.194 (n=3375)

  - _Acción_: Kelly boost +0.97€ cuando `libro_spread` < 0.01 (IC base=+0.189)

### FAVORITO_CONFIRMADO#ETH#60min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.134 (n=522)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.67€ cuando `hora_utc` > 18.0 (IC base=+0.131)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.135 (n=1390)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.68€ cuando `hora_utc` < 15.0 (IC base=+0.131)

- **PATRÓN** `py_entrada` > `0.65` → IC=+0.242 (n=718)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.65 (IC base=+0.131)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.140 (n=1253)

  - _Acción_: Kelly boost +0.70€ cuando `libro_spread` < 0.01 (IC base=+0.131)

- **PATRÓN** `libro_liquidez` > `2032.2957` → IC=+0.133 (n=1042)

  - _Acción_: Kelly boost +0.67€ cuando `libro_liquidez` > 2032.2957 (IC base=+0.131)

- **PATRÓN** `libro_liquidez` > `4398.6513` → IC=+0.150 (n=158)

  - _Acción_: Kelly boost +0.75€ cuando `libro_liquidez` > 4398.6513 (IC base=+0.079)

### FAVORITO_CONFIRMADO#SOL#15min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.244 (n=1023)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.225)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.227 (n=2086)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 12.0 (IC base=+0.225)

- **PATRÓN** `py_entrada` > `0.83` → IC=+0.421 (n=1425)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.83 (IC base=+0.225)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.141 (n=1546)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.71€ cuando `hora_utc` > 7.0 (IC base=+0.141)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.151 (n=785)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.75€ cuando `hora_utc` < 7.0 (IC base=+0.141)

- **PATRÓN** `py_entrada` < `0.315` → IC=+0.295 (n=558)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.315 (IC base=+0.141)

### FAVORITO_CONFIRMADO#SOL#60min
- **FILTRO** `py_entrada` < `0.552` → IC=-0.274 (n=175)

  - _Acción_: SKIP cuando `py_entrada` < 0.552
  - _Potencial_: sin este filtro IC_bueno=+0.175 (n=527)

- **PATRÓN** `py_entrada` > `0.552` → IC=+0.175 (n=527)

  - _Acción_: Kelly boost +0.87€ cuando `py_entrada` > 0.552 (IC base=+0.062)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.145 (n=603)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.72€ cuando `hora_utc` > 17.0 (IC base=+0.125)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.135 (n=1157)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.68€ cuando `hora_utc` < 12.0 (IC base=+0.125)

- **PATRÓN** `py_entrada` < `0.325` → IC=+0.259 (n=545)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.325 (IC base=+0.125)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION
- **FILTRO** `hora_utc` > `10.0` → IC=-0.295 (n=76)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 10.0
  - _Potencial_: sin este filtro IC_bueno=-0.239 (n=159)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.194 (n=28153)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.97€ cuando `hora_utc` > 6.0 (IC base=+0.189)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.189 (n=25045)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.95€ cuando `hora_utc` < 15.0 (IC base=+0.189)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.215 (n=9475)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.189)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.336 (n=363)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.189)

- **PATRÓN** `libro_liquidez` > `5024.6381` → IC=+0.335 (n=258)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 5024.6381 (IC base=+0.189)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BNB#15min
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.159 (n=6783)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.79€ cuando `hora_utc` > 5.0 (IC base=+0.154)

- **PATRÓN** `py_entrada` < `0.75` → IC=+0.170 (n=6744)

  - _Acción_: Kelly boost +0.85€ cuando `py_entrada` < 0.75 (IC base=+0.154)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BTC#15min
- **FILTRO** `hora_utc` > `11.0` → IC=-0.380 (n=23)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 11.0
  - _Potencial_: sin este filtro IC_bueno=-0.247 (n=89)

- **FILTRO** `py_entrada` > `0.805` → IC=-0.417 (n=22)

  - _Acción_: SKIP cuando `py_entrada` > 0.805
  - _Potencial_: sin este filtro IC_bueno=-0.239 (n=90)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.205 (n=4314)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.201)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.204 (n=2871)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.201)

- **PATRÓN** `py_entrada` > `0.72` → IC=+0.242 (n=2002)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.72 (IC base=+0.201)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#DOGE#15min
- **PATRÓN** `hora_utc` > `6.0` → IC=+0.179 (n=6243)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.89€ cuando `hora_utc` > 6.0 (IC base=+0.171)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.171 (n=5564)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.86€ cuando `hora_utc` < 15.0 (IC base=+0.171)

- **PATRÓN** `py_entrada` < `0.73` → IC=+0.173 (n=6721)

  - _Acción_: Kelly boost +0.87€ cuando `py_entrada` < 0.73 (IC base=+0.171)

- **PATRÓN** `py_entrada` > `0.71` → IC=+0.180 (n=5185)

  - _Acción_: Kelly boost +0.90€ cuando `py_entrada` > 0.71 (IC base=+0.171)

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
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.184 (n=6420)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.92€ cuando `hora_utc` > 5.0 (IC base=+0.182)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.186 (n=4075)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.93€ cuando `hora_utc` < 11.0 (IC base=+0.182)

- **PATRÓN** `py_entrada` > `0.73` → IC=+0.197 (n=2038)

  - _Acción_: Kelly boost +0.99€ cuando `py_entrada` > 0.73 (IC base=+0.182)

### FAVORITO_CONFIRMADO_15MIN_EXTREMO
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.430 (n=1108)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.425)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.426 (n=1102)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 17.0 (IC base=+0.425)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.439 (n=1112)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.425)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.431 (n=1166)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.425)

- **PATRÓN** `libro_liquidez` > `14062.3523` → IC=+0.453 (n=358)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 14062.3523 (IC base=+0.425)

### FAVORITO_CONFIRMADO_15MIN_EXTREMO#BTC#15min
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.439 (n=488)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.439)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.448 (n=323)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.439)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.451 (n=509)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.439)

- **PATRÓN** `libro_liquidez` > `15243.1529` → IC=+0.449 (n=309)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 15243.1529 (IC base=+0.439)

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
- **PATRÓN** `hora_utc` > `7.0` → IC=+0.417 (n=190)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 7.0 (IC base=+0.405)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.403 (n=184)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.405)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.422 (n=190)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.405)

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

- **PATRÓN** `hora_utc` > `18.0` → IC=+0.208 (n=33435)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.199)

- **PATRÓN** `py_entrada` > `0.75` → IC=+0.236 (n=37875)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.75 (IC base=+0.199)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB#5min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.181 (n=5842)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.90€ cuando `hora_utc` > 18.0 (IC base=+0.173)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.174 (n=12478)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.87€ cuando `hora_utc` < 12.0 (IC base=+0.173)

- **PATRÓN** `py_entrada` > `0.71` → IC=+0.182 (n=18091)

  - _Acción_: Kelly boost +0.91€ cuando `py_entrada` > 0.71 (IC base=+0.173)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BTC#5min
- **PATRÓN** `hora_utc` > `6.0` → IC=+0.226 (n=16202)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.223)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.277 (n=6709)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.223)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#DOGE#5min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.196 (n=5724)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.98€ cuando `hora_utc` > 18.0 (IC base=+0.180)

- **PATRÓN** `py_entrada` > `0.72` → IC=+0.196 (n=13652)

  - _Acción_: Kelly boost +0.98€ cuando `py_entrada` > 0.72 (IC base=+0.180)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#ETH#5min
- **FILTRO** `py_entrada` < `0.855` → IC=-0.357 (n=19)

  - _Acción_: SKIP cuando `py_entrada` < 0.855
  - _Potencial_: sin este filtro IC_bueno=-0.167 (n=7)

- **PATRÓN** `hora_utc` > `18.0` → IC=+0.227 (n=5453)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.218)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.223 (n=6243)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.218)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.258 (n=6545)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.218)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#SOL#5min
- **FILTRO** `py_entrada` < `0.775` → IC=-0.206 (n=15)

  - _Acción_: SKIP cuando `py_entrada` < 0.775
  - _Potencial_: sin este filtro IC_bueno=-0.167 (n=10)

- **FILTRO** `libro_liquidez` < `3197.0694` → IC=-0.278 (n=16)

  - _Acción_: SKIP cuando `libro_liquidez` < 3197.0694
  - _Potencial_: sin este filtro IC_bueno=-0.045 (n=9)

- **PATRÓN** `hora_utc` > `18.0` → IC=+0.217 (n=5503)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.205)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.252 (n=6839)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.205)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#XRP#5min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.202 (n=5562)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.195)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.199 (n=6464)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.195)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.237 (n=7922)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.195)

### FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA
- **PATRÓN** `py_entrada` < `0.38` → IC=+0.196 (n=13880)

  - _Acción_: Kelly boost +0.98€ cuando `py_entrada` < 0.38 (IC base=+0.118)

- **PATRÓN** `restante_min` > `4.96` → IC=+0.140 (n=15444)

  - _Acción_: Kelly boost +0.70€ cuando `restante_min` > 4.96 (IC base=+0.118)

- **PATRÓN** `lag_apertura_s` < `3.3` → IC=+0.141 (n=17194)

  - _Acción_: Kelly boost +0.70€ cuando `lag_apertura_s` < 3.3 (IC base=+0.118)

### FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#DOGE#5min
- **PATRÓN** `py_entrada` < `0.38` → IC=+0.196 (n=6725)

  - _Acción_: Kelly boost +0.98€ cuando `py_entrada` < 0.38 (IC base=+0.119)

- **PATRÓN** `restante_min` > `4.96` → IC=+0.145 (n=7054)

  - _Acción_: Kelly boost +0.72€ cuando `restante_min` > 4.96 (IC base=+0.119)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.126 (n=8635)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.63€ cuando `hora_utc` < 7.0 (IC base=+0.119)

- **PATRÓN** `lag_apertura_s` < `3.67` → IC=+0.144 (n=8550)

  - _Acción_: Kelly boost +0.72€ cuando `lag_apertura_s` < 3.67 (IC base=+0.119)

### FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#XRP#5min
- **PATRÓN** `py_entrada` < `0.38` → IC=+0.196 (n=7155)

  - _Acción_: Kelly boost +0.98€ cuando `py_entrada` < 0.38 (IC base=+0.117)

- **PATRÓN** `restante_min` > `4.95` → IC=+0.137 (n=9279)

  - _Acción_: Kelly boost +0.68€ cuando `restante_min` > 4.95 (IC base=+0.117)

- **PATRÓN** `lag_apertura_s` < `2.85` → IC=+0.137 (n=8626)

  - _Acción_: Kelly boost +0.69€ cuando `lag_apertura_s` < 2.85 (IC base=+0.117)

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
  - _Potencial_: sin este filtro IC_bueno=-0.156 (n=178)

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
  - _Potencial_: sin este filtro IC_bueno=-0.156 (n=178)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.302 (n=225)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.255)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.272 (n=497)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.255)

- **PATRÓN** `libro_liquidez` > `1362.2836` → IC=+0.286 (n=391)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1362.2836 (IC base=+0.255)

### GBM_LATE_15M
- **PATRÓN** `drift_60min` |x|≤ `0.5167` → IC=+0.138 (n=22409)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.69€ cuando `drift_60min` |x|≤ 0.5167 (IC base=+0.122)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.127 (n=22695)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.63€ cuando `hora_utc` > 6.0 (IC base=+0.122)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.125 (n=15559)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.63€ cuando `hora_utc` < 12.0 (IC base=+0.122)

- **PATRÓN** `ibs_20min` > `0.9708` → IC=+0.244 (n=7475)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9708 (IC base=+0.122)

- **PATRÓN** `dist_vwap_pct` > `0.8996` → IC=+0.283 (n=1198)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.8996 (IC base=+0.122)

- **PATRÓN** `sigma_ewma_delta_pct` > `3.459` → IC=+0.187 (n=11270)

  - _Acción_: Kelly boost +0.94€ cuando `sigma_ewma_delta_pct` > 3.459 (IC base=+0.122)

- **PATRÓN** `volumen_regimen` > `0.6916` → IC=+0.262 (n=6169)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6916 (IC base=+0.122)

- **PATRÓN** `volumen_pendiente_norm` > `0.2511` → IC=+0.249 (n=3163)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2511 (IC base=+0.122)

- **PATRÓN** `volumen_spike_ratio` > `2.7668` → IC=+0.231 (n=5441)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7668 (IC base=+0.122)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.140 (n=10567)

  - _Acción_: Kelly boost +0.70€ cuando `libro_spread` < 0.01 (IC base=+0.122)

- **PATRÓN** `libro_liquidez` > `5180.3881` → IC=+0.147 (n=7469)

  - _Acción_: Kelly boost +0.73€ cuando `libro_liquidez` > 5180.3881 (IC base=+0.122)

- **PATRÓN** `sigma_h` < `0.0057` → IC=+0.127 (n=10750)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.63€ cuando `sigma_h` < 0.0057 (IC base=+0.089)

- **PATRÓN** `ibs_20min` < `0.5628` → IC=+0.145 (n=28377)

  - _Acción_: Kelly boost +0.73€ cuando `ibs_20min` < 0.5628 (IC base=+0.089)

- **PATRÓN** `dist_vwap_pct` > `0.6894` → IC=+0.195 (n=1874)

  - _Acción_: Kelly boost +0.97€ cuando `dist_vwap_pct` > 0.6894 (IC base=+0.089)

- **PATRÓN** `dist_vwap_pct` < `0.182` → IC=+0.196 (n=11731)

  - _Acción_: Kelly boost +0.98€ cuando `dist_vwap_pct` < 0.182 (IC base=+0.089)

- **PATRÓN** `volumen_regimen` < `0.69` → IC=+0.201 (n=5217)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.69 (IC base=+0.089)

- **PATRÓN** `volumen_pendiente_norm` > `0.2979` → IC=+0.233 (n=2886)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2979 (IC base=+0.089)

- **PATRÓN** `volumen_spike_ratio` > `2.301` → IC=+0.215 (n=9154)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.301 (IC base=+0.089)

- **PATRÓN** `ballena_activa_n` < `11.0` → IC=+0.227 (n=9306)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 11.0 (IC base=+0.089)

### GBM_LATE_15M#BNB#15min
- **PATRÓN** `sigma_h` > `0.0086` → IC=+0.230 (n=3173)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0086 (IC base=+0.208)

- **PATRÓN** `drift_60min` |x|≤ `0.3958` → IC=+0.210 (n=4758)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.3958 (IC base=+0.208)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.219 (n=2329)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.208)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.211 (n=3174)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.208)

- **PATRÓN** `ibs_20min` > `0.9812` → IC=+0.268 (n=2157)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9812 (IC base=+0.208)

- **PATRÓN** `sigma_ewma_delta_pct` > `4.445` → IC=+0.272 (n=2133)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 4.445 (IC base=+0.208)

- **PATRÓN** `volumen_pendiente_norm` > `0.2357` → IC=+0.251 (n=833)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2357 (IC base=+0.208)

- **PATRÓN** `volumen_spike_ratio` > `2.2988` → IC=+0.219 (n=2077)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2988 (IC base=+0.208)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.219 (n=4816)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.208)

- **PATRÓN** `libro_liquidez` > `2066.615` → IC=+0.214 (n=1586)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2066.615 (IC base=+0.208)

- **PATRÓN** `sigma_h` < `0.0084` → IC=+0.240 (n=2917)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0084 (IC base=+0.238)

- **PATRÓN** `sigma_h` > `0.0067` → IC=+0.240 (n=3900)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0067 (IC base=+0.238)

- **PATRÓN** `drift_60min` |x|≤ `0.0988` → IC=+0.268 (n=1455)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0988 (IC base=+0.238)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.241 (n=4554)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.238)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.240 (n=1994)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.238)

- **PATRÓN** `ibs_20min` < `0.0872` → IC=+0.273 (n=1456)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0872 (IC base=+0.238)

- **PATRÓN** `volumen_pendiente_norm` < `0.0733` → IC=+0.241 (n=3789)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0733 (IC base=+0.238)

- **PATRÓN** `volumen_pendiente_norm` > `0.2919` → IC=+0.257 (n=587)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2919 (IC base=+0.238)

- **PATRÓN** `volumen_spike_ratio` > `1.8644` → IC=+0.243 (n=2792)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8644 (IC base=+0.238)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.240 (n=4561)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.238)

### GBM_LATE_15M#BTC#15min
- **PATRÓN** `sigma_h` < `0.0033` → IC=+0.232 (n=1377)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0033 (IC base=+0.217)

- **PATRÓN** `drift_60min` |x|≤ `0.1205` → IC=+0.238 (n=1809)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1205 (IC base=+0.217)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.227 (n=4309)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.217)

- **PATRÓN** `ibs_20min` > `0.8827` → IC=+0.245 (n=1371)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8827 (IC base=+0.217)

- **PATRÓN** `dist_vwap_pct` > `0.7753` → IC=+0.227 (n=687)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7753 (IC base=+0.217)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.639` → IC=+0.261 (n=579)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 10.639 (IC base=+0.217)

- **PATRÓN** `volumen_regimen` < `0.8539` → IC=+0.217 (n=2741)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8539 (IC base=+0.217)

- **PATRÓN** `volumen_regimen` > `0.6246` → IC=+0.222 (n=4112)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6246 (IC base=+0.217)

- **PATRÓN** `volumen_pendiente_norm` > `0.2783` → IC=+0.261 (n=567)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2783 (IC base=+0.217)

- **PATRÓN** `volumen_spike_ratio` > `2.4536` → IC=+0.237 (n=1355)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.4536 (IC base=+0.217)

- **PATRÓN** `libro_liquidez` > `14079.0884` → IC=+0.216 (n=1864)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 14079.0884 (IC base=+0.217)

- **PATRÓN** `sigma_h` < `0.0039` → IC=+0.181 (n=1965)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.90€ cuando `sigma_h` < 0.0039 (IC base=+0.139)

- **PATRÓN** `drift_60min` |x|≤ `0.0867` → IC=+0.162 (n=1488)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.81€ cuando `drift_60min` |x|≤ 0.0867 (IC base=+0.139)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.155 (n=1675)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.78€ cuando `hora_utc` > 17.0 (IC base=+0.139)

- **PATRÓN** `ibs_20min` < `0.7064` → IC=+0.173 (n=4459)

  - _Acción_: Kelly boost +0.87€ cuando `ibs_20min` < 0.7064 (IC base=+0.139)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.599` → IC=+0.150 (n=700)

  - _Acción_: Kelly boost +0.75€ cuando `sigma_ewma_delta_pct` > 10.599 (IC base=+0.139)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.943` → IC=+0.143 (n=4114)

  - _Acción_: Kelly boost +0.71€ cuando `sigma_ewma_delta_pct` < 3.943 (IC base=+0.139)

- **PATRÓN** `volumen_regimen` < `0.6244` → IC=+0.161 (n=1488)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_regimen` < 0.6244 (IC base=+0.139)

- **PATRÓN** `volumen_pendiente_norm` > `0.0979` → IC=+0.163 (n=1604)

  - _Acción_: Kelly boost +0.82€ cuando `volumen_pendiente_norm` > 0.0979 (IC base=+0.139)

- **PATRÓN** `volumen_spike_ratio` < `2.4561` → IC=+0.144 (n=4326)

  - _Acción_: Kelly boost +0.72€ cuando `volumen_spike_ratio` < 2.4561 (IC base=+0.139)

- **PATRÓN** `volumen_spike_ratio` > `1.7921` → IC=+0.140 (n=2884)

  - _Acción_: Kelly boost +0.70€ cuando `volumen_spike_ratio` > 1.7921 (IC base=+0.139)

- **PATRÓN** `ballena_activa_n` < `162.0` → IC=+0.192 (n=1451)

  - _Acción_: Kelly boost +0.96€ cuando `ballena_activa_n` < 162.0 (IC base=+0.139)

### GBM_LATE_15M#DOGE#15min
- **PATRÓN** `sigma_h` > `0.012` → IC=+0.208 (n=2286)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.012 (IC base=+0.193)

- **PATRÓN** `drift_60min` |x|≤ `0.5915` → IC=+0.194 (n=5043)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.97€ cuando `drift_60min` |x|≤ 0.5915 (IC base=+0.193)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.201 (n=5314)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.193)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.250 (n=1963)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.193)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.886` → IC=+0.274 (n=1125)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.886 (IC base=+0.193)

- **PATRÓN** `volumen_pendiente_norm` > `0.3512` → IC=+0.226 (n=658)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3512 (IC base=+0.193)

- **PATRÓN** `volumen_spike_ratio` > `2.7483` → IC=+0.206 (n=2239)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7483 (IC base=+0.193)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.197 (n=5719)

  - _Acción_: Kelly boost +0.98€ cuando `libro_spread` < 0.04 (IC base=+0.193)

- **PATRÓN** `libro_liquidez` > `1811.7184` → IC=+0.195 (n=3362)

  - _Acción_: Kelly boost +0.98€ cuando `libro_liquidez` > 1811.7184 (IC base=+0.193)

- **PATRÓN** `sigma_h` < `0.0084` → IC=+0.224 (n=2091)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0084 (IC base=+0.219)

- **PATRÓN** `sigma_h` > `0.0075` → IC=+0.220 (n=4748)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0075 (IC base=+0.219)

- **PATRÓN** `drift_60min` |x|≤ `0.1867` → IC=+0.230 (n=2088)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1867 (IC base=+0.219)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.240 (n=1798)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.219)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.224 (n=2150)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.219)

- **PATRÓN** `ibs_20min` < `0.0566` → IC=+0.265 (n=1583)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0566 (IC base=+0.219)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.578` → IC=+0.268 (n=503)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.578 (IC base=+0.219)

- **PATRÓN** `volumen_pendiente_norm` > `0.3457` → IC=+0.250 (n=691)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3457 (IC base=+0.219)

- **PATRÓN** `volumen_spike_ratio` > `3.318` → IC=+0.239 (n=1533)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 3.318 (IC base=+0.219)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.224 (n=2052)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.219)

- **PATRÓN** `libro_liquidez` > `1999.8384` → IC=+0.225 (n=1582)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1999.8384 (IC base=+0.219)

### GBM_LATE_15M#ETH#15min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.174 (n=302)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.076 (n=6043)

- **PATRÓN** `sigma_h` < `0.0048` → IC=+0.127 (n=1084)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.64€ cuando `sigma_h` < 0.0048 (IC base=+0.072)

- **PATRÓN** `ibs_20min` > `0.9373` → IC=+0.246 (n=821)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9373 (IC base=+0.072)

- **PATRÓN** `dist_vwap_pct` > `0.1661` → IC=+0.344 (n=575)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1661 (IC base=+0.072)

- **PATRÓN** `dist_vwap_pct` < `0.3892` → IC=+0.337 (n=994)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.3892 (IC base=+0.072)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.227` → IC=+0.215 (n=1826)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.227 (IC base=+0.072)

- **PATRÓN** `volumen_regimen` > `1.0858` → IC=+0.358 (n=470)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0858 (IC base=+0.072)

- **PATRÓN** `volumen_pendiente_norm` < `0.1677` → IC=+0.338 (n=847)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1677 (IC base=+0.072)

- **PATRÓN** `volumen_pendiente_norm` > `0.3052` → IC=+0.357 (n=284)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3052 (IC base=+0.072)

- **PATRÓN** `volumen_spike_ratio` < `1.4231` → IC=+0.353 (n=338)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4231 (IC base=+0.072)

- **PATRÓN** `volumen_spike_ratio` > `2.2976` → IC=+0.348 (n=459)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2976 (IC base=+0.072)

- **PATRÓN** `ballena_activa_n` < `143.0` → IC=+0.342 (n=1029)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 143.0 (IC base=+0.072)

- **PATRÓN** `ibs_20min` < `0.0862` → IC=+0.191 (n=1588)

  - _Acción_: Kelly boost +0.96€ cuando `ibs_20min` < 0.0862 (IC base=+0.064)

- **PATRÓN** `dist_vwap_pct` > `0.3769` → IC=+0.168 (n=776)

  - _Acción_: Kelly boost +0.84€ cuando `dist_vwap_pct` > 0.3769 (IC base=+0.064)

- **PATRÓN** `dist_vwap_pct` < `0.1602` → IC=+0.159 (n=3013)

  - _Acción_: Kelly boost +0.80€ cuando `dist_vwap_pct` < 0.1602 (IC base=+0.064)

- **PATRÓN** `volumen_regimen` < `0.8219` → IC=+0.167 (n=2096)

  - _Acción_: Kelly boost +0.83€ cuando `volumen_regimen` < 0.8219 (IC base=+0.064)

- **PATRÓN** `volumen_regimen` > `0.6686` → IC=+0.158 (n=2808)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_regimen` > 0.6686 (IC base=+0.064)

- **PATRÓN** `volumen_pendiente_norm` > `0.2782` → IC=+0.199 (n=397)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2782 (IC base=+0.064)

- **PATRÓN** `volumen_spike_ratio` < `1.7699` → IC=+0.160 (n=2023)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_spike_ratio` < 1.7699 (IC base=+0.064)

- **PATRÓN** `volumen_spike_ratio` > `2.1476` → IC=+0.171 (n=1376)

  - _Acción_: Kelly boost +0.86€ cuando `volumen_spike_ratio` > 2.1476 (IC base=+0.064)

### GBM_LATE_15M#SOL#15min
- **FILTRO** `hora_utc` < `17.0` → IC=-0.169 (n=176)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 17.0
  - _Potencial_: sin este filtro IC_bueno=+0.057 (n=992)

- **FILTRO** `ibs_20min` > `0.1875` → IC=-0.124 (n=5967)

  - _Acción_: SKIP cuando `ibs_20min` > 0.1875
  - _Potencial_: sin este filtro IC_bueno=+0.161 (n=2942)

- **FILTRO** `sigma_ewma_delta_pct` > `8.356` → IC=-0.226 (n=966)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 8.356
  - _Potencial_: sin este filtro IC_bueno=-0.006 (n=7943)

- **PATRÓN** `ibs_20min` > `0.75` → IC=+0.177 (n=398)

  - _Acción_: Kelly boost +0.89€ cuando `ibs_20min` > 0.75 (IC base=+0.023)

- **PATRÓN** `dist_vwap_pct` > `0.9803` → IC=+0.265 (n=113)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.9803 (IC base=+0.023)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.149` → IC=+0.138 (n=396)

  - _Acción_: Kelly boost +0.69€ cuando `sigma_ewma_delta_pct` > 2.149 (IC base=+0.023)

- **PATRÓN** `volumen_regimen` > `1.005` → IC=+0.306 (n=122)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.005 (IC base=+0.023)

- **PATRÓN** `volumen_pendiente_norm` < `0.0789` → IC=+0.272 (n=349)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0789 (IC base=+0.023)

- **PATRÓN** `volumen_spike_ratio` < `1.8065` → IC=+0.277 (n=240)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.8065 (IC base=+0.023)

- **PATRÓN** `ibs_20min` < `0.1875` → IC=+0.161 (n=2942)

  - _Acción_: Kelly boost +0.81€ cuando `ibs_20min` < 0.1875 (IC base=-0.030)

- **PATRÓN** `dist_vwap_pct` > `0.8369` → IC=+0.306 (n=173)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.8369 (IC base=-0.030)

- **PATRÓN** `volumen_regimen` < `0.6921` → IC=+0.309 (n=600)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6921 (IC base=-0.030)

- **PATRÓN** `volumen_regimen` > `1.0439` → IC=+0.293 (n=618)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0439 (IC base=-0.030)

- **PATRÓN** `volumen_pendiente_norm` > `0.0789` → IC=+0.320 (n=621)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0789 (IC base=-0.030)

- **PATRÓN** `volumen_spike_ratio` < `1.8115` → IC=+0.310 (n=860)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.8115 (IC base=-0.030)

- **PATRÓN** `volumen_spike_ratio` > `1.5354` → IC=+0.302 (n=1152)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5354 (IC base=-0.030)

### GBM_LATE_15M#XRP#15min
- **FILTRO** `libro_spread` > `0.03` → IC=-0.181 (n=1576)

  - _Acción_: SKIP cuando `libro_spread` > 0.03
  - _Potencial_: sin este filtro IC_bueno=-0.024 (n=5300)

- **FILTRO** `ibs_20min` > `0.7143` → IC=-0.186 (n=2411)

  - _Acción_: SKIP cuando `ibs_20min` > 0.7143
  - _Potencial_: sin este filtro IC_bueno=+0.075 (n=7239)

- **PATRÓN** `ibs_20min` > `0.7861` → IC=+0.145 (n=2338)

  - _Acción_: Kelly boost +0.72€ cuando `ibs_20min` > 0.7861 (IC base=-0.060)

- **PATRÓN** `dist_vwap_pct` > `0.4581` → IC=+0.332 (n=473)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.4581 (IC base=-0.060)

- **PATRÓN** `volumen_regimen` > `0.7038` → IC=+0.307 (n=1246)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.7038 (IC base=-0.060)

- **PATRÓN** `volumen_pendiente_norm` > `0.3085` → IC=+0.301 (n=184)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3085 (IC base=-0.060)

- **PATRÓN** `volumen_spike_ratio` > `1.907` → IC=+0.301 (n=912)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.907 (IC base=-0.060)

- **PATRÓN** `dist_vwap_pct` > `1.1142` → IC=+0.291 (n=323)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.1142 (IC base=+0.009)

- **PATRÓN** `volumen_regimen` < `0.6343` → IC=+0.273 (n=965)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6343 (IC base=+0.009)

- **PATRÓN** `volumen_regimen` > `1.2094` → IC=+0.279 (n=965)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2094 (IC base=+0.009)

- **PATRÓN** `volumen_pendiente_norm` > `0.2418` → IC=+0.283 (n=523)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2418 (IC base=+0.009)

- **PATRÓN** `volumen_spike_ratio` > `1.5635` → IC=+0.265 (n=2465)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5635 (IC base=+0.009)

### GBM_LATE_15M_ESPACIO_ATR
- **PATRÓN** `sigma_h` > `0.0114` → IC=+0.182 (n=9838)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.91€ cuando `sigma_h` > 0.0114 (IC base=+0.086)

- **PATRÓN** `ibs_20min` > `0.8659` → IC=+0.284 (n=13380)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8659 (IC base=+0.086)

- **PATRÓN** `dist_vwap_pct` > `1.0112` → IC=+0.304 (n=2010)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.0112 (IC base=+0.086)

- **PATRÓN** `sigma_ewma_delta_pct` > `3.44` → IC=+0.167 (n=13334)

  - _Acción_: Kelly boost +0.83€ cuando `sigma_ewma_delta_pct` > 3.44 (IC base=+0.086)

- **PATRÓN** `volumen_regimen` > `0.6896` → IC=+0.278 (n=9921)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6896 (IC base=+0.086)

- **PATRÓN** `volumen_pendiente_norm` > `0.296` → IC=+0.297 (n=2479)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.296 (IC base=+0.086)

- **PATRÓN** `volumen_spike_ratio` > `2.6836` → IC=+0.290 (n=5736)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6836 (IC base=+0.086)

- **PATRÓN** `ballena_activa_n` < `86.0` → IC=+0.307 (n=16888)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 86.0 (IC base=+0.086)

- **PATRÓN** `sigma_h` > `0.0074` → IC=+0.137 (n=19208)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.69€ cuando `sigma_h` > 0.0074 (IC base=+0.091)

- **PATRÓN** `ibs_20min` < `0.5139` → IC=+0.176 (n=25335)

  - _Acción_: Kelly boost +0.88€ cuando `ibs_20min` < 0.5139 (IC base=+0.091)

- **PATRÓN** `volumen_regimen` < `0.6885` → IC=+0.280 (n=4387)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6885 (IC base=+0.091)

- **PATRÓN** `volumen_regimen` > `1.1854` → IC=+0.289 (n=3323)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.1854 (IC base=+0.091)

- **PATRÓN** `volumen_pendiente_norm` > `0.2977` → IC=+0.320 (n=2188)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2977 (IC base=+0.091)

- **PATRÓN** `volumen_spike_ratio` < `1.5844` → IC=+0.300 (n=6543)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5844 (IC base=+0.091)

- **PATRÓN** `volumen_spike_ratio` > `2.2958` → IC=+0.306 (n=6742)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2958 (IC base=+0.091)

- **PATRÓN** `ballena_activa_n` < `68.0` → IC=+0.312 (n=14913)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 68.0 (IC base=+0.091)

### GBM_LATE_15M_ESPACIO_ATR#BNB#15min
- **FILTRO** `ibs_20min` < `0.8279` → IC=-0.157 (n=5196)

  - _Acción_: SKIP cuando `ibs_20min` < 0.8279
  - _Potencial_: sin este filtro IC_bueno=+0.321 (n=2678)

- **FILTRO** `ibs_20min` > `0.695` → IC=-0.244 (n=1813)

  - _Acción_: SKIP cuando `ibs_20min` > 0.695
  - _Potencial_: sin este filtro IC_bueno=+0.067 (n=5442)

- **FILTRO** `sigma_ewma_delta_pct` > `4.044` → IC=-0.243 (n=1512)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 4.044
  - _Potencial_: sin este filtro IC_bueno=+0.051 (n=5743)

- **PATRÓN** `ibs_20min` > `0.8279` → IC=+0.321 (n=2678)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8279 (IC base=+0.005)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.159` → IC=+0.175 (n=2927)

  - _Acción_: Kelly boost +0.87€ cuando `sigma_ewma_delta_pct` > 2.159 (IC base=+0.005)

- **PATRÓN** `volumen_pendiente_norm` > `0.2323` → IC=+0.332 (n=504)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2323 (IC base=+0.005)

- **PATRÓN** `volumen_spike_ratio` < `1.4506` → IC=+0.298 (n=823)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4506 (IC base=+0.005)

- **PATRÓN** `volumen_spike_ratio` > `2.2444` → IC=+0.319 (n=1118)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2444 (IC base=+0.005)

- **PATRÓN** `ibs_20min` < `0.1682` → IC=+0.173 (n=1814)

  - _Acción_: Kelly boost +0.87€ cuando `ibs_20min` < 0.1682 (IC base=-0.011)

- **PATRÓN** `volumen_pendiente_norm` < `0.0767` → IC=+0.389 (n=1489)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0767 (IC base=-0.011)

- **PATRÓN** `volumen_spike_ratio` < `2.6499` → IC=+0.387 (n=1644)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.6499 (IC base=-0.011)

### GBM_LATE_15M_ESPACIO_ATR#BTC#15min
- **PATRÓN** `dist_vwap_pct` > `0.1866` → IC=+0.229 (n=1183)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1866 (IC base=+0.010)

- **PATRÓN** `volumen_regimen` < `1.1951` → IC=+0.214 (n=2882)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.1951 (IC base=+0.010)

- **PATRÓN** `volumen_regimen` > `0.6929` → IC=+0.222 (n=2575)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6929 (IC base=+0.010)

- **PATRÓN** `volumen_pendiente_norm` > `0.2745` → IC=+0.246 (n=388)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2745 (IC base=+0.010)

- **PATRÓN** `volumen_spike_ratio` < `1.4193` → IC=+0.233 (n=950)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4193 (IC base=+0.010)

- **PATRÓN** `volumen_spike_ratio` > `2.4707` → IC=+0.224 (n=950)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.4707 (IC base=+0.010)

- **PATRÓN** `ballena_activa_n` < `359.0` → IC=+0.229 (n=2851)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 359.0 (IC base=+0.010)

- **PATRÓN** `volumen_regimen` < `0.6769` → IC=+0.252 (n=945)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6769 (IC base=+0.006)

- **PATRÓN** `volumen_regimen` > `1.0151` → IC=+0.267 (n=974)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0151 (IC base=+0.006)

- **PATRÓN** `volumen_pendiente_norm` > `0.2721` → IC=+0.287 (n=280)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2721 (IC base=+0.006)

- **PATRÓN** `volumen_spike_ratio` < `1.536` → IC=+0.254 (n=921)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.536 (IC base=+0.006)

- **PATRÓN** `volumen_spike_ratio` > `2.1598` → IC=+0.268 (n=949)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1598 (IC base=+0.006)

- **PATRÓN** `ballena_activa_n` < `170.0` → IC=+0.276 (n=708)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 170.0 (IC base=+0.006)

### GBM_LATE_15M_ESPACIO_ATR#DOGE#15min
- **PATRÓN** `sigma_h` > `0.01` → IC=+0.314 (n=2670)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.01 (IC base=+0.285)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.293 (n=4020)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.285)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.286 (n=3544)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.285)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.325 (n=2183)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.285)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.538` → IC=+0.304 (n=2746)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 2.538 (IC base=+0.285)

- **PATRÓN** `volumen_pendiente_norm` < `0.1309` → IC=+0.292 (n=3723)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1309 (IC base=+0.285)

- **PATRÓN** `volumen_spike_ratio` > `1.6016` → IC=+0.291 (n=3905)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.6016 (IC base=+0.285)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.292 (n=4522)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.285)

- **PATRÓN** `libro_liquidez` > `2011.1284` → IC=+0.293 (n=1334)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2011.1284 (IC base=+0.285)

- **PATRÓN** `sigma_h` > `0.0072` → IC=+0.321 (n=3754)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0072 (IC base=+0.305)

- **PATRÓN** `drift_60min` |x|≤ `0.1908` → IC=+0.323 (n=1650)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1908 (IC base=+0.305)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.320 (n=1446)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.305)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.311 (n=1683)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.305)

- **PATRÓN** `ibs_20min` < `0.4` → IC=+0.305 (n=3748)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4 (IC base=+0.305)

- **PATRÓN** `ibs_20min` > `0.1623` → IC=+0.317 (n=2498)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.1623 (IC base=+0.305)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.935` → IC=+0.323 (n=417)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.935 (IC base=+0.305)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.436` → IC=+0.306 (n=3763)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 2.436 (IC base=+0.305)

- **PATRÓN** `volumen_pendiente_norm` < `0.1997` → IC=+0.306 (n=3733)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1997 (IC base=+0.305)

- **PATRÓN** `volumen_pendiente_norm` > `0.3457` → IC=+0.312 (n=599)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3457 (IC base=+0.305)

- **PATRÓN** `volumen_spike_ratio` > `2.758` → IC=+0.325 (n=1652)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.758 (IC base=+0.305)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.309 (n=1634)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.305)

- **PATRÓN** `libro_liquidez` > `1998.769` → IC=+0.322 (n=1249)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1998.769 (IC base=+0.305)

### GBM_LATE_15M_ESPACIO_ATR#ETH#15min
- **PATRÓN** `dist_vwap_pct` > `0.1646` → IC=+0.237 (n=1343)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1646 (IC base=+0.027)

- **PATRÓN** `dist_vwap_pct` < `0.3939` → IC=+0.229 (n=2796)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.3939 (IC base=+0.027)

- **PATRÓN** `volumen_regimen` < `1.1762` → IC=+0.231 (n=2770)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.1762 (IC base=+0.027)

- **PATRÓN** `volumen_regimen` > `0.673` → IC=+0.232 (n=2473)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.673 (IC base=+0.027)

- **PATRÓN** `volumen_pendiente_norm` < `0.1632` → IC=+0.232 (n=2911)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1632 (IC base=+0.027)

- **PATRÓN** `volumen_pendiente_norm` > `0.2741` → IC=+0.246 (n=352)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2741 (IC base=+0.027)

- **PATRÓN** `volumen_spike_ratio` < `2.4726` → IC=+0.233 (n=2694)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.4726 (IC base=+0.027)

- **PATRÓN** `volumen_spike_ratio` > `1.5022` → IC=+0.234 (n=2406)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5022 (IC base=+0.027)

- **PATRÓN** `ballena_activa_n` < `118.0` → IC=+0.246 (n=2751)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 118.0 (IC base=+0.027)

- **PATRÓN** `ibs_20min` < `0.0902` → IC=+0.155 (n=1874)

  - _Acción_: Kelly boost +0.78€ cuando `ibs_20min` < 0.0902 (IC base=+0.018)

- **PATRÓN** `dist_vwap_pct` < `0.2443` → IC=+0.259 (n=2131)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.2443 (IC base=+0.018)

- **PATRÓN** `volumen_regimen` < `1.1717` → IC=+0.262 (n=2052)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.1717 (IC base=+0.018)

- **PATRÓN** `volumen_regimen` > `0.6049` → IC=+0.261 (n=2052)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6049 (IC base=+0.018)

- **PATRÓN** `volumen_pendiente_norm` < `0.1002` → IC=+0.266 (n=1933)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1002 (IC base=+0.018)

- **PATRÓN** `volumen_pendiente_norm` > `0.2309` → IC=+0.276 (n=360)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2309 (IC base=+0.018)

- **PATRÓN** `volumen_spike_ratio` < `1.793` → IC=+0.284 (n=1322)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.793 (IC base=+0.018)

- **PATRÓN** `ballena_activa_n` < `98.0` → IC=+0.287 (n=1775)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 98.0 (IC base=+0.018)

### GBM_LATE_15M_ESPACIO_ATR#SOL#15min
- **FILTRO** `ibs_20min` < `0.7571` → IC=-0.245 (n=3031)

  - _Acción_: SKIP cuando `ibs_20min` < 0.7571
  - _Potencial_: sin este filtro IC_bueno=+0.318 (n=3034)

- **FILTRO** `ibs_20min` > `0.5952` → IC=-0.228 (n=1426)

  - _Acción_: SKIP cuando `ibs_20min` > 0.5952
  - _Potencial_: sin este filtro IC_bueno=+0.171 (n=4284)

- **FILTRO** `sigma_ewma_delta_pct` > `8.236` → IC=-0.256 (n=650)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 8.236
  - _Potencial_: sin este filtro IC_bueno=+0.114 (n=5060)

- **PATRÓN** `ibs_20min` > `0.7571` → IC=+0.318 (n=3034)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.7571 (IC base=+0.037)

- **PATRÓN** `dist_vwap_pct` > `0.8494` → IC=+0.351 (n=589)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.8494 (IC base=+0.037)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.43` → IC=+0.160 (n=2497)

  - _Acción_: Kelly boost +0.80€ cuando `sigma_ewma_delta_pct` > 2.43 (IC base=+0.037)

- **PATRÓN** `volumen_regimen` < `0.8392` → IC=+0.349 (n=1501)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8392 (IC base=+0.037)

- **PATRÓN** `volumen_regimen` > `0.6924` → IC=+0.336 (n=2011)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6924 (IC base=+0.037)

- **PATRÓN** `volumen_pendiente_norm` > `0.2779` → IC=+0.362 (n=324)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2779 (IC base=+0.037)

- **PATRÓN** `volumen_spike_ratio` < `1.8034` → IC=+0.356 (n=1462)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.8034 (IC base=+0.037)

- **PATRÓN** `ibs_20min` < `0.5952` → IC=+0.171 (n=4284)

  - _Acción_: Kelly boost +0.86€ cuando `ibs_20min` < 0.5952 (IC base=+0.071)

- **PATRÓN** `dist_vwap_pct` < `0.3282` → IC=+0.275 (n=2390)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.3282 (IC base=+0.071)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.007` → IC=+0.148 (n=4017)

  - _Acción_: Kelly boost +0.74€ cuando `sigma_ewma_delta_pct` < 3.007 (IC base=+0.071)

- **PATRÓN** `volumen_regimen` < `0.6789` → IC=+0.282 (n=1014)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6789 (IC base=+0.071)

- **PATRÓN** `volumen_pendiente_norm` > `0.0724` → IC=+0.300 (n=927)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0724 (IC base=+0.071)

- **PATRÓN** `volumen_spike_ratio` < `2.4703` → IC=+0.276 (n=2239)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.4703 (IC base=+0.071)

### GBM_LATE_15M_ESPACIO_ATR#XRP#15min
- **PATRÓN** `sigma_h` > `0.0093` → IC=+0.342 (n=3204)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0093 (IC base=+0.312)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.313 (n=3234)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.312)

- **PATRÓN** `hora_utc` < `18.0` → IC=+0.313 (n=3366)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 18.0 (IC base=+0.312)

- **PATRÓN** `ibs_20min` > `0.6463` → IC=+0.333 (n=3204)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.6463 (IC base=+0.312)

- **PATRÓN** `dist_vwap_pct` > `0.2226` → IC=+0.336 (n=1664)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2226 (IC base=+0.312)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.684` → IC=+0.342 (n=1299)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.684 (IC base=+0.312)

- **PATRÓN** `volumen_regimen` > `0.7005` → IC=+0.325 (n=2863)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.7005 (IC base=+0.312)

- **PATRÓN** `volumen_pendiente_norm` > `0.2901` → IC=+0.342 (n=459)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2901 (IC base=+0.312)

- **PATRÓN** `volumen_spike_ratio` > `1.5505` → IC=+0.326 (n=2772)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5505 (IC base=+0.312)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.312 (n=3912)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.312)

- **PATRÓN** `libro_liquidez` > `3021.1584` → IC=+0.317 (n=1068)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3021.1584 (IC base=+0.312)

- **PATRÓN** `sigma_h` > `0.009` → IC=+0.329 (n=3472)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.009 (IC base=+0.313)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.317 (n=3493)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.313)

- **PATRÓN** `ibs_20min` < `0.3928` → IC=+0.325 (n=3469)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3928 (IC base=+0.313)

- **PATRÓN** `dist_vwap_pct` > `1.3048` → IC=+0.326 (n=389)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.3048 (IC base=+0.313)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.512` → IC=+0.330 (n=458)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.512 (IC base=+0.313)

- **PATRÓN** `volumen_regimen` < `0.6325` → IC=+0.316 (n=1157)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6325 (IC base=+0.313)

- **PATRÓN** `volumen_regimen` > `1.2061` → IC=+0.346 (n=1157)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2061 (IC base=+0.313)

- **PATRÓN** `volumen_pendiente_norm` > `0.2935` → IC=+0.355 (n=482)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2935 (IC base=+0.313)

- **PATRÓN** `volumen_spike_ratio` < `1.4259` → IC=+0.326 (n=1094)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4259 (IC base=+0.313)

- **PATRÓN** `volumen_spike_ratio` > `2.1844` → IC=+0.319 (n=1485)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1844 (IC base=+0.313)

### GBM_LATE_15M_MULTIHORIZONTE
- **PATRÓN** `sigma_h` > `0.0128` → IC=+0.217 (n=7147)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0128 (IC base=+0.172)

- **PATRÓN** `drift_60min` |x|≤ `0.1297` → IC=+0.193 (n=9430)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.97€ cuando `drift_60min` |x|≤ 0.1297 (IC base=+0.172)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.182 (n=22218)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 5.0 (IC base=+0.172)

- **PATRÓN** `ibs_20min` > `0.5331` → IC=+0.228 (n=21428)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.5331 (IC base=+0.172)

- **PATRÓN** `dist_vwap_pct` > `0.1736` → IC=+0.203 (n=7976)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1736 (IC base=+0.172)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.679` → IC=+0.260 (n=4208)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.679 (IC base=+0.172)

- **PATRÓN** `volumen_regimen` < `1.1702` → IC=+0.152 (n=14293)

  - _Acción_: Kelly boost +0.76€ cuando `volumen_regimen` < 1.1702 (IC base=+0.172)

- **PATRÓN** `volumen_regimen` > `0.6174` → IC=+0.151 (n=14292)

  - _Acción_: Kelly boost +0.75€ cuando `volumen_regimen` > 0.6174 (IC base=+0.172)

- **PATRÓN** `volumen_pendiente_norm` > `0.2967` → IC=+0.210 (n=3099)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2967 (IC base=+0.172)

- **PATRÓN** `volumen_spike_ratio` > `2.6314` → IC=+0.186 (n=6968)

  - _Acción_: Kelly boost +0.93€ cuando `volumen_spike_ratio` > 2.6314 (IC base=+0.172)

- **PATRÓN** `ballena_activa_n` < `83.0` → IC=+0.192 (n=20366)

  - _Acción_: Kelly boost +0.96€ cuando `ballena_activa_n` < 83.0 (IC base=+0.172)

- **PATRÓN** `sigma_h` < `0.0063` → IC=+0.195 (n=9484)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.97€ cuando `sigma_h` < 0.0063 (IC base=+0.187)

- **PATRÓN** `drift_60min` |x|≤ `0.0877` → IC=+0.224 (n=7180)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0877 (IC base=+0.187)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.210 (n=8062)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.187)

- **PATRÓN** `ibs_20min` < `0.5289` → IC=+0.238 (n=21533)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.5289 (IC base=+0.187)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.34` → IC=+0.195 (n=3371)

  - _Acción_: Kelly boost +0.97€ cuando `sigma_ewma_delta_pct` > 9.34 (IC base=+0.187)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.476` → IC=+0.192 (n=19280)

  - _Acción_: Kelly boost +0.96€ cuando `sigma_ewma_delta_pct` < 2.476 (IC base=+0.187)

- **PATRÓN** `volumen_regimen` < `0.6973` → IC=+0.175 (n=6704)

  - _Acción_: Kelly boost +0.88€ cuando `volumen_regimen` < 0.6973 (IC base=+0.187)

- **PATRÓN** `volumen_pendiente_norm` > `0.2987` → IC=+0.219 (n=3254)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2987 (IC base=+0.187)

- **PATRÓN** `volumen_spike_ratio` > `2.6624` → IC=+0.198 (n=6885)

  - _Acción_: Kelly boost +0.99€ cuando `volumen_spike_ratio` > 2.6624 (IC base=+0.187)

- **PATRÓN** `ballena_activa_n` < `54.0` → IC=+0.205 (n=18127)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 54.0 (IC base=+0.187)

### GBM_LATE_15M_MULTIHORIZONTE#BNB#15min
- **PATRÓN** `sigma_h` > `0.0114` → IC=+0.260 (n=1173)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0114 (IC base=+0.227)

- **PATRÓN** `drift_60min` |x|≤ `0.0769` → IC=+0.261 (n=1175)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0769 (IC base=+0.227)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.234 (n=3664)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.227)

- **PATRÓN** `ibs_20min` > `0.9406` → IC=+0.288 (n=2346)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9406 (IC base=+0.227)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.479` → IC=+0.326 (n=1153)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 6.479 (IC base=+0.227)

- **PATRÓN** `volumen_pendiente_norm` > `0.2848` → IC=+0.282 (n=521)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2848 (IC base=+0.227)

- **PATRÓN** `volumen_spike_ratio` < `1.8415` → IC=+0.224 (n=2250)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.8415 (IC base=+0.227)

- **PATRÓN** `volumen_spike_ratio` > `2.2652` → IC=+0.231 (n=1531)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2652 (IC base=+0.227)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.235 (n=3576)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.227)

- **PATRÓN** `libro_liquidez` > `2069.081` → IC=+0.228 (n=1173)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2069.081 (IC base=+0.227)

- **PATRÓN** `sigma_h` < `0.0105` → IC=+0.255 (n=3016)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0105 (IC base=+0.251)

- **PATRÓN** `drift_60min` |x|≤ `0.103` → IC=+0.304 (n=1329)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.103 (IC base=+0.251)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.254 (n=2781)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 7.0 (IC base=+0.251)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.255 (n=2048)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.251)

- **PATRÓN** `ibs_20min` < `0.0093` → IC=+0.306 (n=1006)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0093 (IC base=+0.251)

- **PATRÓN** `sigma_ewma_delta_pct` < `1.961` → IC=+0.256 (n=2995)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 1.961 (IC base=+0.251)

- **PATRÓN** `volumen_pendiente_norm` < `0.1018` → IC=+0.255 (n=2675)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1018 (IC base=+0.251)

- **PATRÓN** `volumen_pendiente_norm` > `0.3027` → IC=+0.269 (n=456)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3027 (IC base=+0.251)

- **PATRÓN** `volumen_spike_ratio` < `1.5561` → IC=+0.264 (n=1279)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5561 (IC base=+0.251)

- **PATRÓN** `volumen_spike_ratio` > `2.6922` → IC=+0.258 (n=968)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6922 (IC base=+0.251)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.259 (n=1968)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.03 (IC base=+0.251)

### GBM_LATE_15M_MULTIHORIZONTE#BTC#15min
- **PATRÓN** `sigma_h` < `0.0035` → IC=+0.188 (n=1104)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.94€ cuando `sigma_h` < 0.0035 (IC base=+0.125)

- **PATRÓN** `drift_60min` |x|≤ `0.0699` → IC=+0.170 (n=1100)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.85€ cuando `drift_60min` |x|≤ 0.0699 (IC base=+0.125)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.141 (n=3420)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.71€ cuando `hora_utc` > 5.0 (IC base=+0.125)

- **PATRÓN** `ibs_20min` > `0.2402` → IC=+0.199 (n=3296)

  - _Acción_: Kelly boost +0.99€ cuando `ibs_20min` > 0.2402 (IC base=+0.125)

- **PATRÓN** `dist_vwap_pct` > `0.2011` → IC=+0.206 (n=1565)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2011 (IC base=+0.125)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.474` → IC=+0.197 (n=586)

  - _Acción_: Kelly boost +0.99€ cuando `sigma_ewma_delta_pct` > 11.474 (IC base=+0.125)

- **PATRÓN** `volumen_regimen` < `0.8496` → IC=+0.133 (n=2198)

  - _Acción_: Kelly boost +0.67€ cuando `volumen_regimen` < 0.8496 (IC base=+0.125)

- **PATRÓN** `volumen_regimen` > `1.1874` → IC=+0.128 (n=1099)

  - _Acción_: Kelly boost +0.64€ cuando `volumen_regimen` > 1.1874 (IC base=+0.125)

- **PATRÓN** `volumen_pendiente_norm` > `0.2778` → IC=+0.173 (n=505)

  - _Acción_: Kelly boost +0.86€ cuando `volumen_pendiente_norm` > 0.2778 (IC base=+0.125)

- **PATRÓN** `volumen_spike_ratio` < `1.4127` → IC=+0.130 (n=1083)

  - _Acción_: Kelly boost +0.65€ cuando `volumen_spike_ratio` < 1.4127 (IC base=+0.125)

- **PATRÓN** `volumen_spike_ratio` > `2.4697` → IC=+0.141 (n=1083)

  - _Acción_: Kelly boost +0.70€ cuando `volumen_spike_ratio` > 2.4697 (IC base=+0.125)

- **PATRÓN** `ballena_activa_n` < `374.0` → IC=+0.128 (n=3222)

  - _Acción_: Kelly boost +0.64€ cuando `ballena_activa_n` < 374.0 (IC base=+0.125)

- **PATRÓN** `sigma_h` < `0.0063` → IC=+0.182 (n=3160)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.91€ cuando `sigma_h` < 0.0063 (IC base=+0.158)

- **PATRÓN** `drift_60min` |x|≤ `0.2706` → IC=+0.179 (n=3161)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.90€ cuando `drift_60min` |x|≤ 0.2706 (IC base=+0.158)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.184 (n=1347)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.92€ cuando `hora_utc` > 17.0 (IC base=+0.158)

- **PATRÓN** `ibs_20min` < `0.6145` → IC=+0.213 (n=3590)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6145 (IC base=+0.158)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.797` → IC=+0.187 (n=663)

  - _Acción_: Kelly boost +0.94€ cuando `sigma_ewma_delta_pct` > 10.797 (IC base=+0.158)

- **PATRÓN** `sigma_ewma_delta_pct` < `4.006` → IC=+0.159 (n=3159)

  - _Acción_: Kelly boost +0.80€ cuando `sigma_ewma_delta_pct` < 4.006 (IC base=+0.158)

- **PATRÓN** `volumen_regimen` < `0.6336` → IC=+0.186 (n=1197)

  - _Acción_: Kelly boost +0.93€ cuando `volumen_regimen` < 0.6336 (IC base=+0.158)

- **PATRÓN** `volumen_pendiente_norm` < `0.0971` → IC=+0.159 (n=3182)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_pendiente_norm` < 0.0971 (IC base=+0.158)

- **PATRÓN** `volumen_spike_ratio` < `2.166` → IC=+0.161 (n=3047)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_spike_ratio` < 2.166 (IC base=+0.158)

- **PATRÓN** `volumen_spike_ratio` > `1.7876` → IC=+0.158 (n=2307)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_spike_ratio` > 1.7876 (IC base=+0.158)

- **PATRÓN** `ballena_activa_n` < `193.0` → IC=+0.198 (n=1498)

  - _Acción_: Kelly boost +0.99€ cuando `ballena_activa_n` < 193.0 (IC base=+0.158)

### GBM_LATE_15M_MULTIHORIZONTE#DOGE#15min
- **PATRÓN** `sigma_h` > `0.0121` → IC=+0.231 (n=1642)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0121 (IC base=+0.211)

- **PATRÓN** `drift_60min` |x|≤ `0.2629` → IC=+0.234 (n=2413)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.2629 (IC base=+0.211)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.219 (n=3782)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.211)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.286 (n=1930)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.211)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.987` → IC=+0.302 (n=861)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.987 (IC base=+0.211)

- **PATRÓN** `volumen_pendiente_norm` > `0.351` → IC=+0.238 (n=517)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.351 (IC base=+0.211)

- **PATRÓN** `volumen_spike_ratio` > `2.1819` → IC=+0.220 (n=2363)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1819 (IC base=+0.211)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.213 (n=4107)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.211)

- **PATRÓN** `libro_liquidez` > `2005.4352` → IC=+0.220 (n=1207)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2005.4352 (IC base=+0.211)

- **PATRÓN** `sigma_h` < `0.0112` → IC=+0.241 (n=2897)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0112 (IC base=+0.236)

- **PATRÓN** `sigma_h` > `0.0073` → IC=+0.237 (n=3287)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0073 (IC base=+0.236)

- **PATRÓN** `drift_60min` |x|≤ `0.1424` → IC=+0.275 (n=1449)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1424 (IC base=+0.236)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.270 (n=1246)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.236)

- **PATRÓN** `ibs_20min` < `0.0493` → IC=+0.291 (n=1447)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0493 (IC base=+0.236)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.622` → IC=+0.282 (n=430)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.622 (IC base=+0.236)

- **PATRÓN** `volumen_pendiente_norm` > `0.3528` → IC=+0.278 (n=547)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3528 (IC base=+0.236)

- **PATRÓN** `volumen_spike_ratio` > `2.1841` → IC=+0.251 (n=2129)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1841 (IC base=+0.236)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.237 (n=1445)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.236)

- **PATRÓN** `libro_liquidez` > `1891.6276` → IC=+0.247 (n=1490)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1891.6276 (IC base=+0.236)

### GBM_LATE_15M_MULTIHORIZONTE#ETH#15min
- **PATRÓN** `sigma_h` < `0.004` → IC=+0.188 (n=1182)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.94€ cuando `sigma_h` < 0.004 (IC base=+0.128)

- **PATRÓN** `drift_60min` |x|≤ `0.0838` → IC=+0.168 (n=1183)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.84€ cuando `drift_60min` |x|≤ 0.0838 (IC base=+0.128)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.137 (n=3653)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.69€ cuando `hora_utc` > 5.0 (IC base=+0.128)

- **PATRÓN** `ibs_20min` > `0.2375` → IC=+0.188 (n=3540)

  - _Acción_: Kelly boost +0.94€ cuando `ibs_20min` > 0.2375 (IC base=+0.128)

- **PATRÓN** `dist_vwap_pct` > `0.1545` → IC=+0.189 (n=1979)

  - _Acción_: Kelly boost +0.95€ cuando `dist_vwap_pct` > 0.1545 (IC base=+0.128)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.243` → IC=+0.203 (n=604)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 11.243 (IC base=+0.128)

- **PATRÓN** `volumen_regimen` < `0.8325` → IC=+0.139 (n=2360)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_regimen` < 0.8325 (IC base=+0.128)

- **PATRÓN** `volumen_pendiente_norm` > `0.2887` → IC=+0.188 (n=536)

  - _Acción_: Kelly boost +0.94€ cuando `volumen_pendiente_norm` > 0.2887 (IC base=+0.128)

- **PATRÓN** `volumen_spike_ratio` > `2.5163` → IC=+0.142 (n=1156)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_spike_ratio` > 2.5163 (IC base=+0.128)

- **PATRÓN** `libro_liquidez` > `6903.0707` → IC=+0.199 (n=1605)

  - _Acción_: Kelly boost +0.99€ cuando `libro_liquidez` > 6903.0707 (IC base=+0.128)

- **PATRÓN** `ballena_activa_n` < `125.0` → IC=+0.128 (n=3497)

  - _Acción_: Kelly boost +0.64€ cuando `ballena_activa_n` < 125.0 (IC base=+0.128)

- **PATRÓN** `sigma_h` < `0.0058` → IC=+0.177 (n=2541)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.89€ cuando `sigma_h` < 0.0058 (IC base=+0.137)

- **PATRÓN** `drift_60min` |x|≤ `0.4451` → IC=+0.155 (n=3805)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.77€ cuando `drift_60min` |x|≤ 0.4451 (IC base=+0.137)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.167 (n=1831)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.83€ cuando `hora_utc` > 15.0 (IC base=+0.137)

- **PATRÓN** `ibs_20min` < `0.6681` → IC=+0.193 (n=3805)

  - _Acción_: Kelly boost +0.97€ cuando `ibs_20min` < 0.6681 (IC base=+0.137)

- **PATRÓN** `dist_vwap_pct` < `0.178` → IC=+0.161 (n=3914)

  - _Acción_: Kelly boost +0.80€ cuando `dist_vwap_pct` < 0.178 (IC base=+0.137)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.462` → IC=+0.151 (n=1297)

  - _Acción_: Kelly boost +0.76€ cuando `sigma_ewma_delta_pct` > 6.462 (IC base=+0.137)

- **PATRÓN** `volumen_regimen` < `0.8505` → IC=+0.156 (n=2537)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_regimen` < 0.8505 (IC base=+0.137)

- **PATRÓN** `volumen_pendiente_norm` > `0.2952` → IC=+0.169 (n=575)

  - _Acción_: Kelly boost +0.84€ cuando `volumen_pendiente_norm` > 0.2952 (IC base=+0.137)

- **PATRÓN** `volumen_spike_ratio` < `1.8074` → IC=+0.140 (n=2424)

  - _Acción_: Kelly boost +0.70€ cuando `volumen_spike_ratio` < 1.8074 (IC base=+0.137)

- **PATRÓN** `volumen_spike_ratio` > `1.5232` → IC=+0.139 (n=3247)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_spike_ratio` > 1.5232 (IC base=+0.137)

- **PATRÓN** `libro_liquidez` > `6679.82` → IC=+0.194 (n=1725)

  - _Acción_: Kelly boost +0.97€ cuando `libro_liquidez` > 6679.82 (IC base=+0.137)

- **PATRÓN** `ballena_activa_n` < `47.0` → IC=+0.172 (n=1232)

  - _Acción_: Kelly boost +0.86€ cuando `ballena_activa_n` < 47.0 (IC base=+0.137)

### GBM_LATE_15M_MULTIHORIZONTE#SOL#15min
- **PATRÓN** `sigma_h` > `0.0132` → IC=+0.175 (n=1314)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.87€ cuando `sigma_h` > 0.0132 (IC base=+0.123)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.136 (n=4043)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.68€ cuando `hora_utc` > 5.0 (IC base=+0.123)

- **PATRÓN** `ibs_20min` > `0.4722` → IC=+0.206 (n=3941)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.4722 (IC base=+0.123)

- **PATRÓN** `dist_vwap_pct` > `0.797` → IC=+0.213 (n=991)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.797 (IC base=+0.123)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.85` → IC=+0.280 (n=824)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.85 (IC base=+0.123)

- **PATRÓN** `volumen_regimen` < `1.1668` → IC=+0.133 (n=3940)

  - _Acción_: Kelly boost +0.67€ cuando `volumen_regimen` < 1.1668 (IC base=+0.123)

- **PATRÓN** `volumen_regimen` > `0.6208` → IC=+0.126 (n=3939)

  - _Acción_: Kelly boost +0.63€ cuando `volumen_regimen` > 0.6208 (IC base=+0.123)

- **PATRÓN** `volumen_pendiente_norm` < `0.1648` → IC=+0.125 (n=4016)

  - _Acción_: Kelly boost +0.63€ cuando `volumen_pendiente_norm` < 0.1648 (IC base=+0.123)

- **PATRÓN** `volumen_pendiente_norm` > `0.2863` → IC=+0.134 (n=552)

  - _Acción_: Kelly boost +0.67€ cuando `volumen_pendiente_norm` > 0.2863 (IC base=+0.123)

- **PATRÓN** `volumen_spike_ratio` < `1.8139` → IC=+0.129 (n=2553)

  - _Acción_: Kelly boost +0.64€ cuando `volumen_spike_ratio` < 1.8139 (IC base=+0.123)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.128 (n=4696)

  - _Acción_: Kelly boost +0.64€ cuando `libro_spread` < 0.03 (IC base=+0.123)

- **PATRÓN** `libro_liquidez` > `2700.3136` → IC=+0.201 (n=1786)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2700.3136 (IC base=+0.123)

- **PATRÓN** `sigma_h` < `0.0113` → IC=+0.155 (n=3652)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.78€ cuando `sigma_h` < 0.0113 (IC base=+0.126)

- **PATRÓN** `drift_60min` |x|≤ `0.1221` → IC=+0.176 (n=1384)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.88€ cuando `drift_60min` |x|≤ 0.1221 (IC base=+0.126)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.142 (n=4244)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.71€ cuando `hora_utc` > 5.0 (IC base=+0.126)

- **PATRÓN** `ibs_20min` < `0.6429` → IC=+0.221 (n=4152)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6429 (IC base=+0.126)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.202` → IC=+0.148 (n=3671)

  - _Acción_: Kelly boost +0.74€ cuando `sigma_ewma_delta_pct` < 2.202 (IC base=+0.126)

- **PATRÓN** `volumen_regimen` < `1.1845` → IC=+0.131 (n=4150)

  - _Acción_: Kelly boost +0.65€ cuando `volumen_regimen` < 1.1845 (IC base=+0.126)

- **PATRÓN** `volumen_pendiente_norm` > `0.2824` → IC=+0.159 (n=596)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_pendiente_norm` > 0.2824 (IC base=+0.126)

- **PATRÓN** `volumen_spike_ratio` < `1.4477` → IC=+0.140 (n=1319)

  - _Acción_: Kelly boost +0.70€ cuando `volumen_spike_ratio` < 1.4477 (IC base=+0.126)

- **PATRÓN** `volumen_spike_ratio` > `2.5185` → IC=+0.136 (n=1319)

  - _Acción_: Kelly boost +0.68€ cuando `volumen_spike_ratio` > 2.5185 (IC base=+0.126)

- **PATRÓN** `libro_liquidez` > `2596.5926` → IC=+0.195 (n=1881)

  - _Acción_: Kelly boost +0.98€ cuando `libro_liquidez` > 2596.5926 (IC base=+0.126)

### GBM_LATE_15M_MULTIHORIZONTE#XRP#15min
- **PATRÓN** `sigma_h` > `0.0104` → IC=+0.243 (n=3525)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0104 (IC base=+0.223)

- **PATRÓN** `drift_60min` |x|≤ `0.1699` → IC=+0.236 (n=1549)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1699 (IC base=+0.223)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.227 (n=3656)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.223)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.225 (n=3166)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.223)

- **PATRÓN** `ibs_20min` > `0.6667` → IC=+0.250 (n=3520)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.6667 (IC base=+0.223)

- **PATRÓN** `dist_vwap_pct` > `0.1878` → IC=+0.230 (n=2135)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1878 (IC base=+0.223)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.324` → IC=+0.276 (n=882)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.324 (IC base=+0.223)

- **PATRÓN** `volumen_regimen` > `0.6153` → IC=+0.231 (n=3519)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6153 (IC base=+0.223)

- **PATRÓN** `volumen_pendiente_norm` > `0.2392` → IC=+0.260 (n=660)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2392 (IC base=+0.223)

- **PATRÓN** `volumen_spike_ratio` > `2.5332` → IC=+0.237 (n=1147)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.5332 (IC base=+0.223)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.224 (n=4360)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.223)

- **PATRÓN** `libro_liquidez` > `2644.8146` → IC=+0.228 (n=2346)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2644.8146 (IC base=+0.223)

- **PATRÓN** `sigma_h` > `0.0097` → IC=+0.242 (n=3690)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0097 (IC base=+0.236)

- **PATRÓN** `drift_60min` |x|≤ `0.6181` → IC=+0.245 (n=3688)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.6181 (IC base=+0.236)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.249 (n=1812)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.236)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.236 (n=1649)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.236)

- **PATRÓN** `ibs_20min` < `0.0426` → IC=+0.297 (n=1623)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0426 (IC base=+0.236)

- **PATRÓN** `dist_vwap_pct` > `1.2089` → IC=+0.251 (n=307)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.2089 (IC base=+0.236)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.869` → IC=+0.271 (n=691)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.869 (IC base=+0.236)

- **PATRÓN** `volumen_regimen` < `0.7024` → IC=+0.240 (n=1623)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.7024 (IC base=+0.236)

- **PATRÓN** `volumen_regimen` > `1.0494` → IC=+0.242 (n=1672)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0494 (IC base=+0.236)

- **PATRÓN** `volumen_pendiente_norm` > `0.2921` → IC=+0.291 (n=528)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2921 (IC base=+0.236)

- **PATRÓN** `volumen_spike_ratio` < `1.8612` → IC=+0.234 (n=2340)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.8612 (IC base=+0.236)

- **PATRÓN** `volumen_spike_ratio` > `1.5681` → IC=+0.237 (n=3135)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5681 (IC base=+0.236)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.238 (n=4509)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.236)

### GBM_LATE_15M_PYCONFIRMADO
- **PATRÓN** `sigma_h` < `0.0045` → IC=+0.194 (n=1896)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.97€ cuando `sigma_h` < 0.0045 (IC base=+0.151)

- **PATRÓN** `drift_60min` |x|≤ `0.1495` → IC=+0.170 (n=2502)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.85€ cuando `drift_60min` |x|≤ 0.1495 (IC base=+0.151)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.183 (n=2772)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 15.0 (IC base=+0.151)

- **PATRÓN** `ibs_20min` > `0.4131` → IC=+0.197 (n=5079)

  - _Acción_: Kelly boost +0.98€ cuando `ibs_20min` > 0.4131 (IC base=+0.151)

- **PATRÓN** `dist_vwap_pct` > `0.9272` → IC=+0.177 (n=857)

  - _Acción_: Kelly boost +0.89€ cuando `dist_vwap_pct` > 0.9272 (IC base=+0.151)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.441` → IC=+0.213 (n=905)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.441 (IC base=+0.151)

- **PATRÓN** `volumen_regimen` < `0.85` → IC=+0.162 (n=3460)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_regimen` < 0.85 (IC base=+0.151)

- **PATRÓN** `volumen_regimen` > `1.186` → IC=+0.159 (n=1730)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_regimen` > 1.186 (IC base=+0.151)

- **PATRÓN** `volumen_pendiente_norm` > `0.1563` → IC=+0.167 (n=1462)

  - _Acción_: Kelly boost +0.83€ cuando `volumen_pendiente_norm` > 0.1563 (IC base=+0.151)

- **PATRÓN** `volumen_spike_ratio` < `2.5159` → IC=+0.153 (n=5560)

  - _Acción_: Kelly boost +0.77€ cuando `volumen_spike_ratio` < 2.5159 (IC base=+0.151)

- **PATRÓN** `volumen_spike_ratio` > `1.8184` → IC=+0.155 (n=3706)

  - _Acción_: Kelly boost +0.77€ cuando `volumen_spike_ratio` > 1.8184 (IC base=+0.151)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.153 (n=6166)

  - _Acción_: Kelly boost +0.77€ cuando `libro_spread` < 0.02 (IC base=+0.151)

- **PATRÓN** `libro_liquidez` > `7310.8676` → IC=+0.179 (n=2578)

  - _Acción_: Kelly boost +0.90€ cuando `libro_liquidez` > 7310.8676 (IC base=+0.151)

- **PATRÓN** `ibs_20min` < `0.5933` → IC=+0.155 (n=5478)

  - _Acción_: Kelly boost +0.77€ cuando `ibs_20min` < 0.5933 (IC base=+0.102)

- **PATRÓN** `ballena_activa_n` < `43.0` → IC=+0.130 (n=4063)

  - _Acción_: Kelly boost +0.65€ cuando `ballena_activa_n` < 43.0 (IC base=+0.102)

### GBM_LATE_15M_PYCONFIRMADO#BTC#15min
- **PATRÓN** `sigma_h` < `0.0031` → IC=+0.213 (n=482)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0031 (IC base=+0.178)

- **PATRÓN** `drift_60min` |x|≤ `0.0848` → IC=+0.221 (n=482)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0848 (IC base=+0.178)

- **PATRÓN** `hora_utc` > `8.0` → IC=+0.207 (n=1307)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 8.0 (IC base=+0.178)

- **PATRÓN** `ibs_20min` > `0.3279` → IC=+0.221 (n=1290)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.3279 (IC base=+0.178)

- **PATRÓN** `dist_vwap_pct` > `0.193` → IC=+0.207 (n=555)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.193 (IC base=+0.178)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.728` → IC=+0.219 (n=272)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.728 (IC base=+0.178)

- **PATRÓN** `volumen_regimen` < `0.857` → IC=+0.194 (n=963)

  - _Acción_: Kelly boost +0.97€ cuando `volumen_regimen` < 0.857 (IC base=+0.178)

- **PATRÓN** `volumen_pendiente_norm` < `0.149` → IC=+0.180 (n=1529)

  - _Acción_: Kelly boost +0.90€ cuando `volumen_pendiente_norm` < 0.149 (IC base=+0.178)

- **PATRÓN** `volumen_pendiente_norm` > `0.0905` → IC=+0.190 (n=498)

  - _Acción_: Kelly boost +0.95€ cuando `volumen_pendiente_norm` > 0.0905 (IC base=+0.178)

- **PATRÓN** `volumen_spike_ratio` < `2.1671` → IC=+0.190 (n=1251)

  - _Acción_: Kelly boost +0.95€ cuando `volumen_spike_ratio` < 2.1671 (IC base=+0.178)

- **PATRÓN** `volumen_spike_ratio` > `1.4016` → IC=+0.180 (n=1421)

  - _Acción_: Kelly boost +0.90€ cuando `volumen_spike_ratio` > 1.4016 (IC base=+0.178)

- **PATRÓN** `libro_liquidez` > `15255.4821` → IC=+0.205 (n=655)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 15255.4821 (IC base=+0.178)

- **PATRÓN** `sigma_h` < `0.0034` → IC=+0.161 (n=593)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.80€ cuando `sigma_h` < 0.0034 (IC base=+0.086)

- **PATRÓN** `ibs_20min` < `0.2056` → IC=+0.198 (n=780)

  - _Acción_: Kelly boost +0.99€ cuando `ibs_20min` < 0.2056 (IC base=+0.086)

- **PATRÓN** `ballena_activa_n` < `221.0` → IC=+0.152 (n=1164)

  - _Acción_: Kelly boost +0.76€ cuando `ballena_activa_n` < 221.0 (IC base=+0.086)

### GBM_LATE_15M_PYCONFIRMADO#ETH#15min
- **PATRÓN** `sigma_h` < `0.0038` → IC=+0.236 (n=566)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0038 (IC base=+0.147)

- **PATRÓN** `drift_60min` |x|≤ `0.1371` → IC=+0.164 (n=747)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.82€ cuando `drift_60min` |x|≤ 0.1371 (IC base=+0.147)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.163 (n=1764)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.82€ cuando `hora_utc` > 5.0 (IC base=+0.147)

- **PATRÓN** `ibs_20min` > `0.7657` → IC=+0.263 (n=770)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.7657 (IC base=+0.147)

- **PATRÓN** `dist_vwap_pct` > `0.1626` → IC=+0.167 (n=800)

  - _Acción_: Kelly boost +0.84€ cuando `dist_vwap_pct` > 0.1626 (IC base=+0.147)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.089` → IC=+0.197 (n=242)

  - _Acción_: Kelly boost +0.98€ cuando `sigma_ewma_delta_pct` > 10.089 (IC base=+0.147)

- **PATRÓN** `volumen_regimen` < `0.8258` → IC=+0.156 (n=1132)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_regimen` < 0.8258 (IC base=+0.147)

- **PATRÓN** `volumen_pendiente_norm` > `0.27` → IC=+0.197 (n=229)

  - _Acción_: Kelly boost +0.98€ cuando `volumen_pendiente_norm` > 0.27 (IC base=+0.147)

- **PATRÓN** `volumen_spike_ratio` > `1.7716` → IC=+0.164 (n=1117)

  - _Acción_: Kelly boost +0.82€ cuando `volumen_spike_ratio` > 1.7716 (IC base=+0.147)

- **PATRÓN** `libro_liquidez` > `7645.9889` → IC=+0.171 (n=770)

  - _Acción_: Kelly boost +0.85€ cuando `libro_liquidez` > 7645.9889 (IC base=+0.147)

- **PATRÓN** `sigma_h` < `0.0046` → IC=+0.136 (n=751)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.68€ cuando `sigma_h` < 0.0046 (IC base=+0.102)

- **PATRÓN** `ibs_20min` < `0.1918` → IC=+0.202 (n=750)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.1918 (IC base=+0.102)

- **PATRÓN** `volumen_regimen` < `0.6744` → IC=+0.130 (n=750)

  - _Acción_: Kelly boost +0.65€ cuando `volumen_regimen` < 0.6744 (IC base=+0.102)

- **PATRÓN** `libro_liquidez` > `7564.2468` → IC=+0.156 (n=772)

  - _Acción_: Kelly boost +0.78€ cuando `libro_liquidez` > 7564.2468 (IC base=+0.102)

- **PATRÓN** `ballena_activa_n` < `40.0` → IC=+0.141 (n=737)

  - _Acción_: Kelly boost +0.71€ cuando `ballena_activa_n` < 40.0 (IC base=+0.102)

### GBM_LATE_15M_PYCONFIRMADO#SOL#15min
- **PATRÓN** `sigma_h` < `0.0074` → IC=+0.160 (n=507)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.80€ cuando `sigma_h` < 0.0074 (IC base=+0.127)

- **PATRÓN** `sigma_h` > `0.013` → IC=+0.137 (n=508)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.69€ cuando `sigma_h` > 0.013 (IC base=+0.127)

- **PATRÓN** `hora_utc` > `11.0` → IC=+0.161 (n=1073)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.81€ cuando `hora_utc` > 11.0 (IC base=+0.127)

- **PATRÓN** `ibs_20min` > `0.5385` → IC=+0.197 (n=1359)

  - _Acción_: Kelly boost +0.98€ cuando `ibs_20min` > 0.5385 (IC base=+0.127)

- **PATRÓN** `dist_vwap_pct` > `1.0502` → IC=+0.157 (n=269)

  - _Acción_: Kelly boost +0.78€ cuando `dist_vwap_pct` > 1.0502 (IC base=+0.127)

- **PATRÓN** `sigma_ewma_delta_pct` > `4.885` → IC=+0.228 (n=568)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 4.885 (IC base=+0.127)

- **PATRÓN** `volumen_regimen` < `1.0438` → IC=+0.134 (n=1338)

  - _Acción_: Kelly boost +0.67€ cuando `volumen_regimen` < 1.0438 (IC base=+0.127)

- **PATRÓN** `volumen_regimen` > `0.6964` → IC=+0.130 (n=1359)

  - _Acción_: Kelly boost +0.65€ cuando `volumen_regimen` > 0.6964 (IC base=+0.127)

- **PATRÓN** `volumen_pendiente_norm` > `0.2257` → IC=+0.153 (n=266)

  - _Acción_: Kelly boost +0.76€ cuando `volumen_pendiente_norm` > 0.2257 (IC base=+0.127)

- **PATRÓN** `volumen_spike_ratio` < `1.4313` → IC=+0.152 (n=493)

  - _Acción_: Kelly boost +0.76€ cuando `volumen_spike_ratio` < 1.4313 (IC base=+0.127)

- **PATRÓN** `volumen_spike_ratio` > `1.8213` → IC=+0.132 (n=986)

  - _Acción_: Kelly boost +0.66€ cuando `volumen_spike_ratio` > 1.8213 (IC base=+0.127)

- **PATRÓN** `libro_liquidez` > `3057.1568` → IC=+0.150 (n=507)

  - _Acción_: Kelly boost +0.75€ cuando `libro_liquidez` > 3057.1568 (IC base=+0.127)

- **PATRÓN** `ibs_20min` < `0.381` → IC=+0.191 (n=1129)

  - _Acción_: Kelly boost +0.96€ cuando `ibs_20min` < 0.381 (IC base=+0.081)

- **PATRÓN** `libro_liquidez` > `2739.2538` → IC=+0.170 (n=767)

  - _Acción_: Kelly boost +0.85€ cuando `libro_liquidez` > 2739.2538 (IC base=+0.081)

### GBM_LATE_15M_PYCONFIRMADO#XRP#15min
- **PATRÓN** `sigma_h` > `0.014` → IC=+0.223 (n=352)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.014 (IC base=+0.162)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.211 (n=244)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.162)

- **PATRÓN** `ibs_20min` < `0.71` → IC=+0.168 (n=353)

  - _Acción_: Kelly boost +0.84€ cuando `ibs_20min` < 0.71 (IC base=+0.162)

- **PATRÓN** `ibs_20min` > `0.9508` → IC=+0.185 (n=176)

  - _Acción_: Kelly boost +0.93€ cuando `ibs_20min` > 0.9508 (IC base=+0.162)

- **PATRÓN** `dist_vwap_pct` > `0.2434` → IC=+0.174 (n=256)

  - _Acción_: Kelly boost +0.87€ cuando `dist_vwap_pct` > 0.2434 (IC base=+0.162)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.322` → IC=+0.163 (n=87)

  - _Acción_: Kelly boost +0.81€ cuando `sigma_ewma_delta_pct` > 9.322 (IC base=+0.162)

- **PATRÓN** `sigma_ewma_delta_pct` < `5.434` → IC=+0.172 (n=537)

  - _Acción_: Kelly boost +0.86€ cuando `sigma_ewma_delta_pct` < 5.434 (IC base=+0.162)

- **PATRÓN** `volumen_regimen` > `1.1874` → IC=+0.242 (n=176)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.1874 (IC base=+0.162)

- **PATRÓN** `volumen_pendiente_norm` < `0.2473` → IC=+0.181 (n=569)

  - _Acción_: Kelly boost +0.91€ cuando `volumen_pendiente_norm` < 0.2473 (IC base=+0.162)

- **PATRÓN** `volumen_pendiente_norm` > `0.1044` → IC=+0.169 (n=179)

  - _Acción_: Kelly boost +0.84€ cuando `volumen_pendiente_norm` > 0.1044 (IC base=+0.162)

- **PATRÓN** `volumen_spike_ratio` < `2.5669` → IC=+0.182 (n=498)

  - _Acción_: Kelly boost +0.91€ cuando `volumen_spike_ratio` < 2.5669 (IC base=+0.162)

- **PATRÓN** `volumen_spike_ratio` > `1.4391` → IC=+0.168 (n=498)

  - _Acción_: Kelly boost +0.84€ cuando `volumen_spike_ratio` > 1.4391 (IC base=+0.162)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.172 (n=656)

  - _Acción_: Kelly boost +0.86€ cuando `libro_spread` < 0.04 (IC base=+0.162)

- **PATRÓN** `sigma_h` > `0.0103` → IC=+0.185 (n=588)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.92€ cuando `sigma_h` > 0.0103 (IC base=+0.168)

- **PATRÓN** `hora_utc` > `18.0` → IC=+0.224 (n=197)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.168)

- **PATRÓN** `ibs_20min` > `0.0944` → IC=+0.171 (n=588)

  - _Acción_: Kelly boost +0.86€ cuando `ibs_20min` > 0.0944 (IC base=+0.168)

- **PATRÓN** `dist_vwap_pct` > `1.2011` → IC=+0.273 (n=73)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.2011 (IC base=+0.168)

- **PATRÓN** `volumen_regimen` < `1.0546` → IC=+0.186 (n=517)

  - _Acción_: Kelly boost +0.93€ cuando `volumen_regimen` < 1.0546 (IC base=+0.168)

- **PATRÓN** `volumen_pendiente_norm` < `0.1092` → IC=+0.179 (n=553)

  - _Acción_: Kelly boost +0.90€ cuando `volumen_pendiente_norm` < 0.1092 (IC base=+0.168)

- **PATRÓN** `volumen_pendiente_norm` > `0.2383` → IC=+0.209 (n=101)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2383 (IC base=+0.168)

- **PATRÓN** `volumen_spike_ratio` < `1.4792` → IC=+0.217 (n=189)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4792 (IC base=+0.168)

- **PATRÓN** `volumen_spike_ratio` > `2.6577` → IC=+0.181 (n=189)

  - _Acción_: Kelly boost +0.90€ cuando `volumen_spike_ratio` > 2.6577 (IC base=+0.168)

### GBM_LATE_15M_TARDIO
- **PATRÓN** `sigma_h` > `0.0129` → IC=+0.223 (n=9491)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0129 (IC base=+0.180)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.189 (n=29727)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.95€ cuando `hora_utc` > 5.0 (IC base=+0.180)

- **PATRÓN** `ibs_20min` > `0.9643` → IC=+0.298 (n=9501)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9643 (IC base=+0.180)

- **PATRÓN** `dist_vwap_pct` > `0.9648` → IC=+0.214 (n=3209)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.9648 (IC base=+0.180)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.848` → IC=+0.258 (n=7004)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.848 (IC base=+0.180)

- **PATRÓN** `volumen_regimen` < `0.8613` → IC=+0.162 (n=12804)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_regimen` < 0.8613 (IC base=+0.180)

- **PATRÓN** `volumen_pendiente_norm` > `0.2955` → IC=+0.221 (n=3750)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2955 (IC base=+0.180)

- **PATRÓN** `volumen_spike_ratio` > `2.6658` → IC=+0.195 (n=9290)

  - _Acción_: Kelly boost +0.97€ cuando `volumen_spike_ratio` > 2.6658 (IC base=+0.180)

- **PATRÓN** `ballena_activa_n` < `97.0` → IC=+0.198 (n=27126)

  - _Acción_: Kelly boost +0.99€ cuando `ballena_activa_n` < 97.0 (IC base=+0.180)

- **PATRÓN** `sigma_h` < `0.0056` → IC=+0.201 (n=8851)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0056 (IC base=+0.200)

- **PATRÓN** `sigma_h` > `0.0125` → IC=+0.209 (n=8857)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0125 (IC base=+0.200)

- **PATRÓN** `drift_60min` |x|≤ `0.1157` → IC=+0.204 (n=8854)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1157 (IC base=+0.200)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.220 (n=9930)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.200)

- **PATRÓN** `ibs_20min` < `0.49` → IC=+0.252 (n=23382)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.49 (IC base=+0.200)

- **PATRÓN** `dist_vwap_pct` < `0.1984` → IC=+0.183 (n=17111)

  - _Acción_: Kelly boost +0.92€ cuando `dist_vwap_pct` < 0.1984 (IC base=+0.200)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.317` → IC=+0.205 (n=26086)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 3.317 (IC base=+0.200)

- **PATRÓN** `volumen_regimen` < `0.6239` → IC=+0.185 (n=5927)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_regimen` < 0.6239 (IC base=+0.200)

- **PATRÓN** `volumen_pendiente_norm` > `0.2964` → IC=+0.252 (n=3653)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2964 (IC base=+0.200)

- **PATRÓN** `volumen_spike_ratio` > `2.6536` → IC=+0.213 (n=8539)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6536 (IC base=+0.200)

- **PATRÓN** `ballena_activa_n` < `56.0` → IC=+0.222 (n=22491)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 56.0 (IC base=+0.200)

### GBM_LATE_15M_TARDIO#BNB#15min
- **PATRÓN** `sigma_h` > `0.0087` → IC=+0.255 (n=3026)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0087 (IC base=+0.233)

- **PATRÓN** `drift_60min` |x|≤ `0.314` → IC=+0.233 (n=3985)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.314 (IC base=+0.233)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.237 (n=4753)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.233)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.234 (n=3032)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.233)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.312 (n=1800)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.233)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.039` → IC=+0.297 (n=2980)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 2.039 (IC base=+0.233)

- **PATRÓN** `volumen_pendiente_norm` > `0.2339` → IC=+0.280 (n=804)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2339 (IC base=+0.233)

- **PATRÓN** `volumen_spike_ratio` < `1.4538` → IC=+0.231 (n=1465)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4538 (IC base=+0.233)

- **PATRÓN** `volumen_spike_ratio` > `2.3034` → IC=+0.244 (n=1992)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.3034 (IC base=+0.233)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.245 (n=4565)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.233)

- **PATRÓN** `libro_liquidez` > `2067.92` → IC=+0.237 (n=1510)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2067.92 (IC base=+0.233)

- **PATRÓN** `sigma_h` < `0.0109` → IC=+0.265 (n=4188)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0109 (IC base=+0.264)

- **PATRÓN** `drift_60min` |x|≤ `0.1306` → IC=+0.289 (n=1844)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1306 (IC base=+0.264)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.274 (n=1561)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.264)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.265 (n=2800)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.264)

- **PATRÓN** `ibs_20min` < `0.4713` → IC=+0.285 (n=3685)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4713 (IC base=+0.264)

- **PATRÓN** `volumen_pendiente_norm` < `0.1011` → IC=+0.266 (n=3852)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1011 (IC base=+0.264)

- **PATRÓN** `volumen_pendiente_norm` > `0.2933` → IC=+0.289 (n=580)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2933 (IC base=+0.264)

- **PATRÓN** `volumen_spike_ratio` > `2.6493` → IC=+0.275 (n=1349)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6493 (IC base=+0.264)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.270 (n=2712)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.03 (IC base=+0.264)

### GBM_LATE_15M_TARDIO#BTC#15min
- **PATRÓN** `sigma_h` < `0.004` → IC=+0.171 (n=2079)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.86€ cuando `sigma_h` < 0.004 (IC base=+0.138)

- **PATRÓN** `drift_60min` |x|≤ `0.0874` → IC=+0.142 (n=1569)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.71€ cuando `drift_60min` |x|≤ 0.0874 (IC base=+0.138)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.150 (n=4894)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.75€ cuando `hora_utc` > 5.0 (IC base=+0.138)

- **PATRÓN** `ibs_20min` > `0.2856` → IC=+0.197 (n=4201)

  - _Acción_: Kelly boost +0.99€ cuando `ibs_20min` > 0.2856 (IC base=+0.138)

- **PATRÓN** `dist_vwap_pct` > `0.758` → IC=+0.206 (n=768)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.758 (IC base=+0.138)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.994` → IC=+0.170 (n=731)

  - _Acción_: Kelly boost +0.85€ cuando `sigma_ewma_delta_pct` > 10.994 (IC base=+0.138)

- **PATRÓN** `volumen_regimen` < `0.6302` → IC=+0.152 (n=1569)

  - _Acción_: Kelly boost +0.76€ cuando `volumen_regimen` < 0.6302 (IC base=+0.138)

- **PATRÓN** `volumen_regimen` > `1.06` → IC=+0.142 (n=2133)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_regimen` > 1.06 (IC base=+0.138)

- **PATRÓN** `volumen_pendiente_norm` > `0.274` → IC=+0.192 (n=658)

  - _Acción_: Kelly boost +0.96€ cuando `volumen_pendiente_norm` > 0.274 (IC base=+0.138)

- **PATRÓN** `volumen_spike_ratio` < `2.179` → IC=+0.143 (n=4077)

  - _Acción_: Kelly boost +0.72€ cuando `volumen_spike_ratio` < 2.179 (IC base=+0.138)

- **PATRÓN** `volumen_spike_ratio` > `1.5244` → IC=+0.143 (n=4139)

  - _Acción_: Kelly boost +0.72€ cuando `volumen_spike_ratio` > 1.5244 (IC base=+0.138)

- **PATRÓN** `ballena_activa_n` < `281.0` → IC=+0.149 (n=3067)

  - _Acción_: Kelly boost +0.75€ cuando `ballena_activa_n` < 281.0 (IC base=+0.138)

- **PATRÓN** `sigma_h` < `0.0062` → IC=+0.171 (n=3634)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.85€ cuando `sigma_h` < 0.0062 (IC base=+0.150)

- **PATRÓN** `drift_60min` |x|≤ `0.0869` → IC=+0.175 (n=1376)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.87€ cuando `drift_60min` |x|≤ 0.0869 (IC base=+0.150)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.174 (n=1528)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.87€ cuando `hora_utc` > 17.0 (IC base=+0.150)

- **PATRÓN** `ibs_20min` < `0.3191` → IC=+0.236 (n=2750)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3191 (IC base=+0.150)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.989` → IC=+0.153 (n=1937)

  - _Acción_: Kelly boost +0.77€ cuando `sigma_ewma_delta_pct` > 2.989 (IC base=+0.150)

- **PATRÓN** `sigma_ewma_delta_pct` < `6.17` → IC=+0.152 (n=4215)

  - _Acción_: Kelly boost +0.76€ cuando `sigma_ewma_delta_pct` < 6.17 (IC base=+0.150)

- **PATRÓN** `volumen_regimen` < `1.0371` → IC=+0.159 (n=3631)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_regimen` < 1.0371 (IC base=+0.150)

- **PATRÓN** `volumen_pendiente_norm` > `0.2222` → IC=+0.206 (n=754)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2222 (IC base=+0.150)

- **PATRÓN** `volumen_spike_ratio` > `2.138` → IC=+0.162 (n=1819)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_spike_ratio` > 2.138 (IC base=+0.150)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.151 (n=5336)

  - _Acción_: Kelly boost +0.75€ cuando `libro_spread` < 0.01 (IC base=+0.150)

- **PATRÓN** `ballena_activa_n` < `206.0` → IC=+0.191 (n=1323)

  - _Acción_: Kelly boost +0.95€ cuando `ballena_activa_n` < 206.0 (IC base=+0.150)

### GBM_LATE_15M_TARDIO#DOGE#15min
- **PATRÓN** `sigma_h` > `0.0122` → IC=+0.238 (n=2155)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0122 (IC base=+0.222)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.232 (n=4981)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.222)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.223 (n=4222)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.222)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.295 (n=1763)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.222)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.847` → IC=+0.307 (n=1067)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.847 (IC base=+0.222)

- **PATRÓN** `volumen_pendiente_norm` > `0.3511` → IC=+0.240 (n=621)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3511 (IC base=+0.222)

- **PATRÓN** `volumen_spike_ratio` > `1.6182` → IC=+0.228 (n=4650)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.6182 (IC base=+0.222)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.228 (n=5356)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.222)

- **PATRÓN** `libro_liquidez` > `1911.1684` → IC=+0.231 (n=2148)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1911.1684 (IC base=+0.222)

- **PATRÓN** `sigma_h` < `0.0083` → IC=+0.246 (n=2016)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0083 (IC base=+0.243)

- **PATRÓN** `sigma_h` > `0.0127` → IC=+0.244 (n=1528)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0127 (IC base=+0.243)

- **PATRÓN** `drift_60min` |x|≤ `0.1879` → IC=+0.260 (n=2016)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1879 (IC base=+0.243)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.264 (n=1736)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.243)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.246 (n=2086)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.243)

- **PATRÓN** `ibs_20min` < `0.0722` → IC=+0.294 (n=1528)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0722 (IC base=+0.243)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.832` → IC=+0.305 (n=465)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.832 (IC base=+0.243)

- **PATRÓN** `volumen_pendiente_norm` > `0.349` → IC=+0.291 (n=682)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.349 (IC base=+0.243)

- **PATRÓN** `volumen_spike_ratio` > `3.318` → IC=+0.260 (n=1483)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 3.318 (IC base=+0.243)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.249 (n=1996)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.243)

- **PATRÓN** `libro_liquidez` > `1997.882` → IC=+0.254 (n=1528)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1997.882 (IC base=+0.243)

### GBM_LATE_15M_TARDIO#ETH#15min
- **PATRÓN** `sigma_h` < `0.004` → IC=+0.185 (n=1645)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.93€ cuando `sigma_h` < 0.004 (IC base=+0.139)

- **PATRÓN** `drift_60min` |x|≤ `0.3694` → IC=+0.146 (n=4336)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.73€ cuando `drift_60min` |x|≤ 0.3694 (IC base=+0.139)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.149 (n=5117)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.75€ cuando `hora_utc` > 5.0 (IC base=+0.139)

- **PATRÓN** `ibs_20min` > `0.8729` → IC=+0.264 (n=1644)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8729 (IC base=+0.139)

- **PATRÓN** `dist_vwap_pct` > `0.1556` → IC=+0.169 (n=2400)

  - _Acción_: Kelly boost +0.84€ cuando `dist_vwap_pct` > 0.1556 (IC base=+0.139)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.066` → IC=+0.174 (n=725)

  - _Acción_: Kelly boost +0.87€ cuando `sigma_ewma_delta_pct` > 11.066 (IC base=+0.139)

- **PATRÓN** `volumen_regimen` < `0.6127` → IC=+0.159 (n=1644)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_regimen` < 0.6127 (IC base=+0.139)

- **PATRÓN** `volumen_pendiente_norm` > `0.2816` → IC=+0.206 (n=651)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2816 (IC base=+0.139)

- **PATRÓN** `volumen_spike_ratio` < `1.5223` → IC=+0.150 (n=2123)

  - _Acción_: Kelly boost +0.75€ cuando `volumen_spike_ratio` < 1.5223 (IC base=+0.139)

- **PATRÓN** `volumen_spike_ratio` > `2.1672` → IC=+0.149 (n=2187)

  - _Acción_: Kelly boost +0.74€ cuando `volumen_spike_ratio` > 2.1672 (IC base=+0.139)

- **PATRÓN** `libro_liquidez` > `5969.8027` → IC=+0.229 (n=2234)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 5969.8027 (IC base=+0.139)

- **PATRÓN** `ballena_activa_n` < `85.0` → IC=+0.140 (n=3226)

  - _Acción_: Kelly boost +0.70€ cuando `ballena_activa_n` < 85.0 (IC base=+0.139)

- **PATRÓN** `sigma_h` < `0.0084` → IC=+0.172 (n=4219)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.86€ cuando `sigma_h` < 0.0084 (IC base=+0.154)

- **PATRÓN** `drift_60min` |x|≤ `0.4749` → IC=+0.164 (n=4219)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.82€ cuando `drift_60min` |x|≤ 0.4749 (IC base=+0.154)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.180 (n=1551)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.90€ cuando `hora_utc` > 17.0 (IC base=+0.154)

- **PATRÓN** `ibs_20min` < `0.3468` → IC=+0.239 (n=2813)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3468 (IC base=+0.154)

- **PATRÓN** `dist_vwap_pct` < `0.1757` → IC=+0.161 (n=4044)

  - _Acción_: Kelly boost +0.80€ cuando `dist_vwap_pct` < 0.1757 (IC base=+0.154)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.007` → IC=+0.156 (n=846)

  - _Acción_: Kelly boost +0.78€ cuando `sigma_ewma_delta_pct` > 9.007 (IC base=+0.154)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.043` → IC=+0.157 (n=3690)

  - _Acción_: Kelly boost +0.79€ cuando `sigma_ewma_delta_pct` < 3.043 (IC base=+0.154)

- **PATRÓN** `volumen_regimen` < `0.6812` → IC=+0.170 (n=1858)

  - _Acción_: Kelly boost +0.85€ cuando `volumen_regimen` < 0.6812 (IC base=+0.154)

- **PATRÓN** `volumen_pendiente_norm` > `0.2929` → IC=+0.196 (n=547)

  - _Acción_: Kelly boost +0.98€ cuando `volumen_pendiente_norm` > 0.2929 (IC base=+0.154)

- **PATRÓN** `volumen_spike_ratio` < `2.214` → IC=+0.159 (n=3603)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_spike_ratio` < 2.214 (IC base=+0.154)

- **PATRÓN** `volumen_spike_ratio` > `1.5335` → IC=+0.159 (n=3658)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_spike_ratio` > 1.5335 (IC base=+0.154)

- **PATRÓN** `libro_liquidez` > `6734.0692` → IC=+0.220 (n=1406)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 6734.0692 (IC base=+0.154)

- **PATRÓN** `ballena_activa_n` < `56.0` → IC=+0.184 (n=1385)

  - _Acción_: Kelly boost +0.92€ cuando `ballena_activa_n` < 56.0 (IC base=+0.154)

### GBM_LATE_15M_TARDIO#SOL#15min
- **PATRÓN** `sigma_h` > `0.0101` → IC=+0.147 (n=3342)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.73€ cuando `sigma_h` > 0.0101 (IC base=+0.124)

- **PATRÓN** `hora_utc` > `11.0` → IC=+0.151 (n=3560)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.75€ cuando `hora_utc` > 11.0 (IC base=+0.124)

- **PATRÓN** `ibs_20min` > `0.5185` → IC=+0.211 (n=4475)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.5185 (IC base=+0.124)

- **PATRÓN** `dist_vwap_pct` > `1.0634` → IC=+0.199 (n=815)

  - _Acción_: Kelly boost +0.99€ cuando `dist_vwap_pct` > 1.0634 (IC base=+0.124)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.214` → IC=+0.268 (n=1278)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.214 (IC base=+0.124)

- **PATRÓN** `volumen_regimen` < `1.2099` → IC=+0.129 (n=5008)

  - _Acción_: Kelly boost +0.64€ cuando `volumen_regimen` < 1.2099 (IC base=+0.124)

- **PATRÓN** `volumen_pendiente_norm` < `0.0769` → IC=+0.124 (n=4540)

  - _Acción_: Kelly boost +0.62€ cuando `volumen_pendiente_norm` < 0.0769 (IC base=+0.124)

- **PATRÓN** `volumen_pendiente_norm` > `0.2828` → IC=+0.162 (n=631)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_pendiente_norm` > 0.2828 (IC base=+0.124)

- **PATRÓN** `volumen_spike_ratio` < `2.5379` → IC=+0.128 (n=4894)

  - _Acción_: Kelly boost +0.64€ cuando `volumen_spike_ratio` < 2.5379 (IC base=+0.124)

- **PATRÓN** `libro_liquidez` > `2467.834` → IC=+0.226 (n=2270)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2467.834 (IC base=+0.124)

- **PATRÓN** `sigma_h` < `0.0114` → IC=+0.161 (n=4119)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.81€ cuando `sigma_h` < 0.0114 (IC base=+0.140)

- **PATRÓN** `drift_60min` |x|≤ `0.1441` → IC=+0.151 (n=1561)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.76€ cuando `drift_60min` |x|≤ 0.1441 (IC base=+0.140)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.153 (n=4837)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.76€ cuando `hora_utc` > 5.0 (IC base=+0.140)

- **PATRÓN** `ibs_20min` < `0.5385` → IC=+0.248 (n=4120)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.5385 (IC base=+0.140)

- **PATRÓN** `dist_vwap_pct` < `0.2306` → IC=+0.154 (n=4350)

  - _Acción_: Kelly boost +0.77€ cuando `dist_vwap_pct` < 0.2306 (IC base=+0.140)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.042` → IC=+0.166 (n=4554)

  - _Acción_: Kelly boost +0.83€ cuando `sigma_ewma_delta_pct` < 3.042 (IC base=+0.140)

- **PATRÓN** `volumen_regimen` < `1.1927` → IC=+0.146 (n=4680)

  - _Acción_: Kelly boost +0.73€ cuando `volumen_regimen` < 1.1927 (IC base=+0.140)

- **PATRÓN** `volumen_pendiente_norm` > `0.2853` → IC=+0.205 (n=604)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2853 (IC base=+0.140)

- **PATRÓN** `volumen_spike_ratio` < `1.4464` → IC=+0.168 (n=1494)

  - _Acción_: Kelly boost +0.84€ cuando `volumen_spike_ratio` < 1.4464 (IC base=+0.140)

- **PATRÓN** `volumen_spike_ratio` > `2.5408` → IC=+0.149 (n=1494)

  - _Acción_: Kelly boost +0.75€ cuando `volumen_spike_ratio` > 2.5408 (IC base=+0.140)

- **PATRÓN** `libro_liquidez` > `2628.0169` → IC=+0.228 (n=1560)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2628.0169 (IC base=+0.140)

### GBM_LATE_15M_TARDIO#XRP#15min
- **PATRÓN** `sigma_h` > `0.0106` → IC=+0.253 (n=4568)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0106 (IC base=+0.234)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.239 (n=4778)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.234)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.237 (n=4081)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.234)

- **PATRÓN** `ibs_20min` > `0.9882` → IC=+0.297 (n=1523)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9882 (IC base=+0.234)

- **PATRÓN** `dist_vwap_pct` > `0.2063` → IC=+0.248 (n=2272)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2063 (IC base=+0.234)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.829` → IC=+0.298 (n=840)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.829 (IC base=+0.234)

- **PATRÓN** `volumen_regimen` < `1.2127` → IC=+0.236 (n=4568)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.2127 (IC base=+0.234)

- **PATRÓN** `volumen_regimen` > `0.6372` → IC=+0.240 (n=4568)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6372 (IC base=+0.234)

- **PATRÓN** `volumen_pendiente_norm` > `0.2968` → IC=+0.263 (n=584)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2968 (IC base=+0.234)

- **PATRÓN** `volumen_spike_ratio` > `2.5706` → IC=+0.257 (n=1493)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.5706 (IC base=+0.234)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.235 (n=2764)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.234)

- **PATRÓN** `libro_liquidez` > `2662.322` → IC=+0.235 (n=3045)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2662.322 (IC base=+0.234)

- **PATRÓN** `sigma_h` > `0.024` → IC=+0.268 (n=1586)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.024 (IC base=+0.246)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.252 (n=4485)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 7.0 (IC base=+0.246)

- **PATRÓN** `ibs_20min` < `0.1408` → IC=+0.302 (n=2094)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.1408 (IC base=+0.246)

- **PATRÓN** `dist_vwap_pct` > `1.2041` → IC=+0.251 (n=577)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.2041 (IC base=+0.246)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.752` → IC=+0.281 (n=861)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.752 (IC base=+0.246)

- **PATRÓN** `volumen_regimen` < `0.6346` → IC=+0.249 (n=1586)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6346 (IC base=+0.246)

- **PATRÓN** `volumen_regimen` > `1.2178` → IC=+0.270 (n=1586)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2178 (IC base=+0.246)

- **PATRÓN** `volumen_pendiente_norm` > `0.2912` → IC=+0.309 (n=651)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2912 (IC base=+0.246)

- **PATRÓN** `volumen_spike_ratio` > `1.5562` → IC=+0.249 (n=4053)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5562 (IC base=+0.246)

- **PATRÓN** `libro_liquidez` > `2998.9479` → IC=+0.248 (n=1586)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2998.9479 (IC base=+0.246)

### GBM_LATE_5M
- **PATRÓN** `sigma_h` < `0.0109` → IC=+0.236 (n=6952)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0109 (IC base=+0.229)

- **PATRÓN** `drift_60min` |x|≤ `0.5516` → IC=+0.235 (n=7899)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.5516 (IC base=+0.229)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.236 (n=7937)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.229)

- **PATRÓN** `ibs_20min` > `0.9282` → IC=+0.261 (n=2633)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9282 (IC base=+0.229)

- **PATRÓN** `dist_vwap_pct` < `0.9772` → IC=+0.235 (n=6414)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.9772 (IC base=+0.229)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.427` → IC=+0.239 (n=2650)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.427 (IC base=+0.229)

- **PATRÓN** `volumen_regimen` < `0.7044` → IC=+0.237 (n=2451)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.7044 (IC base=+0.229)

- **PATRÓN** `volumen_regimen` > `0.8782` → IC=+0.232 (n=3712)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.8782 (IC base=+0.229)

- **PATRÓN** `volumen_pendiente_norm` > `0.1654` → IC=+0.242 (n=2212)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1654 (IC base=+0.229)

- **PATRÓN** `volumen_spike_ratio` < `1.4534` → IC=+0.239 (n=2593)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4534 (IC base=+0.229)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.233 (n=5514)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.229)

- **PATRÓN** `libro_liquidez` > `3757.86` → IC=+0.239 (n=5265)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3757.86 (IC base=+0.229)

- **PATRÓN** `sigma_h` < `0.0048` → IC=+0.229 (n=1918)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0048 (IC base=+0.210)

- **PATRÓN** `sigma_h` > `0.0077` → IC=+0.212 (n=3836)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0077 (IC base=+0.210)

- **PATRÓN** `drift_60min` |x|≤ `0.5411` → IC=+0.218 (n=5752)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.5411 (IC base=+0.210)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.225 (n=1961)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.210)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.217 (n=2599)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.210)

- **PATRÓN** `ibs_20min` < `0.7273` → IC=+0.216 (n=5752)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.7273 (IC base=+0.210)

- **PATRÓN** `dist_vwap_pct` > `0.721` → IC=+0.215 (n=986)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.721 (IC base=+0.210)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.665` → IC=+0.222 (n=5252)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 3.665 (IC base=+0.210)

- **PATRÓN** `volumen_regimen` < `1.2533` → IC=+0.207 (n=5097)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.2533 (IC base=+0.210)

- **PATRÓN** `volumen_regimen` > `0.7256` → IC=+0.201 (n=4553)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.7256 (IC base=+0.210)

- **PATRÓN** `volumen_pendiente_norm` < `0.1001` → IC=+0.212 (n=5319)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1001 (IC base=+0.210)

- **PATRÓN** `volumen_pendiente_norm` > `0.2295` → IC=+0.213 (n=1156)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2295 (IC base=+0.210)

- **PATRÓN** `volumen_spike_ratio` < `1.5506` → IC=+0.214 (n=2494)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5506 (IC base=+0.210)

- **PATRÓN** `volumen_spike_ratio` > `1.8396` → IC=+0.220 (n=3779)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8396 (IC base=+0.210)

### GBM_LATE_5M#BTC#5min
- **PATRÓN** `sigma_h` < `0.0048` → IC=+0.287 (n=678)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0048 (IC base=+0.277)

- **PATRÓN** `drift_60min` |x|≤ `0.0893` → IC=+0.301 (n=339)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0893 (IC base=+0.277)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.285 (n=509)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.277)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.278 (n=1018)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 17.0 (IC base=+0.277)

- **PATRÓN** `ibs_20min` < `0.242` → IC=+0.297 (n=446)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.242 (IC base=+0.277)

- **PATRÓN** `dist_vwap_pct` < `0.2022` → IC=+0.291 (n=941)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.2022 (IC base=+0.277)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.118` → IC=+0.303 (n=115)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 10.118 (IC base=+0.277)

- **PATRÓN** `volumen_regimen` < `1.2269` → IC=+0.286 (n=1013)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.2269 (IC base=+0.277)

- **PATRÓN** `volumen_regimen` > `0.8786` → IC=+0.289 (n=675)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.8786 (IC base=+0.277)

- **PATRÓN** `volumen_pendiente_norm` > `0.2844` → IC=+0.346 (n=147)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2844 (IC base=+0.277)

- **PATRÓN** `volumen_spike_ratio` < `2.4917` → IC=+0.288 (n=1008)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.4917 (IC base=+0.277)

- **PATRÓN** `libro_liquidez` > `15090.3367` → IC=+0.285 (n=459)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 15090.3367 (IC base=+0.277)

- **PATRÓN** `sigma_h` < `0.0033` → IC=+0.258 (n=535)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0033 (IC base=+0.169)

- **PATRÓN** `drift_60min` |x|≤ `0.3961` → IC=+0.185 (n=1598)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.93€ cuando `drift_60min` |x|≤ 0.3961 (IC base=+0.169)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.211 (n=590)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.169)

- **PATRÓN** `hora_utc` < `5.0` → IC=+0.170 (n=598)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.85€ cuando `hora_utc` < 5.0 (IC base=+0.169)

- **PATRÓN** `ibs_20min` < `0.1379` → IC=+0.189 (n=703)

  - _Acción_: Kelly boost +0.95€ cuando `ibs_20min` < 0.1379 (IC base=+0.169)

- **PATRÓN** `dist_vwap_pct` > `0.7103` → IC=+0.175 (n=149)

  - _Acción_: Kelly boost +0.88€ cuando `dist_vwap_pct` > 0.7103 (IC base=+0.169)

- **PATRÓN** `dist_vwap_pct` < `0.2156` → IC=+0.170 (n=1668)

  - _Acción_: Kelly boost +0.85€ cuando `dist_vwap_pct` < 0.2156 (IC base=+0.169)

- **PATRÓN** `sigma_ewma_delta_pct` < `6.361` → IC=+0.189 (n=1573)

  - _Acción_: Kelly boost +0.94€ cuando `sigma_ewma_delta_pct` < 6.361 (IC base=+0.169)

- **PATRÓN** `volumen_regimen` < `1.0935` → IC=+0.184 (n=1407)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_regimen` < 1.0935 (IC base=+0.169)

- **PATRÓN** `volumen_pendiente_norm` > `0.1525` → IC=+0.189 (n=486)

  - _Acción_: Kelly boost +0.94€ cuando `volumen_pendiente_norm` > 0.1525 (IC base=+0.169)

- **PATRÓN** `volumen_spike_ratio` < `2.508` → IC=+0.176 (n=1591)

  - _Acción_: Kelly boost +0.88€ cuando `volumen_spike_ratio` < 2.508 (IC base=+0.169)

- **PATRÓN** `volumen_spike_ratio` > `1.8093` → IC=+0.174 (n=1060)

  - _Acción_: Kelly boost +0.87€ cuando `volumen_spike_ratio` > 1.8093 (IC base=+0.169)

- **PATRÓN** `ballena_activa_n` < `704.0` → IC=+0.186 (n=1552)

  - _Acción_: Kelly boost +0.93€ cuando `ballena_activa_n` < 704.0 (IC base=+0.169)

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
- **PATRÓN** `sigma_h` < `0.0076` → IC=+0.227 (n=1878)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0076 (IC base=+0.216)

- **PATRÓN** `drift_60min` |x|≤ `0.4798` → IC=+0.224 (n=2128)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.4798 (IC base=+0.216)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.243 (n=748)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.216)

- **PATRÓN** `ibs_20min` < `0.4702` → IC=+0.231 (n=1419)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4702 (IC base=+0.216)

- **PATRÓN** `ibs_20min` > `0.8321` → IC=+0.216 (n=710)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8321 (IC base=+0.216)

- **PATRÓN** `dist_vwap_pct` < `0.4349` → IC=+0.228 (n=2135)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.4349 (IC base=+0.216)

- **PATRÓN** `sigma_ewma_delta_pct` < `6.228` → IC=+0.222 (n=2165)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 6.228 (IC base=+0.216)

- **PATRÓN** `volumen_regimen` < `0.8618` → IC=+0.218 (n=1419)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8618 (IC base=+0.216)

- **PATRÓN** `volumen_regimen` > `1.0645` → IC=+0.220 (n=965)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0645 (IC base=+0.216)

- **PATRÓN** `volumen_pendiente_norm` < `0.2261` → IC=+0.217 (n=2359)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.2261 (IC base=+0.216)

- **PATRÓN** `volumen_pendiente_norm` > `0.1582` → IC=+0.220 (n=604)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1582 (IC base=+0.216)

- **PATRÓN** `volumen_spike_ratio` < `1.4017` → IC=+0.235 (n=695)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4017 (IC base=+0.216)

- **PATRÓN** `volumen_spike_ratio` > `1.4931` → IC=+0.216 (n=1858)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.4931 (IC base=+0.216)

- **PATRÓN** `sigma_h` < `0.0045` → IC=+0.246 (n=574)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0045 (IC base=+0.202)

- **PATRÓN** `drift_60min` |x|≤ `0.5159` → IC=+0.216 (n=1715)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.5159 (IC base=+0.202)

- **PATRÓN** `hora_utc` > `16.0` → IC=+0.214 (n=639)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 16.0 (IC base=+0.202)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.211 (n=1230)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.202)

- **PATRÓN** `ibs_20min` > `0.7406` → IC=+0.216 (n=572)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.7406 (IC base=+0.202)

- **PATRÓN** `dist_vwap_pct` > `0.7318` → IC=+0.215 (n=342)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7318 (IC base=+0.202)

- **PATRÓN** `sigma_ewma_delta_pct` < `4.188` → IC=+0.207 (n=1566)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 4.188 (IC base=+0.202)

- **PATRÓN** `volumen_regimen` < `0.6359` → IC=+0.214 (n=572)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6359 (IC base=+0.202)

- **PATRÓN** `volumen_regimen` > `0.7167` → IC=+0.207 (n=1532)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.7167 (IC base=+0.202)

- **PATRÓN** `volumen_pendiente_norm` > `0.0731` → IC=+0.223 (n=706)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0731 (IC base=+0.202)

- **PATRÓN** `volumen_spike_ratio` < `2.4725` → IC=+0.205 (n=1680)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.4725 (IC base=+0.202)

- **PATRÓN** `volumen_spike_ratio` > `1.7713` → IC=+0.204 (n=1120)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.7713 (IC base=+0.202)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.207 (n=2203)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.202)

- **PATRÓN** `libro_liquidez` > `5261.8397` → IC=+0.215 (n=1715)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 5261.8397 (IC base=+0.202)

- **PATRÓN** `ballena_activa_n` < `96.0` → IC=+0.207 (n=1712)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 96.0 (IC base=+0.202)

### GBM_LATE_5M#SOL#5min
- **PATRÓN** `sigma_h` < `0.0106` → IC=+0.243 (n=939)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0106 (IC base=+0.232)

- **PATRÓN** `sigma_h` > `0.0135` → IC=+0.245 (n=469)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0135 (IC base=+0.232)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.261 (n=1262)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.232)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.309 (n=470)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.232)

- **PATRÓN** `dist_vwap_pct` > `1.0964` → IC=+0.257 (n=290)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.0964 (IC base=+0.232)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.165` → IC=+0.288 (n=357)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.165 (IC base=+0.232)

- **PATRÓN** `volumen_regimen` < `0.6408` → IC=+0.258 (n=469)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6408 (IC base=+0.232)

- **PATRÓN** `volumen_regimen` > `1.2457` → IC=+0.233 (n=469)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2457 (IC base=+0.232)

- **PATRÓN** `volumen_pendiente_norm` < `0.1062` → IC=+0.234 (n=1295)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1062 (IC base=+0.232)

- **PATRÓN** `volumen_pendiente_norm` > `0.2787` → IC=+0.257 (n=204)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2787 (IC base=+0.232)

- **PATRÓN** `volumen_spike_ratio` < `2.5383` → IC=+0.239 (n=1373)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.5383 (IC base=+0.232)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.233 (n=1573)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.232)

- **PATRÓN** `libro_liquidez` > `3398.8602` → IC=+0.255 (n=1257)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3398.8602 (IC base=+0.232)

- **PATRÓN** `sigma_h` > `0.008` → IC=+0.247 (n=1099)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.008 (IC base=+0.236)

- **PATRÓN** `drift_60min` |x|≤ `0.6726` → IC=+0.245 (n=1098)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.6726 (IC base=+0.236)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.238 (n=1010)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.236)

- **PATRÓN** `hora_utc` < `10.0` → IC=+0.252 (n=760)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 10.0 (IC base=+0.236)

- **PATRÓN** `ibs_20min` < `0.7347` → IC=+0.260 (n=1099)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.7347 (IC base=+0.236)

- **PATRÓN** `dist_vwap_pct` > `0.5623` → IC=+0.237 (n=389)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.5623 (IC base=+0.236)

- **PATRÓN** `dist_vwap_pct` < `1.1991` → IC=+0.242 (n=1244)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 1.1991 (IC base=+0.236)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.069` → IC=+0.254 (n=1038)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 3.069 (IC base=+0.236)

- **PATRÓN** `volumen_regimen` > `0.6576` → IC=+0.239 (n=1098)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6576 (IC base=+0.236)

- **PATRÓN** `volumen_pendiente_norm` < `0.0809` → IC=+0.244 (n=942)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0809 (IC base=+0.236)

- **PATRÓN** `volumen_spike_ratio` < `1.488` → IC=+0.246 (n=357)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.488 (IC base=+0.236)

- **PATRÓN** `volumen_spike_ratio` > `1.8767` → IC=+0.258 (n=713)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8767 (IC base=+0.236)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.247 (n=1237)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.236)

- **PATRÓN** `libro_liquidez` > `4650.3581` → IC=+0.269 (n=366)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 4650.3581 (IC base=+0.236)

### GBM_LATE_60M
- **PATRÓN** `hora_utc` > `16.0` → IC=+0.122 (n=1500)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.61€ cuando `hora_utc` > 16.0 (IC base=+0.091)

- **PATRÓN** `ibs_20min` > `0.4286` → IC=+0.150 (n=3201)

  - _Acción_: Kelly boost +0.75€ cuando `ibs_20min` > 0.4286 (IC base=+0.091)

- **PATRÓN** `dist_vwap_pct` > `0.8778` → IC=+0.198 (n=494)

  - _Acción_: Kelly boost +0.99€ cuando `dist_vwap_pct` > 0.8778 (IC base=+0.091)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.176` → IC=+0.158 (n=693)

  - _Acción_: Kelly boost +0.79€ cuando `sigma_ewma_delta_pct` > 10.176 (IC base=+0.091)

- **PATRÓN** `volumen_pendiente_norm` > `0.2773` → IC=+0.134 (n=449)

  - _Acción_: Kelly boost +0.67€ cuando `volumen_pendiente_norm` > 0.2773 (IC base=+0.091)

- **PATRÓN** `sigma_h` > `0.0074` → IC=+0.146 (n=1835)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.73€ cuando `sigma_h` > 0.0074 (IC base=+0.122)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.139 (n=2515)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.69€ cuando `hora_utc` > 7.0 (IC base=+0.122)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.123 (n=2518)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.62€ cuando `hora_utc` < 15.0 (IC base=+0.122)

- **PATRÓN** `ibs_20min` < `0.5693` → IC=+0.200 (n=2677)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.5693 (IC base=+0.122)

- **PATRÓN** `dist_vwap_pct` < `0.1644` → IC=+0.130 (n=2359)

  - _Acción_: Kelly boost +0.65€ cuando `dist_vwap_pct` < 0.1644 (IC base=+0.122)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.538` → IC=+0.145 (n=1191)

  - _Acción_: Kelly boost +0.72€ cuando `sigma_ewma_delta_pct` > 2.538 (IC base=+0.122)

- **PATRÓN** `sigma_ewma_delta_pct` < `5.272` → IC=+0.140 (n=2723)

  - _Acción_: Kelly boost +0.70€ cuando `sigma_ewma_delta_pct` < 5.272 (IC base=+0.122)

- **PATRÓN** `volumen_regimen` > `1.1074` → IC=+0.152 (n=782)

  - _Acción_: Kelly boost +0.76€ cuando `volumen_regimen` > 1.1074 (IC base=+0.122)

- **PATRÓN** `volumen_pendiente_norm` > `0.2258` → IC=+0.213 (n=518)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2258 (IC base=+0.122)

- **PATRÓN** `volumen_spike_ratio` < `1.4269` → IC=+0.144 (n=864)

  - _Acción_: Kelly boost +0.72€ cuando `volumen_spike_ratio` < 1.4269 (IC base=+0.122)

- **PATRÓN** `volumen_spike_ratio` > `1.8278` → IC=+0.145 (n=1726)

  - _Acción_: Kelly boost +0.72€ cuando `volumen_spike_ratio` > 1.8278 (IC base=+0.122)

### GBM_LATE_60M#BTC#60min
- **FILTRO** `ibs_20min` < `0.5692` → IC=-0.122 (n=366)

  - _Acción_: SKIP cuando `ibs_20min` < 0.5692
  - _Potencial_: sin este filtro IC_bueno=+0.159 (n=746)

- **PATRÓN** `sigma_h` < `0.0058` → IC=+0.123 (n=764)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.61€ cuando `sigma_h` < 0.0058 (IC base=+0.066)

- **PATRÓN** `ibs_20min` > `0.5692` → IC=+0.159 (n=746)

  - _Acción_: Kelly boost +0.80€ cuando `ibs_20min` > 0.5692 (IC base=+0.066)

- **PATRÓN** `dist_vwap_pct` > `0.3201` → IC=+0.185 (n=255)

  - _Acción_: Kelly boost +0.92€ cuando `dist_vwap_pct` > 0.3201 (IC base=+0.066)

- **PATRÓN** `ibs_20min` < `0.0617` → IC=+0.247 (n=358)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0617 (IC base=+0.062)

- **PATRÓN** `volumen_pendiente_norm` > `0.2123` → IC=+0.171 (n=165)

  - _Acción_: Kelly boost +0.85€ cuando `volumen_pendiente_norm` > 0.2123 (IC base=+0.062)

### GBM_LATE_60M#ETH#60min
- **PATRÓN** `sigma_h` < `0.0045` → IC=+0.153 (n=401)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.76€ cuando `sigma_h` < 0.0045 (IC base=+0.066)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.121 (n=452)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.61€ cuando `hora_utc` > 15.0 (IC base=+0.066)

- **PATRÓN** `ibs_20min` > `0.5189` → IC=+0.160 (n=786)

  - _Acción_: Kelly boost +0.80€ cuando `ibs_20min` > 0.5189 (IC base=+0.066)

- **PATRÓN** `dist_vwap_pct` > `0.1928` → IC=+0.161 (n=373)

  - _Acción_: Kelly boost +0.81€ cuando `dist_vwap_pct` > 0.1928 (IC base=+0.066)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.996` → IC=+0.170 (n=192)

  - _Acción_: Kelly boost +0.85€ cuando `sigma_ewma_delta_pct` > 11.996 (IC base=+0.066)

- **PATRÓN** `ibs_20min` < `0.3041` → IC=+0.232 (n=446)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3041 (IC base=+0.058)

- **PATRÓN** `volumen_pendiente_norm` > `0.2047` → IC=+0.139 (n=128)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_pendiente_norm` > 0.2047 (IC base=+0.058)

### GBM_LATE_60M#SOL#60min
- **PATRÓN** `ibs_20min` > `0.7143` → IC=+0.146 (n=685)

  - _Acción_: Kelly boost +0.73€ cuando `ibs_20min` > 0.7143 (IC base=+0.046)

- **PATRÓN** `dist_vwap_pct` > `0.7698` → IC=+0.171 (n=244)

  - _Acción_: Kelly boost +0.85€ cuando `dist_vwap_pct` > 0.7698 (IC base=+0.046)

- **PATRÓN** `sigma_h` < `0.0103` → IC=+0.179 (n=481)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.90€ cuando `sigma_h` < 0.0103 (IC base=+0.106)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.146 (n=258)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.73€ cuando `hora_utc` > 17.0 (IC base=+0.106)

- **PATRÓN** `ibs_20min` < `0.5116` → IC=+0.204 (n=690)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.5116 (IC base=+0.106)

- **PATRÓN** `dist_vwap_pct` < `0.2261` → IC=+0.155 (n=688)

  - _Acción_: Kelly boost +0.78€ cuando `dist_vwap_pct` < 0.2261 (IC base=+0.106)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.052` → IC=+0.232 (n=106)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 6.052 (IC base=+0.106)

- **PATRÓN** `volumen_regimen` > `1.1221` → IC=+0.190 (n=230)

  - _Acción_: Kelly boost +0.95€ cuando `volumen_regimen` > 1.1221 (IC base=+0.106)

- **PATRÓN** `volumen_pendiente_norm` > `0.281` → IC=+0.197 (n=87)

  - _Acción_: Kelly boost +0.98€ cuando `volumen_pendiente_norm` > 0.281 (IC base=+0.106)

- **PATRÓN** `volumen_spike_ratio` > `2.6098` → IC=+0.147 (n=219)

  - _Acción_: Kelly boost +0.74€ cuando `volumen_spike_ratio` > 2.6098 (IC base=+0.106)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.134 (n=378)

  - _Acción_: Kelly boost +0.67€ cuando `libro_spread` < 0.03 (IC base=+0.106)

### GBM_LATE_60M#XRP#60min
- **PATRÓN** `sigma_h` > `0.0155` → IC=+0.424 (n=51)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0155 (IC base=+0.291)

- **PATRÓN** `hora_utc` < `18.0` → IC=+0.312 (n=163)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 18.0 (IC base=+0.291)

- **PATRÓN** `ibs_20min` < `0.9332` → IC=+0.303 (n=135)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.9332 (IC base=+0.291)

- **PATRÓN** `ibs_20min` > `0.5481` → IC=+0.313 (n=153)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.5481 (IC base=+0.291)

- **PATRÓN** `dist_vwap_pct` > `0.3156` → IC=+0.380 (n=90)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.3156 (IC base=+0.291)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.04` → IC=+0.310 (n=114)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 2.04 (IC base=+0.291)

- **PATRÓN** `volumen_regimen` < `0.8379` → IC=+0.309 (n=103)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8379 (IC base=+0.291)

- **PATRÓN** `volumen_regimen` > `0.6767` → IC=+0.313 (n=137)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6767 (IC base=+0.291)

- **PATRÓN** `volumen_pendiente_norm` > `0.1841` → IC=+0.337 (n=41)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1841 (IC base=+0.291)

- **PATRÓN** `volumen_spike_ratio` < `3.0062` → IC=+0.317 (n=151)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 3.0062 (IC base=+0.291)

- **PATRÓN** `volumen_spike_ratio` > `1.6536` → IC=+0.296 (n=150)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.6536 (IC base=+0.291)

- **PATRÓN** `libro_spread` < `0.07` → IC=+0.301 (n=179)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.07 (IC base=+0.291)

- **PATRÓN** `libro_liquidez` > `1582.85` → IC=+0.337 (n=102)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1582.85 (IC base=+0.291)

- **PATRÓN** `sigma_h` < `0.0092` → IC=+0.348 (n=77)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0092 (IC base=+0.321)

- **PATRÓN** `sigma_h` > `0.0085` → IC=+0.319 (n=175)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0085 (IC base=+0.321)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.360 (n=176)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 7.0 (IC base=+0.321)

- **PATRÓN** `ibs_20min` < `0.0552` → IC=+0.352 (n=59)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0552 (IC base=+0.321)

- **PATRÓN** `ibs_20min` > `0.2914` → IC=+0.340 (n=117)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.2914 (IC base=+0.321)

- **PATRÓN** `sigma_ewma_delta_pct` > `4.769` → IC=+0.385 (n=50)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 4.769 (IC base=+0.321)

- **PATRÓN** `volumen_regimen` > `0.8603` → IC=+0.365 (n=117)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.8603 (IC base=+0.321)

- **PATRÓN** `volumen_pendiente_norm` > `0.2934` → IC=+0.423 (n=24)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2934 (IC base=+0.321)

- **PATRÓN** `volumen_spike_ratio` < `1.5307` → IC=+0.350 (n=58)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5307 (IC base=+0.321)

- **PATRÓN** `volumen_spike_ratio` > `3.2201` → IC=+0.367 (n=58)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 3.2201 (IC base=+0.321)

- **PATRÓN** `libro_spread` < `0.05` → IC=+0.335 (n=101)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.05 (IC base=+0.321)

- **PATRÓN** `libro_liquidez` > `1636.99` → IC=+0.369 (n=59)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1636.99 (IC base=+0.321)

### GBM_LATE_60M_FADE
- **FILTRO** `hora_utc` > `7.0` → IC=-0.310 (n=98)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 7.0
  - _Potencial_: sin este filtro IC_bueno=-0.200 (n=348)

- **FILTRO** `dist_vwap_pct` > `0.2624` → IC=-0.289 (n=17)

  - _Acción_: SKIP cuando `dist_vwap_pct` > 0.2624
  - _Potencial_: sin este filtro IC_bueno=-0.222 (n=422)

- **FILTRO** `volumen_regimen` < `0.8856` → IC=-0.308 (n=144)

  - _Acción_: SKIP cuando `volumen_regimen` < 0.8856
  - _Potencial_: sin este filtro IC_bueno=-0.183 (n=295)

- **FILTRO** `hora_utc` > `10.0` → IC=-0.301 (n=204)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 10.0
  - _Potencial_: sin este filtro IC_bueno=-0.214 (n=208)

- **FILTRO** `dist_vwap_pct` > `0.4684` → IC=-0.405 (n=19)

  - _Acción_: SKIP cuando `dist_vwap_pct` > 0.4684
  - _Potencial_: sin este filtro IC_bueno=-0.259 (n=376)

- **FILTRO** `sigma_ewma_delta_pct` > `9.214` → IC=-0.288 (n=31)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 9.214
  - _Potencial_: sin este filtro IC_bueno=-0.255 (n=381)

- **FILTRO** `volumen_pendiente_norm` > `0.0437` → IC=-0.382 (n=32)

  - _Acción_: SKIP cuando `volumen_pendiente_norm` > 0.0437
  - _Potencial_: sin este filtro IC_bueno=-0.238 (n=284)

### GBM_LATE_60M_FADE#BTC#60min
- **FILTRO** `hora_utc` > `8.0` → IC=-0.306 (n=34)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 8.0
  - _Potencial_: sin este filtro IC_bueno=-0.225 (n=107)

- **FILTRO** `ibs_20min` < `0.0588` → IC=-0.311 (n=35)

  - _Acción_: SKIP cuando `ibs_20min` < 0.0588
  - _Potencial_: sin este filtro IC_bueno=-0.222 (n=106)

- **FILTRO** `sigma_h` < `0.0036` → IC=-0.262 (n=82)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0036
  - _Potencial_: sin este filtro IC_bueno=-0.226 (n=82)

- **FILTRO** `volumen_regimen` > `0.805` → IC=-0.309 (n=40)

  - _Acción_: SKIP cuando `volumen_regimen` > 0.805
  - _Potencial_: sin este filtro IC_bueno=-0.222 (n=124)

- **FILTRO** `libro_liquidez` < `5658.7751` → IC=-0.268 (n=123)

  - _Acción_: SKIP cuando `libro_liquidez` < 5658.7751
  - _Potencial_: sin este filtro IC_bueno=-0.174 (n=41)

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
  - _Potencial_: sin este filtro IC_bueno=-0.271 (n=107)

- **FILTRO** `dist_vwap_pct` > `0.134` → IC=-0.311 (n=35)

  - _Acción_: SKIP cuando `dist_vwap_pct` > 0.134
  - _Potencial_: sin este filtro IC_bueno=-0.293 (n=109)

- **FILTRO** `volumen_spike_ratio` > `2.5392` → IC=-0.328 (n=27)

  - _Acción_: SKIP cuando `volumen_spike_ratio` > 2.5392
  - _Potencial_: sin este filtro IC_bueno=-0.298 (n=82)

- **FILTRO** `volumen_spike_ratio` < `1.4507` → IC=-0.362 (n=27)

  - _Acción_: SKIP cuando `volumen_spike_ratio` < 1.4507
  - _Potencial_: sin este filtro IC_bueno=-0.286 (n=82)

- **FILTRO** `libro_spread` > `0.02` → IC=-0.324 (n=15)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=-0.294 (n=129)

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

- **FILTRO** `libro_spread` > `0.06` → IC=-0.250 (n=30)

  - _Acción_: SKIP cuando `libro_spread` > 0.06
  - _Potencial_: sin este filtro IC_bueno=-0.242 (n=126)

- **FILTRO** `dist_vwap_pct` > `0.2836` → IC=-0.357 (n=19)

  - _Acción_: SKIP cuando `dist_vwap_pct` > 0.2836
  - _Potencial_: sin este filtro IC_bueno=-0.197 (n=64)

- **FILTRO** `volumen_regimen` < `0.9792` → IC=-0.431 (n=27)

  - _Acción_: SKIP cuando `volumen_regimen` < 0.9792
  - _Potencial_: sin este filtro IC_bueno=-0.138 (n=56)

### GBM_LATE_60M_PYCONFIRMADO
- **PATRÓN** `sigma_h` > `0.0108` → IC=+0.266 (n=352)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0108 (IC base=+0.167)

- **PATRÓN** `hora_utc` > `16.0` → IC=+0.186 (n=479)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.93€ cuando `hora_utc` > 16.0 (IC base=+0.167)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.172 (n=397)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.86€ cuando `hora_utc` < 6.0 (IC base=+0.167)

- **PATRÓN** `ibs_20min` > `0.6782` → IC=+0.205 (n=1052)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.6782 (IC base=+0.167)

- **PATRÓN** `dist_vwap_pct` > `0.9204` → IC=+0.312 (n=168)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.9204 (IC base=+0.167)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.046` → IC=+0.196 (n=251)

  - _Acción_: Kelly boost +0.98€ cuando `sigma_ewma_delta_pct` > 10.046 (IC base=+0.167)

- **PATRÓN** `volumen_regimen` < `0.6221` → IC=+0.182 (n=341)

  - _Acción_: Kelly boost +0.91€ cuando `volumen_regimen` < 0.6221 (IC base=+0.167)

- **PATRÓN** `volumen_regimen` > `1.1935` → IC=+0.188 (n=341)

  - _Acción_: Kelly boost +0.94€ cuando `volumen_regimen` > 1.1935 (IC base=+0.167)

- **PATRÓN** `volumen_pendiente_norm` < `0.0691` → IC=+0.190 (n=810)

  - _Acción_: Kelly boost +0.95€ cuando `volumen_pendiente_norm` < 0.0691 (IC base=+0.167)

- **PATRÓN** `volumen_pendiente_norm` > `0.2728` → IC=+0.177 (n=156)

  - _Acción_: Kelly boost +0.89€ cuando `volumen_pendiente_norm` > 0.2728 (IC base=+0.167)

- **PATRÓN** `volumen_spike_ratio` < `1.5217` → IC=+0.205 (n=415)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5217 (IC base=+0.167)

### GBM_LATE_60M_PYCONFIRMADO#BTC#60min
- **FILTRO** `ibs_20min` < `0.7184` → IC=-0.159 (n=89)

  - _Acción_: SKIP cuando `ibs_20min` < 0.7184
  - _Potencial_: sin este filtro IC_bueno=+0.129 (n=270)

- **PATRÓN** `ibs_20min` > `0.7184` → IC=+0.129 (n=270)

  - _Acción_: Kelly boost +0.64€ cuando `ibs_20min` > 0.7184 (IC base=+0.057)

- **PATRÓN** `dist_vwap_pct` > `0.3381` → IC=+0.236 (n=89)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.3381 (IC base=+0.057)

- **PATRÓN** `ibs_20min` < `0.2613` → IC=+0.138 (n=490)

  - _Acción_: Kelly boost +0.69€ cuando `ibs_20min` < 0.2613 (IC base=+0.076)

### GBM_LATE_60M_PYCONFIRMADO#ETH#60min
- **FILTRO** `ibs_20min` > `0.1566` → IC=-0.175 (n=161)

  - _Acción_: SKIP cuando `ibs_20min` > 0.1566
  - _Potencial_: sin este filtro IC_bueno=+0.084 (n=315)

- **PATRÓN** `sigma_h` > `0.003` → IC=+0.151 (n=273)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.75€ cuando `sigma_h` > 0.003 (IC base=+0.131)

- **PATRÓN** `drift_60min` |x|≤ `0.0845` → IC=+0.138 (n=92)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.69€ cuando `drift_60min` |x|≤ 0.0845 (IC base=+0.131)

- **PATRÓN** `hora_utc` > `18.0` → IC=+0.150 (n=101)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.75€ cuando `hora_utc` > 18.0 (IC base=+0.131)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.144 (n=99)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.72€ cuando `hora_utc` < 6.0 (IC base=+0.131)

- **PATRÓN** `ibs_20min` > `0.7994` → IC=+0.176 (n=245)

  - _Acción_: Kelly boost +0.88€ cuando `ibs_20min` > 0.7994 (IC base=+0.131)

- **PATRÓN** `dist_vwap_pct` > `0.8551` → IC=+0.167 (n=46)

  - _Acción_: Kelly boost +0.83€ cuando `dist_vwap_pct` > 0.8551 (IC base=+0.131)

- **PATRÓN** `dist_vwap_pct` < `0.1167` → IC=+0.153 (n=217)

  - _Acción_: Kelly boost +0.76€ cuando `dist_vwap_pct` < 0.1167 (IC base=+0.131)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.237` → IC=+0.131 (n=63)

  - _Acción_: Kelly boost +0.65€ cuando `sigma_ewma_delta_pct` > 11.237 (IC base=+0.131)

- **PATRÓN** `sigma_ewma_delta_pct` < `9.063` → IC=+0.149 (n=283)

  - _Acción_: Kelly boost +0.75€ cuando `sigma_ewma_delta_pct` < 9.063 (IC base=+0.131)

- **PATRÓN** `volumen_regimen` < `0.6141` → IC=+0.170 (n=92)

  - _Acción_: Kelly boost +0.85€ cuando `volumen_regimen` < 0.6141 (IC base=+0.131)

- **PATRÓN** `volumen_regimen` > `1.1774` → IC=+0.156 (n=91)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_regimen` > 1.1774 (IC base=+0.131)

- **PATRÓN** `volumen_pendiente_norm` < `0.052` → IC=+0.183 (n=228)

  - _Acción_: Kelly boost +0.91€ cuando `volumen_pendiente_norm` < 0.052 (IC base=+0.131)

- **PATRÓN** `volumen_spike_ratio` < `1.7069` → IC=+0.175 (n=164)

  - _Acción_: Kelly boost +0.87€ cuando `volumen_spike_ratio` < 1.7069 (IC base=+0.131)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.139 (n=225)

  - _Acción_: Kelly boost +0.69€ cuando `libro_spread` < 0.01 (IC base=+0.131)

- **PATRÓN** `libro_liquidez` > `1704.1785` → IC=+0.176 (n=273)

  - _Acción_: Kelly boost +0.88€ cuando `libro_liquidez` > 1704.1785 (IC base=+0.131)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.059` → IC=+0.131 (n=82)

  - _Acción_: Kelly boost +0.65€ cuando `sigma_ewma_delta_pct` > 11.059 (IC base=-0.004)

### GBM_LATE_60M_PYCONFIRMADO#SOL#60min
- **FILTRO** `dist_vwap_pct` > `0.1978` → IC=-0.160 (n=48)

  - _Acción_: SKIP cuando `dist_vwap_pct` > 0.1978
  - _Potencial_: sin este filtro IC_bueno=-0.053 (n=204)

- **FILTRO** `volumen_regimen` < `0.9456` → IC=-0.141 (n=126)

  - _Acción_: SKIP cuando `volumen_regimen` < 0.9456
  - _Potencial_: sin este filtro IC_bueno=-0.008 (n=126)

- **PATRÓN** `sigma_h` > `0.0129` → IC=+0.358 (n=125)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0129 (IC base=+0.283)

- **PATRÓN** `hora_utc` > `12.0` → IC=+0.313 (n=260)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 12.0 (IC base=+0.283)

- **PATRÓN** `ibs_20min` > `0.6119` → IC=+0.302 (n=372)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.6119 (IC base=+0.283)

- **PATRÓN** `dist_vwap_pct` > `1.0445` → IC=+0.403 (n=70)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.0445 (IC base=+0.283)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.017` → IC=+0.358 (n=111)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.017 (IC base=+0.283)

- **PATRÓN** `volumen_regimen` < `0.6195` → IC=+0.302 (n=124)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6195 (IC base=+0.283)

- **PATRÓN** `volumen_regimen` > `1.163` → IC=+0.294 (n=124)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.163 (IC base=+0.283)

- **PATRÓN** `volumen_pendiente_norm` < `0.2155` → IC=+0.309 (n=349)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.2155 (IC base=+0.283)

- **PATRÓN** `volumen_pendiente_norm` > `0.092` → IC=+0.318 (n=135)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.092 (IC base=+0.283)

- **PATRÓN** `volumen_spike_ratio` < `1.498` → IC=+0.337 (n=139)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.498 (IC base=+0.283)

- **PATRÓN** `volumen_spike_ratio` > `2.4428` → IC=+0.332 (n=105)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.4428 (IC base=+0.283)

- **PATRÓN** `libro_spread` < `0.05` → IC=+0.287 (n=369)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.05 (IC base=+0.283)

### LATE_WINDOW_5MIN
- **FILTRO** `es_ntm_5min` < `1.0` → IC=-0.132 (n=17)

  - _Acción_: SKIP cuando `es_ntm_5min` < 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.314 (n=267)

- **PATRÓN** `drift_ventana_pct` |x|> `0.5661` → IC=+0.361 (n=63)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.5661 (IC base=+0.303)

- **PATRÓN** `elapsed_s` > `197.1` → IC=+0.342 (n=169)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 197.1 (IC base=+0.303)

- **PATRÓN** `drift_15min` |x|≤ `1.1372` → IC=+0.364 (n=64)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 1.1372 (IC base=+0.303)

- **PATRÓN** `drift_60min` |x|≤ `0.9606` → IC=+0.364 (n=167)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.9606 (IC base=+0.303)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.380 (n=206)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.303)

- **PATRÓN** `ballena_activa_n` < `1039.0` → IC=+0.337 (n=84)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 1039.0 (IC base=+0.303)

- **PATRÓN** `drift_ventana_pct` |x|> `0.3495` → IC=+0.303 (n=191)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.3495 (IC base=+0.287)

- **PATRÓN** `elapsed_s` > `233.3` → IC=+0.349 (n=71)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 233.3 (IC base=+0.287)

- **PATRÓN** `drift_15min` |x|≤ `2.9106` → IC=+0.315 (n=214)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 2.9106 (IC base=+0.287)

- **PATRÓN** `drift_60min` |x|≤ `0.7494` → IC=+0.321 (n=143)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.7494 (IC base=+0.287)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.314 (n=267)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.287)

- **PATRÓN** `ballena_activa_n` < `973.0` → IC=+0.302 (n=94)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 973.0 (IC base=+0.287)

### LATE_WINDOW_5MIN#BTC#5min
- **FILTRO** `es_ntm_5min` < `1.0` → IC=-0.132 (n=17)

  - _Acción_: SKIP cuando `es_ntm_5min` < 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.314 (n=267)

- **PATRÓN** `drift_ventana_pct` |x|> `0.5661` → IC=+0.361 (n=63)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.5661 (IC base=+0.303)

- **PATRÓN** `elapsed_s` > `197.1` → IC=+0.342 (n=169)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 197.1 (IC base=+0.303)

- **PATRÓN** `drift_15min` |x|≤ `1.1372` → IC=+0.364 (n=64)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 1.1372 (IC base=+0.303)

- **PATRÓN** `drift_60min` |x|≤ `0.9606` → IC=+0.364 (n=167)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.9606 (IC base=+0.303)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.380 (n=206)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.303)

- **PATRÓN** `ballena_activa_n` < `1039.0` → IC=+0.337 (n=84)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 1039.0 (IC base=+0.303)

- **PATRÓN** `drift_ventana_pct` |x|> `0.3495` → IC=+0.303 (n=191)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.3495 (IC base=+0.287)

- **PATRÓN** `elapsed_s` > `233.3` → IC=+0.349 (n=71)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 233.3 (IC base=+0.287)

- **PATRÓN** `drift_15min` |x|≤ `2.9106` → IC=+0.315 (n=214)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 2.9106 (IC base=+0.287)

- **PATRÓN** `drift_60min` |x|≤ `0.7494` → IC=+0.321 (n=143)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.7494 (IC base=+0.287)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.314 (n=267)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.287)

- **PATRÓN** `ballena_activa_n` < `973.0` → IC=+0.302 (n=94)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 973.0 (IC base=+0.287)

### LIQUIDACIONES_15M
- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.184 (n=17)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.080 (n=324)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.333 (n=16)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.072 (n=325)

- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.152 (n=21)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.047 (n=2173)

### LIQUIDACIONES_15M#BNB#15min
- **PATRÓN** `py_entrada` > `0.5` → IC=+0.123 (n=157)

  - _Acción_: Kelly boost +0.61€ cuando `py_entrada` > 0.5 (IC base=+0.076)

### LIQUIDACIONES_15M#DOGE#15min
- **FILTRO** `py_entrada` < `0.5` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `py_entrada` < 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.089 (n=261)

- **PATRÓN** `liq_usd_total` > `3403.05` → IC=+0.176 (n=69)

  - _Acción_: Kelly boost +0.88€ cuando `liq_usd_total` > 3403.05 (IC base=+0.075)

- **PATRÓN** `libro_liquidez` > `1974.9484` → IC=+0.190 (n=69)

  - _Acción_: Kelly boost +0.95€ cuando `libro_liquidez` > 1974.9484 (IC base=+0.075)

### LIQUIDACIONES_15M#ETH#15min
- **FILTRO** `liq_usd_total` < `1211.34` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_usd_total` < 1211.34
  - _Potencial_: sin este filtro IC_bueno=-0.104 (n=46)

- **FILTRO** `py_entrada` < `0.425` → IC=-0.309 (n=19)

  - _Acción_: SKIP cuando `py_entrada` < 0.425
  - _Potencial_: sin este filtro IC_bueno=-0.023 (n=42)

- **PATRÓN** `liq_usd_total` > `13068.73` → IC=+0.127 (n=156)

  - _Acción_: Kelly boost +0.63€ cuando `liq_usd_total` > 13068.73 (IC base=+0.058)

- **PATRÓN** `ballena_activa_n` < `48.0` → IC=+0.149 (n=146)

  - _Acción_: Kelly boost +0.74€ cuando `ballena_activa_n` < 48.0 (IC base=+0.058)

### LIQUIDACIONES_15M#SOL#15min
- **FILTRO** `liq_imbalance_60min` |x|≤ `0.9922` → IC=-0.206 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 0.9922
  - _Potencial_: sin este filtro IC_bueno=-0.045 (n=31)

- **FILTRO** `libro_spread` > `0.02` → IC=-0.125 (n=30)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=+0.005 (n=299)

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
  - _Potencial_: sin este filtro IC_bueno=+0.025 (n=4590)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.283 (n=21)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.034 (n=339)

- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.273 (n=64)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.077 (n=296)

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

- **PATRÓN** `py_entrada` < `0.495` → IC=+0.148 (n=373)

  - _Acción_: Kelly boost +0.74€ cuando `py_entrada` < 0.495 (IC base=+0.035)

### LIQUIDACIONES_5M#DOGE#5min
- **PATRÓN** `liq_n` > `3.0` → IC=+0.268 (n=67)

  - _Acción_: Kelly boost +1.00€ cuando `liq_n` > 3.0 (IC base=+0.121)

- **PATRÓN** `liq_usd_total` > `2217.29` → IC=+0.204 (n=79)

  - _Acción_: Kelly boost +1.00€ cuando `liq_usd_total` > 2217.29 (IC base=+0.121)

- **PATRÓN** `hora_utc` < `9.0` → IC=+0.172 (n=120)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.86€ cuando `hora_utc` < 9.0 (IC base=+0.121)

- **PATRÓN** `py_entrada` > `0.5` → IC=+0.128 (n=181)

  - _Acción_: Kelly boost +0.64€ cuando `py_entrada` > 0.5 (IC base=+0.121)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.157 (n=176)

  - _Acción_: Kelly boost +0.79€ cuando `libro_spread` < 0.04 (IC base=+0.121)

### LIQUIDACIONES_5M#ETH#5min
- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.167 (n=16)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.033 (n=1829)

- **FILTRO** `py_entrada` > `0.505` → IC=-0.125 (n=62)

  - _Acción_: SKIP cuando `py_entrada` > 0.505
  - _Potencial_: sin este filtro IC_bueno=+0.037 (n=1783)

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

- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.300 (n=18)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.083 (n=10)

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
  - _Potencial_: sin este filtro IC_bueno=-0.063 (n=1283)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.122 (n=80)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.063 (n=1283)

- **FILTRO** `liq_imbalance` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.010 (n=1801)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.010 (n=1801)

### LIQUIDACIONES_60M#BTC#60min
- **FILTRO** `liq_imbalance` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.082 (n=383)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.082 (n=383)

- **FILTRO** `py_entrada` < `0.43` → IC=-0.159 (n=124)

  - _Acción_: SKIP cuando `py_entrada` < 0.43
  - _Potencial_: sin este filtro IC_bueno=-0.051 (n=274)

- **FILTRO** `py_entrada` > `0.535` → IC=-0.127 (n=73)

  - _Acción_: SKIP cuando `py_entrada` > 0.535
  - _Potencial_: sin este filtro IC_bueno=+0.021 (n=468)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.006 (n=526)

### LIQUIDACIONES_60M#ETH#60min
- **FILTRO** `py_entrada` < `0.445` → IC=-0.135 (n=50)

  - _Acción_: SKIP cuando `py_entrada` < 0.445
  - _Potencial_: sin este filtro IC_bueno=-0.041 (n=368)

### LIQUIDACIONES_60M#SOL#60min
- **FILTRO** `liq_imbalance` |x|≤ `1.0` → IC=-0.125 (n=30)

  - _Acción_: SKIP cuando `liq_imbalance` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.059 (n=517)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.125 (n=30)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.059 (n=517)

- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.044 (n=480)

### LIQUIDACIONES_DEPTH_FASE0
- **FILTRO** `py_entrada` < `0.4` → IC=-0.130 (n=4282)

  - _Acción_: SKIP cuando `py_entrada` < 0.4
  - _Potencial_: sin este filtro IC_bueno=-0.014 (n=11140)

### LIQUIDACIONES_DEPTH_FASE0#BNB#5min
- **FILTRO** `py_entrada` > `0.61` → IC=-0.184 (n=17)

  - _Acción_: SKIP cuando `py_entrada` > 0.61
  - _Potencial_: sin este filtro IC_bueno=-0.051 (n=96)

- **FILTRO** `hora_utc` < `10.0` → IC=-0.194 (n=34)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 10.0
  - _Potencial_: sin este filtro IC_bueno=-0.018 (n=79)

### LIQUIDACIONES_DEPTH_FASE0#BTC#15min
- **FILTRO** `py_entrada` < `0.4` → IC=-0.160 (n=527)

  - _Acción_: SKIP cuando `py_entrada` < 0.4
  - _Potencial_: sin este filtro IC_bueno=-0.009 (n=1268)

### LIQUIDACIONES_DEPTH_FASE0#BTC#5min
- **FILTRO** `py_entrada` > `0.6` → IC=-0.150 (n=430)

  - _Acción_: SKIP cuando `py_entrada` > 0.6
  - _Potencial_: sin este filtro IC_bueno=+0.041 (n=1137)

- **PATRÓN** `py_entrada` < `0.51` → IC=+0.134 (n=530)

  - _Acción_: Kelly boost +0.67€ cuando `py_entrada` < 0.51 (IC base=-0.012)

### LIQUIDACIONES_DEPTH_FASE0#DOGE#15min
- **FILTRO** `py_entrada` < `0.4` → IC=-0.128 (n=229)

  - _Acción_: SKIP cuando `py_entrada` < 0.4
  - _Potencial_: sin este filtro IC_bueno=-0.002 (n=550)

### LIQUIDACIONES_DEPTH_FASE0#DOGE#5min
- **FILTRO** `py_entrada` < `0.43` → IC=-0.125 (n=371)

  - _Acción_: SKIP cuando `py_entrada` < 0.43
  - _Potencial_: sin este filtro IC_bueno=+0.027 (n=406)

### LIQUIDACIONES_DEPTH_FASE0#ETH#5min
- **FILTRO** `py_entrada` < `0.39` → IC=-0.150 (n=281)

  - _Acción_: SKIP cuando `py_entrada` < 0.39
  - _Potencial_: sin este filtro IC_bueno=-0.020 (n=1543)

- **PATRÓN** `py_entrada` < `0.51` → IC=+0.128 (n=417)

  - _Acción_: Kelly boost +0.64€ cuando `py_entrada` < 0.51 (IC base=-0.025)

### LIQUIDACIONES_DEPTH_FASE0#SOL#15min
- **FILTRO** `py_entrada` < `0.39` → IC=-0.152 (n=271)

  - _Acción_: SKIP cuando `py_entrada` < 0.39
  - _Potencial_: sin este filtro IC_bueno=-0.012 (n=1091)

### LIQUIDACIONES_DEPTH_FASE0#SOL#5min
- **FILTRO** `py_entrada` < `0.43` → IC=-0.124 (n=746)

  - _Acción_: SKIP cuando `py_entrada` < 0.43
  - _Potencial_: sin este filtro IC_bueno=+0.034 (n=773)

### LIQUIDACIONES_DEPTH_FASE0#XRP#15min
- **FILTRO** `py_entrada` < `0.43` → IC=-0.127 (n=695)

  - _Acción_: SKIP cuando `py_entrada` < 0.43
  - _Potencial_: sin este filtro IC_bueno=+0.018 (n=734)

### LIQUIDACIONES_DEPTH_FASE0#XRP#5min
- **FILTRO** `py_entrada` < `0.49` → IC=-0.121 (n=1037)

  - _Acción_: SKIP cuando `py_entrada` < 0.49
  - _Potencial_: sin este filtro IC_bueno=+0.029 (n=573)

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
  - _Potencial_: sin este filtro IC_bueno=-0.024 (n=2452)

- **FILTRO** `ballena_activa_n` > `10.0` → IC=-0.162 (n=772)

  - _Acción_: SKIP cuando `ballena_activa_n` > 10.0
  - _Potencial_: sin este filtro IC_bueno=-0.022 (n=2376)

- **FILTRO** `py_entrada` > `0.57` → IC=-0.155 (n=1173)

  - _Acción_: SKIP cuando `py_entrada` > 0.57
  - _Potencial_: sin este filtro IC_bueno=-0.008 (n=3574)

- **FILTRO** `py_entrada` < `0.505` → IC=-0.239 (n=21)

  - _Acción_: SKIP cuando `py_entrada` < 0.505
  - _Potencial_: sin este filtro IC_bueno=-0.044 (n=4726)

### MOMENTUM_IBS_15M_FADE#BTC#15min
- **FILTRO** `hora_utc` < `14.0` → IC=-0.157 (n=135)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 14.0
  - _Potencial_: sin este filtro IC_bueno=-0.083 (n=437)

- **FILTRO** `ballena_activa_n` > `221.0` → IC=-0.269 (n=141)

  - _Acción_: SKIP cuando `ballena_activa_n` > 221.0
  - _Potencial_: sin este filtro IC_bueno=-0.046 (n=430)

- **FILTRO** `ballena_activa_n` > `249.0` → IC=-0.146 (n=445)

  - _Acción_: SKIP cuando `ballena_activa_n` > 249.0
  - _Potencial_: sin este filtro IC_bueno=+0.001 (n=1337)

### MOMENTUM_IBS_15M_FADE#DOGE#15min
- **FILTRO** `ibs_20min` > `0.2997` → IC=-0.155 (n=27)

  - _Acción_: SKIP cuando `ibs_20min` > 0.2997
  - _Potencial_: sin este filtro IC_bueno=+0.054 (n=54)

### MOMENTUM_IBS_15M_FADE#ETH#15min
- **FILTRO** `py_entrada` < `0.395` → IC=-0.230 (n=72)

  - _Acción_: SKIP cuando `py_entrada` < 0.395
  - _Potencial_: sin este filtro IC_bueno=-0.076 (n=262)

- **FILTRO** `ballena_activa_n` > `78.0` → IC=-0.178 (n=113)

  - _Acción_: SKIP cuando `ballena_activa_n` > 78.0
  - _Potencial_: sin este filtro IC_bueno=-0.074 (n=221)

- **FILTRO** `hora_utc` < `7.0` → IC=-0.204 (n=113)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 7.0
  - _Potencial_: sin este filtro IC_bueno=-0.088 (n=394)

- **FILTRO** `ballena_activa_n` > `106.0` → IC=-0.177 (n=122)

  - _Acción_: SKIP cuando `ballena_activa_n` > 106.0
  - _Potencial_: sin este filtro IC_bueno=-0.096 (n=377)

- **FILTRO** `libro_liquidez` < `3289.6249` → IC=-0.180 (n=167)

  - _Acción_: SKIP cuando `libro_liquidez` < 3289.6249
  - _Potencial_: sin este filtro IC_bueno=-0.082 (n=340)

### MOMENTUM_IBS_15M_FADE#SOL#15min
- **FILTRO** `ballena_activa_n` > `6.0` → IC=-0.177 (n=339)

  - _Acción_: SKIP cuando `ballena_activa_n` > 6.0
  - _Potencial_: sin este filtro IC_bueno=-0.007 (n=668)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.192 (n=24)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.061 (n=983)

- **FILTRO** `py_entrada` > `0.585` → IC=-0.189 (n=355)

  - _Acción_: SKIP cuando `py_entrada` > 0.585
  - _Potencial_: sin este filtro IC_bueno=-0.012 (n=1070)

- **FILTRO** `ballena_activa_n` > `27.0` → IC=-0.182 (n=347)

  - _Acción_: SKIP cuando `ballena_activa_n` > 27.0
  - _Potencial_: sin este filtro IC_bueno=-0.015 (n=1069)

### MOMENTUM_IBS_15M_FADE#XRP#15min
- **FILTRO** `hora_utc` < `14.0` → IC=-0.141 (n=76)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 14.0
  - _Potencial_: sin este filtro IC_bueno=+0.010 (n=241)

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
  - _Potencial_: sin este filtro IC_bueno=-0.022 (n=379)

- **PATRÓN** `libro_liquidez` > `4869.6524` → IC=+0.143 (n=239)

  - _Acción_: Kelly boost +0.72€ cuando `libro_liquidez` > 4869.6524 (IC base=+0.066)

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
  - _Potencial_: sin este filtro IC_bueno=-0.003 (n=1063)

- **FILTRO** `py_entrada` > `0.54` → IC=-0.140 (n=245)

  - _Acción_: SKIP cuando `py_entrada` > 0.54
  - _Potencial_: sin este filtro IC_bueno=-0.021 (n=752)

### MOMENTUM_IBS_5M_FADE#ETH#5min
- **FILTRO** `py_entrada` < `0.505` → IC=-0.129 (n=33)

  - _Acción_: SKIP cuando `py_entrada` < 0.505
  - _Potencial_: sin este filtro IC_bueno=-0.001 (n=1458)

- **FILTRO** `py_entrada` > `0.56` → IC=-0.152 (n=303)

  - _Acción_: SKIP cuando `py_entrada` > 0.56
  - _Potencial_: sin este filtro IC_bueno=-0.011 (n=919)

### MOMENTUM_IBS_5M_FADE#SOL#5min
- **FILTRO** `ballena_activa_n` > `22.0` → IC=-0.135 (n=135)

  - _Acción_: SKIP cuando `ballena_activa_n` > 22.0
  - _Potencial_: sin este filtro IC_bueno=-0.029 (n=412)

- **FILTRO** `libro_spread` > `0.02` → IC=-0.231 (n=50)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=-0.036 (n=498)

- **FILTRO** `py_entrada` > `0.575` → IC=-0.211 (n=199)

  - _Acción_: SKIP cuando `py_entrada` > 0.575
  - _Potencial_: sin este filtro IC_bueno=-0.018 (n=614)

- **FILTRO** `ballena_activa_n` > `7.0` → IC=-0.164 (n=266)

  - _Acción_: SKIP cuando `ballena_activa_n` > 7.0
  - _Potencial_: sin este filtro IC_bueno=-0.014 (n=519)

- **FILTRO** `libro_liquidez` < `3320.2225` → IC=-0.144 (n=203)

  - _Acción_: SKIP cuando `libro_liquidez` < 3320.2225
  - _Potencial_: sin este filtro IC_bueno=-0.039 (n=610)

### MOMENTUM_IBS_5M_FADE#XRP#5min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.121 (n=56)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.029 (n=584)

### ORDER_FLOW_5M
- **PATRÓN** `delta_ratio` |x|> `0.4304` → IC=+0.138 (n=838)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +0.69€ cuando `delta_ratio` |x|> 0.4304 (IC base=+0.122)

- **PATRÓN** `hora_utc` < `4.0` → IC=+0.129 (n=659)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.65€ cuando `hora_utc` < 4.0 (IC base=+0.122)

- **PATRÓN** `total_vol_5m` < `472.091` → IC=+0.155 (n=610)

  - _Acción_: Kelly boost +0.78€ cuando `total_vol_5m` < 472.091 (IC base=+0.122)

- **PATRÓN** `libro_liquidez` > `4306.6875` → IC=+0.129 (n=610)

  - _Acción_: Kelly boost +0.65€ cuando `libro_liquidez` > 4306.6875 (IC base=+0.122)

### ORDER_FLOW_5M#BNB#5min
- **PATRÓN** `delta_ratio` |x|> `0.4393` → IC=+0.141 (n=140)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +0.70€ cuando `delta_ratio` |x|> 0.4393 (IC base=+0.135)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.179 (n=191)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.89€ cuando `hora_utc` > 15.0 (IC base=+0.135)

- **PATRÓN** `total_vol_5m` < `287.685` → IC=+0.168 (n=281)

  - _Acción_: Kelly boost +0.84€ cuando `total_vol_5m` < 287.685 (IC base=+0.135)

- **PATRÓN** `libro_spread` < `0.05` → IC=+0.141 (n=416)

  - _Acción_: Kelly boost +0.71€ cuando `libro_spread` < 0.05 (IC base=+0.135)

- **PATRÓN** `libro_liquidez` > `2644.88` → IC=+0.218 (n=140)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2644.88 (IC base=+0.135)

### ORDER_FLOW_5M#DOGE#5min
- **PATRÓN** `delta_ratio` |x|> `0.4373` → IC=+0.149 (n=129)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +0.74€ cuando `delta_ratio` |x|> 0.4373 (IC base=+0.120)

- **PATRÓN** `hora_utc` < `4.0` → IC=+0.156 (n=155)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.78€ cuando `hora_utc` < 4.0 (IC base=+0.120)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.122 (n=456)

  - _Acción_: Kelly boost +0.61€ cuando `libro_spread` < 0.04 (IC base=+0.120)

### ORDER_FLOW_5M#ETH#5min
- **PATRÓN** `delta_ratio` |x|> `0.4156` → IC=+0.159 (n=218)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +0.80€ cuando `delta_ratio` |x|> 0.4156 (IC base=+0.126)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.181 (n=111)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 15.0 (IC base=+0.126)

- **PATRÓN** `total_vol_5m` < `720.2228` → IC=+0.169 (n=288)

  - _Acción_: Kelly boost +0.84€ cuando `total_vol_5m` < 720.2228 (IC base=+0.126)

- **PATRÓN** `ballena_activa_n` < `59.0` → IC=+0.183 (n=118)

  - _Acción_: Kelly boost +0.92€ cuando `ballena_activa_n` < 59.0 (IC base=+0.126)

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
- **PATRÓN** `libro_spread` < `0.01` → IC=+0.132 (n=229)

  - _Acción_: Kelly boost +0.66€ cuando `libro_spread` < 0.01 (IC base=+0.092)

### PRICE_TARGET_GBM
- **FILTRO** `pct_vs_K` |x|> `7.0259` → IC=-0.240 (n=71)

  - _Acción_: SKIP cuando `pct_vs_K` |x|> 7.0259
  - _Potencial_: sin este filtro IC_bueno=-0.048 (n=217)

- **PATRÓN** `sigma_h` < `0.0045` → IC=+0.164 (n=293)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.82€ cuando `sigma_h` < 0.0045 (IC base=-0.031)

### PRICE_TARGET_GBM#ETH#atexpiry
- **PATRÓN** `sigma_h` < `0.0049` → IC=+0.293 (n=90)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0049 (IC base=+0.006)

- **PATRÓN** `pct_vs_K` |x|≤ `2.1541` → IC=+0.231 (n=117)

  - _Acción_: Kelly boost +1.00€ cuando `pct_vs_K` |x|≤ 2.1541 (IC base=+0.006)

### PRICE_TARGET_GBM#ETH#reach
- **FILTRO** `pct_vs_K` |x|> `7.0259` → IC=-0.286 (n=26)

  - _Acción_: SKIP cuando `pct_vs_K` |x|> 7.0259
  - _Potencial_: sin este filtro IC_bueno=-0.037 (n=80)

### PRICE_TARGET_GBM#SOL#atexpiry
- **FILTRO** `sigma_h` > `0.014` → IC=-0.205 (n=76)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.014
  - _Potencial_: sin este filtro IC_bueno=-0.020 (n=148)

### PRICE_TARGET_GBM#SOL#reach
- **FILTRO** `sigma_h` < `0.0156` → IC=-0.192 (n=24)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0156
  - _Potencial_: sin este filtro IC_bueno=+0.033 (n=13)

- **FILTRO** `T_h` < `232.4552` → IC=-0.154 (n=24)

  - _Acción_: SKIP cuando `T_h` < 232.4552
  - _Potencial_: sin este filtro IC_bueno=-0.033 (n=13)

### PRICE_TARGET_GBM_FADE
- **FILTRO** `sigma_h` > `0.0111` → IC=-0.266 (n=327)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0111
  - _Potencial_: sin este filtro IC_bueno=-0.254 (n=637)

- **FILTRO** `T_h` > `65.0572` → IC=-0.268 (n=645)

  - _Acción_: SKIP cuando `T_h` > 65.0572
  - _Potencial_: sin este filtro IC_bueno=-0.238 (n=319)

- **FILTRO** `sigma_h` < `0.0068` → IC=-0.175 (n=312)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0068
  - _Potencial_: sin este filtro IC_bueno=-0.090 (n=634)

- **FILTRO** `T_h` < `71.1632` → IC=-0.149 (n=311)

  - _Acción_: SKIP cuando `T_h` < 71.1632
  - _Potencial_: sin este filtro IC_bueno=-0.103 (n=635)

### PRICE_TARGET_GBM_FADE#BTC#atexpiry
- **FILTRO** `T_h` > `47.1632` → IC=-0.253 (n=237)

  - _Acción_: SKIP cuando `T_h` > 47.1632
  - _Potencial_: sin este filtro IC_bueno=-0.195 (n=80)

- **FILTRO** `sigma_h` < `0.0072` → IC=-0.178 (n=175)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0072
  - _Potencial_: sin este filtro IC_bueno=-0.045 (n=176)

- **FILTRO** `pct_vs_K` |x|> `2.3742` → IC=-0.318 (n=119)

  - _Acción_: SKIP cuando `pct_vs_K` |x|> 2.3742
  - _Potencial_: sin este filtro IC_bueno=-0.004 (n=232)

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
- **FILTRO** `sigma_h` > `0.0068` → IC=-0.330 (n=186)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0068
  - _Potencial_: sin este filtro IC_bueno=-0.287 (n=92)

- **FILTRO** `T_h` > `135.7558` → IC=-0.343 (n=68)

  - _Acción_: SKIP cuando `T_h` > 135.7558
  - _Potencial_: sin este filtro IC_bueno=-0.307 (n=210)

- **FILTRO** `sigma_h` < `0.0066` → IC=-0.132 (n=93)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0066
  - _Potencial_: sin este filtro IC_bueno=-0.071 (n=189)

- **PATRÓN** `pct_vs_K` |x|≤ `2.0379` → IC=+0.167 (n=145)

  - _Acción_: Kelly boost +0.83€ cuando `pct_vs_K` |x|≤ 2.0379 (IC base=-0.091)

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

- **FILTRO** `sigma_h` < `0.0116` → IC=-0.236 (n=127)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0116
  - _Potencial_: sin este filtro IC_bueno=-0.213 (n=127)

- **FILTRO** `T_h` > `61.2181` → IC=-0.240 (n=190)

  - _Acción_: SKIP cuando `T_h` > 61.2181
  - _Potencial_: sin este filtro IC_bueno=-0.182 (n=64)

- **FILTRO** `sigma_h` > `0.0139` → IC=-0.319 (n=70)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0139
  - _Potencial_: sin este filtro IC_bueno=-0.058 (n=136)

### PRICE_TARGET_GBM_FADE#SOL#reach
- **FILTRO** `T_h` < `139.5329` → IC=-0.289 (n=17)

  - _Acción_: SKIP cuando `T_h` < 139.5329
  - _Potencial_: sin este filtro IC_bueno=-0.136 (n=9)

### RESOLUTION_SNIPER
- **PATRÓN** `edge` > `0.106` → IC=+0.454 (n=128)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.106 (IC base=+0.337)

- **PATRÓN** `sigma_h` < `0.0148` → IC=+0.355 (n=143)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0148 (IC base=+0.337)

- **PATRÓN** `sigma_h` > `0.0115` → IC=+0.376 (n=95)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0115 (IC base=+0.337)

- **PATRÓN** `T_h` < `0.3439` → IC=+0.400 (n=48)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.3439 (IC base=+0.337)

- **PATRÓN** `T_h` > `0.4216` → IC=+0.347 (n=129)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 0.4216 (IC base=+0.337)

- **PATRÓN** `dist_50` > `0.4679` → IC=+0.485 (n=65)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.4679 (IC base=+0.337)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.347 (n=155)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.337)

- **PATRÓN** `edge` > `0.098` → IC=+0.424 (n=316)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.098 (IC base=+0.388)

- **PATRÓN** `sigma_h` < `0.0136` → IC=+0.390 (n=316)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0136 (IC base=+0.388)

- **PATRÓN** `sigma_h` > `0.0099` → IC=+0.406 (n=211)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0099 (IC base=+0.388)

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
- **PATRÓN** `edge` > `0.0939` → IC=+0.283 (n=81)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.0939 (IC base=+0.209)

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
- **PATRÓN** `edge` > `0.1338` → IC=+0.488 (n=84)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.1338 (IC base=+0.422)

- **PATRÓN** `sigma_h` < `0.0155` → IC=+0.474 (n=74)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0155 (IC base=+0.422)

- **PATRÓN** `T_h` < `0.8229` → IC=+0.414 (n=56)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.8229 (IC base=+0.422)

- **PATRÓN** `T_h` > `0.5037` → IC=+0.422 (n=75)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 0.5037 (IC base=+0.422)

- **PATRÓN** `dist_50` > `0.3603` → IC=+0.474 (n=75)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.3603 (IC base=+0.422)

- **PATRÓN** `hora_utc` < `14.0` → IC=+0.441 (n=32)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 14.0 (IC base=+0.422)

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
  - _Potencial_: sin este filtro IC_bueno=+0.017 (n=540)

- **FILTRO** `py_entrada` < `0.495` → IC=-0.180 (n=23)

  - _Acción_: SKIP cuando `py_entrada` < 0.495
  - _Potencial_: sin este filtro IC_bueno=+0.079 (n=563)

- **PATRÓN** `streak_estiramiento` < `0.3906` → IC=+0.135 (n=179)

  - _Acción_: Kelly boost +0.68€ cuando `streak_estiramiento` < 0.3906 (IC base=+0.012)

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
- **PATRÓN** `streak_estiramiento` < `0.2958` → IC=+0.144 (n=99)

  - _Acción_: Kelly boost +0.72€ cuando `streak_estiramiento` < 0.2958 (IC base=+0.020)

- **PATRÓN** `hora_utc` > `10.0` → IC=+0.138 (n=161)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.69€ cuando `hora_utc` > 10.0 (IC base=+0.091)

- **PATRÓN** `streak_estiramiento` < `0.3966` → IC=+0.198 (n=137)

  - _Acción_: Kelly boost +0.99€ cuando `streak_estiramiento` < 0.3966 (IC base=+0.091)

### STREAK_FADE_5M#ETH#5min
- **FILTRO** `hora_utc` > `7.0` → IC=-0.192 (n=50)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 7.0
  - _Potencial_: sin este filtro IC_bueno=+0.013 (n=117)

### STREAK_FADE_5M#SOL#5min
- **FILTRO** `py_entrada` > `0.5` → IC=-0.157 (n=33)

  - _Acción_: SKIP cuando `py_entrada` > 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.041 (n=96)

- **FILTRO** `hora_utc` < `12.0` → IC=-0.167 (n=31)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 12.0
  - _Potencial_: sin este filtro IC_bueno=-0.047 (n=73)

- **FILTRO** `py_entrada` > `0.515` → IC=-0.167 (n=19)

  - _Acción_: SKIP cuando `py_entrada` > 0.515
  - _Potencial_: sin este filtro IC_bueno=-0.063 (n=85)

- **FILTRO** `streak_len` > `3.0` → IC=-0.222 (n=16)

  - _Acción_: SKIP cuando `streak_len` > 3.0
  - _Potencial_: sin este filtro IC_bueno=-0.056 (n=88)

### STREAK_FADE_5M#XRP#5min
- **FILTRO** `libro_spread` > `0.02` → IC=-0.152 (n=21)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=-0.042 (n=826)

- **FILTRO** `libro_spread` > `0.03` → IC=-0.122 (n=35)

  - _Acción_: SKIP cuando `libro_spread` > 0.03
  - _Potencial_: sin este filtro IC_bueno=+0.013 (n=888)

### STREAK_FADE_60M
- **FILTRO** `py_entrada` < `0.515` → IC=-0.214 (n=19)

  - _Acción_: SKIP cuando `py_entrada` < 0.515
  - _Potencial_: sin este filtro IC_bueno=+0.115 (n=50)

- **PATRÓN** `py_entrada` > `0.525` → IC=+0.121 (n=27)

  - _Acción_: Kelly boost +0.60€ cuando `py_entrada` > 0.525 (IC base=+0.021)

- **PATRÓN** `streak_estiramiento` < `0.5226` → IC=+0.227 (n=31)

  - _Acción_: Kelly boost +1.00€ cuando `streak_estiramiento` < 0.5226 (IC base=+0.015)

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
  - _Potencial_: sin este filtro IC_bueno=+0.000 (n=16)

- **PATRÓN** `streak_estiramiento` < `0.6439` → IC=+0.220 (n=23)

  - _Acción_: Kelly boost +1.00€ cuando `streak_estiramiento` < 0.6439 (IC base=+0.035)

### STREAK_MOM_5M#ETH#5min
- **FILTRO** `streak_len` > `3.0` → IC=-0.155 (n=27)

  - _Acción_: SKIP cuando `streak_len` > 3.0
  - _Potencial_: sin este filtro IC_bueno=+0.019 (n=1151)

### STREAK_MOM_5M#SOL#5min
- **FILTRO** `py_entrada` < `0.5` → IC=-0.128 (n=41)

  - _Acción_: SKIP cuando `py_entrada` < 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.007 (n=1429)

### STREAK_MOM_5M#XRP#5min
- **FILTRO** `py_entrada` < `0.5` → IC=-0.121 (n=27)

  - _Acción_: SKIP cuando `py_entrada` < 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.007 (n=1244)

- **FILTRO** `streak_len` > `3.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `streak_len` > 3.0
  - _Potencial_: sin este filtro IC_bueno=+0.029 (n=1359)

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
  - _Potencial_: sin este filtro IC_bueno=+0.014 (n=3657)

### UPDOWN_GBM#15min
- **PATRÓN** `sigma_h` < `0.006` → IC=+0.184 (n=2385)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.92€ cuando `sigma_h` < 0.006 (IC base=+0.129)

- **PATRÓN** `drift_60min` |x|≤ `0.2349` → IC=+0.156 (n=7155)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.78€ cuando `drift_60min` |x|≤ 0.2349 (IC base=+0.129)

- **PATRÓN** `drift_15min` |x|≤ `1.1312` → IC=+0.131 (n=7156)

  - _Acción_: Kelly boost +0.65€ cuando `drift_15min` |x|≤ 1.1312 (IC base=+0.129)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0646` → IC=+0.130 (n=7154)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.65€ cuando `delta_ratio_macro` |x|> 0.0646 (IC base=+0.129)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.0986` → IC=+0.137 (n=2264)

  - _Acción_: Kelly boost +0.69€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.0986 (IC base=+0.129)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.139 (n=6617)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.69€ cuando `hora_utc` > 6.0 (IC base=+0.129)

- **PATRÓN** `ibs_15` > `0.5455` → IC=+0.203 (n=6407)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.5455 (IC base=+0.129)

- **PATRÓN** `sigma_ewma_delta_pct` > `18.957` → IC=+0.219 (n=1327)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 18.957 (IC base=+0.129)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.151 (n=3665)

  - _Acción_: Kelly boost +0.76€ cuando `libro_spread` < 0.01 (IC base=+0.129)

- **PATRÓN** `libro_liquidez` > `4297.0863` → IC=+0.171 (n=2385)

  - _Acción_: Kelly boost +0.85€ cuando `libro_liquidez` > 4297.0863 (IC base=+0.129)

### UPDOWN_GBM#60min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.222 (n=16)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.019 (n=2861)

### UPDOWN_GBM#BTC#15min
- **PATRÓN** `sigma_h` < `0.0056` → IC=+0.224 (n=850)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0056 (IC base=+0.205)

- **PATRÓN** `drift_60min` |x|≤ `0.0763` → IC=+0.238 (n=426)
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

- **PATRÓN** `ibs_15` > `0.7002` → IC=+0.272 (n=966)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.7002 (IC base=+0.205)

- **PATRÓN** `dist_vwap_pct` > `0.4105` → IC=+0.227 (n=269)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.4105 (IC base=+0.205)

- **PATRÓN** `dist_vwap_pct` < `0.5699` → IC=+0.209 (n=1089)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5699 (IC base=+0.205)

- **PATRÓN** `sigma_ewma_delta_pct` > `18.095` → IC=+0.280 (n=298)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 18.095 (IC base=+0.205)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.208 (n=1250)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.205)

- **PATRÓN** `libro_liquidez` > `11796.3974` → IC=+0.218 (n=644)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 11796.3974 (IC base=+0.205)

### UPDOWN_GBM#ETH#15min
- **PATRÓN** `sigma_h` < `0.0068` → IC=+0.148 (n=1091)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.74€ cuando `sigma_h` < 0.0068 (IC base=+0.131)

- **PATRÓN** `drift_60min` |x|≤ `0.0668` → IC=+0.148 (n=546)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.74€ cuando `drift_60min` |x|≤ 0.0668 (IC base=+0.131)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0811` → IC=+0.141 (n=1108)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.71€ cuando `delta_ratio_macro` |x|> 0.0811 (IC base=+0.131)

- **PATRÓN** `hora_utc` > `16.0` → IC=+0.148 (n=498)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.74€ cuando `hora_utc` > 16.0 (IC base=+0.131)

- **PATRÓN** `ibs_15` > `0.4753` → IC=+0.218 (n=1240)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.4753 (IC base=+0.131)

- **PATRÓN** `dist_vwap_pct` > `0.1261` → IC=+0.145 (n=767)

  - _Acción_: Kelly boost +0.72€ cuando `dist_vwap_pct` > 0.1261 (IC base=+0.131)

- **PATRÓN** `sigma_ewma_delta_pct` > `21.946` → IC=+0.278 (n=210)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 21.946 (IC base=+0.131)

- **PATRÓN** `libro_liquidez` > `6086.5636` → IC=+0.178 (n=563)

  - _Acción_: Kelly boost +0.89€ cuando `libro_liquidez` > 6086.5636 (IC base=+0.131)

### UPDOWN_GBM#SOL#15min
- **PATRÓN** `ibs_15` > `0.8319` → IC=+0.143 (n=749)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +0.72€ cuando `ibs_15` > 0.8319 (IC base=+0.045)

### UPDOWN_GBM#XRP#15min
- **PATRÓN** `sigma_h` > `0.0116` → IC=+0.140 (n=1778)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.70€ cuando `sigma_h` > 0.0116 (IC base=+0.131)

- **PATRÓN** `drift_60min` |x|≤ `0.24` → IC=+0.169 (n=1778)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.84€ cuando `drift_60min` |x|≤ 0.24 (IC base=+0.131)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0583` → IC=+0.133 (n=1778)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.67€ cuando `delta_ratio_macro` |x|> 0.0583 (IC base=+0.131)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.093` → IC=+0.179 (n=558)

  - _Acción_: Kelly boost +0.89€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.093 (IC base=+0.131)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.135 (n=1625)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.67€ cuando `hora_utc` > 6.0 (IC base=+0.131)

- **PATRÓN** `hora_utc` < `14.0` → IC=+0.135 (n=1566)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.68€ cuando `hora_utc` < 14.0 (IC base=+0.131)

- **PATRÓN** `ibs_15` > `0.6923` → IC=+0.226 (n=1186)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.6923 (IC base=+0.131)

- **PATRÓN** `dist_vwap_pct` > `0.2149` → IC=+0.135 (n=807)

  - _Acción_: Kelly boost +0.68€ cuando `dist_vwap_pct` > 0.2149 (IC base=+0.131)

- **PATRÓN** `sigma_ewma_delta_pct` > `16.758` → IC=+0.181 (n=409)

  - _Acción_: Kelly boost +0.91€ cuando `sigma_ewma_delta_pct` > 16.758 (IC base=+0.131)

### UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD
- **PATRÓN** `sigma_h` > `0.0058` → IC=+0.376 (n=402)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0058 (IC base=+0.360)

- **PATRÓN** `drift_60min` |x|≤ `0.1504` → IC=+0.362 (n=780)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1504 (IC base=+0.360)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1417` → IC=+0.375 (n=592)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.1417 (IC base=+0.360)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.369 (n=927)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 4.0 (IC base=+0.360)

- **PATRÓN** `ibs_15` > `0.7856` → IC=+0.390 (n=886)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.7856 (IC base=+0.360)

- **PATRÓN** `dist_vwap_pct` > `0.2719` → IC=+0.377 (n=387)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2719 (IC base=+0.360)

- **PATRÓN** `dist_vwap_pct` < `0.5705` → IC=+0.362 (n=998)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5705 (IC base=+0.360)

- **PATRÓN** `sigma_ewma_delta_pct` > `18.725` → IC=+0.382 (n=285)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 18.725 (IC base=+0.360)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.363 (n=1068)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.360)

- **PATRÓN** `libro_liquidez` > `9867.9526` → IC=+0.369 (n=402)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 9867.9526 (IC base=+0.360)

### UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min
- **PATRÓN** `sigma_h` < `0.0028` → IC=+0.362 (n=143)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0028 (IC base=+0.357)

- **PATRÓN** `sigma_h` > `0.005` → IC=+0.378 (n=195)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.005 (IC base=+0.357)

- **PATRÓN** `drift_60min` |x|≤ `0.1527` → IC=+0.363 (n=377)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1527 (IC base=+0.357)

- **PATRÓN** `drift_15min` |x|≤ `0.4231` → IC=+0.364 (n=189)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 0.4231 (IC base=+0.357)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2147` → IC=+0.372 (n=194)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2147 (IC base=+0.357)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.373 (n=393)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.357)

- **PATRÓN** `ibs_15` > `0.8021` → IC=+0.377 (n=429)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8021 (IC base=+0.357)

- **PATRÓN** `dist_vwap_pct` > `0.2565` → IC=+0.387 (n=193)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2565 (IC base=+0.357)

- **PATRÓN** `dist_vwap_pct` < `0.5123` → IC=+0.357 (n=482)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5123 (IC base=+0.357)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.506` → IC=+0.372 (n=264)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 6.506 (IC base=+0.357)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.360 (n=556)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.357)

- **PATRÓN** `libro_liquidez` > `8445.1757` → IC=+0.372 (n=429)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 8445.1757 (IC base=+0.357)

- **PATRÓN** `ballena_activa_n` < `396.0` → IC=+0.375 (n=254)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 396.0 (IC base=+0.357)

### UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min
- **PATRÓN** `sigma_h` < `0.007` → IC=+0.365 (n=458)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.007 (IC base=+0.363)

- **PATRÓN** `sigma_h` > `0.0055` → IC=+0.376 (n=305)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0055 (IC base=+0.363)

- **PATRÓN** `drift_60min` |x|≤ `0.1063` → IC=+0.364 (n=306)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1063 (IC base=+0.363)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1252` → IC=+0.383 (n=306)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.1252 (IC base=+0.363)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.102` → IC=+0.376 (n=143)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.102 (IC base=+0.363)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.371 (n=486)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 4.0 (IC base=+0.363)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.371 (n=215)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.363)

- **PATRÓN** `ibs_15` > `0.7557` → IC=+0.400 (n=458)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.7557 (IC base=+0.363)

- **PATRÓN** `dist_vwap_pct` > `0.4613` → IC=+0.371 (n=130)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.4613 (IC base=+0.363)

- **PATRÓN** `sigma_ewma_delta_pct` > `21.848` → IC=+0.389 (n=106)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 21.848 (IC base=+0.363)

- **PATRÓN** `sigma_ewma_delta_pct` < `13.532` → IC=+0.366 (n=422)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 13.532 (IC base=+0.363)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.364 (n=512)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.363)

- **PATRÓN** `libro_liquidez` > `4442.5032` → IC=+0.367 (n=208)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 4442.5032 (IC base=+0.363)

### UPDOWN_GBM_15M_TARDIO
- **FILTRO** `sigma_h` > `0.0081` → IC=-0.206 (n=3264)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0081
  - _Potencial_: sin este filtro IC_bueno=+0.029 (n=3266)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.221 (n=2955)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.021 (n=3575)

- **PATRÓN** `ibs_15` > `0.6306` → IC=+0.276 (n=1415)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.6306 (IC base=-0.089)

- **PATRÓN** `dist_vwap_pct` > `0.117` → IC=+0.207 (n=835)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.117 (IC base=-0.089)

- **PATRÓN** `dist_vwap_pct` < `0.4335` → IC=+0.201 (n=1408)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.4335 (IC base=-0.089)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2272` → IC=+0.271 (n=2198)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2272 (IC base=+0.003)

- **PATRÓN** `ibs_15` < `0.38` → IC=+0.283 (n=6590)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.38 (IC base=+0.003)

- **PATRÓN** `dist_vwap_pct` > `0.7132` → IC=+0.268 (n=950)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7132 (IC base=+0.003)

- **PATRÓN** `ballena_activa_n` < `28.0` → IC=+0.255 (n=4393)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 28.0 (IC base=+0.003)

### UPDOWN_GBM_15M_TARDIO#BTC#15min
- **FILTRO** `sigma_h` < `0.0042` → IC=-0.199 (n=1117)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0042
  - _Potencial_: sin este filtro IC_bueno=-0.172 (n=3354)

- **FILTRO** `hora_utc` < `12.0` → IC=-0.188 (n=2084)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 12.0
  - _Potencial_: sin este filtro IC_bueno=-0.171 (n=2387)

- **FILTRO** `sigma_ewma_delta_pct` > `22.161` → IC=-0.235 (n=620)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 22.161
  - _Potencial_: sin este filtro IC_bueno=-0.170 (n=3851)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.184 (n=112)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.178 (n=4359)

- **FILTRO** `libro_liquidez` < `10112.6928` → IC=-0.194 (n=1475)

  - _Acción_: SKIP cuando `libro_liquidez` < 10112.6928
  - _Potencial_: sin este filtro IC_bueno=-0.171 (n=2996)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1422` → IC=+0.280 (n=225)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1422 (IC base=+0.066)

- **PATRÓN** `ibs_15` > `0.8098` → IC=+0.322 (n=465)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8098 (IC base=+0.066)

- **PATRÓN** `dist_vwap_pct` > `0.1071` → IC=+0.280 (n=339)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1071 (IC base=+0.066)

- **PATRÓN** `dist_vwap_pct` < `0.5565` → IC=+0.286 (n=582)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5565 (IC base=+0.066)

- **PATRÓN** `sigma_ewma_delta_pct` > `17.383` → IC=+0.122 (n=329)

  - _Acción_: Kelly boost +0.61€ cuando `sigma_ewma_delta_pct` > 17.383 (IC base=+0.066)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1558` → IC=+0.226 (n=60)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.1558 (IC base=-0.179)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1389` → IC=+0.256 (n=39)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1389 (IC base=-0.179)

- **PATRÓN** `ibs_15` < `0.6445` → IC=+0.285 (n=91)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.6445 (IC base=-0.179)

- **PATRÓN** `dist_vwap_pct` < `0.0538` → IC=+0.250 (n=74)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.0538 (IC base=-0.179)

- **PATRÓN** `ballena_activa_n` < `381.0` → IC=+0.285 (n=91)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 381.0 (IC base=-0.179)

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

- **PATRÓN** `sigma_h` < `0.0066` → IC=+0.254 (n=1756)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0066 (IC base=+0.235)

- **PATRÓN** `drift_60min` |x|≤ `0.4924` → IC=+0.243 (n=2632)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.4924 (IC base=+0.235)

- **PATRÓN** `drift_15min` |x|≤ `0.8425` → IC=+0.248 (n=2316)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 0.8425 (IC base=+0.235)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2345` → IC=+0.262 (n=881)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2345 (IC base=+0.235)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.243 (n=975)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.235)

- **PATRÓN** `hora_utc` < `5.0` → IC=+0.240 (n=989)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 5.0 (IC base=+0.235)

- **PATRÓN** `ibs_15` < `0.1983` → IC=+0.294 (n=1755)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.1983 (IC base=+0.235)

- **PATRÓN** `dist_vwap_pct` > `0.2466` → IC=+0.249 (n=892)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2466 (IC base=+0.235)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.574` → IC=+0.245 (n=1138)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.574 (IC base=+0.235)

- **PATRÓN** `sigma_ewma_delta_pct` < `12.234` → IC=+0.238 (n=2758)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 12.234 (IC base=+0.235)

### UPDOWN_GBM_15M_TARDIO#SOL#15min
- **FILTRO** `pct_spot_vs_ref` |x|> `0.1568` → IC=-0.293 (n=534)
  - _Por qué funciona_: precio spot lejos de la referencia → señal GBM sobreextiende; riesgo de reversión
  - _Acción_: SKIP cuando `pct_spot_vs_ref` |x|> 0.1568
  - _Potencial_: sin este filtro IC_bueno=-0.163 (n=1037)

- **FILTRO** `drift_60min` |x|> `0.2008` → IC=-0.289 (n=392)
  - _Por qué funciona_: drift fuerte en 1h → el movimiento ya está priceado en Polymarket; edge agotado
  - _Acción_: SKIP cuando `drift_60min` |x|> 0.2008
  - _Potencial_: sin este filtro IC_bueno=-0.180 (n=1179)

- **FILTRO** `drift_15min` |x|> `1.025` → IC=-0.305 (n=392)
  - _Por qué funciona_: drift fuerte en 15min → momentum reciente ya en el precio Polymarket
  - _Acción_: SKIP cuando `drift_15min` |x|> 1.025
  - _Potencial_: sin este filtro IC_bueno=-0.175 (n=1179)

- **FILTRO** `libro_spread` > `0.03` → IC=-0.271 (n=164)

  - _Acción_: SKIP cuando `libro_spread` > 0.03
  - _Potencial_: sin este filtro IC_bueno=-0.200 (n=1407)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1478` → IC=+0.188 (n=46)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.94€ cuando `delta_ratio_macro` |x|> 0.1478 (IC base=-0.208)

- **PATRÓN** `ibs_15` > `0.9231` → IC=+0.380 (n=23)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.9231 (IC base=-0.208)

- **PATRÓN** `dist_vwap_pct` < `0.4298` → IC=+0.158 (n=77)

  - _Acción_: Kelly boost +0.79€ cuando `dist_vwap_pct` < 0.4298 (IC base=-0.208)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2158` → IC=+0.257 (n=360)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2158 (IC base=-0.025)

- **PATRÓN** `ibs_15` < `0.3793` → IC=+0.300 (n=1081)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.3793 (IC base=-0.025)

- **PATRÓN** `dist_vwap_pct` < `0.4722` → IC=+0.256 (n=1157)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.4722 (IC base=-0.025)

### UPDOWN_GBM_15M_TARDIO#XRP#15min
- **FILTRO** `pct_spot_vs_ref` |x|> `0.1205` → IC=-0.278 (n=905)
  - _Por qué funciona_: precio spot lejos de la referencia → señal GBM sobreextiende; riesgo de reversión
  - _Acción_: SKIP cuando `pct_spot_vs_ref` |x|> 0.1205
  - _Potencial_: sin este filtro IC_bueno=-0.161 (n=906)

- **FILTRO** `drift_60min` |x|> `0.1284` → IC=-0.242 (n=614)
  - _Por qué funciona_: drift fuerte en 1h → el movimiento ya está priceado en Polymarket; edge agotado
  - _Acción_: SKIP cuando `drift_60min` |x|> 0.1284
  - _Potencial_: sin este filtro IC_bueno=-0.208 (n=1197)

- **FILTRO** `libro_spread` > `0.04` → IC=-0.258 (n=31)

  - _Acción_: SKIP cuando `libro_spread` > 0.04
  - _Potencial_: sin este filtro IC_bueno=-0.219 (n=1780)

- **PATRÓN** `delta_ratio_macro` |x|> `0.132` → IC=+0.196 (n=21)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.98€ cuando `delta_ratio_macro` |x|> 0.132 (IC base=-0.220)

- **PATRÓN** `ibs_15` > `0.5856` → IC=+0.326 (n=21)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.5856 (IC base=-0.220)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0707` → IC=+0.281 (n=1324)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.0707 (IC base=-0.007)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.0933` → IC=+0.282 (n=490)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.0933 (IC base=-0.007)

- **PATRÓN** `ibs_15` < `0.3333` → IC=+0.295 (n=1485)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.3333 (IC base=-0.007)

- **PATRÓN** `dist_vwap_pct` > `1.0444` → IC=+0.325 (n=204)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.0444 (IC base=-0.007)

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

- **PATRÓN** `dist_vwap_pct` > `0.1929` → IC=+0.131 (n=101)

  - _Acción_: Kelly boost +0.66€ cuando `dist_vwap_pct` > 0.1929 (IC base=+0.050)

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

- **PATRÓN** `dist_vwap_pct` > `0.1929` → IC=+0.131 (n=101)

  - _Acción_: Kelly boost +0.66€ cuando `dist_vwap_pct` > 0.1929 (IC base=+0.050)

### UPDOWN_GBM_IBS_ALTO
- **PATRÓN** `sigma_h` < `0.0036` → IC=+0.295 (n=535)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0036 (IC base=+0.284)

- **PATRÓN** `sigma_h` > `0.0068` → IC=+0.297 (n=535)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0068 (IC base=+0.284)

- **PATRÓN** `drift_60min` |x|≤ `0.0714` → IC=+0.304 (n=704)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0714 (IC base=+0.284)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0666` → IC=+0.287 (n=1599)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.0666 (IC base=+0.284)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.299 (n=1451)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.284)

- **PATRÓN** `ibs_15` > `0.8352` → IC=+0.310 (n=1600)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8352 (IC base=+0.284)

- **PATRÓN** `dist_vwap_pct` > `0.2769` → IC=+0.312 (n=679)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2769 (IC base=+0.284)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.451` → IC=+0.377 (n=348)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.451 (IC base=+0.284)

- **PATRÓN** `libro_liquidez` > `12869.6249` → IC=+0.300 (n=534)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 12869.6249 (IC base=+0.284)

### UPDOWN_GBM_IBS_ALTO#BTC#15min
- **PATRÓN** `sigma_h` < `0.0032` → IC=+0.303 (n=282)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0032 (IC base=+0.276)

- **PATRÓN** `sigma_h` > `0.0061` → IC=+0.278 (n=282)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0061 (IC base=+0.276)

- **PATRÓN** `drift_60min` |x|≤ `0.076` → IC=+0.289 (n=372)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.076 (IC base=+0.276)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2673` → IC=+0.282 (n=282)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2673 (IC base=+0.276)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.2224` → IC=+0.282 (n=513)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.2224 (IC base=+0.276)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.297 (n=776)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.276)

- **PATRÓN** `ibs_15` > `0.8536` → IC=+0.304 (n=754)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8536 (IC base=+0.276)

- **PATRÓN** `dist_vwap_pct` > `0.2619` → IC=+0.301 (n=354)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2619 (IC base=+0.276)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.43` → IC=+0.375 (n=198)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.43 (IC base=+0.276)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.277 (n=1089)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.276)

- **PATRÓN** `libro_liquidez` > `14270.0308` → IC=+0.310 (n=383)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 14270.0308 (IC base=+0.276)

### UPDOWN_GBM_IBS_ALTO#ETH#15min
- **PATRÓN** `sigma_h` < `0.0046` → IC=+0.300 (n=333)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0046 (IC base=+0.294)

- **PATRÓN** `sigma_h` > `0.0056` → IC=+0.302 (n=504)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0056 (IC base=+0.294)

- **PATRÓN** `drift_60min` |x|≤ `0.0515` → IC=+0.328 (n=253)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0515 (IC base=+0.294)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0634` → IC=+0.298 (n=756)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.0634 (IC base=+0.294)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.101` → IC=+0.312 (n=237)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.101 (IC base=+0.294)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.304 (n=726)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.294)

- **PATRÓN** `ibs_15` > `0.8447` → IC=+0.319 (n=756)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8447 (IC base=+0.294)

- **PATRÓN** `dist_vwap_pct` > `0.2918` → IC=+0.318 (n=328)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2918 (IC base=+0.294)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.521` → IC=+0.375 (n=150)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.521 (IC base=+0.294)

### UPDOWN_OU_5M
- **FILTRO** `divergencia_cvd_spot_perp` |x|> `0.106` → IC=-0.168 (n=242)

  - _Acción_: SKIP cuando `divergencia_cvd_spot_perp` |x|> 0.106
  - _Potencial_: sin este filtro IC_bueno=-0.082 (n=120)

- **FILTRO** `ballena_activa_n` > `42.0` → IC=-0.148 (n=248)

  - _Acción_: SKIP cuando `ballena_activa_n` > 42.0
  - _Potencial_: sin este filtro IC_bueno=-0.100 (n=128)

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

- **FILTRO** `ballena_activa_n` > `3.0` → IC=-0.200 (n=38)

  - _Acción_: SKIP cuando `ballena_activa_n` > 3.0
  - _Potencial_: sin este filtro IC_bueno=-0.062 (n=14)

### WEEKLY_PRICE
- **PATRÓN** `ratio` < `0.9868` → IC=+0.250 (n=583)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` < 0.9868 (IC base=+0.121)

- **PATRÓN** `T_h` > `120.9212` → IC=+0.346 (n=3658)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 120.9212 (IC base=+0.326)

- **PATRÓN** `ratio` > `1.0002` → IC=+0.304 (n=1103)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` > 1.0002 (IC base=+0.326)

### WEEKLY_PRICE#BTC
- **PATRÓN** `ratio` < `0.9756` → IC=+0.190 (n=217)

  - _Acción_: Kelly boost +0.95€ cuando `ratio` < 0.9756 (IC base=+0.063)

- **PATRÓN** `T_h` > `111.9836` → IC=+0.312 (n=1378)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 111.9836 (IC base=+0.293)

- **PATRÓN** `ratio` > `1.0419` → IC=+0.449 (n=195)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` > 1.0419 (IC base=+0.293)

### WEEKLY_PRICE#ETH
- **PATRÓN** `ratio` < `0.9775` → IC=+0.361 (n=293)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` < 0.9775 (IC base=+0.185)

- **PATRÓN** `T_h` > `115.2222` → IC=+0.341 (n=1347)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 115.2222 (IC base=+0.310)

- **PATRÓN** `ratio` > `1.0206` → IC=+0.415 (n=341)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` > 1.0206 (IC base=+0.310)

### WEEKLY_PRICE#SOL
- **PATRÓN** `T_h` > `146.1038` → IC=+0.410 (n=319)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 146.1038 (IC base=+0.395)

## Estrategias nuevas sugeridas
_Derivadas de los patrones aprendidos:_

- **H-IBS-UPDOWN_GBM#15min**: dentro de BUY_YES, IBS > 0.5455 sube el IC de +0.129 a +0.203 en UPDOWN_GBM#15min (n=6407). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM#BTC#15min**: dentro de BUY_YES, IBS > 0.7002 sube el IC de +0.205 a +0.272 en UPDOWN_GBM#BTC#15min (n=966). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM#ETH#15min**: dentro de BUY_YES, IBS > 0.4753 sube el IC de +0.131 a +0.218 en UPDOWN_GBM#ETH#15min (n=1240). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM#XRP#15min**: dentro de BUY_YES, IBS > 0.6923 sube el IC de +0.131 a +0.226 en UPDOWN_GBM#XRP#15min (n=1186). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO**: dentro de BUY_YES, IBS > 0.6306 sube el IC de -0.089 a +0.276 en UPDOWN_GBM_15M_TARDIO (n=1415). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO**: dentro de BUY_NO, IBS < 0.38 sube el IC de +0.003 a +0.283 en UPDOWN_GBM_15M_TARDIO (n=6590). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#BTC#15min**: dentro de BUY_YES, IBS > 0.8098 sube el IC de +0.066 a +0.322 en UPDOWN_GBM_15M_TARDIO#BTC#15min (n=465). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#BTC#15min**: dentro de BUY_NO, IBS < 0.6445 sube el IC de -0.179 a +0.285 en UPDOWN_GBM_15M_TARDIO#BTC#15min (n=91). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#ETH#15min**: dentro de BUY_YES, IBS > 0.563 sube el IC de +0.149 a +0.241 en UPDOWN_GBM_15M_TARDIO#ETH#15min (n=709). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#ETH#15min**: dentro de BUY_NO, IBS < 0.1983 sube el IC de +0.235 a +0.294 en UPDOWN_GBM_15M_TARDIO#ETH#15min (n=1755). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#SOL#15min**: dentro de BUY_YES, IBS > 0.9231 sube el IC de -0.208 a +0.380 en UPDOWN_GBM_15M_TARDIO#SOL#15min (n=23). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#SOL#15min**: dentro de BUY_NO, IBS < 0.3793 sube el IC de -0.025 a +0.300 en UPDOWN_GBM_15M_TARDIO#SOL#15min (n=1081). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#XRP#15min**: dentro de BUY_YES, IBS > 0.5856 sube el IC de -0.220 a +0.326 en UPDOWN_GBM_15M_TARDIO#XRP#15min (n=21). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#XRP#15min**: dentro de BUY_NO, IBS < 0.3333 sube el IC de -0.007 a +0.295 en UPDOWN_GBM_15M_TARDIO#XRP#15min (n=1485). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_ETH_15M_HORA7**: dentro de BUY_YES, IBS > 0.8357 sube el IC de +0.117 a +0.324 en UPDOWN_GBM_ETH_15M_HORA7 (n=32). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_ETH_15M_HORA7#ETH#15min**: dentro de BUY_YES, IBS > 0.8357 sube el IC de +0.117 a +0.324 en UPDOWN_GBM_ETH_15M_HORA7#ETH#15min (n=32). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_IBS_ALTO**: dentro de BUY_YES, IBS > 0.8352 sube el IC de +0.284 a +0.310 en UPDOWN_GBM_IBS_ALTO (n=1600). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_IBS_ALTO#BTC#15min**: dentro de BUY_YES, IBS > 0.8536 sube el IC de +0.276 a +0.304 en UPDOWN_GBM_IBS_ALTO#BTC#15min (n=754). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_IBS_ALTO#ETH#15min**: dentro de BUY_YES, IBS > 0.8447 sube el IC de +0.294 a +0.319 en UPDOWN_GBM_IBS_ALTO#ETH#15min (n=756). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD**: dentro de BUY_YES, IBS > 0.7856 sube el IC de +0.360 a +0.390 en UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD (n=886). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min**: dentro de BUY_YES, IBS > 0.8021 sube el IC de +0.357 a +0.377 en UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min (n=429). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min**: dentro de BUY_YES, IBS > 0.7557 sube el IC de +0.363 a +0.400 en UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min (n=458). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.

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
| ✅ FAVORITO_CONFIRMADO | 230919 | +0.111 | -9487.29€ | 0 | 6 |
| ✅ FAVORITO_CONFIRMADO#15min | 24629 | +0.176 | -851.40€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#240min | 1084 | +0.029 | -79.19€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#5min | 192134 | +0.105 | -8092.10€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#60min | 13072 | +0.095 | -464.61€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BNB | 31841 | +0.101 | -2325.43€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO#BNB#15min | 92 | -0.202 | +7.23€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO#BNB#240min | 15 | -0.243 | -11.78€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BNB#5min | 31710 | +0.102 | -2340.48€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BNB#60min | 24 | +0.115 | +19.59€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC | 42991 | +0.121 | -776.30€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC#15min | 5867 | +0.172 | -275.59€ | 0 | 9 |
| ✅ FAVORITO_CONFIRMADO#BTC#240min | 42 | -0.114 | -22.23€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC#5min | 31800 | +0.118 | -291.38€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC#60min | 5282 | +0.081 | -187.10€ | 1 | 3 |
| ✅ FAVORITO_CONFIRMADO#DOGE | 31918 | +0.099 | -2161.36€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#DOGE#15min | 125 | -0.106 | +21.12€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO#DOGE#240min | 15 | -0.243 | -11.19€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#DOGE#5min | 31750 | +0.100 | -2185.49€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#DOGE#60min | 28 | -0.033 | +14.19€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH | 49416 | +0.122 | -1090.50€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH#15min | 12181 | +0.176 | -360.35€ | 1 | 6 |
| ✅ FAVORITO_CONFIRMADO#ETH#240min | 12 | -0.129 | -8.57€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH#5min | 32334 | +0.105 | -612.43€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH#60min | 4889 | +0.101 | -109.14€ | 0 | 6 |
| ✅ FAVORITO_CONFIRMADO#SOL | 42902 | +0.110 | -1760.66€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#SOL#15min | 6262 | +0.195 | -267.72€ | 0 | 6 |
| ✅ FAVORITO_CONFIRMADO#SOL#240min | 987 | +0.052 | -25.22€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#SOL#5min | 32807 | +0.096 | -1262.76€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#SOL#60min | 2846 | +0.110 | -204.97€ | 1 | 4 |
| ✅ FAVORITO_CONFIRMADO#XRP | 31851 | +0.106 | -1373.03€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#XRP#15min | 102 | -0.125 | +23.90€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#XRP#240min | 13 | -0.022 | -0.19€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#XRP#5min | 31733 | +0.107 | -1399.56€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION | 37762 | +0.186 | -3024.94€ | 1 | 5 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#15min | 37762 | +0.186 | -3024.94€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BNB | 8577 | +0.154 | -1128.27€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BNB#15min | 8577 | +0.154 | -1128.27€ | 0 | 2 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BTC | 5843 | +0.191 | -279.29€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BTC#15min | 5843 | +0.191 | -279.29€ | 2 | 3 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#DOGE | 8332 | +0.170 | -792.77€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#DOGE#15min | 8332 | +0.170 | -792.77€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#ETH | 6777 | +0.251 | -237.08€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#ETH#15min | 6777 | +0.251 | -237.08€ | 0 | 4 |
| 🚫 FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#SOL | 79 | -0.204 | +13.76€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#SOL#15min | 79 | -0.204 | +13.76€ | 3 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#XRP | 8154 | +0.181 | -601.29€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#XRP#15min | 8154 | +0.181 | -601.29€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO | 1431 | +0.425 | -53.47€ | 0 | 5 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#15min | 1431 | +0.425 | -53.47€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#BTC | 617 | +0.439 | -6.35€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#BTC#15min | 617 | +0.439 | -6.35€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#DOGE | 5 | +0.089 | +0.24€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#DOGE#15min | 5 | +0.089 | +0.24€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#ETH | 528 | +0.421 | -23.69€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#ETH#15min | 528 | +0.421 | -23.69€ | 0 | 5 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#SOL | 272 | +0.405 | -19.56€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#SOL#15min | 272 | +0.405 | -19.56€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#XRP | 5 | +0.018 | -2.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#XRP#15min | 5 | +0.018 | -2.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION | 133575 | +0.198 | -9877.45€ | 3 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#5min | 133575 | +0.198 | -9877.45€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB | 23217 | +0.173 | -2823.00€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB#5min | 23217 | +0.173 | -2823.00€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BTC | 21522 | +0.223 | -706.55€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BTC#5min | 21522 | +0.223 | -706.55€ | 0 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#DOGE | 22878 | +0.180 | -2412.19€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#DOGE#5min | 22878 | +0.180 | -2412.19€ | 0 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#ETH | 21714 | +0.217 | -846.96€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#ETH#5min | 21714 | +0.217 | -846.96€ | 1 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#SOL | 22016 | +0.205 | -1300.22€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#SOL#5min | 22016 | +0.205 | -1300.22€ | 2 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#XRP | 22228 | +0.195 | -1788.53€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#XRP#5min | 22228 | +0.195 | -1788.53€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA | 52010 | +0.118 | +586.66€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#5min | 52010 | +0.118 | +586.66€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#DOGE | 25887 | +0.119 | +379.76€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#DOGE#5min | 25887 | +0.119 | +379.76€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#XRP | 26123 | +0.117 | +206.90€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#XRP#5min | 26123 | +0.117 | +206.90€ | 0 | 3 |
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
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0 | 2139 | +0.061 | -119.06€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#240min | 725 | +0.046 | -64.18€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#60min | 1414 | +0.069 | -54.88€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#BTC | 82 | +0.107 | +3.65€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#BTC#240min | 82 | +0.107 | +3.65€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#ETH | 1705 | +0.067 | -73.88€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#ETH#240min | 291 | +0.053 | -19.00€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#ETH#60min | 1414 | +0.069 | -54.88€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#SOL | 352 | +0.025 | -48.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#SOL#240min | 352 | +0.025 | -48.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0 | 107006 | +0.101 | -2185.51€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#15min | 8702 | +0.096 | +196.38€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#5min | 98304 | +0.101 | -2381.89€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#BTC | 58343 | +0.105 | -455.44€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#BTC#15min | 8702 | +0.096 | +196.38€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#BTC#5min | 49641 | +0.106 | -651.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#ETH | 23148 | +0.110 | -67.19€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#ETH#5min | 23148 | +0.110 | -67.19€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#SOL | 25515 | +0.082 | -1662.88€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#SOL#5min | 25515 | +0.082 | -1662.88€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION | 1013 | +0.149 | -107.43€ | 1 | 3 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#15min | 1013 | +0.149 | -107.43€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#SOL | 1013 | +0.149 | -107.43€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#SOL#15min | 1013 | +0.149 | -107.43€ | 1 | 3 |
| ✅ GBM_LATE_15M | 72865 | +0.103 | +41033.83€ | 0 | 19 |
| ✅ GBM_LATE_15M#15min | 72865 | +0.103 | +41033.83€ | 0 | 0 |
| ✅ GBM_LATE_15M#BNB | 12160 | +0.223 | +10343.52€ | 0 | 0 |
| ✅ GBM_LATE_15M#BNB#15min | 12160 | +0.223 | +10343.52€ | 0 | 20 |
| ✅ GBM_LATE_15M#BTC | 11425 | +0.176 | +9201.55€ | 0 | 0 |
| ✅ GBM_LATE_15M#BTC#15min | 11425 | +0.176 | +9201.55€ | 0 | 22 |
| ✅ GBM_LATE_15M#DOGE | 13050 | +0.206 | +10237.10€ | 0 | 0 |
| ✅ GBM_LATE_15M#DOGE#15min | 13050 | +0.206 | +10237.10€ | 0 | 20 |
| ✅ GBM_LATE_15M#ETH | 9627 | +0.067 | +3422.34€ | 0 | 0 |
| ✅ GBM_LATE_15M#ETH#15min | 9627 | +0.067 | +3422.34€ | 1 | 19 |
| ✅ GBM_LATE_15M#SOL | 10077 | -0.024 | +2631.73€ | 0 | 0 |
| ✅ GBM_LATE_15M#SOL#15min | 10077 | -0.024 | +2631.73€ | 3 | 13 |
| ✅ GBM_LATE_15M#XRP | 16526 | -0.019 | +5197.59€ | 0 | 0 |
| ✅ GBM_LATE_15M#XRP#15min | 16526 | -0.019 | +5197.59€ | 2 | 10 |
| ✅ GBM_LATE_15M_ESPACIO_ATR | 77726 | +0.089 | +45716.62€ | 0 | 16 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#15min | 77726 | +0.089 | +45716.62€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BNB | 15129 | -0.002 | +7918.36€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BNB#15min | 15129 | -0.002 | +7918.36€ | 3 | 8 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BTC | 16646 | +0.008 | +4652.95€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BTC#15min | 16646 | +0.008 | +4652.95€ | 0 | 13 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#DOGE | 10332 | +0.295 | +11812.88€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#DOGE#15min | 10332 | +0.295 | +11812.88€ | 0 | 22 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#ETH | 14947 | +0.022 | +4910.55€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#ETH#15min | 14947 | +0.022 | +4910.55€ | 0 | 17 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#SOL | 11775 | +0.054 | +5605.71€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#SOL#15min | 11775 | +0.054 | +5605.71€ | 3 | 13 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#XRP | 8897 | +0.313 | +10816.17€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#XRP#15min | 8897 | +0.313 | +10816.17€ | 0 | 21 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE | 57280 | +0.180 | +47891.37€ | 0 | 21 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#15min | 57280 | +0.180 | +47891.37€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BNB | 8710 | +0.238 | +8037.89€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BNB#15min | 8710 | +0.238 | +8037.89€ | 0 | 21 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BTC | 9180 | +0.142 | +7014.17€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BTC#15min | 9180 | +0.142 | +7014.17€ | 0 | 23 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#DOGE | 9207 | +0.223 | +7949.89€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#DOGE#15min | 9207 | +0.223 | +7949.89€ | 0 | 19 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#ETH | 9792 | +0.133 | +7821.12€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#ETH#15min | 9792 | +0.133 | +7821.12€ | 0 | 23 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#SOL | 10784 | +0.125 | +8483.46€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#SOL#15min | 10784 | +0.125 | +8483.46€ | 0 | 22 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#XRP | 9607 | +0.230 | +8584.85€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#XRP#15min | 9607 | +0.230 | +8584.85€ | 0 | 25 |
| ✅ GBM_LATE_15M_PYCONFIRMADO | 15879 | +0.126 | +8123.25€ | 0 | 15 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#15min | 15879 | +0.126 | +8123.25€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BNB | 681 | +0.160 | +441.77€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BNB#15min | 681 | +0.160 | +441.77€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BTC | 4287 | +0.127 | +2286.04€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BTC#15min | 4287 | +0.127 | +2286.04€ | 0 | 15 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#DOGE | 611 | +0.144 | +319.01€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#DOGE#15min | 611 | +0.144 | +319.01€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#ETH | 4532 | +0.124 | +2314.46€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#ETH#15min | 4532 | +0.124 | +2314.46€ | 0 | 15 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#SOL | 4281 | +0.103 | +1831.39€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#SOL#15min | 4281 | +0.103 | +1831.39€ | 0 | 14 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#XRP | 1487 | +0.165 | +930.57€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#XRP#15min | 1487 | +0.165 | +930.57€ | 0 | 22 |
| ✅ GBM_LATE_15M_TARDIO | 73352 | +0.190 | +61363.39€ | 0 | 20 |
| ✅ GBM_LATE_15M_TARDIO#15min | 73352 | +0.190 | +61363.39€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#BNB | 11617 | +0.248 | +11102.54€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#BNB#15min | 11617 | +0.248 | +11102.54€ | 0 | 20 |
| ✅ GBM_LATE_15M_TARDIO#BTC | 11769 | +0.144 | +8655.11€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#BTC#15min | 11769 | +0.144 | +8655.11€ | 0 | 23 |
| ✅ GBM_LATE_15M_TARDIO#DOGE | 12426 | +0.232 | +11109.96€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#DOGE#15min | 12426 | +0.232 | +11109.96€ | 0 | 20 |
| ✅ GBM_LATE_15M_TARDIO#ETH | 12193 | +0.146 | +9310.76€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#ETH#15min | 12193 | +0.146 | +9310.76€ | 0 | 25 |
| ✅ GBM_LATE_15M_TARDIO#SOL | 12915 | +0.132 | +9653.34€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#SOL#15min | 12915 | +0.132 | +9653.34€ | 0 | 21 |
| ✅ GBM_LATE_15M_TARDIO#XRP | 12432 | +0.240 | +11531.69€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#XRP#15min | 12432 | +0.240 | +11531.69€ | 0 | 22 |
| ✅ GBM_LATE_5M | 18198 | +0.221 | +15406.08€ | 0 | 26 |
| ✅ GBM_LATE_5M#5min | 18198 | +0.221 | +15406.08€ | 0 | 0 |
| ✅ GBM_LATE_5M#BNB | 1971 | +0.254 | +1924.00€ | 0 | 0 |
| ✅ GBM_LATE_5M#BNB#5min | 1971 | +0.254 | +1924.00€ | 0 | 0 |
| ✅ GBM_LATE_5M#BTC | 3480 | +0.211 | +2970.59€ | 0 | 0 |
| ✅ GBM_LATE_5M#BTC#5min | 3480 | +0.211 | +2970.59€ | 0 | 25 |
| ✅ GBM_LATE_5M#DOGE | 2007 | +0.217 | +1657.50€ | 0 | 0 |
| ✅ GBM_LATE_5M#DOGE#5min | 2007 | +0.217 | +1657.50€ | 0 | 20 |
| ✅ GBM_LATE_5M#ETH | 5123 | +0.210 | +4005.40€ | 0 | 0 |
| ✅ GBM_LATE_5M#ETH#5min | 5123 | +0.210 | +4005.40€ | 0 | 28 |
| ✅ GBM_LATE_5M#SOL | 3338 | +0.234 | +2999.23€ | 0 | 0 |
| ✅ GBM_LATE_5M#SOL#5min | 3338 | +0.234 | +2999.23€ | 0 | 27 |
| ✅ GBM_LATE_5M#XRP | 2279 | +0.215 | +1849.37€ | 0 | 0 |
| ✅ GBM_LATE_5M#XRP#5min | 2279 | +0.215 | +1849.37€ | 0 | 0 |
| ✅ GBM_LATE_60M | 8060 | +0.105 | +3433.01€ | 0 | 16 |
| ✅ GBM_LATE_60M#60min | 8060 | +0.105 | +3433.01€ | 0 | 0 |
| ✅ GBM_LATE_60M#BNB | 436 | +0.297 | +511.14€ | 0 | 0 |
| ✅ GBM_LATE_60M#BNB#60min | 436 | +0.297 | +511.14€ | 0 | 0 |
| ✅ GBM_LATE_60M#BTC | 2267 | +0.064 | +702.93€ | 0 | 0 |
| ✅ GBM_LATE_60M#BTC#60min | 2267 | +0.064 | +702.93€ | 1 | 5 |
| ✅ GBM_LATE_60M#DOGE | 431 | +0.313 | +527.35€ | 0 | 0 |
| ✅ GBM_LATE_60M#DOGE#60min | 431 | +0.313 | +527.35€ | 0 | 0 |
| ✅ GBM_LATE_60M#ETH | 2133 | +0.062 | +687.48€ | 0 | 0 |
| ✅ GBM_LATE_60M#ETH#60min | 2133 | +0.062 | +687.48€ | 0 | 7 |
| ✅ GBM_LATE_60M#SOL | 2356 | +0.071 | +490.67€ | 0 | 0 |
| ✅ GBM_LATE_60M#SOL#60min | 2356 | +0.071 | +490.67€ | 0 | 11 |
| ✅ GBM_LATE_60M#XRP | 437 | +0.309 | +513.45€ | 0 | 0 |
| ✅ GBM_LATE_60M#XRP#60min | 437 | +0.309 | +513.45€ | 0 | 25 |
| 🚫 GBM_LATE_60M_FADE | 858 | -0.242 | -30.67€ | 7 | 0 |
| 🚫 GBM_LATE_60M_FADE#60min | 858 | -0.242 | -30.67€ | 0 | 0 |
| ✅ GBM_LATE_60M_FADE#BNB | 12 | +0.000 | +4.05€ | 0 | 0 |
| ✅ GBM_LATE_60M_FADE#BNB#60min | 12 | +0.000 | +4.05€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#BTC | 305 | -0.249 | -15.53€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#BTC#60min | 305 | -0.249 | -15.53€ | 5 | 0 |
| ✅ GBM_LATE_60M_FADE#DOGE | 12 | -0.086 | +0.67€ | 0 | 0 |
| ✅ GBM_LATE_60M_FADE#DOGE#60min | 12 | -0.086 | +0.67€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#ETH | 286 | -0.240 | -7.32€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#ETH#60min | 286 | -0.240 | -7.32€ | 9 | 0 |
| 🚫 GBM_LATE_60M_FADE#SOL | 239 | -0.247 | -11.55€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#SOL#60min | 239 | -0.247 | -11.55€ | 6 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO | 2974 | +0.098 | +846.94€ | 0 | 11 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#60min | 2974 | +0.098 | +846.94€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#BTC | 1011 | +0.070 | +278.54€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#BTC#60min | 1011 | +0.070 | +278.54€ | 1 | 3 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#DOGE | 80 | +0.207 | +50.78€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#DOGE#60min | 80 | +0.207 | +50.78€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#ETH | 840 | +0.055 | +160.73€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#ETH#60min | 840 | +0.055 | +160.73€ | 1 | 16 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#SOL | 747 | +0.162 | +259.77€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#SOL#60min | 747 | +0.162 | +259.77€ | 2 | 12 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#XRP | 296 | +0.121 | +97.11€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#XRP#60min | 296 | +0.121 | +97.11€ | 0 | 0 |
| ✅ LATE_WINDOW_5MIN | 536 | +0.295 | +618.87€ | 1 | 12 |
| ✅ LATE_WINDOW_5MIN#5min | 536 | +0.295 | +618.87€ | 0 | 0 |
| ✅ LATE_WINDOW_5MIN#BTC | 536 | +0.295 | +618.87€ | 0 | 0 |
| ✅ LATE_WINDOW_5MIN#BTC#5min | 536 | +0.295 | +618.87€ | 1 | 12 |
| ✅ LEADLAG_BTC_XRP_15M | 5597 | +0.096 | +1207.55€ | 0 | 0 |
| ✅ LEADLAG_BTC_XRP_15M#15min | 5597 | +0.096 | +1207.55€ | 0 | 0 |
| ✅ LEADLAG_BTC_XRP_15M#XRP | 5597 | +0.096 | +1207.55€ | 0 | 0 |
| ✅ LEADLAG_BTC_XRP_15M#XRP#15min | 5597 | +0.096 | +1207.55€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M | 2535 | +0.027 | +145.19€ | 3 | 0 |
| ✅ LIQUIDACIONES_15M#15min | 2535 | +0.027 | +145.19€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#BNB | 341 | +0.074 | +50.04€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#BNB#15min | 341 | +0.074 | +50.04€ | 0 | 1 |
| ✅ LIQUIDACIONES_15M#BTC | 438 | -0.009 | +12.44€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#BTC#15min | 438 | -0.009 | +12.44€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#DOGE | 286 | +0.059 | +32.71€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#DOGE#15min | 286 | +0.059 | +32.71€ | 1 | 2 |
| ✅ LIQUIDACIONES_15M#ETH | 518 | +0.036 | +35.00€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#ETH#15min | 518 | +0.036 | +35.00€ | 2 | 2 |
| ✅ LIQUIDACIONES_15M#SOL | 375 | -0.020 | +1.67€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#SOL#15min | 375 | -0.020 | +1.67€ | 2 | 0 |
| ✅ LIQUIDACIONES_15M#XRP | 577 | +0.032 | +13.34€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#XRP#15min | 577 | +0.032 | +13.34€ | 3 | 0 |
| ✅ LIQUIDACIONES_5M | 5035 | +0.022 | +242.72€ | 3 | 0 |
| ✅ LIQUIDACIONES_5M#5min | 5035 | +0.022 | +242.72€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BNB | 241 | +0.002 | -6.16€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BNB#5min | 241 | +0.002 | -6.16€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BTC | 1014 | +0.029 | +77.76€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BTC#5min | 1014 | +0.029 | +77.76€ | 4 | 1 |
| ✅ LIQUIDACIONES_5M#DOGE | 427 | +0.055 | +87.69€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#DOGE#5min | 427 | +0.055 | +87.69€ | 0 | 5 |
| ✅ LIQUIDACIONES_5M#ETH | 1882 | +0.026 | +47.94€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#ETH#5min | 1882 | +0.026 | +47.94€ | 5 | 0 |
| ✅ LIQUIDACIONES_5M#SOL | 842 | +0.009 | +2.25€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#SOL#5min | 842 | +0.009 | +2.25€ | 3 | 0 |
| ✅ LIQUIDACIONES_5M#XRP | 629 | -0.001 | +33.23€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#XRP#5min | 629 | -0.001 | +33.23€ | 2 | 1 |
| ✅ LIQUIDACIONES_60M | 3179 | -0.035 | -7.99€ | 4 | 0 |
| ✅ LIQUIDACIONES_60M#60min | 3179 | -0.035 | -7.99€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#BNB | 7 | +0.019 | +0.53€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#BNB#60min | 7 | +0.019 | +0.53€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#BTC | 939 | -0.036 | -17.43€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#BTC#60min | 939 | -0.036 | -17.43€ | 5 | 0 |
| ✅ LIQUIDACIONES_60M#DOGE | 5 | +0.054 | +1.57€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#DOGE#60min | 5 | +0.054 | +1.57€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#ETH | 1153 | -0.019 | +18.79€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#ETH#60min | 1153 | -0.019 | +18.79€ | 1 | 0 |
| ✅ LIQUIDACIONES_60M#SOL | 1042 | -0.056 | -11.31€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#SOL#60min | 1042 | -0.056 | -11.31€ | 3 | 0 |
| ✅ LIQUIDACIONES_60M#XRP | 33 | +0.014 | -0.15€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#XRP#60min | 33 | +0.014 | -0.15€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0 | 25332 | -0.033 | -300.12€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#15min | 12318 | -0.030 | -77.50€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#5min | 13014 | -0.035 | -222.61€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BNB | 869 | -0.050 | -39.54€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BNB#15min | 445 | -0.039 | -5.39€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BNB#5min | 424 | -0.061 | -34.15€ | 2 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BTC | 7035 | -0.025 | -18.24€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BTC#15min | 3337 | -0.021 | +19.42€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BTC#5min | 3698 | -0.029 | -37.66€ | 1 | 1 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#DOGE | 2257 | -0.031 | -8.37€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#DOGE#15min | 1171 | -0.027 | +6.20€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#DOGE#5min | 1086 | -0.036 | -14.57€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#ETH | 5843 | -0.031 | -70.92€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#ETH#15min | 2832 | -0.028 | -13.47€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#ETH#5min | 3011 | -0.034 | -57.44€ | 1 | 1 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#SOL | 4772 | -0.029 | +2.14€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#SOL#15min | 2342 | -0.030 | -2.51€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#SOL#5min | 2430 | -0.028 | +4.66€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#XRP | 4556 | -0.047 | -165.19€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#XRP#15min | 2191 | -0.049 | -81.75€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#XRP#5min | 2365 | -0.045 | -83.44€ | 1 | 0 |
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
| ✅ MOMENTUM_IBS_15M_FADE | 7896 | -0.049 | -90.01€ | 4 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#15min | 7896 | -0.049 | -90.01€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BNB | 1272 | -0.002 | -14.14€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BNB#15min | 1272 | -0.002 | -14.14€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BTC | 2358 | -0.052 | -10.97€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BTC#15min | 2358 | -0.052 | -10.97€ | 3 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#DOGE | 111 | -0.031 | -1.55€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#DOGE#15min | 111 | -0.031 | -1.55€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#ETH | 841 | -0.113 | -31.42€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#ETH#15min | 841 | -0.113 | -31.42€ | 5 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#SOL | 2432 | -0.060 | -2.21€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#SOL#15min | 2432 | -0.060 | -2.21€ | 4 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#XRP | 882 | -0.020 | -29.71€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#XRP#15min | 882 | -0.020 | -29.71€ | 1 | 0 |
| ✅ MOMENTUM_IBS_5M | 4900 | +0.004 | +0.06€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#5min | 4900 | +0.004 | +0.06€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#BNB | 133 | -0.033 | -0.70€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#BNB#5min | 133 | -0.033 | -0.70€ | 2 | 1 |
| ✅ MOMENTUM_IBS_5M#BTC | 1015 | -0.011 | -22.92€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#BTC#5min | 1015 | -0.011 | -22.92€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#DOGE | 140 | -0.007 | -2.85€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#DOGE#5min | 140 | -0.007 | -2.85€ | 2 | 0 |
| ✅ MOMENTUM_IBS_5M#ETH | 1329 | +0.007 | +7.91€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#ETH#5min | 1329 | +0.007 | +7.91€ | 1 | 0 |
| ✅ MOMENTUM_IBS_5M#SOL | 1392 | +0.006 | -0.70€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#SOL#5min | 1392 | +0.006 | -0.70€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#XRP | 891 | +0.021 | +19.31€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#XRP#5min | 891 | +0.021 | +19.31€ | 1 | 1 |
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
| ✅ MOMENTUM_IBS_5M_FADE | 9736 | -0.036 | -183.09€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#5min | 9736 | -0.036 | -183.09€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BNB | 1015 | -0.016 | -18.00€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BNB#5min | 1015 | -0.016 | -18.00€ | 1 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BTC | 2394 | -0.047 | -29.72€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BTC#5min | 2394 | -0.047 | -29.72€ | 2 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#DOGE | 1035 | -0.028 | -38.47€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#DOGE#5min | 1035 | -0.028 | -38.47€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#ETH | 2713 | -0.023 | -29.62€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#ETH#5min | 2713 | -0.023 | -29.62€ | 2 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#SOL | 1361 | -0.061 | -28.77€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#SOL#5min | 1361 | -0.061 | -28.77€ | 5 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#XRP | 1218 | -0.035 | -38.52€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#XRP#5min | 1218 | -0.035 | -38.52€ | 1 | 0 |
| ✅ ORDER_FLOW_5M | 2575 | +0.119 | +1028.90€ | 0 | 4 |
| ✅ ORDER_FLOW_5M#5min | 2439 | +0.122 | +1016.31€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#BNB | 560 | +0.135 | +278.75€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#BNB#5min | 560 | +0.135 | +278.75€ | 0 | 5 |
| ✅ ORDER_FLOW_5M#DOGE | 509 | +0.120 | +186.46€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#DOGE#5min | 509 | +0.120 | +186.46€ | 0 | 3 |
| ✅ ORDER_FLOW_5M#ETH | 436 | +0.126 | +198.76€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#ETH#5min | 436 | +0.126 | +198.76€ | 0 | 4 |
| ✅ ORDER_FLOW_5M#SOL | 416 | +0.139 | +212.17€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#SOL#5min | 416 | +0.139 | +212.17€ | 0 | 4 |
| ✅ ORDER_FLOW_5M#XRP | 518 | +0.092 | +140.17€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#XRP#5min | 518 | +0.092 | +140.17€ | 0 | 1 |
| ✅ ORDER_FLOW_5M_REACTIVO | 2802 | -0.020 | -37.81€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#5min | 2802 | -0.020 | -37.81€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#BNB | 473 | -0.003 | +10.40€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#BNB#5min | 473 | -0.003 | +10.40€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#DOGE | 498 | -0.054 | -41.96€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#DOGE#5min | 498 | -0.054 | -41.96€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#ETH | 664 | -0.037 | -38.04€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#ETH#5min | 664 | -0.037 | -38.04€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#SOL | 583 | -0.009 | -4.18€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#SOL#5min | 583 | -0.009 | -4.18€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#XRP | 584 | +0.005 | +35.97€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#XRP#5min | 584 | +0.005 | +35.97€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM | 1524 | -0.042 | +135.67€ | 1 | 1 |
| ✅ PRICE_TARGET_GBM#BTC | 700 | -0.066 | +28.36€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#BTC#atexpiry | 543 | -0.063 | +53.93€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#BTC#reach | 157 | -0.072 | -25.57€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#ETH | 541 | -0.001 | +76.25€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#ETH#atexpiry | 386 | +0.010 | +89.03€ | 0 | 2 |
| ✅ PRICE_TARGET_GBM#ETH#reach | 155 | -0.029 | -12.78€ | 1 | 0 |
| ✅ PRICE_TARGET_GBM#SOL | 283 | -0.061 | +31.05€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#SOL#atexpiry | 242 | -0.061 | +27.58€ | 1 | 0 |
| ✅ PRICE_TARGET_GBM#SOL#reach | 41 | -0.058 | +3.47€ | 2 | 0 |
| ✅ PRICE_TARGET_GBM#atexpiry | 1171 | -0.039 | +170.54€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#reach | 353 | -0.052 | -34.88€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE | 1910 | -0.189 | -51.20€ | 4 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#BTC | 763 | -0.176 | -11.91€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#BTC#atexpiry | 668 | -0.173 | -7.62€ | 3 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#BTC#reach | 95 | -0.191 | -4.29€ | 3 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#ETH | 647 | -0.198 | -34.96€ | 0 | 0 |
| 🚫 PRICE_TARGET_GBM_FADE#ETH#atexpiry | 560 | -0.205 | -37.88€ | 3 | 1 |
| ✅ PRICE_TARGET_GBM_FADE#ETH#reach | 87 | -0.152 | +2.92€ | 4 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#SOL | 500 | -0.197 | -4.33€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#SOL#atexpiry | 460 | -0.193 | -5.60€ | 4 | 0 |
| 🚫 PRICE_TARGET_GBM_FADE#SOL#reach | 40 | -0.238 | +1.27€ | 1 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#atexpiry | 1688 | -0.189 | -51.10€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#reach | 222 | -0.188 | -0.10€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER | 645 | +0.373 | +560.71€ | 0 | 14 |
| ✅ RESOLUTION_SNIPER#BTC | 152 | +0.188 | +120.25€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER#BTC#sniper | 152 | +0.188 | +120.25€ | 0 | 8 |
| ✅ RESOLUTION_SNIPER#ETH | 148 | +0.373 | +109.70€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER#ETH#sniper | 148 | +0.373 | +109.70€ | 0 | 10 |
| ✅ RESOLUTION_SNIPER#SOL | 345 | +0.451 | +330.76€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER#SOL#sniper | 345 | +0.451 | +330.76€ | 0 | 12 |
| ✅ RESOLUTION_SNIPER#sniper | 645 | +0.373 | +560.71€ | 0 | 0 |
| 🚫 SMART_FLOW_1H | 29 | -0.274 | -13.82€ | 0 | 0 |
| ✅ SMART_FLOW_1H#BTC | 12 | -0.086 | -3.30€ | 0 | 0 |
| ✅ STREAK_FADE_15M | 1141 | +0.041 | +105.08€ | 2 | 3 |
| ✅ STREAK_FADE_15M#15min | 1141 | +0.041 | +105.08€ | 0 | 0 |
| ✅ STREAK_FADE_15M#DOGE | 366 | +0.019 | +5.32€ | 0 | 0 |
| ✅ STREAK_FADE_15M#DOGE#15min | 366 | +0.019 | +5.32€ | 0 | 0 |
| ✅ STREAK_FADE_15M#ETH | 86 | +0.045 | +7.59€ | 0 | 0 |
| ✅ STREAK_FADE_15M#ETH#15min | 86 | +0.045 | +7.59€ | 1 | 4 |
| ✅ STREAK_FADE_15M#SOL | 89 | +0.028 | +7.89€ | 0 | 0 |
| ✅ STREAK_FADE_15M#SOL#15min | 89 | +0.028 | +7.89€ | 2 | 2 |
| ✅ STREAK_FADE_15M#XRP | 600 | +0.055 | +84.28€ | 0 | 0 |
| ✅ STREAK_FADE_15M#XRP#15min | 600 | +0.055 | +84.28€ | 0 | 3 |
| ✅ STREAK_FADE_5M | 3810 | -0.022 | -142.10€ | 0 | 0 |
| ✅ STREAK_FADE_5M#5min | 3810 | -0.022 | -142.10€ | 0 | 0 |
| ✅ STREAK_FADE_5M#DOGE | 1141 | -0.023 | -41.01€ | 0 | 0 |
| ✅ STREAK_FADE_5M#DOGE#5min | 1141 | -0.023 | -41.01€ | 0 | 0 |
| ✅ STREAK_FADE_5M#ETH | 666 | -0.024 | -24.56€ | 0 | 0 |
| ✅ STREAK_FADE_5M#ETH#5min | 666 | -0.024 | -24.56€ | 1 | 0 |
| ✅ STREAK_FADE_5M#SOL | 233 | -0.045 | -17.96€ | 0 | 0 |
| ✅ STREAK_FADE_5M#SOL#5min | 233 | -0.045 | -17.96€ | 4 | 0 |
| ✅ STREAK_FADE_5M#XRP | 1770 | -0.018 | -58.58€ | 0 | 0 |
| ✅ STREAK_FADE_5M#XRP#5min | 1770 | -0.018 | -58.58€ | 2 | 0 |
| ✅ STREAK_FADE_60M | 197 | +0.018 | +2.53€ | 1 | 2 |
| ✅ STREAK_FADE_60M#60min | 197 | +0.018 | +2.53€ | 0 | 0 |
| ✅ STREAK_FADE_60M#BNB | 14 | +0.131 | +8.80€ | 0 | 0 |
| ✅ STREAK_FADE_60M#BNB#60min | 14 | +0.131 | +8.80€ | 0 | 0 |
| ✅ STREAK_FADE_60M#DOGE | 14 | +0.000 | -1.38€ | 0 | 0 |
| ✅ STREAK_FADE_60M#DOGE#60min | 14 | +0.000 | -1.38€ | 0 | 0 |
| ✅ STREAK_FADE_60M#ETH | 59 | -0.008 | -0.27€ | 0 | 0 |
| ✅ STREAK_FADE_60M#ETH#60min | 59 | -0.008 | -0.27€ | 4 | 0 |
| ✅ STREAK_FADE_60M#SOL | 100 | +0.000 | -5.69€ | 0 | 0 |
| ✅ STREAK_FADE_60M#SOL#60min | 100 | +0.000 | -5.69€ | 1 | 1 |
| ✅ STREAK_FADE_60M#XRP | 10 | +0.042 | +1.07€ | 0 | 0 |
| ✅ STREAK_FADE_60M#XRP#60min | 10 | +0.042 | +1.07€ | 0 | 0 |
| ✅ STREAK_MOM_5M | 12071 | +0.013 | +78.70€ | 0 | 0 |
| ✅ STREAK_MOM_5M#5min | 12071 | +0.013 | +78.70€ | 0 | 0 |
| ✅ STREAK_MOM_5M#DOGE | 3082 | +0.016 | +19.15€ | 0 | 0 |
| ✅ STREAK_MOM_5M#DOGE#5min | 3082 | +0.016 | +19.15€ | 0 | 0 |
| ✅ STREAK_MOM_5M#ETH | 3248 | +0.012 | +25.71€ | 0 | 0 |
| ✅ STREAK_MOM_5M#ETH#5min | 3248 | +0.012 | +25.71€ | 1 | 0 |
| ✅ STREAK_MOM_5M#SOL | 3096 | +0.011 | +8.23€ | 0 | 0 |
| ✅ STREAK_MOM_5M#SOL#5min | 3096 | +0.011 | +8.23€ | 1 | 0 |
| ✅ STREAK_MOM_5M#XRP | 2645 | +0.016 | +25.62€ | 0 | 0 |
| ✅ STREAK_MOM_5M#XRP#5min | 2645 | +0.016 | +25.62€ | 2 | 0 |
| ✅ STRUCT_NO_15M | 15260 | +0.018 | -4.00€ | 2 | 0 |
| ✅ STRUCT_NO_15M#15min | 15260 | +0.018 | -4.00€ | 0 | 0 |
| ✅ STRUCT_NO_15M#BTC | 6010 | +0.019 | -2.92€ | 0 | 0 |
| ✅ STRUCT_NO_15M#BTC#15min | 6010 | +0.019 | -2.92€ | 1 | 0 |
| ✅ STRUCT_NO_15M#ETH | 5554 | +0.021 | +11.10€ | 0 | 0 |
| ✅ STRUCT_NO_15M#ETH#15min | 5554 | +0.021 | +11.10€ | 4 | 0 |
| ✅ STRUCT_NO_15M#SOL | 3696 | +0.012 | -12.18€ | 0 | 0 |
| ✅ STRUCT_NO_15M#SOL#15min | 3696 | +0.012 | -12.18€ | 1 | 0 |
| ✅ UPDOWN_GBM | 137722 | +0.060 | +13219.00€ | 0 | 0 |
| ✅ UPDOWN_GBM#15min | 34421 | +0.078 | +6685.16€ | 0 | 10 |
| ✅ UPDOWN_GBM#240min | 3907 | -0.001 | +44.59€ | 0 | 0 |
| ✅ UPDOWN_GBM#5min | 90490 | +0.062 | +6349.56€ | 0 | 0 |
| ✅ UPDOWN_GBM#60min | 8427 | -0.002 | +149.01€ | 1 | 0 |
| ✅ UPDOWN_GBM#BNB | 12185 | +0.105 | +2324.66€ | 0 | 0 |
| ✅ UPDOWN_GBM#BNB#15min | 2426 | +0.164 | +1130.43€ | 0 | 0 |
| ✅ UPDOWN_GBM#BNB#240min | 90 | -0.011 | -2.00€ | 0 | 0 |
| ✅ UPDOWN_GBM#BNB#5min | 9669 | +0.091 | +1196.22€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC | 31608 | +0.056 | +2764.44€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#15min | 4737 | +0.076 | +1032.85€ | 0 | 11 |
| ✅ UPDOWN_GBM#BTC#240min | 1167 | +0.000 | +24.73€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#5min | 21726 | +0.065 | +1607.03€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#60min | 3806 | -0.002 | +96.65€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#daily | 172 | -0.063 | +3.19€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE | 15111 | +0.074 | +1662.81€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE#15min | 2171 | +0.157 | +938.98€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE#240min | 86 | +0.023 | -0.87€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE#5min | 12854 | +0.060 | +724.70€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH | 32513 | +0.048 | +2311.87€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#15min | 8061 | +0.070 | +1250.69€ | 0 | 8 |
| ✅ UPDOWN_GBM#ETH#240min | 1130 | +0.005 | +15.93€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#5min | 20064 | +0.051 | +1000.56€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#60min | 3098 | -0.003 | +44.40€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#daily | 160 | -0.099 | +0.27€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL | 28074 | +0.042 | +1681.08€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#15min | 9224 | +0.035 | +539.36€ | 0 | 1 |
| ✅ UPDOWN_GBM#SOL#240min | 1037 | -0.012 | +8.41€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#5min | 16196 | +0.055 | +1137.64€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#60min | 1474 | +0.003 | +6.61€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#daily | 143 | -0.148 | -10.94€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP | 18229 | +0.073 | +2475.98€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP#15min | 7802 | +0.088 | +1792.85€ | 0 | 9 |
| ✅ UPDOWN_GBM#XRP#240min | 397 | +0.006 | -1.62€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP#5min | 9981 | +0.065 | +683.41€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP#60min | 49 | +0.010 | +1.35€ | 0 | 0 |
| ✅ UPDOWN_GBM#daily | 475 | -0.102 | -7.48€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD | 1181 | +0.360 | +449.06€ | 0 | 10 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#15min | 1181 | +0.360 | +449.06€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC | 571 | +0.357 | +201.65€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min | 571 | +0.357 | +201.65€ | 0 | 13 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH | 610 | +0.363 | +247.41€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min | 610 | +0.363 | +247.41€ | 0 | 13 |
| ✅ UPDOWN_GBM_15M_TARDIO | 32626 | -0.016 | +8279.36€ | 2 | 7 |
| ✅ UPDOWN_GBM_15M_TARDIO#15min | 32626 | -0.016 | +8279.36€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BNB | 2780 | -0.043 | +738.49€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BNB#15min | 2780 | -0.043 | +738.49€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BTC | 6064 | -0.115 | +394.04€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BTC#15min | 6064 | -0.115 | +394.04€ | 5 | 10 |
| ✅ UPDOWN_GBM_15M_TARDIO#DOGE | 1353 | +0.221 | +1127.97€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#DOGE#15min | 1353 | +0.221 | +1127.97€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#ETH | 4454 | +0.217 | +2795.24€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#ETH#15min | 4454 | +0.217 | +2795.24€ | 1 | 21 |
| ✅ UPDOWN_GBM_15M_TARDIO#SOL | 9095 | -0.056 | +1408.62€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#SOL#15min | 9095 | -0.056 | +1408.62€ | 4 | 6 |
| ✅ UPDOWN_GBM_15M_TARDIO#XRP | 8880 | -0.051 | +1814.98€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#XRP#15min | 8880 | -0.051 | +1814.98€ | 3 | 6 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7 | 419 | +0.065 | +52.06€ | 0 | 10 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7#15min | 419 | +0.065 | +52.06€ | 0 | 0 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7#ETH | 419 | +0.065 | +52.06€ | 0 | 0 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7#ETH#15min | 419 | +0.065 | +52.06€ | 0 | 10 |
| ✅ UPDOWN_GBM_IBS_ALTO | 2133 | +0.284 | +1827.86€ | 0 | 9 |
| ✅ UPDOWN_GBM_IBS_ALTO#15min | 2133 | +0.284 | +1827.86€ | 0 | 0 |
| ✅ UPDOWN_GBM_IBS_ALTO#BTC | 1125 | +0.276 | +891.60€ | 0 | 0 |
| ✅ UPDOWN_GBM_IBS_ALTO#BTC#15min | 1125 | +0.276 | +891.60€ | 0 | 11 |
| ✅ UPDOWN_GBM_IBS_ALTO#ETH | 1008 | +0.294 | +936.26€ | 0 | 0 |
| ✅ UPDOWN_GBM_IBS_ALTO#ETH#15min | 1008 | +0.294 | +936.26€ | 0 | 9 |
| ✅ UPDOWN_OU_5M | 938 | -0.121 | -96.63€ | 4 | 0 |
| ✅ UPDOWN_OU_5M#5min | 938 | -0.121 | -96.63€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#BNB | 313 | -0.081 | -36.53€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#BNB#5min | 313 | -0.081 | -36.53€ | 4 | 0 |
| ✅ UPDOWN_OU_5M#BTC | 303 | -0.093 | -26.50€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#BTC#5min | 303 | -0.093 | -26.50€ | 2 | 0 |
| ✅ UPDOWN_OU_5M#DOGE | 35 | -0.176 | -5.86€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#DOGE#5min | 35 | -0.176 | -5.86€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#ETH | 105 | -0.192 | -14.83€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#ETH#5min | 105 | -0.192 | -14.83€ | 2 | 0 |
| ✅ UPDOWN_OU_5M#SOL | 143 | -0.183 | -6.96€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#SOL#5min | 143 | -0.183 | -6.96€ | 8 | 0 |
| ✅ UPDOWN_OU_5M#XRP | 39 | -0.159 | -5.96€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#XRP#5min | 39 | -0.159 | -5.96€ | 0 | 0 |
| ✅ WEEKLY_PRICE | 5900 | +0.289 | +2438.24€ | 0 | 3 |
| ✅ WEEKLY_PRICE#BTC | 2328 | +0.243 | +338.62€ | 0 | 3 |
| ✅ WEEKLY_PRICE#ETH | 2279 | +0.282 | +896.63€ | 0 | 3 |
| ✅ WEEKLY_PRICE#SOL | 1293 | +0.382 | +1202.99€ | 0 | 1 |
## Hipótesis pendientes — tracking automático


### 🟡 Listas para evaluar

**✅ H-GBM-18H** — Bloquear hora 18h UTC en GBM
  - _Umbral_: n≥15 y IC<-0.05
  - _Acción_: Añadir 18 a GBM_BLACKLIST_HOURS en shadow_predict.py
  - _Estado_: IC=+0.026 n=1691 — no justifica filtro, seguir monitorizando
  - _Datos_: n=1691 IC=+0.026 PNL=+82.95€

**🟡 H-KELLY-HORA** — Kelly boost ×1.2 por celda (estrategia#subtype#dirección#hora)
  - _Umbral_: n≥40 por celda + gate riguroso completo (Wilson+shuffle+PnL bootstrap)
  - _Acción_: Añadir claves 'ESTRATEGIA#SUBTYPE#DIRECCION#HORA':1.2 a meta.hora_boost_factor, solo por celda confirmada
  - _Estado_: 887 celda(s) pasan gate riguroso completo de 3166 evaluadas (n>=40) y 4311 trackeadas (n>=15). Detalle: kelly_hora_segmentado.json

**⚠️ H-SOL-15MIN** — SOL#15min → umbral live (IC≥0.08 n≥40)
  - _Umbral_: IC≥0.08 y n≥40
  - _Acción_: Activar live cuando haya credenciales Polymarket API
  - _Estado_: SOL#15min: n≥40 pero IC=+0.035 < 0.08 — monitorear
  - _Datos_: n=9220 IC=+0.035 PNL=+541.07€

**🟡 H-WEEKLY** — Predicciones semanales de precio por par
  - _Umbral_: n≥15 por par con IC≥+0.05
  - _Acción_: Si confirma IC≥+0.10 n≥15 en SOL → considerar live semanal
  - _Estado_: ETH: n=2279/15 IC=+0.282 PNL=+896.63€ | BTC: n=2328/15 IC=+0.243 PNL=+338.62€ | SOL: n=1293/15 IC=+0.382 PNL=+1202.99€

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
  - _Estado_: alineada_con_outcome_prev IC=+0.140 n=1303/60 | contraria IC=+0.182 n=1373 | gap=-0.042 (umbral 0.08) — verificar independencia de drift_15min/60min antes de actuar

**⏳ H-CROSS-ASSET** — Cross-asset confirmation GBM+OF BUY_NO
  - _Umbral_: n_overlaps≥20 y IC_overlap > IC_base + 0.05
  - _Acción_: Cambiar _aplicar_kelly_compuesto: match por activo, no market_id
  - _Estado_: n_overlaps=698, boost estimado=+0.009. Necesita 0 más y boost>0.05

**⏳ H-OF-PAR** — ORDER_FLOW per-pair delta_ratio ranges
  - _Umbral_: n≥200 por par con delta_ratio feature en shadow
  - _Acción_: Añadir DELTA_MIN/MAX por par dict en shadow_predict.py
  - _Estado_: BTC: 0/50 ops con delta_ratio feature | SOL: 0/50 ops con delta_ratio feature

**⏳ H-60MIN-LIVE** — Estrategias 60min → umbral live (IC≥0.08 n≥40)
  - _Umbral_: IC≥0.08 y n≥40 en cualquier subtipo 60min
  - _Acción_: Activar live cuando haya credenciales Polymarket API
  - _Estado_: ETH#60min: n=3098/40 IC=-0.003 PNL=+44.40€ | BTC#60min: n=3806/40 IC=-0.002 PNL=+96.65€ | SOL#60min: n=1474/40 IC=+0.003 PNL=+6.60€ | XRP#60min: n=49/40 IC=+0.010 PNL=+1.35€

**⏳ H-STREAK-COOLDOWN** — Cooldown tras 2 derrotas consecutivas (mismo subtype)
  - _Umbral_: n≥40 tras 2 losses y gap(IC_tras_win - IC_tras_2loss)≥0.05
  - _Acción_: Reducir stake (no desactivar) 1-2h tras 2 derrotas consecutivas en el mismo subtype
  - _Estado_: tras_win IC=+0.045 n=909616 | tras_1loss IC=+0.105 n=682993 | tras_2loss IC=+0.077 n=269492/40 | gap=-0.031 (umbral 0.05)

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
  - _Estado_: SEÑAL POSITIVA confirmada: IC=+0.140 > 0.08 con n=1410 PNL=+762.45€
  - _Datos_: n=1410 IC=+0.140 PNL=+762.45€

**🟡 H-24H-GBM-BUYYES-TARDE** — GBM BUY_YES en tarde europea (15-19h UTC) — señal alcista sostenida
  - _Hipótesis_: Patrón detectado 2026-06-30: GBM BUY_YES funciona consistentemente en 15-19h UTC (17-21h Madrid). IC=+0.136 n=7 a las 17h, +0.097 n=7 a las 19h, +0.080 n=8 a las 15h. Franja de sesión americana donde el mercado tiende a subir. Complementa BUY_NO de las 13-14h. Objetivo: cubrir tarde completa 15-19h UTC.
  - _Umbral_: n≥40 en franja 15-19h y IC>+0.08
  - _Acción_: Si IC>+0.08 con n≥40 → habilitar GBM BUY_YES en live para horas 15-19h UTC (además del BUY_NO actual)
  - _Estado_: SEÑAL POSITIVA confirmada: IC=+0.126 > 0.08 con n=1683 PNL=+744.89€
  - _Datos_: n=1683 IC=+0.126 PNL=+744.89€

**🟡 H-24H-OF-18H** — ORDER_FLOW BUY_NO a las 18h UTC — GBM bloqueado pero OF funciona
  - _Hipótesis_: GBM está en blacklist a las 18h UTC (IC muy negativo). Pero ORDER_FLOW BUY_NO BTC+SOL a las 18h: IC=+0.106 n=11. El blacklist de GBM no debería afectar a OF. Hipótesis: son señales independientes — OF captura flujo real de órdenes mientras GBM falla con el modelo de precios en esa hora. Objetivo: activar OF BUY_NO específicamente a las 18h sin tocar blacklist GBM.
  - _Umbral_: n≥25 y IC>+0.08
  - _Acción_: Si IC>+0.08 con n≥25 → eliminar 18h del blacklist ORDER_FLOW (no del GBM) para recuperar esa hora
  - _Estado_: SEÑAL POSITIVA confirmada: IC=+0.115 > 0.08 con n=102 PNL=+38.94€
  - _Datos_: n=102 IC=+0.115 PNL=+38.94€

**🟡 H-WEEKLY-BUYNO** — WEEKLY_PRICE BUY_NO — dirección dominante con IC muy alto
  - _Hipótesis_: Split por dirección en WEEKLY_PRICE: BUY_NO n=38 WR=66% IC=+0.316 vs BUY_YES n=19 WR=21% IC=-0.579. El mercado semanal de precios tiende a NO cumplir el target → BUY_NO tiene edge estructural fuerte. PNL negativo por apuestas pequeñas y slippage, no por dirección. Candidata live si se confirma con n≥50.
  - _Umbral_: n≥50 y IC>+0.10
  - _Acción_: Si IC>+0.10 con n≥50 → activar WEEKLY_PRICE BUY_NO en live (filtrar BUY_YES). Si IC cae <+0.05 con n≥50 → el edge se ha erosionado.
  - _Estado_: SEÑAL POSITIVA confirmada: IC=+0.324 > 0.1 con n=4919 PNL=+2583.91€
  - _Datos_: n=4919 IC=+0.324 PNL=+2583.91€

**〰️ H-CUSTOM-GBM-17H-BTC** — GBM BTC a las 17h UTC — ¿edge real?
  - _Hipótesis_: La hora 17h UTC aparece como la mejor en historial. ¿Se confirma solo en BTC?
  - _Umbral_: n≥15 y IC>+0.08
  - _Acción_: Boost ×1.2 en GBM BTC a las 17h si se confirma
  - _Estado_: n=1428 IC=+0.054 PNL=+126.01€ — sin señal clara aún (umbral IC: min=0.08 max=None)
  - _Datos_: n=1428 IC=+0.054 PNL=+126.01€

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
  - _Estado_: n=5512 IC=-0.011 PNL=-81.30€ — sin señal clara aún (umbral IC: min=0.08 max=None)
  - _Datos_: n=5512 IC=-0.011 PNL=-81.30€

**〰️ H-CUSTOM-GBM-60MIN-BUYNO** — GBM 60min BUY_NO — tracking por separado
  - _Hipótesis_: En 15min BUY_NO tiene IC=+0.119. ¿Se repite en 60min? Datos actuales: 8/14 (57%) IC=+0.044 — positivo pero débil. Puede ser que 60min requiera dirección alcista (BUY_YES) y no bajista.
  - _Umbral_: n≥30 para confirmar dirección
  - _Acción_: Si IC<0.05 con n≥30 → en 60min priorizar solo BUY_YES; si IC>0.08 → igualar al BUY_YES
  - _Estado_: n=2915 IC=+0.016 PNL=+230.30€ — sin señal clara aún (umbral IC: min=0.05 max=None)
  - _Datos_: n=2915 IC=+0.016 PNL=+230.30€

**〰️ H-CUSTOM-GBM-18H** — GBM a las 18h UTC — ¿blacklist necesario?
  - _Hipótesis_: IC=-0.148 con n=11 en GBM a las 18h UTC. P5 del roadmap: bloquear cuando n≥15. Esta hipótesis hace el tracking automático.
  - _Umbral_: n≥15 y IC<-0.08
  - _Acción_: Auto-añadir 18h a GBM_BLACKLIST cuando IC<-0.08 con n≥15 (P5 roadmap)
  - _Estado_: n=1691 IC=+0.026 PNL=+82.95€ — sin señal clara aún (umbral IC: min=None max=-0.08)
  - _Datos_: n=1691 IC=+0.026 PNL=+82.95€

**🟡 H-CUSTOM-BUYYES-15MIN-POSTFILTRO** — BUY_YES #15min con filtro drift_60min activo — ¿funciona en forward?
  - _Hipótesis_: El filtro drift_60min ∈ [0,+0.5%) se implementó el 2026-06-26. Datos forward desde 2026-06-27: 8/18 (44%) IC=-0.045. Aún n pequeño. Monitorear si el IC sube a +0.10 con n≥40. ACTUALIZADO 2026-07-05: el filtro NO funciona en forward (27jun-05jul): [0,0.25) IC=-0.018 n=195, [0.25,0.5) IC=-0.071 n=82. Se estrecha DRIFT_60_BUY_YES_15M_HI de 0.5 a 0.25 (quita el tramo peor). Ninguna zona drift es positiva — si el IC forward de [0,0.25) no mejora con n≥250, considerar cerrar BUY_YES #15min por completo (coherente con H-CUSTOM-GBM-BUYYES-GLOBAL-MALO).
  - _Umbral_: n≥40 y IC>+0.10 para confirmar el filtro funciona en forward
  - _Acción_: Filtro estrechado a [0,0.25) el 2026-07-05. Si IC forward sigue <0 con n≥250 en la zona restante → proponer cierre total de BUY_YES #15min en shadow_predict.
  - _Estado_: SEÑAL POSITIVA confirmada: IC=+0.129 > 0.1 con n=9538 PNL=+4399.03€
  - _Datos_: n=9538 IC=+0.129 PNL=+4399.03€

**⏳ H-CUSTOM-GBM-SIGMA-BAJO** — GBM con sigma_h muy bajo (<0.0018/h, p1 real) — ¿mercado dormido = más predecible?
  - _Hipótesis_: Hipótesis opuesta a sigma_alto: cuando el mercado está muy quieto, ¿el GBM captura mejor la señal porque hay menos ruido? RECALIBRADO 06-Ago (checkpoint 05-Ago, 'sin verificar todavía'): el umbral original (<0.0008) no era imposible (mínimo real 0.000046) pero SÍ prácticamente congelado -- solo 2/7438 filas de UPDOWN_GBM lo cruzan (p0.1 real ya es 0.001068), a ese ritmo n≥30 tardaría ~100+ días. Recalibrado a p1 real (0.0018, n=68 ya disponibles, >>umbral_n=30) -- mismo espíritu 'sigma muy bajo' pero anclado a un percentil real en vez de un número arbitrario.
  - _Umbral_: 30
  - _Acción_: Si IC>0.10 con n≥30 → boost ×1.2 en señales GBM con sigma_h<0.0018
  - _Estado_: 0/30 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**〰️ H-CUSTOM-BTC15-TENDENCIA** — BTC#15min — ¿el edge está decayendo?
  - _Hipótesis_: Análisis split: primeras 20 ops IC=+0.136 (65%); últimas 20 ops IC=-0.091 (40%). El edge era real pero puede estar desapareciendo. n=43 actual con IC=+0.056 ya bajo umbral. Tracking continuo. ACTUALIZADO 2026-07-02: el agregado IC=-0.022 n=159 mezcla historia pre-filtros. Supervivientes a filtros causales actuales: IC=+0.008 n=131 (break-even). Tercio reciente (30jun-2jul): IC=+0.057. NO desactivar por el agregado — ver H-CUSTOM-BTC15-TARDE para el bolsillo rentable (hora>=16).
  - _Umbral_: n≥50 — si IC<0.04 con n≥50 considerar desactivar BTC#15min
  - _Acción_: NO desactivar por el agregado (confundido por historia pre-filtros). Evaluar sobre supervivientes post-filtro: si IC post-filtro <0 con n>=60 forward → desactivar; si H-CUSTOM-BTC15-TARDE confirma → acotar a tarde en vez de matar.
  - _Estado_: n=4734 IC=+0.076 PNL=+1032.36€ — sin señal clara aún (umbral IC: min=None max=0.02)
  - _Datos_: n=4734 IC=+0.076 PNL=+1032.36€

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
  - _Estado_: n=1917 IC=+0.043 PNL=+156.01€ — sin señal clara aún (umbral IC: min=None max=-0.1)
  - _Datos_: n=1917 IC=+0.043 PNL=+156.01€

**〰️ H-CUSTOM-GBM-10H** — GBM a las 10h UTC — ¿blacklist necesario?
  - _Hipótesis_: IC=-0.175 n=14 PNL=-7.70€. Muy cercano al umbral n≥15 para bloquear. Si IC<-0.08 con n≥15, considerar añadir al blacklist (igual que se hizo con 09h).
  - _Umbral_: n≥15 y IC<-0.08
  - _Acción_: Si IC<-0.08 con n≥15 → añadir 10h a meta.gbm_blacklist_hours_auto en strategy_params.json
  - _Estado_: n=242 IC=-0.016 PNL=-5.07€ — sin señal clara aún (umbral IC: min=None max=-0.08)
  - _Datos_: n=242 IC=-0.016 PNL=-5.07€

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
  - _Estado_: SEÑAL POSITIVA en BTC (IC=+0.294 n=532) pero sin cruzar ≥2 pares más — sin otros pares con datos
  - _Datos_: n=532 IC=+0.294 PNL=+611.34€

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
  - _Estado_: SEÑAL POSITIVA confirmada: IC=+0.117 > 0.02 con n=1510 PNL=+612.92€
  - _Datos_: n=1510 IC=+0.117 PNL=+612.92€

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
  - _Estado_: n=57049 IC=+0.067 PNL=+7516.21€ — sin señal clara aún (umbral IC: min=None max=-0.05)
  - _Datos_: n=57049 IC=+0.067 PNL=+7516.21€

**⏳ H-CUSTOM-LATE-ENTRY-15MIN** — Entrada tardía en ventanas 15min (T_h<0.2) — el edge vive al final de la ventana
  - _Hipótesis_: Detectado 2026-07-02 sobre results.csv: GBM#15min con T_h<0.2 (≤12min restantes al predecir) IC=+0.279 n=61 PNL=+6.38€, vs entrada temprana (T_h≥0.2) IC=-0.024 n=123. Por buckets: T_h 0.15-0.2 (9-12min) IC=+0.353 n=34; T_h 0.08-0.15 (5-9min) IC=+0.217 n=23. Sin confound aparente: las 61 ops tardías están repartidas entre 5 pares, 19 horas distintas y 8 fechas. Mecanismo: con menos tiempo restante la varianza residual cae y el drift observado pesa más en el outcome, pero Polymarket sigue cotizando cerca de 50/50 — mismo mecanismo que el bot VyvanseWithMarijuana explota en ventanas de 5min (H-LATE-WINDOW-5MIN), aplicado a 15min donde hay menos competencia. Hoy las entradas tardías solo ocurren por accidente (mercado descubierto tarde); si confirma, hacerlas deliberadas.
  - _Umbral_: 120
  - _Acción_: Si confirma → segunda pasada deliberada en shadow_predict a mitad de ventana 15min (re-evaluar mercados ya vistos con T_h<0.2), y considerar variante live con la misma barra IC≥0.08 n≥40
  - _Estado_: 0/120 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**🔴 H-CUSTOM-BUYNO-LONGSHOT-15MIN** — BUY_NO longshot en 15min (py_mkt≥0.55) — comprar NO barato pierde
  - _Hipótesis_: Detectado 2026-07-02: GBM#15min BUY_NO con precio_yes_mercado≥0.55 (NO cotiza <0.45, es underdog) IC=-0.333 n=21 PNL=-9.03€, mientras BUY_NO en zona moneda py∈[0.45,0.55) IC=+0.162 n=167 PNL=+31.94€. Es el mismo favorite-longshot bias que documenta Jon-Becker, pero aplicado a nuestro lado NO: cuando el mercado ya cree que sube, comprar NO barato es apostar contra el favorito y pierde sistemáticamente. Complementa H-CUSTOM-LONGSHOT-BIAS (que mide el lado py<0.20 y va mal: IC=-0.133 n=16 — coherente con esta).
  - _Umbral_: n≥40 y IC<-0.10
  - _Acción_: Si confirma → filtro causal en shadow_predict: skip BUY_NO en #15min cuando py_mkt≥0.55 (equivale a exigir que NO sea favorito o moneda justa)
  - _Estado_: SEÑAL NEGATIVA confirmada: IC=-0.114 < -0.1 con n=965 PNL=+177.23€
  - _Datos_: n=965 IC=-0.114 PNL=+177.23€

**〰️ H-CUSTOM-XRP15-BUYNO-LIVE** — XRP#15min BUY_NO — candidato live nº2 (detrás de ETH#15min)
  - _Hipótesis_: Detectado 2026-07-02: XRP#15min BUY_NO IC=+0.257 n=35 PNL=+8.53€ (vs BUY_YES IC=-0.143 n=21 — mismo patrón direccional que ETH). Además el postmortem ya le descubrió patrón ganador propio: sigma_h<0.0125 → IC=+0.200 n=18. XRP es el único par además de ETH con IC positivo sostenido en 15min. Objetivo: segundo subtype live para diversificar — ETH#15min es hoy la única señal con dinero real y un solo subtype es fragilidad estructural (si su edge decae como pasó con BTC#15min, live se queda a cero).
  - _Umbral_: n≥50 y IC>+0.10 (barra live es n≥40 IC≥0.08; se exige margen porque el n=35 del descubrimiento está incluido)
  - _Acción_: Si confirma con n≥50 → proponer añadir XRP#15min a la operativa live (ya cumple estrategias_permitidas_live=UPDOWN_GBM; revisar liquidez del libro XRP antes)
  - _Estado_: n=5431 IC=+0.069 PNL=+645.22€ — sin señal clara aún (umbral IC: min=0.1 max=None)
  - _Datos_: n=5431 IC=+0.069 PNL=+645.22€

**〰️ H-CUSTOM-DAILY-BUYNO** — UPDOWN_GBM#daily BUY_NO — el sesgo anti-YES amplificado en ventanas diarias
  - _Hipótesis_: Detectado 2026-07-02: BUY_NO en ventanas daily va 7/8 (BTC 3/3, ETH 2/2, SOL 2/3), IC=+0.750 n=8 PNL=+11.64€ — el agregado daily completo (IC=+0.110 n=15, único subtipo-ventana de GBM en verde) lo sostiene íntegramente la pata BUY_NO. Mecanismo: extensión de H-CUSTOM-GBM-BUYYES-GLOBAL-MALO — el sesgo retail 'Up' debería ser MÁS fuerte en daily que en 15min (la apuesta optimista direccional de largo plazo es la apuesta retail típica), y en daily el drift damping del GBM importa menos. n mínimo, pero el prior direccional viene de n=507 del patrón global confirmado.
  - _Umbral_: n≥20 y IC>+0.10
  - _Acción_: Si confirma con n≥20 → subir apuesta_kelly del subtipo daily en shadow y trackear hacia barra live (n≥40); daily genera ~1 op/día/par — considerar añadir pares (XRP/DOGE/BNB) para acumular más rápido
  - _Estado_: n=239 IC=-0.085 PNL=+2.10€ — sin señal clara aún (umbral IC: min=0.1 max=None)
  - _Datos_: n=239 IC=-0.085 PNL=+2.10€

**〰️ H-CUSTOM-BTC15-TARDE** — BTC#15min en tarde UTC (hora>=16) — el bolsillo rentable dentro de un subtipo mediocre
  - _Hipótesis_: Detectado 2026-07-02 al analizar si BTC#15min es rescatable en vez de desactivarla: sobre los supervivientes a los filtros causales actuales, hora_utc>=16 da IC=+0.385 n=26 PNL=+4.16€, mientras el agregado del subtipo es IC=-0.044 n=159. Convergen 3 señales independientes: el patron ganador del postmortem (BUY_YES hora>17 IC=+0.125 n=22), H-KELLY-HORA (17h IC=+0.221 n=41 global) y este split. Ademas el tercio temporal reciente (30-jun a 2-jul, ya con filtros activos) esta en IC=+0.057 — el 'declive' de H-CUSTOM-BTC15-TENDENCIA mezclaba historia pre-filtros. CAVEAT: n=26 y encontrado explorando varios splits (riesgo de comparaciones multiples) — la convergencia con las otras 2 señales mitiga pero no elimina; exigir confirmacion forward.
  - _Umbral_: n>=50 y IC>+0.10 en forward
  - _Acción_: Si confirma con n>=50 → candidato live acotado a horas 16-23 UTC (la ventana 15:00-21:30 Madrid ya cubre 14-19:30 UTC, encaja); si ademas H-KELLY-HORA confirma → boost conjunto
  - _Estado_: n=1535 IC=+0.093 PNL=+352.57€ — sin señal clara aún (umbral IC: min=0.1 max=None)
  - _Datos_: n=1535 IC=+0.093 PNL=+352.57€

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
  - _Estado_: n=53559 IC=-0.136 PNL=+3626.54€ — sin señal clara aún (umbral IC: min=0.08 max=None)
  - _Datos_: n=53559 IC=-0.136 PNL=+3626.54€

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
  - _Estado_: n=5943 IC=+0.139 PNL=+4245.99€ — sin señal clara aún (umbral IC: min=None max=0.03)
  - _Datos_: n=5943 IC=+0.139 PNL=+4245.99€

**⏳ H-CUSTOM-BUYYES15-SOLO-TARDIO** — UPDOWN_GBM BUY_YES #15min solo tardío (T_h<0.2) — gate forward hacia live
  - _Hipótesis_: Implementado 2026-07-06 (BUY_YES_15M_TH_MAX=0.2 en shadow_predict): BUY_YES #15min solo se permite en zona tardía. Motivo medido: temprana IC=-0.062 n=404 PNL=-46.2€ vs tardía IC=+0.123 n=51 — el sesgo retail 'Up' infla el YES al inicio de la ventana y se disuelve cerca del cierre (mismo mecanismo que GBM_LATE_15M BUY_YES +0.119 n=672, y coherente con H-CUSTOM-GBM-BUYYES-GLOBAL-MALO y H-CUSTOM-LATE-ENTRY-15MIN). El skip temprano deja el mercado sin predecir y el loop lo re-evalúa → la entrada tardía es deliberada, no accidental. CAVEAT: el n=51 tardío es retrospectivo y multi-par; esta hipótesis mide el FORWARD post-implementación con la barra live (n≥40 IC≥0.08). No proponer live sin además comprobar solapamiento con GBM_LATE_15M (misma ventana/mercados → correlación, techo 2 posiciones misma dirección).
  - _Umbral_: 40
  - _Acción_: Si confirma forward con n≥40 IC≥0.08 → discutir whitelist live SOLO si aporta algo que GBM_LATE_15M no cubre (franja T_h u ocasiones distintas); si IC<0 con n≥40 → cerrar BUY_YES #15min por completo (culmina H-CUSTOM-BUYYES-15MIN-POSTFILTRO).
  - _Estado_: 0/40 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**〰️ H-CUSTOM-GBM-04H-ASIA** — UPDOWN_GBM 04h-05h UTC — media sesión asiática, ¿mejor franja nocturna?
  - _Hipótesis_: Detectado 2026-07-06 al evaluar si la apertura china (01:30 UTC) merece ventana: la apertura en sí es NEGATIVA (01h IC=0.000, 02h IC=-0.066 — mismo mecanismo que los opens US 9/10/18h: flujo informado rompe el GBM), pero la media sesión asiática 04h-05h UTC es la mejor franja nocturna sin ventana: UPDOWN_GBM+GBM_LATE 04h IC=+0.112 n=96, 05h IC=+0.067 n=125, +63€. Mecanismo: mercado tranquilo, sigma baja — coherente con el patrón causal sigma_h<0.0084→IC=+0.125 confirmado el mismo día. CAVEATS: (1) mejor-de-9-horas mirado a posteriori — sesgo de selección, por eso barra n≥40 forward; (2) el shadow no mide fill-ability y a las 04h UTC los libros pueden estar vacíos — medir profundidad con libro_snapshots (motivo fuera_ventana, 24/7) antes de proponer ventana live 06:00-07:00 Madrid. Ver gemela H-CUSTOM-LATE-04H-ASIA. BASELINE 2026-07-06: n=62 IC=-0.016 — en UPDOWN_GBM la franja es PLANA (el edge agregado que motivó la hipótesis era de GBM_LATE); umbral_n=102 para que la evaluación sea forward (+40 sobre baseline).
  - _Umbral_: n≥102 (baseline 62 + 40 forward) y IC>+0.08
  - _Acción_: Si confirma IC≥0.08 n≥40 forward Y la profundidad de libro a 04-05h es viable → proponer a Javi ventana live 06:00-07:00 Madrid (decisión suya, dinero real). Si IC<0 con n≥40 → archivar y no volver a mirar horas sueltas sin mecanismo.
  - _Estado_: n=14410 IC=+0.058 PNL=+1301.01€ — sin señal clara aún (umbral IC: min=0.08 max=None)
  - _Datos_: n=14410 IC=+0.058 PNL=+1301.01€

**🟡 H-CUSTOM-LATE-04H-ASIA** — GBM_LATE_15M 04h-05h UTC — media sesión asiática (gemela de GBM-04H-ASIA)
  - _Hipótesis_: Gemela de H-CUSTOM-GBM-04H-ASIA para la estrategia live principal (GBM_LATE_15M). El tracker no soporta dos strategy_prefix en un filtro — mismas horas, misma barra, misma acción. Se evalúan por separado y solo se propone ventana si AMBAS confirman o la que confirme tiene n≥40 propio. BASELINE 2026-07-06: n=112 IC=+0.123 PNL=+40.09€ — retrospectivo ya positivo, pero es el mismo dato que generó la hipótesis (sesgo de selección). umbral_n=152 exige 40 resoluciones forward antes de confirmar. El edge 04-05h es de GBM_LATE, no de UPDOWN_GBM (ver gemela: plana).
  - _Umbral_: n≥152 (baseline 112 + 40 forward) y IC>+0.08
  - _Acción_: Ver H-CUSTOM-GBM-04H-ASIA — misma decisión conjunta.
  - _Estado_: SEÑAL POSITIVA confirmada: IC=+0.105 > 0.08 con n=6020 PNL=+3484.86€
  - _Datos_: n=6020 IC=+0.105 PNL=+3484.86€

**⏳ H-CUSTOM-UPDOWNGBM-BTC15-TARDIO** — UPDOWN_GBM BTC#15min BUY_YES tardío (T_h<0.2) — lane nueva, no cubierta por GBM_LATE_15M
  - _Hipótesis_: Detectado 2026-07-09 al recalcular el checklist del item 13 (el análisis previo de esa misma sesión, n=510 IC=-0.0195, estaba mal filtrado — mezclaba entrada temprana+tardía; el filtro T_h<0.2 real da n=120 IC=+0.164 agregado, coincidiendo con H-CUSTOM-BUYYES15-SOLO-TARDIO). Aislando BTC: n=49 IC=+0.225 hit 73.5% PNL=+16.68€. BTC no está en pares_permitidos_live en ninguna tupla hoy (GBM_LATE_15M live es solo SOL/XRP/ETH BUY_YES), así que no hay riesgo de duplicar posición real. Comprobado solapamiento con GBM_LATE_15M (misma ventana/mercado): de los 49, 23 son mercados donde GBM_LATE_15M no dispara nada (IC=+0.260 ahí, el edge no depende de colarse en mercados ya cubiertos) y 26 solapan con un BTC BUY_YES de GBM_LATE_15M que existe en shadow pero no está whitelisted (IC=+0.179 en ese subconjunto). CAVEAT: n=49 es un recorte por-par posterior al hallazgo agregado (multiple comparisons) — por eso el umbral aquí es más exigente que el estándar (n≥80, no 40). CAVEAT 2: cero datos de fill-ability — libro_snapshots solo captura tuplas ya en pares_permitidos_live, y esta nunca lo estuvo (12 filas UPDOWN_GBM en todo el histórico, ninguna BTC#15min#BUY_YES). No proponer whitelist sin eso, ver tarea de instrumentación en dev.
  - _Umbral_: 80
  - _Acción_: Si confirma con n≥80 IC≥0.08 Y hay datos de fill-ability viables (pendiente instrumentar) → proponer a Javi añadir UPDOWN_GBM#BTC#15min#BUY_YES a pares_permitidos_live con stake mínimo (dinero real, decisión suya). Si IC cae <0.05 con n≥80 → archivar, era ruido del recorte por-par.
  - _Estado_: 0/80 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**🔴 H-CUSTOM-GBMLATE-PYBAJO-LONGSHOT** — GBM_LATE_15M BUY_YES con prob_yes_modelo<0.53 — mismo sesgo favorito-longshot que el resto del sistema. IMPLEMENTADO 21-Jul
  - _Hipótesis_: Detectado 2026-07-09 buscando por qué correlacionan las pérdidas en la misma ventana (no se encontró causa cruzada limpia — ver H-CUSTOM-GBMLATE-ANCHURA-MERCADO — pero apareció esto por otra vía). Deciles de prob_yes_modelo en GBM_LATE_15M BUY_YES (n=1257, 4 pares): relación MONÓTONA fuerte (decil1 hit 28.8% IC=-0.209 → decil10 hit 81.0% IC=+0.305), el modelo SÍ está bien calibrado en general. Pero por debajo de ≈0.53 el signo es negativo y consistente en los 4 pares (BTC IC=-0.185, ETH -0.171, SOL -0.153, XRP -0.015), n=249, PNL=-32.89€, y EMPEORANDO con el tiempo (1ª mitad IC=-0.095, 2ª mitad IC=-0.209) — no es un efecto que se esté corrigiendo solo. Comprobado el mecanismo: precio_yes_mercado medio en esta zona es 0.35 (min 0.105), el 76% por debajo de 0.45 — es comprar un YES que el propio mercado ya trata de longshot, y GBM_LATE dispara solo porque su estimación (aun siendo <0.53) queda por encima del precio aún más barato del mercado (edge técnico +0.10 de media). Es el MISMO sesgo favorito-longshot que el sistema ya filtra en otros sitios (H-CUSTOM-BUYNO-LONGSHOT-15MIN, PY_MKT_MAX_BUY_NO_ETH15). CAVEAT histórico (ya resuelto, ver ACTUALIZACIÓN 21-Jul): en LIVE (dinero real) la misma zona daba +14.03€ en n=27 — no confirmaba el signo negativo. Cruzado con H-CUSTOM-GBMLATE-ANCHURA-MERCADO (n=802, 05-09jul): esta señal (prob_yes_modelo) es la DOMINANTE — con conviccion sana (>=0.53) la anchura baja no hunde el resultado (sigue en +41.81€); con conviccion baja Y anchura baja juntas es la peor celda (n=86, hit 24.4%, IC=-0.250, PNL=-29.63€); con solo conviccion baja (anchura ok) ya es negativo por sí solo (n=37, IC=-0.090). Tratar como filtro PRIMARIO, la anchura como agravante secundario. ACTUALIZACIÓN 21-Jul (gate cruzado 11-Jul por vigia_pybajo.py, n=290 IC=-0.154; refrescado hoy n=520 IC=-0.190 PNL=-82.41€, reforzado no diluido): filtro IMPLEMENTADO en shadow_predict.py::main() (GBM_LATE_PYBAJO_LONGSHOT_MIN=0.53, aprobado Javi), tras /code-review que exigió el test de permutación que faltaba. Test corrido (analisis_shuffle_pybajo_longshot_21jul.py, reusa sp._shuffle_pvalue): zona baja n=524 hit=30.7% IC=-0.1920 PNL=-87.63€, shuffle p=0.0000/20000 (cola baja) — sobrevive holgadamente, NO es ruido de partición. Split temporal 1ª/2ª mitad ambas negativas y empeorando (-0.159→-0.223), consistente. El caveat live QUEDA RESUELTO: recalculado con metodología del shuffle sobre n=21 trades reales en la zona (join trades.csv↔predictions por market_id), IC=-0.0217, shuffle p=0.4944 — el antiguo +14.03€/n=27 era ruido de muestra pequeña, no una señal real contraria; no hay contradicción entre shadow y live, solo falta de potencia estadística en live. Vigilar forward n del bucket filtrado (ahora congelado, no seguirá creciendo salvo que se reactive) por si el mecanismo cambia.
  - _Umbral_: n≥289 (baseline 249 + 40 forward) e IC<-0.10 en las 4 monedas conjuntas para confirmar — CUMPLIDO, ver ACTUALIZACIÓN 21-Jul
  - _Acción_: IMPLEMENTADO 21-Jul: filtro causal decision==BUY_YES + prob_yes_modelo<0.53 → skip en GBM_LATE_15M, activo en shadow_predict.py (afecta a GBM_LATE_15M#ETH#15min#BUY_YES, live hoy). Validado con shuffle test (p=0.0000, n=524) tras el gap de rigor detectado en /code-review — ya no queda ninguna condición pendiente para archivar.
  - _Estado_: SEÑAL NEGATIVA confirmada: IC=-0.215 < -0.1 con n=6067 PNL=-447.02€
  - _Datos_: n=6067 IC=-0.215 PNL=-447.02€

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
  - _Estado_: n=144 IC=+0.075 PNL=+22.86€ — sin señal clara aún (umbral IC: min=0.08 max=None)
  - _Datos_: n=144 IC=+0.075 PNL=+22.86€

**🔶 H-CUSTOM-LEADLAG-XRP-BUYNO** — LEADLAG_BTC_XRP_15M -- la señal se concentra en BUY_NO, BUY_YES está plano
  - _Hipótesis_: 12-Jul: revisando dead/tracking ideas por petición Javi. El tracker agregado (activa=True, ic_bayes=+0.1154 n=63) ya cruza el umbral histórico de gate n>=40 IC>=0.08, pero mezclaba direcciones. Desagregado: BUY_NO hit=71.9% n=32 z=+2.47 (fuerte); BUY_YES hit=51.6% n=31 z=+0.18 (plano, sin señal). Coherente con el hallazgo offline previo (idea_leadlag_btc_xrp_revive_parcial: BTC-momentum-fills predice BTC->XRP estable en split-half, mecanismo distinto del spot-drift ya refutado). No confirmado a nivel BH-FDR (K=223, z individual no llega a 2.677), pero es la única sub-hipotesis de LEADLAG con dirección consistente con el hallazgo offline. Shadow puro, LEADLAG no esta en pares_permitidos_live ni candidatos_evaluacion_live -- cero riesgo, cero dato de fill-ability todavia.
  - _Umbral_: n>=40 y IC>0.08 (en BUY_NO especificamente, no agregado)
  - _Acción_: Si BUY_NO confirma n>=40 IC>=0.08 sostenido -> considerar instrumentar fill-ability (candidatos_evaluacion_live) antes de cualquier propuesta de whitelist, dado el patron ya conocido de selección adversa en BUY_NO
  - _Estado_: SEÑAL POSITIVA en XRP (IC=+0.099 n=2868) pero sin cruzar ≥2 pares más — sin otros pares con datos
  - _Datos_: n=2868 IC=+0.099 PNL=+579.77€

**⏳ H-CUSTOM-ETH15-BUYNO-TARDIO** — UPDOWN_GBM ETH#15min BUY_NO tardío (T_h<0.2) -- edge fuerte no capturado por el aprendizaje causal automático
  - _Hipótesis_: 12-Jul: desagregando por (activo, dirección) la hipótesis agregada H-CUSTOM-LATE-ENTRY-15MIN (T_h<0.2, sin filtro de dirección, n=261 ic+0.173 agregado). Split por dirección: BTC BUY_YES n=81 ic=+0.235 z=+4.33 (fuerte, coincide con el mecanismo ya conocido/implementado en GBM_LATE_15M#BTC BUY_YES); BTC BUY_NO n=12 z=+0.58 (débil, n insuficiente). ETH BUY_YES n=102 ic=+0.144 z=+2.97 (fuerte); **ETH BUY_NO n=38 ic=+0.250 z=+3.24 -- tan fuerte como el BUY_YES, y NUNCA se había mirado por separado**. Verificado contra strategy_params.json: UPDOWN_GBM#ETH#15min tiene ic_BUY_NO agregado=+0.038 (n=249, sin filtro T_h) -- el aprendizaje causal automático (FEATURE_RULES) no ha encontrado todavía este corte T_h<0.2 específico pese a tener la feature T_h en su base. UPDOWN_GBM no está en pares_permitidos_live en ninguna tupla BUY_NO -- shadow puro, cero riesgo. Casi cruza el gate estándar (n=38 de 40).
  - _Umbral_: 40
  - _Acción_: Si confirma con n>=40 (2 resoluciones más) -> vigilar si el postmortem automático lo descubre solo vía FEATURE_RULES; si no, considerar patrón manual. Dado que BUY_NO ya tiene selección adversa conocida en otras estrategias (GBM_LATE_15M), NO proponer para whitelist sin antes medir fill-ability (candidatos_evaluacion_live) -- mismo patrón de cautela que el resto de hallazgos BUY_NO de esta sesión.
  - _Estado_: 0/40 ops en el filtro definido (IC actual=+0.000 PNL=+0.00€)

**🔶 H-CUSTOM-WEEKLY-SOL-BUYNO-PRECIO-ALTO** — WEEKLY_PRICE SOL BUY_NO -- edge fuerte concentrado en precio alto (py>=0.45), posible pero sin fill-ability medida
  - _Hipótesis_: 06-Ago: hallazgo al minar gate_bucket_propio.json tras extender su cobertura a TODA estrategia en shadow (antes WEEKLY_PRICE era invisible para este mecanismo -- su formato de 3 segmentos, sin marco, no lo soportaba el parseo original). WEEKLY_PRICE#SOL#BUY_NO ya tenia IC agregado fuerte (ic_bayes=0.3605 global, ic_BUY_NO=0.4159 n=224, strategy_params.json) pero JAMAS se habia desagregado por precio. Al hacerlo: el edge NO es uniforme -- buckets bajos [0.20,0.25)/[0.40,0.45) dan pnl/trade positivo pero modesto (+0.459/+0.445, marcados malo_confirmado por quedar muy por debajo del resto, shuffle p=0.000/0.001) mientras [0.45,0.50) (n=133, el bucket mas grande) da pnl/trade +1.249 y [0.50,0.55) (n=19, gate riguroso completo: shuffle p=0.000, split-half consistente ambas mitades) da +1.878, veredicto bueno_confirmado. CAVEAT SERIO -- bucket 0.45 (n=133, el de mas peso) NO pasa split-half: primera mitad diff=-0.006 (nula), segunda mitad diff=+1.123 -- el edge podria ser reciente/emergente, no necesariamente estructural, sin mas n no se puede afirmar que sea estable. CAVEAT MAS SERIO -- WEEKLY_PRICE NUNCA ha estado en pares_permitidos_live ni ha pasado por el camino de ejecucion real: las 429 filas en libro_snapshots.csv son TODAS motivo=candidato_evaluacion (solo observacion de libro), CERO intentos de fill real -- fill-ability completamente desconocida. Antes de proponer cualquier promocion hace falta (1) que bucket 0.45 pase split-half con mas n, (2) medir fill-ability real (requiere activarlo primero solo como observador de ejecucion, sin dinero), (3) cruzar contra ballenas (no aplica directo -- mercados semanales de precio, no UP/DOWN, el timing de ballenas de corto plazo no es la fuente natural aqui).
  - _Umbral_: bucket [0.45,0.55) con n>=200 y split-half consistente en ambas mitades antes de considerar promocion
  - _Acción_: Vigilar crecimiento de gate_bucket_propio.json (cron diario) para este par exacto. Si bucket 0.45 pasa split-half con mas n, siguiente paso es medir fill-ability real (instrumentar solo observacion de libro, cero riesgo) antes de cualquier propuesta de whitelist.
  - _Estado_: SEÑAL POSITIVA en SOL (IC=+0.409 n=705) pero sin cruzar ≥2 pares más — sin otros pares con datos
  - _Datos_: n=705 IC=+0.409 PNL=+1023.96€

**〰️ H-CUSTOM-FAVALTACONV-BNB5M-PAYOUT-NEGATIVO** — ALERTA -- FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB#5min#BUY_YES pierde dinero en TODOS los buckets de precio pese a IC positivo
  - _Hipótesis_: 06-Ago: hallazgo al barrer gate_bucket_propio.json completo tras la extension de hoy. strategy_params.json muestra ic_bayes=+0.158 (n=1448, activa=True) -- a primera vista parece una candidata razonable. Desagregado por precio (gate_bucket_propio.json): pnl/trade NEGATIVO en 5 de 6 buckets (0.70:-0.071 bueno_confirmado[relativo, sigue siendo negativo]/0.75:-0.212 malo_confirmado/0.80:-0.263/0.85:-0.506 malo_confirmado/0.90:-0.090), solo 0.95 (n=6, ruido) da +0.025. pnl/trade ponderado por n en TODO el rango = -0.132EUR/trade sobre n=1447. Mismo patron payout-asimetrico ya conocido en el proyecto (hit-rate alto, breakeven=precio de entrada, entra caro 0.70-0.95 -> paga poco cuando gana, pierde el stake completo cuando falla). IC positivo mide correlacion/direccion, NO mide si el payout deja margen -- exactamente el gap que motivo kelly_precio_gate.py en su dia. Esta hipotesis es una ALERTA, no una oportunidad: documentar para que nadie proponga esta tupla a whitelist guiandose solo por el ic_bayes agregado.
  - _Umbral_: NO promocionar sin resolver el payout asimetrico -- ningun n adicional lo arregla si el mecanismo de precio de entrada no cambia
  - _Acción_: Bloqueo informativo -- si alguna sesion futura propone FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB#5min#BUY_YES para pares_permitidos_live, releer esta nota antes de aprobar. No requiere accion de codigo, es memoria del hallazgo.
  - _Estado_: n=23211 IC=+0.173 PNL=-2821.75€ — sin señal clara aún (umbral IC: min=999 max=None)
  - _Datos_: n=23211 IC=+0.173 PNL=-2821.75€

**🟡 H-CUSTOM-GBMLATE15M-SOL-RESCATE-PRECIO** — GBM_LATE_15M#SOL#15min#BUY_YES (pausada 05-Ago) -- posible rescate con filtro py en [0.45,0.55)
  - _Hipótesis_: 06-Ago: hallazgo al barrer gate_bucket_propio.json. GBM_LATE_15M#SOL#15min#BUY_YES fue PAUSADA el 05-Ago por veto sigma_ewma_delta_pct (ver project_veto_sigma_ewma_gbmlate_05ago). Desagregando por precio: bucket [0.50,0.55) tiene n=411, pnl/trade +0.498, gate riguroso COMPLETO (bueno_confirmado, split-half consistente ambas mitades [0.305,0.273]). El bucket vecino [0.45,0.50) (n=356, sin_concluir todavia) tambien da pnl positivo +0.323. Juntos (0.45-0.55) suman n=767, la mayoria del volumen de la tupla. En cambio [0.20,0.25) (n=20) da pnl=-0.866, malo_confirmado -- el problema parece concentrado en precio bajo, no en toda la tupla. HIPOTESIS: restringir la reactivacion a un filtro de precio py en [0.45,0.55) en vez de mantener la pausa total podria rescatar la mayor parte del edge sin el drenaje que motivo la pausa -- pero el veto sigma_ewma que causo la pausa es una dimension DISTINTA (volatilidad reciente, no precio), asi que ambos filtros podrian ser complementarios, no sustitutos. NO proponer reactivacion sin cruzar este hallazgo con el analisis original de sigma_ewma que motivo la pausa. ACTUALIZADO 06-Ago mismo dia, cruce con sigma_ewma pedido por Javi: filtros COMPLEMENTARIOS confirmado, no redundantes. 4 grupos (n con sigma_ewma disponible, n=1169 total, 767 filtrado a py[0.45,0.55)): solo_precio n=348 hit=59.8% pnl=+0.266; solo_sigma n=41 hit=63.4% pnl=+0.322; AMBOS n=92 hit=75.0% pnl=+0.755 (shuffle p=0.0014, split-half CONSISTENTE ambas mitades +0.511/+0.632); ninguno n=226 hit=42.5% pnl=+0.033 (casi breakeven). El filtro combinado casi TRIPLICA el pnl/trade del filtro de precio solo y confirma con rigor completo -- el edge real de esta tupla esta concentrado en la interseccion de ambos filtros, no en cualquiera de los dos por separado. Sigue pendiente medir fill-ability real antes de proponer reactivacion (mismo caveat que siempre).
  - _Umbral_: YA CONFIRMADO con rigor (shuffle p=0.0014, split-half OK, n=92) -- falta fill-ability real antes de proponer reactivacion
  - _Acción_: Investigacion pendiente: cruzar bucket de precio con el estado de sigma_ewma_delta_pct en las mismas filas. Si son independientes, un filtro combinado (precio Y sigma_ewma) podria ser mas preciso que cualquiera de los dos solo.
  - _Estado_: SEÑAL POSITIVA confirmada: IC=+0.215 > 0.1 con n=391 PNL=+255.49€
  - _Datos_: n=391 IC=+0.215 PNL=+255.49€
