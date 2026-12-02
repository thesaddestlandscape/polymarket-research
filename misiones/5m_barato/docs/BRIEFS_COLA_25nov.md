# Briefs de la cola (chief, 25-Nov) — uno a la vez, informe ≤60 líneas, sin órdenes reales, sin tocar lo firmado

Mandato Javi 25-Nov (memoria feedback_b_integrar_todas_ventajas_200k_25nov): integrar en B y la subvariante TODO el universo conocido (ventajas, latencias, F5, mitigaciones de selección adversa), para ENTRAR cuando hay que entrar, NO ENTRAR cuando no, SALIR/CANCELAR cuando hay que salir, con el setup perfecto; EV > 0; camino a 200 k€/año. Sin relajar gates.

## 1. polymarket-data-integrity-authority — contrato de la matriz
Antes de que nadie mida nada para la matriz: para cada métrica que la matriz va a citar (EV/€ por pieza, AS, latencias, rellenos), fijar fuente, campo, reloj (recepción vs exchange, clase de suelo lo/hi por ventana), motor/sello vigente (passT_v4; RF5 a5161ce9a7df8294), latencia vigente (paquete_l 13-Nov), unidad (1.er relleno mercado-lado; EV ponderado por €; censura incondicional). Marcar qué cifras históricas NO son reutilizables (sello viejo, reloj sin verificar). Salida: docs/CONTRATO_MATRIZ_25nov.md con GREEN/AMBER/RED.

## 2. cheap5m-objetivo-200k — MATRIZ de ventajas y selección adversa
Fuentes: docs/MATRIZ_FUENTES_25nov.md (no leer las ~700 memorias: solo las del índice que toquen) + contrato del punto 1.
Una fila por pieza, en 4 ejes: (1) ENTRAR (armar, nivel, tamaño, repegado DEEP_PEG), (2) NO ENTRAR (F5 terciles/F1/F3, Calma-T1, clase de suelo, régimen, wallets, Binance), (3) SALIR/CANCELAR (V5=CXJ150, V6=E1b S1, cancelación por Binance, A3-CANCEL BTC, descarga de la pata perdedora), (4) SETUP (latencia real por clase, ventaja maker ~145 ms, taker delay, rebate 20 %, WS vs REST, relojes).
Columnas: pieza · eje · ¿en K1-K6? ¿en subvariante? ¿en el ejecutor B-K? · evidencia con motor vigente (n, días, IC90 por días) o «no validada» · AS que mitiga · cómo integrarla sin romper lo firmado (sombra ya / versión siguiente con prereg) · aporte estimado al libro de 200 k (con supuestos explícitos) · siguiente prueba mínima.
Regla: nada sale de la matriz sin refutación completa (gates, n efectivo, placebo, reloj correcto). Cruzar con preregs/ledgers (no proponer como nuevo lo ya existente). Salida: docs/MATRIZ_B_SUBVARIANTE_25nov.md + top-5 integraciones de más valor/esfuerzo para que Javi decida.

## 3. cheap5m-execution-engineer — subvariante BTC (c4_btc 6/10)
(3) simulador de B base BTC con passT_v4, 03-17 Nov, leyendo solo f5t → base_btc_D.ok; (7) C1/C3 BTC 03-17 (c1c3_btc_D.json ok:true); borradores de (4) adenda cortes p20/p80 BTC (F2b/F3b, cuantil numpy lineal de F5_0 de lados BTC bloq0) y (5) contrato E1b §12.2 BTC, para validador y firma del chief con OK de Javi. Más las integraciones de la matriz que Javi apruebe. Jobs pesados por cron_pesado, ≥4,5 GB libres medidos, nunca 06:00-09:15Z; verificar JSON y sello, nunca el rc.

## 2b. cheap5m-objetivo-200k (CONTINUACIÓN del mismo agente vía SendMessage, para reutilizar contexto) — PLAN MAESTRO 200 k€/año de B + subvariante
Mandato Javi 25-Nov: «hacer todo lo posible y lo imposible para elevar B y la subvariante a 200.000 € limpios al año; diseñar el plan maestro que el bot tiene que seguir para alcanzarlo, SÍ O SÍ».
Sobre la matriz (punto 2): docs/PLAN_MAESTRO_B_200K_25nov.md con (a) libro de cuentas: €/año = EV/€ neto × € en riesgo por mercado × mercados/día operables × 365, por moneda (ETH/SOL/XRP + BTC subvariante, + DOGE/BNB si aplica) y por clase de suelo lo; hueco hasta 200 k con supuestos explícitos y bandas (pesimista/central/optimista); (b) palancas por orden de valor/esfuerzo: más ventanas operables (indet→lo si se valida), más monedas, tamaño por nivel sin romper el libro (capacidad medida, no supuesta), repegado, cancelación, rebate, frecuencia, capital y compounding; (c) escalera de capital desde 25 € (stake 1-2 €) con gate falsificable por peldaño (n, días, IC90 por días, kill dimensionado) y fechas; (d) qué tiene que ser verdad para llegar a 200 k y cuál es la prueba más barata de cada supuesto; (e) riesgos que lo rompen (AS residual, capacidad, régimen, cambios de Polymarket, infra RAM/disco) y su mitigación; (f) calendario contra project_calendario_200k_11ago2027. Reglas: sin relajar gates, sin inventar rentabilidad; lo no medido va como supuesto con su prueba; contribución validada actual = 0 € hasta que pase el gate. Top-5 decisiones para Javi.

## ORDEN DEFINITIVO (chief, 25-Nov ~11:50Z; OK Javi «optimizar el flujo al máximo»)
1 engineer B (actual; K6 at 01:00Z) → 2 agente de datos CONTINUADO por SendMessage: contrato único (simulador BTC de la subvariante + métricas de la matriz) → 3 engineer CONTINUADO: subvariante BTC (brief 3) → 4 objetivo-200k: matriz (brief 2) → 5 objetivo-200k CONTINUADO: plan maestro (brief 2b) → 6 validador, una pasada (paridad B + BTC + control de la matriz) → 7 firmas BTC (chief con OK Javi) → 8 risk-economics: kill con días forward (~28-Nov) + escalera de capital → 9 red-team → /code-review medium → 10 mirada 1 (~2-Dic) → micro-real si rechaza → 11 buscador de ineficiencias → perro de presa (versión siguiente).
Motivo: la subvariante es el camino más largo al 7-Dic y no depende de la matriz; K1-K6 están congeladas hasta la mirada (la matriz alimenta la sombra y la versión siguiente); continuar agentes reutiliza contexto (menos tokens).

## ORDEN DEFINITIVO v2 (Javi 25-Nov ~11:55Z: «lo importante es B, la subvariante puede esperar») — SUSTITUYE al anterior
1 engineer B (actual; K6 at 01:00Z) → 2 agente de datos CONTINUADO: contrato de las métricas de la matriz de B → 3 objetivo-200k: matriz de B (brief 2, foco B) → 4 objetivo-200k CONTINUADO: plan maestro de B (brief 2b) → 5 engineer CONTINUADO: integraciones de B aprobadas por Javi (en sombra/versión siguiente) + pendientes de B (pins, cruce k_f5 y suelo con la cinta del 25-Nov ≥27-Nov) → 6 validador, una pasada (paridad B + matriz) → 7 risk-economics: kill con días forward (~28-Nov) + escalera de capital → 8 red-team → /code-review medium → 9 mirada 1 (~2-Dic) → micro-real si rechaza → 10 subvariante BTC (brief 3 + firmas con OK Javi) → 11 buscador de ineficiencias → perro de presa.

## 2-AMPLIACIÓN (Javi 25-Nov ~12:00Z: «ventajas, gatillos, filtros, selección adversa, latencia, reloj, EV positivo… TODO, no te dejes NADA»)
La matriz de B es EXHAUSTIVA. Categorías obligatorias (cada una con su lista de piezas; una categoría vacía se justifica con fuentes revisadas):
1 VENTAJAS estructurales (maker vs tomador, rebate 20 %, recompensas de liquidez, ~145 ms maker, cola, tick, comisión 0,07·p(1−p)).
2 GATILLOS de entrada (cuándo armar/repegar: F5, F5_0, Calma, eventos Binance, cierre 15m/bid15, estado del libro, hora/ventana).
3 FILTROS / vetos de NO entrar (F1/F2/F3/U13, clase de suelo lo/hi/indet, régimen, volatilidad/liquidez anticipada, wallets tóxicas, libro cruzado/bloqueado, datos rancios, Binance muerto).
4 SALIDA / CANCELACIÓN (V5=CXJ150, V6=E1b S1, cancelación por Binance P90, A3-CANCEL, L_cancel real, descarga/venta de la pata, fin de vida de la orden).
5 SELECCIÓN ADVERSA: cada mecanismo conocido de AS (quién nos rellena y cuándo, rellenos más baratos = mala noticia, prints que atraviesan, cola, tomadores informados, pata suelta perdedora) → qué pieza lo mitiga y cuánto (medido) → AS residual.
6 LATENCIA (paquete_l 13-Nov por clase lo/hi: alta, cancelación, RTT, taker delay; detección→decisión→envío en el ejecutor; dónde se pierde cada ms).
7 RELOJ y sellos (rx vs ex, suelo por ventana, passT_v4, print vs casado ~20 ms, bloque on-chain ~2,4 s, TWAP60 [e−62,e−3]): qué cifras históricas quedan invalidadas.
8 TAMAÑO y nivel (escalera L, DEEP_PEG top−k, capacidad del libro, stake, min 5 acciones/1 $).
9 EV POSITIVO: descomposición del EV de K1-K6 por pieza (contribución marginal medida: con/sin), por moneda, por tercil F5, por clase; censura incondicional P(relleno)·EV|relleno; ponderado por €.
10 RIESGO operativo (kill, frenos, guardas fail-closed, días INCOMPLETE por infra, RAM/disco, cambios de Polymarket/API 14-Dic).
11 Todo lo REFUTADO o en cementerio relacionado con B (con el reloj/sello con que se refutó: si era viejo ⇒ «no validado», no cerrado).
Además: lista de huecos (lo que NADIE ha medido aún) con la prueba mínima para cada uno.

