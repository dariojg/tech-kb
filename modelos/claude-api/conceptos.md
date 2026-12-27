# Conceptos de la API de Claude

## 0. El escenario
Claude Code usa Claude por vos, con su propia interfaz. Pero a veces querés llamar al modelo **desde tu propio programa o flujo**: que un script clasifique 300 correos, que n8n resuma un documento, que tu herramienta use un modelo como una pieza más. Para eso está la API: enviás mensajes por HTTP y recibís la respuesta. Se paga por uso, por separado de cualquier suscripción de chat.

Decisión de diseño que importa en esta materia: la API es la forma de usar un modelo **dentro de un sistema**, y su costo crece con el volumen. Por eso se estima con cuidado (ver sección 10).

## 0.1 Cómo funciona por dentro
```text
tu programa ──POST /v1/messages (modelo + mensajes + herramientas + clave)──► API
tu programa ◄────────── respuesta: bloques de contenido + motivo de parada + tokens usados ──┘
```
La API **no recuerda nada** entre llamadas: en cada una enviás toda la conversación. Si el modelo quiere usar una herramienta, la respuesta termina con el motivo `tool_use`; tu programa ejecuta la herramienta y envía el resultado en una nueva llamada, y así hasta que el modelo responde con texto. Ese ciclo es el **bucle de herramientas** (ver `ejemplos/bucle-de-herramientas/`, y la teoría en `../../fundamentos/tool-use/`).

## 0.2 Un recorrido típico
1. Creás una clave y la guardás en una variable de entorno.
2. Enviás un mensaje simple y leés el texto y el conteo de tokens.
3. Agregás una herramienta y escribís el bucle: pedido → ejecución → resultado → respuesta final ("Hay 12 sillas.").
4. Medís cuántos tokens consume y calculás el costo.
5. Aplicás caché de prompts si repetís un bloque grande.

## 1. Una llamada sin memoria
Cada pedido a `POST /v1/messages` es independiente: el servidor **no recuerda** nada (ver `fundamentos/contexto/`). Vos mandás la conversación entera cada vez.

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
- `max_tokens`: tope de la respuesta (obligatorio).
- `messages`: lista de turnos con `role` (`user` o `assistant`) y `content`.
- `system`: instrucciones generales, aparte de los mensajes.
- `tools`: herramientas que el modelo puede pedir usar.

## 2. La respuesta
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
- `content` es una **lista de bloques**: texto, pedidos de herramienta y otros.
- `stop_reason` dice **por qué paró**: `end_turn` (terminó), `max_tokens` (se cortó), `tool_use` (pide una herramienta), entre otros. Es lo que tu código mira para decidir qué hacer.
- `usage` es lo que se factura: entrada y salida, más los tokens de caché.

## 3. Autenticación y versión
La clave va en una cabecera; la documentación lista `x-api-key` (la clásica) y `Authorization: Bearer`. En la prueba, el SDK 2.25.0 envió `Authorization: Bearer` y `anthropic-version: 2026-10-21`. Una cabecera `anthropic-version` fija el comportamiento de la API. La clave se lee de `ANTHROPIC_API_KEY`: **nunca** va en el código.

## 4. Herramientas: el bucle
La API **no ejecuta** tus herramientas: pide que las ejecutes vos. Es el ciclo de `fundamentos/tool-use/`:

```text
tú ──mensaje + definición de herramientas──► modelo
modelo ──stop_reason: tool_use + bloque tool_use──► tú
tú ejecutás la función
tú ──turno anterior + bloque tool_result──► modelo
modelo ──respuesta final (end_turn)──► tú
```
Definición de una herramienta:
```json
{ "name": "stock",
  "description": "Devuelve las unidades disponibles de un producto por su codigo.",
  "input_schema": { "type": "object",
    "properties": {"sku": {"type": "string"}}, "required": ["sku"] } }
```
Reglas que el ejemplo respeta:
1. Devolver el turno del asistente **tal cual** (su `content` completo).
2. Responder **cada** `tool_use` con un `tool_result` que repita su `tool_use_id`.
3. Marcar `is_error: true` si la herramienta falló, para que el modelo pueda corregirse.
4. **Limitar las vueltas**: un bucle sin tope es un riesgo de costo.

Probado contra un servidor simulado: vuelta 1 con `stop_reason=tool_use`, se ejecutó `stock`, vuelta 2 con `end_turn` y la respuesta "Hay 12 sillas."

Las herramientas de servidor (como búsqueda web) las ejecuta Anthropic y no requieren este bucle.

## 5. Caché de prompts
Si repetís un prefijo largo (instrucciones, documentos), podés marcarlo para no pagar su procesamiento completo cada vez:
```json
{ "cache_control": {"type": "ephemeral"} }
```
- Vida por defecto: 5 minutos (se renueva al usarla); se puede pedir 1 hora.
- Orden del prefijo: herramientas, luego `system`, luego mensajes.
- Hay un **mínimo de longitud** según el modelo (512 a 4096 tokens en la documentación consultada). Por debajo, no se guarda nada **y no hay error**: comprobá `cache_read_input_tokens` en `usage`.

## 6. Contar tokens antes de enviar
`POST /v1/messages/count_tokens` con el mismo cuerpo devuelve `{"input_tokens": 14}`. Es una estimación, tiene límites propios y no usa caché. Los modelos nuevos usan un tokenizador que genera más tokens para el mismo texto, así que **recontá al cambiar de modelo** (ver `fundamentos/tokens/`).

## 7. Salidas estructuradas
Con `output_config.format` de tipo `json_schema` el modelo devuelve un JSON que cumple tu esquema, dentro de un bloque de texto. Es lo que hace confiable usar un modelo como un paso de un flujo.

## 8. Elegir modelo
La documentación orienta así: modelos más grandes para razonamiento y trabajo de agentes largos; el intermedio para equilibrio; el más chico (`haiku`) para tareas de alto volumen y baja latencia como clasificar, extraer o enrutar. Los identificadores cambian con cada generación: consultá la página de modelos. Para tu sistema, la decisión es una **matriz**: calidad necesaria contra costo por tarea.

## 9. Errores y límites
Los errores devuelven `{"type":"error","error":{"type":"...","message":"..."}}`. Los más comunes: `invalid_request_error` (400), `rate_limit_error` (429) y sobrecarga (529). Ante un 429, esperá lo que indica la cabecera `retry-after`. Las cabeceras `anthropic-ratelimit-*` informan lo que te queda de peticiones y tokens.

## 10. Costo
Se paga por tokens de entrada y de salida (y distinto por los de caché). Los precios están en la página de precios; cambian. Tres palancas: un modelo más chico, caché de prompts y contexto más corto.

## Siguiente paso
`ejemplos/bucle-de-herramientas/`.
