# Conceptos de la API de Claude

## 1. El problema que resuelve
Claude Code y los chats usan Claude por vos, con su propia interfaz. Pero a veces querés llamar al modelo **desde tu propio programa**: que un script clasifique 300 correos, que n8n resuma un documento, que una herramienta tuya use un modelo como una pieza más.

Para eso está la API: tu programa envía mensajes por HTTP y recibe la respuesta. Se paga **por uso** (por tokens), separado de cualquier suscripción de chat. Eso cambia la lógica: la API es la forma de usar un modelo **dentro de un sistema**, y su costo crece con el volumen, así que hay que estimarlo (sección 11).

## 2. Cómo funciona por dentro: una llamada sin memoria
Cada pedido a `POST /v1/messages` es independiente: el servidor **no recuerda nada** de llamadas anteriores (ver *Contexto*). Si querés una conversación, enviás **la conversación entera** cada vez.

```text
llamada 1:  [usuario: "Me llamo Ana"]                         → "Hola, Ana"
llamada 2:  [usuario: "Me llamo Ana", asistente: "Hola, Ana",
             usuario: "¿Cómo me llamo?"]                      → "Te llamás Ana"
```
Si en la llamada 2 no reenviás lo anterior, el modelo no sabe quién sos. Esto explica el costo creciente de las conversaciones largas: cada turno reenvía y vuelve a procesar todo lo previo (de ahí la utilidad de la caché, sección 6).

```bash
curl https://api.anthropic.com/v1/messages \
  -H "content-type: application/json" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -d '{
    "model": "claude-haiku-5-5",
    "max_tokens": 1024,
    "messages": [{"role": "user", "content": "Deci hola en una palabra."}]
  }'
```
Campos principales:
- `model`: cuál usar.
- `max_tokens`: tope de la respuesta (obligatorio). Si el modelo llega al tope, la respuesta se corta.
- `messages`: lista de turnos con `role` (`user` o `assistant`) y `content`.
- `system`: instrucciones generales, aparte de los mensajes.
- `tools`: herramientas que el modelo puede pedir usar.

## 3. La respuesta
```json
{
  "id": "msg_...",
  "role": "assistant",
  "content": [{"type": "text", "text": "Hola."}],
  "stop_reason": "end_turn",
  "usage": {"input_tokens": 12, "output_tokens": 3,
            "cache_creation_input_tokens": 0, "cache_read_input_tokens": 0}
}
```
- `content` es una **lista de bloques**, no un texto: puede traer texto, pedidos de herramienta y otros tipos. Tu código debe recorrerla.
- `stop_reason` dice **por qué paró**: `end_turn` (terminó), `max_tokens` (se cortó, quizá incompleta), `tool_use` (pide que ejecutes una herramienta), entre otros. **Es lo que tu código mira para decidir qué hacer a continuación.**
- `usage` es lo que se factura: tokens de entrada y de salida, más los de caché.

## 4. Autenticación y versión
La clave va en una cabecera; la documentación lista `x-api-key` (la clásica) y `Authorization: Bearer`. En la prueba, el SDK 2.25.0 envió `Authorization: Bearer` y `anthropic-version: 2026-10-21`. La cabecera `anthropic-version` fija el comportamiento de la API, para que cambios futuros no rompan tu código.

La clave se lee de la variable de entorno `ANTHROPIC_API_KEY`: **nunca** va escrita en el código ni en el repositorio. Una clave filtrada permite a otra persona gastar tu dinero.

## 5. Herramientas: el bucle
La API **no ejecuta** tus herramientas: le pide a tu programa que las ejecute. Es el ciclo de *Uso de herramientas (tool use)*:

```text
tu programa ──mensaje + definición de herramientas──► modelo
modelo ──stop_reason: tool_use + bloque tool_use {nombre, argumentos}──► tu programa
tu programa ejecuta la función real
tu programa ──turno anterior + bloque tool_result {resultado}──► modelo
modelo ──respuesta final (end_turn)──► tu programa
```
Definición de una herramienta:
```json
{ "name": "stock",
  "description": "Devuelve las unidades disponibles de un producto por su codigo.",
  "input_schema": { "type": "object",
    "properties": {"sku": {"type": "string"}}, "required": ["sku"] } }
```
Como en MCP, **el modelo decide leyendo la descripción**: es el texto de la herramienta lo que determina si la usa bien.