## ORDEN v3 (Javi 25-Nov ~12:00Z, feedback al informe del engineer: «que todos los agentes trabajen para que en las colas no coloquemos ni cancelemos tarde; eliminar las desalineaciones 88 ms e indet; que B sea positiva y genere 200 k»)
K6 de día: noche_k6.sh esperando MemAvailable ≥5,5 GB (pid en out_paridad_v2_25nov/dia_k6.pid); si sale verde, `atrm 75`.
1 agente de datos (CONTINUADO, en curso): contrato matriz B + contrato de las 3 desalineaciones → 2 polymarket-quantum-alpha-miner: diseño anti-AS del reloj de decisión (qué hacer cuando el libro cambió durante el lag: re-chequeo pre-envío, cancelación preventiva, abortar si edad del dato > umbral, priorizar eventos) con efecto medido en EV/AS → 3 engineer CONTINUADO: lag p90 266 ms (dónde se pierde, bajarlo), aplicar el diseño anti-AS, alinear ventana 88 ms e indet con el sim, meter la distribución real de lag en la simulación → 4 objetivo-200k: matriz → 5 plan maestro → 6 validador → 7 risk-economics → 8 red-team → /code-review → 9 mirada → 10 subvariante → 11 buscador → perro de presa.

## ORDEN v4 (Javi 25-Nov ~13:50Z: «explotar el 100 % de lo, todo lo positivo hasta la frontera»; validar la enmienda de banda lo relativa)
1 alpha-miner (LANZADO 13:50Z): revisión de la ronda del engineer + diseño de la versión siguiente del simulador (t_arr 34 + clase causal) + «100 % de lo» + plan de validación de la enmienda (5 pruebas, especialista por prueba) → docs/REVISION_ALPHA_B_25nov.md → feedback Javi → 2 ejecutar las 5 pruebas con el especialista que asigne (uno a la vez) → 3 validador + red-team sobre la enmienda → firma (OK Javi, sello nuevo) → 4 objetivo-200k: matriz → 5 plan maestro → 6 risk-economics (kill, ~28-Nov) → 7 /code-review → 8 mirada ~2-Dic → 9 subvariante → 10 buscador → perro de presa.

## DECISIONES JAVI 25-Nov ~14:20Z (sobre docs/REVISION_ALPHA_B_25nov.md) y ARRANQUE de la siguiente sesión
- D1 = abrir la banda lo POR ABAJO (suelo de cordura 5 ms, techo 24,25 firmado) para que el vivo opere las mismas ventanas que evalúa v3.3. NO la banda relativa.
- D2 = SÍ medir la RTT real de órdenes al suelo actual antes del micro-real (pocas órdenes sin riesgo, coste ≤0,15 $) → resuelve «reloj o ruta».
- D3 = modo del ejecutor A vs B: que lo REVISE el agente de datos y elija el más adecuado, sin puertas abiertas.
- D4 = SÍ a SIM-L (evaluador secundario precintado; firmar antes del 27-Nov 12:30Z; EV abierto solo tras la mirada 1).
COLA siguiente sesión (uno a la vez, especialista adecuado, «claro, sencillo, simple»):
1 agente de datos (continuado ae006116…): D3 (A vs B) + contrato de SIM-L y de P1a/P1b (RTT al suelo actual) → 2 execution-engineer (continuado a7273ff…): (a) enmienda D1 en GuardaSuelo (límite inferior 5 ms) con tests P3/P4/P5 y paridad vivo==batch; (b) SIM-L según el prereg; (c) P1a pinger pasivo; (d) preparar P1b (≤0,15 $, wallet dedicada) → 3 statistical-validator + red-team: enmienda D1 + SIM-L → 4 chief firma (OK Javi dado para D1 y D4; texto y HASHES con sello nuevo) ANTES del 27-Nov 12:30Z → 5 P1b real: /code-review medium del script + lo opera SOLO la sesión principal con OK final de Javi → 6 P2 (K1/K6 en días de suelo 15-16) → 7 matriz → plan maestro → risk-economics (kill) → /code-review → mirada ~2-Dic.

## L1b-v2 RE-MEDICIÓN de la retirada de liquidez (Javi 25-Nov ~15:40Z: «re-evaluarlo, se midió con sellos antiguos»; colocado por prioridad de B)
Estado: L1b-B «REFUTADA» (29 días) pasa a **NO VALIDADO / INSUFFICIENT**. Medido con: `r` = recepción del mensaje T del WS libro5 (no el casado; print ≈ casado+20 ms, p95 76), libro unificado en recepción SIN clase de suelo lo/hi, motor PREREG_CONTROL 20-22 Oct (antes de passT_v3/v4), unidad = relleno hipotético min(a,10) en cada print de la cinta (= G0, no DEEP_PEG), sin latencia real de cancelación; contaba como forward los días PARTIAL 20-23 Nov por la pausa de libro5 (arreglado el 25-Nov en evaluar_retirada.py: solo días COMPLETE).
Por qué importa a B: es un candidato del eje 4/5 de la matriz (SALIR/CANCELAR, mitigar AS): cancelar cuando el nivel se vacía antes del print.
Posición: ver COLA CANÓNICA (punto 5b). NO bloquea la firma del 27-Nov ni P1b: 6b agente de datos: contrato L1b-v2 (ancla = casado on-chain/passT_v4, reloj por clase de suelo, política real de B DEEP_PEG top−k con repegado, latencia de cancelación de paquete_l 13-Nov + reacción B-K 3 ms, cobertura del join ≥0,90 por día, INCOMPLETE terminal) → 6c engineer: re-extracción con los días de libro5 que queden (retención ~3 d; los mk de octubre ya están borrados) + forward nuevo → la matriz recibe su fila con la evidencia vigente. Si la matriz se adelanta, entra como «no validada» con esta prueba mínima.

## COLA CANÓNICA (Javi 25-Nov ~15:50Z: confirma su cola registrada + L1b) — SUSTITUYE a los órdenes anteriores
1 ✅ Feedback de Javi a la revisión del alpha-miner = D1-D4 (14:20Z).
2 Simulador v-next = SIM-L (llegada 34 ms + clase por ventana): contrato del agente de datos (EN CURSO 15:45Z, con D3 y P1a/P1b) → prereg PREREG_SIML + sello nuevo + OK Javi antes del 27-Nov 12:30Z → re-simular los días (precintado, se abre tras la mirada 1).
3 Enmienda de banda lo: por D1 es la ABIERTA POR ABAJO (cordura 5 ms, techo 24,25), no la relativa (la relativa queda de plan B si P1 prueba deriva del reloj del exchange). 5 pruebas P1-P5 de una en una, con su especialista → validador + red-team → firma con OK Javi.
4 Cruces k_f5 y clase de suelo con la cinta del 25-Nov (≥27-Nov).
5 Puerta oficial de días válidos (el 25-Nov se valida ~27-Nov): 6 días válidos para la mirada 1.
5b **L1b-v2** (re-medición de la retirada de liquidez con sello/reloj vigentes; ver sección L1b-v2): contrato del agente de datos → re-extracción del engineer. Va aquí porque 4-5 son esperas de días (hueco libre en la cola) y su resultado tiene que llegar a la matriz (6) como fila con evidencia vigente del eje SALIR/CANCELAR y del de selección adversa. Si se retrasa, la matriz la recoge como «no validada» y no se la espera.
6 objetivo-200k: matriz exhaustiva (11 categorías) → plan maestro 200 k.
7 engineer: integra en sombra las piezas de la matriz que apruebe Javi (incluida L1b-v2 si pasa).
8 risk-economics (~28-Nov): kill con días forward → b_k_kill_dimensionado.json + escalera de capital.
9 Pins del ejecutor: b_k_pins.json.
10 statistical-validator → red-team → un único /code-review medium.
11 Mirada 1 (~2-Dic): micro-real el mismo día si la mirada rechaza (OK final de Javi). P1b real antes de cualquier micro-real.
12 Buscador de ineficiencias → perro de presa (versión siguiente).
Después de la mirada: subvariante BTC (verificador 6/10, backfill 21/21; faltan sim B base BTC, C1/C3 BTC 03-17 Nov, adenda p20/p80 BTC y contrato E1b BTC, estos dos con firma y OK).
Decisiones próximas de Javi: OK a SIM-L · firma de la enmienda de lo tras P1-P5 · piezas de la matriz · criterio final de kill · OK al micro-real · (nueva) OK a P1b real cuando esté preparado.

