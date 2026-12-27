# Conceptos de Ollama

## 1. El problema que resuelve
Querés usar un modelo de lenguaje, pero:
- no querés pagar por cada llamada (un flujo que clasifica 500 correos al día suma);
- el texto es confidencial y no puede salir de tu máquina;
- necesitás que funcione sin internet;
- o querés un modelo **barato y rápido para tareas simples** dentro de un flujo, y reservar el modelo caro para lo difícil.

Ollama es un programa que **descarga modelos abiertos y los corre en tu computadora**, y los ofrece a otros programas (n8n, opencode, tus scripts) a través de una API local. Es la versión local de "llamar a un modelo".

La contracara es honesta: **el modelo es tan bueno como tu máquina permita**. Un modelo chico corre bien en una notebook común, pero razona peor que uno grande en la nube. Ollama no hace al modelo más inteligente: lo hace tuyo, privado y gratuito de usar.

## 2. Cómo funciona por dentro: dos procesos
Ollama tiene un **servidor** que carga modelos en memoria y atiende pedidos, y un **cliente** (la línea de comandos `ollama`, o cualquier programa) que le habla. Por defecto el servidor escucha solo en `127.0.0.1:11434`, es decir, solo tu máquina.

```text
ollama pull modelo ──► descarga los pesos a tu disco (una vez)

tu script / n8n / ollama run ──HTTP──► servidor Ollama (siempre prendido)
                                           │ ① si el modelo no está en memoria, lo carga (tarda)
                                           │ ② genera la respuesta token a token
                                           ▼ ③ la devuelve; el modelo queda cargado un rato
```
Tres consecuencias prácticas:
- **El primer pedido es lento** (carga el modelo en RAM o en la placa de video); los siguientes, rápidos.
- **La API es la misma** sin importar el modelo: cambiar de modelo es cambiar una palabra en el pedido.
- En Linux, el instalador oficial lo deja como servicio de systemd: arranca solo.

## 3. Modelos: nombre, etiqueta y tamaño
Un modelo se identifica como `nombre:etiqueta`, por ejemplo `llama3.2:latest`. La etiqueta suele indicar tamaño o variante. `ollama pull` lo descarga y `ollama ls` lista los que tenés, con su tamaño en disco. `GET /api/tags` devuelve lo mismo por HTTP, incluyendo `parameter_size` y `quantization_level`.

**Parámetros:** el "tamaño" del modelo, en miles de millones (7B, 8B, 70B). Más parámetros, en general, más capacidad y más memoria necesaria.

**Cuantización:** guardar los pesos con menos precisión numérica para que el modelo ocupe menos memoria. Un modelo cuantizado ocupa menos y es algo menos preciso. Es lo que permite correr un modelo de varios miles de millones de parámetros en una notebook. Qué nivel conviene depende de tu memoria disponible.

**Regla de decisión:** el mejor modelo es **el más chico que resuelva tu tarea**. Para clasificar o extraer datos con un formato fijo, un modelo chico suele alcanzar; para razonamiento abierto, no.

## 4. Dos formas de hablarle

**`/api/generate`:** un prompt suelto, una respuesta.

**`/api/chat`:** una lista de mensajes con roles (`system`, `user`, `assistant`, `tool`). Es el que se usa casi siempre, porque refleja cómo funciona una conversación (ver el tema *Contexto*).

```bash
curl http://localhost:11434/api/chat -d '{
  "model": "llama3.2",
  "messages": [{"role": "user", "content": "Por que el cielo es azul?"}],
  "stream": false
}'
```

### Streaming
Por defecto `stream` es `true`: la respuesta llega en muchas líneas JSON, una por fragmento, cada una con un campo `done`. Es lo que permite mostrar el texto mientras se genera. Con `"stream": false` llega un solo objeto. Para scripts y flujos, `false` es más simple.

### Opciones de muestreo
Van en `options`: `temperature`, `top_k`, `top_p`, `seed`, `num_predict`, `num_ctx`. Son las perillas de *Muestreo*:
```json
{ "options": { "temperature": 0, "seed": 42 } }
```
Para tareas de extracción o clasificación, `temperature: 0` hace la respuesta más predecible; para escritura creativa, un valor mayor.

## 5. Contexto: la trampa del tamaño
`num_ctx` es cuántos tokens entran en la conversación (ver el tema *Contexto*). Lo que no cabe, **se descarta sin avisar**: el modelo "se olvida" del principio de tu texto y responde como si no existiera. Es la causa más común de "el modelo local no entendió mi documento".

