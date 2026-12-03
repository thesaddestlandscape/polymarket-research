# PRIORIZA B/C (engineer 3-Dic ~16:45Z). Nada vivo tocado. Fuentes: B/estado/orq.log+hechas.txt, f7_orq_v2.py, f7_ventana.py, lanza_total_v2.sh, lanza_paso4.sh
## 1. Ritmo y ETA (medido)
- B: 11 dia-sims HECHAS 15:36->16:27Z (4,4-8,3 min, media 5,1 = ~11,8/h, con load 16 en 2 cores y un zstd -19 NI19 al 180 % desde 15:26). Quedan 106 (u 97 sin DUP).
- B acaba (sin cambios): ~01:30Z 4-Dic (rango 01:20-03:05). Corre de noche (NOCHE_ABIERTA existe); ventanas prohibidas: 06:00-09:15, 10:58-11:31, 14:58-15:31 (f7_ventana.py).
- B1 (9 agregados exactos, ~6 min c/u; B0 tardo 49 min) + f7_bc c: ~1 h -> C empieza ~02:30Z.
- C = por finalista (max 1/moneda) 3 EVAL sup + 6 INF = 9 dia-sims, max 27 (~2,3-2,7 h) + 3 decide (~30 min) + CONJ 6 dia-sims + 3 agregados (~1 h). FIN_BC (v2) = tras CONJ.
- ETA FIN_BC sin cambios: ~06:30Z (mediana), si cruza 06:00 la CONJ espera a 09:15 y acaba ~10:20Z, DESPUES del PLAZO 10:00Z (orq -> PLAZO/PARTIAL).
## 2. Hallazgos que condicionan (leidos en codigo)
- La cola NO se relee: f7_orq_v2 lee la cola una vez (lee_cola) -> reordenar en caliente es imposible; hay que parar y relanzar. Idempotente: hechas.txt (clave = linea completa), estado.json se reconstruye, cada HECHA se re-verifica ("ya hecho", rapido). Probado en fixture (scratchpad/fx): 3 hechas -> reinicio con cola reducida -> reinicio con cola reordenada: 5 hechas, 0 duplicadas, 0 huerfanas.
- `f7_bc.py b` REGENERA cola_B.txt en cada arranque de lanza: editar cola_B.txt a mano no sirve (se pisa). Cualquier reorden va en el lanzador.
- `orq` mira STOP en B/estado/STOP (no $W/STOP); con solo B/estado/STOP el orq devuelve PARTIAL y el lanzador SEGUIRIA a B1/C con B incompleto. Parada limpia = tocar los DOS (B/estado/STOP y $W/STOP; parado() sale con exit 0).
- f7_espera_informe usa viva() = cmdline contiene "lanza_total_v2": el lanzador nuevo se llama lanza_total_v2_prio3dic.sh a posta; relanzar en <60 s o dara aviso falso.
- lanza_paso4.sh (pid 1565588) tiene LIMITE 4-Dic 06:00Z: si el informe (+L123) no ha terminado -> NO lanza validator/red-team. Con la ETA de arriba caduca casi seguro.
- El orden de B ya es ETH(12 cfg) -> SOL(10) -> XRP(17) y C ETH->SOL->XRP: la prioridad ETH>SOL/XRP ya esta. No hay mejora real en reordenar B; el cuello es el reloj (06:00-09:15 y plazos), no el orden.
- finalistas() y calibra() excluyen DUP (9 dia-sims = ~46 min); informe_condiciones.py no lee la CONJ.
## 3. Propuesta (minima, no toca ficheros sellados)
Fichero nuevo `lanza_total_v2_prio3dic.sh` (copia con 4 cambios; diff: `diff lanza_total_v2.sh lanza_total_v2_prio3dic.sh`): (a) PLAZO 10:00Z->10:45Z; (b) DUP de B -> cola B/cola_B_DUP.txt tras C/CONJ; (c) touch FIN_BC justo tras los decide, antes de la CONJ (informativa); (d) DUP al final, antes de A2.
Efecto: B acaba ~00:45Z (-46 min), C empieza ~01:45Z, decide+FIN_BC ~04:10Z (mediana; peor caso ~05:40), informe+L123 ~04:40-05:40Z. CONJ puede acabar tras el 06:00 sin retrasar el informe.
Seguro antes del FREEZE (12Z): B ETH/SOL/XRP exactas DEV, finalistas, C (EVAL+INF), decide por moneda, informe. Post-FREEZE "con ciega": CONJ si cruza 06:00 y no termina, DUP (cobertura informativa), A2 (ampliaciones), B1/otros.
Peor caso (rate 6 min/job): B ~02:10Z, C ~03:30Z-06:10Z -> cruza 06:00: C incompleto espera a 09:15 -> informe ~10:30Z; seguiria cabiendo antes del FREEZE pero SIN paso 4 autonomo salvo ampliar LIMITE.
Requiere ENMIENDA2 (borrador, sin firmar): PROPUESTA_ENMIENDA2_prio_3dic_BORRADOR.md (solo el cambio (b); no toca seleccion ni finalistas). Sin firma: aplicar solo (a) con variante de plazo (ver abajo) y aceptar ETA de §1.
## 4. Comandos exactos (chief, con OK Javi; NO ejecutados)
W=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/tanda2/TOTAL; F=/root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic
1) Revisar: bash -n $F/lanza_total_v2_prio3dic.sh && diff $F/lanza_total_v2.sh $F/lanza_total_v2_prio3dic.sh
2) Reinicio limpio (mejor justo despues de una linea HECHA en $W/B/estado/orq.log; coste: acaba el dia-sim en curso + ~5-8 min de re-verificacion de 240+6+3 "ya hecho"):
   setsid nohup bash $F/reinicia_prio_3dic.sh >/dev/null 2>&1 < /dev/null &      # PID en $W/reinicia.pid
   Seguimiento: tail -f $W/lanza_total.log ; debe verse "DUP aplazadas: 9", "B: 108 dia-sims" y B/estado/orq.log "ARRANQUE F7T2V2-B: 108 jobs".