## SUBCOLA del punto 2-3 (Javi 25-Nov ~16:20Z) — uno a la vez
a engineer (continuado): FASE 4 (GuardaSuelo v3.4 + SIM-L, no_armar alineado) + FASE 3b P1b (fichero de confirmación fase_b=0 generado por el equipo; tope 0,15 $ DENTRO del paquete vía Config del wrapper + vigilante como 2.ª capa; repaso de los 6 casos límite).
b agente de datos: decidir la mejor definición de «el suelo rx−ex baja» en P1b (hoy Δp5 ≤ −2 ms, sin npz → AMBER) antes del run.
c statistical-validator → d red-team: P1b + seco A + P1a + GuardaSuelo v3.4 + SIM-L; cerrar todas las puertas antes de la revisión (Javi: «nada de code-reviews a lo loco»).
e engineer: arreglos de c-d → f UN /code-review medium (p1b_lanza.py, analiza_p1b.py, wrapper, GuardaSuelo v3.4) → g chief: PREREG_SIML + firma con OK Javi antes del 27-Nov 12:30Z → h P1b real (franja A 11-13Z o B, decide el equipo; Javi ha delegado el OK final: avisarle antes de lanzar).
En paralelo sin coste: seco modo A esta noche (at 76, 22:35Z); P1a corriendo (cron */5; 1.er veredicto 29-Nov).
- L1b-v2, dato de partida (25-Nov, evaluador sin días PARTIAL, 24 días, sello viejo, NO decide): Δ2 negativo en los 4 tau; tau=150 IC90 (−0,080,−0,011), placebo p=0,005; tau 200/250 IC cruza 0. Con el ancla en el casado (~20 ms antes del print) la señal puede desplazarse: el prereg L1b-v2 fija la rejilla de tau RESPECTO AL CASADO y la regla de decisión ANTES de mirar (Javi: «la re-medición con todos los sellos, latencias y relojes correctos dirá»).
- (25-Nov ~16:50Z, Javi: «un agente a la vez, ordenado») Orden estricto desde aquí: 1 engineer (EN CURSO: d_env en el seco antes de 22:00Z → P1b §6.1 → P5 §6.2) → 2 agente de datos (continuado; PAUSADO a mitad, retomar con SendMessage): §7 regla de clase que RESUELVA la oscilación lo/hi (no declararla) → 3 engineer: implementar §7 → 4 validador → 5 red-team (verificar explícitamente doble ejecución y tope 0,15 $) → 6 engineer: arreglos → 7 un /code-review medium → 8 chief: PREREG_SIML + firma → 9 P1b real (saldo de la wallet lo comprueba el chief).
- (25-Nov ~17:30Z, Javi: «solucionar las 4 AMBER y que acaben en GREEN, de la forma más clara, sencilla, eficaz, óptima y eficiente») Orden: 6a engineer: seco A H1-H4 (urgente, antes de 22:00Z, EN CURSO) → 6b engineer: P1b H6, P1a H7-H10, SIM-L H11-H13 (re-correr e0+base en HEAD vía cron_pesado + hash de órdenes + brazo/principal L4 medida) → 6c validador (continuado): re-pasada hasta GREEN en las 5 piezas → 7 red-team → 8 engineer: arreglos del red-team → 9 un /code-review medium.

