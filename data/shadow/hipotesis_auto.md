# Hipótesis automáticas — 2026-12-05 17:29 UTC
_Generado por shadow_postmortem.py sobre 1612410 resoluciones (PNL=+235842.82€)_

## Patrones causales activos

### BALLENAS_CONFIRMADAS_15M
- **FILTRO** `py_entrada` > `0.495` → IC=-0.239 (n=236)

  - _Acción_: SKIP cuando `py_entrada` > 0.495
  - _Potencial_: sin este filtro IC_bueno=+0.111 (n=746)

- **PATRÓN** `py_entrada` > `0.72` → IC=+0.275 (n=491)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.72 (IC base=+0.123)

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

- **PATRÓN** `py_entrada` > `0.715` → IC=+0.270 (n=454)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.715 (IC base=+0.124)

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
- **PATRÓN** `py_entrada` > `0.68` → IC=+0.206 (n=33173)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.68 (IC base=+0.101)

- **PATRÓN** `libro_liquidez` > `7257.7876` → IC=+0.142 (n=2725)

  - _Acción_: Kelly boost +0.71€ cuando `libro_liquidez` > 7257.7876 (IC base=+0.101)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.128 (n=29996)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.64€ cuando `hora_utc` > 17.0 (IC base=+0.124)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.128 (n=36487)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.64€ cuando `hora_utc` < 7.0 (IC base=+0.124)

- **PATRÓN** `py_entrada` < `0.35` → IC=+0.224 (n=27005)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.35 (IC base=+0.124)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.135 (n=9407)

  - _Acción_: Kelly boost +0.67€ cuando `libro_spread` < 0.01 (IC base=+0.124)

### FAVORITO_CONFIRMADO#BTC#15min
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.174 (n=2302)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.87€ cuando `hora_utc` > 5.0 (IC base=+0.167)

- **PATRÓN** `py_entrada` > `0.755` → IC=+0.358 (n=751)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.755 (IC base=+0.167)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.170 (n=2809)

  - _Acción_: Kelly boost +0.85€ cuando `libro_spread` < 0.01 (IC base=+0.167)

- **PATRÓN** `libro_liquidez` > `16065.6799` → IC=+0.182 (n=731)

  - _Acción_: Kelly boost +0.91€ cuando `libro_liquidez` > 16065.6799 (IC base=+0.167)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.182 (n=2009)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 7.0 (IC base=+0.174)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.176 (n=2254)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.88€ cuando `hora_utc` < 17.0 (IC base=+0.174)

- **PATRÓN** `py_entrada` < `0.265` → IC=+0.328 (n=764)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.265 (IC base=+0.174)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.177 (n=2876)

  - _Acción_: Kelly boost +0.88€ cuando `libro_spread` < 0.01 (IC base=+0.174)

- **PATRÓN** `libro_liquidez` > `15873.772` → IC=+0.181 (n=744)

  - _Acción_: Kelly boost +0.90€ cuando `libro_liquidez` > 15873.772 (IC base=+0.174)

### FAVORITO_CONFIRMADO#BTC#60min
- **FILTRO** `py_entrada` < `0.55` → IC=-0.337 (n=96)

  - _Acción_: SKIP cuando `py_entrada` < 0.55
  - _Potencial_: sin este filtro IC_bueno=+0.086 (n=2647)

- **PATRÓN** `py_entrada` > `0.62` → IC=+0.171 (n=698)

  - _Acción_: Kelly boost +0.86€ cuando `py_entrada` > 0.62 (IC base=+0.071)

- **PATRÓN** `py_entrada` < `0.45` → IC=+0.127 (n=2430)

  - _Acción_: Kelly boost +0.64€ cuando `py_entrada` < 0.45 (IC base=+0.093)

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

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.199 (n=2974)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.99€ cuando `hora_utc` > 7.0 (IC base=+0.189)

- **PATRÓN** `py_entrada` < `0.28` → IC=+0.330 (n=1073)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.28 (IC base=+0.189)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.195 (n=3404)

  - _Acción_: Kelly boost +0.97€ cuando `libro_spread` < 0.01 (IC base=+0.189)

### FAVORITO_CONFIRMADO#ETH#60min
- **PATRÓN** `hora_utc` > `15.0` → IC=+0.132 (n=781)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.66€ cuando `hora_utc` > 15.0 (IC base=+0.129)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.132 (n=1415)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.66€ cuando `hora_utc` < 15.0 (IC base=+0.129)

- **PATRÓN** `py_entrada` > `0.65` → IC=+0.236 (n=732)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.65 (IC base=+0.129)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.138 (n=1265)

  - _Acción_: Kelly boost +0.69€ cuando `libro_spread` < 0.01 (IC base=+0.129)

- **PATRÓN** `libro_liquidez` > `2030.1041` → IC=+0.129 (n=1058)

  - _Acción_: Kelly boost +0.65€ cuando `libro_liquidez` > 2030.1041 (IC base=+0.129)

- **PATRÓN** `libro_liquidez` > `4398.6513` → IC=+0.150 (n=158)

  - _Acción_: Kelly boost +0.75€ cuando `libro_liquidez` > 4398.6513 (IC base=+0.081)

### FAVORITO_CONFIRMADO#SOL#15min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.242 (n=1027)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.224)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.226 (n=2091)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 12.0 (IC base=+0.224)

- **PATRÓN** `py_entrada` > `0.83` → IC=+0.421 (n=1425)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.83 (IC base=+0.224)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.142 (n=771)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.71€ cuando `hora_utc` > 15.0 (IC base=+0.141)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.152 (n=791)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.76€ cuando `hora_utc` < 7.0 (IC base=+0.141)

- **PATRÓN** `py_entrada` < `0.32` → IC=+0.291 (n=567)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.32 (IC base=+0.141)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.141 (n=991)

  - _Acción_: Kelly boost +0.71€ cuando `libro_spread` < 0.01 (IC base=+0.141)

### FAVORITO_CONFIRMADO#SOL#60min
- **FILTRO** `py_entrada` < `0.555` → IC=-0.277 (n=177)

  - _Acción_: SKIP cuando `py_entrada` < 0.555
  - _Potencial_: sin este filtro IC_bueno=+0.167 (n=553)

- **PATRÓN** `py_entrada` > `0.555` → IC=+0.167 (n=553)

  - _Acción_: Kelly boost +0.83€ cuando `py_entrada` > 0.555 (IC base=+0.059)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.145 (n=610)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.73€ cuando `hora_utc` > 17.0 (IC base=+0.128)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.140 (n=1175)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.70€ cuando `hora_utc` < 12.0 (IC base=+0.128)

- **PATRÓN** `py_entrada` < `0.325` → IC=+0.260 (n=551)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.325 (IC base=+0.128)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION
- **FILTRO** `py_entrada` > `0.755` → IC=-0.300 (n=153)

  - _Acción_: SKIP cuando `py_entrada` > 0.755
  - _Potencial_: sin este filtro IC_bueno=-0.179 (n=82)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.193 (n=30015)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.96€ cuando `hora_utc` > 5.0 (IC base=+0.188)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.189 (n=25351)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.94€ cuando `hora_utc` < 15.0 (IC base=+0.188)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.215 (n=9538)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.188)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.336 (n=363)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.188)

- **PATRÓN** `libro_liquidez` > `5024.6381` → IC=+0.335 (n=258)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 5024.6381 (IC base=+0.188)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BNB#15min
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.158 (n=6861)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.79€ cuando `hora_utc` > 5.0 (IC base=+0.154)

- **PATRÓN** `py_entrada` < `0.75` → IC=+0.170 (n=6830)

  - _Acción_: Kelly boost +0.85€ cuando `py_entrada` < 0.75 (IC base=+0.154)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BTC#15min
- **FILTRO** `hora_utc` > `11.0` → IC=-0.380 (n=23)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 11.0
  - _Potencial_: sin este filtro IC_bueno=-0.247 (n=89)

- **FILTRO** `py_entrada` > `0.805` → IC=-0.417 (n=22)

  - _Acción_: SKIP cuando `py_entrada` > 0.805
  - _Potencial_: sin este filtro IC_bueno=-0.239 (n=90)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.206 (n=4378)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.201)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.203 (n=2924)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.201)

- **PATRÓN** `py_entrada` > `0.72` → IC=+0.244 (n=2034)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.72 (IC base=+0.201)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#DOGE#15min
- **PATRÓN** `hora_utc` > `6.0` → IC=+0.178 (n=6317)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.89€ cuando `hora_utc` > 6.0 (IC base=+0.170)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.171 (n=5644)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.85€ cuando `hora_utc` < 15.0 (IC base=+0.170)

- **PATRÓN** `py_entrada` < `0.73` → IC=+0.172 (n=6808)

  - _Acción_: Kelly boost +0.86€ cuando `py_entrada` < 0.73 (IC base=+0.170)

- **PATRÓN** `py_entrada` > `0.71` → IC=+0.179 (n=5242)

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
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.184 (n=6495)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.92€ cuando `hora_utc` > 5.0 (IC base=+0.182)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.184 (n=5511)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.92€ cuando `hora_utc` < 15.0 (IC base=+0.182)

- **PATRÓN** `py_entrada` > `0.73` → IC=+0.199 (n=2060)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.73 (IC base=+0.182)

### FAVORITO_CONFIRMADO_15MIN_EXTREMO
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.430 (n=1122)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.425)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.425 (n=1117)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 17.0 (IC base=+0.425)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.439 (n=1125)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.425)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.430 (n=1177)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.425)

- **PATRÓN** `libro_liquidez` > `14058.852` → IC=+0.453 (n=362)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 14058.852 (IC base=+0.425)

### FAVORITO_CONFIRMADO_15MIN_EXTREMO#BTC#15min
- **PATRÓN** `hora_utc` > `6.0` → IC=+0.438 (n=468)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.439)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.448 (n=326)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.439)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.452 (n=514)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.439)

- **PATRÓN** `libro_liquidez` > `15193.7315` → IC=+0.449 (n=312)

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
- **PATRÓN** `hora_utc` > `7.0` → IC=+0.419 (n=195)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 7.0 (IC base=+0.401)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.420 (n=198)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.401)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION
- **FILTRO** `hora_utc` > `14.0` → IC=-0.324 (n=15)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 14.0
  - _Potencial_: sin este filtro IC_bueno=-0.250 (n=38)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.333 (n=16)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.244 (n=37)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.205 (n=39270)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.199)

- **PATRÓN** `py_entrada` > `0.75` → IC=+0.235 (n=38315)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.75 (IC base=+0.199)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB#5min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.180 (n=5892)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.90€ cuando `hora_utc` > 18.0 (IC base=+0.172)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.173 (n=12688)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.86€ cuando `hora_utc` < 12.0 (IC base=+0.172)

- **PATRÓN** `py_entrada` > `0.71` → IC=+0.181 (n=18389)

  - _Acción_: Kelly boost +0.90€ cuando `py_entrada` > 0.71 (IC base=+0.172)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BTC#5min
- **PATRÓN** `hora_utc` > `6.0` → IC=+0.226 (n=16419)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.223)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.277 (n=6773)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.223)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#DOGE#5min
- **PATRÓN** `hora_utc` > `17.0` → IC=+0.190 (n=6728)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.95€ cuando `hora_utc` > 17.0 (IC base=+0.180)

- **PATRÓN** `py_entrada` > `0.76` → IC=+0.209 (n=6069)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.76 (IC base=+0.180)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#ETH#5min
- **FILTRO** `py_entrada` < `0.855` → IC=-0.357 (n=19)

  - _Acción_: SKIP cuando `py_entrada` < 0.855
  - _Potencial_: sin este filtro IC_bueno=-0.167 (n=7)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.226 (n=6395)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.218)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.222 (n=6349)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.218)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.258 (n=6619)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.218)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#SOL#5min
- **FILTRO** `py_entrada` < `0.775` → IC=-0.206 (n=15)

  - _Acción_: SKIP cuando `py_entrada` < 0.775
  - _Potencial_: sin este filtro IC_bueno=-0.167 (n=10)

- **FILTRO** `libro_liquidez` < `3197.0694` → IC=-0.278 (n=16)

  - _Acción_: SKIP cuando `libro_liquidez` < 3197.0694
  - _Potencial_: sin este filtro IC_bueno=-0.045 (n=9)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.212 (n=6474)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.206)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.253 (n=6912)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.206)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#XRP#5min
- **PATRÓN** `hora_utc` > `17.0` → IC=+0.202 (n=6539)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.196)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.199 (n=6570)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.196)

- **PATRÓN** `py_entrada` > `0.75` → IC=+0.242 (n=6547)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.75 (IC base=+0.196)

### FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA
- **PATRÓN** `py_entrada` < `0.38` → IC=+0.198 (n=14088)

  - _Acción_: Kelly boost +0.99€ cuando `py_entrada` < 0.38 (IC base=+0.118)

- **PATRÓN** `restante_min` > `4.96` → IC=+0.142 (n=15716)

  - _Acción_: Kelly boost +0.71€ cuando `restante_min` > 4.96 (IC base=+0.118)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.121 (n=17643)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.61€ cuando `hora_utc` < 7.0 (IC base=+0.118)

- **PATRÓN** `lag_apertura_s` < `3.29` → IC=+0.142 (n=17448)

  - _Acción_: Kelly boost +0.71€ cuando `lag_apertura_s` < 3.29 (IC base=+0.118)

### FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#DOGE#5min
- **PATRÓN** `py_entrada` < `0.38` → IC=+0.197 (n=6833)

  - _Acción_: Kelly boost +0.99€ cuando `py_entrada` < 0.38 (IC base=+0.119)

- **PATRÓN** `restante_min` > `4.94` → IC=+0.144 (n=8948)

  - _Acción_: Kelly boost +0.72€ cuando `restante_min` > 4.94 (IC base=+0.119)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.127 (n=8777)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.64€ cuando `hora_utc` < 7.0 (IC base=+0.119)

- **PATRÓN** `lag_apertura_s` < `3.64` → IC=+0.145 (n=8677)

  - _Acción_: Kelly boost +0.73€ cuando `lag_apertura_s` < 3.64 (IC base=+0.119)

### FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#XRP#5min
- **PATRÓN** `py_entrada` < `0.38` → IC=+0.198 (n=7255)

  - _Acción_: Kelly boost +0.99€ cuando `py_entrada` < 0.38 (IC base=+0.117)

- **PATRÓN** `restante_min` > `4.95` → IC=+0.138 (n=9436)

  - _Acción_: Kelly boost +0.69€ cuando `restante_min` > 4.95 (IC base=+0.117)

- **PATRÓN** `lag_apertura_s` < `2.84` → IC=+0.138 (n=8757)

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
- **FILTRO** `py_entrada` > `0.735` → IC=-0.355 (n=60)

  - _Acción_: SKIP cuando `py_entrada` > 0.735
  - _Potencial_: sin este filtro IC_bueno=-0.138 (n=186)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.302 (n=225)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.255)

- **PATRÓN** `py_entrada` > `0.86` → IC=+0.379 (n=196)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.86 (IC base=+0.255)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.272 (n=497)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.255)

- **PATRÓN** `libro_liquidez` > `987.2299` → IC=+0.270 (n=586)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 987.2299 (IC base=+0.255)

### FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#SOL#15min
- **FILTRO** `py_entrada` > `0.735` → IC=-0.355 (n=60)

  - _Acción_: SKIP cuando `py_entrada` > 0.735
  - _Potencial_: sin este filtro IC_bueno=-0.138 (n=186)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.302 (n=225)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.255)

- **PATRÓN** `py_entrada` > `0.86` → IC=+0.379 (n=196)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.86 (IC base=+0.255)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.272 (n=497)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.255)

- **PATRÓN** `libro_liquidez` > `987.2299` → IC=+0.270 (n=586)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 987.2299 (IC base=+0.255)

### GBM_LATE_15M
- **PATRÓN** `drift_60min` |x|≤ `0.5242` → IC=+0.138 (n=22700)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.69€ cuando `drift_60min` |x|≤ 0.5242 (IC base=+0.122)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.127 (n=22981)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.63€ cuando `hora_utc` > 6.0 (IC base=+0.122)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.124 (n=15806)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.62€ cuando `hora_utc` < 12.0 (IC base=+0.122)

- **PATRÓN** `ibs_20min` > `0.9697` → IC=+0.244 (n=7570)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9697 (IC base=+0.122)

- **PATRÓN** `dist_vwap_pct` > `0.9226` → IC=+0.282 (n=1184)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.9226 (IC base=+0.122)

- **PATRÓN** `sigma_ewma_delta_pct` > `3.464` → IC=+0.187 (n=11428)

  - _Acción_: Kelly boost +0.93€ cuando `sigma_ewma_delta_pct` > 3.464 (IC base=+0.122)

- **PATRÓN** `volumen_regimen` > `0.6925` → IC=+0.262 (n=6261)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6925 (IC base=+0.122)

- **PATRÓN** `volumen_pendiente_norm` > `0.3053` → IC=+0.252 (n=2378)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3053 (IC base=+0.122)

- **PATRÓN** `volumen_spike_ratio` > `2.7613` → IC=+0.231 (n=5519)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7613 (IC base=+0.122)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.141 (n=10674)

  - _Acción_: Kelly boost +0.71€ cuando `libro_spread` < 0.01 (IC base=+0.122)

- **PATRÓN** `libro_liquidez` > `5166.2181` → IC=+0.147 (n=7567)

  - _Acción_: Kelly boost +0.74€ cuando `libro_liquidez` > 5166.2181 (IC base=+0.122)

- **PATRÓN** `sigma_h` < `0.0058` → IC=+0.128 (n=10946)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.64€ cuando `sigma_h` < 0.0058 (IC base=+0.091)

- **PATRÓN** `ibs_20min` < `0.5625` → IC=+0.146 (n=28844)

  - _Acción_: Kelly boost +0.73€ cuando `ibs_20min` < 0.5625 (IC base=+0.091)

- **PATRÓN** `dist_vwap_pct` > `0.7046` → IC=+0.194 (n=1873)

  - _Acción_: Kelly boost +0.97€ cuando `dist_vwap_pct` > 0.7046 (IC base=+0.091)

- **PATRÓN** `dist_vwap_pct` < `0.1848` → IC=+0.198 (n=11962)

  - _Acción_: Kelly boost +0.99€ cuando `dist_vwap_pct` < 0.1848 (IC base=+0.091)

- **PATRÓN** `volumen_regimen` < `0.69` → IC=+0.203 (n=5304)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.69 (IC base=+0.091)

- **PATRÓN** `volumen_pendiente_norm` > `0.2974` → IC=+0.235 (n=2923)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2974 (IC base=+0.091)

- **PATRÓN** `volumen_spike_ratio` > `2.2972` → IC=+0.216 (n=9319)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2972 (IC base=+0.091)

### GBM_LATE_15M#BNB#15min
- **PATRÓN** `sigma_h` > `0.0086` → IC=+0.228 (n=3222)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0086 (IC base=+0.208)

- **PATRÓN** `drift_60min` |x|≤ `0.4048` → IC=+0.211 (n=4826)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.4048 (IC base=+0.208)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.218 (n=2353)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.208)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.210 (n=3228)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.208)

- **PATRÓN** `ibs_20min` > `0.9797` → IC=+0.266 (n=2188)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9797 (IC base=+0.208)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.866` → IC=+0.286 (n=1143)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.866 (IC base=+0.208)

- **PATRÓN** `volumen_pendiente_norm` > `0.2355` → IC=+0.252 (n=847)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2355 (IC base=+0.208)

- **PATRÓN** `volumen_spike_ratio` > `2.2962` → IC=+0.219 (n=2107)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2962 (IC base=+0.208)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.218 (n=4885)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.208)

- **PATRÓN** `libro_liquidez` > `2077.47` → IC=+0.212 (n=1609)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2077.47 (IC base=+0.208)

- **PATRÓN** `sigma_h` < `0.0111` → IC=+0.239 (n=4452)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0111 (IC base=+0.239)

- **PATRÓN** `sigma_h` > `0.0101` → IC=+0.239 (n=2021)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0101 (IC base=+0.239)

- **PATRÓN** `drift_60min` |x|≤ `0.1007` → IC=+0.269 (n=1484)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1007 (IC base=+0.239)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.249 (n=1657)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.239)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.242 (n=2037)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.239)

- **PATRÓN** `ibs_20min` < `0.0859` → IC=+0.275 (n=1485)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0859 (IC base=+0.239)

- **PATRÓN** `sigma_ewma_delta_pct` < `1.947` → IC=+0.242 (n=4569)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 1.947 (IC base=+0.239)

- **PATRÓN** `volumen_pendiente_norm` < `0.0731` → IC=+0.241 (n=3869)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0731 (IC base=+0.239)

- **PATRÓN** `volumen_pendiente_norm` > `0.2907` → IC=+0.259 (n=595)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2907 (IC base=+0.239)

- **PATRÓN** `volumen_spike_ratio` > `1.8607` → IC=+0.244 (n=2849)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8607 (IC base=+0.239)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.245 (n=2876)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.03 (IC base=+0.239)

### GBM_LATE_15M#BTC#15min
- **PATRÓN** `sigma_h` < `0.0034` → IC=+0.231 (n=1399)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0034 (IC base=+0.217)

- **PATRÓN** `drift_60min` |x|≤ `0.1224` → IC=+0.240 (n=1838)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1224 (IC base=+0.217)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.227 (n=4373)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.217)

- **PATRÓN** `ibs_20min` > `0.8811` → IC=+0.245 (n=1391)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8811 (IC base=+0.217)

- **PATRÓN** `dist_vwap_pct` > `0.7947` → IC=+0.230 (n=680)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7947 (IC base=+0.217)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.639` → IC=+0.264 (n=588)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 10.639 (IC base=+0.217)

- **PATRÓN** `volumen_regimen` > `0.6259` → IC=+0.224 (n=4173)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6259 (IC base=+0.217)

- **PATRÓN** `volumen_pendiente_norm` > `0.2781` → IC=+0.263 (n=577)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2781 (IC base=+0.217)

- **PATRÓN** `volumen_spike_ratio` > `2.4465` → IC=+0.239 (n=1375)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.4465 (IC base=+0.217)

- **PATRÓN** `libro_liquidez` > `14025.5036` → IC=+0.218 (n=1892)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 14025.5036 (IC base=+0.217)

- **PATRÓN** `sigma_h` < `0.004` → IC=+0.179 (n=1992)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.90€ cuando `sigma_h` < 0.004 (IC base=+0.141)

- **PATRÓN** `drift_60min` |x|≤ `0.0875` → IC=+0.162 (n=1509)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.81€ cuando `drift_60min` |x|≤ 0.0875 (IC base=+0.141)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.156 (n=1688)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.78€ cuando `hora_utc` > 17.0 (IC base=+0.141)

- **PATRÓN** `ibs_20min` < `0.3628` → IC=+0.206 (n=3018)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3628 (IC base=+0.141)

- **PATRÓN** `dist_vwap_pct` < `0.1612` → IC=+0.156 (n=4487)

  - _Acción_: Kelly boost +0.78€ cuando `dist_vwap_pct` < 0.1612 (IC base=+0.141)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.601` → IC=+0.151 (n=709)

  - _Acción_: Kelly boost +0.76€ cuando `sigma_ewma_delta_pct` > 10.601 (IC base=+0.141)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.947` → IC=+0.145 (n=4183)

  - _Acción_: Kelly boost +0.72€ cuando `sigma_ewma_delta_pct` < 3.947 (IC base=+0.141)

- **PATRÓN** `volumen_regimen` < `0.6251` → IC=+0.164 (n=1509)

  - _Acción_: Kelly boost +0.82€ cuando `volumen_regimen` < 0.6251 (IC base=+0.141)

- **PATRÓN** `volumen_pendiente_norm` > `0.0974` → IC=+0.165 (n=1621)

  - _Acción_: Kelly boost +0.82€ cuando `volumen_pendiente_norm` > 0.0974 (IC base=+0.141)

- **PATRÓN** `volumen_spike_ratio` < `2.4467` → IC=+0.147 (n=4393)

  - _Acción_: Kelly boost +0.74€ cuando `volumen_spike_ratio` < 2.4467 (IC base=+0.141)

- **PATRÓN** `ballena_activa_n` < `158.0` → IC=+0.193 (n=1445)

  - _Acción_: Kelly boost +0.96€ cuando `ballena_activa_n` < 158.0 (IC base=+0.141)

### GBM_LATE_15M#DOGE#15min
- **PATRÓN** `sigma_h` > `0.0121` → IC=+0.207 (n=2317)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0121 (IC base=+0.192)

- **PATRÓN** `drift_60min` |x|≤ `0.5967` → IC=+0.193 (n=5111)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.96€ cuando `drift_60min` |x|≤ 0.5967 (IC base=+0.192)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.200 (n=5382)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.192)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.250 (n=1980)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.192)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.877` → IC=+0.272 (n=1138)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.877 (IC base=+0.192)

- **PATRÓN** `volumen_pendiente_norm` > `0.351` → IC=+0.227 (n=668)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.351 (IC base=+0.192)

- **PATRÓN** `volumen_spike_ratio` > `2.7417` → IC=+0.206 (n=2269)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7417 (IC base=+0.192)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.197 (n=5740)

  - _Acción_: Kelly boost +0.98€ cuando `libro_spread` < 0.04 (IC base=+0.192)

- **PATRÓN** `libro_liquidez` > `1919.1636` → IC=+0.195 (n=2317)

  - _Acción_: Kelly boost +0.97€ cuando `libro_liquidez` > 1919.1636 (IC base=+0.192)

- **PATRÓN** `sigma_h` < `0.0084` → IC=+0.224 (n=2128)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0084 (IC base=+0.220)

- **PATRÓN** `sigma_h` > `0.0129` → IC=+0.226 (n=1612)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0129 (IC base=+0.220)

- **PATRÓN** `drift_60min` |x|≤ `0.1893` → IC=+0.231 (n=2128)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1893 (IC base=+0.220)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.242 (n=1818)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.220)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.226 (n=2195)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.220)

- **PATRÓN** `ibs_20min` < `0.0571` → IC=+0.263 (n=1612)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0571 (IC base=+0.220)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.583` → IC=+0.266 (n=514)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.583 (IC base=+0.220)

- **PATRÓN** `volumen_pendiente_norm` > `0.3457` → IC=+0.250 (n=702)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3457 (IC base=+0.220)

- **PATRÓN** `volumen_spike_ratio` > `2.1586` → IC=+0.232 (n=3122)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1586 (IC base=+0.220)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.224 (n=2058)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.220)

- **PATRÓN** `libro_liquidez` > `2017.4984` → IC=+0.229 (n=1611)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2017.4984 (IC base=+0.220)

### GBM_LATE_15M#ETH#15min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.174 (n=302)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.078 (n=6114)

- **PATRÓN** `sigma_h` < `0.0042` → IC=+0.135 (n=834)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.68€ cuando `sigma_h` < 0.0042 (IC base=+0.073)

- **PATRÓN** `ibs_20min` > `0.9377` → IC=+0.246 (n=829)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9377 (IC base=+0.073)

- **PATRÓN** `dist_vwap_pct` > `0.6419` → IC=+0.344 (n=280)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.6419 (IC base=+0.073)

- **PATRÓN** `dist_vwap_pct` < `0.3944` → IC=+0.335 (n=1019)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.3944 (IC base=+0.073)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.238` → IC=+0.214 (n=1850)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.238 (IC base=+0.073)

- **PATRÓN** `volumen_regimen` > `1.0855` → IC=+0.355 (n=480)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0855 (IC base=+0.073)

- **PATRÓN** `volumen_pendiente_norm` < `0.0764` → IC=+0.335 (n=677)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0764 (IC base=+0.073)

- **PATRÓN** `volumen_pendiente_norm` > `0.3033` → IC=+0.360 (n=291)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3033 (IC base=+0.073)

- **PATRÓN** `volumen_spike_ratio` < `1.4231` → IC=+0.348 (n=346)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4231 (IC base=+0.073)

- **PATRÓN** `volumen_spike_ratio` > `2.2887` → IC=+0.347 (n=470)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2887 (IC base=+0.073)

- **PATRÓN** `ballena_activa_n` < `142.0` → IC=+0.337 (n=1054)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 142.0 (IC base=+0.073)

- **PATRÓN** `ibs_20min` < `0.0862` → IC=+0.192 (n=1606)

  - _Acción_: Kelly boost +0.96€ cuando `ibs_20min` < 0.0862 (IC base=+0.066)

- **PATRÓN** `dist_vwap_pct` > `0.3848` → IC=+0.170 (n=780)

  - _Acción_: Kelly boost +0.85€ cuando `dist_vwap_pct` > 0.3848 (IC base=+0.066)

- **PATRÓN** `dist_vwap_pct` < `0.1634` → IC=+0.161 (n=3079)

  - _Acción_: Kelly boost +0.80€ cuando `dist_vwap_pct` < 0.1634 (IC base=+0.066)

- **PATRÓN** `volumen_regimen` < `0.8228` → IC=+0.169 (n=2132)

  - _Acción_: Kelly boost +0.85€ cuando `volumen_regimen` < 0.8228 (IC base=+0.066)

- **PATRÓN** `volumen_pendiente_norm` > `0.2781` → IC=+0.200 (n=401)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2781 (IC base=+0.066)

- **PATRÓN** `volumen_spike_ratio` < `1.7674` → IC=+0.162 (n=2059)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_spike_ratio` < 1.7674 (IC base=+0.066)

- **PATRÓN** `volumen_spike_ratio` > `2.1439` → IC=+0.172 (n=1399)

  - _Acción_: Kelly boost +0.86€ cuando `volumen_spike_ratio` > 2.1439 (IC base=+0.066)

### GBM_LATE_15M#SOL#15min
- **FILTRO** `hora_utc` < `17.0` → IC=-0.161 (n=178)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 17.0
  - _Potencial_: sin este filtro IC_bueno=+0.056 (n=999)

- **FILTRO** `ibs_20min` > `0.1852` → IC=-0.122 (n=6059)

  - _Acción_: SKIP cuando `ibs_20min` > 0.1852
  - _Potencial_: sin este filtro IC_bueno=+0.163 (n=2985)

- **FILTRO** `sigma_ewma_delta_pct` > `8.353` → IC=-0.225 (n=980)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 8.353
  - _Potencial_: sin este filtro IC_bueno=-0.004 (n=8064)

- **PATRÓN** `ibs_20min` > `0.871` → IC=+0.197 (n=295)

  - _Acción_: Kelly boost +0.98€ cuando `ibs_20min` > 0.871 (IC base=+0.023)

- **PATRÓN** `dist_vwap_pct` > `0.9831` → IC=+0.263 (n=112)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.9831 (IC base=+0.023)

