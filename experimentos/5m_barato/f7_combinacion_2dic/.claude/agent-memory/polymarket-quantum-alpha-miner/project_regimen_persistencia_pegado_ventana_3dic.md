---
name: project-regimen-persistencia-pegado-ventana-3dic
description: Conmutar B por régimen lento: la rv del día no persiste y la rv60 sí; HHI/nmak dominados por el calendario; pegar corridas por ventana 5m queda pendiente de certificar (3-Dic)
metadata:
  type: project
---
Medido el 3-Dic sobre la población (data/prices y M.csv, 22-Oct..28-N; sin EV; scripts en a_r1ws_3dic/tipicidad_3dic/tip*.py):
- rv del día: ρ lag1 0,28 (acuerdo de etiqueta P50 59 %), así que conmutar por la rv de D-1 es casi ruido. rv60 por ventana 5m: ρ a 1 h 0,59, acuerdo 71 %, umbrales P25/P50/P75 98,1/122,0/155,2 bps/h.
- HHI de makers: ρ lag2 0,66 pero ρ tiempo −0,77; nmak: ρ lag2 0,36 y ρ tiempo +0,51. La competencia por día va confundida con calendario y fee: estratificar siempre.
- El cupo de B nunca limita: máximo 3 órdenes vivas (ENG_RA_RC_RD0 §4). Subir el cupo no carga más; la palanca es el stake.
- Hipótesis estructural SIN certificar: B arma solo con T∈[60,300] s del 5m vigente. Si se confirma, una conmutación de cartera completa en la frontera de ventana se evalúa pegando corridas (0 sims), pero antes necesita una prueba pegado-frente-a-exacto (hook «config por ventana»).
**Why:** las reglas de tipicidad (REGLAS_TIPICIDAD_3dic.json) se diseñaron sobre esto. Ver [[project-f7-estados]] para la conmutación por estado en t_dec.
**How to apply:** todo régimen para B se mide intradía y de forma causal, nunca con D-1. Hay que pedir la certificación del pegado antes de prometer 0 sims.
