# V2 en PRECIERRE (fase 1) — 2-Dic-2026 (rama `v2-precierre`, worktree `/root/polymarket-research-v2pre`)

Decisión de Javi tras el review 4 de la rama completa: la fase 1 lleva Protocol V2 SOLO al ejecutor de PRECIERRE/NAIVE
(`resolution_sniper_precierre_executor.py`, screen `precierre`). La rama `v2-ejecutores-main` se queda tal cual, como base de la fase 2.

## Ficheros que hay que copiar a main
- `clob_firma.py` (nuevo). Es la versión reducida a lo que necesita precierre: SDK, caché en memoria, adaptar/comprobar, cliente y aviso fail-loud.
- `mercado_version.py` (nuevo). Es la copia de B con el arreglo v1/positionIds y el lock; su sha256 empieza por `641d5ddf…` (el docstring dice «solo precierre, fase 1»). `parches_b/mercado_version_2dic.patch` es el diff desde la copia de B y aplica limpio; es para B, no se copia a main.
- `vendor_sdk122/` (nuevo). Es py_clob_client_v2 1.2.2, con 41 ficheros verificados por `SDK_HASHES.json`.
- `resolution_sniper_precierre_executor.py` (modificado).
- `tests/test_clob_firma_precierre.py` y `tests/clob_firma_vector.py` (nuevos).
- `CLAUDE.md`, con estos dos cambios:
  - se añade media línea a la trampa «Protocol V2 por MERCADO»;
  - se quita «(está siempre cargada)» para seguir por debajo de 100k caracteres: main ya estaba en 99.980 y queda en 99.994.

No se tocan `live_trade.py`, `live_balance.py`, `shadow_resolve.py`, sports, el resto de ejecutores ni las herramientas. Tampoco `.gitignore`: el latch va a `logs/`, que ya está ignorado.