- **PATRÓN** `dist_vwap_pct` < `0.6061` → IC=+0.254 (n=343)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.6061 (IC base=+0.023)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.149` → IC=+0.139 (n=400)

  - _Acción_: Kelly boost +0.70€ cuando `sigma_ewma_delta_pct` > 2.149 (IC base=+0.023)

- **PATRÓN** `volumen_regimen` > `1.0155` → IC=+0.316 (n=123)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0155 (IC base=+0.023)

- **PATRÓN** `volumen_spike_ratio` < `1.8159` → IC=+0.279 (n=242)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.8159 (IC base=+0.023)

- **PATRÓN** `ibs_20min` < `0.1852` → IC=+0.163 (n=2985)

  - _Acción_: Kelly boost +0.81€ cuando `ibs_20min` < 0.1852 (IC base=-0.028)

- **PATRÓN** `dist_vwap_pct` > `1.0663` → IC=+0.301 (n=134)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.0663 (IC base=-0.028)

- **PATRÓN** `volumen_regimen` < `0.6889` → IC=+0.308 (n=609)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6889 (IC base=-0.028)

- **PATRÓN** `volumen_regimen` > `1.043` → IC=+0.297 (n=628)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.043 (IC base=-0.028)

- **PATRÓN** `volumen_pendiente_norm` > `0.0789` → IC=+0.321 (n=623)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0789 (IC base=-0.028)

- **PATRÓN** `volumen_spike_ratio` < `1.8115` → IC=+0.311 (n=873)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.8115 (IC base=-0.028)

- **PATRÓN** `volumen_spike_ratio` > `1.536` → IC=+0.304 (n=1169)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.536 (IC base=-0.028)

### GBM_LATE_15M#XRP#15min
- **FILTRO** `libro_spread` > `0.03` → IC=-0.184 (n=1622)

  - _Acción_: SKIP cuando `libro_spread` > 0.03
  - _Potencial_: sin este filtro IC_bueno=-0.024 (n=5345)

- **FILTRO** `ibs_20min` > `0.7143` → IC=-0.185 (n=2438)

  - _Acción_: SKIP cuando `ibs_20min` > 0.7143
  - _Potencial_: sin este filtro IC_bueno=+0.076 (n=7373)

- **PATRÓN** `ibs_20min` > `0.7815` → IC=+0.142 (n=2369)

  - _Acción_: Kelly boost +0.71€ cuando `ibs_20min` > 0.7815 (IC base=-0.061)

- **PATRÓN** `dist_vwap_pct` > `0.796` → IC=+0.340 (n=330)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.796 (IC base=-0.061)

- **PATRÓN** `volumen_regimen` > `0.704` → IC=+0.307 (n=1260)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.704 (IC base=-0.061)

- **PATRÓN** `volumen_pendiente_norm` > `0.0777` → IC=+0.301 (n=560)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0777 (IC base=-0.061)

- **PATRÓN** `volumen_spike_ratio` > `1.9065` → IC=+0.302 (n=922)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.9065 (IC base=-0.061)

- **PATRÓN** `dist_vwap_pct` > `1.1423` → IC=+0.290 (n=327)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.1423 (IC base=+0.011)

- **PATRÓN** `volumen_regimen` < `0.7103` → IC=+0.271 (n=1297)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.7103 (IC base=+0.011)

- **PATRÓN** `volumen_regimen` > `1.2102` → IC=+0.279 (n=982)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2102 (IC base=+0.011)

- **PATRÓN** `volumen_pendiente_norm` > `0.2418` → IC=+0.283 (n=528)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2418 (IC base=+0.011)

- **PATRÓN** `volumen_spike_ratio` > `1.5637` → IC=+0.267 (n=2513)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5637 (IC base=+0.011)

### GBM_LATE_15M_ESPACIO_ATR
- **PATRÓN** `sigma_h` > `0.0116` → IC=+0.174 (n=10014)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.87€ cuando `sigma_h` > 0.0116 (IC base=+0.085)

- **PATRÓN** `ibs_20min` > `0.8652` → IC=+0.283 (n=13597)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8652 (IC base=+0.085)

- **PATRÓN** `dist_vwap_pct` > `1.03` → IC=+0.305 (n=1990)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.03 (IC base=+0.085)

- **PATRÓN** `sigma_ewma_delta_pct` > `3.449` → IC=+0.166 (n=13553)

  - _Acción_: Kelly boost +0.83€ cuando `sigma_ewma_delta_pct` > 3.449 (IC base=+0.085)

- **PATRÓN** `volumen_regimen` > `0.6906` → IC=+0.279 (n=10076)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6906 (IC base=+0.085)

- **PATRÓN** `volumen_pendiente_norm` > `0.2952` → IC=+0.298 (n=2517)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2952 (IC base=+0.085)

- **PATRÓN** `volumen_spike_ratio` > `2.6769` → IC=+0.290 (n=5821)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6769 (IC base=+0.085)

- **PATRÓN** `sigma_h` > `0.0075` → IC=+0.140 (n=19580)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.70€ cuando `sigma_h` > 0.0075 (IC base=+0.093)

- **PATRÓN** `ibs_20min` < `0.5131` → IC=+0.177 (n=25816)

  - _Acción_: Kelly boost +0.88€ cuando `ibs_20min` < 0.5131 (IC base=+0.093)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.293` → IC=+0.120 (n=28496)

  - _Acción_: Kelly boost +0.60€ cuando `sigma_ewma_delta_pct` < 3.293 (IC base=+0.093)

- **PATRÓN** `volumen_regimen` < `0.688` → IC=+0.283 (n=4482)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.688 (IC base=+0.093)

- **PATRÓN** `volumen_regimen` > `1.1834` → IC=+0.290 (n=3397)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.1834 (IC base=+0.093)

- **PATRÓN** `volumen_pendiente_norm` > `0.2971` → IC=+0.320 (n=2217)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2971 (IC base=+0.093)

- **PATRÓN** `volumen_spike_ratio` < `1.5821` → IC=+0.301 (n=6695)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5821 (IC base=+0.093)

- **PATRÓN** `volumen_spike_ratio` > `2.2886` → IC=+0.307 (n=6899)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2886 (IC base=+0.093)

### GBM_LATE_15M_ESPACIO_ATR#BNB#15min
- **FILTRO** `ibs_20min` < `0.8295` → IC=-0.159 (n=5280)

  - _Acción_: SKIP cuando `ibs_20min` < 0.8295
  - _Potencial_: sin este filtro IC_bueno=+0.320 (n=2721)

- **FILTRO** `ibs_20min` > `0.6923` → IC=-0.242 (n=1850)

  - _Acción_: SKIP cuando `ibs_20min` > 0.6923
  - _Potencial_: sin este filtro IC_bueno=+0.069 (n=5556)

- **FILTRO** `sigma_ewma_delta_pct` > `4.065` → IC=-0.242 (n=1528)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 4.065
  - _Potencial_: sin este filtro IC_bueno=+0.052 (n=5878)

- **PATRÓN** `ibs_20min` > `0.8295` → IC=+0.320 (n=2721)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8295 (IC base=+0.004)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.568` → IC=+0.225 (n=1413)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 6.568 (IC base=+0.004)

- **PATRÓN** `volumen_pendiente_norm` > `0.2323` → IC=+0.334 (n=511)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2323 (IC base=+0.004)

- **PATRÓN** `volumen_spike_ratio` < `1.4491` → IC=+0.298 (n=834)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4491 (IC base=+0.004)

- **PATRÓN** `volumen_spike_ratio` > `2.2415` → IC=+0.320 (n=1133)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2415 (IC base=+0.004)

- **PATRÓN** `ibs_20min` < `0.1667` → IC=+0.175 (n=1857)

  - _Acción_: Kelly boost +0.87€ cuando `ibs_20min` < 0.1667 (IC base=-0.008)

- **PATRÓN** `volumen_pendiente_norm` < `0.1581` → IC=+0.386 (n=1776)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1581 (IC base=-0.008)

- **PATRÓN** `volumen_spike_ratio` < `2.6437` → IC=+0.388 (n=1697)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.6437 (IC base=-0.008)

### GBM_LATE_15M_ESPACIO_ATR#BTC#15min
- **PATRÓN** `dist_vwap_pct` > `0.1891` → IC=+0.229 (n=1186)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1891 (IC base=+0.009)

- **PATRÓN** `volumen_regimen` < `1.1937` → IC=+0.214 (n=2912)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.1937 (IC base=+0.009)

- **PATRÓN** `volumen_regimen` > `0.694` → IC=+0.222 (n=2602)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.694 (IC base=+0.009)

- **PATRÓN** `volumen_pendiente_norm` > `0.2735` → IC=+0.245 (n=391)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2735 (IC base=+0.009)

- **PATRÓN** `volumen_spike_ratio` < `1.417` → IC=+0.234 (n=961)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.417 (IC base=+0.009)

- **PATRÓN** `volumen_spike_ratio` > `2.4542` → IC=+0.224 (n=960)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.4542 (IC base=+0.009)

- **PATRÓN** `ballena_activa_n` < `356.0` → IC=+0.230 (n=2879)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 356.0 (IC base=+0.009)

- **PATRÓN** `dist_vwap_pct` < `0.2173` → IC=+0.266 (n=2354)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.2173 (IC base=+0.008)

- **PATRÓN** `volumen_regimen` < `0.6765` → IC=+0.255 (n=964)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6765 (IC base=+0.008)

- **PATRÓN** `volumen_regimen` > `1.0152` → IC=+0.268 (n=993)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0152 (IC base=+0.008)

- **PATRÓN** `volumen_pendiente_norm` > `0.2713` → IC=+0.291 (n=285)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2713 (IC base=+0.008)

- **PATRÓN** `volumen_spike_ratio` < `1.5317` → IC=+0.257 (n=941)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5317 (IC base=+0.008)

- **PATRÓN** `volumen_spike_ratio` > `2.1523` → IC=+0.267 (n=969)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1523 (IC base=+0.008)

- **PATRÓN** `ballena_activa_n` < `167.0` → IC=+0.282 (n=723)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 167.0 (IC base=+0.008)

### GBM_LATE_15M_ESPACIO_ATR#DOGE#15min
- **PATRÓN** `sigma_h` > `0.01` → IC=+0.312 (n=2704)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.01 (IC base=+0.285)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.294 (n=4067)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.285)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.286 (n=3601)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.285)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.325 (n=2199)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.285)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.528` → IC=+0.303 (n=2785)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 2.528 (IC base=+0.285)

- **PATRÓN** `volumen_pendiente_norm` < `0.097` → IC=+0.293 (n=3577)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.097 (IC base=+0.285)

- **PATRÓN** `volumen_spike_ratio` > `1.5991` → IC=+0.291 (n=3957)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5991 (IC base=+0.285)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.292 (n=4540)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.285)

- **PATRÓN** `libro_liquidez` > `2024.5984` → IC=+0.292 (n=1352)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2024.5984 (IC base=+0.285)

- **PATRÓN** `sigma_h` > `0.008` → IC=+0.326 (n=3422)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.008 (IC base=+0.305)

- **PATRÓN** `drift_60min` |x|≤ `0.194` → IC=+0.324 (n=1684)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.194 (IC base=+0.305)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.322 (n=1465)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.305)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.310 (n=1724)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.305)

- **PATRÓN** `ibs_20min` < `0.4019` → IC=+0.306 (n=3828)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4019 (IC base=+0.305)

- **PATRÓN** `ibs_20min` > `0.1628` → IC=+0.318 (n=2553)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.1628 (IC base=+0.305)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.955` → IC=+0.319 (n=429)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.955 (IC base=+0.305)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.447` → IC=+0.307 (n=3840)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 2.447 (IC base=+0.305)

- **PATRÓN** `volumen_pendiente_norm` < `0.1993` → IC=+0.306 (n=3823)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1993 (IC base=+0.305)

- **PATRÓN** `volumen_pendiente_norm` > `0.3455` → IC=+0.309 (n=607)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3455 (IC base=+0.305)

- **PATRÓN** `volumen_spike_ratio` > `2.751` → IC=+0.324 (n=1687)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.751 (IC base=+0.305)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.309 (n=1640)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.305)

- **PATRÓN** `libro_liquidez` > `2016.7476` → IC=+0.323 (n=1276)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2016.7476 (IC base=+0.305)

### GBM_LATE_15M_ESPACIO_ATR#ETH#15min
- **PATRÓN** `dist_vwap_pct` > `0.1681` → IC=+0.236 (n=1351)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1681 (IC base=+0.025)

- **PATRÓN** `dist_vwap_pct` < `0.4008` → IC=+0.229 (n=2858)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.4008 (IC base=+0.025)

- **PATRÓN** `volumen_regimen` < `1.1757` → IC=+0.229 (n=2819)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.1757 (IC base=+0.025)

- **PATRÓN** `volumen_regimen` > `0.6733` → IC=+0.232 (n=2518)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6733 (IC base=+0.025)

- **PATRÓN** `volumen_pendiente_norm` < `0.1632` → IC=+0.230 (n=2962)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1632 (IC base=+0.025)

- **PATRÓN** `volumen_pendiente_norm` > `0.2732` → IC=+0.248 (n=359)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2732 (IC base=+0.025)

- **PATRÓN** `volumen_spike_ratio` < `2.4714` → IC=+0.233 (n=2742)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.4714 (IC base=+0.025)

- **PATRÓN** `volumen_spike_ratio` > `1.5003` → IC=+0.234 (n=2449)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5003 (IC base=+0.025)

- **PATRÓN** `ballena_activa_n` < `117.0` → IC=+0.245 (n=2807)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 117.0 (IC base=+0.025)

- **PATRÓN** `ibs_20min` < `0.0911` → IC=+0.156 (n=1913)

  - _Acción_: Kelly boost +0.78€ cuando `ibs_20min` < 0.0911 (IC base=+0.019)

- **PATRÓN** `dist_vwap_pct` < `0.4119` → IC=+0.262 (n=2330)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.4119 (IC base=+0.019)

- **PATRÓN** `volumen_regimen` < `1.1702` → IC=+0.264 (n=2097)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.1702 (IC base=+0.019)

- **PATRÓN** `volumen_regimen` > `0.6051` → IC=+0.263 (n=2097)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6051 (IC base=+0.019)

- **PATRÓN** `volumen_pendiente_norm` < `0.1001` → IC=+0.270 (n=1981)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1001 (IC base=+0.019)

- **PATRÓN** `volumen_pendiente_norm` > `0.2308` → IC=+0.278 (n=363)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2308 (IC base=+0.019)

- **PATRÓN** `volumen_spike_ratio` < `1.7884` → IC=+0.287 (n=1351)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.7884 (IC base=+0.019)

- **PATRÓN** `ballena_activa_n` < `97.0` → IC=+0.291 (n=1819)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 97.0 (IC base=+0.019)

### GBM_LATE_15M_ESPACIO_ATR#SOL#15min
- **FILTRO** `ibs_20min` < `0.7576` → IC=-0.246 (n=3078)

  - _Acción_: SKIP cuando `ibs_20min` < 0.7576
  - _Potencial_: sin este filtro IC_bueno=+0.317 (n=3083)

- **FILTRO** `ibs_20min` > `0.5918` → IC=-0.225 (n=1451)

  - _Acción_: SKIP cuando `ibs_20min` > 0.5918
  - _Potencial_: sin este filtro IC_bueno=+0.174 (n=4358)

- **FILTRO** `sigma_ewma_delta_pct` > `8.205` → IC=-0.252 (n=658)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 8.205
  - _Potencial_: sin este filtro IC_bueno=+0.116 (n=5151)

- **PATRÓN** `ibs_20min` > `0.7576` → IC=+0.317 (n=3083)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.7576 (IC base=+0.036)

- **PATRÓN** `dist_vwap_pct` > `1.1251` → IC=+0.352 (n=438)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.1251 (IC base=+0.036)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.438` → IC=+0.158 (n=2542)

  - _Acción_: Kelly boost +0.79€ cuando `sigma_ewma_delta_pct` > 2.438 (IC base=+0.036)

- **PATRÓN** `volumen_regimen` < `0.841` → IC=+0.349 (n=1524)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.841 (IC base=+0.036)

- **PATRÓN** `volumen_regimen` > `1.1516` → IC=+0.338 (n=762)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.1516 (IC base=+0.036)

- **PATRÓN** `volumen_pendiente_norm` > `0.2771` → IC=+0.364 (n=330)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2771 (IC base=+0.036)

- **PATRÓN** `volumen_spike_ratio` < `1.7993` → IC=+0.356 (n=1483)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.7993 (IC base=+0.036)

- **PATRÓN** `ibs_20min` < `0.5918` → IC=+0.174 (n=4358)

  - _Acción_: Kelly boost +0.87€ cuando `ibs_20min` < 0.5918 (IC base=+0.074)

- **PATRÓN** `dist_vwap_pct` < `0.3382` → IC=+0.278 (n=2455)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.3382 (IC base=+0.074)

- **PATRÓN** `sigma_ewma_delta_pct` < `4.744` → IC=+0.141 (n=4550)

  - _Acción_: Kelly boost +0.70€ cuando `sigma_ewma_delta_pct` < 4.744 (IC base=+0.074)

- **PATRÓN** `volumen_regimen` < `0.6792` → IC=+0.285 (n=1035)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6792 (IC base=+0.074)

- **PATRÓN** `volumen_pendiente_norm` > `0.0724` → IC=+0.302 (n=938)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0724 (IC base=+0.074)

- **PATRÓN** `volumen_spike_ratio` < `2.456` → IC=+0.279 (n=2287)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.456 (IC base=+0.074)

### GBM_LATE_15M_ESPACIO_ATR#XRP#15min
- **PATRÓN** `sigma_h` > `0.0094` → IC=+0.340 (n=3266)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0094 (IC base=+0.310)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.313 (n=3287)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.310)

- **PATRÓN** `hora_utc` < `18.0` → IC=+0.312 (n=3436)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 18.0 (IC base=+0.310)

- **PATRÓN** `ibs_20min` > `0.64` → IC=+0.332 (n=3267)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.64 (IC base=+0.310)

- **PATRÓN** `dist_vwap_pct` > `0.2252` → IC=+0.337 (n=1680)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2252 (IC base=+0.310)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.189` → IC=+0.348 (n=932)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.189 (IC base=+0.310)

- **PATRÓN** `volumen_regimen` > `0.6266` → IC=+0.321 (n=3264)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6266 (IC base=+0.310)

- **PATRÓN** `volumen_pendiente_norm` > `0.2899` → IC=+0.344 (n=467)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2899 (IC base=+0.310)

- **PATRÓN** `volumen_spike_ratio` > `1.5512` → IC=+0.325 (n=2826)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5512 (IC base=+0.310)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.311 (n=3949)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.310)

- **PATRÓN** `libro_liquidez` > `3032.1354` → IC=+0.316 (n=1088)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3032.1354 (IC base=+0.310)

- **PATRÓN** `sigma_h` > `0.0103` → IC=+0.334 (n=3172)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0103 (IC base=+0.313)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.317 (n=3568)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.313)

- **PATRÓN** `ibs_20min` < `0.0263` → IC=+0.344 (n=1561)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0263 (IC base=+0.313)

- **PATRÓN** `dist_vwap_pct` > `1.3466` → IC=+0.317 (n=392)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.3466 (IC base=+0.313)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.516` → IC=+0.333 (n=466)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.516 (IC base=+0.313)

- **PATRÓN** `volumen_regimen` < `0.6323` → IC=+0.318 (n=1183)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6323 (IC base=+0.313)

- **PATRÓN** `volumen_regimen` > `1.2055` → IC=+0.344 (n=1183)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2055 (IC base=+0.313)

- **PATRÓN** `volumen_pendiente_norm` > `0.2928` → IC=+0.355 (n=489)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2928 (IC base=+0.313)

- **PATRÓN** `volumen_spike_ratio` < `1.4259` → IC=+0.322 (n=1120)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4259 (IC base=+0.313)

- **PATRÓN** `volumen_spike_ratio` > `2.1785` → IC=+0.322 (n=1520)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1785 (IC base=+0.313)

### GBM_LATE_15M_MULTIHORIZONTE
- **PATRÓN** `sigma_h` > `0.013` → IC=+0.214 (n=7237)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.013 (IC base=+0.172)

- **PATRÓN** `drift_60min` |x|≤ `0.1306` → IC=+0.192 (n=9547)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.96€ cuando `drift_60min` |x|≤ 0.1306 (IC base=+0.172)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.182 (n=22476)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 5.0 (IC base=+0.172)

- **PATRÓN** `ibs_20min` > `0.531` → IC=+0.227 (n=21690)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.531 (IC base=+0.172)

- **PATRÓN** `dist_vwap_pct` > `0.1755` → IC=+0.203 (n=8035)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1755 (IC base=+0.172)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.685` → IC=+0.260 (n=4266)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.685 (IC base=+0.172)

- **PATRÓN** `volumen_regimen` < `1.1688` → IC=+0.152 (n=14478)

  - _Acción_: Kelly boost +0.76€ cuando `volumen_regimen` < 1.1688 (IC base=+0.172)

- **PATRÓN** `volumen_regimen` > `0.6178` → IC=+0.150 (n=14478)

  - _Acción_: Kelly boost +0.75€ cuando `volumen_regimen` > 0.6178 (IC base=+0.172)

- **PATRÓN** `volumen_pendiente_norm` > `0.2962` → IC=+0.210 (n=3134)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2962 (IC base=+0.172)

- **PATRÓN** `volumen_spike_ratio` > `2.6281` → IC=+0.185 (n=7053)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_spike_ratio` > 2.6281 (IC base=+0.172)

- **PATRÓN** `sigma_h` < `0.0055` → IC=+0.195 (n=7317)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.97€ cuando `sigma_h` < 0.0055 (IC base=+0.188)

- **PATRÓN** `sigma_h` > `0.0085` → IC=+0.188 (n=14647)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.94€ cuando `sigma_h` > 0.0085 (IC base=+0.188)

- **PATRÓN** `drift_60min` |x|≤ `0.0892` → IC=+0.225 (n=7318)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0892 (IC base=+0.188)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.213 (n=8175)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.188)

- **PATRÓN** `ibs_20min` < `0.4043` → IC=+0.247 (n=19319)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4043 (IC base=+0.188)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.34` → IC=+0.197 (n=3423)

  - _Acción_: Kelly boost +0.98€ cuando `sigma_ewma_delta_pct` > 9.34 (IC base=+0.188)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.48` → IC=+0.193 (n=19655)

  - _Acción_: Kelly boost +0.97€ cuando `sigma_ewma_delta_pct` < 2.48 (IC base=+0.188)

- **PATRÓN** `volumen_regimen` < `0.6976` → IC=+0.178 (n=6824)

  - _Acción_: Kelly boost +0.89€ cuando `volumen_regimen` < 0.6976 (IC base=+0.188)

- **PATRÓN** `volumen_pendiente_norm` > `0.2983` → IC=+0.220 (n=3306)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2983 (IC base=+0.188)

- **PATRÓN** `volumen_spike_ratio` > `2.6561` → IC=+0.199 (n=7019)

  - _Acción_: Kelly boost +0.99€ cuando `volumen_spike_ratio` > 2.6561 (IC base=+0.188)

### GBM_LATE_15M_MULTIHORIZONTE#BNB#15min
- **PATRÓN** `sigma_h` > `0.0115` → IC=+0.257 (n=1194)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0115 (IC base=+0.227)

- **PATRÓN** `drift_60min` |x|≤ `0.0772` → IC=+0.262 (n=1187)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0772 (IC base=+0.227)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.233 (n=3701)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.227)

- **PATRÓN** `ibs_20min` > `0.9398` → IC=+0.287 (n=2371)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9398 (IC base=+0.227)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.518` → IC=+0.327 (n=1162)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 6.518 (IC base=+0.227)

- **PATRÓN** `volumen_pendiente_norm` > `0.2845` → IC=+0.283 (n=527)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2845 (IC base=+0.227)

- **PATRÓN** `volumen_spike_ratio` < `1.8413` → IC=+0.224 (n=2276)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.8413 (IC base=+0.227)

- **PATRÓN** `volumen_spike_ratio` > `1.4411` → IC=+0.227 (n=3411)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.4411 (IC base=+0.227)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.235 (n=3619)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.227)

- **PATRÓN** `sigma_h` < `0.0107` → IC=+0.257 (n=3082)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0107 (IC base=+0.253)

- **PATRÓN** `drift_60min` |x|≤ `0.1919` → IC=+0.291 (n=2056)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1919 (IC base=+0.253)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.258 (n=3194)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.253)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.257 (n=2096)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.253)

- **PATRÓN** `ibs_20min` < `0.0091` → IC=+0.308 (n=1028)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0091 (IC base=+0.253)

- **PATRÓN** `sigma_ewma_delta_pct` < `1.96` → IC=+0.258 (n=3057)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 1.96 (IC base=+0.253)

- **PATRÓN** `volumen_pendiente_norm` < `0.1015` → IC=+0.256 (n=2736)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1015 (IC base=+0.253)

- **PATRÓN** `volumen_pendiente_norm` > `0.3016` → IC=+0.274 (n=466)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3016 (IC base=+0.253)

- **PATRÓN** `volumen_spike_ratio` < `1.5514` → IC=+0.267 (n=1305)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5514 (IC base=+0.253)

- **PATRÓN** `volumen_spike_ratio` > `2.6805` → IC=+0.260 (n=989)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6805 (IC base=+0.253)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.261 (n=2005)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.03 (IC base=+0.253)

- **PATRÓN** `libro_liquidez` > `1986.08` → IC=+0.253 (n=1397)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1986.08 (IC base=+0.253)

### GBM_LATE_15M_MULTIHORIZONTE#BTC#15min
- **PATRÓN** `sigma_h` < `0.0035` → IC=+0.188 (n=1118)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.94€ cuando `sigma_h` < 0.0035 (IC base=+0.124)

- **PATRÓN** `drift_60min` |x|≤ `0.0709` → IC=+0.171 (n=1115)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.86€ cuando `drift_60min` |x|≤ 0.0709 (IC base=+0.124)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.141 (n=3468)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.70€ cuando `hora_utc` > 5.0 (IC base=+0.124)

- **PATRÓN** `ibs_20min` > `0.2385` → IC=+0.198 (n=3345)

  - _Acción_: Kelly boost +0.99€ cuando `ibs_20min` > 0.2385 (IC base=+0.124)

- **PATRÓN** `dist_vwap_pct` > `0.204` → IC=+0.206 (n=1576)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.204 (IC base=+0.124)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.466` → IC=+0.198 (n=594)

  - _Acción_: Kelly boost +0.99€ cuando `sigma_ewma_delta_pct` > 11.466 (IC base=+0.124)

- **PATRÓN** `volumen_regimen` < `0.8481` → IC=+0.134 (n=2230)

  - _Acción_: Kelly boost +0.67€ cuando `volumen_regimen` < 0.8481 (IC base=+0.124)

- **PATRÓN** `volumen_regimen` > `1.1833` → IC=+0.127 (n=1115)

  - _Acción_: Kelly boost +0.63€ cuando `volumen_regimen` > 1.1833 (IC base=+0.124)

- **PATRÓN** `volumen_pendiente_norm` > `0.2761` → IC=+0.174 (n=508)

  - _Acción_: Kelly boost +0.87€ cuando `volumen_pendiente_norm` > 0.2761 (IC base=+0.124)

- **PATRÓN** `volumen_spike_ratio` < `1.4113` → IC=+0.126 (n=1100)

  - _Acción_: Kelly boost +0.63€ cuando `volumen_spike_ratio` < 1.4113 (IC base=+0.124)

- **PATRÓN** `volumen_spike_ratio` > `2.4618` → IC=+0.140 (n=1099)

  - _Acción_: Kelly boost +0.70€ cuando `volumen_spike_ratio` > 2.4618 (IC base=+0.124)

- **PATRÓN** `ballena_activa_n` < `372.0` → IC=+0.126 (n=3271)

  - _Acción_: Kelly boost +0.63€ cuando `ballena_activa_n` < 372.0 (IC base=+0.124)

- **PATRÓN** `sigma_h` < `0.0064` → IC=+0.180 (n=3219)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.90€ cuando `sigma_h` < 0.0064 (IC base=+0.160)

- **PATRÓN** `drift_60min` |x|≤ `0.2783` → IC=+0.177 (n=3218)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.89€ cuando `drift_60min` |x|≤ 0.2783 (IC base=+0.160)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.188 (n=1365)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.94€ cuando `hora_utc` > 17.0 (IC base=+0.160)

- **PATRÓN** `ibs_20min` < `0.4655` → IC=+0.226 (n=3218)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4655 (IC base=+0.160)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.829` → IC=+0.188 (n=675)

  - _Acción_: Kelly boost +0.94€ cuando `sigma_ewma_delta_pct` > 10.829 (IC base=+0.160)

- **PATRÓN** `sigma_ewma_delta_pct` < `4.012` → IC=+0.162 (n=3224)

  - _Acción_: Kelly boost +0.81€ cuando `sigma_ewma_delta_pct` < 4.012 (IC base=+0.160)

- **PATRÓN** `volumen_regimen` < `0.6344` → IC=+0.188 (n=1219)

  - _Acción_: Kelly boost +0.94€ cuando `volumen_regimen` < 0.6344 (IC base=+0.160)

- **PATRÓN** `volumen_pendiente_norm` < `0.0963` → IC=+0.161 (n=3254)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_pendiente_norm` < 0.0963 (IC base=+0.160)

- **PATRÓN** `volumen_spike_ratio` < `2.4908` → IC=+0.163 (n=3528)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_spike_ratio` < 2.4908 (IC base=+0.160)

- **PATRÓN** `ballena_activa_n` < `164.0` → IC=+0.209 (n=1155)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 164.0 (IC base=+0.160)

### GBM_LATE_15M_MULTIHORIZONTE#DOGE#15min
- **PATRÓN** `sigma_h` > `0.0121` → IC=+0.233 (n=1658)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0121 (IC base=+0.211)

- **PATRÓN** `drift_60min` |x|≤ `0.2642` → IC=+0.235 (n=2437)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.2642 (IC base=+0.211)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.219 (n=3820)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.211)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.287 (n=1945)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.211)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.987` → IC=+0.302 (n=870)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.987 (IC base=+0.211)

- **PATRÓN** `volumen_pendiente_norm` > `0.351` → IC=+0.237 (n=522)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.351 (IC base=+0.211)

- **PATRÓN** `volumen_spike_ratio` > `2.1801` → IC=+0.220 (n=2386)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1801 (IC base=+0.211)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.212 (n=4114)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.211)

- **PATRÓN** `libro_liquidez` > `1913.1775` → IC=+0.222 (n=1657)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1913.1775 (IC base=+0.211)

- **PATRÓN** `sigma_h` < `0.0114` → IC=+0.241 (n=2958)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0114 (IC base=+0.237)

- **PATRÓN** `drift_60min` |x|≤ `0.144` → IC=+0.274 (n=1478)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.144 (IC base=+0.237)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.273 (n=1265)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.237)

- **PATRÓN** `ibs_20min` < `0.049` → IC=+0.290 (n=1477)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.049 (IC base=+0.237)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.615` → IC=+0.280 (n=439)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.615 (IC base=+0.237)

- **PATRÓN** `volumen_pendiente_norm` > `0.352` → IC=+0.276 (n=556)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.352 (IC base=+0.237)

- **PATRÓN** `volumen_spike_ratio` > `2.1761` → IC=+0.252 (n=2174)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1761 (IC base=+0.237)

- **PATRÓN** `libro_liquidez` > `2012.6284` → IC=+0.252 (n=1119)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2012.6284 (IC base=+0.237)

### GBM_LATE_15M_MULTIHORIZONTE#ETH#15min
- **PATRÓN** `sigma_h` < `0.0041` → IC=+0.186 (n=1198)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.93€ cuando `sigma_h` < 0.0041 (IC base=+0.126)

- **PATRÓN** `drift_60min` |x|≤ `0.084` → IC=+0.167 (n=1198)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.83€ cuando `drift_60min` |x|≤ 0.084 (IC base=+0.126)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.136 (n=3697)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.68€ cuando `hora_utc` > 5.0 (IC base=+0.126)

- **PATRÓN** `ibs_20min` > `0.2374` → IC=+0.187 (n=3586)

  - _Acción_: Kelly boost +0.93€ cuando `ibs_20min` > 0.2374 (IC base=+0.126)

