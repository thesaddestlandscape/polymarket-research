# PLAN B2 (engineer, 3-Dic): extraccion 05-14 Nov para medida PAREADA de mecanismo/seleccion. SOLO PLAN, nada lanzado. Despues del cierre de F7 (libera ~15 GB).
Uso permitido: diferencias pareadas celda-P0C8 (Sel+Mec) y control INF; NUNCA EV absoluto (fee 0,07 vigente hasta el 21-N: otro regimen, no transportable a operar con 0,01). Sin dias >= 29-N. Sin 15-N (0,83-0,86) ni 19-23 N / 01-04 N (libro5 pausado).
## Hechos verificados (ls/du de hoy)
- Insumos crudos EXISTEN: L2 WS en /mnt/HC_Volume_106538179/keep_libro5_ms_prot_permanente/libro5_ms_<dia>_*.csv.zst (05-14 N: 1,0-2,1 GB/dia, 16,6 GB en total; libro5_ms/ y libro5_ms_prot/ NO los tienen: r5b_extrae.sh solo mira esas dos => hace falta una COPIA r5b_extrae_b2.sh que apunte a keep_*, sin editar el original); sa_ms2/ms2_<dia>.npz 05-14 N (124-155 MB); onchain V1 (keep_onchain_re_as_b) pre-V2.
- NO existen para 05-14: r1_dia, r5_l2, l2/d_ (contrato L1). Sims de motor tampoco.
## Etapas por dia (cadena de run_confirma_dia.sh, sin S6/S7 que son de calldata/politica congelada)
1. S3 r1_ref_ms2.py <dia> -> r1_dia (c_epoca, filas_q) + r1_ord: PRIMERO, mide fraccion de tape por moneda y suelo rx-ex por ventana (criterio PARTIAL <0,995) y c_epoca: decide si el dia entra (los PARTIAL se marcan como XRP-parcial, no se descartan).
2. S4 r5b_extrae_b2.sh <dia> (zstd -dc | mawk) -> l2/d_<dia>.csv (~1,2-1,7 GB temporal), s_, g_ ; 3. S5 r5_l2_v2.py <dia> -> r5_ev/r5_l2/r5_snap/r5_dia (~0,17 GB); 4. comprime_l2.sh (zstd, cmp antes de borrar el CSV) -> d_<dia>.csv.zst (~0,16 GB).
5. Sims pareadas por dia: solo finalistas C + INF + P0C8 con run_f7_dia_b1.sh ampliado a esos dias (copia nueva, DEV/EVAL no se tocan), raiz b1 aparte, `f7_l123.py --partes b1` con B1_DIAS ampliados.
## Coste (ESTIMACION; solo r5 esta medido)
- Disco: permanente ~0,35 GB/dia (r1 0,03 + r5 0,16 + d_.zst 0,16) => ~3,5 GB los 10 dias; pico temporal ~2 GB (un dia a la vez, CSV d_ sin comprimir) + sims ~0,1 GB. Exigir >= 15 GB libres antes (hoy 13 GB / 97 %: NO cabe ahora).
- Tiempo: r5 medido 1-4,5 min/dia (cadena_1c_v2.log 30-Nov); r1 y extraccion NO medidos (supuesto 5-15 min/dia: zstd -dc de 1-2 GB + mawk) => 2-4 h de extraccion en cola pesada (nice 19, ulimit -v 7000000 como lib_cadena, un dia a la vez, fuera de 06:00-09:15Z) + sims 10 dias x ~7 celdas x 1,5-6 min = 1,8-7 h.
## Condiciones de entrada / riesgos
- Disco >= 15 GB; F7 y F7-BTC cerrados; cola pesada libre; verificar libro5_tx/onchain por dia (cobertura del join >= 0,90) antes de simular; ejecutar r1 de los 10 dias primero y descartar solo el dia con captura < 0,75 x mediana (dato, no fecha).
- Riesgo: regimen 05-14 N distinto (fee 0,07, otros suelos rx-ex: sensibilidad por clase de suelo obligatoria, IC90 por dias, mercados-cierre). Ningun veredicto de EV; mecanismo pareado = evidencia complementaria, no confirmacion.