## Cómo funciona
1. **Cliente local.** `_crear_cliente_clob()` reproduce el flujo de `live_trade._get_clob_client`: mismas credenciales de `.env`, `signature_type=3`, el funder es la deposit wallet y aplica el mismo `lt._parchear_redondeo_clob()`. La diferencia es que crea el cliente con `clob_firma.crear_cliente`, que usa el SDK 1.2.2 vendorizado. De `live_trade`, precierre solo sigue usando funciones que no firman: config, CLV, libro público, `_verificar_fill_real`, que llama a `get_trades`, `_registrar_trade` y Telegram.
2. **Calentamiento.** En `_calentar(cid)` se mantiene `get_clob_market_info(cid)` y se reutiliza su respuesta: `clob_firma.preparar(token_yes, cm)` hace un solo GET a gamma (`/markets?clob_token_ids=`). Comprueba la versión, `positionIds` y `negRisk`, y la contrasta con `cm` (`v`, conditionId y los dos tokens). Si todo cuadra, guarda los dos tokens en la caché en memoria del proceso.
   - **Comprobación de la firma UNA vez por mercado** (review fase 1): `preparar` firma una orden FICTICIA, que nunca se envía, y recalcula su firma con el exchange y el dominio de la versión del mercado. Solo si coincide se guarda el mercado en la caché.
   - **Causa registrada.** Si algo falla, `preparar` lanza `ErrVersion` con la causa real (`gamma_fallo:HTTPError:429`, `clob_v…difiere`, `firma_ficticia_fallo…`, `fuera_de_plazo…`). La causa sale en el log «mercados calentados x/y» y se guarda por activo.
   - El mercado cuenta como no calentado y lo recoge la 2.ª pasada. El presupuesto de espera (`CALENTAR_FIRMA_MAX_S=1,5 s`) no cambia. **El reintento del 02-Oct (y `CALENTAR_REINTENTO_S`) se elimina**: lo sustituye la 2.ª pasada, que va con requests (no con la conexión HTTP/2 del SDK donde nacían las tandas Errno 11) y conserva el desfase por marco.
   - **Plazo.** `limite = T-45 − CALENTAR_MARGEN_FIN_S`.
     - Los GET con requests usan timeout por fase `(min(2 s, t), t)` con `t = min(2,5 s, limite − ahora)`: requests acota cada fase (la lectura por paquete), no el total; lo estricto es que la caché no se escribe pasado el límite.
     - Si falta `cm` (GET CLOB del calentamiento fallido, mercado sin `condition_id`), `preparar` pide `/clob-markets` con requests y el mismo timeout acotado, sin el httpx del SDK (5 s por fase, no acotable), y carga la respuesta en la caché de mercado del cliente (`cargar_market_info`, lo mismo que hace `get_clob_market_info`): la firma no hace otro GET.
     - La caché no se escribe si ya ha pasado el límite. Un mercado sin `endDate` no se cachea (`gamma_sin_enddate`, visible en causas y latch).
   - **El GET CLOB y el paso de versión se cuentan aparte** (review de confirmación). El log da `versión de firma x/y`, el tiempo máximo del paso de versión y las causas.
   - **Segunda pasada acotada.** Al acabar la primera pasada, los mercados que siguen sin versión se vuelven a preparar en el pool. Nadie espera esa segunda pasada y tiene el mismo `limite`, así que nunca entra en la ruta de T-45. Reutiliza el `/clob-markets` del calentamiento, de modo que solo pide gamma. Incluye los mercados sin `condition_id` y los que no tienen `/clob-markets` (este se pide con requests y timeout ≤ límite − ahora). Una sola regla, sin carreras: cada tarea (calentar o 2.ª pasada) reserva su mercado en un set «en curso» por ventana (con lock) y lo libera en su `finally`; al liberarlo, y en el bucle tras la 1.ª pasada, todo mercado sin versión, no rechazado, no «en curso» y con causa de red/plazo (`gamma_fallo`, `clob_markets_fallo`, `fuera_de_plazo` o sin causa) se encola a la 2.ª pasada mientras quede plazo. El intento k no arranca antes de encolado + k·0,3 s + desfase del marco, con un máximo de `VERSION_INTENTOS_TARDE`=3 por mercado y ventana. Las causas deterministas (esquema, `gamma_sin_enddate`, versión, firma ficticia) no se reintentan y quedan para el aviso. Los mercados, `cm`, causas, rechazados y contadores de la ventana se capturan en local y se pasan a cada tarea: una rezagada nunca lee ni escribe la ventana siguiente. Al empezar la ventana siguiente se registran los intentos y los mercados recuperados por la 2.ª pasada.
   - **Aviso de fallo masivo.** Al empezar cada ventana se revisa la anterior, ya con su segunda pasada. Si faltó la versión en la mayoría de sus mercados, o si faltó en alguno durante 3 ventanas seguidas, se manda Telegram con latch. La clave del latch es marco + clases de error (primer token del mensaje: `gamma_fallo`, `clob_markets_fallo`, `fuera_de_plazo`…), sin ids de mercado.
   - **Todos los avisos van en segundo plano** (`clob_firma.avisar`): un hilo propio, en serie. El llamador vuelve al instante, así que el worker de envío no espera ni al flock ni a Telegram, y `t_post_ms` no incluye Telegram. El latch solo se escribe si Telegram confirma el envío; si falla, el siguiente aviso lo reintenta.
   - Los fallos no se guardan en caché. Se podan de la caché los tokens de mercados cerrados hace más de 1 h.
   - **REGLA: sin versión de firma, ese mercado no se opera.** Es fail-closed. En main se firmaba en frío; aquí no.
   - Medido en real, solo lectura, el 2-Dic con BTC 5m v2: `/clob-markets` tardó 65 ms, y gamma más la verificación y la firma ficticia 55 ms (re-medido tras el review). Una firma real en T-45, que no se envió, tardó 4,9 ms.
3. **Firma (T-45 y NAIVE T+0).** `ClienteFirmaPorMercado.create_market_order` lee **solo la caché**, nunca la red:
   - **mercado v2**: pasa el token como `position_id`, contra ExchangeV3 con dominio «3»;
   - **mercado v1**: pasa `token_id` con versión 2 forzada, igual que firma hoy el 1.0.1;
   - **sin entrada en caché**: lanza `ErrVersion("version_no_en_cache")`, que se registra como `gate_motivo=error_firma:…` y no se envía nada.

   En T-45 la firma no se vuelve a comprobar: ya se comprobó en el calentamiento. `t_firma_ms` medido con 100 firmas en caliente y red stub, p50:
   - main (1.0.1): 3,4 ms;
   - fase 1 antes del review: 7,2-7,4 ms;
   - ahora: 3,5 ms en v1 y 3,6-3,9 ms en v2.

   Tras un POST, el cliente no hace el `GET /version` extra del SDK cuando la respuesta es `order_version_mismatch`: la versión la fija clob_firma por mercado; la orden queda rechazada y el ejecutor la loguea como cualquier error. El 1.0.1 de hoy sí hace ese GET (medido en el test de paridad).