- **PATRÓN** `dist_vwap_pct` > `0.156` → IC=+0.187 (n=1996)

  - _Acción_: Kelly boost +0.94€ cuando `dist_vwap_pct` > 0.156 (IC base=+0.126)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.246` → IC=+0.204 (n=610)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 11.246 (IC base=+0.126)

- **PATRÓN** `volumen_regimen` < `0.8328` → IC=+0.137 (n=2391)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_regimen` < 0.8328 (IC base=+0.126)

- **PATRÓN** `volumen_pendiente_norm` > `0.2885` → IC=+0.186 (n=542)

  - _Acción_: Kelly boost +0.93€ cuando `volumen_pendiente_norm` > 0.2885 (IC base=+0.126)

- **PATRÓN** `volumen_spike_ratio` > `2.5146` → IC=+0.141 (n=1171)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_spike_ratio` > 2.5146 (IC base=+0.126)

- **PATRÓN** `libro_liquidez` > `6903.0707` → IC=+0.197 (n=1626)

  - _Acción_: Kelly boost +0.99€ cuando `libro_liquidez` > 6903.0707 (IC base=+0.126)

- **PATRÓN** `ballena_activa_n` < `124.0` → IC=+0.126 (n=3534)

  - _Acción_: Kelly boost +0.63€ cuando `ballena_activa_n` < 124.0 (IC base=+0.126)

- **PATRÓN** `sigma_h` < `0.0059` → IC=+0.175 (n=2587)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.88€ cuando `sigma_h` < 0.0059 (IC base=+0.140)

- **PATRÓN** `drift_60min` |x|≤ `0.4523` → IC=+0.156 (n=3874)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.78€ cuando `drift_60min` |x|≤ 0.4523 (IC base=+0.140)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.169 (n=1858)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.85€ cuando `hora_utc` > 15.0 (IC base=+0.140)

- **PATRÓN** `ibs_20min` < `0.6677` → IC=+0.195 (n=3872)

  - _Acción_: Kelly boost +0.97€ cuando `ibs_20min` < 0.6677 (IC base=+0.140)

- **PATRÓN** `dist_vwap_pct` < `0.1813` → IC=+0.163 (n=3994)

  - _Acción_: Kelly boost +0.81€ cuando `dist_vwap_pct` < 0.1813 (IC base=+0.140)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.072` → IC=+0.154 (n=700)

  - _Acción_: Kelly boost +0.77€ cuando `sigma_ewma_delta_pct` > 11.072 (IC base=+0.140)

- **PATRÓN** `volumen_regimen` < `0.6861` → IC=+0.164 (n=1704)

  - _Acción_: Kelly boost +0.82€ cuando `volumen_regimen` < 0.6861 (IC base=+0.140)

- **PATRÓN** `volumen_pendiente_norm` > `0.2952` → IC=+0.172 (n=583)

  - _Acción_: Kelly boost +0.86€ cuando `volumen_pendiente_norm` > 0.2952 (IC base=+0.140)

- **PATRÓN** `volumen_spike_ratio` < `1.8021` → IC=+0.143 (n=2467)

  - _Acción_: Kelly boost +0.72€ cuando `volumen_spike_ratio` < 1.8021 (IC base=+0.140)

- **PATRÓN** `volumen_spike_ratio` > `1.4171` → IC=+0.141 (n=3700)

  - _Acción_: Kelly boost +0.70€ cuando `volumen_spike_ratio` > 1.4171 (IC base=+0.140)

- **PATRÓN** `libro_liquidez` > `6683.3422` → IC=+0.195 (n=1756)

  - _Acción_: Kelly boost +0.98€ cuando `libro_liquidez` > 6683.3422 (IC base=+0.140)

- **PATRÓN** `ballena_activa_n` < `46.0` → IC=+0.182 (n=1275)

  - _Acción_: Kelly boost +0.91€ cuando `ballena_activa_n` < 46.0 (IC base=+0.140)

### GBM_LATE_15M_MULTIHORIZONTE#SOL#15min
- **PATRÓN** `sigma_h` > `0.0101` → IC=+0.157 (n=2659)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.78€ cuando `sigma_h` > 0.0101 (IC base=+0.123)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.135 (n=4090)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.68€ cuando `hora_utc` > 5.0 (IC base=+0.123)

- **PATRÓN** `ibs_20min` > `0.4706` → IC=+0.206 (n=3998)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.4706 (IC base=+0.123)

- **PATRÓN** `dist_vwap_pct` > `0.8054` → IC=+0.213 (n=997)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.8054 (IC base=+0.123)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.862` → IC=+0.278 (n=831)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.862 (IC base=+0.123)

- **PATRÓN** `volumen_regimen` < `1.1651` → IC=+0.133 (n=3987)

  - _Acción_: Kelly boost +0.67€ cuando `volumen_regimen` < 1.1651 (IC base=+0.123)

- **PATRÓN** `volumen_regimen` > `0.6207` → IC=+0.126 (n=3987)

  - _Acción_: Kelly boost +0.63€ cuando `volumen_regimen` > 0.6207 (IC base=+0.123)

- **PATRÓN** `volumen_pendiente_norm` < `0.1644` → IC=+0.124 (n=4068)

  - _Acción_: Kelly boost +0.62€ cuando `volumen_pendiente_norm` < 0.1644 (IC base=+0.123)

- **PATRÓN** `volumen_pendiente_norm` > `0.2854` → IC=+0.132 (n=555)

  - _Acción_: Kelly boost +0.66€ cuando `volumen_pendiente_norm` > 0.2854 (IC base=+0.123)

- **PATRÓN** `volumen_spike_ratio` < `2.4956` → IC=+0.125 (n=3877)

  - _Acción_: Kelly boost +0.62€ cuando `volumen_spike_ratio` < 2.4956 (IC base=+0.123)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.128 (n=4750)

  - _Acción_: Kelly boost +0.64€ cuando `libro_spread` < 0.03 (IC base=+0.123)

- **PATRÓN** `libro_liquidez` > `2700.3136` → IC=+0.200 (n=1808)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2700.3136 (IC base=+0.123)

- **PATRÓN** `sigma_h` < `0.0114` → IC=+0.153 (n=3724)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.77€ cuando `sigma_h` < 0.0114 (IC base=+0.127)

- **PATRÓN** `drift_60min` |x|≤ `0.1249` → IC=+0.177 (n=1409)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.88€ cuando `drift_60min` |x|≤ 0.1249 (IC base=+0.127)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.143 (n=4326)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.72€ cuando `hora_utc` > 5.0 (IC base=+0.127)

- **PATRÓN** `ibs_20min` < `0.4857` → IC=+0.241 (n=3720)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4857 (IC base=+0.127)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.217` → IC=+0.148 (n=3741)

  - _Acción_: Kelly boost +0.74€ cuando `sigma_ewma_delta_pct` < 2.217 (IC base=+0.127)

- **PATRÓN** `volumen_regimen` < `1.1853` → IC=+0.132 (n=4227)

  - _Acción_: Kelly boost +0.66€ cuando `volumen_regimen` < 1.1853 (IC base=+0.127)

- **PATRÓN** `volumen_pendiente_norm` > `0.2836` → IC=+0.161 (n=606)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_pendiente_norm` > 0.2836 (IC base=+0.127)

- **PATRÓN** `volumen_spike_ratio` < `1.4467` → IC=+0.143 (n=1344)

  - _Acción_: Kelly boost +0.72€ cuando `volumen_spike_ratio` < 1.4467 (IC base=+0.127)

- **PATRÓN** `volumen_spike_ratio` > `2.5119` → IC=+0.137 (n=1344)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_spike_ratio` > 2.5119 (IC base=+0.127)

- **PATRÓN** `libro_liquidez` > `2603.8733` → IC=+0.193 (n=1916)

  - _Acción_: Kelly boost +0.97€ cuando `libro_liquidez` > 2603.8733 (IC base=+0.127)

### GBM_LATE_15M_MULTIHORIZONTE#XRP#15min
- **PATRÓN** `sigma_h` > `0.0105` → IC=+0.242 (n=3562)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0105 (IC base=+0.223)

- **PATRÓN** `drift_60min` |x|≤ `0.1246` → IC=+0.236 (n=1189)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1246 (IC base=+0.223)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.226 (n=3700)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.223)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.225 (n=3213)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.223)

- **PATRÓN** `ibs_20min` > `0.6667` → IC=+0.251 (n=3561)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.6667 (IC base=+0.223)

- **PATRÓN** `dist_vwap_pct` > `0.1899` → IC=+0.231 (n=2152)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1899 (IC base=+0.223)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.324` → IC=+0.278 (n=898)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.324 (IC base=+0.223)

- **PATRÓN** `volumen_regimen` > `0.6153` → IC=+0.231 (n=3562)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6153 (IC base=+0.223)

- **PATRÓN** `volumen_pendiente_norm` > `0.2928` → IC=+0.264 (n=490)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2928 (IC base=+0.223)

- **PATRÓN** `volumen_spike_ratio` > `1.4431` → IC=+0.227 (n=3483)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.4431 (IC base=+0.223)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.224 (n=4386)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.223)

- **PATRÓN** `libro_liquidez` > `2652.8221` → IC=+0.229 (n=2374)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2652.8221 (IC base=+0.223)

- **PATRÓN** `sigma_h` > `0.0098` → IC=+0.242 (n=3754)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0098 (IC base=+0.237)

- **PATRÓN** `drift_60min` |x|≤ `0.6301` → IC=+0.246 (n=3754)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.6301 (IC base=+0.237)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.251 (n=1839)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.237)

- **PATRÓN** `ibs_20min` < `0.0434` → IC=+0.297 (n=1652)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0434 (IC base=+0.237)

- **PATRÓN** `dist_vwap_pct` > `1.2454` → IC=+0.252 (n=304)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.2454 (IC base=+0.237)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.519` → IC=+0.273 (n=522)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.519 (IC base=+0.237)

- **PATRÓN** `volumen_regimen` < `0.7016` → IC=+0.243 (n=1652)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.7016 (IC base=+0.237)

- **PATRÓN** `volumen_regimen` > `1.1934` → IC=+0.241 (n=1251)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.1934 (IC base=+0.237)

- **PATRÓN** `volumen_pendiente_norm` > `0.2921` → IC=+0.290 (n=537)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2921 (IC base=+0.237)

- **PATRÓN** `volumen_spike_ratio` < `1.8599` → IC=+0.235 (n=2382)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.8599 (IC base=+0.237)

- **PATRÓN** `volumen_spike_ratio` > `1.5635` → IC=+0.238 (n=3192)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5635 (IC base=+0.237)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.239 (n=4550)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.237)

- **PATRÓN** `libro_liquidez` > `3010.4154` → IC=+0.237 (n=1251)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3010.4154 (IC base=+0.237)

### GBM_LATE_15M_PYCONFIRMADO
- **PATRÓN** `sigma_h` < `0.0045` → IC=+0.193 (n=1945)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.97€ cuando `sigma_h` < 0.0045 (IC base=+0.150)

- **PATRÓN** `drift_60min` |x|≤ `0.1524` → IC=+0.167 (n=2560)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.84€ cuando `drift_60min` |x|≤ 0.1524 (IC base=+0.150)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.182 (n=2804)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 15.0 (IC base=+0.150)

- **PATRÓN** `ibs_20min` > `0.4118` → IC=+0.195 (n=5197)

  - _Acción_: Kelly boost +0.97€ cuando `ibs_20min` > 0.4118 (IC base=+0.150)

- **PATRÓN** `dist_vwap_pct` > `0.9468` → IC=+0.178 (n=856)

  - _Acción_: Kelly boost +0.89€ cuando `dist_vwap_pct` > 0.9468 (IC base=+0.150)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.42` → IC=+0.213 (n=920)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.42 (IC base=+0.150)

- **PATRÓN** `volumen_regimen` < `0.8496` → IC=+0.160 (n=3529)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_regimen` < 0.8496 (IC base=+0.150)

- **PATRÓN** `volumen_regimen` > `1.1832` → IC=+0.156 (n=1764)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_regimen` > 1.1832 (IC base=+0.150)

- **PATRÓN** `volumen_pendiente_norm` > `0.1554` → IC=+0.171 (n=1494)

  - _Acción_: Kelly boost +0.85€ cuando `volumen_pendiente_norm` > 0.1554 (IC base=+0.150)

- **PATRÓN** `volumen_spike_ratio` < `2.5018` → IC=+0.151 (n=5690)

  - _Acción_: Kelly boost +0.75€ cuando `volumen_spike_ratio` < 2.5018 (IC base=+0.150)

- **PATRÓN** `volumen_spike_ratio` > `1.8164` → IC=+0.153 (n=3793)

  - _Acción_: Kelly boost +0.77€ cuando `volumen_spike_ratio` > 1.8164 (IC base=+0.150)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.152 (n=6264)

  - _Acción_: Kelly boost +0.76€ cuando `libro_spread` < 0.02 (IC base=+0.150)

- **PATRÓN** `libro_liquidez` > `7302.6535` → IC=+0.176 (n=2637)

  - _Acción_: Kelly boost +0.88€ cuando `libro_liquidez` > 7302.6535 (IC base=+0.150)

- **PATRÓN** `ibs_20min` < `0.3939` → IC=+0.180 (n=4271)

  - _Acción_: Kelly boost +0.90€ cuando `ibs_20min` < 0.3939 (IC base=+0.105)

### GBM_LATE_15M_PYCONFIRMADO#BTC#15min
- **PATRÓN** `sigma_h` < `0.0073` → IC=+0.187 (n=1488)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.94€ cuando `sigma_h` < 0.0073 (IC base=+0.173)

- **PATRÓN** `drift_60min` |x|≤ `0.399` → IC=+0.189 (n=1488)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.94€ cuando `drift_60min` |x|≤ 0.399 (IC base=+0.173)

- **PATRÓN** `hora_utc` > `8.0` → IC=+0.204 (n=1335)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 8.0 (IC base=+0.173)

- **PATRÓN** `ibs_20min` > `0.3188` → IC=+0.214 (n=1329)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.3188 (IC base=+0.173)

- **PATRÓN** `dist_vwap_pct` > `0.2015` → IC=+0.206 (n=562)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2015 (IC base=+0.173)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.723` → IC=+0.215 (n=279)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.723 (IC base=+0.173)

- **PATRÓN** `volumen_regimen` < `0.8539` → IC=+0.188 (n=992)

  - _Acción_: Kelly boost +0.94€ cuando `volumen_regimen` < 0.8539 (IC base=+0.173)

- **PATRÓN** `volumen_regimen` > `1.2001` → IC=+0.175 (n=496)

  - _Acción_: Kelly boost +0.87€ cuando `volumen_regimen` > 1.2001 (IC base=+0.173)

- **PATRÓN** `volumen_pendiente_norm` > `0.0895` → IC=+0.193 (n=512)

  - _Acción_: Kelly boost +0.96€ cuando `volumen_pendiente_norm` > 0.0895 (IC base=+0.173)

- **PATRÓN** `volumen_spike_ratio` < `2.1334` → IC=+0.182 (n=1288)

  - _Acción_: Kelly boost +0.91€ cuando `volumen_spike_ratio` < 2.1334 (IC base=+0.173)

- **PATRÓN** `volumen_spike_ratio` > `1.3943` → IC=+0.177 (n=1464)

  - _Acción_: Kelly boost +0.88€ cuando `volumen_spike_ratio` > 1.3943 (IC base=+0.173)

- **PATRÓN** `libro_liquidez` > `15168.2778` → IC=+0.210 (n=675)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 15168.2778 (IC base=+0.173)

- **PATRÓN** `sigma_h` < `0.0034` → IC=+0.156 (n=609)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.78€ cuando `sigma_h` < 0.0034 (IC base=+0.092)

- **PATRÓN** `ibs_20min` < `0.2085` → IC=+0.203 (n=802)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.2085 (IC base=+0.092)

- **PATRÓN** `ballena_activa_n` < `215.0` → IC=+0.164 (n=1196)

  - _Acción_: Kelly boost +0.82€ cuando `ballena_activa_n` < 215.0 (IC base=+0.092)

### GBM_LATE_15M_PYCONFIRMADO#ETH#15min
- **PATRÓN** `sigma_h` < `0.0038` → IC=+0.235 (n=572)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0038 (IC base=+0.147)

- **PATRÓN** `drift_60min` |x|≤ `0.1383` → IC=+0.161 (n=754)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.81€ cuando `drift_60min` |x|≤ 0.1383 (IC base=+0.147)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.163 (n=1779)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.82€ cuando `hora_utc` > 5.0 (IC base=+0.147)

- **PATRÓN** `ibs_20min` > `0.7651` → IC=+0.261 (n=777)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.7651 (IC base=+0.147)

- **PATRÓN** `dist_vwap_pct` > `0.1633` → IC=+0.167 (n=806)

  - _Acción_: Kelly boost +0.84€ cuando `dist_vwap_pct` > 0.1633 (IC base=+0.147)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.086` → IC=+0.199 (n=244)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 10.086 (IC base=+0.147)

- **PATRÓN** `volumen_regimen` < `0.8289` → IC=+0.158 (n=1142)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_regimen` < 0.8289 (IC base=+0.147)

- **PATRÓN** `volumen_pendiente_norm` > `0.2709` → IC=+0.196 (n=228)

  - _Acción_: Kelly boost +0.98€ cuando `volumen_pendiente_norm` > 0.2709 (IC base=+0.147)

- **PATRÓN** `volumen_spike_ratio` > `1.7736` → IC=+0.163 (n=1126)

  - _Acción_: Kelly boost +0.82€ cuando `volumen_spike_ratio` > 1.7736 (IC base=+0.147)

- **PATRÓN** `libro_liquidez` > `7640.2791` → IC=+0.173 (n=777)

  - _Acción_: Kelly boost +0.86€ cuando `libro_liquidez` > 7640.2791 (IC base=+0.147)

- **PATRÓN** `ballena_activa_n` < `36.0` → IC=+0.148 (n=739)

  - _Acción_: Kelly boost +0.74€ cuando `ballena_activa_n` < 36.0 (IC base=+0.147)

- **PATRÓN** `sigma_h` < `0.0046` → IC=+0.137 (n=766)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.68€ cuando `sigma_h` < 0.0046 (IC base=+0.101)

- **PATRÓN** `ibs_20min` < `0.0909` → IC=+0.216 (n=579)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0909 (IC base=+0.101)

- **PATRÓN** `volumen_regimen` < `0.6748` → IC=+0.132 (n=764)

  - _Acción_: Kelly boost +0.66€ cuando `volumen_regimen` < 0.6748 (IC base=+0.101)

- **PATRÓN** `libro_liquidez` > `5407.3472` → IC=+0.144 (n=1157)

  - _Acción_: Kelly boost +0.72€ cuando `libro_liquidez` > 5407.3472 (IC base=+0.101)

- **PATRÓN** `ballena_activa_n` < `39.0` → IC=+0.136 (n=764)

  - _Acción_: Kelly boost +0.68€ cuando `ballena_activa_n` < 39.0 (IC base=+0.101)

### GBM_LATE_15M_PYCONFIRMADO#SOL#15min
- **PATRÓN** `sigma_h` < `0.0074` → IC=+0.156 (n=516)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.78€ cuando `sigma_h` < 0.0074 (IC base=+0.126)

- **PATRÓN** `sigma_h` > `0.0132` → IC=+0.127 (n=516)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.64€ cuando `sigma_h` > 0.0132 (IC base=+0.126)

- **PATRÓN** `hora_utc` > `11.0` → IC=+0.161 (n=1084)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.81€ cuando `hora_utc` > 11.0 (IC base=+0.126)

- **PATRÓN** `ibs_20min` > `0.5385` → IC=+0.194 (n=1382)

  - _Acción_: Kelly boost +0.97€ cuando `ibs_20min` > 0.5385 (IC base=+0.126)

- **PATRÓN** `dist_vwap_pct` > `1.0694` → IC=+0.153 (n=272)

  - _Acción_: Kelly boost +0.77€ cuando `dist_vwap_pct` > 1.0694 (IC base=+0.126)

- **PATRÓN** `sigma_ewma_delta_pct` > `4.885` → IC=+0.224 (n=575)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 4.885 (IC base=+0.126)

- **PATRÓN** `volumen_regimen` < `0.863` → IC=+0.137 (n=1032)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_regimen` < 0.863 (IC base=+0.126)

- **PATRÓN** `volumen_regimen` > `0.6994` → IC=+0.130 (n=1382)

  - _Acción_: Kelly boost +0.65€ cuando `volumen_regimen` > 0.6994 (IC base=+0.126)

- **PATRÓN** `volumen_pendiente_norm` > `0.2252` → IC=+0.154 (n=267)

  - _Acción_: Kelly boost +0.77€ cuando `volumen_pendiente_norm` > 0.2252 (IC base=+0.126)

- **PATRÓN** `volumen_spike_ratio` < `1.4321` → IC=+0.149 (n=502)

  - _Acción_: Kelly boost +0.74€ cuando `volumen_spike_ratio` < 1.4321 (IC base=+0.126)

- **PATRÓN** `volumen_spike_ratio` > `1.8209` → IC=+0.130 (n=1003)

  - _Acción_: Kelly boost +0.65€ cuando `volumen_spike_ratio` > 1.8209 (IC base=+0.126)

- **PATRÓN** `libro_liquidez` > `3064.7088` → IC=+0.149 (n=516)

  - _Acción_: Kelly boost +0.74€ cuando `libro_liquidez` > 3064.7088 (IC base=+0.126)

- **PATRÓN** `ibs_20min` < `0.3824` → IC=+0.194 (n=1152)

  - _Acción_: Kelly boost +0.97€ cuando `ibs_20min` < 0.3824 (IC base=+0.083)

- **PATRÓN** `libro_liquidez` > `2762.3349` → IC=+0.178 (n=783)

  - _Acción_: Kelly boost +0.89€ cuando `libro_liquidez` > 2762.3349 (IC base=+0.083)

### GBM_LATE_15M_PYCONFIRMADO#XRP#15min
- **PATRÓN** `sigma_h` > `0.0143` → IC=+0.219 (n=364)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0143 (IC base=+0.162)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.215 (n=254)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.162)

- **PATRÓN** `ibs_20min` < `0.7167` → IC=+0.165 (n=365)

  - _Acción_: Kelly boost +0.82€ cuando `ibs_20min` < 0.7167 (IC base=+0.162)

- **PATRÓN** `ibs_20min` > `0.9524` → IC=+0.186 (n=183)

  - _Acción_: Kelly boost +0.93€ cuando `ibs_20min` > 0.9524 (IC base=+0.162)

- **PATRÓN** `dist_vwap_pct` > `0.5934` → IC=+0.189 (n=178)

  - _Acción_: Kelly boost +0.94€ cuando `dist_vwap_pct` > 0.5934 (IC base=+0.162)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.319` → IC=+0.163 (n=90)

  - _Acción_: Kelly boost +0.82€ cuando `sigma_ewma_delta_pct` > 9.319 (IC base=+0.162)

- **PATRÓN** `sigma_ewma_delta_pct` < `5.391` → IC=+0.174 (n=554)

  - _Acción_: Kelly boost +0.87€ cuando `sigma_ewma_delta_pct` < 5.391 (IC base=+0.162)

- **PATRÓN** `volumen_regimen` > `1.1814` → IC=+0.239 (n=182)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.1814 (IC base=+0.162)

- **PATRÓN** `volumen_pendiente_norm` < `0.175` → IC=+0.170 (n=546)

  - _Acción_: Kelly boost +0.85€ cuando `volumen_pendiente_norm` < 0.175 (IC base=+0.162)

- **PATRÓN** `volumen_pendiente_norm` > `0.1049` → IC=+0.179 (n=185)

  - _Acción_: Kelly boost +0.90€ cuando `volumen_pendiente_norm` > 0.1049 (IC base=+0.162)

- **PATRÓN** `volumen_spike_ratio` < `2.5376` → IC=+0.179 (n=516)

  - _Acción_: Kelly boost +0.90€ cuando `volumen_spike_ratio` < 2.5376 (IC base=+0.162)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.171 (n=673)

  - _Acción_: Kelly boost +0.86€ cuando `libro_spread` < 0.04 (IC base=+0.162)

- **PATRÓN** `sigma_h` > `0.0105` → IC=+0.184 (n=612)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.92€ cuando `sigma_h` > 0.0105 (IC base=+0.170)

- **PATRÓN** `drift_60min` |x|≤ `0.564` → IC=+0.172 (n=538)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.86€ cuando `drift_60min` |x|≤ 0.564 (IC base=+0.170)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.192 (n=554)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.96€ cuando `hora_utc` > 7.0 (IC base=+0.170)

- **PATRÓN** `ibs_20min` > `0.0944` → IC=+0.175 (n=611)

  - _Acción_: Kelly boost +0.88€ cuando `ibs_20min` > 0.0944 (IC base=+0.170)

- **PATRÓN** `dist_vwap_pct` > `1.2424` → IC=+0.292 (n=70)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.2424 (IC base=+0.170)

- **PATRÓN** `volumen_regimen` < `1.0541` → IC=+0.191 (n=538)

  - _Acción_: Kelly boost +0.95€ cuando `volumen_regimen` < 1.0541 (IC base=+0.170)

- **PATRÓN** `volumen_pendiente_norm` < `0.1092` → IC=+0.183 (n=578)

  - _Acción_: Kelly boost +0.91€ cuando `volumen_pendiente_norm` < 0.1092 (IC base=+0.170)

- **PATRÓN** `volumen_pendiente_norm` > `0.2358` → IC=+0.207 (n=104)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2358 (IC base=+0.170)

- **PATRÓN** `volumen_spike_ratio` < `1.4745` → IC=+0.224 (n=197)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4745 (IC base=+0.170)

- **PATRÓN** `volumen_spike_ratio` > `2.6321` → IC=+0.178 (n=197)

  - _Acción_: Kelly boost +0.89€ cuando `volumen_spike_ratio` > 2.6321 (IC base=+0.170)

### GBM_LATE_15M_TARDIO
- **PATRÓN** `sigma_h` > `0.0131` → IC=+0.220 (n=9633)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0131 (IC base=+0.180)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.189 (n=30154)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.94€ cuando `hora_utc` > 5.0 (IC base=+0.180)

- **PATRÓN** `ibs_20min` > `0.42` → IC=+0.222 (n=28898)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.42 (IC base=+0.180)

- **PATRÓN** `dist_vwap_pct` > `0.9868` → IC=+0.212 (n=3191)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.9868 (IC base=+0.180)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.859` → IC=+0.258 (n=7102)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.859 (IC base=+0.180)

- **PATRÓN** `volumen_regimen` < `1.2096` → IC=+0.159 (n=19506)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_regimen` < 1.2096 (IC base=+0.180)

- **PATRÓN** `volumen_regimen` > `0.7001` → IC=+0.157 (n=17426)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_regimen` > 0.7001 (IC base=+0.180)

- **PATRÓN** `volumen_pendiente_norm` > `0.2948` → IC=+0.222 (n=3808)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2948 (IC base=+0.180)

- **PATRÓN** `volumen_spike_ratio` > `2.6574` → IC=+0.195 (n=9430)

  - _Acción_: Kelly boost +0.97€ cuando `volumen_spike_ratio` > 2.6574 (IC base=+0.180)

- **PATRÓN** `sigma_h` > `0.0128` → IC=+0.215 (n=9016)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0128 (IC base=+0.202)

- **PATRÓN** `drift_60min` |x|≤ `0.1173` → IC=+0.205 (n=9017)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1173 (IC base=+0.202)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.222 (n=10052)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.202)

- **PATRÓN** `ibs_20min` < `0.4895` → IC=+0.253 (n=23784)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4895 (IC base=+0.202)

- **PATRÓN** `dist_vwap_pct` < `0.2011` → IC=+0.185 (n=17480)

  - _Acción_: Kelly boost +0.92€ cuando `dist_vwap_pct` < 0.2011 (IC base=+0.202)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.327` → IC=+0.207 (n=26576)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 3.327 (IC base=+0.202)

- **PATRÓN** `volumen_regimen` < `0.6241` → IC=+0.187 (n=6030)

  - _Acción_: Kelly boost +0.94€ cuando `volumen_regimen` < 0.6241 (IC base=+0.202)

- **PATRÓN** `volumen_pendiente_norm` > `0.296` → IC=+0.254 (n=3714)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.296 (IC base=+0.202)

- **PATRÓN** `volumen_spike_ratio` > `2.6492` → IC=+0.214 (n=8696)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6492 (IC base=+0.202)

### GBM_LATE_15M_TARDIO#BNB#15min
- **PATRÓN** `sigma_h` > `0.0088` → IC=+0.254 (n=3062)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0088 (IC base=+0.232)

- **PATRÓN** `drift_60min` |x|≤ `0.3192` → IC=+0.233 (n=4041)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.3192 (IC base=+0.232)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.237 (n=4821)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.232)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.233 (n=3086)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.232)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.311 (n=1815)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.232)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.047` → IC=+0.296 (n=3022)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 2.047 (IC base=+0.232)

- **PATRÓN** `volumen_pendiente_norm` > `0.2339` → IC=+0.281 (n=817)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2339 (IC base=+0.232)

- **PATRÓN** `volumen_spike_ratio` > `2.2992` → IC=+0.243 (n=2021)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2992 (IC base=+0.232)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.244 (n=4631)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.232)

- **PATRÓN** `libro_liquidez` > `2078.2302` → IC=+0.234 (n=1531)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2078.2302 (IC base=+0.232)

- **PATRÓN** `sigma_h` < `0.01` → IC=+0.266 (n=3762)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.01 (IC base=+0.265)

- **PATRÓN** `drift_60min` |x|≤ `0.0979` → IC=+0.290 (n=1425)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0979 (IC base=+0.265)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.276 (n=1582)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.265)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.266 (n=2866)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.265)

- **PATRÓN** `ibs_20min` < `0.4713` → IC=+0.287 (n=3761)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4713 (IC base=+0.265)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.027` → IC=+0.268 (n=4451)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 2.027 (IC base=+0.265)

- **PATRÓN** `volumen_pendiente_norm` < `0.1013` → IC=+0.266 (n=3932)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1013 (IC base=+0.265)

- **PATRÓN** `volumen_pendiente_norm` > `0.293` → IC=+0.293 (n=593)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.293 (IC base=+0.265)

- **PATRÓN** `volumen_spike_ratio` > `2.6471` → IC=+0.277 (n=1377)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6471 (IC base=+0.265)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.272 (n=2760)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.03 (IC base=+0.265)

### GBM_LATE_15M_TARDIO#BTC#15min
- **PATRÓN** `sigma_h` < `0.004` → IC=+0.169 (n=2112)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.84€ cuando `sigma_h` < 0.004 (IC base=+0.137)

- **PATRÓN** `drift_60min` |x|≤ `0.1184` → IC=+0.141 (n=2107)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.70€ cuando `drift_60min` |x|≤ 0.1184 (IC base=+0.137)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.150 (n=4973)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.75€ cuando `hora_utc` > 5.0 (IC base=+0.137)

- **PATRÓN** `ibs_20min` > `0.1789` → IC=+0.182 (n=4783)

  - _Acción_: Kelly boost +0.91€ cuando `ibs_20min` > 0.1789 (IC base=+0.137)