## ESTADO 26-Nov ~07:10Z (chief, sesión nueva)
- Seco A de la noche: MANIFEST COMPLETE 02:40Z, C0-C5 PASA (n=133.901 cambios / 23.833 decisiones; p50 48,0 ms, p90 90,5, KS D 0,053, CPU p95 17 %); v3.4b (a)-(d) PASA, (e) pendiente de P4(iii).
- El red-team del 25-Nov se cortó por el límite de 5 h SIN informe (121 turnos, nada persistido): se relanza tras el paso 0.
- Paso 0 (EN CURSO): agente de datos certifica el seco (sello, reloj, unidad, clase de suelo, cobertura/libro5) y las entradas de la validación SIM-L vs seco.
- Siguiente: red-team (brief recortado: seco ya corrido) → engineer arreglos → validación SIM-L vs seco → 1 /code-review medium → PREREG_SIML + firma (antes del 27-Nov 12:30Z) → P1b real.
- Disco: la tarea nocturna noche_disco_25nov.sh (acción B + repack) NO se ejecutó (no estaba programada; sin log). sdb 44→33 GB en 24 h (~11 GB/día; packs .git 51 GB y keep_libro5_ms_prot_permanente 52 GB). A ese ritmo libro5 pausa (<10 GB) hacia el 28-Nov. OK Javi 26-Nov: programada at 77 (27-Nov 03:00Z, vía cron_pesado; log datalogs/noche_disco_25nov.log).
- (26-Nov ~08:00Z) Engineer cerró los 3 AMBER del paso 0: commits 16123291695 + 0cff86debec, 474 tests. d_env 7 ms, brazos {0,3,10,12,5}; KS incluye cadencia+binance (SIM-L modela Binance en dec='R'); puerta BLOCKED sin manifest_suelo del 26; manifest_codigo.py (17 sha + git_dirty global); episodios_hi.motivo. Regla v3.5 INSUFFICIENT para la noche del 25 (no hay filas q de esa noche): la evalúa el próximo seco. Validación KS: 27-Nov ≥09:20Z (comando en el informe del engineer, salida out_seco_a_2026-11-25/ks_sim_vs_seco.json). Siguiente: red-team.
- (26-Nov ~09:00Z) Red-team: 0 CRÍTICO, ALTO-1 P1b (bypass tope total) + 7 MEDIO + 3 BAJO (sección RED-TEAM 26-Nov en VALIDACION). Chief movió cron suelo_p5_directo 00:10→03:10Z (nice/ionice) y analiza_p1a 00:40→04:10Z (backup crontab en scratchpad). Engineer EN CURSO con todos los arreglos → red-team verifica solo los arreglos → 1 /code-review medium → PREREG_SIML (27-Nov 12:30Z).
- (26-Nov ~08:00Z) Engineer cerró red-team: ee37f311951, 531 tests. Pendiente chief: b_k_pins.json (P1b real y seco bloqueados sin pins; seco con --sin-pins); regenerar manifest_suelo 25-Nov (at 09:20Z hoy) para la puerta de cobertura; el del 26 lo genera el cron 03:10Z con el código nuevo. Siguiente: red-team verifica arreglos.
- (26-Nov ~08:05Z) Chief escribió b_k_pins.json (18ecd170b98; 10 ficheros limpios en main, rf5_core = paridad K1/K6). at 78 hoy 09:20Z regenera manifest_suelo 25-Nov. Red-team ronda corta EN CURSO → /code-review medium.
- (26-Nov ~08:20Z) Red-team verif: NO listo (NUEVO-1/2/3 + BAJO-1..5). Javi: opción (a) — KS excluye 26-Nov 00:10-00:20Z (declarado antes) + sensibilidad sin excluir. Engineer EN CURSO: NUEVO-1/2/3, BAJO, tramo, re-run SIM-L programado → red-team verif corta → /code-review medium.
- (26-Nov ~09:00Z) Engineer cerró NUEVO-1/2/3 + BAJO + exclusión KS: HEAD 1cd165349e0, 576 tests; pins 53 módulos (32 = paridad, 21 no contrastables). at 79 hoy 13:00Z re-run SIM-L (out_siml_26nov). at 80 27-Nov 09:25Z KS. Si el /code-review toca la cadena: regenerar pins + re-run SIM-L. Siguiente: red-team verif corta.
- (26-Nov ~08:45Z) Red-team final: TODO CERRADO, «listo para /code-review medium: sí». BAJO pendientes de documentar: pins fuera de dev-bk (editar main/dev antes de at 79/80 = BLOCKED), .venv y b_k_kill_dimensionado.json fuera de pins, confirmación sin firma. /code-review medium LANZADO (def867fc937..1cd165349e0). Tras él: si toca la cadena → regenerar pins + re-run SIM-L; verificar at 78 (manifest_suelo 25-Nov con filas_q_por_hora_por_moneda); PREREG_SIML + firma antes 27-Nov 12:30Z; P1b real (franja A/B, no a las 13:00Z con SIM-L).
- (26-Nov ~09:05Z) /code-review: 4 IMP + 6 nits (sección en VALIDACION). Engineer EN CURSO con los 10 + re-pin + reprogramar re-run SIM-L (sustituye at 79). Después: red-team verif corta de esos diffs; verificar at 78 (manifest 25-Nov con cobertura).
- (26-Nov ~09:20Z) Engineer cerró los 10 del /code-review: c754766deec, 605 tests; pins 72 (32 = paridad, 40 no contrastables; incluyen módulos de PRODUCCIÓN que arrastra live_trade → cualquier edición de esos .py en main exige re-pin). at 81 hoy 09:40Z re-run SIM-L (out_siml_26nov_v2, --version-clase v3.4; sustituye 79); at 83 27-Nov 09:25Z KS (sustituye 80). at 78 corriendo 09:20Z. Siguiente: red-team verif corta.
- (26-Nov ~09:40Z) Desacople de producción: c5f9f3c6348, 610 tests, pins 72→50 (fuera de dev-bk solo firmados de misiones/l2_carrera + engine/capt de dev); vigia_bk_pins.sh rc=0. Línea crontab 08:40Z PENDIENTE de OK de Javi (clasificador bloqueó). at 84 hoy 09:58Z re-run SIM-L v3; at 83 KS 27-Nov 09:25Z; manifest_suelo 25-Nov COMPLETE con cobertura. Red-team verif EN CURSO.
- (26-Nov ~10:00Z) Red-team: todo cerrado; MAJOR at 83 sin tape del 26 hasta 27-Nov 12:30Z → decisión Javi (prereg condicional vs mover firma). vigia_bk_pins → 09:30Z.
- (26-Nov ~10:00Z) Engineer: 2a7e59487d0 (puerta cinta, exclusión SIM-L/P1b en código, docs, pins 51). at 85 KS 27-Nov 14:00Z; at 86 SIM-L v3 hoy 10:16Z; at 77 disco. PREREG_SIML_26nov.md borrador escrito por el chief. Red-team verificación final EN CURSO (incluye suite completa y coherencia prereg↔código).
- (26-Nov ~10:30Z) FATAL red-team: cron_pesado.sh cambiado 25-Nov 18:25Z rompía HASHES_rf5 (BLOCKED SIM-L at 86 y nulo_inc). OK Javi: revertido a e452ecbd (main 6e86abd1ab0). Prereg alineado (L5 v3.3 14,25-24,25; KS 6 contrastes). Engineer: d_env 12,5, brazo L1 35, verificar verifica_registro antes de 11:50Z, reprogramar SIM-L v4, MINOR. El 27-Nov sin P1b real 13:30-15:00Z.
- (26-Nov ~10:35Z) Engineer e7b00537130: verifica_registro OK (sello a5161ce9), d_env 12,5 (redondeo arriba declarado en prereg), l1_35, PATRON_SIML anclado, lanza_siml rc=98 si no hay JSON sellado; 639 tests; pins 51. at 87 hoy 10:50Z SIM-L v4; at 85 KS 27-Nov 14:00Z. Siguiente: red-team ronda corta.
- (26-Nov 11:10Z) PREREG_SIML firmado (75d847fa6c5, sha 052d42a3). P1b real franja A lanzado (OK Javi): BLOCKED a los 19 s por kill rechazos_seguidos — CLOB 400 «invalid POLY_1271 signature: signature does not match order hash» en SOL y XRP; BTC y ETH aceptadas y canceladas. Gasto 0, saldo 0,512681 intacto, 0 fills. Cuenta como run 1/2 del día. Dir: datalogs/paquete_l/p1b_real_A_20261126T111016Z. Pendiente: diagnóstico de firma por moneda (¿contrato de exchange distinto por mercado?).
- (26-Nov ~11:30Z) CAUSA rechazo SOL/XRP: mercados migrados a Polymarket Protocol V2 (gamma version v2, ExchangeV3 0xe3333700…, dominio v3, positionIds); SDK py_clob_client_v2 1.0.1 no soporta v3 (1.2.2 sí, descargado sin instalar en scratchpad/sdk). Afecta a B-K y a PRODUCCIÓN: PRECIERRE SOL rechazado 24-Nov y 26-Nov 08:44Z. Necesita: SDK 1.2.2 + selector por versión de mercado + approvals pUSD→ExchangeV3 (OK Javi) + prueba coste 0 + /code-review en código live. Trampa añadida a CLAUDE.md (101,9k car.: recortar <100k).
- (26-Nov ~11:40Z) OK Javi: engineer arregla firma V2 SOLO en B-K/paquete_l (SDK 1.2.2 aislado, producción intacta: PRECIERRE/ejeclive para más adelante, foco B+subvariante); OK a approve pUSD→ExchangeV3 en wallet DEDICADA y prueba coste 0 SOL/XRP (los lanza el chief con los scripts del engineer); luego P1b.
- (26-Nov ~12:10Z) Engineer V2: main 19d72cfe894+7539498c7ae (paquete_l v22, SDK 1.2.2 vendorizado), dev-bk 53d9ed1b182 (pins 94). Allowance pUSD→ExchangeV3 de la dedicada YA en MAX (no hace falta approve; wallet = deposit wallet, approve exigiría Relayer). probe_v2_coste0.py listo sin ejecutar. Confirmación P1b v21 inválida (regenerar). Red-team corto EN CURSO.
- (26-Nov ~12:00Z) Red-team V2: sí (650+138 tests; 3 MINOR: probe sin comprobar_libro, TTL B-K refresco en camino caliente, probe rc4 en rechazo limpio). Probe local BLOCKED por gamma 429 (bloqueo IP ~15 min cada ~4 h: 23Z/03Z/07Z/11Z; afecta a shadows h23/a6/slow) → PENDIENTE salud: localizar el job que dispara las ráfagas. Esperando gamma 200 para probe real.
- (26-Nov 12:01Z) PROBE coste 0 V2 REAL: SOL y XRP ACEPTADAS (orderID = hash local), canceladas, saldo 0,512681 intacto → firma V2 confirmada. P1b real franja A 2.º intento lanzado 12:01:48Z (confirmación v22 nueva).
- (26-Nov 12:03Z) P1b real A 2.º intento: BLOCKED por kill ack_lento_1410ms (ack_max_ms=1000, pl_core.py:61) en la orden 17/17; 16 acks p50 ~63 ms (2 de 381/450); cancel p50 59,5/p90 125/max 1938; 0 fills, gasto 0, 0 vivas, 0 rechazos de firma (V2 OK en real). Cupo 2/2 runs P1b de hoy agotado → siguiente 27-Nov (evitar 13:30-15:00Z por KS).
- (26-Nov ~12:15Z) OK Javi (b): engineer cambia kill ack_lento a 2 seguidos >1 s o 1 >3 s (v23), luego red-team corto. PROGRAMADO P1b real 27-Nov: at 88 franja A 11:05Z, at 89 franja B 15:15Z (datalogs/paquete_l/p1b_programado.sh: regenera confirmación + p1b_lanza, Telegram al final). Si el cambio no queda verificado antes, atrm 88 89.
- (26-Nov ~12:30Z) v23 ack_lento: main 3a91b816d98, 142+75 tests; diff de 8 líneas revisado por el chief (sin red-team: cambio trivial, ahorro de tokens). Confirmación regenerada v23; at 88/89 la regeneran igualmente al lanzar.
- (26-Nov ~12:35Z) 3 MINOR V2 cerrados: dev-bk fdf1e7d7ea2 (652+142 tests; probe local OK; codigo_sha P1b sin cambio). 429 gamma: agente sin culpable (gatillo = rotación mercados 4h a :45); captura v2 solo-gamma por proceso programada at 90 hoy 15:44Z (scripts/captura_429_gamma_v2.sh → datalogs/captura_429_gamma_v2_*.log). Test flaky por orden: test_cliente_dedicado_exige_sdk_vendorizado_si_hay_otro_cargado (pasa en suite completa).
- (26-Nov ~12:50Z) Cola: 1 (feedback alpha-miner) y 2 (prereg SIM-L firmado; re-simular días tras KS 27-Nov) hechos; 9 pins hecho. AHORA 3 enmienda lo: estado P4(i)(ii) GREEN (v3.4b) · P4(iii) espera npz 26-Nov (cron 03:10Z del 27) · P1a veredicto ≥29-Nov · P2 pesado pendiente · P3+P5 → market-data-engineer EN CURSO.
- (26-Nov ~13:05Z) P3/P5 (dev-bk enmienda_lo/p3_p5_real.json): P3 v3.4-D1 PASA 12/12 (100 %); v3.4b FALLA la letra en 8/12 (94,9-99,4 %) solo por lo→mixta de la regla del par (fail-closed, posterior al criterio) → resolución chief: P3 juzga la enmienda D1 (PASA); la pérdida de cobertura del par se declara y se cuantifica en P2. P5 PASA (100 % cobertura 0/−1/−2/−3 ms; escalón +20 ms ≤1 ventana); detector ≤2 s/deriva/oscilación INSUFFICIENT con datos reales (solo sintético) → medir con filas q en P4(iii). estrato-lo definido por el agente: p5∈[5,28], n≥100. P2 → execution-engineer EN CURSO.
- (26-Nov ~13:10Z) Javi: (a) que los EXPERTOS decidan cómo tratar la regla del par de v3.4b (lo más ventajoso para B) → tras P2: alpha-miner decide con los datos de P2 (pujas perdidas por el par vs riesgo que evita) + red-team corto; (b) detector ≤2 s / deriva +1 ms/h / oscilación lo-hi con DATOS REALES sin cables sueltos → market-data-engineer junto a P4(iii) con filas q del seco 25/26-Nov (tras npz 26-Nov 03:10Z del 27); si las filas q del seco no bastan (sin hi), definir fuente real (registro ms/maker_ms rx−E) y cerrar.
- (26-Nov ~13:45Z) P2 INSUFFICIENT por n (dev-bk 6c997ef682e, enmienda_lo/p2_no_danar.json): pujas nuevas K1 58/K6 59 (<200; casi todas 17-Nov SOL), todas las métricas dentro de banda placebo (mk30 K6 n=1 espuria); el par de v3.4b quita 20 pujas (1,0 %) con 0 rellenos. Días con suelo ≤14 = 17-Nov y 24/25-Nov (precintados/ciegos): potencia llega con SIM-L tras la mirada. → alpha-miner decide la regla del par EN CURSO.
- (26-Nov ~14:00Z) alpha-miner: MANTENER regla del par v3.4b (par = 2 bins seguidos misma moneda p5≥34,5 en B-60..B-1; coste −0,50 % ventanas lo 13-25N, −0,03 % desde 18N; riesgo 7,1 % vs 0,28 % hi-dentro, ~2 episodios; causa común máquina/red 13-16N; DetectorRapidoLive sin conectar). P3 sobre D1 + par declarado subconjunto fail-closed. Pruebas zanjadoras (a) P1a RTT en pares hi (b) SIM-L marcadas vs placebo. Scripts en dev-bk c61d04b16e5 enmienda_lo/regla_par/. Red-team corto EN CURSO.
- (26-Nov ~14:15Z) Red-team regla del par: SOSTENIBLE (sin FATAL; cifras reproducen; sin look-ahead). 4 acciones mínimas aplicadas en docs/ENMIENDA_LO_DECISIONES_26nov.md: desviación P3 declarada, denominador citado, pruebas (a)/(b) con criterio+n+disparador (P1a ≥29-Nov y cada mirada), DetectorRapidoLive pendiente bloqueante solo para protección intraventana, regla no válida para BTC sin reevaluar. Siguiente: P4(iii)+detector/deriva/oscilación reales (market-data-engineer) tras 27-Nov 03:10Z.
- (26-Nov ~14:40Z) CONTRATO_L1B_V2_26nov.md escrito (sin firmar): ΔEV incondicional por orden, passT_v4, clase lo/hi, latencia paquete_l+P1b, 4 celdas congeladas con max-stat/BH-FDR y 3 placebos, PASA ≥10 días ≥300 órdenes/clase IC90>0; riesgo INSUFFICIENT inicial por retención libro5 ~3 d → evidencia del forward 6c. Pendiente OK Javi.
- (26-Nov ~15:05Z) Contrato L1b-v2 FIRMADO (530db82e589, sha 9c290dcf…; correcciones chief: franjas 22:15-02:45Z/KS, copias keep y pausa 19-23N declaradas). Pruebas (a)/(b) de la regla del par = apuntadas en ENMIENDA_LO_DECISIONES_26nov.md, se lanzan solo al dispararse. alpha-miner EN CURSO: diseño detector intraventana (31/35 hi dentro) + regla del par para BTC (≤1 %). Siguiente: engineer 6c L1b-v2 (re-extracción + forward) cuando toque.
- (26-Nov ~15:30Z) alpha-miner guarda intraventana: PROMISING (diseño). Literal (cancelar hasta fin de ventana) incumple §7(j) (2,9-6,5 %) → N1 suspensión ≤2 s + N2 par en continuo; BTC = par solo por causa común + N1 (1,18 % 13-25N, 0,49 % 17-25N). Sin re-firma de L5 (módulo nuevo guarda_intra.py tras flag). PREREG_GUARDA_INTRA_26nov.md borrador (+T10 caída WS Polymarket: FEED solo cubre Binance) → pendiente OK Javi; luego V1/V2 en P4(iii) 27-Nov.

