# PRIORIZA B/C ronda 2 (engineer 3-Dic ~17:35Z). Parte A. Nada vivo tocado; todo copias nuevas + comandos. (B = F7-BTC v7: ver final)
## Decision (A)
Relevo del lanzador ENTRE dos dia-sims, sin matar nada: `reinicia_r2.sh` toca STOP (el orq acaba el dia-sim en curso y sale PARTIAL; lanza sale por parado()), y relanza `lanza_total_v2_r2.sh` con cola = SOLO pendientes (0 re-verificaciones) y camino rapido (sin B0 ni `f7_bc b`, que en el arranque original costaron ~30 s).
Por que no "controlador externo sin reinicio": no puede (a) mover las 9 DUP (46 min) fuera de B, (b) ampliar el plazo del lanzador (PLAZO es una variable del proceso), (c) escribir FIN_BC antes de la conjunta sin carrera. El reloj sin reinicio: ETA FIN_BC con el ritmo actual 3,8 min/job (15 jobs 16:28-17:25Z) ~03:30Z, pero con 5,1 min/job ~06:30Z y cruza la ventana 06:00-09:15 + plazo 10:00Z.
Cambios (diff `lanza_total_v2.sh` vs `lanza_total_v2_r2.sh`, 4 bloques; ninguno toca ficheros sellados): PLAZO 10:00Z->11:55Z; P0C8/A1c8 no se re-ejecutan (ya rc=0 en lanza_total.log; se exige P0C8 completo); DUP (nunca finalista, fuera de calibra/finalistas) aplazadas tras C+CONJ (ENMIENDA2 borrador: PROPUESTA_ENMIENDA2_prio_3dic_BORRADOR.md; OK Javi ya dado si no cambia finalistas/calibracion/seleccion); FIN_BC justo tras los decide (informe_condiciones no lee la CONJ).
- Zstd: NO propuesto pausarlo: va a NI 19 y el job ya recupero ritmo (3,8 min/job); STOP/CONT es opcional (`kill -STOP 1739183` / `kill -CONT 1739183`; ojo: el pid del brief 1643206 no existe, el zstd -19 vivo es 1739183). Medir antes: solo si el ritmo vuelve a >5 min/job.
- Ventana 06:00-09:15: NO se salta (racimo de crons/OOM de observadores; regla del proyecto "pesados nunca 06-09Z"). Con el plan no se toca: B acaba ~23:00Z y C ~02:00Z (ritmo actual).
## Perdida esperada = 0 simulaciones
Medido en fixture: 0 dia-sims perdidas/duplicadas; unico coste = hueco de CPU ociosa de ~0,43 s en el relevo (2 relevos seguidos: 0,43 s c/u; arranque normal entre jobs 0,01 s). El dia-sim en curso se TERMINA (no se mata). Sin re-verificaciones: cola = pendientes.
## ETA con margen (ritmo actual 3,8 min/job; entre parentesis 5,1 y 6,0 min/job). Quedan ~91 B (82 sin DUP) a las 17:25Z
- B (sin DUP) acaba 22:35Z (00:30 / 02:00); B1 ~1 h -> C empieza 23:35 (01:30 / 03:00); C 27 dia-sims + 3 decide -> FIN_BC 02:10Z (04:35 / 06:10*); informe+L123 ~1 h -> ~03:10Z (05:40 / 07:10*).
- (*) caso 6,0 min/job: C cruza 06:00, espera a 09:15 y acaba ~10:20Z: dentro del plazo 11:55Z (antes 10:00Z fallaba) y antes del FREEZE 12Z; informe ~11:00Z. FREEZE 4-Dic 12Z ALCANZABLE con margen en ritmo actual (~9 h) y en 5,1 (~7 h); en el peor caso (6,0) el margen cae a ~1 h: avisar a Javi si a las 00:00Z B no ha pasado del 80 %.
- Paso 4: lanza_paso4_r2.sh (LIMITE 4-Dic 14:00Z en vez de 06:00Z). lanza_post_f7_b4 (5-Dic 12Z) intacto: paso4 <=6 h desde <=14:00Z acaba <=20:00Z. f7_espera_informe caduca 5-Dic 00:00Z: margen de sobra; no se toca.
## Prueba end-to-end (fixture scratchpad/t1,t2; stubs de f7_bc/runner/agrega, orq y f7_ventana REALES, reloj F7_HHMM_FAKE)
- T1: lanzador (proxy v2) arranca, relevo a mitad de B (5 hechas) y SEGUNDO relevo (8 hechas): 38 START = 38 dia-sims esperadas, 0 duplicados, 0 "ya hecho", ledgers B 5+10 sin solapes; cola r2 "total 18, DUP 3, hechas 5->8, pendientes 10->7"; orden verificado: B(no-DUP) -> B1 -> C -> decide -> `FIN C+decide` (FIN_BC) -> CONJ -> DUP(3) -> A2 -> FIN; 3 DUP al final; manifest r2 COMPLETE.
- T2a: orq real con reloj 06:10 y plazo +25 s: 5 esperas de ventana, 0 jobs, PARADA PLAZO/PARTIAL. T2b: mismo a 09:20: COMPLETE. T2c: plazo vencido -> FIN limpio sin simular. T2d: lanzador no en B -> rc 3, NO toca nada (sin STOP residual). T2e: lanza.pid muerto -> rc 2.
- NO probado: carga real (2 cores/load 16), disco real, f7_bc real (stub). `f7_bc b`/sello real si caminos rapido falla: cae al camino completo identico al v2 (+~30 s). Requiere /code-review medium del chief antes de aplicar.
## Comandos A (chief, tras review; en este orden). F=/root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic
A1) Relevo B/C (ejecutar con B en marcha; si no esta en B aborta sin tocar nada):
   setsid nohup bash $F/reinicia_r2.sh >/dev/null 2>&1 < /dev/null &      # luego: tail -3 $W/lanza_total.log ; ver "F7T2V2-B rc=1", "relevo ... lanzado", "R2: camino rapido", "R2 cola B: total 117, DUP aplazadas 9, ..." y en B/estado_r2/orq.log "ARRANQUE F7T2V2-B-r2"