- **PATRÓN** `dist_vwap_pct` > `0.7749` → IC=+0.211 (n=757)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7749 (IC base=+0.137)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.994` → IC=+0.172 (n=740)

  - _Acción_: Kelly boost +0.86€ cuando `sigma_ewma_delta_pct` > 10.994 (IC base=+0.137)

- **PATRÓN** `volumen_regimen` < `0.6315` → IC=+0.150 (n=1595)

  - _Acción_: Kelly boost +0.75€ cuando `volumen_regimen` < 0.6315 (IC base=+0.137)

- **PATRÓN** `volumen_regimen` > `1.0591` → IC=+0.142 (n=2169)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_regimen` > 1.0591 (IC base=+0.137)

- **PATRÓN** `volumen_pendiente_norm` > `0.2729` → IC=+0.194 (n=665)

  - _Acción_: Kelly boost +0.97€ cuando `volumen_pendiente_norm` > 0.2729 (IC base=+0.137)

- **PATRÓN** `volumen_spike_ratio` < `2.1676` → IC=+0.141 (n=4146)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_spike_ratio` < 2.1676 (IC base=+0.137)

- **PATRÓN** `volumen_spike_ratio` > `1.5212` → IC=+0.142 (n=4209)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_spike_ratio` > 1.5212 (IC base=+0.137)

- **PATRÓN** `ballena_activa_n` < `278.0` → IC=+0.149 (n=3121)

  - _Acción_: Kelly boost +0.74€ cuando `ballena_activa_n` < 278.0 (IC base=+0.137)

- **PATRÓN** `sigma_h` < `0.0035` → IC=+0.192 (n=1405)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.96€ cuando `sigma_h` < 0.0035 (IC base=+0.152)

- **PATRÓN** `drift_60min` |x|≤ `0.0877` → IC=+0.177 (n=1399)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.88€ cuando `drift_60min` |x|≤ 0.0877 (IC base=+0.152)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.175 (n=1541)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.87€ cuando `hora_utc` > 17.0 (IC base=+0.152)

- **PATRÓN** `ibs_20min` < `0.3199` → IC=+0.237 (n=2792)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3199 (IC base=+0.152)

- **PATRÓN** `dist_vwap_pct` < `0.1623` → IC=+0.168 (n=4160)

  - _Acción_: Kelly boost +0.84€ cuando `dist_vwap_pct` < 0.1623 (IC base=+0.152)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.989` → IC=+0.155 (n=1959)

  - _Acción_: Kelly boost +0.77€ cuando `sigma_ewma_delta_pct` > 2.989 (IC base=+0.152)

- **PATRÓN** `sigma_ewma_delta_pct` < `6.168` → IC=+0.154 (n=4284)

  - _Acción_: Kelly boost +0.77€ cuando `sigma_ewma_delta_pct` < 6.168 (IC base=+0.152)

- **PATRÓN** `volumen_regimen` < `1.0368` → IC=+0.162 (n=3685)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_regimen` < 1.0368 (IC base=+0.152)

- **PATRÓN** `volumen_pendiente_norm` > `0.222` → IC=+0.208 (n=761)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.222 (IC base=+0.152)

- **PATRÓN** `volumen_spike_ratio` < `2.4384` → IC=+0.154 (n=4074)

  - _Acción_: Kelly boost +0.77€ cuando `volumen_spike_ratio` < 2.4384 (IC base=+0.152)

- **PATRÓN** `volumen_spike_ratio` > `1.7778` → IC=+0.161 (n=2716)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_spike_ratio` > 1.7778 (IC base=+0.152)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.153 (n=5413)

  - _Acción_: Kelly boost +0.77€ cuando `libro_spread` < 0.01 (IC base=+0.152)

- **PATRÓN** `ballena_activa_n` < `202.0` → IC=+0.198 (n=1331)

  - _Acción_: Kelly boost +0.99€ cuando `ballena_activa_n` < 202.0 (IC base=+0.152)

### GBM_LATE_15M_TARDIO#DOGE#15min
- **PATRÓN** `sigma_h` > `0.0123` → IC=+0.240 (n=2175)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0123 (IC base=+0.222)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.232 (n=5040)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.222)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.223 (n=4286)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.222)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.295 (n=1781)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.222)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.855` → IC=+0.306 (n=1083)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.855 (IC base=+0.222)

- **PATRÓN** `volumen_pendiente_norm` > `0.2044` → IC=+0.236 (n=1278)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2044 (IC base=+0.222)

- **PATRÓN** `volumen_spike_ratio` > `2.7714` → IC=+0.238 (n=2135)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7714 (IC base=+0.222)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.228 (n=5375)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.222)

- **PATRÓN** `libro_liquidez` > `1917.81` → IC=+0.232 (n=2175)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1917.81 (IC base=+0.222)

- **PATRÓN** `sigma_h` < `0.0099` → IC=+0.247 (n=3114)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0099 (IC base=+0.244)

- **PATRÓN** `sigma_h` > `0.0129` → IC=+0.247 (n=1557)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0129 (IC base=+0.244)

- **PATRÓN** `drift_60min` |x|≤ `0.1905` → IC=+0.260 (n=2055)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1905 (IC base=+0.244)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.266 (n=1756)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.244)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.247 (n=2131)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.244)

- **PATRÓN** `ibs_20min` < `0.0724` → IC=+0.294 (n=1557)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0724 (IC base=+0.244)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.825` → IC=+0.302 (n=473)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.825 (IC base=+0.244)

- **PATRÓN** `volumen_pendiente_norm` > `0.3489` → IC=+0.290 (n=693)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3489 (IC base=+0.244)

- **PATRÓN** `volumen_spike_ratio` > `2.1807` → IC=+0.255 (n=3023)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1807 (IC base=+0.244)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.250 (n=2001)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.244)

- **PATRÓN** `libro_liquidez` > `2014.7184` → IC=+0.258 (n=1557)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2014.7184 (IC base=+0.244)

### GBM_LATE_15M_TARDIO#ETH#15min
- **PATRÓN** `sigma_h` < `0.004` → IC=+0.183 (n=1678)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.92€ cuando `sigma_h` < 0.004 (IC base=+0.138)

- **PATRÓN** `drift_60min` |x|≤ `0.3752` → IC=+0.145 (n=4404)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.73€ cuando `drift_60min` |x|≤ 0.3752 (IC base=+0.138)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.148 (n=5194)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.74€ cuando `hora_utc` > 5.0 (IC base=+0.138)

- **PATRÓN** `ibs_20min` > `0.8701` → IC=+0.262 (n=1669)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8701 (IC base=+0.138)

- **PATRÓN** `dist_vwap_pct` > `0.1585` → IC=+0.167 (n=2421)

  - _Acción_: Kelly boost +0.84€ cuando `dist_vwap_pct` > 0.1585 (IC base=+0.138)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.05` → IC=+0.173 (n=735)

  - _Acción_: Kelly boost +0.86€ cuando `sigma_ewma_delta_pct` > 11.05 (IC base=+0.138)

- **PATRÓN** `volumen_regimen` < `0.6136` → IC=+0.155 (n=1669)

  - _Acción_: Kelly boost +0.77€ cuando `volumen_regimen` < 0.6136 (IC base=+0.138)

- **PATRÓN** `volumen_pendiente_norm` > `0.281` → IC=+0.207 (n=660)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.281 (IC base=+0.138)

- **PATRÓN** `volumen_spike_ratio` < `1.5212` → IC=+0.146 (n=2156)

  - _Acción_: Kelly boost +0.73€ cuando `volumen_spike_ratio` < 1.5212 (IC base=+0.138)

- **PATRÓN** `volumen_spike_ratio` > `2.1625` → IC=+0.149 (n=2221)

  - _Acción_: Kelly boost +0.74€ cuando `volumen_spike_ratio` > 2.1625 (IC base=+0.138)

- **PATRÓN** `libro_liquidez` > `5955.082` → IC=+0.228 (n=2269)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 5955.082 (IC base=+0.138)

- **PATRÓN** `sigma_h` < `0.0086` → IC=+0.170 (n=4301)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.85€ cuando `sigma_h` < 0.0086 (IC base=+0.156)

- **PATRÓN** `drift_60min` |x|≤ `0.484` → IC=+0.165 (n=4302)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.82€ cuando `drift_60min` |x|≤ 0.484 (IC base=+0.156)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.181 (n=1574)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.90€ cuando `hora_utc` > 17.0 (IC base=+0.156)

- **PATRÓN** `ibs_20min` < `0.3468` → IC=+0.240 (n=2867)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3468 (IC base=+0.156)

- **PATRÓN** `dist_vwap_pct` < `0.1784` → IC=+0.163 (n=4140)

  - _Acción_: Kelly boost +0.81€ cuando `dist_vwap_pct` < 0.1784 (IC base=+0.156)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.835` → IC=+0.157 (n=639)

  - _Acción_: Kelly boost +0.78€ cuando `sigma_ewma_delta_pct` > 10.835 (IC base=+0.156)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.063` → IC=+0.159 (n=3767)

  - _Acción_: Kelly boost +0.80€ cuando `sigma_ewma_delta_pct` < 3.063 (IC base=+0.156)

- **PATRÓN** `volumen_regimen` < `0.682` → IC=+0.175 (n=1892)

  - _Acción_: Kelly boost +0.87€ cuando `volumen_regimen` < 0.682 (IC base=+0.156)

- **PATRÓN** `volumen_pendiente_norm` > `0.2919` → IC=+0.197 (n=555)

  - _Acción_: Kelly boost +0.98€ cuando `volumen_pendiente_norm` > 0.2919 (IC base=+0.156)

- **PATRÓN** `volumen_spike_ratio` < `2.2099` → IC=+0.160 (n=3673)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_spike_ratio` < 2.2099 (IC base=+0.156)

- **PATRÓN** `volumen_spike_ratio` > `1.5324` → IC=+0.161 (n=3728)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_spike_ratio` > 1.5324 (IC base=+0.156)

- **PATRÓN** `libro_liquidez` > `6746.1912` → IC=+0.224 (n=1434)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 6746.1912 (IC base=+0.156)

- **PATRÓN** `ballena_activa_n` < `55.0` → IC=+0.188 (n=1450)

  - _Acción_: Kelly boost +0.94€ cuando `ballena_activa_n` < 55.0 (IC base=+0.156)

### GBM_LATE_15M_TARDIO#SOL#15min
- **PATRÓN** `sigma_h` > `0.0135` → IC=+0.157 (n=1695)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.78€ cuando `sigma_h` > 0.0135 (IC base=+0.124)

- **PATRÓN** `hora_utc` > `11.0` → IC=+0.151 (n=3596)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.76€ cuando `hora_utc` > 11.0 (IC base=+0.124)

- **PATRÓN** `ibs_20min` > `0.5185` → IC=+0.210 (n=4540)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.5185 (IC base=+0.124)

- **PATRÓN** `dist_vwap_pct` > `0.8265` → IC=+0.193 (n=1090)

  - _Acción_: Kelly boost +0.97€ cuando `dist_vwap_pct` > 0.8265 (IC base=+0.124)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.236` → IC=+0.266 (n=1296)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.236 (IC base=+0.124)

- **PATRÓN** `volumen_regimen` < `1.2109` → IC=+0.128 (n=5082)

  - _Acción_: Kelly boost +0.64€ cuando `volumen_regimen` < 1.2109 (IC base=+0.124)

- **PATRÓN** `volumen_pendiente_norm` < `0.0769` → IC=+0.123 (n=4607)

  - _Acción_: Kelly boost +0.62€ cuando `volumen_pendiente_norm` < 0.0769 (IC base=+0.124)

- **PATRÓN** `volumen_pendiente_norm` > `0.2823` → IC=+0.161 (n=644)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_pendiente_norm` > 0.2823 (IC base=+0.124)

- **PATRÓN** `volumen_spike_ratio` < `2.5334` → IC=+0.127 (n=4967)

  - _Acción_: Kelly boost +0.64€ cuando `volumen_spike_ratio` < 2.5334 (IC base=+0.124)

- **PATRÓN** `libro_liquidez` > `2466.062` → IC=+0.225 (n=2304)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2466.062 (IC base=+0.124)

- **PATRÓN** `sigma_h` < `0.0098` → IC=+0.169 (n=3180)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.85€ cuando `sigma_h` < 0.0098 (IC base=+0.142)

- **PATRÓN** `drift_60min` |x|≤ `0.1452` → IC=+0.152 (n=1587)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.76€ cuando `drift_60min` |x|≤ 0.1452 (IC base=+0.142)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.154 (n=4915)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.77€ cuando `hora_utc` > 5.0 (IC base=+0.142)

- **PATRÓN** `ibs_20min` < `0.5366` → IC=+0.250 (n=4188)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.5366 (IC base=+0.142)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.062` → IC=+0.167 (n=4631)

  - _Acción_: Kelly boost +0.84€ cuando `sigma_ewma_delta_pct` < 3.062 (IC base=+0.142)

- **PATRÓN** `volumen_regimen` < `1.193` → IC=+0.148 (n=4759)

  - _Acción_: Kelly boost +0.74€ cuando `volumen_regimen` < 1.193 (IC base=+0.142)

- **PATRÓN** `volumen_pendiente_norm` > `0.2853` → IC=+0.207 (n=609)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2853 (IC base=+0.142)

- **PATRÓN** `volumen_spike_ratio` < `1.445` → IC=+0.170 (n=1520)

  - _Acción_: Kelly boost +0.85€ cuando `volumen_spike_ratio` < 1.445 (IC base=+0.142)

- **PATRÓN** `volumen_spike_ratio` > `2.5321` → IC=+0.151 (n=1520)

  - _Acción_: Kelly boost +0.76€ cuando `volumen_spike_ratio` > 2.5321 (IC base=+0.142)

- **PATRÓN** `libro_liquidez` > `2633.6912` → IC=+0.230 (n=1586)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2633.6912 (IC base=+0.142)

### GBM_LATE_15M_TARDIO#XRP#15min
- **PATRÓN** `sigma_h` > `0.0106` → IC=+0.251 (n=4641)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0106 (IC base=+0.234)

- **PATRÓN** `drift_60min` |x|≤ `0.6669` → IC=+0.235 (n=4638)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.6669 (IC base=+0.234)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.238 (n=4849)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.234)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.237 (n=4153)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.234)

- **PATRÓN** `ibs_20min` > `0.9873` → IC=+0.297 (n=1549)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9873 (IC base=+0.234)

- **PATRÓN** `dist_vwap_pct` > `0.21` → IC=+0.249 (n=2284)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.21 (IC base=+0.234)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.848` → IC=+0.303 (n=855)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.848 (IC base=+0.234)

- **PATRÓN** `volumen_regimen` < `1.2126` → IC=+0.234 (n=4638)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.2126 (IC base=+0.234)

- **PATRÓN** `volumen_regimen` > `0.6363` → IC=+0.241 (n=4638)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6363 (IC base=+0.234)

- **PATRÓN** `volumen_pendiente_norm` > `0.2965` → IC=+0.267 (n=594)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2965 (IC base=+0.234)

- **PATRÓN** `volumen_spike_ratio` > `2.567` → IC=+0.256 (n=1516)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.567 (IC base=+0.234)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.234 (n=2777)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.234)

- **PATRÓN** `libro_liquidez` > `2667.9482` → IC=+0.234 (n=3092)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2667.9482 (IC base=+0.234)

- **PATRÓN** `sigma_h` > `0.024` → IC=+0.269 (n=1614)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.024 (IC base=+0.247)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.251 (n=5075)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.247)

- **PATRÓN** `ibs_20min` < `0.14` → IC=+0.303 (n=2132)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.14 (IC base=+0.247)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.755` → IC=+0.280 (n=871)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.755 (IC base=+0.247)

- **PATRÓN** `volumen_regimen` < `0.6343` → IC=+0.251 (n=1615)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6343 (IC base=+0.247)

- **PATRÓN** `volumen_regimen` > `1.2166` → IC=+0.269 (n=1614)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2166 (IC base=+0.247)

- **PATRÓN** `volumen_pendiente_norm` > `0.291` → IC=+0.309 (n=662)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.291 (IC base=+0.247)

- **PATRÓN** `volumen_spike_ratio` > `1.5567` → IC=+0.251 (n=4127)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5567 (IC base=+0.247)

- **PATRÓN** `libro_liquidez` > `3015.4054` → IC=+0.252 (n=1614)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3015.4054 (IC base=+0.247)

### GBM_LATE_5M
- **PATRÓN** `sigma_h` < `0.0111` → IC=+0.236 (n=7060)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0111 (IC base=+0.228)

- **PATRÓN** `drift_60min` |x|≤ `0.5588` → IC=+0.234 (n=8015)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.5588 (IC base=+0.228)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.235 (n=8068)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.228)

- **PATRÓN** `ibs_20min` > `0.9277` → IC=+0.260 (n=2672)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9277 (IC base=+0.228)

- **PATRÓN** `dist_vwap_pct` < `0.4687` → IC=+0.236 (n=5633)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.4687 (IC base=+0.228)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.432` → IC=+0.239 (n=2691)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.432 (IC base=+0.228)

- **PATRÓN** `volumen_regimen` < `0.704` → IC=+0.238 (n=2480)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.704 (IC base=+0.228)

- **PATRÓN** `volumen_pendiente_norm` > `0.1655` → IC=+0.243 (n=2242)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1655 (IC base=+0.228)

- **PATRÓN** `volumen_spike_ratio` < `2.2708` → IC=+0.233 (n=6941)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.2708 (IC base=+0.228)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.234 (n=5536)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.228)

- **PATRÓN** `libro_liquidez` > `3757.86` → IC=+0.238 (n=5343)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3757.86 (IC base=+0.228)

- **PATRÓN** `sigma_h` < `0.0049` → IC=+0.228 (n=1975)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0049 (IC base=+0.211)

- **PATRÓN** `sigma_h` > `0.0104` → IC=+0.213 (n=2682)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0104 (IC base=+0.211)

- **PATRÓN** `drift_60min` |x|≤ `0.5564` → IC=+0.218 (n=5908)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.5564 (IC base=+0.211)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.226 (n=2012)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.211)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.219 (n=2664)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.211)

- **PATRÓN** `ibs_20min` < `0.7288` → IC=+0.217 (n=5907)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.7288 (IC base=+0.211)

- **PATRÓN** `dist_vwap_pct` > `0.73` → IC=+0.214 (n=991)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.73 (IC base=+0.211)

- **PATRÓN** `dist_vwap_pct` < `0.1953` → IC=+0.202 (n=4824)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.1953 (IC base=+0.211)

- **PATRÓN** `sigma_ewma_delta_pct` < `5.813` → IC=+0.220 (n=6009)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 5.813 (IC base=+0.211)

- **PATRÓN** `volumen_regimen` < `1.2528` → IC=+0.208 (n=5175)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.2528 (IC base=+0.211)

- **PATRÓN** `volumen_regimen` > `0.7248` → IC=+0.202 (n=4623)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.7248 (IC base=+0.211)

- **PATRÓN** `volumen_pendiente_norm` < `0.0999` → IC=+0.213 (n=5462)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0999 (IC base=+0.211)

- **PATRÓN** `volumen_pendiente_norm` > `0.2296` → IC=+0.214 (n=1189)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2296 (IC base=+0.211)

- **PATRÓN** `volumen_spike_ratio` < `1.5498` → IC=+0.216 (n=2561)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5498 (IC base=+0.211)

- **PATRÓN** `volumen_spike_ratio` > `1.8408` → IC=+0.219 (n=3880)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8408 (IC base=+0.211)

### GBM_LATE_5M#BTC#5min
- **PATRÓN** `sigma_h` < `0.0048` → IC=+0.287 (n=680)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0048 (IC base=+0.279)

- **PATRÓN** `drift_60min` |x|≤ `0.1194` → IC=+0.298 (n=448)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1194 (IC base=+0.279)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.287 (n=1022)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.279)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.280 (n=1024)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 17.0 (IC base=+0.279)

- **PATRÓN** `ibs_20min` < `0.242` → IC=+0.298 (n=448)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.242 (IC base=+0.279)

- **PATRÓN** `dist_vwap_pct` < `0.2022` → IC=+0.292 (n=947)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.2022 (IC base=+0.279)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.154` → IC=+0.305 (n=116)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 10.154 (IC base=+0.279)

- **PATRÓN** `volumen_regimen` < `1.2246` → IC=+0.287 (n=1018)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.2246 (IC base=+0.279)

- **PATRÓN** `volumen_regimen` > `0.8769` → IC=+0.287 (n=679)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.8769 (IC base=+0.279)

- **PATRÓN** `volumen_pendiente_norm` > `0.2846` → IC=+0.348 (n=149)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2846 (IC base=+0.279)

- **PATRÓN** `volumen_spike_ratio` < `2.4907` → IC=+0.289 (n=1013)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.4907 (IC base=+0.279)

- **PATRÓN** `libro_liquidez` > `16137.2917` → IC=+0.295 (n=340)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 16137.2917 (IC base=+0.279)

- **PATRÓN** `sigma_h` < `0.0033` → IC=+0.258 (n=535)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0033 (IC base=+0.169)

- **PATRÓN** `drift_60min` |x|≤ `0.4024` → IC=+0.186 (n=1604)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.93€ cuando `drift_60min` |x|≤ 0.4024 (IC base=+0.169)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.211 (n=593)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.169)

- **PATRÓN** `hora_utc` < `5.0` → IC=+0.171 (n=599)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.85€ cuando `hora_utc` < 5.0 (IC base=+0.169)

- **PATRÓN** `ibs_20min` < `0.1382` → IC=+0.191 (n=707)

  - _Acción_: Kelly boost +0.96€ cuando `ibs_20min` < 0.1382 (IC base=+0.169)

- **PATRÓN** `dist_vwap_pct` > `0.3708` → IC=+0.173 (n=341)

  - _Acción_: Kelly boost +0.87€ cuando `dist_vwap_pct` > 0.3708 (IC base=+0.169)

- **PATRÓN** `sigma_ewma_delta_pct` < `6.369` → IC=+0.189 (n=1581)

  - _Acción_: Kelly boost +0.94€ cuando `sigma_ewma_delta_pct` < 6.369 (IC base=+0.169)

- **PATRÓN** `volumen_regimen` < `1.0935` → IC=+0.184 (n=1412)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_regimen` < 1.0935 (IC base=+0.169)

- **PATRÓN** `volumen_pendiente_norm` > `0.1532` → IC=+0.188 (n=489)

  - _Acción_: Kelly boost +0.94€ cuando `volumen_pendiente_norm` > 0.1532 (IC base=+0.169)

- **PATRÓN** `volumen_spike_ratio` < `2.5044` → IC=+0.175 (n=1596)

  - _Acción_: Kelly boost +0.87€ cuando `volumen_spike_ratio` < 2.5044 (IC base=+0.169)

- **PATRÓN** `volumen_spike_ratio` > `1.8093` → IC=+0.173 (n=1064)

  - _Acción_: Kelly boost +0.87€ cuando `volumen_spike_ratio` > 1.8093 (IC base=+0.169)

- **PATRÓN** `ballena_activa_n` < `703.0` → IC=+0.185 (n=1559)

  - _Acción_: Kelly boost +0.92€ cuando `ballena_activa_n` < 703.0 (IC base=+0.169)

### GBM_LATE_5M#DOGE#5min
- **PATRÓN** `sigma_h` > `0.01` → IC=+0.215 (n=864)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.01 (IC base=+0.203)

- **PATRÓN** `drift_60min` |x|≤ `0.6392` → IC=+0.208 (n=1294)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.6392 (IC base=+0.203)

- **PATRÓN** `hora_utc` > `8.0` → IC=+0.216 (n=1168)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 8.0 (IC base=+0.203)

- **PATRÓN** `ibs_20min` < `0.6887` → IC=+0.211 (n=863)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6887 (IC base=+0.203)

- **PATRÓN** `ibs_20min` > `0.9732` → IC=+0.253 (n=431)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9732 (IC base=+0.203)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.307` → IC=+0.237 (n=474)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.307 (IC base=+0.203)

- **PATRÓN** `volumen_pendiente_norm` > `0.2062` → IC=+0.242 (n=363)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2062 (IC base=+0.203)

- **PATRÓN** `volumen_spike_ratio` < `1.6535` → IC=+0.204 (n=430)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.6535 (IC base=+0.203)

- **PATRÓN** `volumen_spike_ratio` > `1.8023` → IC=+0.204 (n=1151)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8023 (IC base=+0.203)

- **PATRÓN** `libro_liquidez` > `2777.3958` → IC=+0.210 (n=587)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2777.3958 (IC base=+0.203)

- **PATRÓN** `sigma_h` < `0.009` → IC=+0.291 (n=113)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.009 (IC base=+0.269)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.282 (n=347)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.269)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.269 (n=154)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.269)

- **PATRÓN** `ibs_20min` < `0.404` → IC=+0.303 (n=226)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.404 (IC base=+0.269)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.956` → IC=+0.312 (n=62)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 6.956 (IC base=+0.269)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.368` → IC=+0.275 (n=323)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 3.368 (IC base=+0.269)

- **PATRÓN** `volumen_pendiente_norm` < `0.1378` → IC=+0.294 (n=309)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1378 (IC base=+0.269)

- **PATRÓN** `volumen_spike_ratio` > `2.8611` → IC=+0.293 (n=153)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.8611 (IC base=+0.269)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.276 (n=230)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.269)

- **PATRÓN** `libro_liquidez` > `3208.251` → IC=+0.312 (n=115)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3208.251 (IC base=+0.269)

### GBM_LATE_5M#ETH#5min
- **PATRÓN** `sigma_h` < `0.009` → IC=+0.225 (n=2182)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.009 (IC base=+0.215)

- **PATRÓN** `drift_60min` |x|≤ `0.4879` → IC=+0.222 (n=2182)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.4879 (IC base=+0.215)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.241 (n=754)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.215)

- **PATRÓN** `ibs_20min` < `0.4728` → IC=+0.230 (n=1455)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4728 (IC base=+0.215)

- **PATRÓN** `dist_vwap_pct` < `0.4394` → IC=+0.228 (n=2190)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.4394 (IC base=+0.215)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.906` → IC=+0.223 (n=1981)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 3.906 (IC base=+0.215)

- **PATRÓN** `volumen_regimen` < `0.8618` → IC=+0.219 (n=1455)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8618 (IC base=+0.215)

- **PATRÓN** `volumen_regimen` > `1.2247` → IC=+0.216 (n=727)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2247 (IC base=+0.215)

- **PATRÓN** `volumen_pendiente_norm` < `0.098` → IC=+0.216 (n=2033)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.098 (IC base=+0.215)

- **PATRÓN** `volumen_pendiente_norm` > `0.1582` → IC=+0.221 (n=614)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1582 (IC base=+0.215)

- **PATRÓN** `volumen_spike_ratio` < `1.3993` → IC=+0.232 (n=711)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.3993 (IC base=+0.215)

- **PATRÓN** `volumen_spike_ratio` > `1.4922` → IC=+0.215 (n=1905)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.4922 (IC base=+0.215)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.215 (n=2150)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.215)

- **PATRÓN** `sigma_h` < `0.0051` → IC=+0.238 (n=785)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0051 (IC base=+0.205)

- **PATRÓN** `drift_60min` |x|≤ `0.422` → IC=+0.220 (n=1568)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.422 (IC base=+0.205)

- **PATRÓN** `hora_utc` > `16.0` → IC=+0.218 (n=653)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 16.0 (IC base=+0.205)

- **PATRÓN** `hora_utc` < `10.0` → IC=+0.216 (n=1198)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 10.0 (IC base=+0.205)

- **PATRÓN** `ibs_20min` > `0.177` → IC=+0.213 (n=1592)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.177 (IC base=+0.205)

- **PATRÓN** `dist_vwap_pct` > `0.7567` → IC=+0.228 (n=344)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7567 (IC base=+0.205)

- **PATRÓN** `sigma_ewma_delta_pct` < `4.122` → IC=+0.209 (n=1629)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 4.122 (IC base=+0.205)

- **PATRÓN** `volumen_regimen` < `1.248` → IC=+0.211 (n=1782)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.248 (IC base=+0.205)

- **PATRÓN** `volumen_regimen` > `0.7147` → IC=+0.208 (n=1592)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.7147 (IC base=+0.205)

- **PATRÓN** `volumen_pendiente_norm` > `0.0714` → IC=+0.227 (n=735)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0714 (IC base=+0.205)

- **PATRÓN** `volumen_spike_ratio` < `2.153` → IC=+0.211 (n=1536)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.153 (IC base=+0.205)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.208 (n=2224)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.205)

- **PATRÓN** `libro_liquidez` > `8129.0697` → IC=+0.214 (n=1188)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 8129.0697 (IC base=+0.205)

### GBM_LATE_5M#SOL#5min
- **PATRÓN** `sigma_h` < `0.008` → IC=+0.248 (n=474)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.008 (IC base=+0.233)

- **PATRÓN** `sigma_h` > `0.0136` → IC=+0.246 (n=474)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0136 (IC base=+0.233)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.262 (n=1276)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.233)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.311 (n=475)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.233)

- **PATRÓN** `dist_vwap_pct` > `1.1078` → IC=+0.260 (n=285)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.1078 (IC base=+0.233)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.165` → IC=+0.288 (n=362)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.165 (IC base=+0.233)

- **PATRÓN** `volumen_regimen` < `0.6396` → IC=+0.256 (n=473)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6396 (IC base=+0.233)

- **PATRÓN** `volumen_pendiente_norm` > `0.2782` → IC=+0.260 (n=206)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2782 (IC base=+0.233)

- **PATRÓN** `volumen_spike_ratio` < `2.5354` → IC=+0.239 (n=1383)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.5354 (IC base=+0.233)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.233 (n=1583)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.233)

- **PATRÓN** `libro_liquidez` > `3381.282` → IC=+0.256 (n=1266)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3381.282 (IC base=+0.233)

- **PATRÓN** `sigma_h` > `0.008` → IC=+0.246 (n=1103)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.008 (IC base=+0.236)

- **PATRÓN** `drift_60min` |x|≤ `0.6844` → IC=+0.247 (n=1103)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.6844 (IC base=+0.236)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.238 (n=1016)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.236)

- **PATRÓN** `hora_utc` < `10.0` → IC=+0.252 (n=761)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 10.0 (IC base=+0.236)

- **PATRÓN** `ibs_20min` < `0.6463` → IC=+0.264 (n=971)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6463 (IC base=+0.236)

- **PATRÓN** `dist_vwap_pct` > `0.5673` → IC=+0.236 (n=388)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.5673 (IC base=+0.236)

- **PATRÓN** `dist_vwap_pct` < `1.2113` → IC=+0.242 (n=1255)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 1.2113 (IC base=+0.236)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.093` → IC=+0.253 (n=1044)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 3.093 (IC base=+0.236)

- **PATRÓN** `volumen_regimen` < `1.2681` → IC=+0.236 (n=1103)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.2681 (IC base=+0.236)

- **PATRÓN** `volumen_regimen` > `0.6584` → IC=+0.239 (n=1103)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6584 (IC base=+0.236)

- **PATRÓN** `volumen_pendiente_norm` < `0.0809` → IC=+0.243 (n=948)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0809 (IC base=+0.236)

- **PATRÓN** `volumen_spike_ratio` < `1.488` → IC=+0.248 (n=359)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.488 (IC base=+0.236)

- **PATRÓN** `volumen_spike_ratio` > `1.8762` → IC=+0.257 (n=717)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8762 (IC base=+0.236)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.247 (n=1238)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.236)

- **PATRÓN** `libro_liquidez` > `4646.2063` → IC=+0.270 (n=368)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 4646.2063 (IC base=+0.236)

### GBM_LATE_60M
- **PATRÓN** `hora_utc` > `17.0` → IC=+0.127 (n=1308)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.63€ cuando `hora_utc` > 17.0 (IC base=+0.090)