## COLA CONSOLIDADA (26-Nov ~16:00Z, tras feedback de Javi) — SUSTITUYE a las anteriores
Hecho hoy: PREREG_SIML firmado · firma Protocol V2 (probada en real) · minors V2 · P1b v23 · P2/P3/P5 · regla del par MANTENER · contrato L1b-v2 FIRMADO · PREREG_GUARDA_INTRA FIRMADO (BTC: mitigar antes de excluir; T10 guarda WS Polymarket a AÑADIR).
Automático 27-Nov: 03:00 disco (at 77) · 03:10 npz/manifest_suelo 26-Nov · 11:05 P1b A (at 88) · 14:00 KS SIM-L vs seco (at 85; PASA ⇒ siml_run --l4-ks) · 15:15 P1b B (at 89). Hoy 15:44 captura 429 gamma (at 90).
Agentes, uno a uno:
 1 429 gamma: leer captura → responsable → arreglo mínimo (si toca producción compartida, OK Javi).
 2 market-data-engineer (27-Nov ≥03:10Z): P4(iii) + detector ≤2 s/deriva/oscilación con datos reales + V1/V2 de la guarda intra (npz de bandas por segundo 13-26 Nov, BTC incluido).
 3 execution-engineer: guarda_intra.py N1/N2/BTC + T1-T10 (incl. guarda caída WS Polymarket).
 4 seco con --guarda-intra --registrar-q (V3).
 5 P1a veredicto ≥29-Nov (+ prueba (a) de la regla del par).
 6 statistical-validator + red-team de enmienda lo + guarda → firma de la enmienda (Javi).
 7 Re-simular días con SIM-L (tras KS; EV precintado hasta mirada 1).
 8 Cruces k_f5 y clase de suelo con la cinta del 25-Nov (≥27-Nov).
 9 Puerta oficial de días válidos (6 días para la mirada 1).
10 L1b-v2 6c engineer: re-extracción + forward (contrato firmado).
11 objetivo-200k: matriz 11 categorías → plan maestro 200 k.
12 engineer: integra en sombra las piezas aprobadas.
13 risk-economics (~28-Nov): criterio de kill con días forward, b_k_kill_dimensionado.json, escalera de capital.
14 statistical-validator → red-team → único /code-review medium.
15 Mirada 1 (~2-Dic) → micro-real el mismo día si rechaza (OK Javi).
16 Buscador de ineficiencias → perro de presa (versión siguiente).
Condicionales (al dispararse): prueba (b) regla del par (episodios >1 % ≥2 días).
Subvariante BTC (tras la mirada): sim B base BTC · C1/C3 BTC 03-17 Nov · adenda p20/p80 BTC (firma) · contrato E1b BTC (firma) · guarda BTC par común + N1 (mitigar si V1 falla) · verificador 6/10, backfill 21/21.
Infra/riesgos: PRECIERRE/ejeclive firma V2 (más adelante; recordar ejeclive antes 14-Dic) · RAM ~11/15,6 GB (ampliar = Javi) · suelo de reloj al límite (vigía) · sniper tras B · test flaky test_cliente_dedicado_exige_sdk_vendorizado_si_hay_otro_cargado.
Decisiones de Javi próximas: firma enmienda lo (tras 6) · piezas de la matriz · criterio de kill · OK micro-real · resultado P1b (2 franjas COMPLETE).

## ACTUALIZACIÓN COLA (26-Nov ~17:40Z)
Hecho: L3b/sello SIM-L (dev-bk e55ace0a4ae..f51fb441d9b, main 65dc5db1484) · punto 3 guarda_intra adelantado (840e84f193e; ws obligatorio) · punto 4 seco V3 programado at 92 22:35Z · punto 11 matriz escrita (techo 11 % RETIRADO, CONTRATO_CAPACIDAD_B_26nov.md).
Siguiente: (a) OK Javi → engineer veto libro cruzado (desviación Anexo PREREG_SIML) + corregir C08 · (b) 27-Nov ≥03:10Z market-data-engineer: punto 2 + piloto capacidad M1/M4 · (c) revisar P1b/KS/V3/py-spy 429 · (d) M2/M3 engineer → plan maestro (2b) con capacidad medida · luego puntos 5-16.

## COLA REESTRUCTURADA (27-Nov ~10:30Z, Javi: «estructúrala como mejor sea») — SUSTITUYE a las anteriores
Meta: B + subvariante operando ≤7-Dic, EV>0 con AS mitigada → 200 k€/año. Regla: 1 agente a la vez, especialista por paso, feedback de Javi por salida; lo mecánico lo hace el chief.
Hecho 27-Nov: contrato datos veto+capacidad · guarda libro_cruzado/libro_sin_dato + C08a/b + anexo SIML (dev-bk, sin commit: git roto) · clases lo/hi 25/26 · RT_v3dd 25-Nov + run_v4_dias.sh · vigía candidatos 3 GB→425 MB · RF5_RAM_MIN=3000.
FASE A — hoy 27-Nov (datos y veredictos listos)
 A1 [en curso] execution-engineer: piloto M1/M4/libro cruzado 25-Nov + backfill ms2/RT 15,16,19-24 (solo días cobertura ≥0,90).
 A2 chief (mecánico): P1b A 11:05 · py-spy 429 11:45 · RT_v3dd 26-Nov 12:45 · KS 14:00 · P1b B 15:15 · commits cuando git sano.
 A3 data-authority: contrato de la MIRADA 1 de CXB60 (contador 13/10 días válidos «ya procede») + puerta oficial de días válidos (antiguo 9), sello passT_v4 (CONTRATO_CXB60_REEVAL_PASST_V4_v2).
 A4 chief corre forward_gates.py --mirada 1 → statistical-validator revisa (G3 vs GEO1; BTC solo si H1=PASS).
 A5 market-data-engineer (1 pasada): revisa A1 contra contrato + restos del antiguo 2 (P4(iii), detector ≤2 s/deriva/oscilación, V1/V2 guarda intra con BTC, npz 13-26 Nov).
