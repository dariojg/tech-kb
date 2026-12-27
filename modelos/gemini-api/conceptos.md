# Conceptos de la API de Gemini

## 0. El escenario
Querés usar un modelo de Google desde tu propio programa, o desde n8n u opencode, con una clave de API y sin pagar de entrada (hay un nivel gratuito con límites, que cambia: consultá la página de precios). A diferencia de usar el chat en un navegador, acá **vos controlás la conversación desde código**: qué se envía, con qué instrucciones y qué se hace con la respuesta.

## 0.1 Cómo funciona por dentro
```text
tu programa ──HTTPS POST (clave + modelo + mensajes + herramientas)──► API de Gemini
tu programa ◄───────────── respuesta (texto y/o pedidos de herramienta) ──────┘
```
- Cada llamada es **independiente**: la API no recuerda nada. Si querés una conversación, tu programa reenvía los mensajes anteriores en cada llamada (el mismo principio que explica `../../fundamentos/contexto/`).
- Si el modelo decide usar una herramienta, la respuesta no trae texto sino un **pedido de llamada**; tu programa la ejecuta y envía el resultado en la llamada siguiente (el bucle de `../../fundamentos/tool-use/`).
- Hay dos caminos para llamar: la API propia de Gemini y una ruta **compatible con OpenAI**. La segunda permite reutilizar clientes y herramientas hechos para OpenAI cambiando solo la dirección base y la clave: es lo que usa el ejemplo.

## 0.2 Un recorrido típico
1. Obtenés una clave en el sitio de Google AI y la guardás en una variable de entorno.
2. Elegís un modelo (los nombres cambian: consultá la lista vigente).
3. Enviás un mensaje con el cliente compatible con OpenAI.
4. Agregás una herramienta y comprobás el bucle: pedido, ejecución, resultado.
5. Controlás el consumo contra los límites de tu plan.

## 1. Obtener acceso
Una clave de API se crea en Google AI Studio (https://aistudio.google.com/apikey). Las bibliotecas la leen de `GEMINI_API_KEY` o `GOOGLE_API_KEY` (si están las dos, gana `GOOGLE_API_KEY`). Una clave recién creada puede tardar cerca de un minuto en activarse: un 401 inmediato se resuelve esperando.

## 2. Dos formas de llamarla
**La API nativa.** La documentación actual está centrada en la *Interactions API*:
```bash
curl "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H 'Content-Type: application/json' \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Api-Revision: 2026-05-20" \
  -X POST \
  -d '{"model": "gemini-helium", "input": "Explica como funciona la IA en pocas palabras"}'
```
```python
from google import genai
client = genai.Client()           # lee la clave del entorno
interaction = client.interactions.create(model="gemini-helium", input="Como funciona la IA?")
print(interaction.output_text)
```
La respuesta es un objeto `Interaction` con `status`, `usage` y una lista de `steps`; el texto está en los pasos de tipo `model_output`.

**Cuidado con los tutoriales viejos.** Mucho material describe la forma anterior (`generateContent`, `candidates`, `parts`, `usageMetadata`). Las páginas actuales no la documentan: verificá cuál usa el SDK que instalaste.

**La ruta compatible con OpenAI.** Es la que usa `ejemplos/cliente-compatible-openai/`:
```python
client = OpenAI(api_key=os.environ["GEMINI_API_KEY"],
                base_url="https://generativelanguage.googleapis.com/v1beta/openai/")
client.chat.completions.create(model="gemini-helium", messages=[...])
```
Soporta chat, transmisión, llamado a funciones, entrada de imágenes, salida estructurada y embeddings; la documentación la describe como "en beta".

## 3. Por qué la ruta compatible importa en tu diseño
El mismo código sirve para Gemini, para `modelos/ollama/` (que ofrece `/v1/`) y para otros. Cambiar de proveedor es cambiar `base_url`, `api_key` y `model`. Es una forma concreta de la **portabilidad**: el plan B no requiere reescribir nada. Esto se vio en el ejemplo: el mismo cliente habló con un servidor que imitaba la ruta de Gemini.

## 4. Herramientas
Se declaran con nombre, descripción y esquema; el modelo devuelve un pedido de llamada con nombre y argumentos, y tu código la ejecuta y devuelve el resultado. Es el mismo ciclo que en `../claude-api/conceptos.md`. En la ruta compatible, el formato es el de OpenAI: `tools` con `type: "function"`, y la respuesta trae `tool_calls`. Probado: el cliente leyó `stock {'sku': 'silla'}` de un pedido de herramienta.

En la API nativa, la respuesta trae un paso `function_call` y el resultado se devuelve como un paso `function_result`; las declaraciones de herramientas **no se guardan** con la interacción, hay que reenviarlas en cada llamada.

## 5. Salida estructurada
En la API nativa, `response_format` va en el nivel superior del pedido:
```json
"response_format": { "type": "text", "mime_type": "application/json", "schema": { } }
```
y en Python se valida con Pydantic (`Receta.model_json_schema()` y `model_validate_json`).

## 6. El nivel gratuito y lo que cuesta
Existe un nivel gratuito. Tres cosas que hay que saber (verificalas en la página de precios y límites, porque cambian):
1. **Límites:** por proyecto, no por clave, medidos en peticiones por minuto, tokens por minuto y peticiones por día, con tablas por modelo. Algunos modelos no tienen nivel gratuito.
2. **Datos:** en la tabla de precios, el contenido enviado en el nivel gratuito figura como **usado para mejorar los productos de Google**; en el nivel de pago, no. **No envíes por el nivel gratuito datos de terceros ni confidenciales.**
3. Los proyectos adicionales pueden requerir verificación para usar el nivel gratuito.

## 7. Embeddings
Hay dos modelos de embeddings: uno multimodal (texto, imagen, video, audio, PDF) y uno solo de texto. Se pueden reducir las dimensiones con `output_dimensionality`. Es la base de `fundamentos/embeddings/` y de `fundamentos/rag/`.

## 8. Modelos
Los nombres cambian con rapidez y la documentación marca reenrutamientos y bajas. Consultá la página de modelos; usá los alias (`gemini-flash-latest`) con cuidado, porque cambian de modelo sin avisarte.

## Siguiente paso
`ejemplos/cliente-compatible-openai/`.