- **PATRÓN** `ibs_20min` > `0.5521` → IC=+0.165 (n=2938)

  - _Acción_: Kelly boost +0.82€ cuando `ibs_20min` > 0.5521 (IC base=+0.090)

- **PATRÓN** `dist_vwap_pct` > `0.9043` → IC=+0.201 (n=496)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.9043 (IC base=+0.090)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.216` → IC=+0.156 (n=704)

  - _Acción_: Kelly boost +0.78€ cuando `sigma_ewma_delta_pct` > 10.216 (IC base=+0.090)

- **PATRÓN** `volumen_pendiente_norm` > `0.2254` → IC=+0.129 (n=597)

  - _Acción_: Kelly boost +0.65€ cuando `volumen_pendiente_norm` > 0.2254 (IC base=+0.090)

- **PATRÓN** `sigma_h` > `0.0077` → IC=+0.162 (n=1917)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.81€ cuando `sigma_h` > 0.0077 (IC base=+0.131)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.148 (n=2631)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.74€ cuando `hora_utc` > 7.0 (IC base=+0.131)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.134 (n=2642)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.67€ cuando `hora_utc` < 15.0 (IC base=+0.131)

- **PATRÓN** `ibs_20min` < `0.5707` → IC=+0.206 (n=2799)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.5707 (IC base=+0.131)

- **PATRÓN** `dist_vwap_pct` < `0.1716` → IC=+0.137 (n=2454)

  - _Acción_: Kelly boost +0.69€ cuando `dist_vwap_pct` < 0.1716 (IC base=+0.131)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.539` → IC=+0.158 (n=1261)

  - _Acción_: Kelly boost +0.79€ cuando `sigma_ewma_delta_pct` > 2.539 (IC base=+0.131)

- **PATRÓN** `sigma_ewma_delta_pct` < `5.282` → IC=+0.147 (n=2836)

  - _Acción_: Kelly boost +0.73€ cuando `sigma_ewma_delta_pct` < 5.282 (IC base=+0.131)

- **PATRÓN** `volumen_regimen` > `1.1082` → IC=+0.158 (n=811)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_regimen` > 1.1082 (IC base=+0.131)

- **PATRÓN** `volumen_pendiente_norm` > `0.2259` → IC=+0.223 (n=547)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2259 (IC base=+0.131)

- **PATRÓN** `volumen_spike_ratio` < `1.4274` → IC=+0.153 (n=903)

  - _Acción_: Kelly boost +0.77€ cuando `volumen_spike_ratio` < 1.4274 (IC base=+0.131)

- **PATRÓN** `volumen_spike_ratio` > `1.8256` → IC=+0.151 (n=1806)

  - _Acción_: Kelly boost +0.76€ cuando `volumen_spike_ratio` > 1.8256 (IC base=+0.131)

### GBM_LATE_60M#BTC#60min
- **FILTRO** `ibs_20min` < `0.5717` → IC=-0.121 (n=370)

  - _Acción_: SKIP cuando `ibs_20min` < 0.5717
  - _Potencial_: sin este filtro IC_bueno=+0.155 (n=752)

- **PATRÓN** `sigma_h` < `0.0058` → IC=+0.122 (n=768)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.61€ cuando `sigma_h` < 0.0058 (IC base=+0.064)

- **PATRÓN** `ibs_20min` > `0.5717` → IC=+0.155 (n=752)

  - _Acción_: Kelly boost +0.78€ cuando `ibs_20min` > 0.5717 (IC base=+0.064)

- **PATRÓN** `dist_vwap_pct` > `0.323` → IC=+0.183 (n=257)

  - _Acción_: Kelly boost +0.92€ cuando `dist_vwap_pct` > 0.323 (IC base=+0.064)

- **PATRÓN** `ibs_20min` < `0.0612` → IC=+0.249 (n=368)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0612 (IC base=+0.066)

- **PATRÓN** `volumen_pendiente_norm` > `0.2123` → IC=+0.172 (n=169)

  - _Acción_: Kelly boost +0.86€ cuando `volumen_pendiente_norm` > 0.2123 (IC base=+0.066)

### GBM_LATE_60M#ETH#60min
- **PATRÓN** `sigma_h` < `0.0045` → IC=+0.150 (n=409)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.75€ cuando `sigma_h` < 0.0045 (IC base=+0.064)

- **PATRÓN** `ibs_20min` > `0.5092` → IC=+0.157 (n=800)

  - _Acción_: Kelly boost +0.79€ cuando `ibs_20min` > 0.5092 (IC base=+0.064)

- **PATRÓN** `dist_vwap_pct` > `0.1959` → IC=+0.159 (n=373)

  - _Acción_: Kelly boost +0.79€ cuando `dist_vwap_pct` > 0.1959 (IC base=+0.064)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.996` → IC=+0.168 (n=194)

  - _Acción_: Kelly boost +0.84€ cuando `sigma_ewma_delta_pct` > 11.996 (IC base=+0.064)

- **PATRÓN** `ibs_20min` < `0.3011` → IC=+0.234 (n=460)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3011 (IC base=+0.064)

- **PATRÓN** `volumen_pendiente_norm` > `0.2081` → IC=+0.149 (n=132)

  - _Acción_: Kelly boost +0.75€ cuando `volumen_pendiente_norm` > 0.2081 (IC base=+0.064)

- **PATRÓN** `volumen_spike_ratio` < `1.3921` → IC=+0.137 (n=221)

  - _Acción_: Kelly boost +0.68€ cuando `volumen_spike_ratio` < 1.3921 (IC base=+0.064)

### GBM_LATE_60M#SOL#60min
- **PATRÓN** `ibs_20min` > `0.7143` → IC=+0.146 (n=695)

  - _Acción_: Kelly boost +0.73€ cuando `ibs_20min` > 0.7143 (IC base=+0.046)

- **PATRÓN** `dist_vwap_pct` > `0.7922` → IC=+0.171 (n=244)

  - _Acción_: Kelly boost +0.85€ cuando `dist_vwap_pct` > 0.7922 (IC base=+0.046)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.006` → IC=+0.121 (n=288)

  - _Acción_: Kelly boost +0.60€ cuando `sigma_ewma_delta_pct` > 7.006 (IC base=+0.046)

- **PATRÓN** `sigma_h` < `0.0103` → IC=+0.175 (n=497)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.88€ cuando `sigma_h` < 0.0103 (IC base=+0.112)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.128 (n=683)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.64€ cuando `hora_utc` > 7.0 (IC base=+0.112)

- **PATRÓN** `ibs_20min` < `0.5152` → IC=+0.203 (n=713)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.5152 (IC base=+0.112)

- **PATRÓN** `dist_vwap_pct` < `0.2385` → IC=+0.158 (n=717)

  - _Acción_: Kelly boost +0.79€ cuando `dist_vwap_pct` < 0.2385 (IC base=+0.112)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.108` → IC=+0.252 (n=111)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 6.108 (IC base=+0.112)

- **PATRÓN** `volumen_regimen` > `1.1233` → IC=+0.200 (n=238)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.1233 (IC base=+0.112)

- **PATRÓN** `volumen_pendiente_norm` > `0.2836` → IC=+0.210 (n=91)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2836 (IC base=+0.112)

- **PATRÓN** `volumen_spike_ratio` > `1.8797` → IC=+0.148 (n=452)

  - _Acción_: Kelly boost +0.74€ cuando `volumen_spike_ratio` > 1.8797 (IC base=+0.112)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.139 (n=388)

  - _Acción_: Kelly boost +0.69€ cuando `libro_spread` < 0.03 (IC base=+0.112)

### GBM_LATE_60M#XRP#60min
- **PATRÓN** `sigma_h` > `0.0128` → IC=+0.335 (n=113)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0128 (IC base=+0.275)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.368 (n=66)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.275)

- **PATRÓN** `ibs_20min` < `0.9329` → IC=+0.281 (n=149)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.9329 (IC base=+0.275)

- **PATRÓN** `ibs_20min` > `0.6015` → IC=+0.317 (n=151)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.6015 (IC base=+0.275)

- **PATRÓN** `dist_vwap_pct` > `0.4579` → IC=+0.386 (n=86)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.4579 (IC base=+0.275)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.086` → IC=+0.285 (n=128)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 2.086 (IC base=+0.275)

- **PATRÓN** `volumen_regimen` < `0.8379` → IC=+0.309 (n=113)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8379 (IC base=+0.275)

- **PATRÓN** `volumen_regimen` > `0.6768` → IC=+0.291 (n=151)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6768 (IC base=+0.275)

- **PATRÓN** `volumen_pendiente_norm` < `0.0677` → IC=+0.280 (n=157)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0677 (IC base=+0.275)

- **PATRÓN** `volumen_pendiente_norm` > `0.1895` → IC=+0.300 (n=43)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1895 (IC base=+0.275)

- **PATRÓN** `volumen_spike_ratio` < `2.9416` → IC=+0.304 (n=166)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.9416 (IC base=+0.275)

- **PATRÓN** `volumen_spike_ratio` > `1.6488` → IC=+0.278 (n=165)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.6488 (IC base=+0.275)

- **PATRÓN** `libro_spread` < `0.06` → IC=+0.312 (n=131)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.06 (IC base=+0.275)

- **PATRÓN** `libro_liquidez` > `1616.6217` → IC=+0.285 (n=77)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1616.6217 (IC base=+0.275)

- **PATRÓN** `sigma_h` < `0.0095` → IC=+0.341 (n=86)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0095 (IC base=+0.328)

- **PATRÓN** `sigma_h` > `0.0142` → IC=+0.351 (n=65)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0142 (IC base=+0.328)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.364 (n=196)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 7.0 (IC base=+0.328)

- **PATRÓN** `ibs_20min` < `0.0274` → IC=+0.353 (n=66)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0274 (IC base=+0.328)

- **PATRÓN** `ibs_20min` > `0.2824` → IC=+0.341 (n=130)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.2824 (IC base=+0.328)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.619` → IC=+0.402 (n=39)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 6.619 (IC base=+0.328)

- **PATRÓN** `volumen_regimen` > `0.8564` → IC=+0.371 (n=130)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.8564 (IC base=+0.328)

- **PATRÓN** `volumen_pendiente_norm` > `0.2927` → IC=+0.433 (n=28)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2927 (IC base=+0.328)

- **PATRÓN** `volumen_spike_ratio` < `1.5307` → IC=+0.351 (n=65)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5307 (IC base=+0.328)

- **PATRÓN** `volumen_spike_ratio` > `3.1119` → IC=+0.381 (n=65)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 3.1119 (IC base=+0.328)

- **PATRÓN** `libro_spread` < `0.05` → IC=+0.338 (n=103)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.05 (IC base=+0.328)

- **PATRÓN** `libro_liquidez` > `1647.004` → IC=+0.366 (n=65)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1647.004 (IC base=+0.328)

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

- **FILTRO** `hora_utc` > `10.0` → IC=-0.301 (n=204)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 10.0
  - _Potencial_: sin este filtro IC_bueno=-0.206 (n=216)

- **FILTRO** `dist_vwap_pct` > `0.4722` → IC=-0.450 (n=18)

  - _Acción_: SKIP cuando `dist_vwap_pct` > 0.4722
  - _Potencial_: sin este filtro IC_bueno=-0.253 (n=383)

- **FILTRO** `sigma_ewma_delta_pct` > `9.107` → IC=-0.288 (n=31)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 9.107
  - _Potencial_: sin este filtro IC_bueno=-0.249 (n=389)

- **FILTRO** `volumen_pendiente_norm` > `0.0437` → IC=-0.382 (n=32)

  - _Acción_: SKIP cuando `volumen_pendiente_norm` > 0.0437
  - _Potencial_: sin este filtro IC_bueno=-0.231 (n=292)

### GBM_LATE_60M_FADE#BTC#60min
- **FILTRO** `hora_utc` > `8.0` → IC=-0.306 (n=34)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 8.0
  - _Potencial_: sin este filtro IC_bueno=-0.234 (n=111)

- **FILTRO** `ibs_20min` < `0.0648` → IC=-0.316 (n=36)

  - _Acción_: SKIP cuando `ibs_20min` < 0.0648
  - _Potencial_: sin este filtro IC_bueno=-0.230 (n=109)

- **FILTRO** `sigma_h` < `0.0051` → IC=-0.258 (n=126)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0051
  - _Potencial_: sin este filtro IC_bueno=-0.189 (n=43)

- **FILTRO** `volumen_regimen` > `0.8025` → IC=-0.295 (n=42)

  - _Acción_: SKIP cuando `volumen_regimen` > 0.8025
  - _Potencial_: sin este filtro IC_bueno=-0.221 (n=127)

- **FILTRO** `volumen_spike_ratio` > `1.6958` → IC=-0.312 (n=46)

  - _Acción_: SKIP cuando `volumen_spike_ratio` > 1.6958
  - _Potencial_: sin este filtro IC_bueno=-0.206 (n=90)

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

- **FILTRO** `dist_vwap_pct` > `0.2885` → IC=-0.357 (n=19)

  - _Acción_: SKIP cuando `dist_vwap_pct` > 0.2885
  - _Potencial_: sin este filtro IC_bueno=-0.187 (n=65)

- **FILTRO** `volumen_regimen` < `0.9175` → IC=-0.457 (n=21)

  - _Acción_: SKIP cuando `volumen_regimen` < 0.9175
  - _Potencial_: sin este filtro IC_bueno=-0.146 (n=63)

### GBM_LATE_60M_PYCONFIRMADO
- **PATRÓN** `sigma_h` > `0.0111` → IC=+0.252 (n=361)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0111 (IC base=+0.160)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.175 (n=552)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.88€ cuando `hora_utc` > 15.0 (IC base=+0.160)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.173 (n=411)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.87€ cuando `hora_utc` < 6.0 (IC base=+0.160)

- **PATRÓN** `ibs_20min` > `0.6771` → IC=+0.200 (n=1083)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.6771 (IC base=+0.160)

- **PATRÓN** `dist_vwap_pct` > `0.9785` → IC=+0.304 (n=166)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.9785 (IC base=+0.160)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.019` → IC=+0.187 (n=257)

  - _Acción_: Kelly boost +0.94€ cuando `sigma_ewma_delta_pct` > 10.019 (IC base=+0.160)

- **PATRÓN** `volumen_regimen` < `0.6243` → IC=+0.180 (n=351)

  - _Acción_: Kelly boost +0.90€ cuando `volumen_regimen` < 0.6243 (IC base=+0.160)

- **PATRÓN** `volumen_regimen` > `1.1915` → IC=+0.171 (n=351)

  - _Acción_: Kelly boost +0.86€ cuando `volumen_regimen` > 1.1915 (IC base=+0.160)

- **PATRÓN** `volumen_pendiente_norm` < `0.0702` → IC=+0.182 (n=837)

  - _Acción_: Kelly boost +0.91€ cuando `volumen_pendiente_norm` < 0.0702 (IC base=+0.160)

- **PATRÓN** `volumen_pendiente_norm` > `0.2726` → IC=+0.177 (n=159)

  - _Acción_: Kelly boost +0.89€ cuando `volumen_pendiente_norm` > 0.2726 (IC base=+0.160)

- **PATRÓN** `volumen_spike_ratio` < `1.5217` → IC=+0.202 (n=428)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5217 (IC base=+0.160)

### GBM_LATE_60M_PYCONFIRMADO#BTC#60min
- **FILTRO** `ibs_20min` < `0.7184` → IC=-0.167 (n=91)

  - _Acción_: SKIP cuando `ibs_20min` < 0.7184
  - _Potencial_: sin este filtro IC_bueno=+0.126 (n=273)

- **PATRÓN** `ibs_20min` > `0.7184` → IC=+0.126 (n=273)

  - _Acción_: Kelly boost +0.63€ cuando `ibs_20min` > 0.7184 (IC base=+0.052)

- **PATRÓN** `dist_vwap_pct` > `0.5399` → IC=+0.238 (n=59)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.5399 (IC base=+0.052)

- **PATRÓN** `ibs_20min` < `0.2767` → IC=+0.139 (n=496)

  - _Acción_: Kelly boost +0.69€ cuando `ibs_20min` < 0.2767 (IC base=+0.079)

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

- **FILTRO** `volumen_regimen` < `0.9456` → IC=-0.141 (n=126)

  - _Acción_: SKIP cuando `volumen_regimen` < 0.9456
  - _Potencial_: sin este filtro IC_bueno=-0.004 (n=127)

- **PATRÓN** `sigma_h` > `0.0131` → IC=+0.361 (n=128)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0131 (IC base=+0.278)

- **PATRÓN** `hora_utc` > `12.0` → IC=+0.308 (n=264)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 12.0 (IC base=+0.278)

- **PATRÓN** `ibs_20min` > `0.6111` → IC=+0.299 (n=381)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.6111 (IC base=+0.278)

- **PATRÓN** `dist_vwap_pct` > `0.8367` → IC=+0.404 (n=92)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.8367 (IC base=+0.278)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.055` → IC=+0.351 (n=112)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.055 (IC base=+0.278)

- **PATRÓN** `volumen_regimen` < `0.6195` → IC=+0.298 (n=127)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6195 (IC base=+0.278)

- **PATRÓN** `volumen_regimen` > `1.1583` → IC=+0.283 (n=127)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.1583 (IC base=+0.278)

- **PATRÓN** `volumen_pendiente_norm` > `0.1572` → IC=+0.320 (n=98)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1572 (IC base=+0.278)

- **PATRÓN** `volumen_spike_ratio` < `1.498` → IC=+0.335 (n=143)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.498 (IC base=+0.278)

- **PATRÓN** `volumen_spike_ratio` > `2.4323` → IC=+0.327 (n=108)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.4323 (IC base=+0.278)

- **PATRÓN** `libro_spread` < `0.05` → IC=+0.281 (n=377)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.05 (IC base=+0.278)

### LATE_WINDOW_5MIN
- **FILTRO** `es_ntm_5min` < `1.0` → IC=-0.132 (n=17)

  - _Acción_: SKIP cuando `es_ntm_5min` < 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.325 (n=313)

- **PATRÓN** `elapsed_s` > `224.8` → IC=+0.302 (n=104)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 224.8 (IC base=+0.269)

- **PATRÓN** `drift_15min` |x|≤ `1.1464` → IC=+0.335 (n=77)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 1.1464 (IC base=+0.269)

- **PATRÓN** `drift_60min` |x|≤ `1.2945` → IC=+0.301 (n=229)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 1.2945 (IC base=+0.269)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.363 (n=239)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.269)

- **PATRÓN** `drift_ventana_pct` |x|> `0.3501` → IC=+0.317 (n=222)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.3501 (IC base=+0.301)

- **PATRÓN** `elapsed_s` > `231.9` → IC=+0.359 (n=83)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 231.9 (IC base=+0.301)

- **PATRÓN** `drift_15min` |x|≤ `3.1961` → IC=+0.328 (n=248)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 3.1961 (IC base=+0.301)

- **PATRÓN** `drift_60min` |x|≤ `0.7677` → IC=+0.327 (n=166)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.7677 (IC base=+0.301)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.325 (n=313)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.301)

### LATE_WINDOW_5MIN#BTC#5min
- **FILTRO** `es_ntm_5min` < `1.0` → IC=-0.132 (n=17)

  - _Acción_: SKIP cuando `es_ntm_5min` < 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.325 (n=313)

- **PATRÓN** `elapsed_s` > `224.8` → IC=+0.302 (n=104)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 224.8 (IC base=+0.269)

- **PATRÓN** `drift_15min` |x|≤ `1.1464` → IC=+0.335 (n=77)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 1.1464 (IC base=+0.269)

- **PATRÓN** `drift_60min` |x|≤ `1.2945` → IC=+0.301 (n=229)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 1.2945 (IC base=+0.269)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.363 (n=239)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.269)

- **PATRÓN** `drift_ventana_pct` |x|> `0.3501` → IC=+0.317 (n=222)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.3501 (IC base=+0.301)

- **PATRÓN** `elapsed_s` > `231.9` → IC=+0.359 (n=83)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 231.9 (IC base=+0.301)

- **PATRÓN** `drift_15min` |x|≤ `3.1961` → IC=+0.328 (n=248)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 3.1961 (IC base=+0.301)

- **PATRÓN** `drift_60min` |x|≤ `0.7677` → IC=+0.327 (n=166)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.7677 (IC base=+0.301)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.325 (n=313)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.301)

### LIQUIDACIONES_15M
- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.184 (n=17)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.089 (n=331)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.333 (n=16)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.081 (n=332)

- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.152 (n=21)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.051 (n=2328)

### LIQUIDACIONES_15M#BNB#15min
- **PATRÓN** `py_entrada` > `0.5` → IC=+0.131 (n=174)

  - _Acción_: Kelly boost +0.65€ cuando `py_entrada` > 0.5 (IC base=+0.082)

### LIQUIDACIONES_15M#DOGE#15min
- **FILTRO** `py_entrada` < `0.5` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `py_entrada` < 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.089 (n=300)

- **PATRÓN** `liq_usd_total` > `3287.16` → IC=+0.154 (n=79)

  - _Acción_: Kelly boost +0.77€ cuando `liq_usd_total` > 3287.16 (IC base=+0.077)