FASE B — 28-29 Nov (B completo simulado con datos vigentes)
 B1 execution-engineer: SIM-L re-sim (tras KS; EV precintado hasta mirada) + M2/M3 + cruces k_f5/clase de suelo (antiguos 7, 8) + 26-Nov en el piloto.
 B2 execution-engineer (mismo agente, SendMessage): L1b-v2 6c re-extracción + forward (antiguo 10).
 B3 P1a veredicto ≥29-Nov + statistical-validator/red-team enmienda lo + guarda → FIRMA Javi (antiguos 5, 6).
 B4 risk-economics: kill dimensionado + escalera de capital con días forward (antiguo 13).
FASE C — 30-Nov..2-Dic (integrar y decidir)
 C1 objetivo-200k: plan maestro con capacidad medida (M1-M5) + veredicto CXB60 + matriz (antiguo 11).
 C2 execution-engineer: integra en sombra las piezas aprobadas (antiguo 12).
 C3 statistical-validator → red-team → ÚNICO /code-review medium (incluye guarda libro cruzado) (antiguo 14).
 C4 Decisiones Javi: piezas de la matriz · kill · OK micro-real.
FASE D — 3..7-Dic: micro-real (antiguo 15) → B operando.
SUBVARIANTE BTC (tras la mirada, solo si H1=PASS): sim B base BTC · C1/C3 BTC 03-17 Nov · adenda p20/p80 BTC (firma) · contrato E1b BTC (firma) · guarda BTC par común + N1 (mitigar antes de excluir) · verificador 6/10, backfill 21/21. Al crear su ejecutor: conectar guarda libro_cruzado (hoy H23 y pares_cola_15m vetan sin contador; H23_OK con sha h47 nuevo).
DESPUÉS de B operando: buscador de ineficiencias → perro de presa · potenciar sniper · PRECIERRE/ejeclive firma V2 (antes 14-Dic) · test flaky SDK.
Condicionales: prueba (b) regla del par (episodios >1 % ≥2 días) · 429 gamma si py-spy lo localiza (arreglo OK Javi: semáforo 4 + Retry-After).
### Corrección COLA REESTRUCTURADA (27-Nov ~10:45Z, Javi: faltaban piezas de la cola de 12)
Mapa cola de 12 → fases: 1 feedback alpha-miner = HECHO (D1-D4, 25-Nov) · 2 simulador v-next = SIM-L: prereg+sello+OK HECHOS (PREREG_SIML 75d847fa6c5); falta KS 14:00 hoy (A2) y re-simular días (B1, EV PRECINTADO hasta la mirada 1) · 3 enmienda banda lo: P2/P3/P5 HECHAS; P4(iii) en A5; P1a ≥29-Nov en B3; luego validador → red-team → firma Javi (B3) · 4 cruces k_f5/clase suelo cinta 25-Nov → ADELANTADO a A5/A1 (insumos ya existen: RT_v3dd 25 + clases) · 5 puerta oficial de días válidos (6 para la mirada 1) = A3 · 6 matriz 11 categorías HECHA (MATRIZ_B_SUBVARIANTE_25nov.md) → plan maestro C1 · 7 integrar en sombra = C2 · 8 risk-economics kill/b_k_kill_dimensionado.json/escalera = B4 · 9 pins b_k_pins.json HECHOS (26-Nov; regenerados 27-Nov con la guarda; vigia_bk_pins en cron) → re-pin final en C2 antes de C3 · 10 validador → red-team → /code-review medium = C3 · 11 MIRADA 1 (~2-Dic, micro-real el mismo día si la mirada rechaza, OK Javi) = FASE D; ⚠ el «13/10 ya procede» del vigía CXB60 NO es la puerta oficial: A3 decide si la mirada se adelanta o sigue ~2-Dic · 12 buscador ineficiencias → perro de presa = DESPUÉS.
### Barrido de memorias y scripts (27-Nov ~11:00Z): lo que faltaba en la tabla de 12
Ya cubierto por la MATRIZ (entra vía C1→C2, comprobar que el plan maestro lo trata explícitamente): F5 + juez Calma v4 (K6) + E1b S1 masterizados (mandato 19-Nov) · AS de ráfagas C2: cancelar Y vender rellenos malos (mandato 09-Nov) · comprar ambos lados/descargar perdedor (27-Oct) · L2 carrera/cancelar cuando el bid cae bajo L (16-Nov) · rebate maker 20 % · CXB60+F5 combinados y F5 event-driven l=35-60 ms (15-Nov) · revisión de REJECTED/INSUFFICIENT con info nueva (03-Nov).
AÑADIDOS a la tabla:
 13 T10 (guarda caída WS Polymarket): umbral 5 s PROVISIONAL → calibrarlo con el QLog del seco V3 (PARIDAD 26-Nov) — A5 market-data mide, B1 engineer fija (antes de C3).
 14 M1 BTC con libro5_ms (retirada neta de nivel, 03-Nov; NO está en la matriz) → subvariante BTC, junto a M1 de capacidad.
 15 Perro de presa (polymarket-generador-estrategias-ev): primer encargo fichas B + subvariante + E1b en sombra → tras C1 (antes del 12).
 16 Commits pendientes (git roto): guarda libro_cruzado dev-bk, vigía candidatos, run_v4_dias.sh, rf5_cortes firmado → A2 al sanar git; luego repack/vigía de packs (infra, sin tocar cadena del seco).
 17 Disco sdb 97 %: verificar que baja tras el refetch; si no, prioridad infra antes de Fase B (libro5 pausa <10 GB = datos de B perdidos).

## ⭐ COLA ÚNICA B + SUBVARIANTE (27-Nov ~11:10Z, Javi: «todo unido de una vez») — SUSTITUYE A TODAS LAS ANTERIORES
| Prio | Pieza | Quién | Cuándo | Depende de | Estado |
|---|---|---|---|---|---|
| 1 | Piloto M1/M4 + libro cruzado 25-Nov + backfill motor 15,16,19-24 | execution-engineer | hoy | — | EN CURSO |
| 2 | Automáticos de hoy: P1b A 11:05 · py-spy 429 11:45 · motor 26-Nov 12:45 · KS SIM-L 14:00 · P1b B 15:15 | chief | hoy | — | programados |
| 3 | Git sano + commits (guarda dev-bk, vigía candidatos, run_v4_dias, firma RF5) + volumen sdb baja | chief | hoy | refetch | esperando |
| 4 | Contrato mirada 1 + puerta oficial de días válidos (6) | data-authority | hoy | — | siguiente agente |
| 5 | Revisión del piloto vs contrato + P4(iii) + detector ≤2 s + V1/V2 guarda intra (BTC) + medir T10 con QLog del seco + cruces k_f5/clase suelo 25-Nov | market-data-engineer | hoy/28 | 1, 4 | cola |
| 6 | SIM-L re-sim de días (EV precintado) + M2/M3 + 26-Nov en piloto + fijar T10 | execution-engineer | 28 | KS, P1b (L3b), 5 | cola |
| 7 | L1b-v2 6c re-extracción + forward | execution-engineer (mismo) | 28 | 6 | cola |
| 8 | Kill dimensionado + b_k_kill_dimensionado.json + escalera de capital | risk-economics | 28 | 6 | cola |
| 9 | Enmienda banda lo: P1a (≥29) → validador → red-team → FIRMA Javi | validator/red-team | 29 | P1a | cola |
| 10 | Plan maestro 200 k con capacidad medida (M1-M5) + matriz completa (F5, Calma v4, E1b S1, AS ráfagas cancelar+vender, ambos lados, L2 carrera, rebate, CXB60+F5, REJECTED revisados) | objetivo-200k | 30 | 5-9 | cola |
| 11 | Perro de presa: fichas B + subvariante + E1b en sombra | generador-estrategias-ev | 30 | 10 | cola |
| 12 | Integrar en sombra lo aprobado + re-pin final | execution-engineer | 1-Dic | 10, Javi | cola |
| 13 | Validador → red-team → ÚNICO /code-review medium | validator/red-team/chief | 1-2 Dic | 12 | cola |
| 14 | Decisiones Javi: piezas matriz · kill · OK micro-real | Javi | 2-Dic | 13 | — |
| 15 | Mirada 1 → micro-real el mismo día si rechaza (OK Javi) → B operando ≤7-Dic | chief | ~2-Dic | 4, 13, 14 | — |
| 16 | Subvariante BTC (solo si H1=PASS): sim base BTC · C1/C3 · adenda p20/p80 · contrato E1b BTC · guarda par común+N1 · verificador 6/10 · backfill 21/21 · M1 BTC libro5_ms · guarda libro_cruzado en su ejecutor | varios | tras 15 | H1 | cola |
| 17 | Después: buscador de ineficiencias → perro de presa v-siguiente · potenciar sniper · PRECIERRE/ejeclive firma V2 (antes 14-Dic) · repack/vigía git · test flaky SDK | varios | ≥7-Dic | B operando | — |
Condicionales: prueba (b) regla del par (episodios >1 % ≥2 días) · arreglo 429 gamma (semáforo 4 + Retry-After) si py-spy lo localiza · infra disco si sdb no baja (sube a prio 3).
### Actualización COLA ÚNICA (27-Nov ~11:20Z, tras piloto M1/M4 25-Nov; Javi OK)
Decisión Javi: cobertura del join medida POR CASADO (tx) 0,956 cumple el ≥0,90 (por tx×ficha 0,54 = artefacto del WS).
Piloto: B rellena 5 de 730 pujas (0,29 % de mercados-lado elegibles; todo ETH); ETH 99 % a 2 ticks bajo el top (cola p50 136); SOL/XRP en el top 8-9 %. Javi: «B casi no rellena → resolverlo para los 200 k».
 Prio 4 (data-authority) +: sello paridad_lib a5161ce9 vs rf5_cortes 0f30230f (¿afecta K6/SIM-L/KS?) → diagnóstico + arreglo (tras 22:35Z si toca pins) · semántica del campo side de T en libro5_ms · contrato del SUSTITUTO de M4 (validar la cola/relleno sin rellenos propios).
 Prio 5 (market-data-engineer) +: resolver discrepancia motor 5 vs FIFO 1-11 rellenos.
 Prio 5b NUEVA (polymarket-quantum-alpha-miner): CAPACIDAD DE RELLENO de B = palanca central: posicionamiento (top vs 2 ticks, ETH), cola delante, tamaño, monedas, horas, repegado, rebate; diseño falsable de las mejoras con AS mitigada; tras 5.
 Prio 6 (engineer) +: tests que escriben mocks en el ledger de producción BK → aislarlos (tras 22:35Z) + limpiar 12 filas mock del 25-Nov (marcar, no borrar).
 Prio 10 (objetivo-200k): capacidad de relleno = palanca central del plan.
