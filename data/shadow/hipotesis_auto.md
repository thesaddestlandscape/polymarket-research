# Hipótesis automáticas — 2026-11-30 07:54 UTC
_Generado por shadow_postmortem.py sobre 1549371 resoluciones (PNL=+221642.95€)_

## Patrones causales activos

### BALLENAS_CONFIRMADAS_15M
- **FILTRO** `py_entrada` > `0.495` → IC=-0.239 (n=236)

  - _Acción_: SKIP cuando `py_entrada` > 0.495
  - _Potencial_: sin este filtro IC_bueno=+0.111 (n=746)

- **PATRÓN** `py_entrada` > `0.505` → IC=+0.194 (n=1129)

  - _Acción_: Kelly boost +0.97€ cuando `py_entrada` > 0.505 (IC base=+0.123)

- **PATRÓN** `n_total_lado` > `60.0` → IC=+0.173 (n=368)

  - _Acción_: Kelly boost +0.86€ cuando `n_total_lado` > 60.0 (IC base=+0.123)

- **PATRÓN** `banda_hit_calibrado` > `0.8178` → IC=+0.281 (n=359)

  - _Acción_: Kelly boost +1.00€ cuando `banda_hit_calibrado` > 0.8178 (IC base=+0.123)

- **PATRÓN** `banda_z` > `8.134` → IC=+0.196 (n=357)

  - _Acción_: Kelly boost +0.98€ cuando `banda_z` > 8.134 (IC base=+0.123)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.130 (n=1078)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.65€ cuando `hora_utc` > 6.0 (IC base=+0.123)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.134 (n=1157)

  - _Acción_: Kelly boost +0.67€ cuando `libro_spread` < 0.01 (IC base=+0.123)

### BALLENAS_CONFIRMADAS_15M#ETH#15min
- **FILTRO** `py_entrada` > `0.495` → IC=-0.280 (n=171)

  - _Acción_: SKIP cuando `py_entrada` > 0.495
  - _Potencial_: sin este filtro IC_bueno=+0.105 (n=576)

- **PATRÓN** `py_entrada` > `0.505` → IC=+0.192 (n=992)

  - _Acción_: Kelly boost +0.96€ cuando `py_entrada` > 0.505 (IC base=+0.125)

- **PATRÓN** `n_total_lado` > `63.0` → IC=+0.182 (n=313)

  - _Acción_: Kelly boost +0.91€ cuando `n_total_lado` > 63.0 (IC base=+0.125)

- **PATRÓN** `banda_hit_calibrado` > `0.8108` → IC=+0.264 (n=426)

  - _Acción_: Kelly boost +1.00€ cuando `banda_hit_calibrado` > 0.8108 (IC base=+0.125)

- **PATRÓN** `banda_z` > `8.257` → IC=+0.195 (n=313)

  - _Acción_: Kelly boost +0.98€ cuando `banda_z` > 8.257 (IC base=+0.125)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.133 (n=950)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.67€ cuando `hora_utc` > 6.0 (IC base=+0.125)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.125 (n=665)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.63€ cuando `hora_utc` < 12.0 (IC base=+0.125)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.130 (n=1057)

  - _Acción_: Kelly boost +0.65€ cuando `libro_spread` < 0.01 (IC base=+0.125)

- **PATRÓN** `libro_liquidez` > `5102.7321` → IC=+0.130 (n=425)

  - _Acción_: Kelly boost +0.65€ cuando `libro_liquidez` > 5102.7321 (IC base=+0.125)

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
- **FILTRO** `restante_s_al_confirmar` < `130.18` → IC=-0.217 (n=13122)

  - _Acción_: SKIP cuando `restante_s_al_confirmar` < 130.18
  - _Potencial_: sin este filtro IC_bueno=-0.040 (n=39371)

### BALLENAS_TARDIAS#BNB#5min
- **FILTRO** `restante_s_al_confirmar` < `122.97` → IC=-0.263 (n=1272)

  - _Acción_: SKIP cuando `restante_s_al_confirmar` < 122.97
  - _Potencial_: sin este filtro IC_bueno=-0.066 (n=3816)

### BALLENAS_TARDIAS#BTC#15min
- **PATRÓN** `restante_s_al_confirmar` < `643.08` → IC=+0.126 (n=2645)

  - _Acción_: Kelly boost +0.63€ cuando `restante_s_al_confirmar` < 643.08 (IC base=+0.084)

### BALLENAS_TARDIAS#DOGE#5min
- **FILTRO** `restante_s_al_confirmar` < `114.34` → IC=-0.279 (n=1281)

  - _Acción_: SKIP cuando `restante_s_al_confirmar` < 114.34
  - _Potencial_: sin este filtro IC_bueno=-0.051 (n=3848)

### BALLENAS_TARDIAS#ETH#5min
- **FILTRO** `restante_s_al_confirmar` < `115.42` → IC=-0.160 (n=3793)

  - _Acción_: SKIP cuando `restante_s_al_confirmar` < 115.42
  - _Potencial_: sin este filtro IC_bueno=+0.002 (n=11385)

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
- **PATRÓN** `py_entrada` > `0.68` → IC=+0.208 (n=32025)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.68 (IC base=+0.102)

- **PATRÓN** `libro_liquidez` > `7543.4649` → IC=+0.148 (n=2600)

  - _Acción_: Kelly boost +0.74€ cuando `libro_liquidez` > 7543.4649 (IC base=+0.102)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.128 (n=28721)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.64€ cuando `hora_utc` > 17.0 (IC base=+0.123)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.128 (n=34897)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.64€ cuando `hora_utc` < 7.0 (IC base=+0.123)

- **PATRÓN** `py_entrada` < `0.35` → IC=+0.224 (n=25852)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.35 (IC base=+0.123)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.134 (n=9177)

  - _Acción_: Kelly boost +0.67€ cuando `libro_spread` < 0.01 (IC base=+0.123)

### FAVORITO_CONFIRMADO#BTC#15min
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.180 (n=2265)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.90€ cuando `hora_utc` > 5.0 (IC base=+0.172)

- **PATRÓN** `py_entrada` > `0.755` → IC=+0.358 (n=751)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.755 (IC base=+0.172)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.175 (n=2769)

  - _Acción_: Kelly boost +0.87€ cuando `libro_spread` < 0.01 (IC base=+0.172)

- **PATRÓN** `libro_liquidez` > `16156.1391` → IC=+0.180 (n=720)

  - _Acción_: Kelly boost +0.90€ cuando `libro_liquidez` > 16156.1391 (IC base=+0.172)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.183 (n=1983)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.92€ cuando `hora_utc` > 7.0 (IC base=+0.175)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.178 (n=2220)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.89€ cuando `hora_utc` < 17.0 (IC base=+0.175)

- **PATRÓN** `py_entrada` < `0.265` → IC=+0.328 (n=764)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.265 (IC base=+0.175)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.178 (n=2839)

  - _Acción_: Kelly boost +0.89€ cuando `libro_spread` < 0.01 (IC base=+0.175)

- **PATRÓN** `libro_liquidez` > `15920.8748` → IC=+0.182 (n=734)

  - _Acción_: Kelly boost +0.91€ cuando `libro_liquidez` > 15920.8748 (IC base=+0.175)

### FAVORITO_CONFIRMADO#BTC#60min
- **FILTRO** `py_entrada` < `0.55` → IC=-0.337 (n=96)

  - _Acción_: SKIP cuando `py_entrada` < 0.55
  - _Potencial_: sin este filtro IC_bueno=+0.089 (n=2555)

- **PATRÓN** `py_entrada` > `0.615` → IC=+0.173 (n=667)

  - _Acción_: Kelly boost +0.86€ cuando `py_entrada` > 0.615 (IC base=+0.073)

- **PATRÓN** `py_entrada` < `0.45` → IC=+0.123 (n=2323)

  - _Acción_: Kelly boost +0.61€ cuando `py_entrada` < 0.45 (IC base=+0.088)

### FAVORITO_CONFIRMADO#ETH#15min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.009 (n=171)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.172 (n=5914)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.86€ cuando `hora_utc` > 6.0 (IC base=+0.169)

- **PATRÓN** `hora_utc` < `8.0` → IC=+0.177 (n=2897)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.89€ cuando `hora_utc` < 8.0 (IC base=+0.169)

- **PATRÓN** `py_entrada` > `0.78` → IC=+0.378 (n=1985)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.78 (IC base=+0.169)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.199 (n=2841)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.99€ cuando `hora_utc` > 7.0 (IC base=+0.190)

- **PATRÓN** `py_entrada` < `0.275` → IC=+0.331 (n=1035)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.275 (IC base=+0.190)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.194 (n=3296)

  - _Acción_: Kelly boost +0.97€ cuando `libro_spread` < 0.01 (IC base=+0.190)

### FAVORITO_CONFIRMADO#ETH#60min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.139 (n=511)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.70€ cuando `hora_utc` > 18.0 (IC base=+0.134)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.139 (n=1024)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.70€ cuando `hora_utc` < 11.0 (IC base=+0.134)

- **PATRÓN** `py_entrada` > `0.65` → IC=+0.241 (n=701)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.65 (IC base=+0.134)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.141 (n=1236)

  - _Acción_: Kelly boost +0.70€ cuando `libro_spread` < 0.01 (IC base=+0.134)

- **PATRÓN** `libro_liquidez` > `2030.412` → IC=+0.134 (n=1020)

  - _Acción_: Kelly boost +0.67€ cuando `libro_liquidez` > 2030.412 (IC base=+0.134)

- **PATRÓN** `libro_liquidez` > `4398.6513` → IC=+0.154 (n=157)

  - _Acción_: Kelly boost +0.77€ cuando `libro_liquidez` > 4398.6513 (IC base=+0.077)

### FAVORITO_CONFIRMADO#SOL#15min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.248 (n=1012)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.227)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.228 (n=2070)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 12.0 (IC base=+0.227)

- **PATRÓN** `py_entrada` > `0.83` → IC=+0.421 (n=1425)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.83 (IC base=+0.227)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.143 (n=1521)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.72€ cuando `hora_utc` > 7.0 (IC base=+0.142)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.152 (n=777)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.76€ cuando `hora_utc` < 7.0 (IC base=+0.142)

- **PATRÓN** `py_entrada` < `0.315` → IC=+0.295 (n=558)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.315 (IC base=+0.142)

### FAVORITO_CONFIRMADO#SOL#60min
- **FILTRO** `py_entrada` < `0.55` → IC=-0.306 (n=153)

  - _Acción_: SKIP cuando `py_entrada` < 0.55
  - _Potencial_: sin este filtro IC_bueno=+0.165 (n=509)

- **PATRÓN** `py_entrada` > `0.55` → IC=+0.165 (n=509)

  - _Acción_: Kelly boost +0.83€ cuando `py_entrada` > 0.55 (IC base=+0.056)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.143 (n=580)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.71€ cuando `hora_utc` > 17.0 (IC base=+0.125)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.135 (n=1118)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.67€ cuando `hora_utc` < 12.0 (IC base=+0.125)

- **PATRÓN** `py_entrada` < `0.325` → IC=+0.255 (n=529)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` < 0.325 (IC base=+0.125)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION
- **FILTRO** `hora_utc` > `10.0` → IC=-0.295 (n=76)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 10.0
  - _Potencial_: sin este filtro IC_bueno=-0.237 (n=158)

- **FILTRO** `libro_liquidez` < `8957.4571` → IC=-0.263 (n=175)

  - _Acción_: SKIP cuando `libro_liquidez` < 8957.4571
  - _Potencial_: sin este filtro IC_bueno=-0.238 (n=59)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.196 (n=28799)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.98€ cuando `hora_utc` > 5.0 (IC base=+0.191)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.191 (n=18219)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.96€ cuando `hora_utc` < 11.0 (IC base=+0.191)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.217 (n=9266)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.191)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.336 (n=363)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.191)

- **PATRÓN** `libro_liquidez` > `5024.6381` → IC=+0.335 (n=258)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 5024.6381 (IC base=+0.191)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BNB#15min
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.161 (n=6573)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.80€ cuando `hora_utc` > 5.0 (IC base=+0.156)

- **PATRÓN** `py_entrada` < `0.75` → IC=+0.171 (n=6551)

  - _Acción_: Kelly boost +0.86€ cuando `py_entrada` < 0.75 (IC base=+0.156)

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

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.209 (n=4119)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.204)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.205 (n=2754)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.204)

- **PATRÓN** `py_entrada` > `0.72` → IC=+0.246 (n=1922)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.72 (IC base=+0.204)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#DOGE#15min
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.179 (n=6367)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.90€ cuando `hora_utc` > 5.0 (IC base=+0.172)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.172 (n=5392)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.86€ cuando `hora_utc` < 15.0 (IC base=+0.172)

- **PATRÓN** `py_entrada` < `0.73` → IC=+0.175 (n=6496)

  - _Acción_: Kelly boost +0.87€ cuando `py_entrada` < 0.73 (IC base=+0.172)

- **PATRÓN** `py_entrada` > `0.71` → IC=+0.181 (n=5039)

  - _Acción_: Kelly boost +0.90€ cuando `py_entrada` > 0.71 (IC base=+0.172)

### FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#ETH#15min
- **PATRÓN** `hora_utc` > `6.0` → IC=+0.257 (n=5028)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.252)

- **PATRÓN** `hora_utc` < `8.0` → IC=+0.253 (n=2447)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 8.0 (IC base=+0.252)

- **PATRÓN** `py_entrada` > `0.8` → IC=+0.362 (n=1721)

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
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.187 (n=6214)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.94€ cuando `hora_utc` > 5.0 (IC base=+0.184)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.189 (n=3957)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.94€ cuando `hora_utc` < 11.0 (IC base=+0.184)

- **PATRÓN** `py_entrada` > `0.73` → IC=+0.199 (n=1996)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.73 (IC base=+0.184)

### FAVORITO_CONFIRMADO_15MIN_EXTREMO
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.429 (n=1078)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.424)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.425 (n=1072)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 17.0 (IC base=+0.424)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.437 (n=1083)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.424)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.430 (n=1137)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.424)

- **PATRÓN** `libro_liquidez` > `13981.3978` → IC=+0.452 (n=349)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 13981.3978 (IC base=+0.424)

### FAVORITO_CONFIRMADO_15MIN_EXTREMO#BTC#15min
- **PATRÓN** `hora_utc` > `5.0` → IC=+0.438 (n=469)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.438)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.442 (n=460)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 17.0 (IC base=+0.438)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.449 (n=491)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.438)

- **PATRÓN** `libro_liquidez` > `15188.1532` → IC=+0.447 (n=297)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 15188.1532 (IC base=+0.438)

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
- **PATRÓN** `hora_utc` > `7.0` → IC=+0.412 (n=179)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 7.0 (IC base=+0.400)

- **PATRÓN** `py_entrada` > `0.915` → IC=+0.417 (n=179)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.915 (IC base=+0.400)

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

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.207 (n=37573)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.199)

- **PATRÓN** `py_entrada` > `0.75` → IC=+0.237 (n=36758)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.75 (IC base=+0.199)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB#5min
- **PATRÓN** `hora_utc` > `18.0` → IC=+0.183 (n=5627)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.91€ cuando `hora_utc` > 18.0 (IC base=+0.174)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.176 (n=12077)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.88€ cuando `hora_utc` < 12.0 (IC base=+0.174)

- **PATRÓN** `py_entrada` > `0.71` → IC=+0.185 (n=17403)

  - _Acción_: Kelly boost +0.92€ cuando `py_entrada` > 0.71 (IC base=+0.174)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BTC#5min
- **PATRÓN** `hora_utc` > `6.0` → IC=+0.226 (n=15660)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.223)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.277 (n=6562)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.223)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#DOGE#5min
- **PATRÓN** `hora_utc` > `17.0` → IC=+0.191 (n=6445)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.95€ cuando `hora_utc` > 17.0 (IC base=+0.180)

- **PATRÓN** `py_entrada` > `0.72` → IC=+0.196 (n=13261)

  - _Acción_: Kelly boost +0.98€ cuando `py_entrada` > 0.72 (IC base=+0.180)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#ETH#5min
- **FILTRO** `py_entrada` < `0.855` → IC=-0.357 (n=19)

  - _Acción_: SKIP cuando `py_entrada` < 0.855
  - _Potencial_: sin este filtro IC_bueno=-0.167 (n=7)

- **PATRÓN** `hora_utc` > `18.0` → IC=+0.228 (n=5257)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.218)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.222 (n=6068)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.218)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.259 (n=6350)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.218)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#SOL#5min
- **FILTRO** `py_entrada` < `0.775` → IC=-0.206 (n=15)

  - _Acción_: SKIP cuando `py_entrada` < 0.775
  - _Potencial_: sin este filtro IC_bueno=-0.167 (n=10)

- **FILTRO** `libro_liquidez` < `3197.0694` → IC=-0.278 (n=16)

  - _Acción_: SKIP cuando `libro_liquidez` < 3197.0694
  - _Potencial_: sin este filtro IC_bueno=-0.045 (n=9)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.213 (n=6194)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.206)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.252 (n=6667)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.206)

### FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#XRP#5min
- **PATRÓN** `hora_utc` > `17.0` → IC=+0.202 (n=6264)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.196)

- **PATRÓN** `hora_utc` < `5.0` → IC=+0.198 (n=5385)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.99€ cuando `hora_utc` < 5.0 (IC base=+0.196)

- **PATRÓN** `py_entrada` > `0.74` → IC=+0.238 (n=7708)

  - _Acción_: Kelly boost +1.00€ cuando `py_entrada` > 0.74 (IC base=+0.196)

### FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA
- **PATRÓN** `py_entrada` < `0.38` → IC=+0.197 (n=13427)

  - _Acción_: Kelly boost +0.99€ cuando `py_entrada` < 0.38 (IC base=+0.117)

- **PATRÓN** `restante_min` > `4.96` → IC=+0.139 (n=14878)

  - _Acción_: Kelly boost +0.70€ cuando `restante_min` > 4.96 (IC base=+0.117)

- **PATRÓN** `lag_apertura_s` < `2.28` → IC=+0.142 (n=12604)

  - _Acción_: Kelly boost +0.71€ cuando `lag_apertura_s` < 2.28 (IC base=+0.117)

### FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#DOGE#5min
- **PATRÓN** `py_entrada` < `0.38` → IC=+0.198 (n=6508)

  - _Acción_: Kelly boost +0.99€ cuando `py_entrada` < 0.38 (IC base=+0.118)

- **PATRÓN** `restante_min` > `4.96` → IC=+0.143 (n=6769)

  - _Acción_: Kelly boost +0.72€ cuando `restante_min` > 4.96 (IC base=+0.118)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.126 (n=8388)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.63€ cuando `hora_utc` < 7.0 (IC base=+0.118)

- **PATRÓN** `lag_apertura_s` < `3.71` → IC=+0.143 (n=8262)

  - _Acción_: Kelly boost +0.71€ cuando `lag_apertura_s` < 3.71 (IC base=+0.118)

### FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#XRP#5min
- **PATRÓN** `py_entrada` < `0.38` → IC=+0.197 (n=6919)

  - _Acción_: Kelly boost +0.98€ cuando `py_entrada` < 0.38 (IC base=+0.116)

- **PATRÓN** `restante_min` > `4.95` → IC=+0.136 (n=8958)

  - _Acción_: Kelly boost +0.68€ cuando `restante_min` > 4.95 (IC base=+0.116)

- **PATRÓN** `lag_apertura_s` < `2.86` → IC=+0.136 (n=8339)

  - _Acción_: Kelly boost +0.68€ cuando `lag_apertura_s` < 2.86 (IC base=+0.116)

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
- **FILTRO** `py_entrada` > `0.73` → IC=-0.346 (n=63)

  - _Acción_: SKIP cuando `py_entrada` > 0.73
  - _Potencial_: sin este filtro IC_bueno=-0.137 (n=133)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.302 (n=225)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.255)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.272 (n=497)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.255)

- **PATRÓN** `libro_liquidez` > `1362.2836` → IC=+0.286 (n=391)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1362.2836 (IC base=+0.255)

### FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#SOL#15min
- **FILTRO** `py_entrada` > `0.73` → IC=-0.346 (n=63)

  - _Acción_: SKIP cuando `py_entrada` > 0.73
  - _Potencial_: sin este filtro IC_bueno=-0.137 (n=133)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.302 (n=225)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.255)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.272 (n=497)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.255)

- **PATRÓN** `libro_liquidez` > `1362.2836` → IC=+0.286 (n=391)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1362.2836 (IC base=+0.255)

### GBM_LATE_15M
- **PATRÓN** `drift_60min` |x|≤ `0.5101` → IC=+0.140 (n=21625)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.70€ cuando `drift_60min` |x|≤ 0.5101 (IC base=+0.124)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.128 (n=21866)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.64€ cuando `hora_utc` > 6.0 (IC base=+0.124)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.127 (n=15054)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.63€ cuando `hora_utc` < 12.0 (IC base=+0.124)

- **PATRÓN** `ibs_20min` > `0.972` → IC=+0.246 (n=7208)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.972 (IC base=+0.124)

- **PATRÓN** `dist_vwap_pct` > `0.8841` → IC=+0.288 (n=1185)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.8841 (IC base=+0.124)

- **PATRÓN** `sigma_ewma_delta_pct` > `3.459` → IC=+0.190 (n=10848)

  - _Acción_: Kelly boost +0.95€ cuando `sigma_ewma_delta_pct` > 3.459 (IC base=+0.124)

- **PATRÓN** `volumen_regimen` > `0.6895` → IC=+0.266 (n=5916)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6895 (IC base=+0.124)

- **PATRÓN** `volumen_pendiente_norm` > `0.3051` → IC=+0.255 (n=2233)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3051 (IC base=+0.124)

- **PATRÓN** `volumen_spike_ratio` > `2.7645` → IC=+0.234 (n=5233)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7645 (IC base=+0.124)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.140 (n=10295)

  - _Acción_: Kelly boost +0.70€ cuando `libro_spread` < 0.01 (IC base=+0.124)

- **PATRÓN** `libro_liquidez` > `5158.648` → IC=+0.148 (n=7207)

  - _Acción_: Kelly boost +0.74€ cuando `libro_liquidez` > 5158.648 (IC base=+0.124)

- **PATRÓN** `sigma_h` < `0.0067` → IC=+0.122 (n=13723)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.61€ cuando `sigma_h` < 0.0067 (IC base=+0.087)

- **PATRÓN** `ibs_20min` < `0.5642` → IC=+0.144 (n=27389)

  - _Acción_: Kelly boost +0.72€ cuando `ibs_20min` < 0.5642 (IC base=+0.087)

- **PATRÓN** `dist_vwap_pct` > `0.683` → IC=+0.195 (n=1859)

  - _Acción_: Kelly boost +0.97€ cuando `dist_vwap_pct` > 0.683 (IC base=+0.087)

- **PATRÓN** `dist_vwap_pct` < `0.1803` → IC=+0.194 (n=11272)

  - _Acción_: Kelly boost +0.97€ cuando `dist_vwap_pct` < 0.1803 (IC base=+0.087)

- **PATRÓN** `volumen_regimen` < `0.6896` → IC=+0.199 (n=5033)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6896 (IC base=+0.087)

- **PATRÓN** `volumen_pendiente_norm` > `0.2973` → IC=+0.233 (n=2782)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2973 (IC base=+0.087)

- **PATRÓN** `volumen_spike_ratio` > `2.6796` → IC=+0.214 (n=6475)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6796 (IC base=+0.087)

- **PATRÓN** `ballena_activa_n` < `100.0` → IC=+0.227 (n=19413)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 100.0 (IC base=+0.087)

### GBM_LATE_15M#BNB#15min
- **PATRÓN** `sigma_h` > `0.0085` → IC=+0.231 (n=3065)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0085 (IC base=+0.210)

- **PATRÓN** `drift_60min` |x|≤ `0.3057` → IC=+0.212 (n=4047)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.3057 (IC base=+0.210)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.223 (n=2241)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.210)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.212 (n=3077)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.210)

- **PATRÓN** `ibs_20min` > `0.981` → IC=+0.271 (n=2088)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.981 (IC base=+0.210)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.794` → IC=+0.288 (n=1095)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.794 (IC base=+0.210)

- **PATRÓN** `volumen_pendiente_norm` > `0.2347` → IC=+0.258 (n=801)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2347 (IC base=+0.210)

- **PATRÓN** `volumen_spike_ratio` > `1.4416` → IC=+0.212 (n=4423)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.4416 (IC base=+0.210)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.220 (n=4641)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.210)

- **PATRÓN** `libro_liquidez` > `2061.02` → IC=+0.214 (n=1533)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2061.02 (IC base=+0.210)

- **PATRÓN** `sigma_h` < `0.0083` → IC=+0.237 (n=2792)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0083 (IC base=+0.237)

- **PATRÓN** `sigma_h` > `0.0099` → IC=+0.242 (n=1901)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0099 (IC base=+0.237)

- **PATRÓN** `drift_60min` |x|≤ `0.0973` → IC=+0.269 (n=1396)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0973 (IC base=+0.237)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.239 (n=4356)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.237)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.241 (n=1926)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.237)

- **PATRÓN** `ibs_20min` < `0.0859` → IC=+0.271 (n=1397)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0859 (IC base=+0.237)

- **PATRÓN** `sigma_ewma_delta_pct` < `1.943` → IC=+0.240 (n=4297)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 1.943 (IC base=+0.237)

- **PATRÓN** `volumen_pendiente_norm` < `0.0731` → IC=+0.239 (n=3631)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0731 (IC base=+0.237)

- **PATRÓN** `volumen_pendiente_norm` > `0.2907` → IC=+0.252 (n=562)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2907 (IC base=+0.237)

- **PATRÓN** `volumen_spike_ratio` > `1.8604` → IC=+0.242 (n=2676)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8604 (IC base=+0.237)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.240 (n=4368)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.237)

### GBM_LATE_15M#BTC#15min
- **PATRÓN** `sigma_h` < `0.0038` → IC=+0.232 (n=1741)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0038 (IC base=+0.220)

- **PATRÓN** `drift_60min` |x|≤ `0.1173` → IC=+0.242 (n=1739)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1173 (IC base=+0.220)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.231 (n=4138)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.220)

- **PATRÓN** `hora_utc` < `12.0` → IC=+0.220 (n=2825)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 12.0 (IC base=+0.220)

- **PATRÓN** `ibs_20min` > `0.8838` → IC=+0.246 (n=1317)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8838 (IC base=+0.220)

- **PATRÓN** `dist_vwap_pct` > `0.206` → IC=+0.227 (n=1703)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.206 (IC base=+0.220)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.654` → IC=+0.262 (n=556)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 10.654 (IC base=+0.220)

- **PATRÓN** `volumen_regimen` > `0.6937` → IC=+0.227 (n=3529)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6937 (IC base=+0.220)

- **PATRÓN** `volumen_pendiente_norm` > `0.2781` → IC=+0.264 (n=545)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2781 (IC base=+0.220)

- **PATRÓN** `volumen_spike_ratio` > `2.4472` → IC=+0.243 (n=1302)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.4472 (IC base=+0.220)

- **PATRÓN** `sigma_h` < `0.0062` → IC=+0.158 (n=3801)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.79€ cuando `sigma_h` < 0.0062 (IC base=+0.136)

- **PATRÓN** `drift_60min` |x|≤ `0.3635` → IC=+0.145 (n=4312)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.72€ cuando `drift_60min` |x|≤ 0.3635 (IC base=+0.136)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.150 (n=1614)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.75€ cuando `hora_utc` > 17.0 (IC base=+0.136)

- **PATRÓN** `ibs_20min` < `0.708` → IC=+0.171 (n=4312)

  - _Acción_: Kelly boost +0.85€ cuando `ibs_20min` < 0.708 (IC base=+0.136)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.571` → IC=+0.141 (n=673)

  - _Acción_: Kelly boost +0.71€ cuando `sigma_ewma_delta_pct` > 10.571 (IC base=+0.136)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.954` → IC=+0.142 (n=3977)

  - _Acción_: Kelly boost +0.71€ cuando `sigma_ewma_delta_pct` < 3.954 (IC base=+0.136)

- **PATRÓN** `volumen_regimen` < `0.6243` → IC=+0.159 (n=1438)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_regimen` < 0.6243 (IC base=+0.136)

- **PATRÓN** `volumen_pendiente_norm` > `0.0983` → IC=+0.159 (n=1562)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_pendiente_norm` > 0.0983 (IC base=+0.136)

- **PATRÓN** `volumen_spike_ratio` < `2.4589` → IC=+0.142 (n=4180)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_spike_ratio` < 2.4589 (IC base=+0.136)

- **PATRÓN** `volumen_spike_ratio` > `1.7985` → IC=+0.138 (n=2787)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_spike_ratio` > 1.7985 (IC base=+0.136)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.136 (n=5586)

  - _Acción_: Kelly boost +0.68€ cuando `libro_spread` < 0.01 (IC base=+0.136)

- **PATRÓN** `ballena_activa_n` < `165.0` → IC=+0.183 (n=1375)

  - _Acción_: Kelly boost +0.92€ cuando `ballena_activa_n` < 165.0 (IC base=+0.136)

### GBM_LATE_15M#DOGE#15min
- **PATRÓN** `sigma_h` > `0.0119` → IC=+0.213 (n=2206)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0119 (IC base=+0.195)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.203 (n=5120)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.195)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.251 (n=1887)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.195)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.891` → IC=+0.280 (n=1079)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.891 (IC base=+0.195)

- **PATRÓN** `volumen_pendiente_norm` < `0.0971` → IC=+0.194 (n=4364)

  - _Acción_: Kelly boost +0.97€ cuando `volumen_pendiente_norm` < 0.0971 (IC base=+0.195)

- **PATRÓN** `volumen_pendiente_norm` > `0.3517` → IC=+0.226 (n=629)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3517 (IC base=+0.195)

- **PATRÓN** `volumen_spike_ratio` > `2.7493` → IC=+0.210 (n=2158)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7493 (IC base=+0.195)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.198 (n=5567)

  - _Acción_: Kelly boost +0.99€ cuando `libro_spread` < 0.04 (IC base=+0.195)

- **PATRÓN** `libro_liquidez` > `1891.5784` → IC=+0.201 (n=2205)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1891.5784 (IC base=+0.195)

- **PATRÓN** `sigma_h` < `0.0083` → IC=+0.227 (n=2014)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0083 (IC base=+0.220)

- **PATRÓN** `sigma_h` > `0.0075` → IC=+0.221 (n=4570)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0075 (IC base=+0.220)

- **PATRÓN** `drift_60min` |x|≤ `0.1841` → IC=+0.232 (n=2010)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1841 (IC base=+0.220)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.242 (n=1722)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.220)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.225 (n=2082)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.220)

- **PATRÓN** `ibs_20min` < `0.0556` → IC=+0.268 (n=1523)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0556 (IC base=+0.220)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.571` → IC=+0.268 (n=486)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.571 (IC base=+0.220)

- **PATRÓN** `volumen_pendiente_norm` > `0.3457` → IC=+0.252 (n=668)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3457 (IC base=+0.220)

- **PATRÓN** `volumen_spike_ratio` > `3.3091` → IC=+0.241 (n=1474)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 3.3091 (IC base=+0.220)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.224 (n=2043)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.220)

- **PATRÓN** `libro_liquidez` > `1988.6584` → IC=+0.223 (n=1522)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1988.6584 (IC base=+0.220)

### GBM_LATE_15M#ETH#15min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.169 (n=294)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.071 (n=5874)

- **PATRÓN** `sigma_h` < `0.0041` → IC=+0.140 (n=798)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.70€ cuando `sigma_h` < 0.0041 (IC base=+0.070)

- **PATRÓN** `ibs_20min` > `0.9373` → IC=+0.246 (n=797)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9373 (IC base=+0.070)

- **PATRÓN** `dist_vwap_pct` > `0.1634` → IC=+0.353 (n=550)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1634 (IC base=+0.070)

- **PATRÓN** `dist_vwap_pct` < `0.3807` → IC=+0.347 (n=943)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.3807 (IC base=+0.070)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.19` → IC=+0.218 (n=1758)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.19 (IC base=+0.070)

- **PATRÓN** `volumen_regimen` < `0.863` → IC=+0.348 (n=656)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.863 (IC base=+0.070)

- **PATRÓN** `volumen_regimen` > `1.0915` → IC=+0.362 (n=446)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0915 (IC base=+0.070)

- **PATRÓN** `volumen_pendiente_norm` < `0.1672` → IC=+0.349 (n=805)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1672 (IC base=+0.070)

- **PATRÓN** `volumen_pendiente_norm` > `0.3024` → IC=+0.359 (n=267)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3024 (IC base=+0.070)

- **PATRÓN** `volumen_spike_ratio` < `1.421` → IC=+0.367 (n=321)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.421 (IC base=+0.070)

- **PATRÓN** `volumen_spike_ratio` > `2.2934` → IC=+0.354 (n=436)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2934 (IC base=+0.070)

- **PATRÓN** `ballena_activa_n` < `144.0` → IC=+0.354 (n=975)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 144.0 (IC base=+0.070)

- **PATRÓN** `ibs_20min` < `0.0883` → IC=+0.187 (n=1543)

  - _Acción_: Kelly boost +0.93€ cuando `ibs_20min` < 0.0883 (IC base=+0.060)

- **PATRÓN** `dist_vwap_pct` > `0.3702` → IC=+0.162 (n=746)

  - _Acción_: Kelly boost +0.81€ cuando `dist_vwap_pct` > 0.3702 (IC base=+0.060)

- **PATRÓN** `volumen_regimen` < `0.8211` → IC=+0.163 (n=2019)

  - _Acción_: Kelly boost +0.81€ cuando `volumen_regimen` < 0.8211 (IC base=+0.060)

- **PATRÓN** `volumen_regimen` > `0.667` → IC=+0.155 (n=2705)

  - _Acción_: Kelly boost +0.77€ cuando `volumen_regimen` > 0.667 (IC base=+0.060)

- **PATRÓN** `volumen_pendiente_norm` > `0.2782` → IC=+0.201 (n=382)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2782 (IC base=+0.060)

- **PATRÓN** `volumen_spike_ratio` > `2.147` → IC=+0.170 (n=1324)

  - _Acción_: Kelly boost +0.85€ cuando `volumen_spike_ratio` > 2.147 (IC base=+0.060)

### GBM_LATE_15M#SOL#15min
- **FILTRO** `hora_utc` < `17.0` → IC=-0.178 (n=169)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 17.0
  - _Potencial_: sin este filtro IC_bueno=+0.060 (n=952)

- **FILTRO** `ibs_20min` > `0.1915` → IC=-0.125 (n=5761)

  - _Acción_: SKIP cuando `ibs_20min` > 0.1915
  - _Potencial_: sin este filtro IC_bueno=+0.159 (n=2844)

- **FILTRO** `sigma_ewma_delta_pct` > `8.338` → IC=-0.229 (n=934)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 8.338
  - _Potencial_: sin este filtro IC_bueno=-0.007 (n=7671)

- **PATRÓN** `ibs_20min` > `0.75` → IC=+0.180 (n=383)

  - _Acción_: Kelly boost +0.90€ cuando `ibs_20min` > 0.75 (IC base=+0.024)

- **PATRÓN** `dist_vwap_pct` > `0.9817` → IC=+0.276 (n=105)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.9817 (IC base=+0.024)

