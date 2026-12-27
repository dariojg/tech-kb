# Problemas conocidos de la API de Claude

## Suscripción no es API
Tener una suscripción no da crédito de API. Un flujo automatizado que llama a la API se factura aparte. Ver los problemas conocidos de *Claude Code* para el caso de `claude -p`.

## Bucle de herramientas sin tope
Un error en la herramienta puede hacer que el modelo la reintente indefinidamente y consuma crédito. Poné un máximo de vueltas y un presupuesto.

## `tool_result` sin su `tool_use_id`
La API rechaza la conversación si falta responder a un `tool_use` o si el identificador no coincide. Respondé a todos los pedidos del turno.

## La caché "no hace nada"
Prefijo bajo el mínimo del modelo (no hay error) o variaciones en el prefijo entre llamadas. Mirá `cache_creation_input_tokens` y `cache_read_input_tokens`.

## Los conteos cambian entre modelos
Los tokenizadores nuevos producen más tokens para el mismo texto. Recontá con `count_tokens` y el modelo exacto.

## Límites de uso (429)
Esperá `retry-after`. Los conteos de tokens tienen límites propios.

## Identificadores de modelo que desaparecen
Los modelos se deprecan. No fijes un identificador viejo en producción sin una revisión periódica.

## Clave en el repositorio
Revocala y generá otra. Usá variables de entorno.

## Ver también
- [Los problemas conocidos de Claude Code](../../agentes/claude-code/problemas.md)
