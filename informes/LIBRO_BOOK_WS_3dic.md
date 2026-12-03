# fetch_libro_book_ws: caídas «slow consumer» y reconexión cada 90 s (3-Dic, agente; brief BRIEF_LIBRO_BOOK_WS_RECONEXION_3dic.md)
## 1. Medición de hoy (logs/libro_book_ws.log, datalogs libro_book_ws_2026-12-03.csv; 00:00-19:38Z)
- Caídas: 167 (157 por «1013 slow consumer: send buffer full», 9 por «no close frame», 1 por «write failed»). Unas 8,5/h, entre 1 y 18 por hora (picos a las 06Z y las 16Z).
- Reconexión programada cada 90 s: 598 hoy. Cada una deja ~12 s sin leer el socket (5 s de espera + ~7 s con ~160 GET síncronos a gamma, `lt._get_token_ids`, antes de reconectar).
- 250 «universo activo vacío»: cuando gamma falla, TODOS los tokens fallan y se pierde una ventana entera. En la prueba 1 la versión vieja tuvo así un hueco de 910 s (con la carga a gamma duplicada por la propia prueba).
- Cobertura del CSV ≈ 0,85 (suma de min(hueco, 20 s) entre flushes / tramo; 3378 flushes en 19,6 h). Eso son ~15 % de ventanas de 20 s perdidas: es lo único medible como «mensajes perdidos», porque el servidor no informa de lo que descarta.
- Ritmo: ~3.800 eventos/s en una sola conexión. Causa de las 1013: el buffer de envío del servidor es POR CONEXIÓN (trampa CLAUDE.md del 05-Oct). A eso se suman la cola de 16 frames por defecto del cliente websockets (con 16 deja de leer el TCP) y la ráfaga de fotos al suscribir ~160 tokens de golpe. NO es la CPU: el lector usa ~8-11 % de un núcleo.
## 2. Arreglo (solo `fetch_libro_book_ws.py`; mismo `main()`, mismo CSV y mismas columnas)
- L133-163 `_TOKEN_CACHE` + `_tokens_activos`: gamma solo para mercados NUEVOS, siempre vía `asyncio.to_thread` (L386). Los fallos no se cachean y los mercados vencidos salen de la caché.
- L268-275 `_grupos`: una conexión por moneda#marco (18 grupos hoy), el patrón de `libro_estado_ws`.
- L283-292 `_suscribir_por_trozos`: trozos de 20 cada 0,25 s (SUB_TROZO/SUB_PAUSA_S, L78), el lector sigue leyendo entre trozos.
- L295-350 `_correr_una_conexion`: sin reconexión programada. Las altas y bajas se aplican en caliente con `operation subscribe/unsubscribe` (L309-327); un grupo que se queda vacío cierra su conexión. `max_queue=1024` frames (L79, acotado). Lector `async for` sin un `wait_for` por mensaje; el keepalive de websockets detecta conexiones muertas.
- L353-364 `_sesion` (reconexión por grupo, solo ante error), L367-374 `_flusher` (cada 20 s, la escritura en un hilo), L377-412 `main`: refresca el universo cada 90 s y abre o cierra sesiones. El log por cada 5.000 eventos (21.010 líneas hoy, 35 MB) pasa a una línea de estado cada 5 min.
- Tests: `tests/test_fetch_libro_book_ws.py` (7: caché, fallo no cacheado, acumular + flush con las columnas exactas, trozos, grupos, refresco en caliente sin perder eventos, grupo vacío cierra) → 7 passed.
## 3. Prueba aislada contra el WS real (scratchpad libro_ws/, en paralelo, nice 10, 25 min cada par)
| prueba | caídas | slow consumer | eventos | cobertura | hueco máx | CPU s | maxRSS |
|---|---|---|---|---|---|---|---|
| R1 vieja (19:42-20:07Z) | 3 (+82 «vacío») | 3 | 2,06 M | 0,365 | 910 s | 69 | 99 MB |
| R1 v1 (caché + trozos + sin reconexión, 1 conexión) | 5 | 5 | 5,37 M | 0,982 | 26 s | 140 | 99 MB |
| R2 vieja (20:08-20:33Z) | 5 | 5 | 4,00 M | 0,887 | 36 s | 125 | 98 MB |
| **R2 final (18 conexiones)** | **0** | **0** | **4,68 M (+17 %)** | **0,999** | **21 s** | 168 | 102 MB |
- RSS estable (R2 final: 33→48 MB en 25 min, la vieja 35→60 MB). Con una sola conexión seguían las 1013 (fila v1): solo el reparto por conexión las elimina. Coste: CPU +35 % (~11 % de un núcleo frente a 8 %), sobre +17 % de eventos.
- Retoque cosmético posterior a R2: `estado["n"]` se cuenta en vivo (antes solo al cerrar, y el log de estado decía 0 eventos). Tests re-pasados.
## 4. Riesgos / para el /code-review
- 18 conexiones WS en lugar de 1, el mismo número que ya mantiene `libro_estado_ws`. Si el servidor limita conexiones por IP, se verá en el log como «Conexión perdida [X#Y]».
- `unsubscribe` no se probó aislado en este canal: está en producción en libro_estado_ws desde el 30-Sep, y el test cubre la lógica. Los mercados de 4h y diarios no entran (el universo es el mismo de siempre).
- Una tarea auxiliar que muere solo se detecta al llegar el siguiente mensaje; el keepalive (20+20 s) acota ese caso.
## 5. Aplicar (chief, tras /code-review medium)
```
cd /root/polymarket-research && git apply informes/LIBRO_BOOK_WS_3dic.patch
.venv/bin/python -m py_compile fetch_libro_book_ws.py && .venv/bin/python -m pytest -q tests/test_fetch_libro_book_ws.py
python3 verify_deploy.py      # fetchers saldrá STALE -> watchdog la reinicia (o --restart fetchers)
grep -E "estado:|Conexión perdida" logs/libro_book_ws.log | tail      # tras 1 h: 0-pocas caídas, 18 conexiones
```
## 6. Ronda 2 tras /code-review medium (3 importantes + 5 nits; parche regenerado, `git apply --check` OK, 13 tests)
- (1) Vigía de silencio L341: la hora del último mensaje cuenta también el PONG, que llega cada 10 s aunque no haya tráfico. Pasados SILENCIO_MAX_S = 60 s (L88) lanza TimeoutError y se reconecta. Calibrado con el hueco natural máximo medido por grupo: ≤10 s (BNB#60min 9, SOL#60min 10, XRP#60min 5). Keepalive explícito ping 20/20; RECV_TIMEOUT_S quitado.
- (2) max_queue = 64 por conexión (L80) y max_size = 1 MiB explícitos. (3) Apertura escalonada cada 0,75 s; backoff exponencial con jitter ×[0,5-1,5] (máx. 60 s) y 30→300 s ante InvalidStatus 429 (`_espera_reintento`, L378). El backoff se reinicia si la conexión vivió más de 60 s.
- Nits: `ver` se captura junto con `suscritos` antes del connect; `asyncio.wait(FIRST_COMPLETED)` para lector + auxiliares, propagando la excepción (L367); el cierre espera al flush en curso y loguea las filas perdidas si un flush falla; las fotos se leen con `_f()` y se saltan las entradas que no son dict; las fotos que llegan en LISTA se descartan, como antes del cambio.
- R3, 25 min en paralelo (20:39-21:04Z): la vieja tuvo 4 caídas (4 slow consumer), 4,38 M eventos, cobertura 0,888, hueco 34 s, CPU 135 s, RSS muestreado máx. 74 MB. La nueva: 0 caídas, 5,09 M eventos (+16 %), cobertura 1,000, hueco 20 s, CPU 183 s, RSS máx. 105 MB solo en el arranque (ráfaga de fotos) y después 34-45 MB (la vieja, 45-58 MB). maxrss del proceso: 99 frente a 102 MB.
## 7. Ronda 3 (arreglos mecánicos del review 2; 16 tests; sin repetir los 25 min porque max_size queda por encima del máximo medido)
- Un cierre distinto de 1000 sin excepción (keepalive 1011) cuenta como caída (ConnectionError → «Conexión perdida»). El final espera SIEMPRE al flush pendiente y suma sus filas (el flusher lo pone a None una vez contado). hueco_max se resetea en cada línea de estado (300 s). Se saltan los price_changes que no son dict. `_f` devuelve None si el valor no es finito. Cabeceras del parche en a/ y b/.
- Frames medidos 150 s con los 18 grupos: máximo 64,6 KB (fotos del libro, ETH#5min), media 618 B → max_size = 256 KiB (×4) y max_queue = 64. Peor caso teórico de colas: 18 × 64 × 256 KiB ≈ 288 MiB; el real es del orden de KB.