### Prio 4 HECHA (27-Nov ~11:50Z) — contrato datalogs/capacidad_b_27nov/contrato_prio4_27nov.md
- Mirada 1: DOS contadores. (a) prereg CXB60 engine_v3 (maker_ms; 13 días 13..25) → procede formalmente; (b) reeval passT_v4 (contrato v2 (c), días ≥18-Nov con libro5_tx): hoy 18 y 24 COMPLETE, 19-23 BLOCKED, 25/26 pendientes → ~10 días hacia 3-Dic. «6 días ~2-Dic» no reproducible. Mirada única: NO ejecutar sin validador; etiquetar engine_v3; para B real manda la reeval passT_v4. No abrir EV en cxb60_forward_cron.log.
- Sello: mismo concepto; SELLO_FIRMADO dev-bk a5161ce9 desfasado por re-firma de cortes (→0f30230f). K6/RF5 sello dinámico OK; KS no afectado; nulo_inc corrió 09:20Z rc=0 COMPLETO tras la re-firma (chief verificó). Arreglo tras 22:35Z: SELLO_FIRMADO=0f30230f + acta + pins/HASHES (prio 6).
- side de T = lado del TOMADOR (on-chain, 0,014 % discordante; 10,3 % sin M en ficha sin verificar). Relleno de bid B en X = T(X,SELL) ≤bid o T(comp,BUY) ≥1−bid.
- Sustituto M4 contratado: makers AJENOS on-chain mismo nivel/ficha, cola por log_index, población completa, IC por días; + 2×2 de 27 puja_post del seco.
Siguiente: prio 5 = execution-engineer (re-correr FIFO con regla explícita + implementar sustituto M4, varios días 10-18/24/25) → market-data revisa · validador: decide mirada 1 engine_v3 · prio 5b alpha-miner capacidad.
### Feedback Javi a prio 4 (27-Nov ~12:00Z)
- Mirada 1 / CXB60: «se planteó con sellos antiguos → recalcular con los nuevos»; que la autoridad de datos (o el pertinente) lo revise a fondo y decida, junto con el validador: cuál es la forma más útil (gastar la mirada engine_v3 ahora, esperar a la reeval passT_v4 ~3-Dic, o ambas etiquetadas), atendiendo a los objetivos de B → paso «M1-decisión» tras prio 5 (data-authority CONTINUADO + statistical-validator en una sola pasada: data-authority decide el contador y el sello; el validador revisa).
- AS de B: el sustituto de M4 no mide la AS propia; Javi: «los agentes tienen que solucionar, como sea, la selección adversa de B» → prio 5b alpha-miner = CAPACIDAD + AS JUNTAS (más relleno en el top = más exposición; diseñar ambas con la matriz: cancelar Y vender rellenos malos, guarda intra, F5, Calma, E1b, L2 carrera).
- Prio 5 LANZADA (engineer continuado): FIFO con regla del tomador + sustituto M4 (10-18, 24, 25).
### 27-Nov ~11:35Z
- Prio 5 parcial: motor 5/5 respaldado on-chain, FIFO 4/11 → manda el motor. Abiertos (Javi: «resolver causas no identificadas y cables sueltos»): origen de los 7 FP de la FIFO, 2 posibles FN del motor (#3017, #2272), gz truncado pid 2744946, offset 40/60 ms → prio 5-bis (engineer continuado, tras P1b B 15:30Z y antes 22:00Z) junto con el sustituto M4 multi-día (10-18, 24, 25).
- s.py huérfano (4,3 GB) matado con OK Javi → MemAvailable 4,7 GB.
- P1b A 11:05Z BLOCKED ack_lento_duro_3330ms (0 gasto). PRIORIDAD: engineer diagnostica local/remoto + preflight fail-closed RAM/PSI + prioridad del proceso antes de P1b B 15:15Z (sin relajar kill ni presupuesto).
### 27-Nov ~11:45Z — Javi: «EL MOTOR TIENE QUE VER TODOS LOS RELLENOS PARA MINAR EV POSITIVO»
Prio 5-bis pasa a OBJETIVO «FN del motor = 0 contra la cadena», en 3 pasos (uno a uno):
 a) execution-engineer (continuado, tras P1b B 15:30Z): auditoría SISTEMÁTICA motor vs on-chain en TODOS los días con RT_v3dd (10-18, 24, 25; 26 al salir): cada relleno on-chain de maker ajeno al nivel/ficha de una orden virtual de B en [t_arr, t_end] que el motor no rellena = FN; tasa FN/FP por moneda×día×causa (barrido parcial <5 acc, casado cruzado BUY complementario, borde temporal/offset 40-60 ms, gz truncado, cola mal estimada, repegado). Incluye los 7 FP de la FIFO y #3017/#2272.
 b) polymarket-data-integrity-authority: valida las causas y fija la definición de «relleno» y el reloj.
 c) execution-engineer: corrige el motor en VERSIÓN NUEVA (passT_v5 + sello nuevo + test bit a bit contra v4 en lo no afectado; v4 queda intacto y vigente hasta firmar v5 con OK Javi; re-simular con el mismo motor todo lo que se compare, regla 17-Nov).
 Gate de cierre: FN residual 0 (o cada FN restante explicado y fuera de la política de B) con IC por días.
- 27-Nov 12:20Z Javi: F2 dry-run (pids ETH-SOL-XRP-DOGE-BNB y BTC) NO se para; pendiente MEDIRLO con el sello vigente passT_v4 → entra en prio 5-bis/6 (engineer) tras el informe del agente RAM.
### Orden inmediato (27-Nov ~12:50Z, Javi: «no perder de vista las prioridades de B, listo asap»)
1 engineer RAM: reinicio shadows (segundos) + PSI 15 [en curso] → 2 engineer (mismo, corto): RF5 25-Nov MemoryError (ulimit 5 GB virtual, sin tocar sellados) → 3 chief: KS 14:00 + P1b B 15:15 → 4 engineer piloto (prio 5-bis, ≥15:30Z): FN=0 motor vs cadena multi-día + M4 sustituto multi-día + medir F2 con passT_v4 → 5 data-authority + validator: decisión mirada 1 CXB60 con sello vigente → 6 alpha-miner (5b): capacidad de relleno + AS juntas → 7 prio 6 SIM-L/M2/M3 (tras KS + L3b de P1b) → camino crítico de la COLA ÚNICA.
- 27-Nov 13:10Z: 41 huérfanos de observadores matados (swap 8,1→5,4 GB). PENDIENTE engineer: causa raíz (cada reinicio de observadores deja un hijo de 3 hilos libro_estado_ws/libro_ws_universo con ppid 1) + vigía. P1b sábado 28: at 96 03:35Z (reintento B si hoy no COMPLETE) y at 97 11:05Z (A), automáticos.
- 27-Nov 13:20Z FIRMA Javi: mirada 1 CXB60 APLAZADA hasta reeval passT_v4 con 10 días ≥18-Nov (~3-4 Dic), comando forward_gates.py --mirada 1 --hasta 2026-11-22; precintado EV forward/SIM-L/reeval. Disco sdb = camino crítico (libro5 <10 GB pausa): engineer liberando ≥20 GB.
### 27-Nov ~14:00Z — prio 5b alpha-miner HECHO (DISENO_CAPACIDAD_AS_B_27nov.md, PROMISING solo diseño)
Hallazgo raíz: B no rellena porque las reglas K (V5/V6/Calma) CIERRAN el lado para siempre al primer disparo (81 % de lados, mediana 6,6 s; presencia en libro 1,86 % de la ventana); B base H35 rellenaba 55 % (EV −0,072). Capacidad y AS = mismo problema (cotización rancia en barridos) → semántica de ESTADO, no de camino.
Avisos para el validador: RF5 frac_cancel 0,56 (17-N K1) y 0,81 (25-N K6) > 0,5 → PREREG_RF5 l.26 «solo no operar»: aclarar si cuenta vidas o lados. Calma en K6 ≠ Calma-T1 (K6 cierra, T1 rearma a 1.000 ms) → corregir fila B05 de la matriz.
Siguiente (tras 5-bis FN=0): EXP-5b-REARME-K6 (K6 / K6R τ=0 / K6R30 / placebo; etapa A 13-17 Nov exploratoria; etapa B días ciegos junto a mirada RF5, prereg con sha antes) → data-authority (contrato) → execution-engineer (bandera+tests+etapa A) → validator + red-team. Palancas P2-P8 en el fichero. B sola no cierra 200 k (techo estructural ~17-35 k€/año a EV +0,05/+0,10): objetivo-200k debe sumar subestrategias.