### LIQUIDACIONES_15M#ETH#15min
- **FILTRO** `liq_usd_total` < `1211.34` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_usd_total` < 1211.34
  - _Potencial_: sin este filtro IC_bueno=-0.104 (n=46)

- **FILTRO** `py_entrada` < `0.425` → IC=-0.309 (n=19)

  - _Acción_: SKIP cuando `py_entrada` < 0.425
  - _Potencial_: sin este filtro IC_bueno=-0.023 (n=42)

- **PATRÓN** `liq_usd_total` > `4623.55` → IC=+0.120 (n=243)

  - _Acción_: Kelly boost +0.60€ cuando `liq_usd_total` > 4623.55 (IC base=+0.064)

- **PATRÓN** `ballena_activa_n` < `34.0` → IC=+0.169 (n=119)

  - _Acción_: Kelly boost +0.85€ cuando `ballena_activa_n` < 34.0 (IC base=+0.064)

### LIQUIDACIONES_15M#SOL#15min
- **FILTRO** `liq_imbalance_60min` |x|≤ `0.9922` → IC=-0.206 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 0.9922
  - _Potencial_: sin este filtro IC_bueno=-0.059 (n=32)

- **FILTRO** `libro_spread` > `0.02` → IC=-0.125 (n=30)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=+0.008 (n=301)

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
  - _Potencial_: sin este filtro IC_bueno=+0.024 (n=4631)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.283 (n=21)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.039 (n=371)

- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.273 (n=64)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.079 (n=328)

### LIQUIDACIONES_5M#BTC#5min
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

- **PATRÓN** `py_entrada` < `0.495` → IC=+0.148 (n=382)

  - _Acción_: Kelly boost +0.74€ cuando `py_entrada` < 0.495 (IC base=+0.033)

### LIQUIDACIONES_5M#DOGE#5min
- **PATRÓN** `liq_n` > `3.0` → IC=+0.275 (n=78)

  - _Acción_: Kelly boost +1.00€ cuando `liq_n` > 3.0 (IC base=+0.120)

- **PATRÓN** `liq_usd_total` > `642.87` → IC=+0.192 (n=131)

  - _Acción_: Kelly boost +0.96€ cuando `liq_usd_total` > 642.87 (IC base=+0.120)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.147 (n=222)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.74€ cuando `hora_utc` < 15.0 (IC base=+0.120)

- **PATRÓN** `py_entrada` > `0.5` → IC=+0.135 (n=206)

  - _Acción_: Kelly boost +0.67€ cuando `py_entrada` > 0.5 (IC base=+0.120)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.152 (n=185)

  - _Acción_: Kelly boost +0.76€ cuando `libro_spread` < 0.04 (IC base=+0.120)

### LIQUIDACIONES_5M#ETH#5min
- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.167 (n=16)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.031 (n=1844)

- **FILTRO** `py_entrada` > `0.505` → IC=-0.125 (n=62)

  - _Acción_: SKIP cuando `py_entrada` > 0.505
  - _Potencial_: sin este filtro IC_bueno=+0.035 (n=1798)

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

- **FILTRO** `liq_usd_total` < `13082.51` → IC=-0.309 (n=19)

  - _Acción_: SKIP cuando `liq_usd_total` < 13082.51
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
  - _Potencial_: sin este filtro IC_bueno=-0.067 (n=1304)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.122 (n=80)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.067 (n=1304)

- **FILTRO** `liq_imbalance` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.005 (n=1832)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.005 (n=1832)

### LIQUIDACIONES_60M#BTC#60min
- **FILTRO** `liq_imbalance` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.084 (n=385)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.084 (n=385)

- **FILTRO** `py_entrada` < `0.43` → IC=-0.159 (n=124)

  - _Acción_: SKIP cuando `py_entrada` < 0.43
  - _Potencial_: sin este filtro IC_bueno=-0.054 (n=276)

- **FILTRO** `py_entrada` > `0.535` → IC=-0.123 (n=75)

  - _Acción_: SKIP cuando `py_entrada` > 0.535
  - _Potencial_: sin este filtro IC_bueno=+0.020 (n=469)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.005 (n=529)

### LIQUIDACIONES_60M#ETH#60min
- **FILTRO** `py_entrada` < `0.445` → IC=-0.135 (n=50)

  - _Acción_: SKIP cuando `py_entrada` < 0.445
  - _Potencial_: sin este filtro IC_bueno=-0.044 (n=373)

### LIQUIDACIONES_60M#SOL#60min
- **FILTRO** `liq_imbalance` |x|≤ `1.0` → IC=-0.125 (n=30)

  - _Acción_: SKIP cuando `liq_imbalance` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.067 (n=531)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.125 (n=30)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.067 (n=531)

- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.040 (n=485)

### LIQUIDACIONES_DEPTH_FASE0
- **FILTRO** `py_entrada` < `0.4` → IC=-0.132 (n=4590)

  - _Acción_: SKIP cuando `py_entrada` < 0.4
  - _Potencial_: sin este filtro IC_bueno=-0.014 (n=11909)

### LIQUIDACIONES_DEPTH_FASE0#BNB#5min
- **FILTRO** `py_entrada` < `0.52` → IC=-0.139 (n=253)

  - _Acción_: SKIP cuando `py_entrada` < 0.52
  - _Potencial_: sin este filtro IC_bueno=+0.093 (n=89)

- **FILTRO** `hora_utc` > `14.0` → IC=-0.149 (n=146)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 14.0
  - _Potencial_: sin este filtro IC_bueno=-0.025 (n=196)

- **FILTRO** `py_entrada` > `0.58` → IC=-0.132 (n=55)

  - _Acción_: SKIP cuando `py_entrada` > 0.58
  - _Potencial_: sin este filtro IC_bueno=-0.015 (n=64)

- **FILTRO** `hora_utc` < `6.0` → IC=-0.190 (n=27)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 6.0
  - _Potencial_: sin este filtro IC_bueno=-0.032 (n=92)

### LIQUIDACIONES_DEPTH_FASE0#BTC#15min
- **FILTRO** `py_entrada` < `0.4` → IC=-0.158 (n=563)

  - _Acción_: SKIP cuando `py_entrada` < 0.4
  - _Potencial_: sin este filtro IC_bueno=-0.011 (n=1343)

### LIQUIDACIONES_DEPTH_FASE0#BTC#5min
- **FILTRO** `py_entrada` > `0.6` → IC=-0.139 (n=472)

  - _Acción_: SKIP cuando `py_entrada` > 0.6
  - _Potencial_: sin este filtro IC_bueno=+0.047 (n=1234)

- **PATRÓN** `py_entrada` < `0.51` → IC=+0.139 (n=583)

  - _Acción_: Kelly boost +0.70€ cuando `py_entrada` < 0.51 (IC base=-0.005)

### LIQUIDACIONES_DEPTH_FASE0#DOGE#15min
- **FILTRO** `py_entrada` < `0.4` → IC=-0.121 (n=241)

  - _Acción_: SKIP cuando `py_entrada` < 0.4
  - _Potencial_: sin este filtro IC_bueno=-0.004 (n=587)

### LIQUIDACIONES_DEPTH_FASE0#DOGE#5min
- **FILTRO** `py_entrada` < `0.43` → IC=-0.131 (n=391)

  - _Acción_: SKIP cuando `py_entrada` < 0.43
  - _Potencial_: sin este filtro IC_bueno=+0.037 (n=430)

### LIQUIDACIONES_DEPTH_FASE0#SOL#15min
- **FILTRO** `py_entrada` < `0.39` → IC=-0.162 (n=291)

  - _Acción_: SKIP cuando `py_entrada` < 0.39
  - _Potencial_: sin este filtro IC_bueno=-0.014 (n=1159)

### LIQUIDACIONES_DEPTH_FASE0#SOL#5min
- **FILTRO** `py_entrada` < `0.43` → IC=-0.124 (n=797)

  - _Acción_: SKIP cuando `py_entrada` < 0.43
  - _Potencial_: sin este filtro IC_bueno=+0.043 (n=831)

### LIQUIDACIONES_DEPTH_FASE0#XRP#15min
- **FILTRO** `py_entrada` < `0.43` → IC=-0.129 (n=731)

  - _Acción_: SKIP cuando `py_entrada` < 0.43
  - _Potencial_: sin este filtro IC_bueno=+0.016 (n=785)

### LIQUIDACIONES_DEPTH_FASE0#XRP#5min
- **FILTRO** `py_entrada` < `0.404` → IC=-0.154 (n=564)

  - _Acción_: SKIP cuando `py_entrada` < 0.404
  - _Potencial_: sin este filtro IC_bueno=-0.026 (n=1146)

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
  - _Potencial_: sin este filtro IC_bueno=-0.026 (n=2546)

- **FILTRO** `ballena_activa_n` > `8.0` → IC=-0.160 (n=809)

  - _Acción_: SKIP cuando `ballena_activa_n` > 8.0
  - _Potencial_: sin este filtro IC_bueno=-0.023 (n=2433)

- **FILTRO** `py_entrada` > `0.57` → IC=-0.155 (n=1173)

  - _Acción_: SKIP cuando `py_entrada` > 0.57
  - _Potencial_: sin este filtro IC_bueno=-0.006 (n=3692)

- **FILTRO** `py_entrada` < `0.505` → IC=-0.239 (n=21)

  - _Acción_: SKIP cuando `py_entrada` < 0.505
  - _Potencial_: sin este filtro IC_bueno=-0.041 (n=4844)

### MOMENTUM_IBS_15M_FADE#BTC#15min
- **FILTRO** `py_entrada` < `0.455` → IC=-0.257 (n=142)

  - _Acción_: SKIP cuando `py_entrada` < 0.455
  - _Potencial_: sin este filtro IC_bueno=-0.049 (n=430)

- **FILTRO** `ballena_activa_n` > `221.0` → IC=-0.269 (n=141)

  - _Acción_: SKIP cuando `ballena_activa_n` > 221.0
  - _Potencial_: sin este filtro IC_bueno=-0.046 (n=430)

- **FILTRO** `ballena_activa_n` > `246.0` → IC=-0.145 (n=452)

  - _Acción_: SKIP cuando `ballena_activa_n` > 246.0
  - _Potencial_: sin este filtro IC_bueno=+0.002 (n=1358)

### MOMENTUM_IBS_15M_FADE#DOGE#15min
- **FILTRO** `ibs_20min` > `0.2992` → IC=-0.133 (n=28)

  - _Acción_: SKIP cuando `ibs_20min` > 0.2992
  - _Potencial_: sin este filtro IC_bueno=+0.042 (n=57)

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
  - _Potencial_: sin este filtro IC_bueno=-0.085 (n=396)

- **FILTRO** `ballena_activa_n` > `59.0` → IC=-0.153 (n=249)

  - _Acción_: SKIP cuando `ballena_activa_n` > 59.0
  - _Potencial_: sin este filtro IC_bueno=-0.075 (n=252)

- **FILTRO** `libro_liquidez` < `3289.6249` → IC=-0.180 (n=167)

  - _Acción_: SKIP cuando `libro_liquidez` < 3289.6249
  - _Potencial_: sin este filtro IC_bueno=-0.079 (n=342)

### MOMENTUM_IBS_15M_FADE#SOL#15min
- **FILTRO** `ballena_activa_n` > `6.0` → IC=-0.177 (n=339)

  - _Acción_: SKIP cuando `ballena_activa_n` > 6.0
  - _Potencial_: sin este filtro IC_bueno=-0.007 (n=668)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.192 (n=24)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.061 (n=983)

- **FILTRO** `py_entrada` > `0.585` → IC=-0.189 (n=355)

  - _Acción_: SKIP cuando `py_entrada` > 0.585
  - _Potencial_: sin este filtro IC_bueno=-0.011 (n=1119)

- **FILTRO** `ballena_activa_n` > `26.0` → IC=-0.179 (n=362)

  - _Acción_: SKIP cuando `ballena_activa_n` > 26.0
  - _Potencial_: sin este filtro IC_bueno=-0.012 (n=1103)

### MOMENTUM_IBS_5M#BNB#5min
- **FILTRO** `hora_utc` > `17.0` → IC=-0.157 (n=33)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 17.0
  - _Potencial_: sin este filtro IC_bueno=+0.053 (n=45)

- **PATRÓN** `drift_7min_pct` |x|≤ `0.0282` → IC=+0.184 (n=17)

  - _Acción_: Kelly boost +0.92€ cuando `drift_7min_pct` |x|≤ 0.0282 (IC base=+0.007)

### MOMENTUM_IBS_5M#DOGE#5min
- **FILTRO** `ibs_7min` < `1.0` → IC=-0.184 (n=17)

  - _Acción_: SKIP cuando `ibs_7min` < 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.058 (n=41)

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
  - _Potencial_: sin este filtro IC_bueno=-0.034 (n=573)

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
  - _Potencial_: sin este filtro IC_bueno=-0.004 (n=1066)

- **FILTRO** `py_entrada` > `0.535` → IC=-0.137 (n=254)

  - _Acción_: SKIP cuando `py_entrada` > 0.535
  - _Potencial_: sin este filtro IC_bueno=-0.024 (n=776)

### MOMENTUM_IBS_5M_FADE#ETH#5min
- **FILTRO** `py_entrada` < `0.505` → IC=-0.129 (n=33)

  - _Acción_: SKIP cuando `py_entrada` < 0.505
  - _Potencial_: sin este filtro IC_bueno=-0.001 (n=1458)

### MOMENTUM_IBS_5M_FADE#SOL#5min
- **FILTRO** `ballena_activa_n` > `22.0` → IC=-0.135 (n=135)

  - _Acción_: SKIP cuando `ballena_activa_n` > 22.0
  - _Potencial_: sin este filtro IC_bueno=-0.034 (n=425)

- **FILTRO** `libro_spread` > `0.02` → IC=-0.231 (n=50)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=-0.040 (n=511)

- **FILTRO** `py_entrada` > `0.575` → IC=-0.211 (n=199)

  - _Acción_: SKIP cuando `py_entrada` > 0.575
  - _Potencial_: sin este filtro IC_bueno=-0.018 (n=626)

- **FILTRO** `ballena_activa_n` > `6.0` → IC=-0.164 (n=269)

  - _Acción_: SKIP cuando `ballena_activa_n` > 6.0
  - _Potencial_: sin este filtro IC_bueno=-0.013 (n=528)

- **FILTRO** `libro_liquidez` < `3323.883` → IC=-0.139 (n=206)

  - _Acción_: SKIP cuando `libro_liquidez` < 3323.883
  - _Potencial_: sin este filtro IC_bueno=-0.040 (n=619)

### ORDER_FLOW_5M
- **PATRÓN** `delta_ratio` |x|> `0.4305` → IC=+0.140 (n=834)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +0.70€ cuando `delta_ratio` |x|> 0.4305 (IC base=+0.122)

- **PATRÓN** `hora_utc` < `4.0` → IC=+0.131 (n=661)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.65€ cuando `hora_utc` < 4.0 (IC base=+0.122)

- **PATRÓN** `total_vol_5m` < `476.726` → IC=+0.155 (n=613)

  - _Acción_: Kelly boost +0.78€ cuando `total_vol_5m` < 476.726 (IC base=+0.122)

- **PATRÓN** `libro_liquidez` > `3728.302` → IC=+0.126 (n=834)

  - _Acción_: Kelly boost +0.63€ cuando `libro_liquidez` > 3728.302 (IC base=+0.122)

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
- **PATRÓN** `libro_spread` < `0.01` → IC=+0.133 (n=232)

  - _Acción_: Kelly boost +0.66€ cuando `libro_spread` < 0.01 (IC base=+0.090)

### PRICE_TARGET_GBM
- **PATRÓN** `sigma_h` < `0.0051` → IC=+0.138 (n=396)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.69€ cuando `sigma_h` < 0.0051 (IC base=-0.022)

### PRICE_TARGET_GBM#ETH#atexpiry
- **FILTRO** `pct_vs_K` |x|> `4.6033` → IC=-0.185 (n=90)

  - _Acción_: SKIP cuando `pct_vs_K` |x|> 4.6033
  - _Potencial_: sin este filtro IC_bueno=+0.075 (n=271)

- **PATRÓN** `sigma_h` < `0.0049` → IC=+0.296 (n=91)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0049 (IC base=+0.010)

- **PATRÓN** `pct_vs_K` |x|≤ `2.2067` → IC=+0.230 (n=120)

  - _Acción_: Kelly boost +1.00€ cuando `pct_vs_K` |x|≤ 2.2067 (IC base=+0.010)

### PRICE_TARGET_GBM#ETH#reach
- **FILTRO** `T_h` < `243.9505` → IC=-0.142 (n=79)

  - _Acción_: SKIP cuando `T_h` < 243.9505
  - _Potencial_: sin este filtro IC_bueno=+0.017 (n=27)

### PRICE_TARGET_GBM#SOL#atexpiry
- **FILTRO** `sigma_h` > `0.0139` → IC=-0.200 (n=78)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0139
  - _Potencial_: sin este filtro IC_bueno=-0.006 (n=152)

### PRICE_TARGET_GBM#SOL#reach
- **FILTRO** `sigma_h` < `0.0156` → IC=-0.192 (n=24)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0156
  - _Potencial_: sin este filtro IC_bueno=+0.033 (n=13)

- **FILTRO** `T_h` < `232.4552` → IC=-0.154 (n=24)

  - _Acción_: SKIP cuando `T_h` < 232.4552
  - _Potencial_: sin este filtro IC_bueno=-0.033 (n=13)

### PRICE_TARGET_GBM_FADE
- **FILTRO** `sigma_h` < `0.0122` → IC=-0.264 (n=734)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0122
  - _Potencial_: sin este filtro IC_bueno=-0.257 (n=245)

- **FILTRO** `T_h` > `64.5191` → IC=-0.269 (n=655)

  - _Acción_: SKIP cuando `T_h` > 64.5191
  - _Potencial_: sin este filtro IC_bueno=-0.248 (n=324)

- **FILTRO** `sigma_h` < `0.0069` → IC=-0.171 (n=320)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0069
  - _Potencial_: sin este filtro IC_bueno=-0.074 (n=651)

### PRICE_TARGET_GBM_FADE#BTC#atexpiry
- **FILTRO** `T_h` > `45.9806` → IC=-0.251 (n=243)

  - _Acción_: SKIP cuando `T_h` > 45.9806
  - _Potencial_: sin este filtro IC_bueno=-0.226 (n=82)

- **FILTRO** `pct_vs_K` |x|> `2.4194` → IC=-0.284 (n=123)

  - _Acción_: SKIP cuando `pct_vs_K` |x|> 2.4194
  - _Potencial_: sin este filtro IC_bueno=+0.004 (n=240)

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
  - _Potencial_: sin este filtro IC_bueno=-0.300 (n=143)

- **FILTRO** `T_h` > `135.5844` → IC=-0.347 (n=70)

  - _Acción_: SKIP cuando `T_h` > 135.5844
  - _Potencial_: sin este filtro IC_bueno=-0.309 (n=213)

- **FILTRO** `sigma_h` < `0.006` → IC=-0.135 (n=72)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.006
  - _Potencial_: sin este filtro IC_bueno=-0.066 (n=219)

- **PATRÓN** `pct_vs_K` |x|≤ `2.0379` → IC=+0.173 (n=148)

  - _Acción_: Kelly boost +0.87€ cuando `pct_vs_K` |x|≤ 2.0379 (IC base=-0.084)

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
- **FILTRO** `sigma_h` < `0.0116` → IC=-0.238 (n=128)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0116
  - _Potencial_: sin este filtro IC_bueno=-0.215 (n=128)

- **FILTRO** `T_h` > `60.9791` → IC=-0.241 (n=191)

  - _Acción_: SKIP cuando `T_h` > 60.9791
  - _Potencial_: sin este filtro IC_bueno=-0.187 (n=65)

- **FILTRO** `sigma_h` > `0.0139` → IC=-0.308 (n=71)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0139
  - _Potencial_: sin este filtro IC_bueno=-0.046 (n=139)

### PRICE_TARGET_GBM_FADE#SOL#reach
- **FILTRO** `T_h` < `139.5329` → IC=-0.289 (n=17)

  - _Acción_: SKIP cuando `T_h` < 139.5329
  - _Potencial_: sin este filtro IC_bueno=-0.136 (n=9)

### RESOLUTION_SNIPER
- **PATRÓN** `edge` > `0.1059` → IC=+0.440 (n=131)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.1059 (IC base=+0.331)

- **PATRÓN** `sigma_h` < `0.0154` → IC=+0.359 (n=147)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0154 (IC base=+0.331)

- **PATRÓN** `sigma_h` > `0.0115` → IC=+0.360 (n=98)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0115 (IC base=+0.331)

- **PATRÓN** `T_h` < `0.3491` → IC=+0.382 (n=49)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.3491 (IC base=+0.331)

- **PATRÓN** `T_h` > `0.8789` → IC=+0.341 (n=67)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 0.8789 (IC base=+0.331)

- **PATRÓN** `dist_50` > `0.4692` → IC=+0.485 (n=67)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.4692 (IC base=+0.331)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.348 (n=156)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.331)

- **PATRÓN** `edge` > `0.099` → IC=+0.417 (n=324)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.099 (IC base=+0.382)

- **PATRÓN** `sigma_h` < `0.0145` → IC=+0.390 (n=325)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0145 (IC base=+0.382)

- **PATRÓN** `sigma_h` > `0.0102` → IC=+0.390 (n=216)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0102 (IC base=+0.382)

- **PATRÓN** `T_h` < `0.7119` → IC=+0.410 (n=143)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.7119 (IC base=+0.382)

- **PATRÓN** `T_h` > `1.4808` → IC=+0.386 (n=112)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 1.4808 (IC base=+0.382)

- **PATRÓN** `dist_50` > `0.3635` → IC=+0.442 (n=324)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.3635 (IC base=+0.382)

- **PATRÓN** `hora_utc` < `3.0` → IC=+0.473 (n=148)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 3.0 (IC base=+0.382)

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
- **PATRÓN** `edge` > `0.131` → IC=+0.389 (n=16)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.131 (IC base=+0.274)

- **PATRÓN** `sigma_h` < `0.0087` → IC=+0.308 (n=24)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0087 (IC base=+0.274)

- **PATRÓN** `sigma_h` > `0.0074` → IC=+0.294 (n=32)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0074 (IC base=+0.274)

- **PATRÓN** `T_h` < `0.7719` → IC=+0.353 (n=32)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.7719 (IC base=+0.274)

- **PATRÓN** `dist_50` > `0.3296` → IC=+0.412 (n=32)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.3296 (IC base=+0.274)

- **PATRÓN** `edge` > `0.0992` → IC=+0.426 (n=66)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.0992 (IC base=+0.385)

- **PATRÓN** `sigma_h` < `0.0117` → IC=+0.421 (n=74)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0117 (IC base=+0.385)

- **PATRÓN** `T_h` < `1.2028` → IC=+0.421 (n=74)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 1.2028 (IC base=+0.385)

- **PATRÓN** `dist_50` > `0.3507` → IC=+0.461 (n=74)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.3507 (IC base=+0.385)

- **PATRÓN** `hora_utc` < `3.0` → IC=+0.444 (n=34)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 3.0 (IC base=+0.385)

### RESOLUTION_SNIPER#SOL#sniper
- **PATRÓN** `edge` > `0.1338` → IC=+0.488 (n=84)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.1338 (IC base=+0.422)

- **PATRÓN** `sigma_h` < `0.0155` → IC=+0.474 (n=74)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0155 (IC base=+0.422)

- **PATRÓN** `T_h` < `1.0173` → IC=+0.421 (n=74)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 1.0173 (IC base=+0.422)

- **PATRÓN** `T_h` > `1.268` → IC=+0.467 (n=28)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 1.268 (IC base=+0.422)

- **PATRÓN** `dist_50` > `0.3322` → IC=+0.477 (n=84)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.3322 (IC base=+0.422)

- **PATRÓN** `hora_utc` < `14.0` → IC=+0.441 (n=32)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 14.0 (IC base=+0.422)

- **PATRÓN** `edge` > `0.103` → IC=+0.459 (n=167)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.103 (IC base=+0.458)

- **PATRÓN** `sigma_h` < `0.0163` → IC=+0.471 (n=168)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0163 (IC base=+0.458)

- **PATRÓN** `T_h` < `0.7861` → IC=+0.461 (n=74)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.7861 (IC base=+0.458)

- **PATRÓN** `T_h` > `1.4833` → IC=+0.483 (n=56)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 1.4833 (IC base=+0.458)

- **PATRÓN** `dist_50` > `0.4455` → IC=+0.487 (n=150)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.4455 (IC base=+0.458)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.457 (n=205)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.458)

### STREAK_FADE_15M
- **FILTRO** `streak_len` > `5.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `streak_len` > 5.0
  - _Potencial_: sin este filtro IC_bueno=+0.010 (n=553)

- **FILTRO** `py_entrada` < `0.495` → IC=-0.180 (n=23)

  - _Acción_: SKIP cuando `py_entrada` < 0.495
  - _Potencial_: sin este filtro IC_bueno=+0.079 (n=565)

- **PATRÓN** `streak_estiramiento` < `0.4086` → IC=+0.129 (n=184)

  - _Acción_: Kelly boost +0.65€ cuando `streak_estiramiento` < 0.4086 (IC base=+0.005)

- **PATRÓN** `streak_estiramiento` < `0.3887` → IC=+0.220 (n=173)

  - _Acción_: Kelly boost +1.00€ cuando `streak_estiramiento` < 0.3887 (IC base=+0.068)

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
  - _Potencial_: sin este filtro IC_bueno=+0.027 (n=279)

- **FILTRO** `streak_estiramiento` > `0.5482` → IC=-0.123 (n=104)

  - _Acción_: SKIP cuando `streak_estiramiento` > 0.5482
  - _Potencial_: sin este filtro IC_bueno=+0.083 (n=204)

- **PATRÓN** `streak_estiramiento` < `0.4224` → IC=+0.124 (n=155)

  - _Acción_: Kelly boost +0.62€ cuando `streak_estiramiento` < 0.4224 (IC base=+0.009)

- **PATRÓN** `streak_estiramiento` < `0.4095` → IC=+0.200 (n=138)

  - _Acción_: Kelly boost +1.00€ cuando `streak_estiramiento` < 0.4095 (IC base=+0.090)

### STREAK_FADE_5M#ETH#5min
- **FILTRO** `hora_utc` > `7.0` → IC=-0.192 (n=50)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 7.0
  - _Potencial_: sin este filtro IC_bueno=+0.004 (n=119)

### STREAK_FADE_5M#SOL#5min
- **FILTRO** `py_entrada` > `0.5` → IC=-0.157 (n=33)

  - _Acción_: SKIP cuando `py_entrada` > 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.014 (n=107)

- **FILTRO** `hora_utc` < `13.0` → IC=-0.184 (n=36)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 13.0
  - _Potencial_: sin este filtro IC_bueno=+0.000 (n=74)

- **FILTRO** `streak_len` > `3.0` → IC=-0.222 (n=16)

  - _Acción_: SKIP cuando `streak_len` > 3.0
  - _Potencial_: sin este filtro IC_bueno=-0.031 (n=94)

### STREAK_FADE_5M#XRP#5min
- **FILTRO** `libro_spread` > `0.03` → IC=-0.122 (n=35)

  - _Acción_: SKIP cuando `libro_spread` > 0.03
  - _Potencial_: sin este filtro IC_bueno=+0.014 (n=893)

### STREAK_FADE_60M
- **FILTRO** `py_entrada` < `0.515` → IC=-0.214 (n=19)

  - _Acción_: SKIP cuando `py_entrada` < 0.515
  - _Potencial_: sin este filtro IC_bueno=+0.079 (n=55)

- **PATRÓN** `streak_estiramiento` < `0.5336` → IC=+0.235 (n=32)

  - _Acción_: Kelly boost +1.00€ cuando `streak_estiramiento` < 0.5336 (IC base=+0.022)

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

  - _Acción_: Kelly boost +1.00€ cuando `streak_estiramiento` < 0.6439 (IC base=+0.042)

### STREAK_MOM_5M#ETH#5min
- **FILTRO** `streak_len` > `3.0` → IC=-0.155 (n=27)

  - _Acción_: SKIP cuando `streak_len` > 3.0
  - _Potencial_: sin este filtro IC_bueno=+0.018 (n=1162)

### STREAK_MOM_5M#SOL#5min
- **FILTRO** `py_entrada` < `0.5` → IC=-0.128 (n=41)

  - _Acción_: SKIP cuando `py_entrada` < 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.003 (n=1461)

### STREAK_MOM_5M#XRP#5min
- **FILTRO** `py_entrada` < `0.5` → IC=-0.129 (n=33)

  - _Acción_: SKIP cuando `py_entrada` < 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.007 (n=1260)

- **FILTRO** `streak_len` > `3.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `streak_len` > 3.0
  - _Potencial_: sin este filtro IC_bueno=+0.029 (n=1393)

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
  - _Potencial_: sin este filtro IC_bueno=+0.016 (n=3705)

### UPDOWN_GBM#15min
- **PATRÓN** `sigma_h` < `0.006` → IC=+0.184 (n=2410)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.92€ cuando `sigma_h` < 0.006 (IC base=+0.128)

- **PATRÓN** `drift_60min` |x|≤ `0.2352` → IC=+0.156 (n=7228)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.78€ cuando `drift_60min` |x|≤ 0.2352 (IC base=+0.128)

- **PATRÓN** `drift_15min` |x|≤ `1.1428` → IC=+0.130 (n=7228)

  - _Acción_: Kelly boost +0.65€ cuando `drift_15min` |x|≤ 1.1428 (IC base=+0.128)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0643` → IC=+0.128 (n=7227)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.64€ cuando `delta_ratio_macro` |x|> 0.0643 (IC base=+0.128)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.0982` → IC=+0.137 (n=2287)

  - _Acción_: Kelly boost +0.69€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.0982 (IC base=+0.128)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.138 (n=6678)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.69€ cuando `hora_utc` > 6.0 (IC base=+0.128)

- **PATRÓN** `ibs_15` > `0.5455` → IC=+0.202 (n=6474)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.5455 (IC base=+0.128)

- **PATRÓN** `sigma_ewma_delta_pct` > `18.969` → IC=+0.218 (n=1342)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 18.969 (IC base=+0.128)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.150 (n=3692)

  - _Acción_: Kelly boost +0.75€ cuando `libro_spread` < 0.01 (IC base=+0.128)

- **PATRÓN** `libro_liquidez` > `4293.66` → IC=+0.170 (n=2410)

  - _Acción_: Kelly boost +0.85€ cuando `libro_liquidez` > 4293.66 (IC base=+0.128)

### UPDOWN_GBM#60min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.222 (n=16)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.022 (n=2931)

### UPDOWN_GBM#BTC#15min
- **PATRÓN** `sigma_h` < `0.0033` → IC=+0.249 (n=325)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0033 (IC base=+0.206)

- **PATRÓN** `drift_60min` |x|≤ `0.0763` → IC=+0.240 (n=429)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0763 (IC base=+0.206)

- **PATRÓN** `delta_ratio_macro` |x|> `0.262` → IC=+0.222 (n=325)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.262 (IC base=+0.206)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.2171` → IC=+0.214 (n=593)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.2171 (IC base=+0.206)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.229 (n=897)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.206)

- **PATRÓN** `ibs_15` > `0.6986` → IC=+0.270 (n=975)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.6986 (IC base=+0.206)

- **PATRÓN** `dist_vwap_pct` > `0.4139` → IC=+0.227 (n=269)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.4139 (IC base=+0.206)

- **PATRÓN** `dist_vwap_pct` < `0.5753` → IC=+0.208 (n=1102)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5753 (IC base=+0.206)

- **PATRÓN** `sigma_ewma_delta_pct` > `18.159` → IC=+0.282 (n=301)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 18.159 (IC base=+0.206)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.208 (n=1260)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.206)

- **PATRÓN** `libro_liquidez` > `11785.8164` → IC=+0.216 (n=650)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 11785.8164 (IC base=+0.206)

### UPDOWN_GBM#ETH#15min
- **PATRÓN** `sigma_h` < `0.0043` → IC=+0.163 (n=419)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.81€ cuando `sigma_h` < 0.0043 (IC base=+0.130)

- **PATRÓN** `drift_60min` |x|≤ `0.0668` → IC=+0.147 (n=553)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.73€ cuando `drift_60min` |x|≤ 0.0668 (IC base=+0.130)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0806` → IC=+0.140 (n=1119)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.70€ cuando `delta_ratio_macro` |x|> 0.0806 (IC base=+0.130)

- **PATRÓN** `hora_utc` > `16.0` → IC=+0.146 (n=501)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.73€ cuando `hora_utc` > 16.0 (IC base=+0.130)

- **PATRÓN** `ibs_15` > `0.4733` → IC=+0.217 (n=1253)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.4733 (IC base=+0.130)

- **PATRÓN** `dist_vwap_pct` > `0.1265` → IC=+0.143 (n=772)

  - _Acción_: Kelly boost +0.72€ cuando `dist_vwap_pct` > 0.1265 (IC base=+0.130)

- **PATRÓN** `dist_vwap_pct` < `0.4766` → IC=+0.132 (n=1325)

  - _Acción_: Kelly boost +0.66€ cuando `dist_vwap_pct` < 0.4766 (IC base=+0.130)

- **PATRÓN** `sigma_ewma_delta_pct` > `21.949` → IC=+0.279 (n=211)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 21.949 (IC base=+0.130)

- **PATRÓN** `libro_liquidez` > `6099.7428` → IC=+0.175 (n=568)

  - _Acción_: Kelly boost +0.88€ cuando `libro_liquidez` > 6099.7428 (IC base=+0.130)

### UPDOWN_GBM#XRP#15min
- **PATRÓN** `sigma_h` > `0.0116` → IC=+0.140 (n=1792)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.70€ cuando `sigma_h` > 0.0116 (IC base=+0.131)

- **PATRÓN** `drift_60min` |x|≤ `0.2406` → IC=+0.169 (n=1792)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.84€ cuando `drift_60min` |x|≤ 0.2406 (IC base=+0.131)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0579` → IC=+0.133 (n=1791)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.66€ cuando `delta_ratio_macro` |x|> 0.0579 (IC base=+0.131)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.093` → IC=+0.176 (n=563)

  - _Acción_: Kelly boost +0.88€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.093 (IC base=+0.131)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.135 (n=1635)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.68€ cuando `hora_utc` > 6.0 (IC base=+0.131)

- **PATRÓN** `hora_utc` < `14.0` → IC=+0.135 (n=1581)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.67€ cuando `hora_utc` < 14.0 (IC base=+0.131)

- **PATRÓN** `ibs_15` > `0.6923` → IC=+0.225 (n=1195)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.6923 (IC base=+0.131)

- **PATRÓN** `dist_vwap_pct` > `0.2151` → IC=+0.136 (n=808)

  - _Acción_: Kelly boost +0.68€ cuando `dist_vwap_pct` > 0.2151 (IC base=+0.131)

- **PATRÓN** `sigma_ewma_delta_pct` > `20.858` → IC=+0.183 (n=304)

  - _Acción_: Kelly boost +0.92€ cuando `sigma_ewma_delta_pct` > 20.858 (IC base=+0.131)

### UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD
- **PATRÓN** `sigma_h` > `0.0059` → IC=+0.377 (n=404)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0059 (IC base=+0.360)

- **PATRÓN** `drift_60min` |x|≤ `0.1504` → IC=+0.362 (n=786)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1504 (IC base=+0.360)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1414` → IC=+0.376 (n=594)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.1414 (IC base=+0.360)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.368 (n=933)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 4.0 (IC base=+0.360)

- **PATRÓN** `ibs_15` > `0.7853` → IC=+0.389 (n=891)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.7853 (IC base=+0.360)

- **PATRÓN** `dist_vwap_pct` > `0.1579` → IC=+0.374 (n=528)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1579 (IC base=+0.360)

- **PATRÓN** `dist_vwap_pct` < `0.5769` → IC=+0.363 (n=1006)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5769 (IC base=+0.360)

- **PATRÓN** `sigma_ewma_delta_pct` > `18.766` → IC=+0.382 (n=287)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 18.766 (IC base=+0.360)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.362 (n=1073)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.360)

- **PATRÓN** `libro_liquidez` > `9867.9526` → IC=+0.369 (n=404)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 9867.9526 (IC base=+0.360)

### UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min
- **PATRÓN** `sigma_h` < `0.0028` → IC=+0.363 (n=144)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0028 (IC base=+0.358)

- **PATRÓN** `sigma_h` > `0.005` → IC=+0.379 (n=196)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.005 (IC base=+0.358)

- **PATRÓN** `drift_60min` |x|≤ `0.1527` → IC=+0.364 (n=380)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1527 (IC base=+0.358)

- **PATRÓN** `drift_15min` |x|≤ `0.4242` → IC=+0.365 (n=190)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 0.4242 (IC base=+0.358)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2137` → IC=+0.369 (n=196)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2137 (IC base=+0.358)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1332` → IC=+0.379 (n=163)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1332 (IC base=+0.358)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.374 (n=395)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.358)

- **PATRÓN** `ibs_15` > `0.8019` → IC=+0.378 (n=432)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8019 (IC base=+0.358)

- **PATRÓN** `dist_vwap_pct` > `0.2565` → IC=+0.388 (n=194)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2565 (IC base=+0.358)

- **PATRÓN** `dist_vwap_pct` < `0.5123` → IC=+0.359 (n=486)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5123 (IC base=+0.358)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.536` → IC=+0.373 (n=266)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 6.536 (IC base=+0.358)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.361 (n=560)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.358)

- **PATRÓN** `libro_liquidez` > `8445.1757` → IC=+0.373 (n=432)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 8445.1757 (IC base=+0.358)

### UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min
- **PATRÓN** `sigma_h` < `0.0071` → IC=+0.366 (n=460)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0071 (IC base=+0.362)

- **PATRÓN** `sigma_h` > `0.0055` → IC=+0.374 (n=307)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0055 (IC base=+0.362)

- **PATRÓN** `drift_60min` |x|≤ `0.1062` → IC=+0.361 (n=307)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1062 (IC base=+0.362)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1252` → IC=+0.384 (n=307)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.1252 (IC base=+0.362)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.105` → IC=+0.377 (n=144)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.105 (IC base=+0.362)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.370 (n=489)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 4.0 (IC base=+0.362)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.371 (n=215)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.362)

- **PATRÓN** `ibs_15` > `0.7572` → IC=+0.398 (n=460)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.7572 (IC base=+0.362)

- **PATRÓN** `dist_vwap_pct` > `0.4658` → IC=+0.365 (n=131)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.4658 (IC base=+0.362)

- **PATRÓN** `dist_vwap_pct` < `0.6708` → IC=+0.365 (n=524)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.6708 (IC base=+0.362)

- **PATRÓN** `sigma_ewma_delta_pct` > `21.845` → IC=+0.389 (n=106)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 21.845 (IC base=+0.362)

- **PATRÓN** `sigma_ewma_delta_pct` < `6.341` → IC=+0.361 (n=344)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 6.341 (IC base=+0.362)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.362 (n=513)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.362)

- **PATRÓN** `libro_liquidez` > `4451.5462` → IC=+0.367 (n=209)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 4451.5462 (IC base=+0.362)

### UPDOWN_GBM_15M_TARDIO
- **FILTRO** `libro_spread` > `0.01` → IC=-0.222 (n=2994)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.019 (n=3589)

- **FILTRO** `libro_liquidez` < `4410.1632` → IC=-0.177 (n=4344)

  - _Acción_: SKIP cuando `libro_liquidez` < 4410.1632
  - _Potencial_: sin este filtro IC_bueno=+0.077 (n=2239)

- **PATRÓN** `ibs_15` > `0.6306` → IC=+0.276 (n=1415)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.6306 (IC base=-0.090)

- **PATRÓN** `dist_vwap_pct` > `0.117` → IC=+0.207 (n=835)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.117 (IC base=-0.090)

- **PATRÓN** `dist_vwap_pct` < `0.4335` → IC=+0.202 (n=1409)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.4335 (IC base=-0.090)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2264` → IC=+0.270 (n=2238)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2264 (IC base=+0.004)

- **PATRÓN** `ibs_15` < `0.3803` → IC=+0.284 (n=6713)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.3803 (IC base=+0.004)

- **PATRÓN** `dist_vwap_pct` > `0.729` → IC=+0.270 (n=943)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.729 (IC base=+0.004)

### UPDOWN_GBM_15M_TARDIO#BTC#15min
- **FILTRO** `pct_spot_vs_ref` |x|> `0.047` → IC=-0.222 (n=3047)
  - _Por qué funciona_: precio spot lejos de la referencia → señal GBM sobreextiende; riesgo de reversión
  - _Acción_: SKIP cuando `pct_spot_vs_ref` |x|> 0.047
  - _Potencial_: sin este filtro IC_bueno=-0.089 (n=1501)

- **FILTRO** `sigma_h` < `0.0042` → IC=-0.196 (n=1137)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0042
  - _Potencial_: sin este filtro IC_bueno=-0.172 (n=3411)