- **PATRÓN** `dist_vwap_pct` < `1.3395` → IC=+0.265 (n=394)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 1.3395 (IC base=+0.024)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.674` → IC=+0.176 (n=177)

  - _Acción_: Kelly boost +0.88€ cuando `sigma_ewma_delta_pct` > 6.674 (IC base=+0.024)

- **PATRÓN** `volumen_regimen` > `1.0024` → IC=+0.314 (n=116)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0024 (IC base=+0.024)

- **PATRÓN** `volumen_pendiente_norm` < `0.1622` → IC=+0.273 (n=381)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1622 (IC base=+0.024)

- **PATRÓN** `volumen_spike_ratio` < `1.7847` → IC=+0.279 (n=229)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.7847 (IC base=+0.024)

- **PATRÓN** `volumen_spike_ratio` > `1.5438` → IC=+0.260 (n=306)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5438 (IC base=+0.024)

- **PATRÓN** `ibs_20min` < `0.1915` → IC=+0.159 (n=2844)

  - _Acción_: Kelly boost +0.79€ cuando `ibs_20min` < 0.1915 (IC base=-0.031)

- **PATRÓN** `dist_vwap_pct` > `0.8372` → IC=+0.305 (n=167)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.8372 (IC base=-0.031)

- **PATRÓN** `dist_vwap_pct` < `0.3275` → IC=+0.292 (n=1402)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.3275 (IC base=-0.031)

- **PATRÓN** `volumen_regimen` < `0.6892` → IC=+0.309 (n=578)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6892 (IC base=-0.031)

- **PATRÓN** `volumen_pendiente_norm` > `0.0789` → IC=+0.323 (n=596)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0789 (IC base=-0.031)

- **PATRÓN** `volumen_spike_ratio` < `2.4885` → IC=+0.306 (n=1240)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.4885 (IC base=-0.031)

- **PATRÓN** `volumen_spike_ratio` > `1.5263` → IC=+0.302 (n=1108)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5263 (IC base=-0.031)

### GBM_LATE_15M#XRP#15min
- **FILTRO** `libro_spread` > `0.03` → IC=-0.178 (n=1484)

  - _Acción_: SKIP cuando `libro_spread` > 0.03
  - _Potencial_: sin este filtro IC_bueno=-0.024 (n=5156)

- **FILTRO** `ibs_20min` > `0.7188` → IC=-0.188 (n=2326)

  - _Acción_: SKIP cuando `ibs_20min` > 0.7188
  - _Potencial_: sin este filtro IC_bueno=+0.073 (n=6982)

- **PATRÓN** `ibs_20min` > `0.79` → IC=+0.147 (n=2266)

  - _Acción_: Kelly boost +0.74€ cuando `ibs_20min` > 0.79 (IC base=-0.058)

- **PATRÓN** `dist_vwap_pct` > `0.455` → IC=+0.338 (n=466)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.455 (IC base=-0.058)

- **PATRÓN** `volumen_regimen` > `0.7038` → IC=+0.316 (n=1194)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.7038 (IC base=-0.058)

- **PATRÓN** `volumen_pendiente_norm` > `0.3085` → IC=+0.320 (n=170)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3085 (IC base=-0.058)

- **PATRÓN** `volumen_spike_ratio` > `1.9033` → IC=+0.309 (n=873)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.9033 (IC base=-0.058)

- **PATRÓN** `dist_vwap_pct` > `1.1088` → IC=+0.292 (n=325)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.1088 (IC base=+0.007)

- **PATRÓN** `volumen_regimen` < `0.6346` → IC=+0.277 (n=929)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6346 (IC base=+0.007)

- **PATRÓN** `volumen_regimen` > `1.2094` → IC=+0.279 (n=928)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2094 (IC base=+0.007)

- **PATRÓN** `volumen_pendiente_norm` > `0.2414` → IC=+0.280 (n=508)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2414 (IC base=+0.007)

- **PATRÓN** `volumen_spike_ratio` > `1.8502` → IC=+0.267 (n=1768)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8502 (IC base=+0.007)

### GBM_LATE_15M_ESPACIO_ATR
- **PATRÓN** `sigma_h` > `0.0113` → IC=+0.187 (n=9494)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.93€ cuando `sigma_h` > 0.0113 (IC base=+0.088)

- **PATRÓN** `ibs_20min` > `0.8664` → IC=+0.285 (n=12891)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8664 (IC base=+0.088)

- **PATRÓN** `dist_vwap_pct` > `1.008` → IC=+0.302 (n=1973)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.008 (IC base=+0.088)

- **PATRÓN** `sigma_ewma_delta_pct` > `3.446` → IC=+0.169 (n=12819)

  - _Acción_: Kelly boost +0.84€ cuando `sigma_ewma_delta_pct` > 3.446 (IC base=+0.088)

- **PATRÓN** `volumen_regimen` > `0.69` → IC=+0.280 (n=9540)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.69 (IC base=+0.088)

- **PATRÓN** `volumen_pendiente_norm` > `0.2952` → IC=+0.298 (n=2374)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2952 (IC base=+0.088)

- **PATRÓN** `volumen_spike_ratio` > `2.68` → IC=+0.291 (n=5526)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.68 (IC base=+0.088)

- **PATRÓN** `ballena_activa_n` < `89.0` → IC=+0.310 (n=16248)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 89.0 (IC base=+0.088)

- **PATRÓN** `sigma_h` > `0.0073` → IC=+0.136 (n=18463)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.68€ cuando `sigma_h` > 0.0073 (IC base=+0.089)

- **PATRÓN** `ibs_20min` < `0.5154` → IC=+0.175 (n=24371)

  - _Acción_: Kelly boost +0.87€ cuando `ibs_20min` < 0.5154 (IC base=+0.089)

- **PATRÓN** `volumen_regimen` < `0.6878` → IC=+0.280 (n=4204)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6878 (IC base=+0.089)

- **PATRÓN** `volumen_regimen` > `1.1839` → IC=+0.286 (n=3185)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.1839 (IC base=+0.089)

- **PATRÓN** `volumen_pendiente_norm` > `0.2965` → IC=+0.320 (n=2097)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2965 (IC base=+0.089)

- **PATRÓN** `volumen_spike_ratio` < `1.5833` → IC=+0.299 (n=6259)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5833 (IC base=+0.089)

- **PATRÓN** `volumen_spike_ratio` > `2.2915` → IC=+0.306 (n=6447)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2915 (IC base=+0.089)

- **PATRÓN** `ballena_activa_n` < `70.0` → IC=+0.312 (n=14213)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 70.0 (IC base=+0.089)

### GBM_LATE_15M_ESPACIO_ATR#BNB#15min
- **FILTRO** `ibs_20min` < `0.8242` → IC=-0.152 (n=5014)

  - _Acción_: SKIP cuando `ibs_20min` < 0.8242
  - _Potencial_: sin este filtro IC_bueno=+0.319 (n=2583)

- **FILTRO** `ibs_20min` > `0.6988` → IC=-0.244 (n=1736)

  - _Acción_: SKIP cuando `ibs_20min` > 0.6988
  - _Potencial_: sin este filtro IC_bueno=+0.064 (n=5212)

- **FILTRO** `sigma_ewma_delta_pct` > `4.048` → IC=-0.242 (n=1450)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 4.048
  - _Potencial_: sin este filtro IC_bueno=+0.047 (n=5498)

- **PATRÓN** `ibs_20min` > `0.8242` → IC=+0.319 (n=2583)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8242 (IC base=+0.008)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.134` → IC=+0.175 (n=2831)

  - _Acción_: Kelly boost +0.88€ cuando `sigma_ewma_delta_pct` > 2.134 (IC base=+0.008)

- **PATRÓN** `volumen_pendiente_norm` > `0.2305` → IC=+0.331 (n=483)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2305 (IC base=+0.008)

- **PATRÓN** `volumen_spike_ratio` < `1.4486` → IC=+0.296 (n=796)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4486 (IC base=+0.008)

- **PATRÓN** `volumen_spike_ratio` > `2.2384` → IC=+0.319 (n=1082)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2384 (IC base=+0.008)

- **PATRÓN** `ibs_20min` < `0.1702` → IC=+0.171 (n=1740)

  - _Acción_: Kelly boost +0.86€ cuando `ibs_20min` < 0.1702 (IC base=-0.013)

- **PATRÓN** `volumen_pendiente_norm` < `0.0758` → IC=+0.387 (n=1389)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0758 (IC base=-0.013)

- **PATRÓN** `volumen_spike_ratio` < `1.4347` → IC=+0.401 (n=514)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4347 (IC base=-0.013)

### GBM_LATE_15M_ESPACIO_ATR#BTC#15min
- **PATRÓN** `dist_vwap_pct` > `0.1844` → IC=+0.229 (n=1149)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1844 (IC base=+0.011)

- **PATRÓN** `volumen_regimen` > `0.6921` → IC=+0.224 (n=2481)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6921 (IC base=+0.011)

- **PATRÓN** `volumen_pendiente_norm` < `0.074` → IC=+0.217 (n=2543)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.074 (IC base=+0.011)

- **PATRÓN** `volumen_pendiente_norm` > `0.2745` → IC=+0.241 (n=372)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2745 (IC base=+0.011)

- **PATRÓN** `volumen_spike_ratio` < `1.4174` → IC=+0.235 (n=916)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4174 (IC base=+0.011)

- **PATRÓN** `volumen_spike_ratio` > `2.4786` → IC=+0.223 (n=915)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.4786 (IC base=+0.011)

- **PATRÓN** `ballena_activa_n` < `364.0` → IC=+0.233 (n=2744)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 364.0 (IC base=+0.011)

- **PATRÓN** `volumen_regimen` > `0.8311` → IC=+0.263 (n=1379)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.8311 (IC base=+0.004)

- **PATRÓN** `volumen_pendiente_norm` > `0.2713` → IC=+0.283 (n=270)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2713 (IC base=+0.004)

- **PATRÓN** `volumen_spike_ratio` > `2.1598` → IC=+0.268 (n=913)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1598 (IC base=+0.004)

- **PATRÓN** `ballena_activa_n` < `196.0` → IC=+0.274 (n=899)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 196.0 (IC base=+0.004)

### GBM_LATE_15M_ESPACIO_ATR#DOGE#15min
- **PATRÓN** `sigma_h` > `0.0099` → IC=+0.316 (n=2584)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0099 (IC base=+0.286)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.294 (n=3876)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.286)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.324 (n=2104)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.286)

- **PATRÓN** `sigma_ewma_delta_pct` > `3.353` → IC=+0.308 (n=2405)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 3.353 (IC base=+0.286)

- **PATRÓN** `volumen_pendiente_norm` < `0.1309` → IC=+0.295 (n=3595)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1309 (IC base=+0.286)

- **PATRÓN** `volumen_spike_ratio` > `1.6016` → IC=+0.292 (n=3768)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.6016 (IC base=+0.286)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.293 (n=4409)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.286)

- **PATRÓN** `libro_liquidez` > `2002.2484` → IC=+0.301 (n=1288)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2002.2484 (IC base=+0.286)

- **PATRÓN** `sigma_h` > `0.0071` → IC=+0.324 (n=3612)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0071 (IC base=+0.307)

- **PATRÓN** `drift_60min` |x|≤ `0.189` → IC=+0.327 (n=1588)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.189 (IC base=+0.307)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.323 (n=1384)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.307)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.312 (n=1631)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.307)

- **PATRÓN** `ibs_20min` < `0.3972` → IC=+0.307 (n=3608)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3972 (IC base=+0.307)

- **PATRÓN** `ibs_20min` > `0.1608` → IC=+0.320 (n=2405)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.1608 (IC base=+0.307)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.936` → IC=+0.323 (n=405)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.936 (IC base=+0.307)

- **PATRÓN** `volumen_pendiente_norm` < `0.199` → IC=+0.308 (n=3593)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.199 (IC base=+0.307)

- **PATRÓN** `volumen_pendiente_norm` > `0.3455` → IC=+0.315 (n=577)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3455 (IC base=+0.307)

- **PATRÓN** `volumen_spike_ratio` > `2.7581` → IC=+0.327 (n=1589)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7581 (IC base=+0.307)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.308 (n=1626)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.307)

- **PATRÓN** `libro_liquidez` > `1985.3584` → IC=+0.322 (n=1203)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1985.3584 (IC base=+0.307)

### GBM_LATE_15M_ESPACIO_ATR#ETH#15min
- **PATRÓN** `dist_vwap_pct` > `0.1625` → IC=+0.238 (n=1291)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1625 (IC base=+0.028)

- **PATRÓN** `volumen_regimen` < `1.1749` → IC=+0.233 (n=2657)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.1749 (IC base=+0.028)

- **PATRÓN** `volumen_regimen` > `0.5928` → IC=+0.231 (n=2656)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.5928 (IC base=+0.028)

- **PATRÓN** `volumen_pendiente_norm` < `0.1626` → IC=+0.234 (n=2795)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1626 (IC base=+0.028)

- **PATRÓN** `volumen_pendiente_norm` > `0.2727` → IC=+0.243 (n=337)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2727 (IC base=+0.028)

- **PATRÓN** `volumen_spike_ratio` < `2.4598` → IC=+0.236 (n=2584)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.4598 (IC base=+0.028)

- **PATRÓN** `volumen_spike_ratio` > `1.5015` → IC=+0.233 (n=2309)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5015 (IC base=+0.028)

- **PATRÓN** `ballena_activa_n` < `119.0` → IC=+0.248 (n=2635)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 119.0 (IC base=+0.028)

- **PATRÓN** `ibs_20min` < `0.0904` → IC=+0.150 (n=1799)

  - _Acción_: Kelly boost +0.75€ cuando `ibs_20min` < 0.0904 (IC base=+0.015)

- **PATRÓN** `volumen_regimen` < `1.1702` → IC=+0.261 (n=1954)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.1702 (IC base=+0.015)

- **PATRÓN** `volumen_regimen` > `0.6058` → IC=+0.258 (n=1954)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6058 (IC base=+0.015)

- **PATRÓN** `volumen_pendiente_norm` > `0.2846` → IC=+0.280 (n=252)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2846 (IC base=+0.015)

- **PATRÓN** `volumen_spike_ratio` < `1.795` → IC=+0.279 (n=1258)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.795 (IC base=+0.015)

- **PATRÓN** `volumen_spike_ratio` > `2.4393` → IC=+0.264 (n=629)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.4393 (IC base=+0.015)

- **PATRÓN** `ballena_activa_n` < `99.0` → IC=+0.284 (n=1690)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 99.0 (IC base=+0.015)

### GBM_LATE_15M_ESPACIO_ATR#SOL#15min
- **FILTRO** `ibs_20min` < `0.7547` → IC=-0.246 (n=2923)

  - _Acción_: SKIP cuando `ibs_20min` < 0.7547
  - _Potencial_: sin este filtro IC_bueno=+0.320 (n=2926)

- **FILTRO** `ibs_20min` > `0.6` → IC=-0.236 (n=1360)

  - _Acción_: SKIP cuando `ibs_20min` > 0.6
  - _Potencial_: sin este filtro IC_bueno=+0.169 (n=4164)

- **FILTRO** `sigma_ewma_delta_pct` > `8.213` → IC=-0.259 (n=632)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 8.213
  - _Potencial_: sin este filtro IC_bueno=+0.111 (n=4892)

- **PATRÓN** `ibs_20min` > `0.7547` → IC=+0.320 (n=2926)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.7547 (IC base=+0.037)

- **PATRÓN** `dist_vwap_pct` > `0.2346` → IC=+0.346 (n=1212)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2346 (IC base=+0.037)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.444` → IC=+0.162 (n=2399)

  - _Acción_: Kelly boost +0.81€ cuando `sigma_ewma_delta_pct` > 2.444 (IC base=+0.037)

- **PATRÓN** `volumen_regimen` < `0.8392` → IC=+0.352 (n=1443)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8392 (IC base=+0.037)

- **PATRÓN** `volumen_pendiente_norm` > `0.2765` → IC=+0.367 (n=306)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2765 (IC base=+0.037)

- **PATRÓN** `volumen_spike_ratio` < `1.7989` → IC=+0.356 (n=1405)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.7989 (IC base=+0.037)

- **PATRÓN** `ibs_20min` < `0.6` → IC=+0.169 (n=4164)

  - _Acción_: Kelly boost +0.84€ cuando `ibs_20min` < 0.6 (IC base=+0.069)

- **PATRÓN** `dist_vwap_pct` < `0.3279` → IC=+0.273 (n=2288)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.3279 (IC base=+0.069)

- **PATRÓN** `sigma_ewma_delta_pct` < `4.71` → IC=+0.137 (n=4329)

  - _Acción_: Kelly boost +0.69€ cuando `sigma_ewma_delta_pct` < 4.71 (IC base=+0.069)

- **PATRÓN** `volumen_regimen` < `0.6789` → IC=+0.281 (n=973)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6789 (IC base=+0.069)

- **PATRÓN** `volumen_pendiente_norm` > `0.0724` → IC=+0.300 (n=892)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0724 (IC base=+0.069)

- **PATRÓN** `volumen_spike_ratio` < `1.8143` → IC=+0.280 (n=1433)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.8143 (IC base=+0.069)

- **PATRÓN** `volumen_spike_ratio` > `1.5515` → IC=+0.271 (n=1919)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5515 (IC base=+0.069)

### GBM_LATE_15M_ESPACIO_ATR#XRP#15min
- **PATRÓN** `sigma_h` > `0.0094` → IC=+0.344 (n=3084)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0094 (IC base=+0.314)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.316 (n=3101)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.314)

- **PATRÓN** `hora_utc` < `18.0` → IC=+0.316 (n=3239)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 18.0 (IC base=+0.314)

- **PATRÓN** `ibs_20min` > `0.65` → IC=+0.336 (n=3086)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.65 (IC base=+0.314)

- **PATRÓN** `dist_vwap_pct` > `0.223` → IC=+0.338 (n=1623)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.223 (IC base=+0.314)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.215` → IC=+0.349 (n=865)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.215 (IC base=+0.314)

- **PATRÓN** `volumen_regimen` > `0.7013` → IC=+0.328 (n=2754)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.7013 (IC base=+0.314)

- **PATRÓN** `volumen_pendiente_norm` > `0.2911` → IC=+0.348 (n=438)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2911 (IC base=+0.314)

- **PATRÓN** `volumen_spike_ratio` > `1.8304` → IC=+0.331 (n=1990)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8304 (IC base=+0.314)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.314 (n=3812)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.314)

- **PATRÓN** `libro_liquidez` > `2996.4935` → IC=+0.325 (n=1028)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2996.4935 (IC base=+0.314)

- **PATRÓN** `sigma_h` > `0.0134` → IC=+0.343 (n=2215)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0134 (IC base=+0.312)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.316 (n=3335)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.312)

- **PATRÓN** `ibs_20min` < `0.3913` → IC=+0.326 (n=3324)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3913 (IC base=+0.312)

- **PATRÓN** `dist_vwap_pct` > `1.2966` → IC=+0.327 (n=392)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.2966 (IC base=+0.312)

- **PATRÓN** `dist_vwap_pct` < `0.2612` → IC=+0.315 (n=3291)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.2612 (IC base=+0.312)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.576` → IC=+0.332 (n=445)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.576 (IC base=+0.312)

- **PATRÓN** `volumen_regimen` < `0.6323` → IC=+0.318 (n=1108)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6323 (IC base=+0.312)

- **PATRÓN** `volumen_regimen` > `1.2084` → IC=+0.341 (n=1108)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2084 (IC base=+0.312)

- **PATRÓN** `volumen_pendiente_norm` > `0.2913` → IC=+0.356 (n=465)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2913 (IC base=+0.312)

- **PATRÓN** `volumen_spike_ratio` < `1.4227` → IC=+0.326 (n=1044)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4227 (IC base=+0.312)

- **PATRÓN** `volumen_spike_ratio` > `2.1755` → IC=+0.317 (n=1420)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1755 (IC base=+0.312)

### GBM_LATE_15M_MULTIHORIZONTE
- **PATRÓN** `sigma_h` > `0.0128` → IC=+0.219 (n=6932)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0128 (IC base=+0.173)

- **PATRÓN** `drift_60min` |x|≤ `0.1287` → IC=+0.193 (n=9143)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.97€ cuando `drift_60min` |x|≤ 0.1287 (IC base=+0.173)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.183 (n=21544)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.92€ cuando `hora_utc` > 5.0 (IC base=+0.173)

- **PATRÓN** `ibs_20min` > `0.534` → IC=+0.228 (n=20765)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.534 (IC base=+0.173)

- **PATRÓN** `dist_vwap_pct` > `0.1723` → IC=+0.205 (n=7754)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1723 (IC base=+0.173)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.683` → IC=+0.262 (n=4067)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.683 (IC base=+0.173)

- **PATRÓN** `volumen_regimen` < `1.1715` → IC=+0.152 (n=13850)

  - _Acción_: Kelly boost +0.76€ cuando `volumen_regimen` < 1.1715 (IC base=+0.173)

- **PATRÓN** `volumen_regimen` > `0.6173` → IC=+0.151 (n=13853)

  - _Acción_: Kelly boost +0.75€ cuando `volumen_regimen` > 0.6173 (IC base=+0.173)

- **PATRÓN** `volumen_pendiente_norm` > `0.2959` → IC=+0.211 (n=2997)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2959 (IC base=+0.173)

- **PATRÓN** `volumen_spike_ratio` > `2.6286` → IC=+0.187 (n=6752)

  - _Acción_: Kelly boost +0.93€ cuando `volumen_spike_ratio` > 2.6286 (IC base=+0.173)

- **PATRÓN** `ballena_activa_n` < `85.0` → IC=+0.192 (n=19697)

  - _Acción_: Kelly boost +0.96€ cuando `ballena_activa_n` < 85.0 (IC base=+0.173)

- **PATRÓN** `sigma_h` < `0.0063` → IC=+0.193 (n=9125)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.96€ cuando `sigma_h` < 0.0063 (IC base=+0.185)

- **PATRÓN** `drift_60min` |x|≤ `0.0862` → IC=+0.224 (n=6907)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0862 (IC base=+0.185)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.206 (n=9918)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.185)

- **PATRÓN** `ibs_20min` < `0.5294` → IC=+0.237 (n=20722)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.5294 (IC base=+0.185)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.363` → IC=+0.191 (n=3251)

  - _Acción_: Kelly boost +0.96€ cuando `sigma_ewma_delta_pct` > 9.363 (IC base=+0.185)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.487` → IC=+0.190 (n=18553)

  - _Acción_: Kelly boost +0.95€ cuando `sigma_ewma_delta_pct` < 2.487 (IC base=+0.185)

- **PATRÓN** `volumen_regimen` < `1.1892` → IC=+0.166 (n=14666)

  - _Acción_: Kelly boost +0.83€ cuando `volumen_regimen` < 1.1892 (IC base=+0.185)

- **PATRÓN** `volumen_pendiente_norm` > `0.298` → IC=+0.218 (n=3127)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.298 (IC base=+0.185)

- **PATRÓN** `volumen_spike_ratio` > `2.6573` → IC=+0.196 (n=6619)

  - _Acción_: Kelly boost +0.98€ cuando `volumen_spike_ratio` > 2.6573 (IC base=+0.185)

- **PATRÓN** `ballena_activa_n` < `90.0` → IC=+0.199 (n=19683)

  - _Acción_: Kelly boost +0.99€ cuando `ballena_activa_n` < 90.0 (IC base=+0.185)

### GBM_LATE_15M_MULTIHORIZONTE#BNB#15min
- **PATRÓN** `sigma_h` > `0.0087` → IC=+0.251 (n=2277)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0087 (IC base=+0.227)

- **PATRÓN** `drift_60min` |x|≤ `0.0764` → IC=+0.265 (n=1138)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0764 (IC base=+0.227)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.234 (n=3559)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.227)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.228 (n=2310)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.227)

- **PATRÓN** `ibs_20min` > `0.9412` → IC=+0.289 (n=2274)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9412 (IC base=+0.227)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.458` → IC=+0.327 (n=1118)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 6.458 (IC base=+0.227)

- **PATRÓN** `volumen_pendiente_norm` > `0.2835` → IC=+0.283 (n=506)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2835 (IC base=+0.227)

- **PATRÓN** `volumen_spike_ratio` < `1.8383` → IC=+0.225 (n=2181)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.8383 (IC base=+0.227)

- **PATRÓN** `volumen_spike_ratio` > `1.4375` → IC=+0.228 (n=3271)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.4375 (IC base=+0.227)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.236 (n=3457)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.227)

- **PATRÓN** `sigma_h` < `0.0105` → IC=+0.254 (n=2896)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0105 (IC base=+0.250)

- **PATRÓN** `sigma_h` > `0.008` → IC=+0.250 (n=1929)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.008 (IC base=+0.250)

- **PATRÓN** `drift_60min` |x|≤ `0.1017` → IC=+0.306 (n=1273)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1017 (IC base=+0.250)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.253 (n=2654)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 7.0 (IC base=+0.250)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.253 (n=2645)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.250)

- **PATRÓN** `ibs_20min` < `0.0093` → IC=+0.306 (n=966)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0093 (IC base=+0.250)

- **PATRÓN** `sigma_ewma_delta_pct` < `1.953` → IC=+0.255 (n=2873)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 1.953 (IC base=+0.250)

- **PATRÓN** `volumen_pendiente_norm` < `0.1015` → IC=+0.253 (n=2567)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1015 (IC base=+0.250)

- **PATRÓN** `volumen_pendiente_norm` > `0.3022` → IC=+0.268 (n=438)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3022 (IC base=+0.250)

- **PATRÓN** `volumen_spike_ratio` < `1.555` → IC=+0.263 (n=1226)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.555 (IC base=+0.250)

- **PATRÓN** `volumen_spike_ratio` > `2.6858` → IC=+0.256 (n=928)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6858 (IC base=+0.250)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.260 (n=1855)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.03 (IC base=+0.250)

### GBM_LATE_15M_MULTIHORIZONTE#BTC#15min
- **PATRÓN** `sigma_h` < `0.0034` → IC=+0.190 (n=1064)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.95€ cuando `sigma_h` < 0.0034 (IC base=+0.125)

- **PATRÓN** `drift_60min` |x|≤ `0.0687` → IC=+0.174 (n=1066)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.87€ cuando `drift_60min` |x|≤ 0.0687 (IC base=+0.125)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.143 (n=3320)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.71€ cuando `hora_utc` > 5.0 (IC base=+0.125)

- **PATRÓN** `ibs_20min` > `0.2411` → IC=+0.200 (n=3190)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.2411 (IC base=+0.125)

- **PATRÓN** `dist_vwap_pct` > `0.1989` → IC=+0.209 (n=1522)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1989 (IC base=+0.125)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.488` → IC=+0.200 (n=571)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 11.488 (IC base=+0.125)

- **PATRÓN** `volumen_regimen` < `0.849` → IC=+0.134 (n=2127)

  - _Acción_: Kelly boost +0.67€ cuando `volumen_regimen` < 0.849 (IC base=+0.125)

- **PATRÓN** `volumen_regimen` > `1.1902` → IC=+0.129 (n=1064)

  - _Acción_: Kelly boost +0.64€ cuando `volumen_regimen` > 1.1902 (IC base=+0.125)

- **PATRÓN** `volumen_pendiente_norm` > `0.277` → IC=+0.170 (n=489)

  - _Acción_: Kelly boost +0.85€ cuando `volumen_pendiente_norm` > 0.277 (IC base=+0.125)

- **PATRÓN** `volumen_spike_ratio` < `1.4122` → IC=+0.131 (n=1048)

  - _Acción_: Kelly boost +0.66€ cuando `volumen_spike_ratio` < 1.4122 (IC base=+0.125)

- **PATRÓN** `volumen_spike_ratio` > `2.4689` → IC=+0.140 (n=1048)

  - _Acción_: Kelly boost +0.70€ cuando `volumen_spike_ratio` > 2.4689 (IC base=+0.125)

- **PATRÓN** `ballena_activa_n` < `378.0` → IC=+0.129 (n=3112)

  - _Acción_: Kelly boost +0.65€ cuando `ballena_activa_n` < 378.0 (IC base=+0.125)

- **PATRÓN** `sigma_h` < `0.0062` → IC=+0.180 (n=3037)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.90€ cuando `sigma_h` < 0.0062 (IC base=+0.153)

- **PATRÓN** `drift_60min` |x|≤ `0.2619` → IC=+0.176 (n=3036)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.88€ cuando `drift_60min` |x|≤ 0.2619 (IC base=+0.153)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.176 (n=1287)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.88€ cuando `hora_utc` > 17.0 (IC base=+0.153)

- **PATRÓN** `ibs_20min` < `0.6182` → IC=+0.210 (n=3448)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6182 (IC base=+0.153)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.871` → IC=+0.181 (n=637)

  - _Acción_: Kelly boost +0.90€ cuando `sigma_ewma_delta_pct` > 10.871 (IC base=+0.153)

- **PATRÓN** `sigma_ewma_delta_pct` < `4.022` → IC=+0.155 (n=3036)

  - _Acción_: Kelly boost +0.78€ cuando `sigma_ewma_delta_pct` < 4.022 (IC base=+0.153)

- **PATRÓN** `volumen_regimen` < `1.2053` → IC=+0.163 (n=3448)

  - _Acción_: Kelly boost +0.82€ cuando `volumen_regimen` < 1.2053 (IC base=+0.153)

- **PATRÓN** `volumen_pendiente_norm` < `0.0718` → IC=+0.154 (n=2901)

  - _Acción_: Kelly boost +0.77€ cuando `volumen_pendiente_norm` < 0.0718 (IC base=+0.153)

- **PATRÓN** `volumen_spike_ratio` < `2.1623` → IC=+0.157 (n=2922)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_spike_ratio` < 2.1623 (IC base=+0.153)

- **PATRÓN** `ballena_activa_n` < `201.0` → IC=+0.195 (n=1442)

  - _Acción_: Kelly boost +0.97€ cuando `ballena_activa_n` < 201.0 (IC base=+0.153)

### GBM_LATE_15M_MULTIHORIZONTE#DOGE#15min
- **PATRÓN** `sigma_h` > `0.012` → IC=+0.233 (n=1590)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.012 (IC base=+0.211)

- **PATRÓN** `drift_60min` |x|≤ `0.2619` → IC=+0.234 (n=2337)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.2619 (IC base=+0.211)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.219 (n=3662)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.211)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.285 (n=1861)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.211)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.988` → IC=+0.308 (n=831)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.988 (IC base=+0.211)

- **PATRÓN** `volumen_pendiente_norm` > `0.3513` → IC=+0.238 (n=495)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3513 (IC base=+0.211)

- **PATRÓN** `volumen_spike_ratio` > `2.7274` → IC=+0.223 (n=1555)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7274 (IC base=+0.211)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.213 (n=4013)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.211)

- **PATRÓN** `libro_liquidez` > `1999.6584` → IC=+0.224 (n=1168)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1999.6584 (IC base=+0.211)

- **PATRÓN** `sigma_h` < `0.0123` → IC=+0.242 (n=3161)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0123 (IC base=+0.237)

- **PATRÓN** `drift_60min` |x|≤ `0.1416` → IC=+0.275 (n=1391)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1416 (IC base=+0.237)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.272 (n=1192)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.237)

- **PATRÓN** `ibs_20min` < `0.0476` → IC=+0.293 (n=1396)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0476 (IC base=+0.237)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.652` → IC=+0.283 (n=413)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.652 (IC base=+0.237)

- **PATRÓN** `volumen_pendiente_norm` > `0.3528` → IC=+0.278 (n=525)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3528 (IC base=+0.237)

- **PATRÓN** `volumen_spike_ratio` < `1.6032` → IC=+0.236 (n=1024)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.6032 (IC base=+0.237)

- **PATRÓN** `volumen_spike_ratio` > `2.1876` → IC=+0.250 (n=2046)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.1876 (IC base=+0.237)

- **PATRÓN** `libro_liquidez` > `1875.6728` → IC=+0.246 (n=1433)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1875.6728 (IC base=+0.237)

### GBM_LATE_15M_MULTIHORIZONTE#ETH#15min
- **PATRÓN** `sigma_h` < `0.004` → IC=+0.189 (n=1147)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.95€ cuando `sigma_h` < 0.004 (IC base=+0.127)

- **PATRÓN** `drift_60min` |x|≤ `0.0826` → IC=+0.170 (n=1145)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.85€ cuando `drift_60min` |x|≤ 0.0826 (IC base=+0.127)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.137 (n=3544)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.69€ cuando `hora_utc` > 5.0 (IC base=+0.127)

- **PATRÓN** `ibs_20min` > `0.2368` → IC=+0.187 (n=3431)

  - _Acción_: Kelly boost +0.94€ cuando `ibs_20min` > 0.2368 (IC base=+0.127)

- **PATRÓN** `dist_vwap_pct` > `0.1527` → IC=+0.189 (n=1915)

  - _Acción_: Kelly boost +0.94€ cuando `dist_vwap_pct` > 0.1527 (IC base=+0.127)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.182` → IC=+0.203 (n=583)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 11.182 (IC base=+0.127)

- **PATRÓN** `volumen_regimen` < `0.8324` → IC=+0.138 (n=2288)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_regimen` < 0.8324 (IC base=+0.127)

- **PATRÓN** `volumen_pendiente_norm` > `0.2881` → IC=+0.176 (n=520)

  - _Acción_: Kelly boost +0.88€ cuando `volumen_pendiente_norm` > 0.2881 (IC base=+0.127)

- **PATRÓN** `volumen_spike_ratio` > `2.5163` → IC=+0.142 (n=1121)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_spike_ratio` > 2.5163 (IC base=+0.127)

- **PATRÓN** `libro_liquidez` > `6903.0707` → IC=+0.196 (n=1556)

  - _Acción_: Kelly boost +0.98€ cuando `libro_liquidez` > 6903.0707 (IC base=+0.127)

- **PATRÓN** `ballena_activa_n` < `126.0` → IC=+0.127 (n=3380)

  - _Acción_: Kelly boost +0.64€ cuando `ballena_activa_n` < 126.0 (IC base=+0.127)

- **PATRÓN** `sigma_h` < `0.0058` → IC=+0.172 (n=2450)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.86€ cuando `sigma_h` < 0.0058 (IC base=+0.133)

- **PATRÓN** `drift_60min` |x|≤ `0.4365` → IC=+0.151 (n=3664)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.75€ cuando `drift_60min` |x|≤ 0.4365 (IC base=+0.133)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.165 (n=1753)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.82€ cuando `hora_utc` > 15.0 (IC base=+0.133)