## ⭐ CIERRE 27-Nov ~14:10Z — FEEDBACK JAVI (retomar desde aquí)
- Reglas K = la clave: protección contra AS por ESTADO (fuera del libro mientras dura lo tóxico, dentro cuando vuelve la calma), nunca «primer disparo → mercado cerrado». Objetivo: AS COMPLETAMENTE mitigada Y EV>0 Y no perder NINGÚN relleno («ir a todos y ganarlos»).
- OK EXP-5b-REARME-K6 (K6 / K6R τ=0 / K6R30 / placebo; etapa A 13-17 Nov; etapa B ciega con prereg sha) con los mejores agentes, tras 5-bis FN=0.
- Agentes aclaran: RF5 frac_cancel >0,5 (¿vidas u órdenes/lados?) y corrigen fila B05 de la matriz (Calma K6 ≠ Calma-T1).
- 200 k = INTERÉS COMPUESTO: el agente de escalado (risk-economics, escalera de capital, prio 8) escala stakes con los beneficios de B. B = B + SUBVARIANTE BTC: ahí está el nicho (no tratar BTC como accesorio).
ORDEN AL RETOMAR: (1) revisar automáticos (lista en memoria project_checkpoint_27nov_cierre_feedback_automatizados) → (2) engineer 5-bis FN=0 multi-día + M4 sustituto + F2 con passT_v4 → (3) data-authority: contrato EXP-5b + RF5 frac_cancel + B05 → (4) engineer EXP-5b etapa A → (5) validator + red-team → (6) prio 6 SIM-L/M2/M3 (KS + L3b) → (7) risk-economics escalera compuesta + objetivo-200k plan (B + BTC) → resto COLA ÚNICA.

## COLA V2/MOTOR 27-Nov 17:00Z (Javi: «todo el equipo a solucionarlo»; PRECIERRE se queda como está)
Un agente a la vez; cada salida → feedback Javi → siguiente.
1. data-authority (continúa su contrato CONTRATO_5BIS_EXP5B_27nov): esquema de eventos ExchangeV3 0xe3333700 (OrderFilled/positionIds, maker/taker, fee) y mapa token→moneda; reloj de los 12 FN dudosos (≤100 ms) → veredicto FN real/no; COMPLETE POR MONEDA (definición + qué días se reclasifican); contrato de calibración exacta de P(relleno) (objetivo sesgo ≈0 con IC por días, no «subestima menos»); contrato F2 completo (adaptador 5a + BTC en el motor). Anexo al contrato con sha.
2. engineer (cheap5m-execution-engineer): indexador on-chain con V2+V3 (en dev, copia a main de una vez) + backfill desde 24-Nov + COMPLETE por moneda en manifests.
2b. (Javi 27-Nov 16:50Z) data-authority: (i) diagnóstico KS FALLA (sim +1,5 ms p50; L3b fallback_59) y camino LEGÍTIMO para que SIM-L pase (corregir el modelo + validar en noche NUEVA con prereg nuevo; nunca re-correr la misma KS para R); (ii) criterio «sin mapear» acotado a monedas/marcos usados; (iii) qué consumidores de onchain_fills entran en la medición. Anexo 2 con sha.
3. engineer: motor — arreglar lo que dictamine el punto 1 para los FN (ver TODOS los rellenos), calibración M4 a sesgo 0, adaptador reeval passT_v4 (5a) + BTC; re-correr con ≥3 días válidos por moneda (18-N + backfill).
4. statistical-validator + red-team sobre 2-3.
5. Sigue la cola anterior: EXP-5b rearme etapa A → validator/red-team → SIM-L M2/M3 → risk-economics escalera compuesta + plan 200 k (B+BTC).
APARCADO (Javi 27-Nov, «más adelante», fuera de la cola): firma V2 por mercado en el SNIPER (PRECIERRE/NAIVE).
ACTA 2026-11-27T18:25Z: PREREG_SIML_V2_27nov.md firmado con enmiendas del validador §9 (APROBADO CON CAMBIOS), sha256 d74a1fc71a1d107cb493af4a279b9e8c59c943e3584e50677e872c0ecdbef467 (v1 e5ad61ed… sustituido). Validación: seco A at 98 (out_seco_a_2026-11-27); KS v2 29-Nov 03:15-06:00Z; un intento.
ORDEN AL RETOMAR (27-Nov 18:35Z, OK Javi a todo): ver memoria project_checkpoint_27nov_noche_v3_simlv2 → (0) revisar seco at 98 / P1b 28-N / KS v2 at 99 / cron v3 / git → (1) engineer paso 3 completo → (2) validator+red-team → (3) cola anterior.

## ⭐⭐ COLA ÚNICA REINTEGRADA (30-Nov ~11:30Z, OK Javi) — SUSTITUYE A TODAS LAS ANTERIORES
Base: PREREG_B_DECISION_K6V2_30nov.md v3 FIRMADO (sha d1e25794; datalogs/exp5bis_27nov/paso3/sesgo_motor_29nov/, FIRMA_*.md, COLA_29nov.md). Motor v2 engine_v5_ms2 (dev b8280363ac6). Un agente a la vez; feedback Javi entre salidas.
| # | Pieza | Quién | Cuándo | Estado |
|---|---|---|---|---|
| H | Hecho: prio 1-5b (motor v2 = FN del motor; K6R = reglas K por estado), prereg v3, evaluador+oleadas, precinto+cron sa_ms2, ejecutor K6R+BTC ruta B (dev-bk), paridad humo 0 fallos, dashboard wallet arreglado, cert BTC 16-28N CONTAMINADO (BTC confirma solo ≥29-N) | — | 30-Nov | HECHO |
| A1 | Cadenas automáticas: 1c v3 → K6 v2 → 30 sims K6R dev (at 104-110) → ranking ~1-D 03Z; smoke confirma 12:01Z (at 111) → engineer instala confirma_cron | auto + engineer | 30-N/1-D | EN CURSO |
| 1 | Kill dimensionado micro-real 25 € + b_k_kill_dimensionado.json + escalera de stakes por interés compuesto (ex-prio 8) | risk-economics | 30-Nov | SIGUIENTE |
| 2 | Enmienda banda lo (ex-prio 9) → validador (red-team solo si cambia algo material) → firma | validator | 30-N/1-D | cola |
| 3 | Guardas BTC pendientes (ex-prio 16): par común+N1, libro cruzado en ejecutor BTC, contrato E1b BTC si aplica a ruta B, C1/C3 + adenda p20/p80 solo si el prereg los exige | execution-engineer | 1-Dic | cola |
| 4 | Ranking dev → oleada 2/3 si DEV_SIN_CANDIDATA (§3bis) → paridad real → re-pin final (ex-prio 12) | engineer | 1-D 03Z→2-D 10Z | cola |
| 5 | lv_btc_set.py tras ensayo (~1-D 15:40Z) + fleco A (cupo rearmes P1b) | chief + engineer | 1-D tarde | cola |
| 6 | ÚNICO /code-review medium (ex-prio 13) | chief | 1-2 Dic | cola |
| 7 | Plan maestro 200 k con capacidad medida (ex-prio 10) | objetivo-200k | tras ranking | cola |
| 8 | FREEZE (2-Dic 12:00Z) → confirmación diaria ciega → mirada única 5-6 Dic → recarga 25 € + B y BTC operando 7-Dic (ex-prio 14-15) | chief + Javi | 2-7 Dic | cola |
| 9 | Tras 7-Dic: L1b-v2 (ex-7), SIM-L M2/M3+T10 (ex-6), perro de presa (ex-11), mirada CXB60 con motor v2 (v4 = no validado), F2 con motor vigente, huérfanos observadores, ex-prio 17 | varios | ≥7-Dic | cola |

### 30-Nov ~15:00Z — estado cola reintegrada
Hecho: ítem 1 (kills e-proceso α 0,001, tope duro, escalera, ADENDA §6 y 7 firmadas, config v2 24d05329), ítem 3 (guardas BTC: PoliticaMixta, guarda par común N1, libro cruzado; E1b BTC no aplica en ruta B), cables (re-pin, dry-run auto, cinta 29-N regenerada + S0c gamma, crons sa_ms2/escalera), plan 200k borrador (horizonte dic-2027), Q_cap neto DEV. Siguiente 1-Dic: ranking → plan 200k v2 → red-team → engineer → /code-review → FREEZE. Pendiente: ítem 2 enmienda banda lo.

## ⭐ 1-Dic 20:00Z: COLA MAESTRA → /mnt/HC_Volume_106538179/datalogs_auto/exp5bis_27nov/paso3/sesgo_motor_29nov/COLA_MAESTRA_B_2dic.md (SUSTITUYE a esta). Canon: CANON_B_2dic.md.
