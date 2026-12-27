# Práctica de Ollama

## Ejercicios
**1. Instalar y verificar.** Instalá con el script oficial y confirmá con `ollama -v` y `curl localhost:11434`.
<details><summary>Pista</summary>`referencia.md`, sección Instalación.</details>

**2. Primer modelo.** Bajá uno chico, hacele tres preguntas y mirá `ollama ps`.
<details><summary>Pista</summary>Fijate en las columnas PROCESSOR y CONTEXT.</details>

**3. La API.** Repetí una pregunta con `curl` a `/api/chat`, con `stream` en `true` y en `false`. Describí la diferencia.

**4. Temperatura.** Misma pregunta cinco veces con `temperature` 0 y cinco con 1. ¿Cuáles repiten? Relacionalo con `fundamentos/muestreo/`.
<details><summary>Pista</summary>Fijá también `seed` para ver el efecto.</details>

**5. Modelfile.** Creá una variante con tu propio `SYSTEM` y comparala con el modelo base.

**6. Salida estructurada.** Pedí datos de un libro con un esquema (título, autor, año) y leelo con `json.loads`.

**7. Contexto.** Pegá un texto largo y preguntá por el principio con `num_ctx` chico y grande.
<details><summary>Pista</summary>Si el contexto es chico, el principio se pierde.</details>

**8. Desde n8n.** Con un nodo HTTP Request llamá a `/api/chat`.

## Proyecto integrador
Un script que lee una lista de textos, le pide a un modelo local una clasificación con esquema fijo (categoría y urgencia) y guarda un CSV.

## Autoevaluación
- ¿Qué proceso escucha en el puerto 11434?
- ¿Por qué usar `format` con esquema en vez de pedir "respondé en JSON" en el prompt?
- ¿Qué pasa con el contexto si no lo configurás?
- ¿Qué riesgo trae `OLLAMA_HOST=0.0.0.0`?
- ¿Qué cosas del endpoint de OpenAI no se pueden usar?
