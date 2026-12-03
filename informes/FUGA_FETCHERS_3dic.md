# FUGA screen `fetchers` (fetchers_fase0.py), 3-Dic: diagnóstico y arreglo
Brief: `informes/BRIEF_FUGA_FETCHERS_3dic.md`. Producción sin tocar: ningún reinicio, nada escrito en data/, sin commit. Patch listo: `informes/FUGA_FETCHERS_3dic.patch`.

## Culpable: memoria NATIVA del hilo `fetch_libro_book_ws` (umbral dinámico de mmap de glibc)
- Método: los 8 fetchers por separado, cada uno en su proceso (harness `/tmp/claude-0/s/371786268199/scratchpad/fuga/harness.py`: rutas a scratch, guarda que bloquea escrituras en prod, sin Telegram), midiendo rss+swap cada minuto y tracemalloc.
- Producción (pid 1788914, arrancó a las 17:29:46Z): de 91 a 412 MB a las 19:35Z, **+2,7 MB/min (~155 MB/h)**.
- Aislados, 17:41-17:56Z: **libro_book_ws +2,4/+3,3 MB/min**. Los otros 6 probados (chainlink, bybit, libro_ambos_lados, activity_ws, kalshi, binance_bookticker) se quedan planos (±1 MB en 10-15 min). polybolt no se probó aislado (no quise abrir una 2.ª conexión autenticada).
- El heap de Python NO es lo que crece. Con tracemalloc, comparando los minutos 7 y 19, el total sube <1 MB y son buffers en vuelo; rss+swap sube ~30 MB en ese mismo rato. Así que no hay un dict o set que crezca sin límite: el que retiene es glibc. Encaja con lo visto en prod (rss ~100 MB y swap de 1,7 GB: páginas libres que nadie vuelve a tocar).
- Prueba del mecanismo (libro_book_ws aislado, nice 10, 20-30 min):

| variante | MB/min |
|---|---|
| base | +1,8 / +2,6 |
| `MALLOC_ARENA_MAX=2` | +2,5 (no sirve) |
| malloc_trim cada 5 min | libera 23-32 MB por llamada; suelo +1,0 |
| malloc_trim cada 60 s | +1,0 |
| sin reconexión programada | +1,8 (la reconexión cada 90 s no es la causa) |
| jemalloc LD_PRELOAD | +0,7 |
| **`MALLOC_MMAP_THRESHOLD_=131072`** | **+0,33** (131 a 137 MB en 18 min) |

- Causa: glibc sube su umbral de mmap cada vez que libera un bloque grande mmapeado, hasta 32 MB. Los bloques grandes de este hilo son el `_ssl_buffer` de 256 KB que asyncio crea por cada conexión TLS y las fotos del libro de cientos de KB. Tras la primera liberación dejan de ir por mmap y se piden al heap de la arena del hilo, que se fragmenta y no devuelve memoria al SO. Fijar el umbral (mallopt `M_MMAP_THRESHOLD`, que además desactiva el ajuste dinámico) los manda siempre por mmap/munmap.

## Arreglo (solo `fetchers_fase0.py`; formato de CSV, columnas y latencia de WS sin tocar)
- `fetchers_fase0.py:45` añade `import ctypes`.
- `fetchers_fase0.py:135-172` (patch, hunk `@@ -131,8 +132,48`): `_fijar_umbral_mmap()` llama a `mallopt(-3, 128 KB)` y `_devolver_memoria()` a `malloc_trim(0)`. Las dos fallan en silencio.
- `main()` fija el umbral ANTES de arrancar los hilos y lo dice en `logs/fetchers_fase0.log` («umbral mmap fijo 128 KB: OK»).
- `fetchers_fase0.py:192`: `_devolver_memoria()` en el bucle supervisor de 60 s, como cinturón. ctypes suelta el GIL durante la llamada.
- No toca dinero ni ningún módulo importado por otras screens.

## Tests: `tests/test_fetchers_devolver_memoria.py` (nuevo, va en el patch)
- Extrae los helpers por AST, así que no importa los fetchers. Reproduce la fuga en un hilo: un bloque de 8 MB liberado y luego buffers de 200 KB intercalados con objetos pequeños que sobreviven.
- Sin el arreglo retiene **76,9 MB**; con umbral fijo **0,6 MB**; con malloc_trim <15 MB. Un tercer test comprueba que falla en silencio sin libc.
- Resultado: 3 passed con el fichero parcheado (copia en `/tmp/claude-0/s/371786268199/scratchpad/fuga/fix/`) y 3 failed con el `fetchers_fase0.py` actual. `py_compile` OK. `git apply --check` OK. Los fetchers no tenían tests previos.

## Riesgo
- Bajo. mallopt solo cambia cómo pide memoria glibc los bloques ≥128 KB: más syscalls mmap/munmap (un buffer TLS por conexión y las fotos grandes, unas pocas por segundo como mucho). No hay cambio de lógica.
- malloc_trim cada 60 s bloquea brevemente cada arena. Riesgo de jitter de ms en los WS: no medido en prod.
- Aplicarlo deja la screen STALE y el watchdog la reinicia una vez (aceptable según el brief). Se pierde el estado en memoria de los fetchers, igual que en los reinicios de hoy.
- **Sin verificar**: la combinación umbral fijo + trim (cada pieza se midió por separado) y el comportamiento en prod durante horas. Queda un residuo de +0,33 MB/min medido en 18 min (~20 MB/h): no sé si se estabiliza. Hay que mirarlo tras el despliegue.

## Cinturón de watchdog (solo propuesta, no implementado)
- En `pipeline_watchdog.py`, leer VmRSS+VmSwap del pid de `fetchers_fase0.py`. Si pasa de 1.200 MB durante 2 lecturas seguidas, reiniciar la screen antes de que se cuelgue, con latch de 6 h y aviso por Telegram con la cifra. Hoy solo reacciona al síntoma (polyactivity sin filas >70 s, a las 04:27Z y 17:23Z).
- `vigia_memoria_procesos` ya mide esa cifra.

## Hallazgo lateral (no arreglado)
- `fetch_libro_book_ws` hace unas 160 llamadas síncronas a gamma (`lt._get_token_ids`) dentro de su bucle asyncio en cada reconexión (cada 90 s), y se suscribe a todos los tokens de golpe.
- Hoy: 163 caídas, 310 menciones de 1013 «slow consumer» (normalmente 2 por caída). Los harness vieron además 1011 keepalive timeout.
- Siguiente paso, aparte y con su propio /code-review: caché de token ids por mercado + suscripción por trozos con `operation: subscribe/unsubscribe` (el patrón ya probado en `libro_estado_ws.py:2500-2546`).

## Comandos para aplicar (chief, tras /code-review medium)
```
cd /root/polymarket-research && git apply informes/FUGA_FETCHERS_3dic.patch
.venv/bin/python -m py_compile fetchers_fase0.py && .venv/bin/python -m pytest -q tests/test_fetchers_devolver_memoria.py
python3 verify_deploy.py            # fetchers saldrá STALE: el watchdog la reinicia (o: python3 verify_deploy.py --restart fetchers)
grep "umbral mmap" logs/fetchers_fase0.log | tail -1     # debe decir OK
grep fetchers_fase0 logs/vigia_memoria_procesos.log | awk 'NR%240==0' | tail   # comprobar después de 2-3 h: <30 MB/h
```
