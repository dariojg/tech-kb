# Práctica de la API de Claude

## Ejercicios
**1.** Creá una clave de API, guardala en `ANTHROPIC_API_KEY` y configurá un límite de gasto mensual bajo.
**2.** Hacé la primera llamada con `curl` y leé `usage`.
**3.** Repetí con el SDK de Python.
**4.** Mandá la misma pregunta con y sin `system` y compará.
**5.** Provocá `stop_reason: max_tokens` con un tope bajo. ¿Qué ves en la respuesta?
**6.** Corré `ejemplos/bucle-de-herramientas/` con el simulador y luego con la API real.
**7.** Agregá una herramienta que falle a propósito y devolvé `is_error: true`. ¿Cómo reacciona el modelo?
**8.** Con `count_tokens`, medí cuánto ocupa tu `system`. Después activá la caché y verificá `cache_read_input_tokens` en la segunda llamada.
<details><summary>Pista</summary>Si no hay lectura de caché, probablemente el prefijo está bajo el mínimo del modelo.</details>
**9.** Calculá el costo de 1000 ejecuciones de una tarea tuya con dos modelos distintos.

## Proyecto integrador
Un agente de tu problema propio escrito con la API directamente: dos herramientas, tope de vueltas, registro de tokens por ejecución y un presupuesto máximo que corta el bucle.

## Autoevaluación
- ¿Por qué hay que mandar la conversación completa cada vez?
- ¿Qué indica `stop_reason: tool_use` y qué hace tu código?
- ¿Por qué el bucle necesita un tope?
- ¿Qué diferencia hay entre la suscripción y la API?
- ¿Qué pasa si el prefijo es más corto que el mínimo de caché?