4. **400 de firma.** Si `post_order` devuelve un 400 con `POLY_1271`/`signature`:
   - el mercado se **expulsa** de la caché (fail-closed: nada más se firma con esa versión);
   - se manda Telegram en segundo plano, con latch por **marco + versión + clase de error**;
   - su causa queda como `firma_rechazada:<clase>` y el mercado se marca como rechazado en esa ventana: no se re-prepara ni se re-cachea hasta la ventana siguiente.
5. **SDK.**
   - `instalar_temprano` se llama en `main()`.
   - `clob_firma.instalar_sdk()` se repite como reintento idempotente antes de cada import perezoso del SDK: en la firma de descarte del calentamiento (sobre el primer mercado que SÍ tiene versión; si ninguno, se salta sin aviso) y al principio de `_firmar_enviar_registrar`. Si el SDK ya está instalado, es solo una comprobación en memoria.
   - Si el 1.0.1 ya está cargado, o el vendor está alterado o falta, se lanza `ErrSDK`. Se trata como fail-loud: `avisar_estructural` envía Telegram una vez por causa, con latch en `logs/clob_firma_avisos_latch.json`, flock y re-aviso cada 24 h, y el resultado es `gate_motivo=error_sdk_firma:…`, sin firmar.
   - Si `instalar_temprano` falla y el 1.0.1 no estaba cargado, se instala un buscador (`_Bloqueo101`) que, solo en este proceso, impide importar el 1.0.1 de site-packages. Así el reintento puede instalar el vendorizado, y el buscador se retira al instalarlo.
   - Importar `clob_firma` no tiene efectos secundarios.

## Pase de casos límite
1. **Dinero que no cuadra o firma de otro contrato.** Con una versión incoherente no se firma. Un mercado cuya firma ficticia no corresponde a su exchange/dominio no entra en la caché, así que no se opera.
2. **API que falla a medias.**
   - Si gamma o CLOB fallan, el mercado queda no calentado y no se firma.
   - Un 400 de firma al enviar dispara un aviso con latch y deja el mercado fuera hasta la ventana siguiente.
   - Un fallo masivo dispara un aviso con latch.
   - Lo que pasa después de enviar no cambia: `_verificar_fill_real`, fantasma → ERROR.
3. **Doble ejecución.** No cambia: siguen `_mercados_enviados` y la marca en disco.
4. **Datos viejos o faltantes.** No hay TTL porque la versión de un mercado no cambia. Lo que falta, falla cerrado y sin red.
5. **Límites del exchange.** Igual que hoy: el redondeo es el parche de `live_trade`, aplicado sobre el SDK vendorizado, y en v1 sale idéntico byte a byte.
6. **Reinicio a mitad.** La caché vive en memoria y el siguiente calentamiento la rehace, con un coste de +1 GET por mercado y ventana.

## Rutas que cambian respecto a main
- **Screen `precierre`** (PRECIERRE + NAIVE camino rápido) es la única ruta con cambio de comportamiento:
  - firma con el SDK 1.2.2 por mercado;
  - el calentamiento hace +1 GET a gamma por mercado;
  - sin versión, no se firma;
  - avisa por Telegram si falla el SDK.
- **Screen `curvacierre`** (`resolution_sniper_precierre_curva_cierre_fase0.py`) importa de precierre solo `_profundidad_correcta`. No carga el SDK (comprobado) y su comportamiento no cambia. Como su cadena de imports cambia, el watchdog la verá STALE y la reiniciará una vez.
- **Otros que importan o citan precierre** (`resolution_sniper_naive_executor_dryrun`, `saltos_chainlink_fase0`, vigías): solo leen sus CSV o copian lógica, así que no hay cambio.
- **`live_trade`, ejeclive, walletmirror, sports, `live_balance`, `shadow_resolve`**: no se tocan. Siguen con el 1.0.1, lo que implica `400 invalid POLY_1271` en mercados v2; eso es la fase 2.