- **PATRÓN** `ibs_20min` < `0.6707` → IC=+0.189 (n=3664)

  - _Acción_: Kelly boost +0.94€ cuando `ibs_20min` < 0.6707 (IC base=+0.133)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.495` → IC=+0.144 (n=1247)

  - _Acción_: Kelly boost +0.72€ cuando `sigma_ewma_delta_pct` > 6.495 (IC base=+0.133)

- **PATRÓN** `volumen_regimen` < `0.8503` → IC=+0.151 (n=2443)

  - _Acción_: Kelly boost +0.76€ cuando `volumen_regimen` < 0.8503 (IC base=+0.133)

- **PATRÓN** `volumen_pendiente_norm` > `0.2952` → IC=+0.169 (n=551)

  - _Acción_: Kelly boost +0.85€ cuando `volumen_pendiente_norm` > 0.2952 (IC base=+0.133)

- **PATRÓN** `volumen_spike_ratio` < `1.8035` → IC=+0.135 (n=2330)

  - _Acción_: Kelly boost +0.68€ cuando `volumen_spike_ratio` < 1.8035 (IC base=+0.133)

- **PATRÓN** `volumen_spike_ratio` > `1.4144` → IC=+0.135 (n=3495)

  - _Acción_: Kelly boost +0.68€ cuando `volumen_spike_ratio` > 1.4144 (IC base=+0.133)

- **PATRÓN** `libro_liquidez` > `6651.5782` → IC=+0.190 (n=1661)

  - _Acción_: Kelly boost +0.95€ cuando `libro_liquidez` > 6651.5782 (IC base=+0.133)

- **PATRÓN** `ballena_activa_n` < `79.0` → IC=+0.147 (n=2326)

  - _Acción_: Kelly boost +0.73€ cuando `ballena_activa_n` < 79.0 (IC base=+0.133)

### GBM_LATE_15M_MULTIHORIZONTE#SOL#15min
- **PATRÓN** `sigma_h` > `0.0131` → IC=+0.177 (n=1272)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.89€ cuando `sigma_h` > 0.0131 (IC base=+0.124)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.138 (n=3913)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.69€ cuando `hora_utc` > 5.0 (IC base=+0.124)

- **PATRÓN** `ibs_20min` > `0.4737` → IC=+0.207 (n=3818)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.4737 (IC base=+0.124)

- **PATRÓN** `dist_vwap_pct` > `0.2098` → IC=+0.189 (n=2047)

  - _Acción_: Kelly boost +0.94€ cuando `dist_vwap_pct` > 0.2098 (IC base=+0.124)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.849` → IC=+0.281 (n=797)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.849 (IC base=+0.124)

- **PATRÓN** `volumen_regimen` < `1.1661` → IC=+0.133 (n=3814)

  - _Acción_: Kelly boost +0.66€ cuando `volumen_regimen` < 1.1661 (IC base=+0.124)

- **PATRÓN** `volumen_regimen` > `0.6218` → IC=+0.127 (n=3814)

  - _Acción_: Kelly boost +0.63€ cuando `volumen_regimen` > 0.6218 (IC base=+0.124)

- **PATRÓN** `volumen_pendiente_norm` < `0.1641` → IC=+0.126 (n=3894)

  - _Acción_: Kelly boost +0.63€ cuando `volumen_pendiente_norm` < 0.1641 (IC base=+0.124)

- **PATRÓN** `volumen_pendiente_norm` > `0.2847` → IC=+0.140 (n=531)

  - _Acción_: Kelly boost +0.70€ cuando `volumen_pendiente_norm` > 0.2847 (IC base=+0.124)

- **PATRÓN** `volumen_spike_ratio` < `1.8087` → IC=+0.127 (n=2472)

  - _Acción_: Kelly boost +0.63€ cuando `volumen_spike_ratio` < 1.8087 (IC base=+0.124)

- **PATRÓN** `libro_liquidez` > `2693.0902` → IC=+0.199 (n=1729)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2693.0902 (IC base=+0.124)

- **PATRÓN** `sigma_h` < `0.0112` → IC=+0.153 (n=3524)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.76€ cuando `sigma_h` < 0.0112 (IC base=+0.124)

- **PATRÓN** `drift_60min` |x|≤ `0.1187` → IC=+0.173 (n=1336)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.86€ cuando `drift_60min` |x|≤ 0.1187 (IC base=+0.124)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.140 (n=4087)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.70€ cuando `hora_utc` > 5.0 (IC base=+0.124)

- **PATRÓN** `ibs_20min` < `0.6477` → IC=+0.221 (n=4004)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6477 (IC base=+0.124)

- **PATRÓN** `dist_vwap_pct` < `0.2307` → IC=+0.145 (n=3984)

  - _Acción_: Kelly boost +0.73€ cuando `dist_vwap_pct` < 0.2307 (IC base=+0.124)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.229` → IC=+0.146 (n=3548)

  - _Acción_: Kelly boost +0.73€ cuando `sigma_ewma_delta_pct` < 2.229 (IC base=+0.124)

- **PATRÓN** `volumen_regimen` < `1.1813` → IC=+0.130 (n=4004)

  - _Acción_: Kelly boost +0.65€ cuando `volumen_regimen` < 1.1813 (IC base=+0.124)

- **PATRÓN** `volumen_regimen` > `0.6989` → IC=+0.125 (n=3578)

  - _Acción_: Kelly boost +0.62€ cuando `volumen_regimen` > 0.6989 (IC base=+0.124)

- **PATRÓN** `volumen_pendiente_norm` > `0.2807` → IC=+0.160 (n=572)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_pendiente_norm` > 0.2807 (IC base=+0.124)

- **PATRÓN** `volumen_spike_ratio` < `1.4461` → IC=+0.143 (n=1272)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_spike_ratio` < 1.4461 (IC base=+0.124)

- **PATRÓN** `volumen_spike_ratio` > `2.4945` → IC=+0.136 (n=1272)

  - _Acción_: Kelly boost +0.68€ cuando `volumen_spike_ratio` > 2.4945 (IC base=+0.124)

- **PATRÓN** `libro_liquidez` > `2591.0259` → IC=+0.195 (n=1815)

  - _Acción_: Kelly boost +0.97€ cuando `libro_liquidez` > 2591.0259 (IC base=+0.124)

### GBM_LATE_15M_MULTIHORIZONTE#XRP#15min
- **PATRÓN** `sigma_h` > `0.0105` → IC=+0.245 (n=3416)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0105 (IC base=+0.225)

- **PATRÓN** `drift_60min` |x|≤ `0.1703` → IC=+0.237 (n=1503)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1703 (IC base=+0.225)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.229 (n=3546)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.225)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.227 (n=3082)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.225)

- **PATRÓN** `ibs_20min` > `0.6667` → IC=+0.253 (n=3418)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.6667 (IC base=+0.225)

- **PATRÓN** `dist_vwap_pct` > `0.1879` → IC=+0.232 (n=2086)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1879 (IC base=+0.225)

- **PATRÓN** `dist_vwap_pct` < `0.8467` → IC=+0.227 (n=3537)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.8467 (IC base=+0.225)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.366` → IC=+0.277 (n=846)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.366 (IC base=+0.225)

- **PATRÓN** `volumen_regimen` > `0.616` → IC=+0.233 (n=3417)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.616 (IC base=+0.225)

- **PATRÓN** `volumen_pendiente_norm` > `0.293` → IC=+0.268 (n=464)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.293 (IC base=+0.225)

- **PATRÓN** `volumen_spike_ratio` > `2.5266` → IC=+0.234 (n=1113)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.5266 (IC base=+0.225)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.226 (n=4277)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.225)

- **PATRÓN** `libro_liquidez` > `2623.8724` → IC=+0.229 (n=2277)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2623.8724 (IC base=+0.225)

- **PATRÓN** `sigma_h` > `0.0098` → IC=+0.242 (n=3552)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0098 (IC base=+0.237)

- **PATRÓN** `drift_60min` |x|≤ `0.6165` → IC=+0.247 (n=3551)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.6165 (IC base=+0.237)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.250 (n=1742)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.237)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.241 (n=1589)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.237)

- **PATRÓN** `ibs_20min` < `0.04` → IC=+0.297 (n=1567)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.04 (IC base=+0.237)

- **PATRÓN** `dist_vwap_pct` > `1.1925` → IC=+0.254 (n=311)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.1925 (IC base=+0.237)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.945` → IC=+0.272 (n=669)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.945 (IC base=+0.237)

- **PATRÓN** `volumen_regimen` < `0.8632` → IC=+0.242 (n=2368)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8632 (IC base=+0.237)

- **PATRÓN** `volumen_regimen` > `1.0478` → IC=+0.239 (n=1610)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0478 (IC base=+0.237)

- **PATRÓN** `volumen_pendiente_norm` > `0.2911` → IC=+0.294 (n=509)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2911 (IC base=+0.237)

- **PATRÓN** `volumen_spike_ratio` < `2.5825` → IC=+0.235 (n=3376)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.5825 (IC base=+0.237)

- **PATRÓN** `volumen_spike_ratio` > `1.5681` → IC=+0.236 (n=3015)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5681 (IC base=+0.237)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.237 (n=4396)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.237)

### GBM_LATE_15M_PYCONFIRMADO
- **PATRÓN** `sigma_h` < `0.0044` → IC=+0.200 (n=1794)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0044 (IC base=+0.153)

- **PATRÓN** `drift_60min` |x|≤ `0.1455` → IC=+0.169 (n=2370)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.85€ cuando `drift_60min` |x|≤ 0.1455 (IC base=+0.153)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.187 (n=2618)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.94€ cuando `hora_utc` > 15.0 (IC base=+0.153)

- **PATRÓN** `ibs_20min` > `0.2959` → IC=+0.190 (n=5382)

  - _Acción_: Kelly boost +0.95€ cuando `ibs_20min` > 0.2959 (IC base=+0.153)

- **PATRÓN** `dist_vwap_pct` > `0.9216` → IC=+0.179 (n=817)

  - _Acción_: Kelly boost +0.89€ cuando `dist_vwap_pct` > 0.9216 (IC base=+0.153)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.492` → IC=+0.210 (n=864)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.492 (IC base=+0.153)

- **PATRÓN** `volumen_regimen` < `0.8503` → IC=+0.163 (n=3286)

  - _Acción_: Kelly boost +0.82€ cuando `volumen_regimen` < 0.8503 (IC base=+0.153)

- **PATRÓN** `volumen_regimen` > `1.186` → IC=+0.160 (n=1642)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_regimen` > 1.186 (IC base=+0.153)

- **PATRÓN** `volumen_pendiente_norm` > `0.1558` → IC=+0.171 (n=1386)

  - _Acción_: Kelly boost +0.85€ cuando `volumen_pendiente_norm` > 0.1558 (IC base=+0.153)

- **PATRÓN** `volumen_spike_ratio` < `1.5274` → IC=+0.159 (n=2316)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_spike_ratio` < 1.5274 (IC base=+0.153)

- **PATRÓN** `volumen_spike_ratio` > `1.8133` → IC=+0.155 (n=3505)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_spike_ratio` > 1.8133 (IC base=+0.153)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.155 (n=5931)

  - _Acción_: Kelly boost +0.77€ cuando `libro_spread` < 0.02 (IC base=+0.153)

- **PATRÓN** `libro_liquidez` > `7407.55` → IC=+0.184 (n=2440)

  - _Acción_: Kelly boost +0.92€ cuando `libro_liquidez` > 7407.55 (IC base=+0.153)

- **PATRÓN** `ibs_20min` < `0.7124` → IC=+0.141 (n=5924)

  - _Acción_: Kelly boost +0.71€ cuando `ibs_20min` < 0.7124 (IC base=+0.099)

- **PATRÓN** `ballena_activa_n` < `22.0` → IC=+0.133 (n=2603)

  - _Acción_: Kelly boost +0.67€ cuando `ballena_activa_n` < 22.0 (IC base=+0.099)

### GBM_LATE_15M_PYCONFIRMADO#BTC#15min
- **PATRÓN** `sigma_h` < `0.0029` → IC=+0.211 (n=455)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0029 (IC base=+0.184)

- **PATRÓN** `drift_60min` |x|≤ `0.3644` → IC=+0.198 (n=1360)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.99€ cuando `drift_60min` |x|≤ 0.3644 (IC base=+0.184)

- **PATRÓN** `hora_utc` > `8.0` → IC=+0.214 (n=1226)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 8.0 (IC base=+0.184)

- **PATRÓN** `ibs_20min` > `0.2104` → IC=+0.219 (n=1359)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.2104 (IC base=+0.184)

- **PATRÓN** `dist_vwap_pct` > `0.3384` → IC=+0.221 (n=385)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.3384 (IC base=+0.184)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.781` → IC=+0.216 (n=259)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.781 (IC base=+0.184)

- **PATRÓN** `volumen_regimen` < `0.8577` → IC=+0.202 (n=907)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8577 (IC base=+0.184)

- **PATRÓN** `volumen_pendiente_norm` > `0.0897` → IC=+0.203 (n=473)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0897 (IC base=+0.184)

- **PATRÓN** `volumen_spike_ratio` < `2.1666` → IC=+0.199 (n=1176)

  - _Acción_: Kelly boost +0.99€ cuando `volumen_spike_ratio` < 2.1666 (IC base=+0.184)

- **PATRÓN** `libro_liquidez` > `15426.0413` → IC=+0.206 (n=617)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 15426.0413 (IC base=+0.184)

- **PATRÓN** `sigma_h` < `0.0033` → IC=+0.155 (n=563)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.77€ cuando `sigma_h` < 0.0033 (IC base=+0.080)

- **PATRÓN** `ibs_20min` < `0.2095` → IC=+0.198 (n=740)

  - _Acción_: Kelly boost +0.99€ cuando `ibs_20min` < 0.2095 (IC base=+0.080)

- **PATRÓN** `ballena_activa_n` < `230.0` → IC=+0.143 (n=1100)

  - _Acción_: Kelly boost +0.72€ cuando `ballena_activa_n` < 230.0 (IC base=+0.080)

### GBM_LATE_15M_PYCONFIRMADO#ETH#15min
- **PATRÓN** `sigma_h` < `0.0038` → IC=+0.241 (n=550)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0038 (IC base=+0.144)

- **PATRÓN** `drift_60min` |x|≤ `0.1344` → IC=+0.162 (n=726)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.81€ cuando `drift_60min` |x|≤ 0.1344 (IC base=+0.144)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.161 (n=1713)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.81€ cuando `hora_utc` > 5.0 (IC base=+0.144)

- **PATRÓN** `ibs_20min` > `0.7632` → IC=+0.259 (n=748)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.7632 (IC base=+0.144)

- **PATRÓN** `dist_vwap_pct` > `0.9131` → IC=+0.176 (n=260)

  - _Acción_: Kelly boost +0.88€ cuando `dist_vwap_pct` > 0.9131 (IC base=+0.144)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.068` → IC=+0.188 (n=235)

  - _Acción_: Kelly boost +0.94€ cuando `sigma_ewma_delta_pct` > 10.068 (IC base=+0.144)

- **PATRÓN** `volumen_regimen` < `0.6765` → IC=+0.158 (n=726)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_regimen` < 0.6765 (IC base=+0.144)

- **PATRÓN** `volumen_pendiente_norm` > `0.27` → IC=+0.189 (n=223)

  - _Acción_: Kelly boost +0.94€ cuando `volumen_pendiente_norm` > 0.27 (IC base=+0.144)

- **PATRÓN** `volumen_spike_ratio` > `1.7756` → IC=+0.159 (n=1084)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_spike_ratio` > 1.7756 (IC base=+0.144)

- **PATRÓN** `libro_liquidez` > `7705.1507` → IC=+0.176 (n=748)

  - _Acción_: Kelly boost +0.88€ cuando `libro_liquidez` > 7705.1507 (IC base=+0.144)

- **PATRÓN** `ballena_activa_n` < `31.0` → IC=+0.148 (n=557)

  - _Acción_: Kelly boost +0.74€ cuando `ballena_activa_n` < 31.0 (IC base=+0.144)

- **PATRÓN** `sigma_h` < `0.0082` → IC=+0.120 (n=1657)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.60€ cuando `sigma_h` < 0.0082 (IC base=+0.105)

- **PATRÓN** `ibs_20min` < `0.1848` → IC=+0.207 (n=728)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.1848 (IC base=+0.105)

- **PATRÓN** `volumen_regimen` < `0.6732` → IC=+0.132 (n=728)

  - _Acción_: Kelly boost +0.66€ cuando `volumen_regimen` < 0.6732 (IC base=+0.105)

- **PATRÓN** `libro_liquidez` > `4078.7539` → IC=+0.132 (n=1479)

  - _Acción_: Kelly boost +0.66€ cuando `libro_liquidez` > 4078.7539 (IC base=+0.105)

- **PATRÓN** `ballena_activa_n` < `41.0` → IC=+0.144 (n=715)

  - _Acción_: Kelly boost +0.72€ cuando `ballena_activa_n` < 41.0 (IC base=+0.105)

### GBM_LATE_15M_PYCONFIRMADO#SOL#15min
- **PATRÓN** `sigma_h` < `0.0073` → IC=+0.158 (n=480)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.79€ cuando `sigma_h` < 0.0073 (IC base=+0.126)

- **PATRÓN** `sigma_h` > `0.0129` → IC=+0.133 (n=480)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.66€ cuando `sigma_h` > 0.0129 (IC base=+0.126)

- **PATRÓN** `hora_utc` > `11.0` → IC=+0.162 (n=1016)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.81€ cuando `hora_utc` > 11.0 (IC base=+0.126)

- **PATRÓN** `ibs_20min` > `0.7297` → IC=+0.226 (n=959)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.7297 (IC base=+0.126)

- **PATRÓN** `dist_vwap_pct` > `0.221` → IC=+0.146 (n=681)

  - _Acción_: Kelly boost +0.73€ cuando `dist_vwap_pct` > 0.221 (IC base=+0.126)

- **PATRÓN** `sigma_ewma_delta_pct` > `4.859` → IC=+0.221 (n=543)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 4.859 (IC base=+0.126)

- **PATRÓN** `volumen_regimen` < `1.0398` → IC=+0.135 (n=1266)

  - _Acción_: Kelly boost +0.67€ cuando `volumen_regimen` < 1.0398 (IC base=+0.126)

- **PATRÓN** `volumen_regimen` > `0.6991` → IC=+0.130 (n=1285)

  - _Acción_: Kelly boost +0.65€ cuando `volumen_regimen` > 0.6991 (IC base=+0.126)

- **PATRÓN** `volumen_pendiente_norm` > `0.2226` → IC=+0.153 (n=249)

  - _Acción_: Kelly boost +0.77€ cuando `volumen_pendiente_norm` > 0.2226 (IC base=+0.126)

- **PATRÓN** `volumen_spike_ratio` < `1.4223` → IC=+0.154 (n=466)

  - _Acción_: Kelly boost +0.77€ cuando `volumen_spike_ratio` < 1.4223 (IC base=+0.126)

- **PATRÓN** `libro_liquidez` > `3033.9327` → IC=+0.149 (n=480)

  - _Acción_: Kelly boost +0.75€ cuando `libro_liquidez` > 3033.9327 (IC base=+0.126)

- **PATRÓN** `ibs_20min` < `0.7` → IC=+0.141 (n=1617)

  - _Acción_: Kelly boost +0.70€ cuando `ibs_20min` < 0.7 (IC base=+0.074)

- **PATRÓN** `libro_liquidez` > `2729.131` → IC=+0.158 (n=732)

  - _Acción_: Kelly boost +0.79€ cuando `libro_liquidez` > 2729.131 (IC base=+0.074)

### GBM_LATE_15M_PYCONFIRMADO#XRP#15min
- **PATRÓN** `sigma_h` > `0.0146` → IC=+0.237 (n=321)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0146 (IC base=+0.173)

- **PATRÓN** `drift_60min` |x|≤ `0.312` → IC=+0.178 (n=321)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.89€ cuando `drift_60min` |x|≤ 0.312 (IC base=+0.173)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.217 (n=224)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.173)

- **PATRÓN** `ibs_20min` < `0.8462` → IC=+0.174 (n=424)

  - _Acción_: Kelly boost +0.87€ cuando `ibs_20min` < 0.8462 (IC base=+0.173)

- **PATRÓN** `ibs_20min` > `0.3805` → IC=+0.187 (n=481)

  - _Acción_: Kelly boost +0.94€ cuando `ibs_20min` > 0.3805 (IC base=+0.173)

- **PATRÓN** `dist_vwap_pct` > `0.2422` → IC=+0.188 (n=229)

  - _Acción_: Kelly boost +0.94€ cuando `dist_vwap_pct` > 0.2422 (IC base=+0.173)

- **PATRÓN** `sigma_ewma_delta_pct` < `5.53` → IC=+0.189 (n=483)

  - _Acción_: Kelly boost +0.94€ cuando `sigma_ewma_delta_pct` < 5.53 (IC base=+0.173)

- **PATRÓN** `volumen_regimen` > `1.1939` → IC=+0.248 (n=161)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.1939 (IC base=+0.173)

- **PATRÓN** `volumen_pendiente_norm` < `0.1739` → IC=+0.183 (n=480)

  - _Acción_: Kelly boost +0.91€ cuando `volumen_pendiente_norm` < 0.1739 (IC base=+0.173)

- **PATRÓN** `volumen_pendiente_norm` > `0.0806` → IC=+0.191 (n=176)

  - _Acción_: Kelly boost +0.96€ cuando `volumen_pendiente_norm` > 0.0806 (IC base=+0.173)

- **PATRÓN** `volumen_spike_ratio` < `2.5077` → IC=+0.193 (n=451)

  - _Acción_: Kelly boost +0.97€ cuando `volumen_spike_ratio` < 2.5077 (IC base=+0.173)

- **PATRÓN** `volumen_spike_ratio` > `1.538` → IC=+0.181 (n=403)

  - _Acción_: Kelly boost +0.91€ cuando `volumen_spike_ratio` > 1.538 (IC base=+0.173)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.190 (n=485)

  - _Acción_: Kelly boost +0.95€ cuando `libro_spread` < 0.03 (IC base=+0.173)

- **PATRÓN** `libro_liquidez` > `2676.4564` → IC=+0.200 (n=321)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2676.4564 (IC base=+0.173)

- **PATRÓN** `sigma_h` > `0.0105` → IC=+0.178 (n=538)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.89€ cuando `sigma_h` > 0.0105 (IC base=+0.163)

- **PATRÓN** `drift_60min` |x|≤ `0.5762` → IC=+0.170 (n=473)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.85€ cuando `drift_60min` |x|≤ 0.5762 (IC base=+0.163)

- **PATRÓN** `hora_utc` > `18.0` → IC=+0.214 (n=180)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 18.0 (IC base=+0.163)

- **PATRÓN** `ibs_20min` < `0.34` → IC=+0.168 (n=359)

  - _Acción_: Kelly boost +0.84€ cuando `ibs_20min` < 0.34 (IC base=+0.163)

- **PATRÓN** `ibs_20min` > `0.186` → IC=+0.168 (n=480)

  - _Acción_: Kelly boost +0.84€ cuando `ibs_20min` > 0.186 (IC base=+0.163)

- **PATRÓN** `dist_vwap_pct` > `1.2297` → IC=+0.300 (n=68)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.2297 (IC base=+0.163)

- **PATRÓN** `dist_vwap_pct` < `0.2951` → IC=+0.165 (n=505)

  - _Acción_: Kelly boost +0.82€ cuando `dist_vwap_pct` < 0.2951 (IC base=+0.163)

- **PATRÓN** `sigma_ewma_delta_pct` < `4.882` → IC=+0.164 (n=582)

  - _Acción_: Kelly boost +0.82€ cuando `sigma_ewma_delta_pct` < 4.882 (IC base=+0.163)

- **PATRÓN** `volumen_regimen` < `0.8755` → IC=+0.201 (n=359)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8755 (IC base=+0.163)

- **PATRÓN** `volumen_pendiente_norm` < `0.1149` → IC=+0.179 (n=503)

  - _Acción_: Kelly boost +0.90€ cuando `volumen_pendiente_norm` < 0.1149 (IC base=+0.163)

- **PATRÓN** `volumen_pendiente_norm` > `0.242` → IC=+0.201 (n=95)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.242 (IC base=+0.163)

- **PATRÓN** `volumen_spike_ratio` < `1.4975` → IC=+0.214 (n=173)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4975 (IC base=+0.163)

- **PATRÓN** `volumen_spike_ratio` > `2.6713` → IC=+0.180 (n=173)

  - _Acción_: Kelly boost +0.90€ cuando `volumen_spike_ratio` > 2.6713 (IC base=+0.163)

- **PATRÓN** `libro_liquidez` > `2230.8308` → IC=+0.166 (n=480)

  - _Acción_: Kelly boost +0.83€ cuando `libro_liquidez` > 2230.8308 (IC base=+0.163)

### GBM_LATE_15M_TARDIO
- **PATRÓN** `sigma_h` > `0.0128` → IC=+0.226 (n=9159)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0128 (IC base=+0.181)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.191 (n=28670)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.96€ cuando `hora_utc` > 5.0 (IC base=+0.181)

- **PATRÓN** `ibs_20min` > `0.965` → IC=+0.298 (n=9159)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.965 (IC base=+0.181)

- **PATRÓN** `dist_vwap_pct` > `0.9601` → IC=+0.215 (n=3163)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.9601 (IC base=+0.181)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.851` → IC=+0.262 (n=6724)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.851 (IC base=+0.181)

- **PATRÓN** `volumen_regimen` < `0.8624` → IC=+0.164 (n=12353)

  - _Acción_: Kelly boost +0.82€ cuando `volumen_regimen` < 0.8624 (IC base=+0.181)

- **PATRÓN** `volumen_pendiente_norm` > `0.2951` → IC=+0.220 (n=3596)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2951 (IC base=+0.181)

- **PATRÓN** `volumen_spike_ratio` > `2.6608` → IC=+0.195 (n=8963)

  - _Acción_: Kelly boost +0.98€ cuando `volumen_spike_ratio` > 2.6608 (IC base=+0.181)

- **PATRÓN** `libro_liquidez` > `1772.062` → IC=+0.182 (n=27471)

  - _Acción_: Kelly boost +0.91€ cuando `libro_liquidez` > 1772.062 (IC base=+0.181)

- **PATRÓN** `ballena_activa_n` < `101.0` → IC=+0.201 (n=26145)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 101.0 (IC base=+0.181)

- **PATRÓN** `sigma_h` < `0.0056` → IC=+0.199 (n=8532)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.99€ cuando `sigma_h` < 0.0056 (IC base=+0.199)

- **PATRÓN** `sigma_h` > `0.0125` → IC=+0.205 (n=8533)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0125 (IC base=+0.199)

- **PATRÓN** `drift_60min` |x|≤ `0.1144` → IC=+0.204 (n=8532)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1144 (IC base=+0.199)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.218 (n=9544)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.199)

- **PATRÓN** `ibs_20min` < `0.4902` → IC=+0.251 (n=22516)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4902 (IC base=+0.199)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.49` → IC=+0.205 (n=23909)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 2.49 (IC base=+0.199)

- **PATRÓN** `volumen_regimen` < `0.6239` → IC=+0.183 (n=5718)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_regimen` < 0.6239 (IC base=+0.199)

- **PATRÓN** `volumen_pendiente_norm` > `0.2955` → IC=+0.254 (n=3536)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2955 (IC base=+0.199)

- **PATRÓN** `volumen_spike_ratio` > `2.6469` → IC=+0.212 (n=8222)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6469 (IC base=+0.199)

- **PATRÓN** `ballena_activa_n` < `90.0` → IC=+0.214 (n=24484)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 90.0 (IC base=+0.199)

### GBM_LATE_15M_TARDIO#BNB#15min
- **PATRÓN** `sigma_h` > `0.0103` → IC=+0.263 (n=1989)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0103 (IC base=+0.234)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.239 (n=4595)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.234)

- **PATRÓN** `hora_utc` < `11.0` → IC=+0.235 (n=2939)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 11.0 (IC base=+0.234)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.313 (n=1735)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.234)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.026` → IC=+0.299 (n=2874)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 2.026 (IC base=+0.234)

- **PATRÓN** `volumen_pendiente_norm` > `0.2328` → IC=+0.288 (n=772)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2328 (IC base=+0.234)

- **PATRÓN** `volumen_spike_ratio` > `2.2926` → IC=+0.243 (n=1924)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.2926 (IC base=+0.234)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.246 (n=4401)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.234)

- **PATRÓN** `libro_liquidez` > `2061.12` → IC=+0.237 (n=1459)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2061.12 (IC base=+0.234)

- **PATRÓN** `sigma_h` < `0.0109` → IC=+0.265 (n=4023)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0109 (IC base=+0.263)

- **PATRÓN** `sigma_h` > `0.0098` → IC=+0.263 (n=1825)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0098 (IC base=+0.263)

- **PATRÓN** `drift_60min` |x|≤ `0.1296` → IC=+0.291 (n=1770)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1296 (IC base=+0.263)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.270 (n=1492)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.263)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.264 (n=3635)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.263)

- **PATRÓN** `ibs_20min` < `0.4727` → IC=+0.284 (n=3540)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4727 (IC base=+0.263)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.027` → IC=+0.266 (n=4188)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 2.027 (IC base=+0.263)

- **PATRÓN** `volumen_pendiente_norm` < `0.1008` → IC=+0.265 (n=3685)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1008 (IC base=+0.263)

- **PATRÓN** `volumen_pendiente_norm` > `0.293` → IC=+0.289 (n=561)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.293 (IC base=+0.263)

- **PATRÓN** `volumen_spike_ratio` < `1.5688` → IC=+0.262 (n=1708)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5688 (IC base=+0.263)

- **PATRÓN** `volumen_spike_ratio` > `2.6459` → IC=+0.272 (n=1294)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.6459 (IC base=+0.263)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.270 (n=2560)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.03 (IC base=+0.263)

### GBM_LATE_15M_TARDIO#BTC#15min
- **PATRÓN** `sigma_h` < `0.0039` → IC=+0.169 (n=2000)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.85€ cuando `sigma_h` < 0.0039 (IC base=+0.139)

- **PATRÓN** `drift_60min` |x|≤ `0.0852` → IC=+0.145 (n=1510)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.72€ cuando `drift_60min` |x|≤ 0.0852 (IC base=+0.139)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.152 (n=4716)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.76€ cuando `hora_utc` > 5.0 (IC base=+0.139)

- **PATRÓN** `ibs_20min` > `0.2889` → IC=+0.200 (n=4047)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.2889 (IC base=+0.139)

- **PATRÓN** `dist_vwap_pct` > `0.7453` → IC=+0.209 (n=765)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7453 (IC base=+0.139)

- **PATRÓN** `sigma_ewma_delta_pct` > `11.006` → IC=+0.173 (n=701)

  - _Acción_: Kelly boost +0.86€ cuando `sigma_ewma_delta_pct` > 11.006 (IC base=+0.139)

- **PATRÓN** `volumen_regimen` < `0.628` → IC=+0.155 (n=1510)

  - _Acción_: Kelly boost +0.77€ cuando `volumen_regimen` < 0.628 (IC base=+0.139)

- **PATRÓN** `volumen_regimen` > `1.061` → IC=+0.143 (n=2054)

  - _Acción_: Kelly boost +0.71€ cuando `volumen_regimen` > 1.061 (IC base=+0.139)

- **PATRÓN** `volumen_pendiente_norm` > `0.2742` → IC=+0.188 (n=632)

  - _Acción_: Kelly boost +0.94€ cuando `volumen_pendiente_norm` > 0.2742 (IC base=+0.139)

- **PATRÓN** `volumen_spike_ratio` < `2.1825` → IC=+0.145 (n=3924)

  - _Acción_: Kelly boost +0.72€ cuando `volumen_spike_ratio` < 2.1825 (IC base=+0.139)

- **PATRÓN** `volumen_spike_ratio` > `1.5235` → IC=+0.144 (n=3984)

  - _Acción_: Kelly boost +0.72€ cuando `volumen_spike_ratio` > 1.5235 (IC base=+0.139)

- **PATRÓN** `ballena_activa_n` < `233.0` → IC=+0.156 (n=1955)

  - _Acción_: Kelly boost +0.78€ cuando `ballena_activa_n` < 233.0 (IC base=+0.139)

- **PATRÓN** `sigma_h` < `0.0062` → IC=+0.170 (n=3516)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.85€ cuando `sigma_h` < 0.0062 (IC base=+0.147)

- **PATRÓN** `drift_60min` |x|≤ `0.0854` → IC=+0.175 (n=1332)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.87€ cuando `drift_60min` |x|≤ 0.0854 (IC base=+0.147)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.169 (n=1470)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.84€ cuando `hora_utc` > 17.0 (IC base=+0.147)

- **PATRÓN** `ibs_20min` < `0.3219` → IC=+0.233 (n=2659)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3219 (IC base=+0.147)

- **PATRÓN** `sigma_ewma_delta_pct` > `3.0` → IC=+0.148 (n=1876)

  - _Acción_: Kelly boost +0.74€ cuando `sigma_ewma_delta_pct` > 3.0 (IC base=+0.147)

- **PATRÓN** `sigma_ewma_delta_pct` < `6.188` → IC=+0.151 (n=4076)

  - _Acción_: Kelly boost +0.75€ cuando `sigma_ewma_delta_pct` < 6.188 (IC base=+0.147)

- **PATRÓN** `volumen_regimen` < `1.0383` → IC=+0.158 (n=3509)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_regimen` < 1.0383 (IC base=+0.147)

- **PATRÓN** `volumen_pendiente_norm` > `0.2224` → IC=+0.202 (n=732)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2224 (IC base=+0.147)

- **PATRÓN** `volumen_spike_ratio` > `2.1428` → IC=+0.160 (n=1757)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_spike_ratio` > 2.1428 (IC base=+0.147)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.149 (n=5165)

  - _Acción_: Kelly boost +0.74€ cuando `libro_spread` < 0.01 (IC base=+0.147)

- **PATRÓN** `ballena_activa_n` < `211.0` → IC=+0.182 (n=1283)

  - _Acción_: Kelly boost +0.91€ cuando `ballena_activa_n` < 211.0 (IC base=+0.147)

### GBM_LATE_15M_TARDIO#DOGE#15min
- **PATRÓN** `sigma_h` > `0.0121` → IC=+0.243 (n=2073)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0121 (IC base=+0.224)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.234 (n=4797)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.224)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.225 (n=4076)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.224)

- **PATRÓN** `ibs_20min` > `1.0` → IC=+0.297 (n=1700)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 1.0 (IC base=+0.224)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.863` → IC=+0.314 (n=1021)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.863 (IC base=+0.224)

- **PATRÓN** `volumen_pendiente_norm` > `0.351` → IC=+0.241 (n=592)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.351 (IC base=+0.224)

- **PATRÓN** `volumen_spike_ratio` > `2.7823` → IC=+0.241 (n=2031)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.7823 (IC base=+0.224)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.230 (n=5211)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.04 (IC base=+0.224)

- **PATRÓN** `libro_liquidez` > `1888.3184` → IC=+0.238 (n=2071)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1888.3184 (IC base=+0.224)

- **PATRÓN** `sigma_h` < `0.0083` → IC=+0.249 (n=1951)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0083 (IC base=+0.244)

- **PATRÓN** `sigma_h` > `0.0075` → IC=+0.244 (n=4413)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0075 (IC base=+0.244)

- **PATRÓN** `drift_60min` |x|≤ `0.1864` → IC=+0.258 (n=1942)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1864 (IC base=+0.244)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.264 (n=1666)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.244)

- **PATRÓN** `hora_utc` < `7.0` → IC=+0.247 (n=2019)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 7.0 (IC base=+0.244)

- **PATRÓN** `ibs_20min` < `0.0715` → IC=+0.295 (n=1471)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0715 (IC base=+0.244)

- **PATRÓN** `sigma_ewma_delta_pct` > `8.842` → IC=+0.303 (n=456)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 8.842 (IC base=+0.244)

- **PATRÓN** `volumen_pendiente_norm` > `0.3473` → IC=+0.293 (n=660)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.3473 (IC base=+0.244)

- **PATRÓN** `volumen_spike_ratio` > `3.3086` → IC=+0.262 (n=1426)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 3.3086 (IC base=+0.244)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.249 (n=1987)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.244)

- **PATRÓN** `libro_liquidez` > `1983.798` → IC=+0.255 (n=1470)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1983.798 (IC base=+0.244)

### GBM_LATE_15M_TARDIO#ETH#15min
- **PATRÓN** `sigma_h` < `0.004` → IC=+0.190 (n=1586)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.95€ cuando `sigma_h` < 0.004 (IC base=+0.140)

- **PATRÓN** `drift_60min` |x|≤ `0.3607` → IC=+0.148 (n=4182)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.74€ cuando `drift_60min` |x|≤ 0.3607 (IC base=+0.140)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.151 (n=4933)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.76€ cuando `hora_utc` > 5.0 (IC base=+0.140)

- **PATRÓN** `ibs_20min` > `0.8737` → IC=+0.263 (n=1584)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8737 (IC base=+0.140)

- **PATRÓN** `dist_vwap_pct` > `0.154` → IC=+0.168 (n=2317)

  - _Acción_: Kelly boost +0.84€ cuando `dist_vwap_pct` > 0.154 (IC base=+0.140)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.984` → IC=+0.164 (n=2072)

  - _Acción_: Kelly boost +0.82€ cuando `sigma_ewma_delta_pct` > 2.984 (IC base=+0.140)