A2) Paso 4 con limite amplio (idle en espera: sin perdida):
   A=/mnt/HC_Volume_106538179/datalogs_auto/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/auto_paso4_3dic; kill $(cat $A/lanza_paso4.pid) && setsid nohup bash $F/lanza_paso4_r2.sh >/dev/null 2>&1 < /dev/null &
A3) (opcional, solo si ritmo >5 min/job) kill -STOP 1739183 ; revertir: kill -CONT 1739183
## Rollback
Parar relevo igual (`touch $W/B/estado_r2/STOP $W/STOP`, esperar a que salga lanza) y `setsid nohup bash $F/lanza_total_v2.sh 2026-12-04T11:55:00Z ...` (v2 original; con las DUP dentro de B: su cola_B.txt se regenera; HECHAS de estado_r2 NO estan en B/estado/hechas.txt: el orq las re-simula solo si el runner no las ve hechas = "ya hecho" rapido: sin duplicar). Paso 4: kill del _r2 y relanzar el original por ruta.
## Interaccion FIN_BC temprano <-> F7-BTC (vigilar)
lanza_f7_btc espera FIN_BC: con r2 se escribe tras los decide, asi que BTC (T0/TS/T1) arranca mientras CONJ y DUP aun corren; todas las dia-sims pasan por la cola serial cron_pesado (como ya pasaba con A2): se intercalan, no se solapan; CONJ/DUP (informativas) se retrasan. Si Javi prefiere BTC despues de CONJ, no escribir FIN_BC temprano (quitar la linea `touch $W/FIN_BC` en r2).
## B. F7-BTC a v7 (preparado; NO aplicado)
- Ya existian copias v7: lanza_f7_btc_v7.sh (= v6 + `f7_g1_sello.py verifica` + runner v7; diff de 3 lineas), run_f7_btc_dia_v7.sh (runner/frec v7 + run_f7_dia_v3.sh), SUSTITUCIONES_BTC_v7.json; `f7_g1_sello.py verifica` rc 0 y `f7_btc_sello.py` SELLO_OK hoy (v6 intactos). bash -n OK. NO probado e2e (hace falta PASO 0 real; solo diff y sellos).
- Enmienda: f4/f7/PREREG_F7_BTC_ENMIENDA_G1v7_3dic.md (+ .sha256 4b7d6e26... recalculado; `sha256sum -c` OK). Explica la unica diferencia v6/v7 BTC (etapa1_sello: calldata.json reescrito 3-Dic 01:06Z) y reservas (seed v1 de pre/ordenes, auditor).
- Upstream (genera_clases_btc, k6r_a_eval, freeze_b, btc_mapa_gamma_28nov, estado_monedas_cli, diag_fn_motor): NO los ejecuta F7-BTC (grep: solo textos de error); PASO 0 COMPLETE. No se migran.
- Sello BTC: acepta v7 sin cambios (hashea v6, que no cambian); el codigo v7 lo cubre SELLO_G1_v7_3dic.json (el lanzador v7 lo verifica).
- Conmutar (ANTES de FIN_BC; hoy lanza_f7_btc.sh pid 1353585 esta en la espera de FIN_BC, sin ledger): 
  T=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7btc/tanda; tail -2 $T/lanza_f7_btc.log   # comprobar que NO hay "FIN_BC de B detectado"
  kill $(cat $T/lanza.pid) && setsid nohup bash $F/lanza_f7_btc_v7.sh 2026-12-09T00:00:00Z >/dev/null 2>&1 < /dev/null &   # B1; luego: tail $T/lanza_f7_btc.log -> "plazo ..." + "G1 sello OK"
  Rollback: kill del v7 y relanzar `bash $F/lanza_f7_btc.sh 2026-12-09T00:00:00Z` (mientras no haya dia-sims BTC).