## Tests
Se ejecutan con `/root/polymarket-research/.venv/bin/python -m pytest tests/test_clob_firma_precierre.py -q -p no:cacheprovider`: **40 passed (17 s)**. Cubren:
- firma V1 idéntica a la del 1.0.1, tanto limit como market, también con neg-risk y con el parche de redondeo;
- firma V2 igual a la del SDK 1.2.2, con el hash EIP-712 fijo y ExchangeV3 con dominio «3»;
- **T-45 sin red**: después de calentar, la red de clob_firma **y la del SDK** lanzan excepción, y aun así se firma con 0 llamadas;
- sin calentar, se veta sin tocar la red;
- **la ruta caliente no repite la comprobación**: 5 firmas dan 1 sola comprobación, la del calentamiento;
- `comprobar_firmada` rechaza otro exchange u otro dominio;
- `preparar`:
  - reutiliza `/clob-markets` y comprueba la firma una vez por mercado;
  - 8 casos fail-closed que lanzan ErrVersion **con su causa**, sin guardar los fallos;
  - sin `cm`, pide `/clob-markets` con requests (timeout ≤ límite) y lo carga en el cliente sin GET; con el GET CLOB del calentamiento fallido, la 2.ª pasada resuelve con 2 s de plazo;
  - una tarea rezagada no escribe en la ventana siguiente;
  - respeta el límite: timeout ≤ límite y no escribe la caché fuera de plazo;
  - poda los mercados cerrados;
- v1 fuerza la versión 2 y aplica los vetos del llamador;
- **400 de firma**: el mercado se expulsa de la caché, la clave del latch no lleva ids y no se re-cachea en esa ventana;
- **avisos**:
  - el latch no se escribe si Telegram falla;
  - con Telegram bloqueado 2 s, la ruta de envío (400 de firma + ErrSDK) vuelve en menos de 5 ms;
  - una fixture impide que ningún test mande un Telegram real;
- un ErrSDK antes de firmar no firma y avisa;
- reintento de instalación;
- **con el arranque fallido, el 1.0.1 queda bloqueado y el reintento instala el vendorizado**;
- con el 1.0.1 ya cargado, se lanza `ErrSDKOtroCargado` y se avisa por Telegram una sola vez;
- importar precierre no carga el SDK;
- el cliente local es el de clob_firma;
- calentamiento:
  - los mercados quedan en caché;
  - con gamma lenta respeta el presupuesto;
  - **la segunda pasada prepara los mercados que fallaron y los que no tienen `condition_id`**;
- **aviso de fallo masivo**: se dispara con la mayoría de mercados sin versión y con 3 ventanas seguidas;
- **paridad 1.0.1 frente a 1.2.2** en lo que precierre usa sin firmar:
  - `_verificar_fill_real` (`get_trades`/`TradeParams`) devuelve el mismo trade con los mismos GET y parámetros, nunca `None`;
  - el parche de redondeo `get_market_order_amounts` da lo mismo en 64 casos;
  - ante un mismatch, `post_order` no hace el GET `/version` (el 1.0.1 sí).

En el repo no hay otros tests que toquen precierre (lo he comprobado con grep en `tests/`). `py_compile` pasa en precierre y en `resolution_sniper_precierre_curva_cierre_fase0.py`.

## Despliegue (chief)
- Copiar los ficheros listados arriba a main de una vez, fuera de la franja 06-09Z y sin trades OPEN de precierre.
- El watchdog reiniciará `precierre`, que ya arranca con `choom -n -500`, y `curvacierre`. Después, ejecutar `python3 verify_deploy.py`.
- En `logs/resolution_sniper_precierre_executor.log` no debe aparecer `[clob_firma] AVISO`. Si aparece `version_firma_no_verificable` en «mercados calentados x/y» de forma sostenida, hay que revisarlo.

## Prueba real mínima (ya aprobada por Javi para después de un review limpio)
Objetivo: comprobar con dinero real que la firma V2 la acepta el CLOB, sin que haya relleno posible.
- **Orden.** BTC 5m v2 vivo: GTC **post-only** de 5 acciones a 0,01 (≈0,05 $), firmada con `_crear_cliente_clob()` después de `preparar(tok, get_clob_market_info(cid))`. A continuación, cancelar por `orderID`.
- **Criterio de éxito.**
  - El POST devuelve un `orderID` y no `400 invalid POLY_1271`.
  - Ese `orderID` coincide con `MV.hash_orden(signed, info)`.
  - La cancelación devuelve «canceled».
  - `get_order` y `get_trades` confirman que no hubo relleno.
- **Repetición en v1.** Si hay un mercado v1 vivo, se repite allí con el mismo criterio. Es opcional.
- **Seguridad.** Precio 0,01 con post-only, de modo que nunca cruza el libro. Hay que respetar el mínimo de 5 acciones del exchange y cancelar siempre, aunque falle la verificación.
- **Script.** Hay que escribirlo en dev y no forma parte de esta rama.