- **PATRÓN** `volumen_regimen` < `0.6127` → IC=+0.160 (n=1586)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_regimen` < 0.6127 (IC base=+0.140)

- **PATRÓN** `volumen_pendiente_norm` > `0.2803` → IC=+0.204 (n=629)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2803 (IC base=+0.140)

- **PATRÓN** `volumen_spike_ratio` < `1.5212` → IC=+0.154 (n=2047)

  - _Acción_: Kelly boost +0.77€ cuando `volumen_spike_ratio` < 1.5212 (IC base=+0.140)

- **PATRÓN** `volumen_spike_ratio` > `2.1672` → IC=+0.147 (n=2109)

  - _Acción_: Kelly boost +0.73€ cuando `volumen_spike_ratio` > 2.1672 (IC base=+0.140)

- **PATRÓN** `libro_liquidez` > `5907.3848` → IC=+0.227 (n=2155)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 5907.3848 (IC base=+0.140)

- **PATRÓN** `ballena_activa_n` < `86.0` → IC=+0.144 (n=3087)

  - _Acción_: Kelly boost +0.72€ cuando `ballena_activa_n` < 86.0 (IC base=+0.140)

- **PATRÓN** `sigma_h` < `0.0083` → IC=+0.170 (n=4058)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.85€ cuando `sigma_h` < 0.0083 (IC base=+0.152)

- **PATRÓN** `drift_60min` |x|≤ `0.4638` → IC=+0.162 (n=4057)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.81€ cuando `drift_60min` |x|≤ 0.4638 (IC base=+0.152)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.179 (n=1495)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.89€ cuando `hora_utc` > 17.0 (IC base=+0.152)

- **PATRÓN** `ibs_20min` < `0.7063` → IC=+0.200 (n=4057)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.7063 (IC base=+0.152)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.033` → IC=+0.158 (n=813)

  - _Acción_: Kelly boost +0.79€ cuando `sigma_ewma_delta_pct` > 9.033 (IC base=+0.152)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.031` → IC=+0.155 (n=3548)

  - _Acción_: Kelly boost +0.77€ cuando `sigma_ewma_delta_pct` < 3.031 (IC base=+0.152)

- **PATRÓN** `volumen_regimen` < `0.6808` → IC=+0.165 (n=1786)

  - _Acción_: Kelly boost +0.82€ cuando `volumen_regimen` < 0.6808 (IC base=+0.152)

- **PATRÓN** `volumen_pendiente_norm` > `0.2929` → IC=+0.201 (n=527)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2929 (IC base=+0.152)

- **PATRÓN** `volumen_spike_ratio` < `2.2126` → IC=+0.156 (n=3465)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_spike_ratio` < 2.2126 (IC base=+0.152)

- **PATRÓN** `volumen_spike_ratio` > `1.5326` → IC=+0.158 (n=3517)

  - _Acción_: Kelly boost +0.79€ cuando `volumen_spike_ratio` > 1.5326 (IC base=+0.152)

- **PATRÓN** `libro_liquidez` > `6722.1308` → IC=+0.216 (n=1353)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 6722.1308 (IC base=+0.152)

- **PATRÓN** `ballena_activa_n` < `89.0` → IC=+0.166 (n=2665)

  - _Acción_: Kelly boost +0.83€ cuando `ballena_activa_n` < 89.0 (IC base=+0.152)

### GBM_LATE_15M_TARDIO#SOL#15min
- **PATRÓN** `sigma_h` > `0.01` → IC=+0.145 (n=3226)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.72€ cuando `sigma_h` > 0.01 (IC base=+0.124)

- **PATRÓN** `hora_utc` > `11.0` → IC=+0.152 (n=3419)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.76€ cuando `hora_utc` > 11.0 (IC base=+0.124)

- **PATRÓN** `ibs_20min` > `0.7` → IC=+0.257 (n=3228)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.7 (IC base=+0.124)

- **PATRÓN** `dist_vwap_pct` > `0.8171` → IC=+0.194 (n=1061)

  - _Acción_: Kelly boost +0.97€ cuando `dist_vwap_pct` > 0.8171 (IC base=+0.124)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.199` → IC=+0.272 (n=1227)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.199 (IC base=+0.124)

- **PATRÓN** `volumen_regimen` < `0.8677` → IC=+0.135 (n=3222)

  - _Acción_: Kelly boost +0.67€ cuando `volumen_regimen` < 0.8677 (IC base=+0.124)

- **PATRÓN** `volumen_pendiente_norm` < `0.1024` → IC=+0.125 (n=4602)

  - _Acción_: Kelly boost +0.62€ cuando `volumen_pendiente_norm` < 0.1024 (IC base=+0.124)

- **PATRÓN** `volumen_pendiente_norm` > `0.2816` → IC=+0.156 (n=605)

  - _Acción_: Kelly boost +0.78€ cuando `volumen_pendiente_norm` > 0.2816 (IC base=+0.124)

- **PATRÓN** `volumen_spike_ratio` < `2.5244` → IC=+0.128 (n=4723)

  - _Acción_: Kelly boost +0.64€ cuando `volumen_spike_ratio` < 2.5244 (IC base=+0.124)

- **PATRÓN** `libro_liquidez` > `2459.7852` → IC=+0.225 (n=2191)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2459.7852 (IC base=+0.124)

- **PATRÓN** `sigma_h` < `0.0113` → IC=+0.160 (n=3988)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.80€ cuando `sigma_h` < 0.0113 (IC base=+0.137)

- **PATRÓN** `drift_60min` |x|≤ `0.1428` → IC=+0.153 (n=1510)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.76€ cuando `drift_60min` |x|≤ 0.1428 (IC base=+0.137)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.150 (n=4664)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.75€ cuando `hora_utc` > 5.0 (IC base=+0.137)

- **PATRÓN** `ibs_20min` < `0.5429` → IC=+0.247 (n=3985)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.5429 (IC base=+0.137)

- **PATRÓN** `dist_vwap_pct` < `0.2291` → IC=+0.152 (n=4189)

  - _Acción_: Kelly boost +0.76€ cuando `dist_vwap_pct` < 0.2291 (IC base=+0.137)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.019` → IC=+0.162 (n=4401)

  - _Acción_: Kelly boost +0.81€ cuando `sigma_ewma_delta_pct` < 3.019 (IC base=+0.137)

- **PATRÓN** `volumen_regimen` < `1.1927` → IC=+0.144 (n=4528)

  - _Acción_: Kelly boost +0.72€ cuando `volumen_regimen` < 1.1927 (IC base=+0.137)

- **PATRÓN** `volumen_pendiente_norm` > `0.2835` → IC=+0.203 (n=584)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2835 (IC base=+0.137)

- **PATRÓN** `volumen_spike_ratio` < `1.4447` → IC=+0.166 (n=1445)

  - _Acción_: Kelly boost +0.83€ cuando `volumen_spike_ratio` < 1.4447 (IC base=+0.137)

- **PATRÓN** `volumen_spike_ratio` > `2.5227` → IC=+0.146 (n=1445)

  - _Acción_: Kelly boost +0.73€ cuando `volumen_spike_ratio` > 2.5227 (IC base=+0.137)

- **PATRÓN** `libro_liquidez` > `2628.0169` → IC=+0.224 (n=1509)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2628.0169 (IC base=+0.137)

### GBM_LATE_15M_TARDIO#XRP#15min
- **PATRÓN** `sigma_h` > `0.0106` → IC=+0.254 (n=4415)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0106 (IC base=+0.237)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.242 (n=4615)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.237)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.240 (n=3951)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.237)

- **PATRÓN** `ibs_20min` > `0.988` → IC=+0.300 (n=1472)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.988 (IC base=+0.237)

- **PATRÓN** `dist_vwap_pct` > `0.2057` → IC=+0.250 (n=2222)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2057 (IC base=+0.237)

- **PATRÓN** `sigma_ewma_delta_pct` > `9.872` → IC=+0.301 (n=801)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 9.872 (IC base=+0.237)

- **PATRÓN** `volumen_regimen` < `1.2153` → IC=+0.238 (n=4415)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.2153 (IC base=+0.237)

- **PATRÓN** `volumen_regimen` > `0.6381` → IC=+0.243 (n=4416)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6381 (IC base=+0.237)

- **PATRÓN** `volumen_pendiente_norm` > `0.2447` → IC=+0.265 (n=761)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2447 (IC base=+0.237)

- **PATRÓN** `volumen_spike_ratio` > `2.5669` → IC=+0.257 (n=1443)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.5669 (IC base=+0.237)

- **PATRÓN** `libro_liquidez` > `2989.613` → IC=+0.239 (n=1472)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2989.613 (IC base=+0.237)

- **PATRÓN** `sigma_h` > `0.0243` → IC=+0.268 (n=1530)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0243 (IC base=+0.245)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.250 (n=4313)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 7.0 (IC base=+0.245)

- **PATRÓN** `ibs_20min` < `0.1406` → IC=+0.302 (n=2016)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.1406 (IC base=+0.245)

- **PATRÓN** `dist_vwap_pct` > `1.1966` → IC=+0.251 (n=581)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.1966 (IC base=+0.245)

- **PATRÓN** `dist_vwap_pct` < `0.2341` → IC=+0.248 (n=4428)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.2341 (IC base=+0.245)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.799` → IC=+0.283 (n=836)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.799 (IC base=+0.245)

- **PATRÓN** `volumen_regimen` < `0.6343` → IC=+0.249 (n=1529)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6343 (IC base=+0.245)

- **PATRÓN** `volumen_regimen` > `1.2193` → IC=+0.267 (n=1528)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2193 (IC base=+0.245)

- **PATRÓN** `volumen_pendiente_norm` > `0.2904` → IC=+0.313 (n=633)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2904 (IC base=+0.245)

- **PATRÓN** `volumen_spike_ratio` > `1.5539` → IC=+0.248 (n=3899)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.5539 (IC base=+0.245)

### GBM_LATE_5M
- **PATRÓN** `sigma_h` < `0.0109` → IC=+0.236 (n=6772)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0109 (IC base=+0.229)

- **PATRÓN** `drift_60min` |x|≤ `0.5407` → IC=+0.237 (n=7689)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.5407 (IC base=+0.229)

- **PATRÓN** `hora_utc` > `5.0` → IC=+0.237 (n=7699)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 5.0 (IC base=+0.229)

- **PATRÓN** `ibs_20min` > `0.9274` → IC=+0.260 (n=2563)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9274 (IC base=+0.229)

- **PATRÓN** `dist_vwap_pct` < `0.4607` → IC=+0.233 (n=5470)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.4607 (IC base=+0.229)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.424` → IC=+0.240 (n=2576)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.424 (IC base=+0.229)

- **PATRÓN** `volumen_regimen` < `0.7037` → IC=+0.237 (n=2407)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.7037 (IC base=+0.229)

- **PATRÓN** `volumen_pendiente_norm` > `0.1648` → IC=+0.242 (n=2147)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1648 (IC base=+0.229)

- **PATRÓN** `volumen_spike_ratio` < `1.4525` → IC=+0.239 (n=2522)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4525 (IC base=+0.229)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.233 (n=5453)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.229)

- **PATRÓN** `libro_liquidez` > `3766.5412` → IC=+0.237 (n=5125)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3766.5412 (IC base=+0.229)

- **PATRÓN** `sigma_h` < `0.0048` → IC=+0.229 (n=1859)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0048 (IC base=+0.210)

- **PATRÓN** `sigma_h` > `0.0076` → IC=+0.212 (n=3714)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0076 (IC base=+0.210)

- **PATRÓN** `drift_60min` |x|≤ `0.5318` → IC=+0.218 (n=5571)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.5318 (IC base=+0.210)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.226 (n=1894)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.210)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.219 (n=2546)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.210)

- **PATRÓN** `ibs_20min` < `0.6122` → IC=+0.214 (n=4903)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6122 (IC base=+0.210)

- **PATRÓN** `dist_vwap_pct` > `0.7179` → IC=+0.215 (n=969)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7179 (IC base=+0.210)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.671` → IC=+0.223 (n=5076)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 3.671 (IC base=+0.210)

- **PATRÓN** `volumen_regimen` < `1.2533` → IC=+0.208 (n=5026)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.2533 (IC base=+0.210)

- **PATRÓN** `volumen_regimen` > `0.7259` → IC=+0.201 (n=4490)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.7259 (IC base=+0.210)

- **PATRÓN** `volumen_pendiente_norm` < `0.0993` → IC=+0.212 (n=5153)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0993 (IC base=+0.210)

- **PATRÓN** `volumen_pendiente_norm` > `0.2275` → IC=+0.211 (n=1125)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2275 (IC base=+0.210)

- **PATRÓN** `volumen_spike_ratio` < `1.5422` → IC=+0.214 (n=2414)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5422 (IC base=+0.210)

- **PATRÓN** `volumen_spike_ratio` > `1.8288` → IC=+0.220 (n=3658)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8288 (IC base=+0.210)

- **PATRÓN** `ballena_activa_n` < `47.0` → IC=+0.235 (n=3667)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 47.0 (IC base=+0.210)

### GBM_LATE_5M#BTC#5min
- **PATRÓN** `sigma_h` < `0.006` → IC=+0.281 (n=873)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.006 (IC base=+0.276)

- **PATRÓN** `drift_60min` |x|≤ `0.0876` → IC=+0.302 (n=331)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0876 (IC base=+0.276)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.284 (n=1053)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 4.0 (IC base=+0.276)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.278 (n=995)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 17.0 (IC base=+0.276)

- **PATRÓN** `ibs_20min` < `0.4661` → IC=+0.292 (n=662)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4661 (IC base=+0.276)

- **PATRÓN** `dist_vwap_pct` < `0.3329` → IC=+0.287 (n=1009)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.3329 (IC base=+0.276)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.096` → IC=+0.307 (n=112)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 10.096 (IC base=+0.276)

- **PATRÓN** `volumen_regimen` < `1.0839` → IC=+0.277 (n=873)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.0839 (IC base=+0.276)

- **PATRÓN** `volumen_regimen` > `0.8759` → IC=+0.287 (n=661)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.8759 (IC base=+0.276)

- **PATRÓN** `volumen_pendiente_norm` > `0.2846` → IC=+0.343 (n=144)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2846 (IC base=+0.276)

- **PATRÓN** `volumen_spike_ratio` < `2.497` → IC=+0.286 (n=987)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.497 (IC base=+0.276)

- **PATRÓN** `volumen_spike_ratio` > `1.4175` → IC=+0.277 (n=987)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.4175 (IC base=+0.276)

- **PATRÓN** `libro_liquidez` > `14917.3247` → IC=+0.288 (n=450)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 14917.3247 (IC base=+0.276)

- **PATRÓN** `sigma_h` < `0.0033` → IC=+0.258 (n=531)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0033 (IC base=+0.170)

- **PATRÓN** `drift_60min` |x|≤ `0.3934` → IC=+0.185 (n=1580)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.93€ cuando `drift_60min` |x|≤ 0.3934 (IC base=+0.170)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.214 (n=586)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.170)

- **PATRÓN** `hora_utc` < `5.0` → IC=+0.172 (n=596)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.86€ cuando `hora_utc` < 5.0 (IC base=+0.170)

- **PATRÓN** `ibs_20min` < `0.1379` → IC=+0.190 (n=695)

  - _Acción_: Kelly boost +0.95€ cuando `ibs_20min` < 0.1379 (IC base=+0.170)

- **PATRÓN** `dist_vwap_pct` > `0.7048` → IC=+0.178 (n=150)

  - _Acción_: Kelly boost +0.89€ cuando `dist_vwap_pct` > 0.7048 (IC base=+0.170)

- **PATRÓN** `sigma_ewma_delta_pct` < `6.361` → IC=+0.189 (n=1555)

  - _Acción_: Kelly boost +0.95€ cuando `sigma_ewma_delta_pct` < 6.361 (IC base=+0.170)

- **PATRÓN** `volumen_regimen` < `1.0935` → IC=+0.185 (n=1391)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_regimen` < 1.0935 (IC base=+0.170)

- **PATRÓN** `volumen_pendiente_norm` > `0.1523` → IC=+0.187 (n=484)

  - _Acción_: Kelly boost +0.94€ cuando `volumen_pendiente_norm` > 0.1523 (IC base=+0.170)

- **PATRÓN** `volumen_spike_ratio` < `2.508` → IC=+0.176 (n=1573)

  - _Acción_: Kelly boost +0.88€ cuando `volumen_spike_ratio` < 2.508 (IC base=+0.170)

- **PATRÓN** `volumen_spike_ratio` > `1.8103` → IC=+0.173 (n=1048)

  - _Acción_: Kelly boost +0.87€ cuando `volumen_spike_ratio` > 1.8103 (IC base=+0.170)

- **PATRÓN** `ballena_activa_n` < `703.0` → IC=+0.186 (n=1536)

  - _Acción_: Kelly boost +0.93€ cuando `ballena_activa_n` < 703.0 (IC base=+0.170)

### GBM_LATE_5M#DOGE#5min
- **PATRÓN** `sigma_h` > `0.0096` → IC=+0.230 (n=761)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0096 (IC base=+0.213)

- **PATRÓN** `drift_60min` |x|≤ `0.6184` → IC=+0.220 (n=1140)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.6184 (IC base=+0.213)

- **PATRÓN** `hora_utc` > `7.0` → IC=+0.226 (n=1083)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 7.0 (IC base=+0.213)

- **PATRÓN** `ibs_20min` < `0.7044` → IC=+0.219 (n=760)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.7044 (IC base=+0.213)

- **PATRÓN** `ibs_20min` > `0.9859` → IC=+0.254 (n=380)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9859 (IC base=+0.213)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.228` → IC=+0.251 (n=419)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.228 (IC base=+0.213)

- **PATRÓN** `volumen_pendiente_norm` > `0.2054` → IC=+0.252 (n=316)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2054 (IC base=+0.213)

- **PATRÓN** `volumen_spike_ratio` < `2.8202` → IC=+0.213 (n=1000)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.8202 (IC base=+0.213)

- **PATRÓN** `volumen_spike_ratio` > `1.7971` → IC=+0.218 (n=1015)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.7971 (IC base=+0.213)

- **PATRÓN** `libro_liquidez` > `2434.2596` → IC=+0.236 (n=760)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2434.2596 (IC base=+0.213)

- **PATRÓN** `sigma_h` > `0.0087` → IC=+0.327 (n=137)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0087 (IC base=+0.306)

- **PATRÓN** `hora_utc` > `3.0` → IC=+0.331 (n=158)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 3.0 (IC base=+0.306)

- **PATRÓN** `ibs_20min` < `0.6296` → IC=+0.325 (n=135)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6296 (IC base=+0.306)

- **PATRÓN** `ibs_20min` > `0.1941` → IC=+0.306 (n=153)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.1941 (IC base=+0.306)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.938` → IC=+0.357 (n=19)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.938 (IC base=+0.306)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.902` → IC=+0.315 (n=149)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 2.902 (IC base=+0.306)

- **PATRÓN** `volumen_pendiente_norm` < `0.2021` → IC=+0.339 (n=153)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.2021 (IC base=+0.306)

- **PATRÓN** `volumen_spike_ratio` < `2.2365` → IC=+0.308 (n=102)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.2365 (IC base=+0.306)

- **PATRÓN** `volumen_spike_ratio` > `3.2852` → IC=+0.349 (n=51)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 3.2852 (IC base=+0.306)

- **PATRÓN** `libro_liquidez` > `2407.5596` → IC=+0.349 (n=137)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 2407.5596 (IC base=+0.306)

### GBM_LATE_5M#ETH#5min
- **PATRÓN** `sigma_h` < `0.0087` → IC=+0.223 (n=2099)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0087 (IC base=+0.216)

- **PATRÓN** `drift_60min` |x|≤ `0.4737` → IC=+0.223 (n=2098)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.4737 (IC base=+0.216)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.246 (n=729)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.216)

- **PATRÓN** `ibs_20min` < `0.4664` → IC=+0.232 (n=1399)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.4664 (IC base=+0.216)

- **PATRÓN** `ibs_20min` > `0.8311` → IC=+0.218 (n=700)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.8311 (IC base=+0.216)

- **PATRÓN** `dist_vwap_pct` < `0.2336` → IC=+0.227 (n=1875)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.2336 (IC base=+0.216)

- **PATRÓN** `sigma_ewma_delta_pct` < `6.23` → IC=+0.222 (n=2134)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 6.23 (IC base=+0.216)

- **PATRÓN** `volumen_regimen` < `0.8614` → IC=+0.218 (n=1399)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8614 (IC base=+0.216)

- **PATRÓN** `volumen_regimen` > `1.0643` → IC=+0.221 (n=951)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.0643 (IC base=+0.216)

- **PATRÓN** `volumen_pendiente_norm` < `0.098` → IC=+0.218 (n=1950)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.098 (IC base=+0.216)

- **PATRÓN** `volumen_pendiente_norm` > `0.0729` → IC=+0.217 (n=876)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0729 (IC base=+0.216)

- **PATRÓN** `volumen_spike_ratio` < `1.4029` → IC=+0.235 (n=684)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4029 (IC base=+0.216)

- **PATRÓN** `volumen_spike_ratio` > `1.4939` → IC=+0.217 (n=1831)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.4939 (IC base=+0.216)

- **PATRÓN** `sigma_h` < `0.0045` → IC=+0.249 (n=568)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0045 (IC base=+0.204)

- **PATRÓN** `drift_60min` |x|≤ `0.5101` → IC=+0.217 (n=1695)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.5101 (IC base=+0.204)

- **PATRÓN** `hora_utc` > `16.0` → IC=+0.213 (n=628)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 16.0 (IC base=+0.204)

- **PATRÓN** `hora_utc` < `10.0` → IC=+0.215 (n=1136)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 10.0 (IC base=+0.204)

- **PATRÓN** `ibs_20min` > `0.0853` → IC=+0.210 (n=1696)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.0853 (IC base=+0.204)

- **PATRÓN** `dist_vwap_pct` > `0.7273` → IC=+0.219 (n=333)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7273 (IC base=+0.204)

- **PATRÓN** `volumen_regimen` < `1.2534` → IC=+0.209 (n=1695)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.2534 (IC base=+0.204)

- **PATRÓN** `volumen_regimen` > `0.717` → IC=+0.208 (n=1514)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.717 (IC base=+0.204)

- **PATRÓN** `volumen_pendiente_norm` > `0.0731` → IC=+0.226 (n=699)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.0731 (IC base=+0.204)

- **PATRÓN** `volumen_spike_ratio` < `2.4742` → IC=+0.205 (n=1660)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.4742 (IC base=+0.204)

- **PATRÓN** `volumen_spike_ratio` > `1.7689` → IC=+0.207 (n=1107)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.7689 (IC base=+0.204)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.207 (n=2189)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.204)

- **PATRÓN** `libro_liquidez` > `6966.5244` → IC=+0.216 (n=1514)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 6966.5244 (IC base=+0.204)

- **PATRÓN** `ballena_activa_n` < `96.0` → IC=+0.208 (n=1687)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 96.0 (IC base=+0.204)

### GBM_LATE_5M#SOL#5min
- **PATRÓN** `sigma_h` < `0.0105` → IC=+0.238 (n=906)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0105 (IC base=+0.226)

- **PATRÓN** `sigma_h` > `0.0135` → IC=+0.234 (n=453)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0135 (IC base=+0.226)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.256 (n=1218)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.226)

- **PATRÓN** `hora_utc` < `14.0` → IC=+0.227 (n=1241)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 14.0 (IC base=+0.226)

- **PATRÓN** `ibs_20min` > `0.9877` → IC=+0.304 (n=453)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.9877 (IC base=+0.226)

- **PATRÓN** `dist_vwap_pct` > `1.0956` → IC=+0.247 (n=279)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.0956 (IC base=+0.226)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.124` → IC=+0.280 (n=344)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.124 (IC base=+0.226)

- **PATRÓN** `volumen_regimen` < `0.6403` → IC=+0.256 (n=453)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.6403 (IC base=+0.226)

- **PATRÓN** `volumen_regimen` > `1.2434` → IC=+0.228 (n=453)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 1.2434 (IC base=+0.226)

- **PATRÓN** `volumen_pendiente_norm` < `0.1062` → IC=+0.229 (n=1249)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.1062 (IC base=+0.226)

- **PATRÓN** `volumen_pendiente_norm` > `0.2767` → IC=+0.255 (n=202)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.2767 (IC base=+0.226)

- **PATRÓN** `volumen_spike_ratio` < `2.5172` → IC=+0.234 (n=1325)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.5172 (IC base=+0.226)

- **PATRÓN** `libro_spread` < `0.02` → IC=+0.230 (n=1556)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.02 (IC base=+0.226)

- **PATRÓN** `libro_liquidez` > `3376.312` → IC=+0.250 (n=1214)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3376.312 (IC base=+0.226)

- **PATRÓN** `sigma_h` > `0.0089` → IC=+0.247 (n=953)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0089 (IC base=+0.235)

- **PATRÓN** `drift_60min` |x|≤ `0.5327` → IC=+0.239 (n=937)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.5327 (IC base=+0.235)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.237 (n=976)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.235)

- **PATRÓN** `hora_utc` < `10.0` → IC=+0.251 (n=742)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 10.0 (IC base=+0.235)

- **PATRÓN** `ibs_20min` < `0.6463` → IC=+0.260 (n=937)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.6463 (IC base=+0.235)

- **PATRÓN** `dist_vwap_pct` < `0.912` → IC=+0.238 (n=1140)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.912 (IC base=+0.235)

- **PATRÓN** `sigma_ewma_delta_pct` < `3.069` → IC=+0.254 (n=1003)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 3.069 (IC base=+0.235)

- **PATRÓN** `volumen_regimen` < `1.2633` → IC=+0.237 (n=1065)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 1.2633 (IC base=+0.235)

- **PATRÓN** `volumen_regimen` > `0.6604` → IC=+0.236 (n=1065)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6604 (IC base=+0.235)

- **PATRÓN** `volumen_pendiente_norm` < `0.0809` → IC=+0.244 (n=914)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.0809 (IC base=+0.235)

- **PATRÓN** `volumen_spike_ratio` < `1.4801` → IC=+0.241 (n=346)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.4801 (IC base=+0.235)

- **PATRÓN** `volumen_spike_ratio` > `1.8739` → IC=+0.254 (n=692)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 1.8739 (IC base=+0.235)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.247 (n=1229)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.235)

- **PATRÓN** `libro_liquidez` > `3634.7094` → IC=+0.249 (n=951)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3634.7094 (IC base=+0.235)

### GBM_LATE_60M
- **PATRÓN** `sigma_h` < `0.0044` → IC=+0.141 (n=1032)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.71€ cuando `sigma_h` < 0.0044 (IC base=+0.085)

- **PATRÓN** `ibs_20min` > `0.5523` → IC=+0.165 (n=2683)

  - _Acción_: Kelly boost +0.83€ cuando `ibs_20min` > 0.5523 (IC base=+0.085)

- **PATRÓN** `dist_vwap_pct` > `0.1622` → IC=+0.164 (n=1358)

  - _Acción_: Kelly boost +0.82€ cuando `dist_vwap_pct` > 0.1622 (IC base=+0.085)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.239` → IC=+0.152 (n=651)

  - _Acción_: Kelly boost +0.76€ cuando `sigma_ewma_delta_pct` > 10.239 (IC base=+0.085)

- **PATRÓN** `sigma_h` > `0.0071` → IC=+0.127 (n=1683)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.63€ cuando `sigma_h` > 0.0071 (IC base=+0.107)

- **PATRÓN** `ibs_20min` < `0.5775` → IC=+0.186 (n=2448)

  - _Acción_: Kelly boost +0.93€ cuando `ibs_20min` < 0.5775 (IC base=+0.107)

- **PATRÓN** `sigma_ewma_delta_pct` > `2.538` → IC=+0.140 (n=1095)

  - _Acción_: Kelly boost +0.70€ cuando `sigma_ewma_delta_pct` > 2.538 (IC base=+0.107)

- **PATRÓN** `volumen_pendiente_norm` > `0.1537` → IC=+0.197 (n=690)

  - _Acción_: Kelly boost +0.98€ cuando `volumen_pendiente_norm` > 0.1537 (IC base=+0.107)

- **PATRÓN** `volumen_spike_ratio` < `2.2044` → IC=+0.128 (n=2080)

  - _Acción_: Kelly boost +0.64€ cuando `volumen_spike_ratio` < 2.2044 (IC base=+0.107)

- **PATRÓN** `volumen_spike_ratio` > `1.5231` → IC=+0.126 (n=2111)

  - _Acción_: Kelly boost +0.63€ cuando `volumen_spike_ratio` > 1.5231 (IC base=+0.107)

### GBM_LATE_60M#BTC#60min
- **FILTRO** `ibs_20min` < `0.5664` → IC=-0.121 (n=357)

  - _Acción_: SKIP cuando `ibs_20min` < 0.5664
  - _Potencial_: sin este filtro IC_bueno=+0.160 (n=725)

- **PATRÓN** `sigma_h` < `0.003` → IC=+0.190 (n=282)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.95€ cuando `sigma_h` < 0.003 (IC base=+0.067)

- **PATRÓN** `ibs_20min` > `0.5664` → IC=+0.160 (n=725)

  - _Acción_: Kelly boost +0.80€ cuando `ibs_20min` > 0.5664 (IC base=+0.067)

- **PATRÓN** `dist_vwap_pct` > `0.3158` → IC=+0.186 (n=250)

  - _Acción_: Kelly boost +0.93€ cuando `dist_vwap_pct` > 0.3158 (IC base=+0.067)

- **PATRÓN** `ibs_20min` < `0.0617` → IC=+0.247 (n=342)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0617 (IC base=+0.055)

- **PATRÓN** `volumen_pendiente_norm` > `0.2123` → IC=+0.160 (n=157)

  - _Acción_: Kelly boost +0.80€ cuando `volumen_pendiente_norm` > 0.2123 (IC base=+0.055)

### GBM_LATE_60M#ETH#60min
- **FILTRO** `ibs_20min` > `0.4848` → IC=-0.123 (n=287)

  - _Acción_: SKIP cuando `ibs_20min` > 0.4848
  - _Potencial_: sin este filtro IC_bueno=+0.158 (n=559)

- **PATRÓN** `sigma_h` < `0.0044` → IC=+0.160 (n=392)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.80€ cuando `sigma_h` < 0.0044 (IC base=+0.067)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.133 (n=336)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.67€ cuando `hora_utc` > 17.0 (IC base=+0.067)

- **PATRÓN** `ibs_20min` > `0.5217` → IC=+0.162 (n=762)

  - _Acción_: Kelly boost +0.81€ cuando `ibs_20min` > 0.5217 (IC base=+0.067)

- **PATRÓN** `dist_vwap_pct` > `0.1912` → IC=+0.163 (n=363)

  - _Acción_: Kelly boost +0.82€ cuando `dist_vwap_pct` > 0.1912 (IC base=+0.067)

- **PATRÓN** `sigma_ewma_delta_pct` > `12.029` → IC=+0.175 (n=186)

  - _Acción_: Kelly boost +0.88€ cuando `sigma_ewma_delta_pct` > 12.029 (IC base=+0.067)

- **PATRÓN** `ibs_20min` < `0.3105` → IC=+0.228 (n=424)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.3105 (IC base=+0.050)

- **PATRÓN** `volumen_pendiente_norm` > `0.2668` → IC=+0.137 (n=89)

  - _Acción_: Kelly boost +0.69€ cuando `volumen_pendiente_norm` > 0.2668 (IC base=+0.050)

### GBM_LATE_60M#SOL#60min
- **PATRÓN** `ibs_20min` > `0.7143` → IC=+0.148 (n=657)

  - _Acción_: Kelly boost +0.74€ cuando `ibs_20min` > 0.7143 (IC base=+0.044)

- **PATRÓN** `dist_vwap_pct` > `0.7683` → IC=+0.165 (n=234)

  - _Acción_: Kelly boost +0.83€ cuando `dist_vwap_pct` > 0.7683 (IC base=+0.044)

- **PATRÓN** `sigma_h` < `0.0102` → IC=+0.179 (n=453)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.90€ cuando `sigma_h` < 0.0102 (IC base=+0.100)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.129 (n=243)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.64€ cuando `hora_utc` > 17.0 (IC base=+0.100)

- **PATRÓN** `ibs_20min` < `0.5098` → IC=+0.197 (n=648)

  - _Acción_: Kelly boost +0.98€ cuando `ibs_20min` < 0.5098 (IC base=+0.100)

- **PATRÓN** `dist_vwap_pct` < `0.2251` → IC=+0.151 (n=642)

  - _Acción_: Kelly boost +0.75€ cuando `dist_vwap_pct` < 0.2251 (IC base=+0.100)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.01` → IC=+0.252 (n=103)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 6.01 (IC base=+0.100)

- **PATRÓN** `volumen_regimen` > `1.1136` → IC=+0.188 (n=216)

  - _Acción_: Kelly boost +0.94€ cuando `volumen_regimen` > 1.1136 (IC base=+0.100)

- **PATRÓN** `volumen_pendiente_norm` > `0.2789` → IC=+0.194 (n=83)

  - _Acción_: Kelly boost +0.97€ cuando `volumen_pendiente_norm` > 0.2789 (IC base=+0.100)

- **PATRÓN** `volumen_spike_ratio` > `1.8988` → IC=+0.137 (n=411)

  - _Acción_: Kelly boost +0.68€ cuando `volumen_spike_ratio` > 1.8988 (IC base=+0.100)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.124 (n=344)

  - _Acción_: Kelly boost +0.62€ cuando `libro_spread` < 0.03 (IC base=+0.100)

### GBM_LATE_60M#XRP#60min
- **PATRÓN** `sigma_h` > `0.0142` → IC=+0.411 (n=54)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0142 (IC base=+0.304)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.380 (n=48)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.304)

- **PATRÓN** `ibs_20min` < `0.9231` → IC=+0.319 (n=103)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.9231 (IC base=+0.304)

- **PATRÓN** `ibs_20min` > `0.5696` → IC=+0.340 (n=117)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.5696 (IC base=+0.304)

- **PATRÓN** `dist_vwap_pct` > `0.4636` → IC=+0.384 (n=67)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.4636 (IC base=+0.304)

- **PATRÓN** `sigma_ewma_delta_pct` < `2.738` → IC=+0.310 (n=93)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 2.738 (IC base=+0.304)

- **PATRÓN** `volumen_regimen` < `0.8763` → IC=+0.315 (n=79)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8763 (IC base=+0.304)

- **PATRÓN** `volumen_regimen` > `0.6557` → IC=+0.313 (n=105)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.6557 (IC base=+0.304)

- **PATRÓN** `volumen_pendiente_norm` > `0.1841` → IC=+0.375 (n=30)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1841 (IC base=+0.304)

- **PATRÓN** `volumen_spike_ratio` < `2.9416` → IC=+0.329 (n=115)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 2.9416 (IC base=+0.304)

- **PATRÓN** `libro_spread` < `0.07` → IC=+0.320 (n=131)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.07 (IC base=+0.304)

- **PATRÓN** `libro_liquidez` > `1597.9312` → IC=+0.378 (n=39)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1597.9312 (IC base=+0.304)

- **PATRÓN** `sigma_h` < `0.0109` → IC=+0.326 (n=90)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0109 (IC base=+0.328)

- **PATRÓN** `sigma_h` > `0.0085` → IC=+0.331 (n=134)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0085 (IC base=+0.328)

- **PATRÓN** `hora_utc` > `8.0` → IC=+0.356 (n=123)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 8.0 (IC base=+0.328)

- **PATRÓN** `ibs_20min` < `0.0774` → IC=+0.351 (n=45)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` < 0.0774 (IC base=+0.328)