La documentación indica que el valor por defecto depende de la memoria de video: con menos de 24 GiB da 4000 tokens aproximadamente. Para agentes y herramientas recomienda al menos 64000. La página de preguntas frecuentes menciona 4096, lo que no coincide: **verificá con `ollama ps`**, que muestra el contexto real que está usando.

Formas de cambiarlo:
- Para todo el servidor: `OLLAMA_CONTEXT_LENGTH=64000 ollama serve`
- Por pedido: `"options": {"num_ctx": 8192}`
- Por modelo: un Modelfile con `PARAMETER num_ctx`

Un contexto mayor consume más memoria. `ollama ps` muestra si el modelo quedó **entero en la placa de video** o repartido con la CPU (más lento). Si se reparte, probá un contexto menor o un modelo más chico.

## 6. Modelfile: un modelo configurado
Un Modelfile crea una variante con instrucciones propias:

```text
FROM llama3.2
PARAMETER temperature 0.3
PARAMETER num_ctx 8192
SYSTEM Sos un asistente que responde en español rioplatense y en pocas lineas.
```

```bash
ollama create asistente -f ./Modelfile
ollama run asistente
```
Es el equivalente local de un "system prompt guardado": la variante usa los mismos pesos (no descarga nada nuevo) pero con tu configuración. Sirve para tener un "clasificador de correos" y un "asistente de redacción" como dos modelos distintos que comparten los mismos pesos.

## 7. Salidas estructuradas
El campo `format` acepta un esquema JSON y **obliga** al modelo a responder con esa forma. La documentación recomienda describir también el esquema en el prompt y bajar la temperatura.

Esto es lo que vuelve usable un modelo local **dentro de un flujo**: la respuesta se puede leer como datos (`{"categoria": "queja", "urgente": true}`), no como prosa que habría que interpretar. Ejemplo en `ejemplos/api-python/cliente.py`.

## 8. Herramientas
En `/api/chat` se pasa `tools` con nombre, descripción y esquema de parámetros. Si el modelo decide usar una, la respuesta trae `message.tool_calls`. Tu programa la ejecuta y devuelve el resultado con un mensaje de rol `tool`, y el modelo continúa. Es el ciclo de *Uso de herramientas (tool use)*.

**No todos los modelos soportan herramientas**, y los chicos las usan peor que los grandes: probalo con tu caso antes de construir encima.

## 9. Compatibilidad con OpenAI
`http://localhost:11434/v1/` imita la API de OpenAI (`/v1/chat/completions`, `/v1/embeddings`, `/v1/models`). Cualquier programa que acepte "una URL base compatible con OpenAI" puede usar Ollama; la clave puede ser cualquier texto.

Por qué importa: muchas herramientas (n8n, opencode, bibliotecas) hablan ese formato, así que **un modelo local entra donde ya había uno de pago cambiando solo la dirección**. Limitaciones documentadas: no hay `tool_choice` y el tamaño de contexto no se fija por esta vía; hay que crear un Modelfile.

## 10. Memoria: cuándo se descarga el modelo
Tras un pedido, el modelo queda cargado 5 minutos (`keep_alive`). `"keep_alive": 0` lo descarga al instante, y `ollama stop <modelo>` también. El primer pedido tras una descarga es lento porque hay que cargarlo otra vez. Decisión: en un flujo que corre cada tanto, un `keep_alive` mayor evita esperar la carga; en una máquina con poca memoria, uno menor libera recursos.

## 11. Exponer a la red
Por defecto solo es local. Con `OLLAMA_HOST=0.0.0.0:11434` escucha en toda la red. **No tiene autenticación**: cualquiera en esa red puede usar tu modelo (y tu electricidad). Hacelo solo en redes de confianza, o detrás de algo que autentique.

## 12. Cuándo Ollama y cuándo un servicio en la nube
- **Ollama:** datos privados, volumen alto de tareas simples, sin conexión, prototipos sin costo.
- **Nube:** razonamiento complejo, contexto muy largo, o cuando tu máquina no da abasto.
- **Mezcla (lo habitual en un sistema bien diseñado):** el modelo local para lo simple y frecuente, el de la nube para lo difícil y raro. Es una decisión de **costo y privacidad por tarea**, no una elección para todo el sistema.

## Siguiente paso
Corré `ejemplos/api-python/` y hacé `practica.md`. Para usarlo desde un flujo, ver el tema *n8n*.

## Ver también
- [Contexto](../../fundamentos/contexto/README.md)
- [Muestreo](../../fundamentos/muestreo/README.md)
- [Uso de herramientas (tool use)](../../fundamentos/tool-use/README.md)
- [N8n](../../automatizacion/n8n/README.md)
