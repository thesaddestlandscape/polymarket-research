# NITS_ABIERTOS_v26 (cierre de paquete_l, 5-Dic: no se arreglan)
- `exp5bis_27nov/latencias_vigentes.json` es v4 (generado con reglas anteriores, no tocado): `test_central_reproducible_desde_anclas` queda en skip hasta regenerarlo con `recalcula_latencias_29nov.py` (v5 excluye runs PROVISIONALES de D_post/ack y separa sus anclas).
- Primera entrada de `caminos_validados.json` (referencia v24): `aprobado_por` = instruccion del chief sobre el review #10, SIN A/B; la huella no es prueba byte a byte de lo que corrio (el codigo_sha de los 4 runs v24 no coincide con ningun blob de git).
- `ab_camino_envio.py` es minimo: dp50 sobre lat_ex_ms de anclas `lo` y D_post del ledger; veredicto solo con n>=10 por grupo y umbral 10 ms en ETH/SOL/XRP; sin ajuste por franja/clase de suelo (lo/hi) ni por dia.
- Sin refresco de cache (selector/cliente) antes de t_dec en `post_slot`: un neg_risk dudoso solo salta el slot (como v24) y alerta una vez por token.
- Los tests del gate (p1b_v26/) con stubs son manuales (scripts en scratchpad); no hay suite automatica en el repo para la puerta.
- Los JSON archivados de `latencias_versiones/` conservan `version_envio`/`envio_previo` (historico intocable).