- **PATRÓN** `ibs_20min` > `0.2955` → IC=+0.346 (n=89)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.2955 (IC base=+0.328)

- **PATRÓN** `sigma_ewma_delta_pct` > `4.769` → IC=+0.402 (n=39)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 4.769 (IC base=+0.328)

- **PATRÓN** `volumen_regimen` > `0.8258` → IC=+0.379 (n=89)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` > 0.8258 (IC base=+0.328)

- **PATRÓN** `volumen_pendiente_norm` > `0.1731` → IC=+0.407 (n=41)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1731 (IC base=+0.328)

- **PATRÓN** `volumen_spike_ratio` < `1.501` → IC=+0.391 (n=44)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.501 (IC base=+0.328)

- **PATRÓN** `volumen_spike_ratio` > `3.2681` → IC=+0.348 (n=44)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 3.2681 (IC base=+0.328)

- **PATRÓN** `libro_spread` < `0.05` → IC=+0.340 (n=79)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.05 (IC base=+0.328)

- **PATRÓN** `libro_liquidez` > `1599.4` → IC=+0.351 (n=45)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 1599.4 (IC base=+0.328)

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

- **FILTRO** `sigma_ewma_delta_pct` > `9.288` → IC=-0.281 (n=30)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 9.288
  - _Potencial_: sin este filtro IC_bueno=-0.256 (n=375)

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

- **FILTRO** `drift_60min` |x|> `0.0903` → IC=-0.315 (n=79)
  - _Por qué funciona_: drift fuerte en 1h → el movimiento ya está priceado en Polymarket; edge agotado
  - _Acción_: SKIP cuando `drift_60min` |x|> 0.0903
  - _Potencial_: sin este filtro IC_bueno=-0.171 (n=80)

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
- **FILTRO** `drift_60min` |x|> `0.2333` → IC=-0.325 (n=38)
  - _Por qué funciona_: drift fuerte en 1h → el movimiento ya está priceado en Polymarket; edge agotado
  - _Acción_: SKIP cuando `drift_60min` |x|> 0.2333
  - _Potencial_: sin este filtro IC_bueno=-0.218 (n=115)

- **FILTRO** `ibs_20min` < `0.2708` → IC=-0.327 (n=50)

  - _Acción_: SKIP cuando `ibs_20min` < 0.2708
  - _Potencial_: sin este filtro IC_bueno=-0.207 (n=104)

- **FILTRO** `volumen_pendiente_norm` > `0.1299` → IC=-0.284 (n=35)

  - _Acción_: SKIP cuando `volumen_pendiente_norm` > 0.1299
  - _Potencial_: sin este filtro IC_bueno=-0.237 (n=93)

- **FILTRO** `sigma_ewma_delta_pct` > `4.698` → IC=-0.389 (n=16)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 4.698
  - _Potencial_: sin este filtro IC_bueno=-0.182 (n=64)

- **FILTRO** `volumen_regimen` < `0.9169` → IC=-0.455 (n=20)

  - _Acción_: SKIP cuando `volumen_regimen` < 0.9169
  - _Potencial_: sin este filtro IC_bueno=-0.145 (n=60)

- **FILTRO** `libro_spread` > `0.06` → IC=-0.324 (n=15)

  - _Acción_: SKIP cuando `libro_spread` > 0.06
  - _Potencial_: sin este filtro IC_bueno=-0.202 (n=65)

### GBM_LATE_60M_PYCONFIRMADO
- **PATRÓN** `sigma_h` > `0.0104` → IC=+0.272 (n=331)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0104 (IC base=+0.166)

- **PATRÓN** `hora_utc` > `16.0` → IC=+0.192 (n=453)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.96€ cuando `hora_utc` > 16.0 (IC base=+0.166)

- **PATRÓN** `ibs_20min` > `0.68` → IC=+0.203 (n=993)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.68 (IC base=+0.166)

- **PATRÓN** `dist_vwap_pct` > `0.9043` → IC=+0.311 (n=162)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.9043 (IC base=+0.166)

- **PATRÓN** `sigma_ewma_delta_pct` > `10.088` → IC=+0.188 (n=238)

  - _Acción_: Kelly boost +0.94€ cuando `sigma_ewma_delta_pct` > 10.088 (IC base=+0.166)

- **PATRÓN** `volumen_regimen` < `0.6195` → IC=+0.186 (n=323)

  - _Acción_: Kelly boost +0.93€ cuando `volumen_regimen` < 0.6195 (IC base=+0.166)

- **PATRÓN** `volumen_regimen` > `1.1911` → IC=+0.180 (n=323)

  - _Acción_: Kelly boost +0.90€ cuando `volumen_regimen` > 1.1911 (IC base=+0.166)

- **PATRÓN** `volumen_pendiente_norm` < `0.2149` → IC=+0.183 (n=989)

  - _Acción_: Kelly boost +0.92€ cuando `volumen_pendiente_norm` < 0.2149 (IC base=+0.166)

- **PATRÓN** `volumen_spike_ratio` < `1.5232` → IC=+0.201 (n=389)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.5232 (IC base=+0.166)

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

- **PATRÓN** `ibs_20min` < `0.2563` → IC=+0.136 (n=473)

  - _Acción_: Kelly boost +0.68€ cuando `ibs_20min` < 0.2563 (IC base=+0.074)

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
- **FILTRO** `ibs_20min` > `0.0556` → IC=-0.226 (n=122)

  - _Acción_: SKIP cuando `ibs_20min` > 0.0556
  - _Potencial_: sin este filtro IC_bueno=+0.068 (n=123)

- **PATRÓN** `sigma_h` > `0.0127` → IC=+0.351 (n=119)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0127 (IC base=+0.278)

- **PATRÓN** `hora_utc` > `8.0` → IC=+0.299 (n=321)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 8.0 (IC base=+0.278)

- **PATRÓN** `ibs_20min` > `0.6132` → IC=+0.297 (n=357)

  - _Acción_: Kelly boost +1.00€ cuando `ibs_20min` > 0.6132 (IC base=+0.278)

- **PATRÓN** `dist_vwap_pct` > `1.0279` → IC=+0.397 (n=66)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 1.0279 (IC base=+0.278)

- **PATRÓN** `sigma_ewma_delta_pct` > `7.006` → IC=+0.354 (n=108)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 7.006 (IC base=+0.278)

- **PATRÓN** `volumen_regimen` < `0.8033` → IC=+0.297 (n=239)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_regimen` < 0.8033 (IC base=+0.278)

- **PATRÓN** `volumen_pendiente_norm` < `0.2155` → IC=+0.306 (n=333)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` < 0.2155 (IC base=+0.278)

- **PATRÓN** `volumen_pendiente_norm` > `0.1572` → IC=+0.312 (n=94)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_pendiente_norm` > 0.1572 (IC base=+0.278)

- **PATRÓN** `volumen_spike_ratio` < `1.498` → IC=+0.336 (n=132)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` < 1.498 (IC base=+0.278)

- **PATRÓN** `volumen_spike_ratio` > `2.4323` → IC=+0.324 (n=100)

  - _Acción_: Kelly boost +1.00€ cuando `volumen_spike_ratio` > 2.4323 (IC base=+0.278)

### LATE_WINDOW_5MIN
- **FILTRO** `es_ntm_5min` < `1.0` → IC=-0.132 (n=17)

  - _Acción_: SKIP cuando `es_ntm_5min` < 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.315 (n=220)

- **PATRÓN** `drift_ventana_pct` |x|> `0.5556` → IC=+0.362 (n=56)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.5556 (IC base=+0.322)

- **PATRÓN** `elapsed_s` > `231.9` → IC=+0.398 (n=57)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 231.9 (IC base=+0.322)

- **PATRÓN** `drift_15min` |x|≤ `1.1328` → IC=+0.379 (n=56)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 1.1328 (IC base=+0.322)

- **PATRÓN** `drift_60min` |x|≤ `0.6678` → IC=+0.395 (n=112)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.6678 (IC base=+0.322)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.374 (n=189)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.322)

- **PATRÓN** `ballena_activa_n` < `1028.0` → IC=+0.431 (n=56)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 1028.0 (IC base=+0.322)

- **PATRÓN** `drift_ventana_pct` |x|> `0.4517` → IC=+0.323 (n=60)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.4517 (IC base=+0.282)

- **PATRÓN** `elapsed_s` > `225.0` → IC=+0.355 (n=81)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 225.0 (IC base=+0.282)

- **PATRÓN** `drift_15min` |x|≤ `2.3682` → IC=+0.311 (n=157)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 2.3682 (IC base=+0.282)

- **PATRÓN** `drift_60min` |x|≤ `1.0052` → IC=+0.305 (n=157)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 1.0052 (IC base=+0.282)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.315 (n=220)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.282)

- **PATRÓN** `ballena_activa_n` < `1282.0` → IC=+0.359 (n=119)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 1282.0 (IC base=+0.282)

### LATE_WINDOW_5MIN#BTC#5min
- **FILTRO** `es_ntm_5min` < `1.0` → IC=-0.132 (n=17)

  - _Acción_: SKIP cuando `es_ntm_5min` < 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.315 (n=220)

- **PATRÓN** `drift_ventana_pct` |x|> `0.5556` → IC=+0.362 (n=56)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.5556 (IC base=+0.322)

- **PATRÓN** `elapsed_s` > `231.9` → IC=+0.398 (n=57)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 231.9 (IC base=+0.322)

- **PATRÓN** `drift_15min` |x|≤ `1.1328` → IC=+0.379 (n=56)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 1.1328 (IC base=+0.322)

- **PATRÓN** `drift_60min` |x|≤ `0.6678` → IC=+0.395 (n=112)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.6678 (IC base=+0.322)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.374 (n=189)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.322)

- **PATRÓN** `ballena_activa_n` < `1028.0` → IC=+0.431 (n=56)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 1028.0 (IC base=+0.322)

- **PATRÓN** `drift_ventana_pct` |x|> `0.4517` → IC=+0.323 (n=60)

  - _Acción_: Kelly boost +1.00€ cuando `drift_ventana_pct` |x|> 0.4517 (IC base=+0.282)

- **PATRÓN** `elapsed_s` > `225.0` → IC=+0.355 (n=81)

  - _Acción_: Kelly boost +1.00€ cuando `elapsed_s` > 225.0 (IC base=+0.282)

- **PATRÓN** `drift_15min` |x|≤ `2.3682` → IC=+0.311 (n=157)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 2.3682 (IC base=+0.282)

- **PATRÓN** `drift_60min` |x|≤ `1.0052` → IC=+0.305 (n=157)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 1.0052 (IC base=+0.282)

- **PATRÓN** `es_ntm_5min` > `1.0` → IC=+0.315 (n=220)

  - _Acción_: Kelly boost +1.00€ cuando `es_ntm_5min` > 1.0 (IC base=+0.282)

- **PATRÓN** `ballena_activa_n` < `1282.0` → IC=+0.359 (n=119)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 1282.0 (IC base=+0.282)

### LIQUIDACIONES_15M
- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.184 (n=17)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.089 (n=302)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.333 (n=16)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.080 (n=303)

- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.152 (n=21)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.038 (n=1910)

### LIQUIDACIONES_15M#BNB#15min
- **PATRÓN** `liq_n` > `2.0` → IC=+0.189 (n=104)

  - _Acción_: Kelly boost +0.94€ cuando `liq_n` > 2.0 (IC base=+0.090)

- **PATRÓN** `liq_usd_total` > `1269.17` → IC=+0.150 (n=98)

  - _Acción_: Kelly boost +0.75€ cuando `liq_usd_total` > 1269.17 (IC base=+0.090)

- **PATRÓN** `libro_spread` < `0.03` → IC=+0.135 (n=102)

  - _Acción_: Kelly boost +0.67€ cuando `libro_spread` < 0.03 (IC base=+0.090)

### LIQUIDACIONES_15M#DOGE#15min
- **FILTRO** `py_entrada` < `0.5` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `py_entrada` < 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.064 (n=200)

### LIQUIDACIONES_15M#ETH#15min
- **FILTRO** `liq_usd_total` < `1211.34` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_usd_total` < 1211.34
  - _Potencial_: sin este filtro IC_bueno=-0.104 (n=46)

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
  - _Potencial_: sin este filtro IC_bueno=-0.052 (n=27)

- **FILTRO** `libro_spread` > `0.02` → IC=-0.125 (n=30)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=-0.002 (n=291)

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
  - _Potencial_: sin este filtro IC_bueno=+0.023 (n=4436)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.283 (n=21)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.051 (n=294)

- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.273 (n=64)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.105 (n=251)

- **FILTRO** `ballena_activa_n` > `27.0` → IC=-0.160 (n=95)

  - _Acción_: SKIP cuando `ballena_activa_n` > 27.0
  - _Potencial_: sin este filtro IC_bueno=+0.170 (n=186)

- **PATRÓN** `ballena_activa_n` < `27.0` → IC=+0.170 (n=186)

  - _Acción_: Kelly boost +0.85€ cuando `ballena_activa_n` < 27.0 (IC base=+0.027)

### LIQUIDACIONES_5M#BTC#5min
- **FILTRO** `hora_utc` > `10.0` → IC=-0.167 (n=22)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 10.0
  - _Potencial_: sin este filtro IC_bueno=-0.088 (n=15)

- **FILTRO** `libro_liquidez` < `13988.6712` → IC=-0.200 (n=18)

  - _Acción_: SKIP cuando `libro_liquidez` < 13988.6712
  - _Potencial_: sin este filtro IC_bueno=-0.071 (n=19)

- **PATRÓN** `py_entrada` < `0.495` → IC=+0.141 (n=327)

  - _Acción_: Kelly boost +0.71€ cuando `py_entrada` < 0.495 (IC base=+0.030)

### LIQUIDACIONES_5M#DOGE#5min
- **PATRÓN** `liq_n` > `3.0` → IC=+0.310 (n=56)

  - _Acción_: Kelly boost +1.00€ cuando `liq_n` > 3.0 (IC base=+0.156)

- **PATRÓN** `liq_usd_total` > `2564.38` → IC=+0.231 (n=65)

  - _Acción_: Kelly boost +1.00€ cuando `liq_usd_total` > 2564.38 (IC base=+0.156)

- **PATRÓN** `hora_utc` < `9.0` → IC=+0.206 (n=100)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 9.0 (IC base=+0.156)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.171 (n=168)

  - _Acción_: Kelly boost +0.85€ cuando `libro_spread` < 0.04 (IC base=+0.156)

- **PATRÓN** `libro_liquidez` > `3284.871` → IC=+0.200 (n=48)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 3284.871 (IC base=+0.156)

### LIQUIDACIONES_5M#ETH#5min
- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.167 (n=16)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=+0.032 (n=1769)

- **FILTRO** `py_entrada` > `0.505` → IC=-0.125 (n=62)

  - _Acción_: SKIP cuando `py_entrada` > 0.505
  - _Potencial_: sin este filtro IC_bueno=+0.036 (n=1723)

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
  - _Potencial_: sin este filtro IC_bueno=+0.025 (n=784)

- **FILTRO** `libro_spread` > `0.02` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=+0.023 (n=793)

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
  - _Potencial_: sin este filtro IC_bueno=-0.060 (n=1235)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.122 (n=80)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.060 (n=1235)

- **FILTRO** `liq_imbalance` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.012 (n=1717)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.012 (n=1717)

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

- **FILTRO** `py_entrada` > `0.535` → IC=-0.132 (n=66)

  - _Acción_: SKIP cuando `py_entrada` > 0.535
  - _Potencial_: sin este filtro IC_bueno=+0.013 (n=450)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.001 (n=501)

### LIQUIDACIONES_60M#ETH#60min
- **FILTRO** `py_entrada` < `0.445` → IC=-0.135 (n=50)

  - _Acción_: SKIP cuando `py_entrada` < 0.445
  - _Potencial_: sin este filtro IC_bueno=-0.040 (n=357)

### LIQUIDACIONES_60M#SOL#60min
- **FILTRO** `liq_imbalance` |x|≤ `1.0` → IC=-0.125 (n=30)

  - _Acción_: SKIP cuando `liq_imbalance` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.053 (n=481)

- **FILTRO** `liq_imbalance_15min` |x|≤ `1.0` → IC=-0.125 (n=30)

  - _Acción_: SKIP cuando `liq_imbalance_15min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.053 (n=481)

- **FILTRO** `liq_imbalance_60min` |x|≤ `1.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `liq_imbalance_60min` |x|≤ 1.0
  - _Potencial_: sin este filtro IC_bueno=-0.037 (n=467)

### LIQUIDACIONES_DEPTH_FASE0
- **FILTRO** `py_entrada` < `0.4` → IC=-0.131 (n=3971)

  - _Acción_: SKIP cuando `py_entrada` < 0.4
  - _Potencial_: sin este filtro IC_bueno=-0.012 (n=10251)

### LIQUIDACIONES_DEPTH_FASE0#BNB#5min
- **FILTRO** `hora_utc` > `14.0` → IC=-0.148 (n=123)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 14.0
  - _Potencial_: sin este filtro IC_bueno=+0.003 (n=159)

- **FILTRO** `py_entrada` > `0.58` → IC=-0.154 (n=50)

  - _Acción_: SKIP cuando `py_entrada` > 0.58
  - _Potencial_: sin este filtro IC_bueno=-0.016 (n=60)

- **FILTRO** `hora_utc` < `10.0` → IC=-0.194 (n=34)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 10.0
  - _Potencial_: sin este filtro IC_bueno=-0.026 (n=76)

### LIQUIDACIONES_DEPTH_FASE0#BTC#15min
- **FILTRO** `py_entrada` < `0.4` → IC=-0.158 (n=480)

  - _Acción_: SKIP cuando `py_entrada` < 0.4
  - _Potencial_: sin este filtro IC_bueno=-0.006 (n=1166)

### LIQUIDACIONES_DEPTH_FASE0#BTC#5min
- **FILTRO** `py_entrada` > `0.6` → IC=-0.146 (n=388)

  - _Acción_: SKIP cuando `py_entrada` > 0.6
  - _Potencial_: sin este filtro IC_bueno=+0.040 (n=1022)

- **PATRÓN** `py_entrada` < `0.51` → IC=+0.138 (n=479)

  - _Acción_: Kelly boost +0.69€ cuando `py_entrada` < 0.51 (IC base=-0.011)

### LIQUIDACIONES_DEPTH_FASE0#DOGE#15min
- **FILTRO** `py_entrada` < `0.4` → IC=-0.130 (n=217)

  - _Acción_: SKIP cuando `py_entrada` < 0.4
  - _Potencial_: sin este filtro IC_bueno=+0.000 (n=510)

### LIQUIDACIONES_DEPTH_FASE0#DOGE#5min
- **FILTRO** `py_entrada` < `0.43` → IC=-0.123 (n=351)

  - _Acción_: SKIP cuando `py_entrada` < 0.43
  - _Potencial_: sin este filtro IC_bueno=+0.021 (n=376)

### LIQUIDACIONES_DEPTH_FASE0#ETH#5min
- **PATRÓN** `py_entrada` < `0.51` → IC=+0.130 (n=384)

  - _Acción_: Kelly boost +0.65€ cuando `py_entrada` < 0.51 (IC base=-0.021)

### LIQUIDACIONES_DEPTH_FASE0#SOL#15min
- **FILTRO** `py_entrada` < `0.4` → IC=-0.133 (n=407)

  - _Acción_: SKIP cuando `py_entrada` < 0.4
  - _Potencial_: sin este filtro IC_bueno=+0.012 (n=852)

### LIQUIDACIONES_DEPTH_FASE0#SOL#5min
- **FILTRO** `py_entrada` < `0.43` → IC=-0.128 (n=692)

  - _Acción_: SKIP cuando `py_entrada` < 0.43
  - _Potencial_: sin este filtro IC_bueno=+0.035 (n=705)

### LIQUIDACIONES_DEPTH_FASE0#XRP#15min
- **FILTRO** `py_entrada` < `0.43` → IC=-0.126 (n=653)

  - _Acción_: SKIP cuando `py_entrada` < 0.43
  - _Potencial_: sin este filtro IC_bueno=+0.026 (n=681)

### LIQUIDACIONES_DEPTH_FASE0#XRP#5min
- **FILTRO** `py_entrada` < `0.49` → IC=-0.121 (n=973)

  - _Acción_: SKIP cuando `py_entrada` < 0.49
  - _Potencial_: sin este filtro IC_bueno=+0.032 (n=530)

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
- **FILTRO** `py_entrada` > `0.59` → IC=-0.171 (n=9748)

  - _Acción_: SKIP cuando `py_entrada` > 0.59
  - _Potencial_: sin este filtro IC_bueno=+0.050 (n=30535)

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
- **FILTRO** `py_entrada` > `0.57` → IC=-0.175 (n=1439)

  - _Acción_: SKIP cuando `py_entrada` > 0.57
  - _Potencial_: sin este filtro IC_bueno=+0.019 (n=4552)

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
- **FILTRO** `py_entrada` > `0.575` → IC=-0.181 (n=1483)

  - _Acción_: SKIP cuando `py_entrada` > 0.575
  - _Potencial_: sin este filtro IC_bueno=-0.008 (n=4510)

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
  - _Potencial_: sin este filtro IC_bueno=-0.014 (n=3602)

- **FILTRO** `py_entrada` < `0.505` → IC=-0.239 (n=21)

  - _Acción_: SKIP cuando `py_entrada` < 0.505
  - _Potencial_: sin este filtro IC_bueno=-0.048 (n=4554)

### MOMENTUM_IBS_15M_FADE#BTC#15min
- **FILTRO** `hora_utc` > `20.0` → IC=-0.146 (n=125)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 20.0
  - _Potencial_: sin este filtro IC_bueno=-0.088 (n=447)

- **FILTRO** `py_entrada` < `0.455` → IC=-0.257 (n=142)

  - _Acción_: SKIP cuando `py_entrada` < 0.455
  - _Potencial_: sin este filtro IC_bueno=-0.049 (n=430)

- **FILTRO** `py_entrada` > `0.565` → IC=-0.164 (n=409)

  - _Acción_: SKIP cuando `py_entrada` > 0.565
  - _Potencial_: sin este filtro IC_bueno=-0.005 (n=1288)

### MOMENTUM_IBS_15M_FADE#DOGE#15min
- **FILTRO** `ibs_20min` > `0.7714` → IC=-0.167 (n=19)

  - _Acción_: SKIP cuando `ibs_20min` > 0.7714
  - _Potencial_: sin este filtro IC_bueno=+0.033 (n=58)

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
  - _Potencial_: sin este filtro IC_bueno=-0.092 (n=385)

- **FILTRO** `libro_liquidez` < `3273.6092` → IC=-0.181 (n=164)

  - _Acción_: SKIP cuando `libro_liquidez` < 3273.6092
  - _Potencial_: sin este filtro IC_bueno=-0.086 (n=334)

### MOMENTUM_IBS_15M_FADE#SOL#15min
- **FILTRO** `ballena_activa_n` > `6.0` → IC=-0.177 (n=339)

  - _Acción_: SKIP cuando `ballena_activa_n` > 6.0
  - _Potencial_: sin este filtro IC_bueno=-0.007 (n=668)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.192 (n=24)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.061 (n=983)

- **FILTRO** `ibs_20min` > `0.8462` → IC=-0.121 (n=679)

  - _Acción_: SKIP cuando `ibs_20min` > 0.8462
  - _Potencial_: sin este filtro IC_bueno=-0.003 (n=682)

- **FILTRO** `ballena_activa_n` > `28.0` → IC=-0.185 (n=335)

  - _Acción_: SKIP cuando `ballena_activa_n` > 28.0
  - _Potencial_: sin este filtro IC_bueno=-0.020 (n=1017)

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
- **FILTRO** `hora_utc` < `8.0` → IC=-0.137 (n=26479)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 8.0
  - _Potencial_: sin este filtro IC_bueno=-0.093 (n=59717)

- **FILTRO** `py_entrada` < `0.32` → IC=-0.301 (n=20994)

  - _Acción_: SKIP cuando `py_entrada` < 0.32
  - _Potencial_: sin este filtro IC_bueno=-0.044 (n=65202)

- **FILTRO** `ibs_7min` < `0.2105` → IC=-0.237 (n=21539)

  - _Acción_: SKIP cuando `ibs_7min` < 0.2105
  - _Potencial_: sin este filtro IC_bueno=-0.063 (n=64657)

- **FILTRO** `py_entrada` > `0.67` → IC=-0.247 (n=26567)

  - _Acción_: SKIP cuando `py_entrada` > 0.67
  - _Potencial_: sin este filtro IC_bueno=+0.008 (n=80768)

- **FILTRO** `ibs_7min` > `0.2778` → IC=-0.183 (n=26812)

  - _Acción_: SKIP cuando `ibs_7min` > 0.2778
  - _Potencial_: sin este filtro IC_bueno=-0.013 (n=80523)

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
- **FILTRO** `hora_utc` < `6.0` → IC=-0.126 (n=3600)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 6.0
  - _Potencial_: sin este filtro IC_bueno=-0.104 (n=11229)

- **FILTRO** `py_entrada` < `0.34` → IC=-0.267 (n=3655)

  - _Acción_: SKIP cuando `py_entrada` < 0.34
  - _Potencial_: sin este filtro IC_bueno=-0.057 (n=11174)

- **FILTRO** `ibs_7min` < `0.7095` → IC=-0.212 (n=3705)

  - _Acción_: SKIP cuando `ibs_7min` < 0.7095
  - _Potencial_: sin este filtro IC_bueno=-0.075 (n=11124)

- **FILTRO** `ballena_activa_n` > `157.0` → IC=-0.204 (n=3692)

  - _Acción_: SKIP cuando `ballena_activa_n` > 157.0
  - _Potencial_: sin este filtro IC_bueno=-0.077 (n=11137)

- **FILTRO** `py_entrada` > `0.67` → IC=-0.265 (n=3465)

  - _Acción_: SKIP cuando `py_entrada` > 0.67
  - _Potencial_: sin este filtro IC_bueno=-0.042 (n=11713)

- **FILTRO** `ibs_7min` > `0.2635` → IC=-0.188 (n=3794)

  - _Acción_: SKIP cuando `ibs_7min` > 0.2635
  - _Potencial_: sin este filtro IC_bueno=-0.061 (n=11384)

- **FILTRO** `ballena_activa_n` > `152.0` → IC=-0.178 (n=3787)

  - _Acción_: SKIP cuando `ballena_activa_n` > 152.0
  - _Potencial_: sin este filtro IC_bueno=-0.065 (n=11391)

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
- **FILTRO** `py_entrada` < `0.33` → IC=-0.276 (n=3348)

  - _Acción_: SKIP cuando `py_entrada` < 0.33
  - _Potencial_: sin este filtro IC_bueno=-0.061 (n=11193)

- **FILTRO** `ibs_7min` < `0.7108` → IC=-0.203 (n=3633)

  - _Acción_: SKIP cuando `ibs_7min` < 0.7108
  - _Potencial_: sin este filtro IC_bueno=-0.080 (n=10908)

- **FILTRO** `py_entrada` > `0.67` → IC=-0.262 (n=3495)

  - _Acción_: SKIP cuando `py_entrada` > 0.67
  - _Potencial_: sin este filtro IC_bueno=-0.042 (n=11527)

- **FILTRO** `ibs_7min` > `0.271` → IC=-0.178 (n=3755)

  - _Acción_: SKIP cuando `ibs_7min` > 0.271
  - _Potencial_: sin este filtro IC_bueno=-0.064 (n=11267)

### MOMENTUM_IBS_5M_BALLENA#SOL#5min
- **FILTRO** `py_entrada` < `0.32` → IC=-0.303 (n=3271)

  - _Acción_: SKIP cuando `py_entrada` < 0.32
  - _Potencial_: sin este filtro IC_bueno=-0.054 (n=10131)

- **FILTRO** `ibs_7min` < `0.2941` → IC=-0.234 (n=4408)

  - _Acción_: SKIP cuando `ibs_7min` < 0.2941
  - _Potencial_: sin este filtro IC_bueno=-0.056 (n=8994)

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
  - _Potencial_: sin este filtro IC_bueno=-0.036 (n=1346)

- **FILTRO** `py_entrada` > `0.545` → IC=-0.157 (n=196)

  - _Acción_: SKIP cuando `py_entrada` > 0.545
  - _Potencial_: sin este filtro IC_bueno=-0.027 (n=749)

### MOMENTUM_IBS_5M_FADE#ETH#5min
- **FILTRO** `py_entrada` < `0.505` → IC=-0.129 (n=33)

  - _Acción_: SKIP cuando `py_entrada` < 0.505
  - _Potencial_: sin este filtro IC_bueno=-0.001 (n=1458)

- **FILTRO** `py_entrada` > `0.565` → IC=-0.172 (n=260)

  - _Acción_: SKIP cuando `py_entrada` > 0.565
  - _Potencial_: sin este filtro IC_bueno=-0.012 (n=947)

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
  - _Potencial_: sin este filtro IC_bueno=-0.017 (n=603)

- **FILTRO** `ballena_activa_n` > `9.0` → IC=-0.168 (n=263)

  - _Acción_: SKIP cuando `ballena_activa_n` > 9.0
  - _Potencial_: sin este filtro IC_bueno=-0.013 (n=511)

- **FILTRO** `libro_liquidez` < `3312.3658` → IC=-0.144 (n=200)

  - _Acción_: SKIP cuando `libro_liquidez` < 3312.3658
  - _Potencial_: sin este filtro IC_bueno=-0.040 (n=602)

### MOMENTUM_IBS_5M_FADE#XRP#5min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.121 (n=56)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=-0.028 (n=580)

### ORDER_FLOW_5M
- **PATRÓN** `delta_ratio` |x|> `0.4305` → IC=+0.137 (n=813)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +0.68€ cuando `delta_ratio` |x|> 0.4305 (IC base=+0.121)

- **PATRÓN** `hora_utc` < `4.0` → IC=+0.130 (n=646)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.65€ cuando `hora_utc` < 4.0 (IC base=+0.121)

- **PATRÓN** `total_vol_5m` < `458.564` → IC=+0.162 (n=595)

  - _Acción_: Kelly boost +0.81€ cuando `total_vol_5m` < 458.564 (IC base=+0.121)

- **PATRÓN** `libro_liquidez` > `4232.6518` → IC=+0.127 (n=595)

  - _Acción_: Kelly boost +0.63€ cuando `libro_liquidez` > 4232.6518 (IC base=+0.121)

### ORDER_FLOW_5M#BNB#5min
- **PATRÓN** `hora_utc` > `14.0` → IC=+0.176 (n=205)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.88€ cuando `hora_utc` > 14.0 (IC base=+0.140)

- **PATRÓN** `total_vol_5m` < `375.759` → IC=+0.160 (n=360)

  - _Acción_: Kelly boost +0.80€ cuando `total_vol_5m` < 375.759 (IC base=+0.140)

- **PATRÓN** `libro_spread` < `0.04` → IC=+0.143 (n=365)

  - _Acción_: Kelly boost +0.72€ cuando `libro_spread` < 0.04 (IC base=+0.140)

### ORDER_FLOW_5M#DOGE#5min
- **PATRÓN** `delta_ratio` |x|> `0.3988` → IC=+0.129 (n=375)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +0.64€ cuando `delta_ratio` |x|> 0.3988 (IC base=+0.115)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.131 (n=350)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.65€ cuando `hora_utc` < 15.0 (IC base=+0.115)

### ORDER_FLOW_5M#ETH#5min
- **PATRÓN** `delta_ratio` |x|> `0.416` → IC=+0.159 (n=215)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +0.79€ cuando `delta_ratio` |x|> 0.416 (IC base=+0.130)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.185 (n=109)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.92€ cuando `hora_utc` > 15.0 (IC base=+0.130)

- **PATRÓN** `total_vol_5m` < `706.5888` → IC=+0.175 (n=284)

  - _Acción_: Kelly boost +0.87€ cuando `total_vol_5m` < 706.5888 (IC base=+0.130)

- **PATRÓN** `ballena_activa_n` < `59.0` → IC=+0.186 (n=116)

  - _Acción_: Kelly boost +0.93€ cuando `ballena_activa_n` < 59.0 (IC base=+0.130)

