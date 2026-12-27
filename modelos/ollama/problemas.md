# Problemas conocidos de Ollama

## Respuestas que "se olvidan" del principio
**Causa:** contexto por defecto chico. **Solución:** subir `num_ctx` y comprobar con `ollama ps`.

## La documentación da dos valores de contexto por defecto
La página de contexto lo liga a la memoria de video; las preguntas frecuentes dicen 4096. No lo asumas: `ollama ps`.

## Primer pedido muy lento
El modelo se está cargando. Precargá con `ollama run <modelo> ""` o mantené `keep_alive` alto.

## Modelo grande y lento
Si `ollama ps` muestra un reparto CPU/GPU, el modelo no entra entero en la GPU. Usá uno más chico o más cuantizado.

## El endpoint de OpenAI no fija el contexto
Hay que crear un Modelfile con `num_ctx` y llamar a ese modelo.

## Exposición a la red sin autenticación
Con `OLLAMA_HOST=0.0.0.0` cualquiera en la red usa el modelo.

## Streaming en scripts
Con `stream` en `true` la respuesta son varias líneas JSON; un `json.loads` de todo el cuerpo falla. Poné `"stream": false`.

## Herramientas no soportadas
No todos los modelos manejan `tools`. Si `tool_calls` nunca aparece, probá otro modelo.