Reglas que el ejemplo respeta:
1. Devolver el turno del asistente **tal cual** (su `content` completo), porque el siguiente pedido necesita verlo.
2. Responder **cada** `tool_use` con un `tool_result` que repita su `tool_use_id`, para que el modelo sepa a qué pedido corresponde cada resultado.
3. Marcar `is_error: true` si la herramienta falló: el modelo ve el error y puede corregirse.
4. **Limitar las vueltas**: un bucle sin tope es un riesgo de costo.

Probado contra un servidor simulado: vuelta 1 con `stop_reason=tool_use`, se ejecutó `stock`, vuelta 2 con `end_turn` y la respuesta "Hay 12 sillas."

Las herramientas de servidor (como la búsqueda web) las ejecuta Anthropic y no requieren este bucle.

## 6. Caché de prompts
Si repetís un prefijo largo (instrucciones, documentos), podés marcarlo para no pagar su procesamiento completo en cada llamada:
```json
{ "cache_control": {"type": "ephemeral"} }
```
Cómo pensarlo: la primera llamada procesa el prefijo y lo guarda; las siguientes, si el prefijo es **idéntico**, lo reutilizan a menor costo.
- Vida por defecto: 5 minutos (se renueva al usarla); se puede pedir 1 hora.
- Orden del prefijo: herramientas, luego `system`, luego mensajes. Un cambio en cualquier parte del prefijo invalida lo que viene después.
- Hay un **mínimo de longitud** según el modelo (entre 512 y 4096 tokens, según la documentación consultada). Por debajo, no se guarda nada **y no hay error**: comprobá `cache_read_input_tokens` en `usage` para saber si funcionó.

Cuándo vale la pena: un asistente con instrucciones largas y muchas consultas seguidas, o un documento grande sobre el que hacés varias preguntas.

## 7. Contar tokens antes de enviar
`POST /v1/messages/count_tokens` con el mismo cuerpo devuelve `{"input_tokens": 14}`. Es una estimación, tiene límites propios y no usa caché. Sirve para estimar el costo antes de gastar. Los modelos nuevos usan un tokenizador que genera más tokens para el mismo texto, así que **recontá al cambiar de modelo** (ver *Tokens y tokenización*).

## 8. Salidas estructuradas
Con `output_config.format` de tipo `json_schema`, el modelo devuelve un JSON que cumple tu esquema, dentro de un bloque de texto. Es lo que hace confiable usar un modelo como un paso de un flujo: en lugar de interpretar prosa, leés campos (`{"categoria": "queja"}`).

## 9. Elegir modelo
La documentación orienta así: los modelos más grandes para razonamiento y trabajo de agentes largos; el intermedio para equilibrio; el más chico (`haiku`) para tareas de alto volumen y baja latencia como clasificar, extraer o enrutar. Los identificadores cambian con cada generación: consultá la página de modelos.

Para tu sistema, la decisión es una **matriz** entre calidad necesaria y costo por tarea, y se puede decidir **tarea por tarea**: el modelo chico para clasificar los 300 correos, el grande solo para redactar las respuestas difíciles.

## 10. Errores y límites
Los errores devuelven `{"type":"error","error":{"type":"...","message":"..."}}`. Los más comunes: `invalid_request_error` (400, el pedido está mal armado), `rate_limit_error` (429, demasiados pedidos) y sobrecarga (529). Ante un 429, esperá lo que indica la cabecera `retry-after`. Las cabeceras `anthropic-ratelimit-*` informan lo que te queda de peticiones y tokens. Un programa robusto reintenta con espera creciente, y no reintenta infinitamente.

## 11. Costo
Se paga por tokens de entrada y de salida (y distinto por los de caché). Los precios están en la página de precios y cambian: consultalos ahí. Tres palancas para bajar el costo: un modelo más chico, caché de prompts y contexto más corto. Un ejemplo de razonamiento: un flujo que procesa 300 correos con 1000 tokens cada uno consume 300.000 tokens de entrada por corrida; multiplicalo por la frecuencia y por el precio del modelo elegido **antes** de ponerlo a correr solo.

## 12. API o suscripción
La suscripción de un chat o de Claude Code es para **usar** el producto con tu cuenta. La API es para **construir** con el modelo y se cobra aparte, por uso. Un flujo automatizado que llama al modelo con frecuencia suele ser un caso de API; verificá las condiciones vigentes de cada plan antes de automatizar el uso de una suscripción.

## Siguiente paso
Corré `ejemplos/bucle-de-herramientas/` y hacé `practica.md`.

## Ver también
- [Contexto](../../fundamentos/contexto/README.md)
- [Uso de herramientas (tool use)](../../fundamentos/tool-use/README.md)
- [Tokens y tokenización](../../fundamentos/tokens/README.md)