3) Paso 4 (si Javi quiere que arranque pese a la hora): kill $(cat /mnt/HC_Volume_106538179/datalogs_auto/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/auto_paso4_3dic/lanza_paso4.pid); copiar lanza_paso4.sh a lanza_paso4_lim.sh con LIMITE=202612041030 y lanzarlo por ruta (NO editar el .sh vivo: bash lo lee incrementalmente).
Variante solo plazo (sin ENMIENDA2): copiar v2 con PLAZO 10:45 y relanzar con el mismo reinicia (cambiar el nombre del .sh en el script); mismo riesgo de reinicio.
Rollback: parar igual (STOP x2) y relanzar `bash $F/lanza_total_v2.sh` (retoma por ledger; las DUP de la cola B se reabsorben porque f7_bc b regenera cola_B.txt).
## 5. v7 (G-1)
Mantener v6 en TODA la tanda: 11 de B (y P0C8+A1c8) ya son v6, sello REGLA_BC cubre f7_runner_v6/f7_frec_k6r_v6, y v7 exigiria nuevo sello y mezclaria motores. Equivalencia v6==v7 (bit a bit en 7 variantes) no autoriza mezclar. v7 solo para tandas nuevas post-FREEZE.
## 6. Riesgos
- Load 16/2 cores (zstd NI19 180 % del chief, observadores): jobs 4,4-8,3 min; si sube a 7 min/job, B acaba ~03:30Z. No tocado.
- Reinicio: ventana de ~min sin lanza.pid (mitigado por script); un fallo en cola_B_DUP.txt (grep vacio) no tumba (guard -s). Disco: B1/C exigen 11/10 GB (exige_disco, FALLO informado). No probado el script v3 completo (solo sintaxis + orq en fixture): lanzarlo exige /code-review corto si Javi lo pide.
- Plazo 10:45Z: pasada esa hora todo job pendiente -> PLAZO/PARTIAL; el decide fail-closed (BLOCKED por moneda, sin relajar).