### ORDER_FLOW_5M#SOL#5min
- **PATRÓN** `delta_ratio` |x|> `0.4315` → IC=+0.214 (n=138)
  - _Por qué funciona_: delta_ratio alto → flow informado visible; edge real en el desequilibrio
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio` |x|> 0.4315 (IC base=+0.134)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.136 (n=108)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.68€ cuando `hora_utc` > 17.0 (IC base=+0.134)

- **PATRÓN** `hora_utc` < `5.0` → IC=+0.164 (n=120)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.82€ cuando `hora_utc` < 5.0 (IC base=+0.134)

- **PATRÓN** `total_vol_5m` < `4680.799` → IC=+0.178 (n=203)

  - _Acción_: Kelly boost +0.89€ cuando `total_vol_5m` < 4680.799 (IC base=+0.134)

### ORDER_FLOW_5M#XRP#5min
- **PATRÓN** `libro_spread` < `0.01` → IC=+0.128 (n=224)

  - _Acción_: Kelly boost +0.64€ cuando `libro_spread` < 0.01 (IC base=+0.086)

### PRICE_TARGET_GBM
- **FILTRO** `pct_vs_K` |x|> `4.3937` → IC=-0.206 (n=134)

  - _Acción_: SKIP cuando `pct_vs_K` |x|> 4.3937
  - _Potencial_: sin este filtro IC_bueno=-0.011 (n=135)

- **PATRÓN** `sigma_h` < `0.0044` → IC=+0.167 (n=277)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.83€ cuando `sigma_h` < 0.0044 (IC base=-0.030)

### PRICE_TARGET_GBM#ETH#atexpiry
- **PATRÓN** `sigma_h` < `0.0049` → IC=+0.279 (n=84)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0049 (IC base=+0.006)

- **PATRÓN** `pct_vs_K` |x|≤ `2.1117` → IC=+0.226 (n=111)

  - _Acción_: Kelly boost +1.00€ cuando `pct_vs_K` |x|≤ 2.1117 (IC base=+0.006)

### PRICE_TARGET_GBM#ETH#reach
- **FILTRO** `pct_vs_K` |x|> `7.2628` → IC=-0.269 (n=24)

  - _Acción_: SKIP cuando `pct_vs_K` |x|> 7.2628
  - _Potencial_: sin este filtro IC_bueno=-0.079 (n=74)

### PRICE_TARGET_GBM#SOL#atexpiry
- **FILTRO** `sigma_h` > `0.014` → IC=-0.189 (n=72)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.014
  - _Potencial_: sin este filtro IC_bueno=-0.014 (n=140)

- **FILTRO** `T_h` < `66.0811` → IC=-0.191 (n=53)

  - _Acción_: SKIP cuando `T_h` < 66.0811
  - _Potencial_: sin este filtro IC_bueno=-0.034 (n=159)

### PRICE_TARGET_GBM#SOL#reach
- **FILTRO** `sigma_h` < `0.0147` → IC=-0.167 (n=22)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0147
  - _Potencial_: sin este filtro IC_bueno=+0.000 (n=12)

### PRICE_TARGET_GBM_FADE
- **FILTRO** `sigma_h` < `0.0121` → IC=-0.259 (n=699)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0121
  - _Potencial_: sin este filtro IC_bueno=-0.246 (n=234)

- **FILTRO** `T_h` > `66.9091` → IC=-0.267 (n=624)

  - _Acción_: SKIP cuando `T_h` > 66.9091
  - _Potencial_: sin este filtro IC_bueno=-0.233 (n=309)

- **FILTRO** `sigma_h` < `0.0067` → IC=-0.180 (n=295)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0067
  - _Potencial_: sin este filtro IC_bueno=-0.082 (n=601)

### PRICE_TARGET_GBM_FADE#BTC#atexpiry
- **FILTRO** `sigma_h` < `0.0102` → IC=-0.238 (n=231)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0102
  - _Potencial_: sin este filtro IC_bueno=-0.222 (n=77)

- **FILTRO** `T_h` > `49.2217` → IC=-0.259 (n=230)

  - _Acción_: SKIP cuando `T_h` > 49.2217
  - _Potencial_: sin este filtro IC_bueno=-0.163 (n=78)

- **FILTRO** `sigma_h` < `0.0087` → IC=-0.143 (n=250)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0087
  - _Potencial_: sin este filtro IC_bueno=-0.023 (n=84)

### PRICE_TARGET_GBM_FADE#BTC#reach
- **FILTRO** `T_h` > `59.4821` → IC=-0.235 (n=32)

  - _Acción_: SKIP cuando `T_h` > 59.4821
  - _Potencial_: sin este filtro IC_bueno=-0.192 (n=11)

- **FILTRO** `pct_vs_K` |x|> `2.6341` → IC=-0.265 (n=32)

  - _Acción_: SKIP cuando `pct_vs_K` |x|> 2.6341
  - _Potencial_: sin este filtro IC_bueno=-0.115 (n=11)

- **FILTRO** `sigma_h` < `0.0091` → IC=-0.233 (n=28)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0091
  - _Potencial_: sin este filtro IC_bueno=+0.029 (n=15)

- **FILTRO** `T_h` > `109.7804` → IC=-0.167 (n=28)

  - _Acción_: SKIP cuando `T_h` > 109.7804
  - _Potencial_: sin este filtro IC_bueno=-0.088 (n=15)

### PRICE_TARGET_GBM_FADE#ETH#atexpiry
- **FILTRO** `sigma_h` > `0.0068` → IC=-0.326 (n=182)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0068
  - _Potencial_: sin este filtro IC_bueno=-0.283 (n=90)

- **FILTRO** `T_h` > `135.7558` → IC=-0.341 (n=67)

  - _Acción_: SKIP cuando `T_h` > 135.7558
  - _Potencial_: sin este filtro IC_bueno=-0.302 (n=205)

- **FILTRO** `sigma_h` < `0.0065` → IC=-0.137 (n=89)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0065
  - _Potencial_: sin este filtro IC_bueno=-0.063 (n=181)

- **PATRÓN** `pct_vs_K` |x|≤ `1.9861` → IC=+0.169 (n=137)

  - _Acción_: Kelly boost +0.85€ cuando `pct_vs_K` |x|≤ 1.9861 (IC base=-0.088)

### PRICE_TARGET_GBM_FADE#ETH#reach
- **FILTRO** `sigma_h` < `0.0095` → IC=-0.214 (n=26)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0095
  - _Potencial_: sin este filtro IC_bueno=-0.136 (n=9)

- **FILTRO** `sigma_h` < `0.0099` → IC=-0.227 (n=20)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0099
  - _Potencial_: sin este filtro IC_bueno=+0.022 (n=21)

- **FILTRO** `T_h` > `126.9278` → IC=-0.182 (n=20)

  - _Acción_: SKIP cuando `T_h` > 126.9278
  - _Potencial_: sin este filtro IC_bueno=-0.022 (n=21)

### PRICE_TARGET_GBM_FADE#SOL#atexpiry
- **FILTRO** `sigma_h` > `0.0147` → IC=-0.234 (n=62)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0147
  - _Potencial_: sin este filtro IC_bueno=-0.217 (n=189)

- **FILTRO** `T_h` > `61.551` → IC=-0.237 (n=188)

  - _Acción_: SKIP cuando `T_h` > 61.551
  - _Potencial_: sin este filtro IC_bueno=-0.177 (n=63)

- **FILTRO** `sigma_h` > `0.014` → IC=-0.309 (n=66)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.014
  - _Potencial_: sin este filtro IC_bueno=-0.049 (n=131)

- **FILTRO** `sigma_h` < `0.0103` → IC=-0.265 (n=49)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0103
  - _Potencial_: sin este filtro IC_bueno=-0.093 (n=148)

- **FILTRO** `T_h` < `78.4993` → IC=-0.170 (n=98)

  - _Acción_: SKIP cuando `T_h` < 78.4993
  - _Potencial_: sin este filtro IC_bueno=-0.104 (n=99)

### RESOLUTION_SNIPER
- **PATRÓN** `edge` > `0.106` → IC=+0.452 (n=124)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.106 (IC base=+0.332)

- **PATRÓN** `sigma_h` < `0.0151` → IC=+0.351 (n=139)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0151 (IC base=+0.332)

- **PATRÓN** `sigma_h` > `0.0115` → IC=+0.372 (n=92)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0115 (IC base=+0.332)

- **PATRÓN** `T_h` < `0.3491` → IC=+0.378 (n=47)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.3491 (IC base=+0.332)

- **PATRÓN** `T_h` > `0.4216` → IC=+0.343 (n=125)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 0.4216 (IC base=+0.332)

- **PATRÓN** `dist_50` > `0.4666` → IC=+0.485 (n=63)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.4666 (IC base=+0.332)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.347 (n=155)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.332)

- **PATRÓN** `edge` > `0.099` → IC=+0.423 (n=310)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.099 (IC base=+0.391)

- **PATRÓN** `sigma_h` > `0.0085` → IC=+0.407 (n=277)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0085 (IC base=+0.391)

- **PATRÓN** `T_h` < `0.7258` → IC=+0.421 (n=137)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.7258 (IC base=+0.391)

- **PATRÓN** `dist_50` > `0.366` → IC=+0.439 (n=310)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.366 (IC base=+0.391)

- **PATRÓN** `hora_utc` < `3.0` → IC=+0.473 (n=147)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 3.0 (IC base=+0.391)

### RESOLUTION_SNIPER#BTC#sniper
- **PATRÓN** `edge` > `0.0972` → IC=+0.275 (n=78)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.0972 (IC base=+0.208)

- **PATRÓN** `sigma_h` < `0.0069` → IC=+0.284 (n=35)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0069 (IC base=+0.208)

- **PATRÓN** `sigma_h` > `0.0126` → IC=+0.250 (n=26)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0126 (IC base=+0.208)

- **PATRÓN** `T_h` < `0.7026` → IC=+0.259 (n=27)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.7026 (IC base=+0.208)

- **PATRÓN** `T_h` > `1.4764` → IC=+0.241 (n=52)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 1.4764 (IC base=+0.208)

- **PATRÓN** `dist_50` > `0.3326` → IC=+0.300 (n=78)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.3326 (IC base=+0.208)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.240 (n=75)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.208)

- **PATRÓN** `hora_utc` < `15.0` → IC=+0.240 (n=71)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 15.0 (IC base=+0.208)

### RESOLUTION_SNIPER#ETH#sniper
- **PATRÓN** `edge` > `0.1295` → IC=+0.441 (n=15)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.1295 (IC base=+0.280)

- **PATRÓN** `sigma_h` < `0.0084` → IC=+0.340 (n=23)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0084 (IC base=+0.280)

- **PATRÓN** `sigma_h` > `0.0099` → IC=+0.324 (n=15)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0099 (IC base=+0.280)

- **PATRÓN** `T_h` < `0.6127` → IC=+0.380 (n=23)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.6127 (IC base=+0.280)

- **PATRÓN** `dist_50` > `0.4377` → IC=+0.441 (n=15)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.4377 (IC base=+0.280)

- **PATRÓN** `edge` > `0.0997` → IC=+0.468 (n=61)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.0997 (IC base=+0.417)

- **PATRÓN** `sigma_h` < `0.0073` → IC=+0.439 (n=31)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0073 (IC base=+0.417)

- **PATRÓN** `T_h` < `1.178` → IC=+0.444 (n=69)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 1.178 (IC base=+0.417)

- **PATRÓN** `dist_50` > `0.4134` → IC=+0.484 (n=61)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.4134 (IC base=+0.417)

- **PATRÓN** `hora_utc` > `15.0` → IC=+0.407 (n=41)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 15.0 (IC base=+0.417)

- **PATRÓN** `hora_utc` < `3.0` → IC=+0.444 (n=34)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 3.0 (IC base=+0.417)

### RESOLUTION_SNIPER#SOL#sniper
- **PATRÓN** `edge` > `0.1338` → IC=+0.488 (n=81)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.1338 (IC base=+0.420)

- **PATRÓN** `sigma_h` < `0.0155` → IC=+0.473 (n=72)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0155 (IC base=+0.420)

- **PATRÓN** `T_h` < `0.8293` → IC=+0.412 (n=55)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.8293 (IC base=+0.420)

- **PATRÓN** `T_h` > `1.268` → IC=+0.466 (n=27)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 1.268 (IC base=+0.420)

- **PATRÓN** `dist_50` > `0.3603` → IC=+0.473 (n=73)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.3603 (IC base=+0.420)

- **PATRÓN** `edge` > `0.177` → IC=+0.473 (n=109)

  - _Acción_: Kelly boost +1.00€ cuando `edge` > 0.177 (IC base=+0.461)

- **PATRÓN** `sigma_h` < `0.0162` → IC=+0.470 (n=164)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0162 (IC base=+0.461)

- **PATRÓN** `T_h` < `0.7861` → IC=+0.460 (n=72)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` < 0.7861 (IC base=+0.461)

- **PATRÓN** `T_h` > `1.4841` → IC=+0.482 (n=55)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 1.4841 (IC base=+0.461)

- **PATRÓN** `dist_50` > `0.4455` → IC=+0.487 (n=148)

  - _Acción_: Kelly boost +1.00€ cuando `dist_50` > 0.4455 (IC base=+0.461)

- **PATRÓN** `hora_utc` < `14.0` → IC=+0.468 (n=154)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 14.0 (IC base=+0.461)

### STREAK_FADE_15M
- **FILTRO** `streak_len` > `5.0` → IC=-0.147 (n=15)

  - _Acción_: SKIP cuando `streak_len` > 5.0
  - _Potencial_: sin este filtro IC_bueno=+0.025 (n=512)

- **FILTRO** `py_entrada` < `0.495` → IC=-0.180 (n=23)

  - _Acción_: SKIP cuando `py_entrada` < 0.495
  - _Potencial_: sin este filtro IC_bueno=+0.077 (n=554)

- **PATRÓN** `streak_estiramiento` < `0.3008` → IC=+0.157 (n=129)

  - _Acción_: Kelly boost +0.78€ cuando `streak_estiramiento` < 0.3008 (IC base=+0.020)

- **PATRÓN** `streak_estiramiento` < `0.8362` → IC=+0.128 (n=385)

  - _Acción_: Kelly boost +0.64€ cuando `streak_estiramiento` < 0.8362 (IC base=+0.067)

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
- **PATRÓN** `streak_estiramiento` < `0.3906` → IC=+0.126 (n=137)

  - _Acción_: Kelly boost +0.63€ cuando `streak_estiramiento` < 0.3906 (IC base=+0.034)

- **PATRÓN** `streak_estiramiento` < `0.3894` → IC=+0.206 (n=134)

  - _Acción_: Kelly boost +1.00€ cuando `streak_estiramiento` < 0.3894 (IC base=+0.089)

### STREAK_FADE_5M#ETH#5min
- **FILTRO** `hora_utc` > `9.0` → IC=-0.197 (n=31)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: SKIP cuando `hora_utc` > 9.0
  - _Potencial_: sin este filtro IC_bueno=-0.011 (n=131)

### STREAK_FADE_5M#SOL#5min
- **FILTRO** `py_entrada` > `0.5` → IC=-0.157 (n=33)

  - _Acción_: SKIP cuando `py_entrada` > 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.062 (n=71)

- **FILTRO** `libro_liquidez` < `3678.6572` → IC=-0.214 (n=26)

  - _Acción_: SKIP cuando `libro_liquidez` < 3678.6572
  - _Potencial_: sin este filtro IC_bueno=+0.062 (n=78)

- **FILTRO** `hora_utc` < `15.0` → IC=-0.144 (n=43)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: SKIP cuando `hora_utc` < 15.0
  - _Potencial_: sin este filtro IC_bueno=-0.031 (n=47)

- **FILTRO** `streak_len` > `3.0` → IC=-0.222 (n=16)

  - _Acción_: SKIP cuando `streak_len` > 3.0
  - _Potencial_: sin este filtro IC_bueno=-0.053 (n=74)

### STREAK_FADE_5M#XRP#5min
- **FILTRO** `libro_spread` > `0.02` → IC=-0.152 (n=21)

  - _Acción_: SKIP cuando `libro_spread` > 0.02
  - _Potencial_: sin este filtro IC_bueno=-0.042 (n=826)

- **FILTRO** `libro_spread` > `0.03` → IC=-0.122 (n=35)

  - _Acción_: SKIP cuando `libro_spread` > 0.03
  - _Potencial_: sin este filtro IC_bueno=+0.014 (n=874)

### STREAK_FADE_60M
- **FILTRO** `py_entrada` < `0.515` → IC=-0.214 (n=19)

  - _Acción_: SKIP cuando `py_entrada` < 0.515
  - _Potencial_: sin este filtro IC_bueno=+0.138 (n=45)

- **PATRÓN** `hora_utc` > `11.0` → IC=+0.141 (n=37)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.71€ cuando `hora_utc` > 11.0 (IC base=+0.030)

- **PATRÓN** `py_entrada` > `0.515` → IC=+0.138 (n=45)

  - _Acción_: Kelly boost +0.69€ cuando `py_entrada` > 0.515 (IC base=+0.030)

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
  - _Potencial_: sin este filtro IC_bueno=+0.018 (n=1141)

### STREAK_MOM_5M#SOL#5min
- **FILTRO** `py_entrada` < `0.5` → IC=-0.128 (n=41)

  - _Acción_: SKIP cuando `py_entrada` < 0.5
  - _Potencial_: sin este filtro IC_bueno=+0.005 (n=1379)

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
  - _Potencial_: sin este filtro IC_bueno=+0.021 (n=5904)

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
  - _Potencial_: sin este filtro IC_bueno=+0.016 (n=3478)

### UPDOWN_GBM#15min
- **PATRÓN** `sigma_h` < `0.0059` → IC=+0.184 (n=2296)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.92€ cuando `sigma_h` < 0.0059 (IC base=+0.132)

- **PATRÓN** `drift_60min` |x|≤ `0.2339` → IC=+0.158 (n=6889)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.79€ cuando `drift_60min` |x|≤ 0.2339 (IC base=+0.132)

- **PATRÓN** `drift_15min` |x|≤ `1.124` → IC=+0.133 (n=6886)

  - _Acción_: Kelly boost +0.67€ cuando `drift_15min` |x|≤ 1.124 (IC base=+0.132)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0642` → IC=+0.134 (n=6886)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.67€ cuando `delta_ratio_macro` |x|> 0.0642 (IC base=+0.132)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.0989` → IC=+0.142 (n=2175)

  - _Acción_: Kelly boost +0.71€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.0989 (IC base=+0.132)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.143 (n=6362)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.71€ cuando `hora_utc` > 6.0 (IC base=+0.132)

- **PATRÓN** `ibs_15` > `0.551` → IC=+0.207 (n=6151)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.551 (IC base=+0.132)

- **PATRÓN** `sigma_ewma_delta_pct` > `18.971` → IC=+0.224 (n=1284)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 18.971 (IC base=+0.132)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.153 (n=3596)

  - _Acción_: Kelly boost +0.76€ cuando `libro_spread` < 0.01 (IC base=+0.132)

- **PATRÓN** `libro_liquidez` > `4354.014` → IC=+0.174 (n=2295)

  - _Acción_: Kelly boost +0.87€ cuando `libro_liquidez` > 4354.014 (IC base=+0.132)

### UPDOWN_GBM#60min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.222 (n=16)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.014 (n=2737)

### UPDOWN_GBM#BTC#15min
- **PATRÓN** `sigma_h` < `0.0032` → IC=+0.248 (n=315)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0032 (IC base=+0.208)

- **PATRÓN** `drift_60min` |x|≤ `0.0769` → IC=+0.246 (n=415)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0769 (IC base=+0.208)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2643` → IC=+0.231 (n=314)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2643 (IC base=+0.208)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.2203` → IC=+0.221 (n=572)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.2203 (IC base=+0.208)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.231 (n=872)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.208)

- **PATRÓN** `ibs_15` > `0.7013` → IC=+0.274 (n=942)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.7013 (IC base=+0.208)

- **PATRÓN** `dist_vwap_pct` > `0.4066` → IC=+0.235 (n=262)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.4066 (IC base=+0.208)

- **PATRÓN** `dist_vwap_pct` < `0.5662` → IC=+0.211 (n=1064)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5662 (IC base=+0.208)

- **PATRÓN** `sigma_ewma_delta_pct` > `17.928` → IC=+0.291 (n=290)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 17.928 (IC base=+0.208)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.210 (n=1221)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.208)

- **PATRÓN** `libro_liquidez` > `11797.5924` → IC=+0.222 (n=628)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 11797.5924 (IC base=+0.208)

### UPDOWN_GBM#ETH#15min
- **PATRÓN** `sigma_h` < `0.0068` → IC=+0.146 (n=1066)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.73€ cuando `sigma_h` < 0.0068 (IC base=+0.131)

- **PATRÓN** `drift_60min` |x|≤ `0.0668` → IC=+0.152 (n=533)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.76€ cuando `drift_60min` |x|≤ 0.0668 (IC base=+0.131)

- **PATRÓN** `delta_ratio_macro` |x|> `0.082` → IC=+0.139 (n=1083)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.69€ cuando `delta_ratio_macro` |x|> 0.082 (IC base=+0.131)

- **PATRÓN** `hora_utc` > `16.0` → IC=+0.145 (n=485)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.72€ cuando `hora_utc` > 16.0 (IC base=+0.131)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.132 (n=580)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.66€ cuando `hora_utc` < 6.0 (IC base=+0.131)

- **PATRÓN** `ibs_15` > `0.4733` → IC=+0.217 (n=1212)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.4733 (IC base=+0.131)

- **PATRÓN** `dist_vwap_pct` > `0.1258` → IC=+0.145 (n=748)

  - _Acción_: Kelly boost +0.73€ cuando `dist_vwap_pct` > 0.1258 (IC base=+0.131)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.04` → IC=+0.283 (n=205)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.04 (IC base=+0.131)

- **PATRÓN** `libro_liquidez` > `6114.254` → IC=+0.174 (n=550)

  - _Acción_: Kelly boost +0.87€ cuando `libro_liquidez` > 6114.254 (IC base=+0.131)

### UPDOWN_GBM#SOL#15min
- **PATRÓN** `ibs_15` > `0.8333` → IC=+0.146 (n=716)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +0.73€ cuando `ibs_15` > 0.8333 (IC base=+0.047)

### UPDOWN_GBM#XRP#15min
- **PATRÓN** `sigma_h` > `0.0118` → IC=+0.143 (n=1714)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.71€ cuando `sigma_h` > 0.0118 (IC base=+0.137)

- **PATRÓN** `drift_60min` |x|≤ `0.2399` → IC=+0.175 (n=1714)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.88€ cuando `drift_60min` |x|≤ 0.2399 (IC base=+0.137)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0586` → IC=+0.139 (n=1714)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.70€ cuando `delta_ratio_macro` |x|> 0.0586 (IC base=+0.137)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.0933` → IC=+0.184 (n=540)

  - _Acción_: Kelly boost +0.92€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.0933 (IC base=+0.137)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.143 (n=1560)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.72€ cuando `hora_utc` > 6.0 (IC base=+0.137)

- **PATRÓN** `hora_utc` < `14.0` → IC=+0.142 (n=1516)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +0.71€ cuando `hora_utc` < 14.0 (IC base=+0.137)

- **PATRÓN** `ibs_15` > `0.6939` → IC=+0.232 (n=1143)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.6939 (IC base=+0.137)

- **PATRÓN** `dist_vwap_pct` > `0.215` → IC=+0.140 (n=786)

  - _Acción_: Kelly boost +0.70€ cuando `dist_vwap_pct` > 0.215 (IC base=+0.137)

- **PATRÓN** `dist_vwap_pct` < `0.6233` → IC=+0.141 (n=1875)

  - _Acción_: Kelly boost +0.70€ cuando `dist_vwap_pct` < 0.6233 (IC base=+0.137)

- **PATRÓN** `sigma_ewma_delta_pct` > `16.822` → IC=+0.186 (n=396)

  - _Acción_: Kelly boost +0.93€ cuando `sigma_ewma_delta_pct` > 16.822 (IC base=+0.137)

- **PATRÓN** `libro_liquidez` > `2942.7145` → IC=+0.179 (n=777)

  - _Acción_: Kelly boost +0.90€ cuando `libro_liquidez` > 2942.7145 (IC base=+0.137)

### UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD
- **PATRÓN** `sigma_h` > `0.0058` → IC=+0.383 (n=391)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0058 (IC base=+0.363)

- **PATRÓN** `drift_60min` |x|≤ `0.1502` → IC=+0.363 (n=758)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1502 (IC base=+0.363)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1424` → IC=+0.377 (n=574)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.1424 (IC base=+0.363)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.102` → IC=+0.376 (n=257)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.102 (IC base=+0.363)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.373 (n=905)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 4.0 (IC base=+0.363)

- **PATRÓN** `ibs_15` > `0.7862` → IC=+0.390 (n=862)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.7862 (IC base=+0.363)

- **PATRÓN** `dist_vwap_pct` > `0.2719` → IC=+0.389 (n=376)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2719 (IC base=+0.363)

- **PATRÓN** `sigma_ewma_delta_pct` > `18.716` → IC=+0.389 (n=276)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 18.716 (IC base=+0.363)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.364 (n=1044)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.363)

- **PATRÓN** `libro_liquidez` > `9875.3038` → IC=+0.375 (n=391)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 9875.3038 (IC base=+0.363)

### UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min
- **PATRÓN** `sigma_h` < `0.004` → IC=+0.364 (n=277)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.004 (IC base=+0.361)

- **PATRÓN** `sigma_h` > `0.0049` → IC=+0.385 (n=189)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0049 (IC base=+0.361)

- **PATRÓN** `drift_60min` |x|≤ `0.1527` → IC=+0.364 (n=365)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1527 (IC base=+0.361)

- **PATRÓN** `drift_15min` |x|≤ `0.4181` → IC=+0.365 (n=183)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 0.4181 (IC base=+0.361)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2163` → IC=+0.374 (n=188)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2163 (IC base=+0.361)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1404` → IC=+0.392 (n=156)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1404 (IC base=+0.361)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.378 (n=383)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.361)

- **PATRÓN** `hora_utc` < `17.0` → IC=+0.361 (n=424)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 17.0 (IC base=+0.361)

- **PATRÓN** `ibs_15` > `0.8021` → IC=+0.380 (n=415)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8021 (IC base=+0.361)

- **PATRÓN** `dist_vwap_pct` > `0.2555` → IC=+0.400 (n=187)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2555 (IC base=+0.361)

- **PATRÓN** `sigma_ewma_delta_pct` > `6.422` → IC=+0.379 (n=254)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 6.422 (IC base=+0.361)

- **PATRÓN** `libro_liquidez` > `16163.1166` → IC=+0.394 (n=139)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 16163.1166 (IC base=+0.361)

- **PATRÓN** `ballena_activa_n` < `398.0` → IC=+0.387 (n=245)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 398.0 (IC base=+0.361)

### UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min
- **PATRÓN** `sigma_h` < `0.0041` → IC=+0.367 (n=149)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0041 (IC base=+0.364)

- **PATRÓN** `sigma_h` > `0.0054` → IC=+0.380 (n=298)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0054 (IC base=+0.364)

- **PATRÓN** `drift_60min` |x|≤ `0.1058` → IC=+0.367 (n=299)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.1058 (IC base=+0.364)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1255` → IC=+0.380 (n=298)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.1255 (IC base=+0.364)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1013` → IC=+0.379 (n=139)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1013 (IC base=+0.364)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.374 (n=475)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 4.0 (IC base=+0.364)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.372 (n=209)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.364)

- **PATRÓN** `ibs_15` > `0.7574` → IC=+0.398 (n=447)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.7574 (IC base=+0.364)

- **PATRÓN** `dist_vwap_pct` > `0.4613` → IC=+0.384 (n=127)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.4613 (IC base=+0.364)

- **PATRÓN** `sigma_ewma_delta_pct` > `21.857` → IC=+0.394 (n=102)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 21.857 (IC base=+0.364)

- **PATRÓN** `sigma_ewma_delta_pct` < `13.532` → IC=+0.366 (n=410)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 13.532 (IC base=+0.364)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.363 (n=503)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.364)

- **PATRÓN** `libro_liquidez` > `4411.1912` → IC=+0.373 (n=203)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 4411.1912 (IC base=+0.364)

### UPDOWN_GBM_15M_TARDIO
- **FILTRO** `sigma_h` > `0.0079` → IC=-0.203 (n=3170)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0079
  - _Potencial_: sin este filtro IC_bueno=+0.031 (n=3172)

- **FILTRO** `drift_15min` |x|> `0.9487` → IC=-0.157 (n=1584)
  - _Por qué funciona_: drift fuerte en 15min → momentum reciente ya en el precio Polymarket
  - _Acción_: SKIP cuando `drift_15min` |x|> 0.9487
  - _Potencial_: sin este filtro IC_bueno=-0.062 (n=4757)

- **FILTRO** `libro_spread` > `0.01` → IC=-0.220 (n=2816)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.021 (n=3526)

- **FILTRO** `libro_liquidez` < `4463.6973` → IC=-0.172 (n=4185)

  - _Acción_: SKIP cuando `libro_liquidez` < 4463.6973
  - _Potencial_: sin este filtro IC_bueno=+0.082 (n=2157)

- **PATRÓN** `ibs_15` > `0.6306` → IC=+0.277 (n=1399)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.6306 (IC base=-0.086)

- **PATRÓN** `dist_vwap_pct` > `0.1169` → IC=+0.209 (n=825)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1169 (IC base=-0.086)

- **PATRÓN** `dist_vwap_pct` < `0.602` → IC=+0.201 (n=1488)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.602 (IC base=-0.086)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2279` → IC=+0.268 (n=2102)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2279 (IC base=+0.001)

- **PATRÓN** `ibs_15` < `0.3798` → IC=+0.282 (n=6305)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.3798 (IC base=+0.001)

- **PATRÓN** `dist_vwap_pct` > `0.7109` → IC=+0.266 (n=919)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7109 (IC base=+0.001)

### UPDOWN_GBM_15M_TARDIO#BTC#15min
- **FILTRO** `pct_spot_vs_ref` |x|> `0.0342` → IC=-0.216 (n=3222)
  - _Por qué funciona_: precio spot lejos de la referencia → señal GBM sobreextiende; riesgo de reversión
  - _Acción_: SKIP cuando `pct_spot_vs_ref` |x|> 0.0342
  - _Potencial_: sin este filtro IC_bueno=-0.075 (n=1079)

- **FILTRO** `sigma_h` < `0.0041` → IC=-0.206 (n=1075)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0041
  - _Potencial_: sin este filtro IC_bueno=-0.172 (n=3226)

- **FILTRO** `sigma_ewma_delta_pct` > `22.116` → IC=-0.235 (n=601)

  - _Acción_: SKIP cuando `sigma_ewma_delta_pct` > 22.116
  - _Potencial_: sin este filtro IC_bueno=-0.172 (n=3700)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1431` → IC=+0.284 (n=220)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1431 (IC base=+0.067)

- **PATRÓN** `ibs_15` > `0.7503` → IC=+0.311 (n=511)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.7503 (IC base=+0.067)

- **PATRÓN** `dist_vwap_pct` > `0.1068` → IC=+0.285 (n=333)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.1068 (IC base=+0.067)

- **PATRÓN** `dist_vwap_pct` < `0.5549` → IC=+0.284 (n=573)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.5549 (IC base=+0.067)

- **PATRÓN** `sigma_ewma_delta_pct` > `21.573` → IC=+0.133 (n=254)

  - _Acción_: Kelly boost +0.66€ cuando `sigma_ewma_delta_pct` > 21.573 (IC base=+0.067)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0659` → IC=+0.217 (n=90)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.0659 (IC base=-0.181)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1404` → IC=+0.281 (n=39)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1404 (IC base=-0.181)

- **PATRÓN** `ibs_15` < `0.6353` → IC=+0.283 (n=90)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.6353 (IC base=-0.181)

- **PATRÓN** `dist_vwap_pct` < `0.052` → IC=+0.260 (n=73)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.052 (IC base=-0.181)

- **PATRÓN** `ballena_activa_n` < `381.0` → IC=+0.293 (n=90)

  - _Acción_: Kelly boost +1.00€ cuando `ballena_activa_n` < 381.0 (IC base=-0.181)

### UPDOWN_GBM_15M_TARDIO#ETH#15min
- **FILTRO** `libro_spread` > `0.01` → IC=-0.132 (n=17)

  - _Acción_: SKIP cuando `libro_spread` > 0.01
  - _Potencial_: sin este filtro IC_bueno=+0.154 (n=920)

- **PATRÓN** `sigma_h` < `0.0067` → IC=+0.160 (n=703)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.80€ cuando `sigma_h` < 0.0067 (IC base=+0.149)

- **PATRÓN** `sigma_h` > `0.0053` → IC=+0.152 (n=469)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +0.76€ cuando `sigma_h` > 0.0053 (IC base=+0.149)

- **PATRÓN** `drift_60min` |x|≤ `0.0718` → IC=+0.177 (n=311)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.89€ cuando `drift_60min` |x|≤ 0.0718 (IC base=+0.149)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.2968` → IC=+0.182 (n=558)

  - _Acción_: Kelly boost +0.91€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.2968 (IC base=+0.149)

- **PATRÓN** `hora_utc` > `11.0` → IC=+0.173 (n=503)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +0.87€ cuando `hora_utc` > 11.0 (IC base=+0.149)

- **PATRÓN** `ibs_15` > `0.5632` → IC=+0.240 (n=703)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.5632 (IC base=+0.149)

- **PATRÓN** `dist_vwap_pct` > `0.6666` → IC=+0.167 (n=139)

  - _Acción_: Kelly boost +0.83€ cuando `dist_vwap_pct` > 0.6666 (IC base=+0.149)

- **PATRÓN** `dist_vwap_pct` < `0.1597` → IC=+0.149 (n=539)

  - _Acción_: Kelly boost +0.74€ cuando `dist_vwap_pct` < 0.1597 (IC base=+0.149)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.577` → IC=+0.250 (n=130)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.577 (IC base=+0.149)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.154 (n=920)

  - _Acción_: Kelly boost +0.77€ cuando `libro_spread` < 0.01 (IC base=+0.149)

- **PATRÓN** `libro_liquidez` > `5252.8024` → IC=+0.173 (n=469)

  - _Acción_: Kelly boost +0.87€ cuando `libro_liquidez` > 5252.8024 (IC base=+0.149)

- **PATRÓN** `sigma_h` < `0.0065` → IC=+0.252 (n=1685)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0065 (IC base=+0.234)

- **PATRÓN** `drift_60min` |x|≤ `0.4821` → IC=+0.242 (n=2527)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.4821 (IC base=+0.234)

- **PATRÓN** `drift_15min` |x|≤ `0.8367` → IC=+0.248 (n=2224)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 0.8367 (IC base=+0.234)

- **PATRÓN** `delta_ratio_macro` |x|> `0.196` → IC=+0.256 (n=1146)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.196 (IC base=+0.234)

- **PATRÓN** `hora_utc` > `17.0` → IC=+0.242 (n=933)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 17.0 (IC base=+0.234)

- **PATRÓN** `hora_utc` < `6.0` → IC=+0.239 (n=1117)
  - _Por qué funciona_: hora temprana → mercados cripto menos líquidos, spreads más amplios; edge real menor
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` < 6.0 (IC base=+0.234)

- **PATRÓN** `ibs_15` < `0.3991` → IC=+0.264 (n=2527)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.3991 (IC base=+0.234)

- **PATRÓN** `dist_vwap_pct` > `0.2406` → IC=+0.252 (n=854)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2406 (IC base=+0.234)

- **PATRÓN** `sigma_ewma_delta_pct` > `5.574` → IC=+0.238 (n=1090)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 5.574 (IC base=+0.234)