- Comprobar tambien `f7_btc_vigilante.sh`/`f7_latido_btc.py` (no modificados; leen tanda/, indiferentes al runner).
## RONDA 3 (3-Dic ~19:00Z): 10 hallazgos del /code-review #1 cerrados. SUSTITUYE los comandos A/B de arriba (los ficheros r2 cambiaron y estan SELLADOS: REGLA_ENMIENDA2_r2_3dic.json en f4/f7, verificado al arrancar por r2, reinicia, paso4 y vigilante).
Diff a revisar: medida_c8_3dic/DIFF_r2_vs_v2_3dic.diff (r2 vs v2), DIFF_paso4_r2_3dic.diff (paso4 + latido); reinicia_r2.sh (28 l), f7_vigilante_r2.sh (38 l), f7_enmienda2_sello.py (32 l) son ficheros nuevos. Suite e2e: scratchpad/t3.sh + runall.sh (11 casos, 46 PASS, 0 FAIL; fixture con orq/ventana reales y stubs; cada caso en fixture nuevo y sellado).
| # | Arreglo (fichero:linea) | Caso e2e |
|1| f7_vigilante_r2.sh:3,17 (relanza lanza_total_v2_r2.sh, corte 11:55Z; sustituye a f7_vigilante_tanda2_v2.sh) | C4 muerte de r2 -> el vigilante relanza r2 (no v2), plazo 11:55, 38 END sin repetidos, pasado el corte no relanza |
|2| f7_vigilante_r2.sh:4,34 (UNICO vigilante: BTC relanza lanza_f7_btc_v7.sh; reemplaza f7_btc_vigilante.sh; lanza.pid evita duplicar) | C5 v7 muerto -> v7 y NO v6; lanzador vivo no duplica; FALLO de logica no relanza; 2 vigilantes a la vez -> 1 solo v7 |
|3| lanza_total_v2_r2.sh:114 (DUP con orq directo: solo log rc, sin fallo()/parado) | C3 DUP fallan: sin FALLO, A2 corre, FIN, log "BDUP rc=.. informativo" |
|4| reinicia_r2.sh:8 (flock reinicia.lock) + fd 9 cerrado para el lanzador nuevo (l.27) | C2 dos reinicia a la vez: rc0 y rc4; C1 2o reinicia con r2 vivo: rc5; C4 cerrojos libres tras relanzar |
|5| lanza_paso4_r2.sh:9 (LIMITE 4-Dic 19:00Z = plazo C 11:55 + decide/informe/L123 + margen; paso 4 <=6 h acaba <=01:00Z 5-Dic < b4 12Z) | C7iv/C7v/C7vi informe tardio: LIMITE vencido caduca, futuro espera; constante 19:00Z |
|6| lanza_total_v2_r2.sh:6,25 (cabecera corregida + verifica sello); reinicia_r2.sh:10 (antes de parar nada); lanza_paso4_r2.sh:8; f7_vigilante_r2.sh:9; f7_enmienda2_sello.py | C8 sello alterado: reinicia rc7 sin tocar el viejo (que termina solo), r2 no arranca (FALLO ENMIENDA2), vigilante no relanza |
|7| reinicia_r2.sh:19-23 (STOP en B/estado, B/estado_r2, C/estado, C/conj_estado y W; espera max 7200 s y DESHACE; rc3 si FIN_BC/FIN) | C6 B ya terminado, viejo en B1: relevo rc0 y 38 END sin repetidos; C6b FIN_BC existe: rc3 sin STOP |
|8| lanza_total_v2_r2.sh:69-70 (hecha sin salida B.completa => reencola y avisa "R2 AVISO") | C10 salida borrada: reencolada, reconstruida, FIN sin FALLO |
|9| f7_latido_tanda2_r2.py:12-13 (glob estado*/, fase = dir/estado) | C11 glob nuevo 3 estados vs viejo 1 |
|10| lanza_paso4_r2.sh:13-14 (pid ausente = aun no; avanza solo con pid muerto o informe+FIN_BC) | C7i pid ausente espera; C7ii pid muerto avanza; C7iii sin pid con informe+FIN_BC avanza |
Casos pedidos extra: C9 pid ausente/muerto en reinicia (rc1/rc2 sin tocar), C1 nominal + DUP al final + orden FIN_BC<CONJ.
Limites: stubs de f7_bc/runner/agrega (no f7_bc real); sin carga real de 2 cores; el vigilante r2 mira lanza.pid y orq de TOTAL, no pgrep por nombre (no habia forma segura: casaria el lanzador de produccion).
### Comandos finales EN ORDEN (chief; F=/root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic; Z=/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7; W=$Z/tanda2/TOTAL; T=$Z/f7btc/tanda)
0) cd $F && python3 -I -B f7_enmienda2_sello.py verifica        # debe imprimir "ENMIENDA2 sello OK"
1) Vigilantes (UN cambio de crontab, con copia; evita que los viejos relancen v2/v6):
   crontab -l > $F/crontab_antes_r2_3dic.txt && crontab -l | sed -e 's#f7_vigilante_tanda2_v2.sh#f7_vigilante_r2.sh#' -e '/f7_btc_vigilante.sh/d' -e 's#f7_latido_tanda2.py#f7_latido_tanda2_r2.py#' | crontab - && crontab -l | grep -c "f7_vigilante_r2.sh"    # 1
