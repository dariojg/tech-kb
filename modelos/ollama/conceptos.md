# Conceptos de Ollama

## 0. El escenario
Querés usar un modelo de lenguaje sin pagar por uso, sin enviar tus datos a nadie y funcionando aunque no tengas internet. O querés un modelo barato para tareas simples dentro de un flujo (clasificar, extraer datos), reservando el modelo caro para lo difícil. Ollama es un programa que **descarga modelos abiertos y los corre en tu máquina**, exponiendo una API local que otros programas (n8n, opencode, tus scripts) pueden llamar.

La contracara: el modelo es tan bueno como tu computadora lo permita. Un modelo chico corre rápido en una notebook común, pero razona peor que uno grande en la nube.

## 0.1 Cómo funciona por dentro
```text
ollama pull modelo ─► descarga los pesos a tu disco
ollama serve ───────► servidor local en http://localhost:11434
                          │ carga el modelo en memoria (RAM o placa de video) al recibir la primera llamada
tu programa ─POST /api/chat─► servidor ─► el modelo genera token a token ─► respuesta
                          │ pasados unos minutos sin uso, descarga el modelo de la memoria
```
Dos procesos: el **servidor** (siempre prendido, atiende pedidos) y el **cliente** (`ollama run`, tu script, n8n). El primer pedido tarda más porque hay que cargar el modelo en memoria. La API es la misma tenga el modelo el tamaño que tenga, por eso cambiar de modelo es cambiar una palabra.

## 0.2 Un recorrido típico
1. Instalás Ollama y descargás un modelo chico.
2. Lo probás con `ollama run` en la terminal.
3. Lo llamás desde código con la API (`ejemplos/api-python/`).
4. Ajustás el tamaño del contexto si tus textos son largos (la trampa de la sección 4).
5. Lo conectás a n8n o a opencode como proveedor local.

## 1. Dos procesos: servidor y cliente
Ollama tiene un **servidor** que carga modelos en memoria y atiende pedidos, y un **cliente** (la línea de comandos `ollama`, o cualquier programa) que le habla. Por defecto el servidor escucha solo en `127.0.0.1:11434`, es decir, solo tu máquina.

```text
tu script / n8n / ollama run  ──HTTP──►  servidor Ollama  ──►  modelo en RAM/GPU
```

En Linux el instalador oficial lo deja como servicio de systemd.

## 2. Modelos: nombre y etiqueta
Un modelo se identifica como `nombre:etiqueta`, por ejemplo `llama3.2:latest`. La etiqueta suele indicar tamaño o variante. `ollama pull` lo descarga y `ollama ls` lista los que tenés, con su tamaño. `GET /api/tags` devuelve lo mismo por HTTP, incluyendo `parameter_size` y `quantization_level`.

**Cuantización:** guardar los pesos con menos precisión para que el modelo ocupe menos memoria. Un modelo cuantizado ocupa menos y es algo menos preciso. La documentación revisada solo muestra el nivel como dato del modelo; qué nivel conviene depende de tu memoria.

## 3. Dos endpoints para hablar

**`/api/generate`:** un prompt suelto, una respuesta.

**`/api/chat`:** una lista de mensajes con roles (`system`, `user`, `assistant`, `tool`). Es el que se usa casi siempre.

```bash
curl http://localhost:11434/api/chat -d '{
  "model": "llama3.2",
  "messages": [{"role": "user", "content": "Por que el cielo es azul?"}],
  "stream": false
}'
```

### Streaming
Por defecto `stream` es `true`: la respuesta llega en muchas líneas JSON (NDJSON), una por fragmento, cada una con `done`. Con `"stream": false` llega un solo objeto. Para scripts y flujos, `false` es más simple.

### Opciones de muestreo
Van en `options`: `temperature`, `top_k`, `top_p`, `seed`, `num_predict`, `num_ctx`. Son las perillas de `fundamentos/muestreo/`.

```json
{ "options": { "temperature": 0, "seed": 42 } }
```

## 4. Contexto: la trampa del tamaño
`num_ctx` es cuántos tokens entran en la conversación (ver `fundamentos/contexto/`). La documentación indica que el valor por defecto depende de la memoria de video: menos de 24 GiB da 4k tokens. Para agentes y herramientas recomienda al menos 64000. La página de preguntas frecuentes menciona 4096, lo que no coincide: **verificá con `ollama ps`**, que muestra el contexto real.

Formas de cambiarlo:
- Para todo el servidor: `OLLAMA_CONTEXT_LENGTH=64000 ollama serve`
- Por pedido: `"options": {"num_ctx": 8192}`
- Por modelo: un Modelfile con `PARAMETER num_ctx`

Un contexto mayor consume más memoria; `ollama ps` muestra si el modelo quedó entero en la GPU o repartido con la CPU.

## 5. Modelfile: un modelo "configurado"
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

Es el equivalente local de un "system prompt guardado".

## 6. Salidas estructuradas
El campo `format` acepta un esquema JSON y obliga al modelo a responder con esa forma. La documentación recomienda describir también el esquema en el prompt y bajar la temperatura. Esto es lo que vuelve usable un modelo local dentro de un flujo: la respuesta se puede leer como datos, no como prosa. Ejemplo en `ejemplos/api-python/cliente.py`.

## 7. Herramientas
En `/api/chat` se pasa `tools` con nombre, descripción y esquema de parámetros. Si el modelo decide usar una, la respuesta trae `message.tool_calls`. Tu programa la ejecuta y devuelve el resultado con un mensaje de rol `tool`. Es el ciclo de `fundamentos/tool-use/`. No todos los modelos soportan herramientas.

## 8. Compatibilidad con OpenAI
`http://localhost:11434/v1/` imita la API de OpenAI (`/v1/chat/completions`, `/v1/embeddings`, `/v1/models`). Cualquier programa que acepte "una URL base compatible con OpenAI" puede usar Ollama; la clave puede ser cualquier texto. Limitaciones documentadas: no hay `tool_choice` y el tamaño de contexto no se fija por esta vía, hay que crear un Modelfile.

## 9. Memoria: cuándo se descarga el modelo
Tras un pedido el modelo queda cargado 5 minutos (`keep_alive`). `"keep_alive": 0` lo descarga al instante; `ollama stop <modelo>` también. El primer pedido tras una descarga es lento porque hay que cargarlo.

## 10. Exponer a la red
Por defecto solo local. Con `OLLAMA_HOST=0.0.0.0:11434` escucha en toda la red. Sin autenticación, cualquiera en esa red puede usar tu modelo: hacelo solo en redes de confianza.

## Siguiente paso
`ejemplos/api-python/` y después `practica.md`. Para usarlo desde un flujo, ver `automatizacion/n8n/`.