- **PATRÓN** `sigma_ewma_delta_pct` < `12.254` → IC=+0.238 (n=2651)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` < 12.254 (IC base=+0.234)

### UPDOWN_GBM_15M_TARDIO#SOL#15min
- **FILTRO** `pct_spot_vs_ref` |x|> `0.1987` → IC=-0.302 (n=381)
  - _Por qué funciona_: precio spot lejos de la referencia → señal GBM sobreextiende; riesgo de reversión
  - _Acción_: SKIP cuando `pct_spot_vs_ref` |x|> 0.1987
  - _Potencial_: sin este filtro IC_bueno=-0.173 (n=1146)

- **FILTRO** `drift_60min` |x|> `0.1729` → IC=-0.279 (n=519)
  - _Por qué funciona_: drift fuerte en 1h → el movimiento ya está priceado en Polymarket; edge agotado
  - _Acción_: SKIP cuando `drift_60min` |x|> 0.1729
  - _Potencial_: sin este filtro IC_bueno=-0.167 (n=1008)

- **FILTRO** `drift_15min` |x|> `1.0221` → IC=-0.304 (n=381)
  - _Por qué funciona_: drift fuerte en 15min → momentum reciente ya en el precio Polymarket
  - _Acción_: SKIP cuando `drift_15min` |x|> 1.0221
  - _Potencial_: sin este filtro IC_bueno=-0.172 (n=1146)

- **FILTRO** `libro_spread` > `0.03` → IC=-0.274 (n=144)

  - _Acción_: SKIP cuando `libro_spread` > 0.03
  - _Potencial_: sin este filtro IC_bueno=-0.198 (n=1383)

- **PATRÓN** `delta_ratio_macro` |x|> `0.1478` → IC=+0.188 (n=46)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.94€ cuando `delta_ratio_macro` |x|> 0.1478 (IC base=-0.206)

- **PATRÓN** `ibs_15` > `0.9231` → IC=+0.380 (n=23)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.9231 (IC base=-0.206)

- **PATRÓN** `dist_vwap_pct` < `0.4298` → IC=+0.158 (n=77)

  - _Acción_: Kelly boost +0.79€ cuando `dist_vwap_pct` < 0.4298 (IC base=-0.206)

- **PATRÓN** `delta_ratio_macro` |x|> `0.2143` → IC=+0.251 (n=348)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.2143 (IC base=-0.026)

- **PATRÓN** `ibs_15` < `0.381` → IC=+0.297 (n=1043)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.381 (IC base=-0.026)

- **PATRÓN** `dist_vwap_pct` < `0.2888` → IC=+0.258 (n=1004)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.2888 (IC base=-0.026)

### UPDOWN_GBM_15M_TARDIO#XRP#15min
- **FILTRO** `pct_spot_vs_ref` |x|> `0.1213` → IC=-0.273 (n=874)
  - _Por qué funciona_: precio spot lejos de la referencia → señal GBM sobreextiende; riesgo de reversión
  - _Acción_: SKIP cuando `pct_spot_vs_ref` |x|> 0.1213
  - _Potencial_: sin este filtro IC_bueno=-0.170 (n=876)

- **FILTRO** `sigma_h` > `0.012` → IC=-0.243 (n=1312)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.012
  - _Potencial_: sin este filtro IC_bueno=-0.157 (n=438)

- **FILTRO** `drift_15min` |x|> `1.2903` → IC=-0.284 (n=437)
  - _Por qué funciona_: drift fuerte en 15min → momentum reciente ya en el precio Polymarket
  - _Acción_: SKIP cuando `drift_15min` |x|> 1.2903
  - _Potencial_: sin este filtro IC_bueno=-0.200 (n=1313)

- **FILTRO** `libro_spread` > `0.04` → IC=-0.241 (n=25)

  - _Acción_: SKIP cuando `libro_spread` > 0.04
  - _Potencial_: sin este filtro IC_bueno=-0.221 (n=1725)

- **PATRÓN** `delta_ratio_macro` |x|> `0.132` → IC=+0.196 (n=21)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +0.98€ cuando `delta_ratio_macro` |x|> 0.132 (IC base=-0.222)

- **PATRÓN** `ibs_15` > `0.5856` → IC=+0.326 (n=21)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.5856 (IC base=-0.222)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0706` → IC=+0.281 (n=1280)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.0706 (IC base=-0.009)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.1182` → IC=+0.284 (n=624)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.1182 (IC base=-0.009)

- **PATRÓN** `ibs_15` < `0.3333` → IC=+0.294 (n=1438)
  - _Por qué funciona_: IBS bajo (precio cerca del mínimo) → sobreventa de corto plazo; BUY_NO menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` < 0.3333 (IC base=-0.009)

- **PATRÓN** `dist_vwap_pct` > `0.7886` → IC=+0.323 (n=274)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.7886 (IC base=-0.009)

### UPDOWN_GBM_ETH_15M_HORA7
- **PATRÓN** `sigma_h` < `0.0064` → IC=+0.177 (n=60)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.89€ cuando `sigma_h` < 0.0064 (IC base=+0.109)

- **PATRÓN** `drift_60min` |x|≤ `0.1106` → IC=+0.167 (n=46)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.83€ cuando `drift_60min` |x|≤ 0.1106 (IC base=+0.109)

- **PATRÓN** `drift_15min` |x|≤ `0.7471` → IC=+0.157 (n=68)

  - _Acción_: Kelly boost +0.79€ cuando `drift_15min` |x|≤ 0.7471 (IC base=+0.109)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.2338` → IC=+0.189 (n=43)

  - _Acción_: Kelly boost +0.94€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.2338 (IC base=+0.109)

- **PATRÓN** `ibs_15` > `0.8357` → IC=+0.318 (n=31)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8357 (IC base=+0.109)

- **PATRÓN** `dist_vwap_pct` < `0.0949` → IC=+0.221 (n=41)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.0949 (IC base=+0.109)

- **PATRÓN** `sigma_ewma_delta_pct` > `20.341` → IC=+0.206 (n=15)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 20.341 (IC base=+0.109)

- **PATRÓN** `ballena_activa_n` < `56.0` → IC=+0.177 (n=29)

  - _Acción_: Kelly boost +0.89€ cuando `ballena_activa_n` < 56.0 (IC base=+0.109)

- **PATRÓN** `drift_60min` |x|≤ `0.0863` → IC=+0.167 (n=79)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.83€ cuando `drift_60min` |x|≤ 0.0863 (IC base=+0.049)

- **PATRÓN** `dist_vwap_pct` > `0.1929` → IC=+0.140 (n=98)

  - _Acción_: Kelly boost +0.70€ cuando `dist_vwap_pct` > 0.1929 (IC base=+0.049)

### UPDOWN_GBM_ETH_15M_HORA7#ETH#15min
- **PATRÓN** `sigma_h` < `0.0064` → IC=+0.177 (n=60)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +0.89€ cuando `sigma_h` < 0.0064 (IC base=+0.109)

- **PATRÓN** `drift_60min` |x|≤ `0.1106` → IC=+0.167 (n=46)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.83€ cuando `drift_60min` |x|≤ 0.1106 (IC base=+0.109)

- **PATRÓN** `drift_15min` |x|≤ `0.7471` → IC=+0.157 (n=68)

  - _Acción_: Kelly boost +0.79€ cuando `drift_15min` |x|≤ 0.7471 (IC base=+0.109)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.2338` → IC=+0.189 (n=43)

  - _Acción_: Kelly boost +0.94€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.2338 (IC base=+0.109)

- **PATRÓN** `ibs_15` > `0.8357` → IC=+0.318 (n=31)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8357 (IC base=+0.109)

- **PATRÓN** `dist_vwap_pct` < `0.0949` → IC=+0.221 (n=41)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` < 0.0949 (IC base=+0.109)

- **PATRÓN** `sigma_ewma_delta_pct` > `20.341` → IC=+0.206 (n=15)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 20.341 (IC base=+0.109)

- **PATRÓN** `ballena_activa_n` < `56.0` → IC=+0.177 (n=29)

  - _Acción_: Kelly boost +0.89€ cuando `ballena_activa_n` < 56.0 (IC base=+0.109)

- **PATRÓN** `drift_60min` |x|≤ `0.0863` → IC=+0.167 (n=79)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +0.83€ cuando `drift_60min` |x|≤ 0.0863 (IC base=+0.049)

- **PATRÓN** `dist_vwap_pct` > `0.1929` → IC=+0.140 (n=98)

  - _Acción_: Kelly boost +0.70€ cuando `dist_vwap_pct` > 0.1929 (IC base=+0.049)

### UPDOWN_GBM_IBS_ALTO
- **PATRÓN** `sigma_h` < `0.0035` → IC=+0.296 (n=523)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0035 (IC base=+0.285)

- **PATRÓN** `sigma_h` > `0.0067` → IC=+0.294 (n=523)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0067 (IC base=+0.285)

- **PATRÓN** `drift_60min` |x|≤ `0.0713` → IC=+0.305 (n=690)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0713 (IC base=+0.285)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0669` → IC=+0.287 (n=1566)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.0669 (IC base=+0.285)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.215` → IC=+0.288 (n=964)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.215 (IC base=+0.285)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.295 (n=1630)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 4.0 (IC base=+0.285)

- **PATRÓN** `ibs_15` > `0.8354` → IC=+0.309 (n=1567)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8354 (IC base=+0.285)

- **PATRÓN** `dist_vwap_pct` > `0.2762` → IC=+0.317 (n=666)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2762 (IC base=+0.285)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.521` → IC=+0.380 (n=340)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.521 (IC base=+0.285)

- **PATRÓN** `libro_liquidez` > `12924.9386` → IC=+0.302 (n=523)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 12924.9386 (IC base=+0.285)

### UPDOWN_GBM_IBS_ALTO#BTC#15min
- **PATRÓN** `sigma_h` < `0.0031` → IC=+0.303 (n=277)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0031 (IC base=+0.279)

- **PATRÓN** `sigma_h` > `0.006` → IC=+0.284 (n=276)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.006 (IC base=+0.279)

- **PATRÓN** `drift_60min` |x|≤ `0.076` → IC=+0.292 (n=364)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.076 (IC base=+0.279)

- **PATRÓN** `drift_15min` |x|≤ `0.3894` → IC=+0.281 (n=276)

  - _Acción_: Kelly boost +1.00€ cuando `drift_15min` |x|≤ 0.3894 (IC base=+0.279)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.2243` → IC=+0.289 (n=501)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.2243 (IC base=+0.279)

- **PATRÓN** `hora_utc` > `6.0` → IC=+0.300 (n=762)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 6.0 (IC base=+0.279)

- **PATRÓN** `ibs_15` > `0.8535` → IC=+0.304 (n=738)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8535 (IC base=+0.279)

- **PATRÓN** `dist_vwap_pct` > `0.2614` → IC=+0.310 (n=346)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2614 (IC base=+0.279)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.371` → IC=+0.382 (n=193)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.371 (IC base=+0.279)

- **PATRÓN** `libro_spread` < `0.01` → IC=+0.279 (n=1068)

  - _Acción_: Kelly boost +1.00€ cuando `libro_spread` < 0.01 (IC base=+0.279)

- **PATRÓN** `libro_liquidez` > `14276.8575` → IC=+0.314 (n=375)

  - _Acción_: Kelly boost +1.00€ cuando `libro_liquidez` > 14276.8575 (IC base=+0.279)

### UPDOWN_GBM_IBS_ALTO#ETH#15min
- **PATRÓN** `sigma_h` < `0.0046` → IC=+0.302 (n=327)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` < 0.0046 (IC base=+0.291)

- **PATRÓN** `sigma_h` > `0.0055` → IC=+0.298 (n=494)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: Kelly boost +1.00€ cuando `sigma_h` > 0.0055 (IC base=+0.291)

- **PATRÓN** `drift_60min` |x|≤ `0.0504` → IC=+0.325 (n=249)
  - _Por qué funciona_: drift moderado → precio aún no ha reaccionado del todo; lag explotable
  - _Acción_: Kelly boost +1.00€ cuando `drift_60min` |x|≤ 0.0504 (IC base=+0.291)

- **PATRÓN** `delta_ratio_macro` |x|> `0.0634` → IC=+0.294 (n=741)
  - _Por qué funciona_: flow macro dominante → el lado comprador/vendedor ya fijó el precio en Polymarket
  - _Acción_: Kelly boost +1.00€ cuando `delta_ratio_macro` |x|> 0.0634 (IC base=+0.291)

- **PATRÓN** `divergencia_cvd_spot_perp` |x|≤ `0.101` → IC=+0.308 (n=232)

  - _Acción_: Kelly boost +1.00€ cuando `divergencia_cvd_spot_perp` |x|≤ 0.101 (IC base=+0.291)

- **PATRÓN** `hora_utc` > `4.0` → IC=+0.298 (n=760)
  - _Por qué funciona_: hora tardía/noche → sesión US cerrada, menos participantes informados; señales más ruidosas
  - _Acción_: Kelly boost +1.00€ cuando `hora_utc` > 4.0 (IC base=+0.291)

- **PATRÓN** `ibs_15` > `0.8448` → IC=+0.317 (n=741)
  - _Por qué funciona_: IBS alto (precio cerca del máximo) → sobrecompra de corto plazo; BUY_YES menos fiable
  - _Acción_: Kelly boost +1.00€ cuando `ibs_15` > 0.8448 (IC base=+0.291)

- **PATRÓN** `dist_vwap_pct` > `0.2918` → IC=+0.318 (n=322)

  - _Acción_: Kelly boost +1.00€ cuando `dist_vwap_pct` > 0.2918 (IC base=+0.291)

- **PATRÓN** `sigma_ewma_delta_pct` > `22.707` → IC=+0.372 (n=147)

  - _Acción_: Kelly boost +1.00€ cuando `sigma_ewma_delta_pct` > 22.707 (IC base=+0.291)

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
  - _Potencial_: sin este filtro IC_bueno=-0.079 (n=397)

- **FILTRO** `sigma_h` > `0.007` → IC=-0.184 (n=131)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.007
  - _Potencial_: sin este filtro IC_bueno=-0.089 (n=397)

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
  - _Potencial_: sin este filtro IC_bueno=-0.108 (n=49)

- **FILTRO** `sigma_h` > `0.0083` → IC=-0.400 (n=18)
  - _Por qué funciona_: alta volatilidad → el modelo GBM sobreestima la señal; el mercado es más aleatorio
  - _Acción_: SKIP cuando `sigma_h` > 0.0083
  - _Potencial_: sin este filtro IC_bueno=-0.103 (n=56)

- **FILTRO** `sigma_h` < `0.0051` → IC=-0.250 (n=18)
  - _Por qué funciona_: baja volatilidad → señal GBM más fiable; el spread de Polymarket cubre mejor el edge
  - _Acción_: SKIP cuando `sigma_h` < 0.0051
  - _Potencial_: sin este filtro IC_bueno=-0.155 (n=56)

- **FILTRO** `delta_ratio_macro` |x|≤ `0.0571` → IC=-0.200 (n=18)
  - _Por qué funciona_: flow macro débil → el mercado no ha procesado aún la presión; lag explotable
  - _Acción_: SKIP cuando `delta_ratio_macro` |x|≤ 0.0571
  - _Potencial_: sin este filtro IC_bueno=-0.172 (n=56)

- **FILTRO** `ballena_activa_n` > `3.0` → IC=-0.200 (n=38)

  - _Acción_: SKIP cuando `ballena_activa_n` > 3.0
  - _Potencial_: sin este filtro IC_bueno=-0.033 (n=13)

### WEEKLY_PRICE
- **PATRÓN** `ratio` < `0.9866` → IC=+0.252 (n=578)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` < 0.9866 (IC base=+0.122)

- **PATRÓN** `T_h` > `119.8535` → IC=+0.349 (n=3525)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 119.8535 (IC base=+0.328)

- **PATRÓN** `ratio` > `1.0005` → IC=+0.299 (n=1050)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` > 1.0005 (IC base=+0.328)

### WEEKLY_PRICE#BTC
- **PATRÓN** `ratio` < `0.9756` → IC=+0.190 (n=217)

  - _Acción_: Kelly boost +0.95€ cuando `ratio` < 0.9756 (IC base=+0.064)

- **PATRÓN** `T_h` > `111.89` → IC=+0.318 (n=1321)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 111.89 (IC base=+0.296)

- **PATRÓN** `ratio` > `1.0413` → IC=+0.442 (n=188)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` > 1.0413 (IC base=+0.296)