2) F7-BTC a v7 (ANTES de FIN_BC): tail -2 $T/lanza_f7_btc.log   # sin "FIN_BC de B detectado"
   kill $(cat $T/lanza.pid) && bash $F/f7_vigilante_r2.sh && sleep 2 && tail -2 $T/vigilante.log && tail -2 $T/lanza_f7_btc.log   # "relanzo lanza_f7_btc_v7.sh", "G1 sello OK"
3) Relevo B/C (B en marcha o B1/C sin FIN_BC; rc 3 si FIN_BC ya existe):
   setsid nohup bash $F/reinicia_r2.sh >/dev/null 2>&1 < /dev/null &  ; tail -f $W/lanza_total.log   # "relevo ... lanzado", "R2: camino rapido", "R2 cola B: total 117, DUP aplazadas 9"; rc 6 = el viejo no salio en 2 h (STOP deshecho)
4) Paso 4: A=$Z/auto_paso4_3dic; kill $(cat $A/lanza_paso4.pid) && setsid nohup bash $F/lanza_paso4_r2.sh >/dev/null 2>&1 < /dev/null &
### Rollback
- crontab: crontab $F/crontab_antes_r2_3dic.txt (vuelven vigilantes v2/v6; si r2 corre, parar antes los vigilantes viejos o ellos relanzarian v2).
- B/C: touch $W/STOP $W/B/estado_r2/STOP $W/C/estado/STOP; esperar a que salga el lanzador; rm esos STOP; bash $F/lanza_total_v2.sh 2026-12-04T11:55:00Z (retoma por ledger; DUP vuelven a B por f7_bc b).
- BTC: touch $T/STOP; esperar; rm $T/STOP; bash $F/lanza_f7_btc.sh 2026-12-09T00:00:00Z (solo si no hay dia-sims BTC).
- Paso 4: kill del _r2 y relanzar el original por ruta.
## RONDA 4 (re-review #2: 4 important + 6 nit, cerrado SIMPLIFICANDO). Diff SOLO de esta ronda: medida_c8_3dic/DIFF_ronda4_3dic.diff (201 l). ENMIENDA2 re-sellada sobre COPIA CONGELADA (f4/f7/ENMIENDA2_r2_3dic.md, chmod 444). Suite e2e completa: 15 casos, 60 PASS, 0 FAIL (scratchpad/t3.sh + runall.sh).
| Hallazgo | Arreglo (fichero:linea) | Caso e2e |
|I1| f7_vigilante_r2.sh:18 (tras FIN_BC no relanza, avisa 1 vez) + lanza_total_v2_r2.sh:86 (con FIN_BC existente salta f7_bc c/C/decide/conjunta) | C12 vigilante con FIN_BC: no relanza y 1 aviso; r2 con FIN_BC: salta C, no crea finalistas_C.json, llega a FIN |
|I2| lanza_paso4_r2.sh:14 (avanza solo con esperador parado + informe_condiciones.json no vacio + FIN_BC/FIN; si no, caduca sin agentes) | C7ii pid muerto sin informe: no avanza; C7ii-b informe vacio: no avanza; C7ii-c informe+FIN_BC: avanza; C7i/iii/iv/v |
|I3| reinicia_r2.sh:28 (tras la espera, FIN_BC/FIN => quita solo sus STOP, no lanza r2, rc3) | C13 FIN_BC aparece durante la espera: rc3, sin r2 ni STOP residual |
|I4| f7_vigilante_r2.sh:13 (el cerrojo de reinicia solo envuelve el bloque (a) en subshell) | C14 reinicia con cerrojo: BTC relanza v7 y tanda2 no |
|N1| f7_vigilante_r2.sh:30-32 (al FIN/plazo BTC retira el latido de cron una vez, flag; aviso de plazo) | C15 FIN BTC: una sola retirada; plazo vencido: retira y no relanza (crontab intacto con F7_NO_CRON) |
|N2| f7_vigilante_r2.sh:11 (`exec 7>lock || exit 0`, sin silenciar stderr) | C4/C5 (cerrojos libres, dos vigilantes) |
|N3| f7_enmienda2_sello.py (sella copia congelada 444; BTC solo depende del sello G-1: vigilante:44) | C12 chmod 444; editar el borrador no rompe el sello; alterar la copia: rc3; C5 BTC sin ENMIENDA2 |
|N4| f7_latido_tanda2_r2.py:12 (glob `*/*estado*/`, docstring) | C11 (glob ve estado, estado_r2, estado_DUP) |
|N5| lanza_total_v2_r2.sh (f7_bc cobertura tras el bloque DUP, antes de FIN B/C) | C12 orden BDUP < COBERTURA < FIN B/C |
|N6| reinicia_r2.sh:18 (si ya existe algun STOP: rc8 sin tocar) + comentario de LIMITE de paso4 corregido | C15 STOP preexistente: rc8, intacto |
Comandos finales: NO cambian en orden ni forma (0 verifica sello, 1 crontab, 2 BTC v7 con kill + f7_vigilante_r2.sh, 3 reinicia_r2, 4 paso4_r2; mismo rollback). Diferencias de comportamiento a tener presentes: reinicia da rc8 si hay un STOP ya puesto (no crear STOP a mano antes) y rc3 si FIN_BC aparece; el vigilante ya no relanza tras FIN_BC (solo avisa); paso 4 espera informe real hasta LIMITE 19:00Z.
Limites: stubs de f7_bc/runner/agrega; el flujo CONJ/DUP/A2 tras un STOP en FIN_BC queda sin completar a proposito (informativo).
## RONDA 5 (re-review #3; ultima de codigo). Diff solo de esta ronda: medida_c8_3dic/DIFF_ronda5_3dic.diff. ENMIENDA2 re-sellada (copia congelada 444). Suite completa: 20 casos, 66 PASS, 0 FAIL.
|I1| reinicia_r2.sh (tras la espera: FALLO => no lanza r2, no toca FALLO, quita sus STOP, rc9) | C16 |
|I2| lanza_total_v2_r2.sh (CONJ con f7_orq_v2.py directo, solo log rc) | C17 CONJ falla: sin FALLO, FIN, A2 corre |
|I3| f7_vigilante_r2.sh (al relanzar r2, relanza f7_espera_informe.sh por ruta si su pid no vive y no hay informe) | C18 (relanza; con informe existente no) |
|I4| f7_vigilante_r2.sh (QUITADA quita_latido y toda escritura de crontab; al FIN/plazo BTC solo Telegram "retirar latido a mano") | C15 un aviso, crontab intacto, 0 'crontab -' en el script |
|I5| lanza_total_v2_r2.sh (FIN_BC antes del orq B-r2: no se re-simula nada) | C19 |
|N1| f7_latido_tanda2_r2.py (FIN_BC = "B/C terminado, post-FIN_BC sin relanzar", sin alarma) | C20 |
|N2| desaparece con I4 | C15 |
Comandos: no cambian (0 verifica, 1 crontab, 2 BTC v7, 3 reinicia_r2, 4 paso4_r2). Nuevo: reinicia_r2 rc9 si el viejo deja FALLO; al terminar BTC el chief debe quitar a mano el latido BTC del crontab (`crontab -l | grep -v f7_latido_btc.py | crontab -`, tras revisar la salida).