- **FILTRO** `sigma_ewma_delta_pct` > `22.161` → IC=-0.231 (n=627)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 22.161
  - _Potencial_: sin este filtro IC_bueno=-0.169 (n=3921)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1422` → IC=+0.280 (n=225)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1422 (IC base=+0.065)

- **PATRÓN** `ibs_15` > `0.8095` → IC=+0.323 (n=466)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8095 (IC base=+0.065)

- **PATRÓN** `dist_vwap_pct` > `0.1071` → IC=+0.280 (n=339)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1071 (IC base=+0.065)

- **PATRÓN** `dist_vwap_pct` < `0.5662` → IC=+0.287 (n=584)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5662 (IC base=+0.065)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1558` → IC=+0.230 (n=61)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.1558 (IC base=-0.178)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1335` → IC=+0.281 (n=39)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1335 (IC base=-0.178)

- **PATRÓN** `ibs_15` < `0.6353` → IC=+0.285 (n=91)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.6353 (IC base=-0.178)

- **PATRÓN** `dist_vwap_pct` < `0.0538` → IC=+0.253 (n=75)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.0538 (IC base=-0.178)

- **PATRÓN** `ballena_activa_n` < `381.0` → IC=+0.287 (n=92)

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

- **PATRÓN** `sigma_h` < `0.0055` → IC=+0.260 (n=1184)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0055 (IC base=+0.238)

- **PATRÓN** `drift_60min` |x|≤ `0.5034` → IC=+0.246 (n=2690)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.5034 (IC base=+0.238)

- **PATRÓN** `drift_15min` |x|≤ `0.859` → IC=+0.250 (n=2367)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 0.859 (IC base=+0.238)

- **PATRÓN** `delta_ratio_macro` |x|> `0.233` → IC=+0.265 (n=897)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.233 (IC base=+0.238)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.246 (n=986)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.238)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.243 (n=1185)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.238)

- **PATRÓN** `ibs_15` < `0.3991` → IC=+0.267 (n=2690)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.3991 (IC base=+0.238)

- **PATRÓN** `dist_vwap_pct` > `0.2506` → IC=+0.252 (n=902)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2506 (IC base=+0.238)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.575` → IC=+0.247 (n=1161)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.575 (IC base=+0.238)

- **PATRÓN** `sigma_ewma_delta_pct` < `12.234` → IC=+0.241 (n=2822)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 12.234 (IC base=+0.238)

### UPDOWN_GBM_15M_TARDIO#SOL#15min
- **FILTRO** `pct_spot_vs_ref` |x|> `0.2031` → IC=-0.312 (n=396)
  - _Por qué funciona_: precio spot lejos de la referencia → señal GBM sobreextiende; riesgo de reversión
  - _Acción_: SKIP cuando `pct_spot_vs_ref` |x|> 0.2031
  - _Potencial_: sin este filtro IC_bueno=-0.176 (n=1193)

- **FILTRO** `drift_60min` |x|> `0.2019` → IC=-0.292 (n=397)
  - _Por qué funciona_: drift fuerte en 1h → el movimiento ya está priceado en Polymarket; edge agotado
  - _Acción_: SKIP cuando `drift_60min` |x|> 0.2019
  - _Potencial_: sin este filtro IC_bueno=-0.183 (n=1192)

- **FILTRO** `drift_15min` |x|> `1.048` → IC=-0.315 (n=397)
  - _Por qué funciona_: drift fuerte en 15min → momentum reciente ya en el precio Polymarket
  - _Acción_: SKIP cuando `drift_15min` |x|> 1.048
  - _Potencial_: sin este filtro IC_bueno=-0.175 (n=1192)

- **FILTRO** `libro_spread` > `0.03` → IC=-0.279 (n=170)

  - _Acción_: SKIP cuando `libro_spread` > 0.03
  - _Potencial_: sin este filtro IC_bueno=-0.202 (n=1419)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1478` → IC=+0.188 (n=46)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.94€ cuando `delta_ratio_macro` |x|> 0.1478 (IC base=-0.210)

- **PATRÓN** `ibs_15` > `0.9231` → IC=+0.380 (n=23)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.9231 (IC base=-0.210)

- **PATRÓN** `dist_vwap_pct` < `0.4298` → IC=+0.158 (n=77)

  - _Acción_: Kelly boost +0.79€ cuando `dist_vwap_pct` < 0.4298 (IC base=-0.210)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2158` → IC=+0.258 (n=366)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2158 (IC base=-0.023)

- **PATRÓN** `ibs_15` < `0.3793` → IC=+0.301 (n=1098)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.3793 (IC base=-0.023)

- **PATRÓN** `dist_vwap_pct` < `0.2858` → IC=+0.260 (n=1058)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.2858 (IC base=-0.023)

### UPDOWN_GBM_15M_TARDIO#XRP#15min
- **FILTRO** `pct_spot_vs_ref` |x|> `0.1212` → IC=-0.279 (n=911)
  - _Por qué funciona_: precio spot lejos de la referencia → señal GBM sobreextiende; riesgo de reversión
  - _Acción_: SKIP cuando `pct_spot_vs_ref` |x|> 0.1212
  - _Potencial_: sin este filtro IC_bueno=-0.161 (n=913)

- **FILTRO** `drift_60min` |x|> `0.1286` → IC=-0.243 (n=618)
  - _Por qué funciona_: drift fuerte en 1h → el movimiento ya está priceado en Polymarket; edge agotado
  - _Acción_: SKIP cuando `drift_60min` |x|> 0.1286
  - _Potencial_: sin este filtro IC_bueno=-0.208 (n=1206)

- **FILTRO** `libro_spread` > `0.04` → IC=-0.265 (n=32)

  - _Acción_: SKIP cuando `libro_spread` > 0.04
  - _Potencial_: sin este filtro IC_bueno=-0.219 (n=1792)

- **PATRÓN** `delta_ratio_macro` |x|> `0.132` → IC=+0.196 (n=21)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.98€ cuando `delta_ratio_macro` |x|> 0.132 (IC base=-0.220)

- **PATRÓN** `ibs_15` > `0.5856` → IC=+0.326 (n=21)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.5856 (IC base=-0.220)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0707` → IC=+0.281 (n=1334)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.0707 (IC base=-0.006)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.0935` → IC=+0.284 (n=494)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.0935 (IC base=-0.006)

- **PATRÓN** `ibs_15` < `0.3333` → IC=+0.296 (n=1497)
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
  - _Acción_: Kelly boost +0.81€ cuando `drift_60min` |x|≤ 0.0868 (IC base=+0.058)

- **PATRÓN** `dist_vwap_pct` > `0.198` → IC=+0.144 (n=102)

  - _Acción_: Kelly boost +0.72€ cuando `dist_vwap_pct` > 0.198 (IC base=+0.058)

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
  - _Acción_: Kelly boost +0.81€ cuando `drift_60min` |x|≤ 0.0868 (IC base=+0.058)

- **PATRÓN** `dist_vwap_pct` > `0.198` → IC=+0.144 (n=102)

  - _Acción_: Kelly boost +0.72€ cuando `dist_vwap_pct` > 0.198 (IC base=+0.058)

### UPDOWN_GBM_IBS_ALTO
- **PATRÓN** `sigma_h` < `0.0036` → IC=+0.296 (n=537)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0036 (IC base=+0.284)

- **PATRÓN** `sigma_h` > `0.0068` → IC=+0.296 (n=537)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0068 (IC base=+0.284)

- **PATRÓN** `drift_60min` |x|≤ `0.0713` → IC=+0.304 (n=708)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0713 (IC base=+0.284)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0664` → IC=+0.286 (n=1608)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.0664 (IC base=+0.284)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.299 (n=1458)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.284)

- **PATRÓN** `ibs_15` > `0.8348` → IC=+0.309 (n=1608)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8348 (IC base=+0.284)

- **PATRÓN** `dist_vwap_pct` > `0.2779` → IC=+0.313 (n=681)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2779 (IC base=+0.284)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.43` → IC=+0.378 (n=349)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.43 (IC base=+0.284)

- **PATRÓN** `libro_liquidez` > `12869.6249` → IC=+0.299 (n=536)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 12869.6249 (IC base=+0.284)

### UPDOWN_GBM_IBS_ALTO#BTC#15min
- **PATRÓN** `sigma_h` < `0.0032` → IC=+0.303 (n=283)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0032 (IC base=+0.276)

- **PATRÓN** `sigma_h` > `0.0061` → IC=+0.282 (n=283)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0061 (IC base=+0.276)

- **PATRÓN** `drift_60min` |x|≤ `0.0759` → IC=+0.290 (n=374)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0759 (IC base=+0.276)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2672` → IC=+0.282 (n=283)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2672 (IC base=+0.276)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.2211` → IC=+0.282 (n=516)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.2211 (IC base=+0.276)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.297 (n=778)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.276)

- **PATRÓN** `ibs_15` > `0.8535` → IC=+0.304 (n=758)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8535 (IC base=+0.276)

- **PATRÓN** `dist_vwap_pct` > `0.2627` → IC=+0.301 (n=354)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2627 (IC base=+0.276)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.41` → IC=+0.376 (n=199)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.41 (IC base=+0.276)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.277 (n=1094)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.276)

- **PATRÓN** `libro_liquidez` > `14264.9886` → IC=+0.309 (n=385)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 14264.9886 (IC base=+0.276)

### UPDOWN_GBM_IBS_ALTO#ETH#15min
- **PATRÓN** `sigma_h` < `0.0047` → IC=+0.301 (n=335)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0047 (IC base=+0.293)

- **PATRÓN** `sigma_h` > `0.0056` → IC=+0.300 (n=507)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0056 (IC base=+0.293)

- **PATRÓN** `drift_60min` |x|≤ `0.0504` → IC=+0.324 (n=254)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0504 (IC base=+0.293)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0866` → IC=+0.295 (n=680)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.0866 (IC base=+0.293)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1013` → IC=+0.309 (n=239)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1013 (IC base=+0.293)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.299 (n=780)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 4.0 (IC base=+0.293)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.294 (n=381)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.293)

- **PATRÓN** `ibs_15` > `0.8441` → IC=+0.319 (n=761)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8441 (IC base=+0.293)

- **PATRÓN** `dist_vwap_pct` > `0.2924` → IC=+0.319 (n=330)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2924 (IC base=+0.293)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.451` → IC=+0.376 (n=151)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.451 (IC base=+0.293)

### UPDOWN_OU_5M
- **FILTRO** `divergencia_cvd_spot_perp` |x|> `0.1046` → IC=-0.169 (n=243)

  - _Acción_: SKIP cuando `divergencia_cvd_spot_perp` |x|> 0.1046
  - _Potencial_: sin este filtro IC_bueno=-0.085 (n=121)

- **FILTRO** `ballena_activa_n` > `39.0` → IC=-0.147 (n=253)

  - _Acción_: SKIP cuando `ballena_activa_n` > 39.0
  - _Potencial_: sin este filtro IC_bueno=-0.106 (n=125)

- **FILTRO** `drift_15min` |x|> `0.4407` → IC=-0.172 (n=181)
  - _Por qué funciona_: drift fuerte en 15min → momentum reciente ya en el precio Polymarket
  - _Acción_: SKIP cuando `drift_15min` |x|> 0.4407
  - _Potencial_: sin este filtro IC_bueno=-0.088 (n=352)

- **FILTRO** `ballena_activa_n` > `74.0` → IC=-0.225 (n=67)

  - _Acción_: SKIP cuando `ballena_activa_n` > 74.0
  - _Potencial_: sin este filtro IC_bueno=-0.142 (n=205)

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
  - _Potencial_: sin este filtro IC_bueno=-0.049 (n=173)

- **FILTRO** `sigma_h` < `0.0029` → IC=-0.167 (n=19)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0029
  - _Potencial_: sin este filtro IC_bueno=-0.144 (n=57)

- **FILTRO** `delta_ratio_macro` |x|≤ `0.2065` → IC=-0.225 (n=38)
  - _Por qué funciona_: flow macro débil → el mercado no ha procesado aún la presión; lag explotable
  - _Acción_: SKIP cuando `delta_ratio_macro` |x|≤ 0.2065
  - _Potencial_: sin este filtro IC_bueno=-0.075 (n=38)

### UPDOWN_OU_5M#ETH#5min
- **FILTRO** `delta_ratio_macro` |x|≤ `0.1667` → IC=-0.167 (n=22)
  - _Por qué funciona_: flow macro débil → el mercado no ha procesado aún la presión; lag explotable
  - _Acción_: SKIP cuando `delta_ratio_macro` |x|≤ 0.1667
  - _Potencial_: sin este filtro IC_bueno=-0.074 (n=45)

- **FILTRO** `sigma_h` < `0.0053` → IC=-0.321 (n=26)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0053
  - _Potencial_: sin este filtro IC_bueno=-0.312 (n=14)

- **FILTRO** `divergencia_cvd_spot_perp` |x|> `0.2021` → IC=-0.395 (n=17)

  - _Acción_: SKIP cuando `divergencia_cvd_spot_perp` |x|> 0.2021
  - _Potencial_: sin este filtro IC_bueno=-0.125 (n=6)

- **FILTRO** `ballena_activa_n` > `38.0` → IC=-0.389 (n=16)

  - _Acción_: SKIP cuando `ballena_activa_n` > 38.0
  - _Potencial_: sin este filtro IC_bueno=-0.200 (n=8)

### UPDOWN_OU_5M#SOL#5min
- **FILTRO** `pct_spot_vs_ref` |x|> `0.1546` → IC=-0.260 (n=23)
  - _Por qué funciona_: precio spot lejos de la referencia → señal GBM sobreextiende; riesgo de reversión
  - _Acción_: SKIP cuando `pct_spot_vs_ref` |x|> 0.1546
  - _Potencial_: sin este filtro IC_bueno=-0.117 (n=45)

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

- **PATRÓN** `T_h` > `121.3774` → IC=+0.347 (n=3723)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 121.3774 (IC base=+0.327)

- **PATRÓN** `ratio` > `1.0001` → IC=+0.300 (n=1127)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` > 1.0001 (IC base=+0.327)

### WEEKLY_PRICE#BTC
- **PATRÓN** `ratio` < `0.9756` → IC=+0.190 (n=217)

  - _Acción_: Kelly boost +0.95€ cuando `ratio` < 0.9756 (IC base=+0.063)

- **PATRÓN** `T_h` > `111.9901` → IC=+0.315 (n=1404)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 111.9901 (IC base=+0.296)

- **PATRÓN** `ratio` > `1.0419` → IC=+0.450 (n=199)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` > 1.0419 (IC base=+0.296)

### WEEKLY_PRICE#ETH
- **PATRÓN** `ratio` < `0.9775` → IC=+0.361 (n=293)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` < 0.9775 (IC base=+0.185)

- **PATRÓN** `T_h` > `115.2222` → IC=+0.341 (n=1372)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 115.2222 (IC base=+0.310)

- **PATRÓN** `ratio` > `1.0204` → IC=+0.417 (n=348)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` > 1.0204 (IC base=+0.310)

### WEEKLY_PRICE#SOL
- **PATRÓN** `T_h` > `146.1118` → IC=+0.410 (n=320)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 146.1118 (IC base=+0.395)

## Estrategias nuevas sugeridas
_Derivadas de los patrones aprendidos:_