### WEEKLY_PRICE#ETH
- **PATRÓN** `ratio` < `0.9775` → IC=+0.361 (n=293)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` < 0.9775 (IC base=+0.185)

- **PATRÓN** `T_h` > `114.1701` → IC=+0.345 (n=1294)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 114.1701 (IC base=+0.312)

- **PATRÓN** `ratio` > `1.0204` → IC=+0.411 (n=325)

  - _Acción_: Kelly boost +1.00€ cuando `ratio` > 1.0204 (IC base=+0.312)

### WEEKLY_PRICE#SOL
- **PATRÓN** `T_h` > `146.0788` → IC=+0.409 (n=306)

  - _Acción_: Kelly boost +1.00€ cuando `T_h` > 146.0788 (IC base=+0.396)

## Estrategias nuevas sugeridas
_Derivadas de los patrones aprendidos:_

- **H-IBS-UPDOWN_GBM#15min**: dentro de BUY_YES, IBS > 0.551 sube el IC de +0.132 a +0.207 en UPDOWN_GBM#15min (n=6151). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM#BTC#15min**: dentro de BUY_YES, IBS > 0.7013 sube el IC de +0.208 a +0.274 en UPDOWN_GBM#BTC#15min (n=942). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM#ETH#15min**: dentro de BUY_YES, IBS > 0.4733 sube el IC de +0.131 a +0.217 en UPDOWN_GBM#ETH#15min (n=1212). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM#XRP#15min**: dentro de BUY_YES, IBS > 0.6939 sube el IC de +0.137 a +0.232 en UPDOWN_GBM#XRP#15min (n=1143). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO**: dentro de BUY_YES, IBS > 0.6306 sube el IC de -0.086 a +0.277 en UPDOWN_GBM_15M_TARDIO (n=1399). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO**: dentro de BUY_NO, IBS < 0.3798 sube el IC de +0.001 a +0.282 en UPDOWN_GBM_15M_TARDIO (n=6305). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#BTC#15min**: dentro de BUY_YES, IBS > 0.7503 sube el IC de +0.067 a +0.311 en UPDOWN_GBM_15M_TARDIO#BTC#15min (n=511). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#BTC#15min**: dentro de BUY_NO, IBS < 0.6353 sube el IC de -0.181 a +0.283 en UPDOWN_GBM_15M_TARDIO#BTC#15min (n=90). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#ETH#15min**: dentro de BUY_YES, IBS > 0.5632 sube el IC de +0.149 a +0.240 en UPDOWN_GBM_15M_TARDIO#ETH#15min (n=703). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#ETH#15min**: dentro de BUY_NO, IBS < 0.3991 sube el IC de +0.234 a +0.264 en UPDOWN_GBM_15M_TARDIO#ETH#15min (n=2527). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#SOL#15min**: dentro de BUY_YES, IBS > 0.9231 sube el IC de -0.206 a +0.380 en UPDOWN_GBM_15M_TARDIO#SOL#15min (n=23). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#SOL#15min**: dentro de BUY_NO, IBS < 0.381 sube el IC de -0.026 a +0.297 en UPDOWN_GBM_15M_TARDIO#SOL#15min (n=1043). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#XRP#15min**: dentro de BUY_YES, IBS > 0.5856 sube el IC de -0.222 a +0.326 en UPDOWN_GBM_15M_TARDIO#XRP#15min (n=21). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_TARDIO#XRP#15min**: dentro de BUY_NO, IBS < 0.3333 sube el IC de -0.009 a +0.294 en UPDOWN_GBM_15M_TARDIO#XRP#15min (n=1438). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_ETH_15M_HORA7**: dentro de BUY_YES, IBS > 0.8357 sube el IC de +0.109 a +0.318 en UPDOWN_GBM_ETH_15M_HORA7 (n=31). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_ETH_15M_HORA7#ETH#15min**: dentro de BUY_YES, IBS > 0.8357 sube el IC de +0.109 a +0.318 en UPDOWN_GBM_ETH_15M_HORA7#ETH#15min (n=31). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_IBS_ALTO**: dentro de BUY_YES, IBS > 0.8354 sube el IC de +0.285 a +0.309 en UPDOWN_GBM_IBS_ALTO (n=1567). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_IBS_ALTO#BTC#15min**: dentro de BUY_YES, IBS > 0.8535 sube el IC de +0.279 a +0.304 en UPDOWN_GBM_IBS_ALTO#BTC#15min (n=738). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_IBS_ALTO#ETH#15min**: dentro de BUY_YES, IBS > 0.8448 sube el IC de +0.291 a +0.317 en UPDOWN_GBM_IBS_ALTO#ETH#15min (n=741). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD**: dentro de BUY_YES, IBS > 0.7862 sube el IC de +0.363 a +0.390 en UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD (n=862). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min**: dentro de BUY_YES, IBS > 0.8021 sube el IC de +0.361 a +0.380 en UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min (n=415). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.
- **H-IBS-UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min**: dentro de BUY_YES, IBS > 0.7574 sube el IC de +0.364 a +0.398 en UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min (n=447). Ya aplicado como kelly_boost=+1.00€ automático (shadow) — no es señal de reversión a la dirección contraria.

## Estado de aprendizaje por estrategia

| Estrategia | n | IC | PNL | Filtros | Patrones |
|---|---|---|---|---|---|
| ✅ BALLENAS_CONFIRMADAS_15M | 2408 | +0.084 | +268.36€ | 1 | 6 |
| ✅ BALLENAS_CONFIRMADAS_15M#15min | 2408 | +0.084 | +268.36€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M#DOGE | 31 | +0.045 | -0.33€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M#DOGE#15min | 31 | +0.045 | -0.33€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M#ETH | 1996 | +0.085 | +228.87€ | 0 | 0 |
| ✅ BALLENAS_CONFIRMADAS_15M#ETH#15min | 1996 | +0.085 | +228.87€ | 1 | 9 |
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
| ✅ BALLENAS_TARDIAS | 52493 | -0.084 | -6632.27€ | 1 | 0 |
| ✅ BALLENAS_TARDIAS#15min | 3526 | +0.084 | -326.50€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS#5min | 48967 | -0.097 | -6305.77€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS#BNB | 5088 | -0.116 | -816.49€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS#BNB#5min | 5088 | -0.116 | -816.49€ | 1 | 0 |
| ✅ BALLENAS_TARDIAS#BTC | 3526 | +0.084 | -326.50€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS#BTC#15min | 3526 | +0.084 | -326.50€ | 0 | 1 |
| ✅ BALLENAS_TARDIAS#DOGE | 5129 | -0.108 | -957.76€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS#DOGE#5min | 5129 | -0.108 | -957.76€ | 1 | 0 |
| ✅ BALLENAS_TARDIAS#ETH | 15178 | -0.038 | -1361.05€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS#ETH#5min | 15178 | -0.038 | -1361.05€ | 1 | 0 |
| ✅ BALLENAS_TARDIAS#SOL | 14135 | -0.121 | -1627.38€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS#SOL#5min | 14135 | -0.121 | -1627.38€ | 1 | 0 |
| ✅ BALLENAS_TARDIAS#XRP | 9437 | -0.138 | -1543.09€ | 0 | 0 |
| ✅ BALLENAS_TARDIAS#XRP#5min | 9437 | -0.138 | -1543.09€ | 1 | 0 |
| ✅ CANDIDATA10_CONFIRMACION_CRUZADA | 60665 | -0.011 | +2385.85€ | 0 | 0 |
| ✅ CANDIDATA10_CONFIRMACION_CRUZADA#15min | 15617 | +0.004 | +1448.16€ | 0 | 0 |
| ✅ CANDIDATA10_CONFIRMACION_CRUZADA#5min | 45048 | -0.017 | +937.69€ | 0 | 0 |
| ✅ CANDIDATA10_CONFIRMACION_CRUZADA#BTC | 60665 | -0.011 | +2385.85€ | 0 | 0 |
| ✅ CANDIDATA10_CONFIRMACION_CRUZADA#BTC#15min | 15617 | +0.004 | +1448.16€ | 0 | 0 |
| ✅ CANDIDATA10_CONFIRMACION_CRUZADA#BTC#5min | 45048 | -0.017 | +937.69€ | 0 | 0 |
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
| ✅ FAVORITO_CONFIRMADO | 223825 | +0.112 | -9150.79€ | 0 | 6 |
| ✅ FAVORITO_CONFIRMADO#15min | 24266 | +0.177 | -814.16€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#240min | 1050 | +0.026 | -79.86€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#5min | 185818 | +0.105 | -7811.60€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#60min | 12691 | +0.094 | -445.16€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BNB | 30800 | +0.101 | -2236.21€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO#BNB#15min | 92 | -0.202 | +7.23€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO#BNB#240min | 15 | -0.243 | -11.78€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BNB#5min | 30670 | +0.102 | -2252.13€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BNB#60min | 23 | +0.140 | +20.47€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC | 41753 | +0.121 | -723.72€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC#15min | 5813 | +0.174 | -251.34€ | 0 | 9 |
| ✅ FAVORITO_CONFIRMADO#BTC#240min | 42 | -0.114 | -22.23€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC#5min | 30755 | +0.118 | -266.15€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#BTC#60min | 5143 | +0.080 | -184.00€ | 1 | 2 |
| ✅ FAVORITO_CONFIRMADO#DOGE | 30872 | +0.099 | -2111.00€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#DOGE#15min | 121 | -0.102 | +21.06€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO#DOGE#240min | 15 | -0.243 | -11.19€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#DOGE#5min | 30709 | +0.100 | -2136.21€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#DOGE#60min | 27 | -0.017 | +15.34€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH | 47987 | +0.123 | -1027.21€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH#15min | 11945 | +0.176 | -351.55€ | 1 | 6 |
| ✅ FAVORITO_CONFIRMADO#ETH#240min | 12 | -0.129 | -8.57€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH#5min | 31266 | +0.106 | -566.99€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#ETH#60min | 4764 | +0.101 | -100.09€ | 0 | 6 |
| ✅ FAVORITO_CONFIRMADO#SOL | 41605 | +0.111 | -1698.16€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#SOL#15min | 6194 | +0.197 | -257.09€ | 0 | 6 |
| ✅ FAVORITO_CONFIRMADO#SOL#240min | 953 | +0.049 | -25.90€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#SOL#5min | 31727 | +0.096 | -1215.48€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#SOL#60min | 2731 | +0.108 | -199.70€ | 1 | 4 |
| ✅ FAVORITO_CONFIRMADO#XRP | 30808 | +0.106 | -1354.48€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#XRP#15min | 101 | -0.131 | +17.52€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#XRP#240min | 13 | -0.022 | -0.19€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO#XRP#5min | 30691 | +0.107 | -1374.63€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION | 36646 | +0.188 | -2844.23€ | 2 | 5 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#15min | 36646 | +0.188 | -2844.23€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BNB | 8317 | +0.155 | -1071.42€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BNB#15min | 8317 | +0.155 | -1071.42€ | 0 | 2 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BTC | 5595 | +0.194 | -243.72€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#BTC#15min | 5595 | +0.194 | -243.72€ | 3 | 3 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#DOGE | 8066 | +0.171 | -754.20€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#DOGE#15min | 8066 | +0.171 | -754.20€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#ETH | 6689 | +0.252 | -230.63€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#ETH#15min | 6689 | +0.252 | -230.63€ | 0 | 4 |
| 🚫 FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#SOL | 79 | -0.204 | +13.76€ | 0 | 0 |
| 🚫 FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#SOL#15min | 79 | -0.204 | +13.76€ | 3 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#XRP | 7900 | +0.183 | -558.01€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_ALTACONVICCION#XRP#15min | 7900 | +0.183 | -558.01€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO | 1393 | +0.424 | -56.03€ | 0 | 5 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#15min | 1393 | +0.424 | -56.03€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#BTC | 594 | +0.438 | -6.97€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#BTC#15min | 594 | +0.438 | -6.97€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#DOGE | 5 | +0.089 | +0.24€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#DOGE#15min | 5 | +0.089 | +0.24€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#ETH | 528 | +0.421 | -23.69€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#ETH#15min | 528 | +0.421 | -23.69€ | 0 | 5 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#SOL | 257 | +0.400 | -21.51€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#SOL#15min | 257 | +0.400 | -21.51€ | 0 | 2 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#XRP | 5 | +0.018 | -2.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_15MIN_EXTREMO#XRP#15min | 5 | +0.018 | -2.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION | 129238 | +0.199 | -9468.81€ | 3 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#5min | 129238 | +0.199 | -9468.81€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB | 22419 | +0.174 | -2675.13€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BNB#5min | 22419 | +0.174 | -2675.13€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BTC | 20828 | +0.223 | -691.21€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#BTC#5min | 20828 | +0.223 | -691.21€ | 0 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#DOGE | 22156 | +0.180 | -2322.95€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#DOGE#5min | 22156 | +0.180 | -2322.95€ | 0 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#ETH | 21000 | +0.217 | -817.50€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#ETH#5min | 21000 | +0.217 | -817.50€ | 1 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#SOL | 21319 | +0.205 | -1246.93€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#SOL#5min | 21319 | +0.205 | -1246.93€ | 2 | 2 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#XRP | 21516 | +0.196 | -1715.09€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_ALTACONVICCION#XRP#5min | 21516 | +0.196 | -1715.09€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA | 50268 | +0.117 | +458.62€ | 0 | 3 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#5min | 50268 | +0.117 | +458.62€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#DOGE | 25021 | +0.118 | +303.69€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#DOGE#5min | 25021 | +0.118 | +303.69€ | 0 | 4 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#XRP | 25247 | +0.116 | +154.93€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_5MIN_BAJALATENCIA#XRP#5min | 25247 | +0.116 | +154.93€ | 0 | 3 |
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
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0 | 2103 | +0.063 | -109.27€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#240min | 725 | +0.046 | -64.18€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#60min | 1378 | +0.072 | -45.09€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#BTC | 82 | +0.107 | +3.65€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#BTC#240min | 82 | +0.107 | +3.65€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#ETH | 1669 | +0.069 | -64.10€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#ETH#240min | 291 | +0.053 | -19.00€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#ETH#60min | 1378 | +0.072 | -45.09€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#SOL | 352 | +0.025 | -48.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_60_240MIN_DEPTH_FASE0#SOL#240min | 352 | +0.025 | -48.82€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0 | 103220 | +0.101 | -2141.46€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#15min | 8386 | +0.095 | +170.63€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#5min | 94834 | +0.101 | -2312.09€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#BTC | 56301 | +0.105 | -487.99€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#BTC#15min | 8386 | +0.095 | +170.63€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#BTC#5min | 47915 | +0.106 | -658.62€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#ETH | 22281 | +0.110 | -79.28€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#ETH#5min | 22281 | +0.110 | -79.28€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#SOL | 24638 | +0.083 | -1574.19€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_DEPTH_FASE0#SOL#5min | 24638 | +0.083 | -1574.19€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION | 977 | +0.162 | -107.73€ | 1 | 3 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#15min | 977 | +0.162 | -107.73€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#SOL | 977 | +0.162 | -107.73€ | 0 | 0 |
| ✅ FAVORITO_CONFIRMADO_SOL_ALTACONVICCION#SOL#15min | 977 | +0.162 | -107.73€ | 1 | 3 |
| ✅ GBM_LATE_15M | 70326 | +0.102 | +39563.82€ | 0 | 19 |
| ✅ GBM_LATE_15M#15min | 70326 | +0.102 | +39563.82€ | 0 | 0 |
| ✅ GBM_LATE_15M#BNB | 11710 | +0.223 | +9973.05€ | 0 | 0 |
| ✅ GBM_LATE_15M#BNB#15min | 11710 | +0.223 | +9973.05€ | 0 | 21 |
| ✅ GBM_LATE_15M#BTC | 11015 | +0.176 | +8896.68€ | 0 | 0 |
| ✅ GBM_LATE_15M#BTC#15min | 11015 | +0.176 | +8896.68€ | 0 | 22 |
| ✅ GBM_LATE_15M#DOGE | 12572 | +0.207 | +9941.02€ | 0 | 0 |
| ✅ GBM_LATE_15M#DOGE#15min | 12572 | +0.207 | +9941.02€ | 0 | 20 |
| ✅ GBM_LATE_15M#ETH | 9355 | +0.063 | +3208.42€ | 0 | 0 |
| ✅ GBM_LATE_15M#ETH#15min | 9355 | +0.063 | +3208.42€ | 1 | 18 |
| ✅ GBM_LATE_15M#SOL | 9726 | -0.025 | +2514.46€ | 0 | 0 |
| ✅ GBM_LATE_15M#SOL#15min | 9726 | -0.025 | +2514.46€ | 3 | 15 |
| ✅ GBM_LATE_15M#XRP | 15948 | -0.020 | +5030.18€ | 0 | 0 |
| ✅ GBM_LATE_15M#XRP#15min | 15948 | -0.020 | +5030.18€ | 2 | 10 |
| ✅ GBM_LATE_15M_ESPACIO_ATR | 74826 | +0.088 | +43973.42€ | 0 | 16 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#15min | 74826 | +0.088 | +43973.42€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BNB | 14545 | -0.002 | +7634.65€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BNB#15min | 14545 | -0.002 | +7634.65€ | 3 | 8 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BTC | 16058 | +0.007 | +4465.02€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#BTC#15min | 16058 | +0.007 | +4465.02€ | 0 | 11 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#DOGE | 9962 | +0.296 | +11449.06€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#DOGE#15min | 9962 | +0.296 | +11449.06€ | 0 | 20 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#ETH | 14349 | +0.021 | +4666.75€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#ETH#15min | 14349 | +0.021 | +4666.75€ | 0 | 15 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#SOL | 11373 | +0.053 | +5367.15€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#SOL#15min | 11373 | +0.053 | +5367.15€ | 3 | 13 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#XRP | 8539 | +0.313 | +10390.79€ | 0 | 0 |
| ✅ GBM_LATE_15M_ESPACIO_ATR#XRP#15min | 8539 | +0.313 | +10390.79€ | 0 | 22 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE | 55308 | +0.179 | +45957.12€ | 0 | 21 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#15min | 55308 | +0.179 | +45957.12€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BNB | 8404 | +0.238 | +7746.59€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BNB#15min | 8404 | +0.238 | +7746.59€ | 0 | 22 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BTC | 8850 | +0.140 | +6646.27€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#BTC#15min | 8850 | +0.140 | +6646.27€ | 0 | 22 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#DOGE | 8884 | +0.224 | +7686.71€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#DOGE#15min | 8884 | +0.224 | +7686.71€ | 0 | 18 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#ETH | 9459 | +0.130 | +7431.28€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#ETH#15min | 9459 | +0.130 | +7431.28€ | 0 | 22 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#SOL | 10423 | +0.124 | +8115.46€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#SOL#15min | 10423 | +0.124 | +8115.46€ | 0 | 23 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#XRP | 9288 | +0.231 | +8330.80€ | 0 | 0 |
| ✅ GBM_LATE_15M_MULTIHORIZONTE#XRP#15min | 9288 | +0.231 | +8330.80€ | 0 | 26 |
| ✅ GBM_LATE_15M_PYCONFIRMADO | 15073 | +0.125 | +7647.60€ | 0 | 15 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#15min | 15073 | +0.125 | +7647.60€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BNB | 680 | +0.161 | +443.81€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BNB#15min | 680 | +0.161 | +443.81€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BTC | 4053 | +0.126 | +2167.99€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#BTC#15min | 4053 | +0.126 | +2167.99€ | 0 | 13 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#DOGE | 510 | +0.154 | +284.67€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#DOGE#15min | 510 | +0.154 | +284.67€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#ETH | 4404 | +0.124 | +2209.58€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#ETH#15min | 4404 | +0.124 | +2209.58€ | 0 | 16 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#SOL | 4069 | +0.099 | +1673.05€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#SOL#15min | 4069 | +0.099 | +1673.05€ | 0 | 13 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#XRP | 1357 | +0.168 | +868.50€ | 0 | 0 |
| ✅ GBM_LATE_15M_PYCONFIRMADO#XRP#15min | 1357 | +0.168 | +868.50€ | 0 | 28 |
| ✅ GBM_LATE_15M_TARDIO | 70738 | +0.190 | +59079.54€ | 0 | 20 |
| ✅ GBM_LATE_15M_TARDIO#15min | 70738 | +0.190 | +59079.54€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#BNB | 11195 | +0.248 | +10707.62€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#BNB#15min | 11195 | +0.248 | +10707.62€ | 0 | 21 |
| ✅ GBM_LATE_15M_TARDIO#BTC | 11355 | +0.143 | +8313.33€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#BTC#15min | 11355 | +0.143 | +8313.33€ | 0 | 23 |
| ✅ GBM_LATE_15M_TARDIO#DOGE | 11970 | +0.234 | +10773.56€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#DOGE#15min | 11970 | +0.234 | +10773.56€ | 0 | 20 |
| ✅ GBM_LATE_15M_TARDIO#ETH | 11745 | +0.145 | +8910.75€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#ETH#15min | 11745 | +0.145 | +8910.75€ | 0 | 24 |
| ✅ GBM_LATE_15M_TARDIO#SOL | 12478 | +0.130 | +9229.09€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#SOL#15min | 12478 | +0.130 | +9229.09€ | 0 | 21 |
| ✅ GBM_LATE_15M_TARDIO#XRP | 11995 | +0.241 | +11145.19€ | 0 | 0 |
| ✅ GBM_LATE_15M_TARDIO#XRP#15min | 11995 | +0.241 | +11145.19€ | 0 | 21 |
| ✅ GBM_LATE_5M | 17676 | +0.221 | +15024.58€ | 0 | 26 |
| ✅ GBM_LATE_5M#5min | 17676 | +0.221 | +15024.58€ | 0 | 0 |
| ✅ GBM_LATE_5M#BNB | 1960 | +0.255 | +1922.19€ | 0 | 0 |
| ✅ GBM_LATE_5M#BNB#5min | 1960 | +0.255 | +1922.19€ | 0 | 0 |
| ✅ GBM_LATE_5M#BTC | 3428 | +0.211 | +2935.32€ | 0 | 0 |
| ✅ GBM_LATE_5M#BTC#5min | 3428 | +0.211 | +2935.32€ | 0 | 25 |
| ✅ GBM_LATE_5M#DOGE | 1723 | +0.224 | +1472.69€ | 0 | 0 |
| ✅ GBM_LATE_5M#DOGE#5min | 1723 | +0.224 | +1472.69€ | 0 | 20 |
| ✅ GBM_LATE_5M#ETH | 5056 | +0.211 | +3979.44€ | 0 | 0 |
| ✅ GBM_LATE_5M#ETH#5min | 5056 | +0.211 | +3979.44€ | 0 | 27 |
| ✅ GBM_LATE_5M#SOL | 3230 | +0.230 | +2865.58€ | 0 | 0 |
| ✅ GBM_LATE_5M#SOL#5min | 3230 | +0.230 | +2865.58€ | 0 | 28 |
| ✅ GBM_LATE_5M#XRP | 2279 | +0.215 | +1849.37€ | 0 | 0 |
| ✅ GBM_LATE_5M#XRP#5min | 2279 | +0.215 | +1849.37€ | 0 | 0 |
| ✅ GBM_LATE_60M | 7491 | +0.095 | +2945.99€ | 0 | 10 |
| ✅ GBM_LATE_60M#60min | 7491 | +0.095 | +2945.99€ | 0 | 0 |
| ✅ GBM_LATE_60M#BNB | 337 | +0.282 | +376.88€ | 0 | 0 |
| ✅ GBM_LATE_60M#BNB#60min | 337 | +0.282 | +376.88€ | 0 | 0 |
| ✅ GBM_LATE_60M#BTC | 2190 | +0.061 | +655.48€ | 0 | 0 |
| ✅ GBM_LATE_60M#BTC#60min | 2190 | +0.061 | +655.48€ | 1 | 5 |
| ✅ GBM_LATE_60M#DOGE | 331 | +0.311 | +402.25€ | 0 | 0 |
| ✅ GBM_LATE_60M#DOGE#60min | 331 | +0.311 | +402.25€ | 0 | 0 |
| ✅ GBM_LATE_60M#ETH | 2052 | +0.060 | +657.96€ | 0 | 0 |
| ✅ GBM_LATE_60M#ETH#60min | 2052 | +0.060 | +657.96€ | 1 | 7 |
| ✅ GBM_LATE_60M#SOL | 2247 | +0.067 | +449.33€ | 0 | 0 |
| ✅ GBM_LATE_60M#SOL#60min | 2247 | +0.067 | +449.33€ | 0 | 11 |
| ✅ GBM_LATE_60M#XRP | 334 | +0.319 | +404.10€ | 0 | 0 |
| ✅ GBM_LATE_60M#XRP#60min | 334 | +0.319 | +404.10€ | 0 | 24 |
| 🚫 GBM_LATE_60M_FADE | 841 | -0.245 | -34.38€ | 7 | 0 |
| 🚫 GBM_LATE_60M_FADE#60min | 841 | -0.245 | -34.38€ | 0 | 0 |
| ✅ GBM_LATE_60M_FADE#BNB | 12 | +0.000 | +4.05€ | 0 | 0 |
| ✅ GBM_LATE_60M_FADE#BNB#60min | 12 | +0.000 | +4.05€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#BTC | 298 | -0.253 | -17.21€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#BTC#60min | 298 | -0.253 | -17.21€ | 3 | 0 |
| ✅ GBM_LATE_60M_FADE#DOGE | 10 | -0.083 | +0.19€ | 0 | 0 |
| ✅ GBM_LATE_60M_FADE#DOGE#60min | 10 | -0.083 | +0.19€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#ETH | 283 | -0.244 | -8.10€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#ETH#60min | 283 | -0.244 | -8.10€ | 7 | 0 |
| 🚫 GBM_LATE_60M_FADE#SOL | 234 | -0.246 | -12.33€ | 0 | 0 |
| 🚫 GBM_LATE_60M_FADE#SOL#60min | 234 | -0.246 | -12.33€ | 6 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO | 2803 | +0.094 | +782.58€ | 0 | 9 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#60min | 2803 | +0.094 | +782.58€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#BTC | 977 | +0.069 | +265.51€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#BTC#60min | 977 | +0.069 | +265.51€ | 1 | 4 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#DOGE | 64 | +0.197 | +38.87€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#DOGE#60min | 64 | +0.197 | +38.87€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#ETH | 834 | +0.054 | +160.87€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#ETH#60min | 834 | +0.054 | +160.87€ | 1 | 14 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#SOL | 721 | +0.157 | +250.64€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#SOL#60min | 721 | +0.157 | +250.64€ | 1 | 10 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#XRP | 207 | +0.122 | +66.69€ | 0 | 0 |
| ✅ GBM_LATE_60M_PYCONFIRMADO#XRP#60min | 207 | +0.122 | +66.69€ | 0 | 0 |
| ✅ LATE_WINDOW_5MIN | 460 | +0.303 | +546.53€ | 1 | 12 |
| ✅ LATE_WINDOW_5MIN#5min | 460 | +0.303 | +546.53€ | 0 | 0 |
| ✅ LATE_WINDOW_5MIN#BTC | 460 | +0.303 | +546.53€ | 0 | 0 |
| ✅ LATE_WINDOW_5MIN#BTC#5min | 460 | +0.303 | +546.53€ | 1 | 12 |
| ✅ LEADLAG_BTC_XRP_15M | 5353 | +0.096 | +1156.40€ | 0 | 0 |
| ✅ LEADLAG_BTC_XRP_15M#15min | 5353 | +0.096 | +1156.40€ | 0 | 0 |
| ✅ LEADLAG_BTC_XRP_15M#XRP | 5353 | +0.096 | +1156.40€ | 0 | 0 |
| ✅ LEADLAG_BTC_XRP_15M#XRP#15min | 5353 | +0.096 | +1156.40€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M | 2250 | +0.017 | +103.50€ | 3 | 0 |
| ✅ LIQUIDACIONES_15M#15min | 2250 | +0.017 | +103.50€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#BNB | 289 | +0.088 | +51.54€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#BNB#15min | 289 | +0.088 | +51.54€ | 0 | 3 |
| ✅ LIQUIDACIONES_15M#BTC | 398 | -0.018 | +6.39€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#BTC#15min | 398 | -0.018 | +6.39€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#DOGE | 225 | +0.029 | +17.29€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#DOGE#15min | 225 | +0.029 | +17.29€ | 1 | 0 |
| ✅ LIQUIDACIONES_15M#ETH | 478 | +0.025 | +23.99€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#ETH#15min | 478 | +0.025 | +23.99€ | 3 | 0 |
| ✅ LIQUIDACIONES_15M#SOL | 365 | -0.023 | -0.14€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#SOL#15min | 365 | -0.023 | -0.14€ | 2 | 0 |
| ✅ LIQUIDACIONES_15M#XRP | 495 | +0.019 | +4.43€ | 0 | 0 |
| ✅ LIQUIDACIONES_15M#XRP#15min | 495 | +0.019 | +4.43€ | 3 | 0 |
| ✅ LIQUIDACIONES_5M | 4836 | +0.021 | +233.66€ | 4 | 1 |
| ✅ LIQUIDACIONES_5M#5min | 4836 | +0.021 | +233.66€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BNB | 241 | +0.002 | -6.16€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BNB#5min | 241 | +0.002 | -6.16€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BTC | 926 | +0.023 | +62.96€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#BTC#5min | 926 | +0.023 | +62.96€ | 2 | 1 |
| ✅ LIQUIDACIONES_5M#DOGE | 387 | +0.066 | +96.17€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#DOGE#5min | 387 | +0.066 | +96.17€ | 0 | 5 |
| ✅ LIQUIDACIONES_5M#ETH | 1821 | +0.025 | +43.44€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#ETH#5min | 1821 | +0.025 | +43.44€ | 6 | 0 |
| ✅ LIQUIDACIONES_5M#SOL | 834 | +0.012 | +4.05€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#SOL#5min | 834 | +0.012 | +4.05€ | 3 | 0 |
| ✅ LIQUIDACIONES_5M#XRP | 627 | -0.001 | +33.19€ | 0 | 0 |
| ✅ LIQUIDACIONES_5M#XRP#5min | 627 | -0.001 | +33.19€ | 2 | 1 |
| ✅ LIQUIDACIONES_60M | 3047 | -0.035 | -10.16€ | 4 | 0 |
| ✅ LIQUIDACIONES_60M#60min | 3047 | -0.035 | -10.16€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#BTC | 913 | -0.040 | -20.81€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#BTC#60min | 913 | -0.040 | -20.81€ | 5 | 0 |
| ✅ LIQUIDACIONES_60M#ETH | 1104 | -0.022 | +13.77€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#ETH#60min | 1104 | -0.022 | +13.77€ | 1 | 0 |
| ✅ LIQUIDACIONES_60M#SOL | 993 | -0.050 | -5.15€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#SOL#60min | 993 | -0.050 | -5.15€ | 3 | 0 |
| ✅ LIQUIDACIONES_60M#XRP | 30 | +0.062 | +1.50€ | 0 | 0 |
| ✅ LIQUIDACIONES_60M#XRP#60min | 30 | +0.062 | +1.50€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0 | 23415 | -0.032 | -247.96€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#15min | 11420 | -0.029 | -19.60€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#5min | 11995 | -0.036 | -228.36€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BNB | 805 | -0.051 | -39.86€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BNB#15min | 413 | -0.035 | -2.73€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BNB#5min | 392 | -0.069 | -37.13€ | 3 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BTC | 6386 | -0.025 | -23.33€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BTC#15min | 3052 | -0.020 | +28.25€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#BTC#5min | 3334 | -0.031 | -51.58€ | 1 | 1 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#DOGE | 2109 | -0.033 | -16.52€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#DOGE#15min | 1093 | -0.032 | -9.65€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#DOGE#5min | 1016 | -0.034 | -6.87€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#ETH | 5400 | -0.029 | -26.42€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#ETH#15min | 2624 | -0.024 | +17.57€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#ETH#5min | 2776 | -0.034 | -43.99€ | 0 | 1 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#SOL | 4439 | -0.028 | +16.43€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#SOL#15min | 2183 | -0.027 | +18.10€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#SOL#5min | 2256 | -0.029 | -1.67€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#XRP | 4276 | -0.047 | -158.26€ | 0 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#XRP#15min | 2055 | -0.047 | -71.14€ | 1 | 0 |
| ✅ LIQUIDACIONES_DEPTH_FASE0#XRP#5min | 2221 | -0.047 | -87.12€ | 1 | 0 |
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
| ✅ MOMENTUM_IBS_15M_BALLENA | 79162 | -0.001 | +4108.82€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#15min | 79162 | -0.001 | +4108.82€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#BNB | 14119 | +0.027 | +1963.05€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#BNB#15min | 14119 | +0.027 | +1963.05€ | 2 | 4 |
| ✅ MOMENTUM_IBS_15M_BALLENA#BTC | 11558 | -0.038 | -169.57€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#BTC#15min | 11558 | -0.038 | -169.57€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#DOGE | 14267 | +0.026 | +1578.46€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#DOGE#15min | 14267 | +0.026 | +1578.46€ | 1 | 3 |
| ✅ MOMENTUM_IBS_15M_BALLENA#ETH | 11470 | -0.055 | -343.17€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#ETH#15min | 11470 | -0.055 | -343.17€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#SOL | 13237 | -0.004 | +377.63€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#SOL#15min | 13237 | -0.004 | +377.63€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#XRP | 14511 | +0.020 | +702.42€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_BALLENA#XRP#15min | 14511 | +0.020 | +702.42€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE | 7724 | -0.052 | -109.93€ | 4 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#15min | 7724 | -0.052 | -109.93€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BNB | 1271 | -0.002 | -14.77€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BNB#15min | 1271 | -0.002 | -14.77€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BTC | 2269 | -0.058 | -21.86€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#BTC#15min | 2269 | -0.058 | -21.86€ | 3 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#DOGE | 107 | -0.032 | -1.71€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#DOGE#15min | 107 | -0.032 | -1.71€ | 1 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#ETH | 832 | -0.115 | -32.64€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#ETH#15min | 832 | -0.115 | -32.64€ | 4 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#SOL | 2368 | -0.063 | -8.58€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#SOL#15min | 2368 | -0.063 | -8.58€ | 4 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#XRP | 877 | -0.021 | -30.36€ | 0 | 0 |
| ✅ MOMENTUM_IBS_15M_FADE#XRP#15min | 877 | -0.021 | -30.36€ | 1 | 0 |
| ✅ MOMENTUM_IBS_5M | 4204 | -0.001 | -20.40€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#5min | 4204 | -0.001 | -20.40€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#BNB | 133 | -0.033 | -0.70€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#BNB#5min | 133 | -0.033 | -0.70€ | 2 | 1 |
| ✅ MOMENTUM_IBS_5M#BTC | 1015 | -0.011 | -22.92€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#BTC#5min | 1015 | -0.011 | -22.92€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#DOGE | 139 | -0.004 | -2.34€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#DOGE#5min | 139 | -0.004 | -2.34€ | 2 | 0 |
| ✅ MOMENTUM_IBS_5M#ETH | 1327 | +0.006 | +6.88€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#ETH#5min | 1327 | +0.006 | +6.88€ | 1 | 0 |
| ✅ MOMENTUM_IBS_5M#SOL | 1392 | +0.006 | -0.70€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#SOL#5min | 1392 | +0.006 | -0.70€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#XRP | 198 | -0.015 | -0.63€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M#XRP#5min | 198 | -0.015 | -0.63€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA | 193531 | -0.078 | +2047.59€ | 5 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#5min | 193531 | -0.078 | +2047.59€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#BNB | 33490 | -0.076 | +1909.17€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#BNB#5min | 33490 | -0.076 | +1909.17€ | 5 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#BTC | 30007 | -0.101 | -1424.61€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#BTC#5min | 30007 | -0.101 | -1424.61€ | 7 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#DOGE | 33894 | -0.067 | +1650.49€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#DOGE#5min | 33894 | -0.067 | +1650.49€ | 6 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#ETH | 29563 | -0.102 | -1086.92€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#ETH#5min | 29563 | -0.102 | -1086.92€ | 4 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#SOL | 33802 | -0.060 | +156.49€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#SOL#5min | 33802 | -0.060 | +156.49€ | 3 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#XRP | 32775 | -0.068 | +842.98€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_BALLENA#XRP#5min | 32775 | -0.068 | +842.98€ | 4 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE | 9574 | -0.035 | -177.16€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#5min | 9574 | -0.035 | -177.16€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BNB | 1014 | -0.017 | -18.55€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BNB#5min | 1014 | -0.017 | -18.55€ | 1 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BTC | 2306 | -0.046 | -30.23€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#BTC#5min | 2306 | -0.046 | -30.23€ | 2 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#DOGE | 1017 | -0.022 | -31.54€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#DOGE#5min | 1017 | -0.022 | -31.54€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#ETH | 2698 | -0.023 | -29.73€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#ETH#5min | 2698 | -0.023 | -29.73€ | 2 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#SOL | 1332 | -0.063 | -30.88€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#SOL#5min | 1332 | -0.063 | -30.88€ | 6 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#XRP | 1207 | -0.034 | -36.22€ | 0 | 0 |
| ✅ MOMENTUM_IBS_5M_FADE#XRP#5min | 1207 | -0.034 | -36.22€ | 1 | 0 |
| ✅ ORDER_FLOW_5M | 2513 | +0.117 | +990.14€ | 0 | 4 |
| ✅ ORDER_FLOW_5M#5min | 2377 | +0.121 | +977.55€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#BNB | 545 | +0.140 | +279.34€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#BNB#5min | 545 | +0.140 | +279.34€ | 0 | 3 |
| ✅ ORDER_FLOW_5M#DOGE | 499 | +0.115 | +172.42€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#DOGE#5min | 499 | +0.115 | +172.42€ | 0 | 2 |
| ✅ ORDER_FLOW_5M#ETH | 430 | +0.130 | +202.57€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#ETH#5min | 430 | +0.130 | +202.57€ | 0 | 4 |
| ✅ ORDER_FLOW_5M#SOL | 405 | +0.134 | +197.76€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#SOL#5min | 405 | +0.134 | +197.76€ | 0 | 4 |
| ✅ ORDER_FLOW_5M#XRP | 498 | +0.086 | +125.46€ | 0 | 0 |
| ✅ ORDER_FLOW_5M#XRP#5min | 498 | +0.086 | +125.46€ | 0 | 1 |
| ✅ ORDER_FLOW_5M_REACTIVO | 2686 | -0.022 | -52.05€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#5min | 2686 | -0.022 | -52.05€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#BNB | 459 | +0.001 | +15.10€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#BNB#5min | 459 | +0.001 | +15.10€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#DOGE | 474 | -0.055 | -38.84€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#DOGE#5min | 474 | -0.055 | -38.84€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#ETH | 649 | -0.039 | -40.68€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#ETH#5min | 649 | -0.039 | -40.68€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#SOL | 561 | -0.010 | -8.66€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#SOL#5min | 561 | -0.010 | -8.66€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#XRP | 543 | -0.003 | +21.02€ | 0 | 0 |
| ✅ ORDER_FLOW_5M_REACTIVO#XRP#5min | 543 | -0.003 | +21.02€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM | 1440 | -0.043 | +140.68€ | 1 | 1 |
| ✅ PRICE_TARGET_GBM#BTC | 665 | -0.068 | +26.07€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#BTC#atexpiry | 519 | -0.066 | +52.59€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#BTC#reach | 146 | -0.074 | -26.52€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#ETH | 507 | -0.005 | +78.99€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#ETH#atexpiry | 368 | +0.011 | +88.16€ | 0 | 2 |
| ✅ PRICE_TARGET_GBM#ETH#reach | 139 | -0.046 | -9.17€ | 1 | 0 |
| ✅ PRICE_TARGET_GBM#SOL | 268 | -0.052 | +35.62€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#SOL#atexpiry | 230 | -0.052 | +31.21€ | 2 | 0 |
| ✅ PRICE_TARGET_GBM#SOL#reach | 38 | -0.050 | +4.42€ | 1 | 0 |
| ✅ PRICE_TARGET_GBM#atexpiry | 1117 | -0.038 | +171.96€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM#reach | 323 | -0.060 | -31.28€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE | 1829 | -0.187 | -42.02€ | 3 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#BTC | 728 | -0.175 | -10.94€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#BTC#atexpiry | 642 | -0.172 | -5.95€ | 3 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#BTC#reach | 86 | -0.193 | -4.99€ | 4 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#ETH | 618 | -0.197 | -32.50€ | 0 | 0 |
| 🚫 PRICE_TARGET_GBM_FADE#ETH#atexpiry | 542 | -0.202 | -35.97€ | 3 | 1 |
| ✅ PRICE_TARGET_GBM_FADE#ETH#reach | 76 | -0.154 | +3.47€ | 3 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#SOL | 483 | -0.191 | +1.42€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#SOL#atexpiry | 448 | -0.187 | -1.21€ | 5 | 0 |
| 🚫 PRICE_TARGET_GBM_FADE#SOL#reach | 35 | -0.230 | +2.63€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#atexpiry | 1632 | -0.187 | -43.13€ | 0 | 0 |
| ✅ PRICE_TARGET_GBM_FADE#reach | 197 | -0.188 | +1.11€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER | 631 | +0.374 | +558.12€ | 0 | 12 |
| ✅ RESOLUTION_SNIPER#BTC | 147 | +0.185 | +120.72€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER#BTC#sniper | 147 | +0.185 | +120.72€ | 0 | 8 |
| ✅ RESOLUTION_SNIPER#ETH | 143 | +0.376 | +109.53€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER#ETH#sniper | 143 | +0.376 | +109.53€ | 0 | 11 |
| ✅ RESOLUTION_SNIPER#SOL | 341 | +0.450 | +327.86€ | 0 | 0 |
| ✅ RESOLUTION_SNIPER#SOL#sniper | 341 | +0.450 | +327.86€ | 0 | 11 |
| ✅ RESOLUTION_SNIPER#sniper | 631 | +0.374 | +558.12€ | 0 | 0 |
| 🚫 SMART_FLOW_1H | 29 | -0.274 | -13.82€ | 0 | 0 |
| ✅ SMART_FLOW_1H#BTC | 12 | -0.086 | -3.30€ | 0 | 0 |
| ✅ STREAK_FADE_15M | 1104 | +0.044 | +104.66€ | 2 | 2 |
| ✅ STREAK_FADE_15M#15min | 1104 | +0.044 | +104.66€ | 0 | 0 |
| ✅ STREAK_FADE_15M#DOGE | 364 | +0.019 | +5.38€ | 0 | 0 |
| ✅ STREAK_FADE_15M#DOGE#15min | 364 | +0.019 | +5.38€ | 0 | 0 |
| ✅ STREAK_FADE_15M#ETH | 84 | +0.035 | +4.01€ | 0 | 0 |
| ✅ STREAK_FADE_15M#ETH#15min | 84 | +0.035 | +4.01€ | 1 | 4 |
| ✅ STREAK_FADE_15M#SOL | 87 | +0.039 | +10.03€ | 0 | 0 |
| ✅ STREAK_FADE_15M#SOL#15min | 87 | +0.039 | +10.03€ | 2 | 2 |
| ✅ STREAK_FADE_15M#XRP | 569 | +0.062 | +85.24€ | 0 | 0 |
| ✅ STREAK_FADE_15M#XRP#15min | 569 | +0.062 | +85.24€ | 0 | 2 |
| ✅ STREAK_FADE_5M | 3733 | -0.022 | -139.88€ | 0 | 0 |
| ✅ STREAK_FADE_5M#5min | 3733 | -0.022 | -139.88€ | 0 | 0 |
| ✅ STREAK_FADE_5M#DOGE | 1132 | -0.022 | -39.60€ | 0 | 0 |
| ✅ STREAK_FADE_5M#DOGE#5min | 1132 | -0.022 | -39.60€ | 0 | 0 |
| ✅ STREAK_FADE_5M#ETH | 651 | -0.025 | -25.42€ | 0 | 0 |
| ✅ STREAK_FADE_5M#ETH#5min | 651 | -0.025 | -25.42€ | 1 | 0 |
| ✅ STREAK_FADE_5M#SOL | 194 | -0.046 | -16.20€ | 0 | 0 |
| ✅ STREAK_FADE_5M#SOL#5min | 194 | -0.046 | -16.20€ | 4 | 0 |
| ✅ STREAK_FADE_5M#XRP | 1756 | -0.018 | -58.67€ | 0 | 0 |
| ✅ STREAK_FADE_5M#XRP#5min | 1756 | -0.018 | -58.67€ | 2 | 0 |
| ✅ STREAK_FADE_60M | 185 | +0.008 | -3.09€ | 1 | 3 |
| ✅ STREAK_FADE_60M#60min | 185 | +0.008 | -3.09€ | 0 | 0 |
| ✅ STREAK_FADE_60M#BNB | 13 | +0.108 | +6.89€ | 0 | 0 |
| ✅ STREAK_FADE_60M#BNB#60min | 13 | +0.108 | +6.89€ | 0 | 0 |
| ✅ STREAK_FADE_60M#DOGE | 11 | -0.021 | -2.73€ | 0 | 0 |
| ✅ STREAK_FADE_60M#DOGE#60min | 11 | -0.021 | -2.73€ | 0 | 0 |
| ✅ STREAK_FADE_60M#ETH | 55 | -0.009 | -0.52€ | 0 | 0 |
| ✅ STREAK_FADE_60M#ETH#60min | 55 | -0.009 | -0.52€ | 4 | 0 |
| ✅ STREAK_FADE_60M#SOL | 97 | -0.005 | -6.36€ | 0 | 0 |
| ✅ STREAK_FADE_60M#SOL#60min | 97 | -0.005 | -6.36€ | 1 | 1 |
| ✅ STREAK_FADE_60M#XRP | 9 | +0.021 | -0.37€ | 0 | 0 |
| ✅ STREAK_FADE_60M#XRP#60min | 9 | +0.021 | -0.37€ | 0 | 0 |
| ✅ STREAK_MOM_5M | 11884 | +0.013 | +63.23€ | 0 | 0 |
| ✅ STREAK_MOM_5M#5min | 11884 | +0.013 | +63.23€ | 0 | 0 |
| ✅ STREAK_MOM_5M#DOGE | 3050 | +0.017 | +24.03€ | 0 | 0 |
| ✅ STREAK_MOM_5M#DOGE#5min | 3050 | +0.017 | +24.03€ | 0 | 0 |
| ✅ STREAK_MOM_5M#ETH | 3203 | +0.010 | +18.22€ | 0 | 0 |
| ✅ STREAK_MOM_5M#ETH#5min | 3203 | +0.010 | +18.22€ | 1 | 0 |
| ✅ STREAK_MOM_5M#SOL | 3003 | +0.009 | +1.04€ | 0 | 0 |
| ✅ STREAK_MOM_5M#SOL#5min | 3003 | +0.009 | +1.04€ | 1 | 0 |
| ✅ STREAK_MOM_5M#XRP | 2628 | +0.014 | +19.94€ | 0 | 0 |
| ✅ STREAK_MOM_5M#XRP#5min | 2628 | +0.014 | +19.94€ | 2 | 0 |
| ✅ STRUCT_NO_15M | 14764 | +0.019 | +4.02€ | 4 | 0 |
| ✅ STRUCT_NO_15M#15min | 14764 | +0.019 | +4.02€ | 0 | 0 |
| ✅ STRUCT_NO_15M#BTC | 5923 | +0.020 | +3.26€ | 0 | 0 |
| ✅ STRUCT_NO_15M#BTC#15min | 5923 | +0.020 | +3.26€ | 1 | 0 |
| ✅ STRUCT_NO_15M#ETH | 5324 | +0.020 | +5.81€ | 0 | 0 |
| ✅ STRUCT_NO_15M#ETH#15min | 5324 | +0.020 | +5.81€ | 4 | 0 |
| ✅ STRUCT_NO_15M#SOL | 3517 | +0.014 | -5.05€ | 0 | 0 |
| ✅ STRUCT_NO_15M#SOL#15min | 3517 | +0.014 | -5.05€ | 1 | 0 |
| ✅ UPDOWN_GBM | 133398 | +0.060 | +12792.53€ | 0 | 0 |
| ✅ UPDOWN_GBM#15min | 33027 | +0.077 | +6438.59€ | 0 | 10 |
| ✅ UPDOWN_GBM#240min | 3783 | -0.000 | +43.82€ | 0 | 0 |
| ✅ UPDOWN_GBM#5min | 88046 | +0.062 | +6173.79€ | 0 | 0 |
| ✅ UPDOWN_GBM#60min | 8083 | -0.002 | +141.33€ | 1 | 0 |
| ✅ UPDOWN_GBM#BNB | 11689 | +0.103 | +2173.97€ | 0 | 0 |
| ✅ UPDOWN_GBM#BNB#15min | 2214 | +0.162 | +1026.37€ | 0 | 0 |
| ✅ UPDOWN_GBM#BNB#240min | 90 | -0.011 | -2.00€ | 0 | 0 |
| ✅ UPDOWN_GBM#BNB#5min | 9385 | +0.091 | +1149.59€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC | 30533 | +0.056 | +2692.42€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#15min | 4544 | +0.079 | +1015.02€ | 0 | 11 |
| ✅ UPDOWN_GBM#BTC#240min | 1124 | +0.000 | +23.88€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#5min | 21056 | +0.065 | +1560.33€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#60min | 3644 | -0.003 | +88.70€ | 0 | 0 |
| ✅ UPDOWN_GBM#BTC#daily | 165 | -0.063 | +4.50€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE | 14774 | +0.074 | +1609.31€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE#15min | 2084 | +0.155 | +893.44€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE#240min | 86 | +0.023 | -0.87€ | 0 | 0 |
| ✅ UPDOWN_GBM#DOGE#5min | 12604 | +0.061 | +716.74€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH | 31546 | +0.049 | +2266.41€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#15min | 7779 | +0.068 | +1207.20€ | 0 | 9 |
| ✅ UPDOWN_GBM#ETH#240min | 1086 | +0.005 | +15.95€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#5min | 19550 | +0.053 | +998.02€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#60min | 2978 | -0.003 | +44.05€ | 0 | 0 |
| ✅ UPDOWN_GBM#ETH#daily | 153 | -0.100 | +1.19€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL | 27293 | +0.042 | +1624.90€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#15min | 8886 | +0.034 | +518.44€ | 0 | 1 |
| ✅ UPDOWN_GBM#SOL#240min | 1000 | -0.011 | +8.48€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#5min | 15856 | +0.055 | +1099.60€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#60min | 1412 | +0.003 | +7.24€ | 0 | 0 |
| ✅ UPDOWN_GBM#SOL#daily | 139 | -0.138 | -8.85€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP | 17561 | +0.073 | +2427.36€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP#15min | 7520 | +0.088 | +1778.12€ | 0 | 11 |
| ✅ UPDOWN_GBM#XRP#240min | 397 | +0.006 | -1.62€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP#5min | 9595 | +0.064 | +649.51€ | 0 | 0 |
| ✅ UPDOWN_GBM#XRP#60min | 49 | +0.010 | +1.35€ | 0 | 0 |
| ✅ UPDOWN_GBM#daily | 457 | -0.099 | -3.16€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD | 1148 | +0.363 | +447.02€ | 0 | 10 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#15min | 1148 | +0.363 | +447.02€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC | 553 | +0.361 | +202.22€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#BTC#15min | 553 | +0.361 | +202.22€ | 0 | 13 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH | 595 | +0.364 | +244.80€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_CROSS_WINDOW_SPREAD#ETH#15min | 595 | +0.364 | +244.80€ | 0 | 13 |
| ✅ UPDOWN_GBM_15M_TARDIO | 31338 | -0.017 | +7817.54€ | 4 | 6 |
| ✅ UPDOWN_GBM_15M_TARDIO#15min | 31338 | -0.017 | +7817.54€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BNB | 2505 | -0.046 | +658.16€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BNB#15min | 2505 | -0.046 | +658.16€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BTC | 5856 | -0.115 | +345.84€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#BTC#15min | 5856 | -0.115 | +345.84€ | 3 | 10 |
| ✅ UPDOWN_GBM_15M_TARDIO#DOGE | 1294 | +0.218 | +1063.04€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#DOGE#15min | 1294 | +0.218 | +1063.04€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#ETH | 4306 | +0.215 | +2683.28€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#ETH#15min | 4306 | +0.215 | +2683.28€ | 1 | 21 |
| ✅ UPDOWN_GBM_15M_TARDIO#SOL | 8797 | -0.057 | +1334.53€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#SOL#15min | 8797 | -0.057 | +1334.53€ | 4 | 6 |
| ✅ UPDOWN_GBM_15M_TARDIO#XRP | 8580 | -0.052 | +1732.70€ | 0 | 0 |
| ✅ UPDOWN_GBM_15M_TARDIO#XRP#15min | 8580 | -0.052 | +1732.70€ | 4 | 6 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7 | 403 | +0.063 | +45.49€ | 0 | 10 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7#15min | 403 | +0.063 | +45.49€ | 0 | 0 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7#ETH | 403 | +0.063 | +45.49€ | 0 | 0 |
| ✅ UPDOWN_GBM_ETH_15M_HORA7#ETH#15min | 403 | +0.063 | +45.49€ | 0 | 10 |
| ✅ UPDOWN_GBM_IBS_ALTO | 2089 | +0.285 | +1789.87€ | 0 | 10 |
| ✅ UPDOWN_GBM_IBS_ALTO#15min | 2089 | +0.285 | +1789.87€ | 0 | 0 |
| ✅ UPDOWN_GBM_IBS_ALTO#BTC | 1101 | +0.279 | +886.15€ | 0 | 0 |
| ✅ UPDOWN_GBM_IBS_ALTO#BTC#15min | 1101 | +0.279 | +886.15€ | 0 | 11 |
| ✅ UPDOWN_GBM_IBS_ALTO#ETH | 988 | +0.291 | +903.72€ | 0 | 0 |
| ✅ UPDOWN_GBM_IBS_ALTO#ETH#15min | 988 | +0.291 | +903.72€ | 0 | 9 |
| ✅ UPDOWN_OU_5M | 935 | -0.121 | -96.26€ | 4 | 0 |
| ✅ UPDOWN_OU_5M#5min | 935 | -0.121 | -96.26€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#BNB | 313 | -0.081 | -36.53€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#BNB#5min | 313 | -0.081 | -36.53€ | 4 | 0 |
| ✅ UPDOWN_OU_5M#BTC | 302 | -0.092 | -25.99€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#BTC#5min | 302 | -0.092 | -25.99€ | 2 | 0 |
| ✅ UPDOWN_OU_5M#DOGE | 35 | -0.176 | -5.86€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#DOGE#5min | 35 | -0.176 | -5.86€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#ETH | 105 | -0.192 | -14.83€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#ETH#5min | 105 | -0.192 | -14.83€ | 2 | 0 |
| ✅ UPDOWN_OU_5M#SOL | 142 | -0.181 | -6.45€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#SOL#5min | 142 | -0.181 | -6.45€ | 8 | 0 |
| ✅ UPDOWN_OU_5M#XRP | 38 | -0.175 | -6.61€ | 0 | 0 |
| ✅ UPDOWN_OU_5M#XRP#5min | 38 | -0.175 | -6.61€ | 0 | 0 |
| ✅ WEEKLY_PRICE | 5723 | +0.290 | +2438.46€ | 0 | 3 |
| ✅ WEEKLY_PRICE#BTC | 2255 | +0.244 | +343.86€ | 0 | 3 |
| ✅ WEEKLY_PRICE#ETH | 2210 | +0.283 | +897.33€ | 0 | 3 |
| ✅ WEEKLY_PRICE#SOL | 1258 | +0.382 | +1197.26€ | 0 | 1 |