- **H-IBS-UPDOWN_GBM#15min**: dentro de BUY_YES, IBS > 0.5455 sube el IC de +0.128 a +0.202 en UPDOWN_GBM#15min (n=6474). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM#BTC#15min**: dentro de BUY_YES, IBS > 0.6986 sube el IC de +0.206 a +0.270 en UPDOWN_GBM#BTC#15min (n=975). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM#ETH#15min**: dentro de BUY_YES, IBS > 0.4733 sube el IC de +0.130 a +0.217 en UPDOWN_GBM#ETH#15min (n=1253). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM#XRP#15min**: dentro de BUY_YES, IBS > 0.6923 sube el IC de +0.131 a +0.225 en UPDOWN_GBM#XRP#15min (n=1195). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO**: dentro de BUY_YES, IBS > 0.6306 sube el IC de -0.090 a +0.276 en UPDOWN_GBM_15M_TARDIO (n=1415). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO**: dentro de BUY_NO, IBS < 0.3803 sube el IC de +0.004 a +0.284 en UPDOWN_GBM_15M_TARDIO (n=6713). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#BTC#15min**: dentro de BUY_YES, IBS > 0.8095 sube el IC de +0.065 a +0.323 en UPDOWN_GBM_15M_TARDIO#BTC#15min (n=466). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#BTC#15min**: dentro de BUY_NO, IBS < 0.6353 sube el IC de -0.178 a +0.285 en UPDOWN_GBM_15M_TARDIO#BTC#15min (n=91). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#ETH#15min**: dentro de BUY_YES, IBS > 0.563 sube el IC de +0.149 a +0.241 en UPDOWN_GBM_15M_TARDIO#ETH#15min (n=709). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#ETH#15min**: dentro de BUY_NO, IBS < 0.3991 sube el IC de +0.238 a +0.267 en UPDOWN_GBM_15M_TARDIO#ETH#15min (n=2690). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#SOL#15min**: dentro de BUY_YES, IBS > 0.9231 sube el IC de -0.210 a +0.380 en UPDOWN_GBM_15M_TARDIO#SOL#15min (n=23). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#SOL#15min**: dentro de BUY_NO, IBS < 0.3793 sube el IC de -0.023 a +0.301 en UPDOWN_GBM_15M_TARDIO#SOL#15min (n=1098). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#XRP#15min**: dentro de BUY_YES, IBS > 0.5856 sube el IC de -0.220 a +0.326 en UPDOWN_GBM_15M_TARDIO#XRP#15min (n=21). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#XRP#15min**: dentro de BUY_NO, IBS < 0.3333 sube el IC de -0.006 a +0.296 en UPDOWN_GBM_15M_TARDIO#XRP#15min (n=1497). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_ETH_15M_HORA7**: dentro de BUY_YES, IBS > 0.8357 sube el IC de +0.111 a +0.324 en UPDOWN_GBM_ETH_15M_HORA7 (n=32). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_ETH_15M_HORA7#ETH#15min**: dentro de BUY_YES, IBS > 0.8357 sube el IC de +0.111 a +0.324 en UPDOWN_GBM_ETH_15M_HORA7#ETH#15min (n=32). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_IBS_ALTO**: dentro de BUY_YES, IBS > 0.8348 sube el IC de +0.284 a +0.309 en UPDOWN_GBM_IBS_ALTO (n=1608). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_IBS_ALTO#BTC#15min**: dentro de BUY_YES, IBS > 0.8535 sube el IC de +0.276 a +0.304 en UPDOWN_GBM_IBS_ALTO#BTC#15min (n=758). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_IBS_ALTO#ETH#15min**: dentro de BUY_YES, IBS > 0.8441 sube el IC de +0.293 a +0.319 en UPDOWN_GBM_IBS_ALTO#ETH#15min (n=761). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD**: dentro de BUY_YES, IBS > 0.7853 sube el IC de +0.360 a +0.389 en UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD (n=891). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min**: dentro de BUY_YES, IBS > 0.8019 sube el IC de +0.358 a +0.378 en UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min (n=432). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min**: dentro de BUY_YES, IBS > 0.7572 sube el IC de +0.362 a +0.398 en UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min (n=460). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.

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
| ✅ FAVORITO_CONFIRMADO | 234031 | +0.112 | -9453.19€ | 0 | 6 |
| ✅ FAVORITO_CONFIRMADO#15min | 24746 | +0.175 | -862.74€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#240min | 1104 | +0.030 | -83.42€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#5min | 194917 | +0.105 | -8050.25€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#60min | 13264 | +0.095 | -456.77€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BNB | 32301 | +0.100 | -2387.86€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO#BNB#15min | 92 | -0.202 | +7.23€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO#BNB#240min | 15 | -0.243 | -11.78€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BNB#5min | 32169 | +0.101 | -2405.77€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BNB#60min | 25 | +0.130 | +22.46€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC | 43542 | +0.120 | -794.81€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC#15min | 5896 | +0.171 | -288.60€ | 0 | 9 |
| ✅ FAVORITO_CONFIRMADO#BTC#240min | 42 | -0.114 | -22.23€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC#5min | 32262 | +0.118 | -295.00€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC#60min | 5342 | +0.082 | -188.99€ | 1 | 2 |
| ✅ FAVORITO_CONFIRMADO#DOGE | 32380 | +0.100 | -2120.56€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#DOGE#15min | 127 | -0.105 | +21.00€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO#DOGE#240min | 15 | -0.243 | -11.19€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#DOGE#5min | 32208 | +0.101 | -2144.58€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#DOGE#60min | 30 | -0.031 | +14.21€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH | 50011 | +0.122 | -1083.52€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH#15min | 12240 | +0.176 | -356.60€ | 1 | 6 |
| ✅ FAVORITO_CONFIRMADO#ETH#240min | 12 | -0.129 | -8.57€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH#5min | 32802 | +0.105 | -609.52€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH#60min | 4957 | +0.101 | -108.83€ | 0 | 6 |
| ✅ FAVORITO_CONFIRMADO#SOL | 43487 | +0.111 | -1730.05€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#SOL#15min | 6289 | +0.195 | -269.69€ | 0 | 7 |
| ✅ FAVORITO_CONFIRMADO#SOL#240min | 1007 | +0.052 | -29.46€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#SOL#5min | 33285 | +0.096 | -1231.28€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#SOL#60min | 2906 | +0.111 | -199.63€ | 1 | 4 |
| ✅ FAVORITO_CONFIRMADO#XRP | 32310 | +0.107 | -1336.39€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#XRP#15min | 102 | -0.125 | +23.90€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#XRP#240min | 13 | -0.022 | -0.19€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#XRP#5min | 32191 | +0.108 | -1364.11€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION | 38150 | +0.185 | -3074.77€ | 1 | 5 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#15min | 38150 | +0.185 | -3074.77€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BNB | 8676 | +0.153 | -1143.40€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BNB#15min | 8676 | +0.153 | -1143.40€ | 0 | 2 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BTC | 5931 | +0.192 | -281.39€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BTC#15min | 5931 | +0.192 | -281.39€ | 2 | 3 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#DOGE | 8435 | +0.169 | -812.45€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#DOGE#15min | 8435 | +0.169 | -812.45€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#ETH | 6777 | +0.251 | -237.08€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#ETH#15min | 6777 | +0.251 | -237.08€ | 0 | 4 |
| 🚫 FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#SOL | 79 | -0.204 | +13.76€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#SOL#15min | 79 | -0.204 | +13.76€ | 3 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#XRP | 8252 | +0.180 | -614.21€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#XRP#15min | 8252 | +0.180 | -614.21€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO | 1447 | +0.425 | -55.91€ | 0 | 5 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#15min | 1447 | +0.425 | -55.91€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#BTC | 623 | +0.439 | -5.65€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#BTC#15min | 623 | +0.439 | -5.65€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#DOGE | 5 | +0.089 | +0.24€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#DOGE#15min | 5 | +0.089 | +0.24€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#ETH | 528 | +0.421 | -23.69€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#ETH#15min | 528 | +0.421 | -23.69€ | 0 | 5 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#SOL | 282 | +0.401 | -22.70€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#SOL#15min | 282 | +0.401 | -22.70€ | 0 | 2 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#XRP | 5 | +0.018 | -2.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#XRP#15min | 5 | +0.018 | -2.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION | 135408 | +0.198 | -10024.27€ | 2 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#5min | 135408 | +0.198 | -10024.27€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB | 23557 | +0.172 | -2905.09€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB#5min | 23557 | +0.172 | -2905.09€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BTC | 21817 | +0.223 | -716.49€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BTC#5min | 21817 | +0.223 | -716.49€ | 0 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#DOGE | 23175 | +0.180 | -2436.69€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#DOGE#5min | 23175 | +0.180 | -2436.69€ | 0 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#ETH | 22019 | +0.217 | -866.06€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#ETH#5min | 22019 | +0.217 | -866.06€ | 1 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#SOL | 22315 | +0.205 | -1303.14€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#SOL#5min | 22315 | +0.205 | -1303.14€ | 2 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#XRP | 22525 | +0.196 | -1796.81€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#XRP#5min | 22525 | +0.196 | -1796.81€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA | 52794 | +0.118 | +647.66€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#5min | 52794 | +0.118 | +647.66€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#DOGE | 26280 | +0.119 | +416.49€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#DOGE#5min | 26280 | +0.119 | +416.49€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#XRP | 26514 | +0.117 | +231.17€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#XRP#5min | 26514 | +0.117 | +231.17€ | 0 | 3 |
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
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0 | 2158 | +0.060 | -124.65€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#240min | 725 | +0.046 | -64.18€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#60min | 1433 | +0.067 | -60.47€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#BTC | 82 | +0.107 | +3.65€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#BTC#240min | 82 | +0.107 | +3.65€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#ETH | 1724 | +0.065 | -79.47€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#ETH#240min | 291 | +0.053 | -19.00€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#ETH#60min | 1433 | +0.067 | -60.47€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#SOL | 352 | +0.025 | -48.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#SOL#240min | 352 | +0.025 | -48.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0 | 108719 | +0.101 | -2175.81€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#15min | 8852 | +0.097 | +213.14€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#5min | 99867 | +0.101 | -2388.95€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#BTC | 59291 | +0.105 | -458.41€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#BTC#15min | 8852 | +0.097 | +213.14€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#BTC#5min | 50439 | +0.106 | -671.55€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#ETH | 23541 | +0.111 | -43.51€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#ETH#5min | 23541 | +0.111 | -43.51€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#SOL | 25887 | +0.083 | -1673.89€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#SOL#5min | 25887 | +0.083 | -1673.89€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION | 1027 | +0.147 | -102.98€ | 1 | 4 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#15min | 1027 | +0.147 | -102.98€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#SOL | 1027 | +0.147 | -102.98€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#SOL#15min | 1027 | +0.147 | -102.98€ | 1 | 4 |
| ✅ GBM_LATE_15M | 73950 | +0.104 | +41792.77€ | 0 | 18 |
| ✅ GBM_LATE_15M#15min | 73950 | +0.104 | +41792.77€ | 0 | 0 |
| ✅ GBM_LATE_15M#BNB | 12369 | +0.223 | +10534.69€ | 0 | 0 |
| ✅ GBM_LATE_15M#BNB#15min | 12369 | +0.223 | +10534.69€ | 0 | 21 |
| ✅ GBM_LATE_15M#BTC | 11597 | +0.177 | +9383.81€ | 0 | 0 |
| ✅ GBM_LATE_15M#BTC#15min | 11597 | +0.177 | +9383.81€ | 0 | 21 |
| ✅ GBM_LATE_15M#DOGE | 13256 | +0.206 | +10423.40€ | 0 | 0 |
| ✅ GBM_LATE_15M#DOGE#15min | 13256 | +0.206 | +10423.40€ | 0 | 20 |
| ✅ GBM_LATE_15M#ETH | 9729 | +0.068 | +3510.50€ | 0 | 0 |
| ✅ GBM_LATE_15M#ETH#15min | 9729 | +0.068 | +3510.50€ | 1 | 18 |
| ✅ GBM_LATE_15M#SOL | 10221 | -0.022 | +2672.72€ | 0 | 0 |
| ✅ GBM_LATE_15M#SOL#15min | 10221 | -0.022 | +2672.72€ | 3 | 13 |
| ✅ GBM_LATE_15M#XRP | 16778 | -0.019 | +5267.64€ | 0 | 0 |
| ✅ GBM_LATE_15M#XRP#15min | 16778 | -0.019 | +5267.64€ | 2 | 10 |
| ✅ GBM_LATE_15M_ESPACIO_ATR | 79104 | +0.089 | +46484.67€ | 0 | 15 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#15min | 79104 | +0.089 | +46484.67€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BNB | 15407 | -0.002 | +8016.53€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BNB#15min | 15407 | -0.002 | +8016.53€ | 3 | 8 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BTC | 16904 | +0.009 | +4726.80€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BTC#15min | 16904 | +0.009 | +4726.80€ | 0 | 14 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#DOGE | 10511 | +0.295 | +12014.10€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#DOGE#15min | 10511 | +0.295 | +12014.10€ | 0 | 22 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#ETH | 15230 | +0.022 | +4981.08€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#ETH#15min | 15230 | +0.022 | +4981.08€ | 0 | 17 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#SOL | 11970 | +0.054 | +5723.87€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#SOL#15min | 11970 | +0.054 | +5723.87€ | 3 | 13 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#XRP | 9082 | +0.312 | +11022.29€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#XRP#15min | 9082 | +0.312 | +11022.29€ | 0 | 21 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE | 58174 | +0.180 | +48806.84€ | 0 | 20 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#15min | 58174 | +0.180 | +48806.84€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BNB | 8849 | +0.239 | +8187.45€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BNB#15min | 8849 | +0.239 | +8187.45€ | 0 | 21 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BTC | 9334 | +0.143 | +7181.91€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BTC#15min | 9334 | +0.143 | +7181.91€ | 0 | 22 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#DOGE | 9346 | +0.224 | +8091.26€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#DOGE#15min | 9346 | +0.224 | +8091.26€ | 0 | 17 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#ETH | 9943 | +0.133 | +7961.89€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#ETH#15min | 9943 | +0.133 | +7961.89€ | 0 | 23 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#SOL | 10950 | +0.125 | +8668.25€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#SOL#15min | 10950 | +0.125 | +8668.25€ | 0 | 22 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#XRP | 9752 | +0.230 | +8716.09€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#XRP#15min | 9752 | +0.230 | +8716.09€ | 0 | 25 |
| ✅ GBM_LATE_15M_PYCONFIRMADO | 16293 | +0.126 | +8388.55€ | 0 | 14 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#15min | 16293 | +0.126 | +8388.55€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BNB | 707 | +0.162 | +462.41€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BNB#15min | 707 | +0.162 | +462.41€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BTC | 4412 | +0.129 | +2364.59€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BTC#15min | 4412 | +0.129 | +2364.59€ | 0 | 15 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#DOGE | 672 | +0.147 | +356.71€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#DOGE#15min | 672 | +0.147 | +356.71€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#ETH | 4596 | +0.124 | +2362.48€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#ETH#15min | 4596 | +0.124 | +2362.48€ | 0 | 16 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#SOL | 4364 | +0.103 | +1868.86€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#SOL#15min | 4364 | +0.103 | +1868.86€ | 0 | 14 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#XRP | 1542 | +0.167 | +973.50€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#XRP#15min | 1542 | +0.167 | +973.50€ | 0 | 22 |
| ✅ GBM_LATE_15M_TARDIO | 74562 | +0.190 | +62519.49€ | 0 | 18 |
| ✅ GBM_LATE_15M_TARDIO#15min | 74562 | +0.190 | +62519.49€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#BNB | 11819 | +0.248 | +11307.99€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#BNB#15min | 11819 | +0.248 | +11307.99€ | 0 | 20 |
| ✅ GBM_LATE_15M_TARDIO#BTC | 11960 | +0.144 | +8818.08€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#BTC#15min | 11960 | +0.144 | +8818.08€ | 0 | 25 |
| ✅ GBM_LATE_15M_TARDIO#DOGE | 12622 | +0.233 | +11312.67€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#DOGE#15min | 12622 | +0.233 | +11312.67€ | 0 | 20 |
| ✅ GBM_LATE_15M_TARDIO#ETH | 12405 | +0.146 | +9484.30€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#ETH#15min | 12405 | +0.146 | +9484.30€ | 0 | 24 |
| ✅ GBM_LATE_15M_TARDIO#SOL | 13119 | +0.133 | +9871.22€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#SOL#15min | 13119 | +0.133 | +9871.22€ | 0 | 20 |
| ✅ GBM_LATE_15M_TARDIO#XRP | 12637 | +0.240 | +11725.23€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#XRP#15min | 12637 | +0.240 | +11725.23€ | 0 | 22 |
| ✅ GBM_LATE_5M | 18560 | +0.221 | +15752.28€ | 0 | 26 |
| ✅ GBM_LATE_5M#5min | 18560 | +0.221 | +15752.28€ | 0 | 0 |
| ✅ GBM_LATE_5M#BNB | 1971 | +0.254 | +1924.00€ | 0 | 0 |
| ✅ GBM_LATE_5M#BNB#5min | 1971 | +0.254 | +1924.00€ | 0 | 0 |
| ✅ GBM_LATE_5M#BTC | 3495 | +0.211 | +2997.95€ | 0 | 0 |
| ✅ GBM_LATE_5M#BTC#5min | 3495 | +0.211 | +2997.95€ | 0 | 24 |
| ✅ GBM_LATE_5M#DOGE | 2173 | +0.217 | +1800.24€ | 0 | 0 |
| ✅ GBM_LATE_5M#DOGE#5min | 2173 | +0.217 | +1800.24€ | 0 | 20 |
| ✅ GBM_LATE_5M#ETH | 5283 | +0.211 | +4155.28€ | 0 | 0 |
| ✅ GBM_LATE_5M#ETH#5min | 5283 | +0.211 | +4155.28€ | 0 | 26 |
| ✅ GBM_LATE_5M#SOL | 3359 | +0.234 | +3025.44€ | 0 | 0 |
| ✅ GBM_LATE_5M#SOL#5min | 3359 | +0.234 | +3025.44€ | 0 | 26 |
| ✅ GBM_LATE_5M#XRP | 2279 | +0.215 | +1849.37€ | 0 | 0 |
| ✅ GBM_LATE_5M#XRP#5min | 2279 | +0.215 | +1849.37€ | 0 | 0 |
| ✅ GBM_LATE_60M | 8339 | +0.109 | +3721.66€ | 0 | 16 |
| ✅ GBM_LATE_60M#60min | 8339 | +0.109 | +3721.66€ | 0 | 0 |
| ✅ GBM_LATE_60M#BNB | 479 | +0.302 | +573.78€ | 0 | 0 |
| ✅ GBM_LATE_60M#BNB#60min | 479 | +0.302 | +573.78€ | 0 | 0 |
| ✅ GBM_LATE_60M#BTC | 2308 | +0.065 | +725.74€ | 0 | 0 |
| ✅ GBM_LATE_60M#BTC#60min | 2308 | +0.065 | +725.74€ | 1 | 5 |
| ✅ GBM_LATE_60M#DOGE | 478 | +0.308 | +576.84€ | 0 | 0 |
| ✅ GBM_LATE_60M#DOGE#60min | 478 | +0.308 | +576.84€ | 0 | 0 |
| ✅ GBM_LATE_60M#ETH | 2181 | +0.064 | +726.47€ | 0 | 0 |
| ✅ GBM_LATE_60M#ETH#60min | 2181 | +0.064 | +726.47€ | 0 | 7 |
| ✅ GBM_LATE_60M#SOL | 2408 | +0.073 | +555.08€ | 0 | 0 |
| ✅ GBM_LATE_60M#SOL#60min | 2408 | +0.073 | +555.08€ | 0 | 12 |
| ✅ GBM_LATE_60M#XRP | 485 | +0.305 | +563.74€ | 0 | 0 |
| ✅ GBM_LATE_60M#XRP#60min | 485 | +0.305 | +563.74€ | 0 | 26 |
| 🚫 GBM_LATE_60M_FADE | 870 | -0.241 | -28.66€ | 7 | 0 |
| 🚫 GBM_LATE_60M_FADE#60min | 870 | -0.241 | -28.66€ | 0 | 0 |
| ✅ GBM_LATE_60M_FADE#BNB | 13 | +0.022 | +5.13€ | 0 | 0 |
| ✅ GBM_LATE_60M_FADE#BNB#60min | 13 | +0.022 | +5.13€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#BTC | 314 | -0.250 | -15.17€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#BTC#60min | 314 | -0.250 | -15.17€ | 5 | 0 |
| ✅ GBM_LATE_60M_FADE#DOGE | 13 | -0.108 | +0.16€ | 0 | 0 |
| ✅ GBM_LATE_60M_FADE#DOGE#60min | 13 | -0.108 | +0.16€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#ETH | 286 | -0.240 | -7.32€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#ETH#60min | 286 | -0.240 | -7.32€ | 8 | 0 |
| 🚫 GBM_LATE_60M_FADE#SOL | 240 | -0.244 | -10.47€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#SOL#60min | 240 | -0.244 | -10.47€ | 4 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO | 3055 | +0.098 | +866.64€ | 0 | 11 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#60min | 3055 | +0.098 | +866.64€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#BNB | 6 | +0.037 | +0.36€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#BNB#60min | 6 | +0.037 | +0.36€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#BTC | 1025 | +0.070 | +290.38€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#BTC#60min | 1025 | +0.070 | +290.38€ | 1 | 3 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#DOGE | 80 | +0.207 | +50.78€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#DOGE#60min | 80 | +0.207 | +50.78€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#ETH | 846 | +0.054 | +158.71€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#ETH#60min | 846 | +0.054 | +158.71€ | 1 | 14 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#SOL | 760 | +0.161 | +254.56€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#SOL#60min | 760 | +0.161 | +254.56€ | 2 | 11 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#XRP | 338 | +0.121 | +111.85€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#XRP#60min | 338 | +0.121 | +111.85€ | 0 | 0 |
| ✅ LATE_WINDOW_5MIN | 635 | +0.286 | +726.40€ | 1 | 9 |
| ✅ LATE_WINDOW_5MIN#5min | 635 | +0.286 | +726.40€ | 0 | 0 |
| ✅ LATE_WINDOW_5MIN#BTC | 635 | +0.286 | +726.40€ | 0 | 0 |
| ✅ LATE_WINDOW_5MIN#BTC#5min | 635 | +0.286 | +726.40€ | 1 | 9 |
| ✅ LEADLAG_BTC_XRP_15M | 5707 | +0.096 | +1223.45€ | 0 | 0 |
| ✅ LEADLAG_BTC_XRP_15M#15min | 5707 | +0.096 | +1223.45€ | 0 | 0 |
| ✅ LEADLAG_BTC_XRP_15M#XRP | 5707 | +0.096 | +1223.45€ | 0 | 0 |
| ✅ LEADLAG_BTC_XRP_15M#XRP#15min | 5707 | +0.096 | +1223.45€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M | 2697 | +0.030 | +175.85€ | 3 | 0 |
| ✅ LIQUIDACIONES_15M#15min | 2697 | +0.030 | +175.85€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#BNB | 375 | +0.081 | +58.55€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#BNB#15min | 375 | +0.081 | +58.55€ | 0 | 1 |
| ✅ LIQUIDACIONES_15M#BTC | 454 | -0.015 | +9.79€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#BTC#15min | 454 | -0.015 | +9.79€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#DOGE | 325 | +0.063 | +41.89€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#DOGE#15min | 325 | +0.063 | +41.89€ | 1 | 1 |
| ✅ LIQUIDACIONES_15M#ETH | 547 | +0.043 | +47.66€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#ETH#15min | 547 | +0.043 | +47.66€ | 2 | 2 |
| ✅ LIQUIDACIONES_15M#SOL | 378 | -0.018 | +2.31€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#SOL#15min | 378 | -0.018 | +2.31€ | 2 | 0 |
| ✅ LIQUIDACIONES_15M#XRP | 618 | +0.034 | +15.65€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#XRP#15min | 618 | +0.034 | +15.65€ | 3 | 0 |
| ✅ LIQUIDACIONES_5M | 5108 | +0.021 | +253.76€ | 3 | 0 |
| ✅ LIQUIDACIONES_5M#5min | 5108 | +0.021 | +253.76€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BNB | 244 | +0.000 | -6.65€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BNB#5min | 244 | +0.000 | -6.65€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BTC | 1037 | +0.026 | +78.31€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BTC#5min | 1037 | +0.026 | +78.31€ | 3 | 1 |
| ✅ LIQUIDACIONES_5M#DOGE | 458 | +0.059 | +101.78€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#DOGE#5min | 458 | +0.059 | +101.78€ | 0 | 5 |
| ✅ LIQUIDACIONES_5M#ETH | 1897 | +0.025 | +45.35€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#ETH#5min | 1897 | +0.025 | +45.35€ | 5 | 0 |
| ✅ LIQUIDACIONES_5M#SOL | 843 | +0.009 | +1.74€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#SOL#5min | 843 | +0.009 | +1.74€ | 2 | 0 |
| ✅ LIQUIDACIONES_5M#XRP | 629 | -0.001 | +33.23€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#XRP#5min | 629 | -0.001 | +33.23€ | 2 | 1 |
| ✅ LIQUIDACIONES_60M | 3231 | -0.034 | -5.12€ | 4 | 0 |
| ✅ LIQUIDACIONES_60M#60min | 3231 | -0.034 | -5.12€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#BNB | 7 | +0.019 | +0.53€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#BNB#60min | 7 | +0.019 | +0.53€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#BTC | 944 | -0.037 | -18.86€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#BTC#60min | 944 | -0.037 | -18.86€ | 5 | 0 |
| ✅ LIQUIDACIONES_60M#DOGE | 6 | +0.037 | +1.02€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#DOGE#60min | 6 | +0.037 | +1.02€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#ETH | 1179 | -0.014 | +25.96€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#ETH#60min | 1179 | -0.014 | +25.96€ | 1 | 0 |
| ✅ LIQUIDACIONES_60M#SOL | 1061 | -0.058 | -14.15€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#SOL#60min | 1061 | -0.058 | -14.15€ | 3 | 0 |
| ✅ LIQUIDACIONES_60M#XRP | 34 | +0.028 | +0.37€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#XRP#60min | 34 | +0.028 | +0.37€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0 | 27029 | -0.033 | -340.82€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#15min | 13052 | -0.031 | -101.68€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#5min | 13977 | -0.034 | -239.14€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BNB | 937 | -0.059 | -62.79€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BNB#15min | 476 | -0.042 | -8.13€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BNB#5min | 461 | -0.077 | -54.66€ | 4 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BTC | 7576 | -0.024 | -10.87€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BTC#15min | 3538 | -0.022 | +10.31€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BTC#5min | 4038 | -0.026 | -21.18€ | 1 | 1 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#DOGE | 2392 | -0.030 | -9.96€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#DOGE#15min | 1242 | -0.028 | +1.59€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#DOGE#5min | 1150 | -0.033 | -11.55€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#ETH | 6205 | -0.031 | -78.01€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#ETH#15min | 2984 | -0.028 | -19.37€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#ETH#5min | 3221 | -0.034 | -58.64€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#SOL | 5083 | -0.028 | +3.58€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#SOL#15min | 2487 | -0.030 | -1.75€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#SOL#5min | 2596 | -0.027 | +5.34€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#XRP | 4836 | -0.047 | -182.78€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#XRP#15min | 2325 | -0.048 | -84.33€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#XRP#5min | 2511 | -0.047 | -98.45€ | 1 | 0 |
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
| ✅ MOMENTUM_IBS_15M_BALLENA#BTC#15min | 11747 | -0.038 | -164.72€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#DOGE | 14267 | +0.026 | +1578.46€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#DOGE#15min | 14267 | +0.026 | +1578.46€ | 1 | 3 |
| ✅ MOMENTUM_IBS_15M_BALLENA#ETH | 11665 | -0.054 | -321.09€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#ETH#15min | 11665 | -0.054 | -321.09€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#SOL | 13237 | -0.004 | +377.63€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#SOL#15min | 13237 | -0.004 | +377.63€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#XRP | 14511 | +0.020 | +702.42€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#XRP#15min | 14511 | +0.020 | +702.42€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE | 8108 | -0.048 | -89.46€ | 4 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#15min | 8108 | -0.048 | -89.46€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BNB | 1272 | -0.002 | -14.14€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BNB#15min | 1272 | -0.002 | -14.14€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BTC | 2386 | -0.051 | -8.87€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BTC#15min | 2386 | -0.051 | -8.87€ | 3 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#DOGE | 115 | -0.030 | -1.45€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#DOGE#15min | 115 | -0.030 | -1.45€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#ETH | 843 | -0.112 | -30.15€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#ETH#15min | 843 | -0.112 | -30.15€ | 5 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#SOL | 2481 | -0.059 | -0.48€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#SOL#15min | 2481 | -0.059 | -0.48€ | 4 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#XRP | 1011 | -0.021 | -34.37€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#XRP#15min | 1011 | -0.021 | -34.37€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M | 5375 | +0.003 | -6.64€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#5min | 5375 | +0.003 | -6.64€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#BNB | 143 | -0.017 | +1.57€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#BNB#5min | 143 | -0.017 | +1.57€ | 1 | 1 |
| ✅ MOMENTUM_IBS_5M#BTC | 1015 | -0.011 | -22.92€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#BTC#5min | 1015 | -0.011 | -22.92€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#DOGE | 141 | -0.011 | -3.36€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#DOGE#5min | 141 | -0.011 | -3.36€ | 2 | 0 |
| ✅ MOMENTUM_IBS_5M#ETH | 1329 | +0.007 | +7.91€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#ETH#5min | 1329 | +0.007 | +7.91€ | 1 | 0 |
| ✅ MOMENTUM_IBS_5M#SOL | 1392 | +0.006 | -0.70€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#SOL#5min | 1392 | +0.006 | -0.70€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#XRP | 1355 | +0.011 | +10.85€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#XRP#5min | 1355 | +0.011 | +10.85€ | 1 | 0 |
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
| ✅ MOMENTUM_IBS_5M_FADE | 9880 | -0.035 | -175.63€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#5min | 9880 | -0.035 | -175.63€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BNB | 1022 | -0.016 | -17.10€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BNB#5min | 1022 | -0.016 | -17.10€ | 1 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BTC | 2430 | -0.048 | -33.21€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BTC#5min | 2430 | -0.048 | -33.21€ | 2 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#DOGE | 1062 | -0.026 | -36.24€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#DOGE#5min | 1062 | -0.026 | -36.24€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#ETH | 2739 | -0.022 | -26.19€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#ETH#5min | 2739 | -0.022 | -26.19€ | 1 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#SOL | 1386 | -0.062 | -27.71€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#SOL#5min | 1386 | -0.062 | -27.71€ | 5 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#XRP | 1241 | -0.033 | -35.18€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#XRP#5min | 1241 | -0.033 | -35.18€ | 0 | 0 |
| ✅ ORDER_FLOW_5M | 2587 | +0.118 | +1028.44€ | 0 | 4 |
| ✅ ORDER_FLOW_5M#5min | 2451 | +0.122 | +1015.84€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#BNB | 563 | +0.134 | +276.63€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#BNB#5min | 563 | +0.134 | +276.63€ | 0 | 5 |
| ✅ ORDER_FLOW_5M#DOGE | 510 | +0.121 | +188.36€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#DOGE#5min | 510 | +0.121 | +188.36€ | 0 | 3 |
| ✅ ORDER_FLOW_5M#ETH | 439 | +0.126 | +200.77€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#ETH#5min | 439 | +0.126 | +200.77€ | 0 | 4 |
| ✅ ORDER_FLOW_5M#SOL | 416 | +0.139 | +212.17€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#SOL#5min | 416 | +0.139 | +212.17€ | 0 | 4 |
| ✅ ORDER_FLOW_5M#XRP | 523 | +0.090 | +137.90€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#XRP#5min | 523 | +0.090 | +137.90€ | 0 | 1 |
| ✅ ORDER_FLOW_5M_REACTIVO | 2836 | -0.018 | -27.03€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#5min | 2836 | -0.018 | -27.03€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#BNB | 480 | +0.000 | +15.31€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#BNB#5min | 480 | +0.000 | +15.31€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#DOGE | 504 | -0.053 | -42.52€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#DOGE#5min | 504 | -0.053 | -42.52€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#ETH | 671 | -0.033 | -33.88€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#ETH#5min | 671 | -0.033 | -33.88€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#SOL | 583 | -0.009 | -4.18€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#SOL#5min | 583 | -0.009 | -4.18€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#XRP | 598 | +0.005 | +38.25€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#XRP#5min | 598 | +0.005 | +38.25€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM | 1553 | -0.035 | +170.15€ | 0 | 1 |
| ✅ PRICE_TARGET_GBM#BTC | 714 | -0.056 | +47.35€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#BTC#atexpiry | 557 | -0.051 | +72.91€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#BTC#reach | 157 | -0.072 | -25.57€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#ETH | 550 | +0.002 | +83.69€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#ETH#atexpiry | 395 | +0.014 | +96.47€ | 1 | 2 |
| ✅ PRICE_TARGET_GBM#ETH#reach | 155 | -0.029 | -12.78€ | 1 | 0 |
| ✅ PRICE_TARGET_GBM#SOL | 289 | -0.053 | +39.11€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#SOL#atexpiry | 248 | -0.052 | +35.64€ | 1 | 0 |
| ✅ PRICE_TARGET_GBM#SOL#reach | 41 | -0.058 | +3.47€ | 2 | 0 |
| ✅ PRICE_TARGET_GBM#atexpiry | 1200 | -0.030 | +205.03€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#reach | 353 | -0.052 | -34.88€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE | 1950 | -0.185 | -21.03€ | 3 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#BTC | 783 | -0.170 | +3.55€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#BTC#atexpiry | 688 | -0.167 | +7.84€ | 2 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#BTC#reach | 95 | -0.191 | -4.29€ | 3 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#ETH | 661 | -0.195 | -27.67€ | 0 | 0 |
| 🚫 PRICE_TARGET_GBM_FADE#ETH#atexpiry | 574 | -0.201 | -30.58€ | 3 | 1 |
| ✅ PRICE_TARGET_GBM_FADE#ETH#reach | 87 | -0.152 | +2.92€ | 4 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#SOL | 506 | -0.193 | +3.09€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#SOL#atexpiry | 466 | -0.188 | +1.82€ | 3 | 0 |
| 🚫 PRICE_TARGET_GBM_FADE#SOL#reach | 40 | -0.238 | +1.27€ | 1 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#atexpiry | 1728 | -0.184 | -20.92€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#reach | 222 | -0.188 | -0.10€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER | 661 | +0.367 | +557.96€ | 0 | 14 |
| ✅ RESOLUTION_SNIPER#BTC | 159 | +0.196 | +126.34€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER#BTC#sniper | 159 | +0.196 | +126.34€ | 0 | 8 |
| ✅ RESOLUTION_SNIPER#ETH | 153 | +0.352 | +101.73€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER#ETH#sniper | 153 | +0.352 | +101.73€ | 0 | 10 |
| ✅ RESOLUTION_SNIPER#SOL | 349 | +0.449 | +329.90€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER#SOL#sniper | 349 | +0.449 | +329.90€ | 0 | 12 |
| ✅ RESOLUTION_SNIPER#sniper | 661 | +0.367 | +557.96€ | 0 | 0 |
| 🚫 SMART_FLOW_1H | 29 | -0.274 | -13.82€ | 0 | 0 |
| ✅ SMART_FLOW_1H#BTC | 12 | -0.086 | -3.30€ | 0 | 0 |
| ✅ STREAK_FADE_15M | 1156 | +0.037 | +101.18€ | 2 | 2 |
| ✅ STREAK_FADE_15M#15min | 1156 | +0.037 | +101.18€ | 0 | 0 |
| ✅ STREAK_FADE_15M#DOGE | 369 | +0.018 | +4.80€ | 0 | 0 |
| ✅ STREAK_FADE_15M#DOGE#15min | 369 | +0.018 | +4.80€ | 0 | 0 |
| ✅ STREAK_FADE_15M#ETH | 86 | +0.045 | +7.59€ | 0 | 0 |
| ✅ STREAK_FADE_15M#ETH#15min | 86 | +0.045 | +7.59€ | 1 | 4 |
| ✅ STREAK_FADE_15M#SOL | 89 | +0.028 | +7.89€ | 0 | 0 |
| ✅ STREAK_FADE_15M#SOL#15min | 89 | +0.028 | +7.89€ | 2 | 2 |
| ✅ STREAK_FADE_15M#XRP | 612 | +0.049 | +80.90€ | 0 | 0 |
| ✅ STREAK_FADE_15M#XRP#15min | 612 | +0.049 | +80.90€ | 2 | 2 |
| ✅ STREAK_FADE_5M | 3859 | -0.023 | -149.16€ | 0 | 0 |
| ✅ STREAK_FADE_5M#5min | 3859 | -0.023 | -149.16€ | 0 | 0 |
| ✅ STREAK_FADE_5M#DOGE | 1162 | -0.026 | -44.76€ | 0 | 0 |
| ✅ STREAK_FADE_5M#DOGE#5min | 1162 | -0.026 | -44.76€ | 0 | 0 |
| ✅ STREAK_FADE_5M#ETH | 672 | -0.028 | -27.62€ | 0 | 0 |
| ✅ STREAK_FADE_5M#ETH#5min | 672 | -0.028 | -27.62€ | 1 | 0 |
| ✅ STREAK_FADE_5M#SOL | 250 | -0.044 | -18.79€ | 0 | 0 |
| ✅ STREAK_FADE_5M#SOL#5min | 250 | -0.044 | -18.79€ | 3 | 0 |
| ✅ STREAK_FADE_5M#XRP | 1775 | -0.017 | -57.99€ | 0 | 0 |
| ✅ STREAK_FADE_5M#XRP#5min | 1775 | -0.017 | -57.99€ | 1 | 0 |
| ✅ STREAK_FADE_60M | 206 | +0.014 | +1.87€ | 1 | 1 |
| ✅ STREAK_FADE_60M#60min | 206 | +0.014 | +1.87€ | 0 | 0 |
| ✅ STREAK_FADE_60M#BNB | 15 | +0.154 | +10.06€ | 0 | 0 |
| ✅ STREAK_FADE_60M#BNB#60min | 15 | +0.154 | +10.06€ | 0 | 0 |
| ✅ STREAK_FADE_60M#DOGE | 14 | +0.000 | -1.38€ | 0 | 0 |
| ✅ STREAK_FADE_60M#DOGE#60min | 14 | +0.000 | -1.38€ | 0 | 0 |
| ✅ STREAK_FADE_60M#ETH | 63 | -0.023 | -2.15€ | 0 | 0 |
| ✅ STREAK_FADE_60M#ETH#60min | 63 | -0.023 | -2.15€ | 4 | 0 |
| ✅ STREAK_FADE_60M#SOL | 102 | +0.000 | -5.71€ | 0 | 0 |
| ✅ STREAK_FADE_60M#SOL#60min | 102 | +0.000 | -5.71€ | 1 | 1 |
| ✅ STREAK_FADE_60M#XRP | 12 | +0.043 | +1.05€ | 0 | 0 |
| ✅ STREAK_FADE_60M#XRP#60min | 12 | +0.043 | +1.05€ | 0 | 0 |
| ✅ STREAK_MOM_5M | 12229 | +0.012 | +66.89€ | 0 | 0 |
| ✅ STREAK_MOM_5M#5min | 12229 | +0.012 | +66.89€ | 0 | 0 |
| ✅ STREAK_MOM_5M#DOGE | 3115 | +0.015 | +16.81€ | 0 | 0 |
| ✅ STREAK_MOM_5M#DOGE#5min | 3115 | +0.015 | +16.81€ | 0 | 0 |
| ✅ STREAK_MOM_5M#ETH | 3268 | +0.011 | +21.74€ | 0 | 0 |
| ✅ STREAK_MOM_5M#ETH#5min | 3268 | +0.011 | +21.74€ | 1 | 0 |
| ✅ STREAK_MOM_5M#SOL | 3145 | +0.009 | +3.22€ | 0 | 0 |
| ✅ STREAK_MOM_5M#SOL#5min | 3145 | +0.009 | +3.22€ | 1 | 0 |
| ✅ STREAK_MOM_5M#XRP | 2701 | +0.016 | +25.13€ | 0 | 0 |
| ✅ STREAK_MOM_5M#XRP#5min | 2701 | +0.016 | +25.13€ | 2 | 0 |
| ✅ STRUCT_NO_15M | 15406 | +0.020 | +20.69€ | 2 | 0 |
| ✅ STRUCT_NO_15M#15min | 15406 | +0.020 | +20.69€ | 0 | 0 |
| ✅ STRUCT_NO_15M#BTC | 6010 | +0.019 | -2.92€ | 0 | 0 |
| ✅ STRUCT_NO_15M#BTC#15min | 6010 | +0.019 | -2.92€ | 1 | 0 |
| ✅ STRUCT_NO_15M#ETH | 5652 | +0.024 | +26.61€ | 0 | 0 |
| ✅ STRUCT_NO_15M#ETH#15min | 5652 | +0.024 | +26.61€ | 4 | 0 |
| ✅ STRUCT_NO_15M#SOL | 3744 | +0.014 | -3.00€ | 0 | 0 |
| ✅ STRUCT_NO_15M#SOL#15min | 3744 | +0.014 | -3.00€ | 1 | 0 |
| ✅ UPDOWN_GBM | 139110 | +0.060 | +13416.83€ | 0 | 0 |
| ✅ UPDOWN_GBM#15min | 35010 | +0.079 | +6839.41€ | 0 | 10 |
| ✅ UPDOWN_GBM#240min | 3963 | -0.001 | +43.80€ | 0 | 0 |
| ✅ UPDOWN_GBM#5min | 91087 | +0.062 | +6390.28€ | 0 | 0 |
| ✅ UPDOWN_GBM#60min | 8567 | -0.002 | +152.87€ | 1 | 0 |
| ✅ UPDOWN_GBM#BNB | 12436 | +0.105 | +2391.00€ | 0 | 0 |
| ✅ UPDOWN_GBM#BNB#15min | 2515 | +0.165 | +1176.81€ | 0 | 0 |
| ✅ UPDOWN_GBM#BNB#240min | 90 | -0.011 | -2.00€ | 0 | 0 |
| ✅ UPDOWN_GBM#BNB#5min | 9831 | +0.091 | +1216.19€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC | 31901 | +0.055 | +2806.50€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#15min | 4831 | +0.077 | +1066.90€ | 0 | 11 |
| ✅ UPDOWN_GBM#BTC#240min | 1188 | +0.000 | +23.96€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#5min | 21831 | +0.065 | +1610.91€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#60min | 3877 | -0.002 | +101.94€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#daily | 174 | -0.062 | +2.79€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE | 15228 | +0.073 | +1678.17€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE#15min | 2217 | +0.158 | +960.65€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE#240min | 86 | +0.023 | -0.87€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE#5min | 12925 | +0.059 | +718.39€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH | 32833 | +0.049 | +2353.94€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#15min | 8197 | +0.071 | +1286.06€ | 0 | 9 |
| ✅ UPDOWN_GBM#ETH#240min | 1150 | +0.004 | +14.78€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#5min | 20175 | +0.051 | +1008.10€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#60min | 3149 | -0.005 | +44.65€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#daily | 162 | -0.098 | +0.36€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL | 28332 | +0.042 | +1681.76€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#15min | 9373 | +0.035 | +536.47€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#240min | 1052 | -0.011 | +9.54€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#5min | 16270 | +0.055 | +1141.64€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#60min | 1492 | +0.001 | +4.94€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#daily | 145 | -0.146 | -10.84€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP | 18378 | +0.074 | +2507.30€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP#15min | 7877 | +0.088 | +1812.52€ | 0 | 9 |
| ✅ UPDOWN_GBM#XRP#240min | 397 | +0.006 | -1.62€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP#5min | 10055 | +0.065 | +695.05€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP#60min | 49 | +0.010 | +1.35€ | 0 | 0 |
| ✅ UPDOWN_GBM#daily | 481 | -0.100 | -7.69€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD | 1188 | +0.360 | +454.18€ | 0 | 10 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#15min | 1188 | +0.360 | +454.18€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC | 575 | +0.358 | +206.40€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min | 575 | +0.358 | +206.40€ | 0 | 13 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH | 613 | +0.362 | +247.78€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min | 613 | +0.362 | +247.78€ | 0 | 14 |
| ✅ UPDOWN_GBM_15M_TARDIO | 33188 | -0.015 | +8454.27€ | 2 | 6 |
| ✅ UPDOWN_GBM_15M_TARDIO#15min | 33188 | -0.015 | +8454.27€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BNB | 2907 | -0.042 | +757.72€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BNB#15min | 2907 | -0.042 | +757.72€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BTC | 6149 | -0.115 | +386.89€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BTC#15min | 6149 | -0.115 | +386.89€ | 3 | 9 |
| ✅ UPDOWN_GBM_15M_TARDIO#DOGE | 1385 | +0.223 | +1165.74€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#DOGE#15min | 1385 | +0.223 | +1165.74€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#ETH | 4531 | +0.219 | +2879.38€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#ETH#15min | 4531 | +0.219 | +2879.38€ | 1 | 21 |
| ✅ UPDOWN_GBM_15M_TARDIO#SOL | 9230 | -0.055 | +1432.38€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#SOL#15min | 9230 | -0.055 | +1432.38€ | 4 | 6 |
| ✅ UPDOWN_GBM_15M_TARDIO#XRP | 8986 | -0.050 | +1832.16€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#XRP#15min | 8986 | -0.050 | +1832.16€ | 3 | 6 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7 | 428 | +0.070 | +54.84€ | 0 | 10 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7#15min | 428 | +0.070 | +54.84€ | 0 | 0 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7#ETH | 428 | +0.070 | +54.84€ | 0 | 0 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7#ETH#15min | 428 | +0.070 | +54.84€ | 0 | 10 |
| ✅ UPDOWN_GBM_IBS_ALTO | 2144 | +0.284 | +1850.85€ | 0 | 9 |
| ✅ UPDOWN_GBM_IBS_ALTO#15min | 2144 | +0.284 | +1850.85€ | 0 | 0 |
| ✅ UPDOWN_GBM_IBS_ALTO#BTC | 1130 | +0.276 | +898.29€ | 0 | 0 |
| ✅ UPDOWN_GBM_IBS_ALTO#BTC#15min | 1130 | +0.276 | +898.29€ | 0 | 11 |
| ✅ UPDOWN_GBM_IBS_ALTO#ETH | 1014 | +0.293 | +952.57€ | 0 | 0 |
| ✅ UPDOWN_GBM_IBS_ALTO#ETH#15min | 1014 | +0.293 | +952.57€ | 0 | 10 |
| ✅ UPDOWN_OU_5M | 943 | -0.123 | -99.18€ | 4 | 0 |
| ✅ UPDOWN_OU_5M#5min | 943 | -0.123 | -99.18€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#BNB | 313 | -0.081 | -36.53€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#BNB#5min | 313 | -0.081 | -36.53€ | 3 | 0 |
| ✅ UPDOWN_OU_5M#BTC | 306 | -0.097 | -28.03€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#BTC#5min | 306 | -0.097 | -28.03€ | 3 | 0 |
| ✅ UPDOWN_OU_5M#DOGE | 35 | -0.176 | -5.86€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#DOGE#5min | 35 | -0.176 | -5.86€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#ETH | 107 | -0.197 | -15.85€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#ETH#5min | 107 | -0.197 | -15.85€ | 4 | 0 |
| ✅ UPDOWN_OU_5M#SOL | 143 | -0.183 | -6.96€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#SOL#5min | 143 | -0.183 | -6.96€ | 6 | 0 |
| ✅ UPDOWN_OU_5M#XRP | 39 | -0.159 | -5.96€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#XRP#5min | 39 | -0.159 | -5.96€ | 0 | 0 |
| ✅ WEEKLY_PRICE | 5989 | +0.290 | +2613.40€ | 0 | 3 |
| ✅ WEEKLY_PRICE#BTC | 2367 | +0.246 | +467.41€ | 0 | 3 |
| ✅ WEEKLY_PRICE#ETH | 2311 | +0.282 | +941.02€ | 0 | 3 |
| ✅ WEEKLY_PRICE#SOL | 1311 | +0.382 | +1204.97€ | 0 | 1 |