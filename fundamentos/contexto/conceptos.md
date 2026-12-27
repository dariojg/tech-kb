# Contexto · Conceptos

## 1. El modelo no tiene memoria

Esto sorprende a casi todos: **un modelo no recuerda nada entre una llamada y la siguiente.** Cada vez que le escribís, parte de cero. Los parámetros no cambian con la conversación.

Entonces, ¿cómo "recuerda" lo que dijiste hace un minuto? Porque **la aplicación le reenvía toda la conversación en cada turno.**

```text
Turno 1 — se envía:   [sistema] + "¿Qué es un token?"
                      ← respuesta A

Turno 2 — se envía:   [sistema] + "¿Qué es un token?" + respuesta A + "¿Y por qué importa?"
                      ← respuesta B

Turno 3 — se envía:   [sistema] + pregunta 1 + A + pregunta 2 + B + "Dame un ejemplo"
                      ← respuesta C
```
El modelo no "recuerda" el turno 1 en el turno 3: **lo vuelve a leer**. Es como un asistente que, cada vez que lo consultás, recibe el cuaderno completo de la charla y lo lee de arriba abajo antes de contestar.

## 2. Qué es el contexto

El **contexto** es **todo el texto que el modelo recibe en una llamada**. Incluye:
- las **instrucciones del sistema** (cómo debe comportarse);
- los **mensajes anteriores** de la conversación (los tuyos y los del modelo);
- los **documentos o datos** que hayas pegado;
- los **resultados de herramientas** (si las usa);
- y la **respuesta que está generando**.

Así se ve en una API (estructura típica de mensajes con roles):
```json
{
  "system": "Sos un asistente que responde en español, de forma breve.",
  "messages": [
    { "role": "user",      "content": "¿Qué es un token?" },
    { "role": "assistant", "content": "Un fragmento de texto…" },
    { "role": "user",      "content": "¿Y por qué importa?" }
  ]
}
```
Cada mensaje tiene un **rol**: `system` (reglas), `user` (vos) y `assistant` (el modelo). La API es **sin estado**: cada llamada lleva todo.

## 3. La ventana de contexto

El contexto tiene un **tamaño máximo**, medido en **tokens** (ver *Tokens y tokenización*). Se llama **ventana de contexto**. Su tamaño depende del modelo y varía mucho entre modelos y con el tiempo: consultalo en la documentación del que uses.

Dos reglas importantes:
1. **Entrada y salida comparten la misma ventana.** Si el modelo puede ver 100 unidades y tu pedido ocupa 90, solo le quedan 10 para responder.
2. **Si se pasa del límite, la llamada falla o hay que recortar.** El modelo no puede leer lo que no entra.

## 4. Por qué el costo crece más rápido de lo que parece

Como **cada turno reenvía todo lo anterior**, lo que pagás por turno aumenta, y el total acumulado crece más que linealmente. Lo podés ver:

```bash
python3 ejemplos/simulador_contexto.py
```
```text
turno   tokens enviados   acumulado   % ventana
1                   22          22          1%
2                   51          73          3%
3                   79         152          4%
4                  104         256          5%
5                  128         384          6%
```
Fijate: el turno 5 envía **casi seis veces más** que el turno 1, aunque la pregunta sea igual de corta. Una conversación larga cuesta mucho más que la suma de sus partes. (Los números son estimaciones del simulador, no de un tokenizador real.)

Existe una optimización llamada **caché de prompts**: si el comienzo del contexto se repite igual entre llamadas, el proveedor puede reutilizar su procesamiento y cobrar menos. Por eso conviene **poner lo estable (instrucciones, documentos) al principio** y lo cambiante al final. Los detalles y precios están en la documentación de cada proveedor.

## 5. Más contexto no es siempre mejor

Tener una ventana enorme **no significa que el modelo use bien todo lo que hay**:

- **"Perdido en el medio":** los modelos tienden a usar mejor la información al **principio y al final** del contexto que la del **medio** (Liu et al.). Un dato clave enterrado en el centro de un documento largo puede pasar desapercibido.
- **Ruido:** cuanto más texto irrelevante hay, más difícil es encontrar lo importante.
- **Instrucciones diluidas:** en conversaciones largas, las instrucciones del comienzo pesan menos frente a todo lo que se acumuló después.
- **Costo y latencia:** más tokens de entrada = más caro y más lento.

Regla práctica: **el mejor contexto no es el más grande, es el más relevante.**

## 6. Estrategias para administrar el contexto

| Estrategia | Qué es | Cuándo conviene |
|---|---|---|
| **Empezar de cero** | nueva conversación | al cambiar de tema; es la más simple y la más subestimada |
| **Resumir** | reemplazar lo viejo por un resumen | conversaciones largas con una línea de trabajo |
| **Recortar** | sacar lo que ya no hace falta | historial con partes irrelevantes |
| **Poner lo importante al principio y al final** | ordenar el contexto | documentos largos |
| **RAG** | traer solo los fragmentos relevantes desde afuera (ver *RAG*) | mucho material, una pregunta puntual |
| **Memoria externa** | guardar notas en archivos y releerlas cuando hagan falta | conocimiento que debe sobrevivir entre sesiones |
| **Delegar a otro agente** | una tarea con su propio contexto devuelve solo el resumen | tareas que generarían mucho material intermedio (ver *Claude Code*) |

## 7. Cómo se relaciona con lo que sabe el modelo

Recordá las dos fuentes de información (*LLM*):
- **Parámetros:** lo aprendido en el entrenamiento; fijo, con fecha de corte, difuso.
- **Contexto:** lo que le das ahora; exacto y actualizado, pero **temporal**: desaparece al terminar la llamada.

Conclusión: **la memoria de un sistema con IA es una decisión de diseño.** Si querés que "recuerde" algo entre sesiones, alguien tiene que **escribirlo en algún lado y volver a ponerlo en el contexto**. Así funcionan los archivos de memoria y de instrucciones persistentes de las herramientas de agentes.

## 8. Qué cambia para vos

1. **Una conversación larga no es gratis:** cada mensaje nuevo reenvía todo el historial.
2. **Si el modelo "se olvidó" algo, probablemente ya no está en su contexto** (se recortó, se resumió, o quedó diluido).
3. **Reiniciar la conversación es una herramienta,** no un fracaso.
4. **Dale el material necesario en la misma llamada.** No asumas que "ya lo sabe" por una charla anterior.
5. **Escribí las instrucciones críticas donde no se pierdan:** al principio (sistema) y repetidas al final si el contexto es largo.

## Para seguir
*Muestreo*: cómo se elige el siguiente token (temperatura y compañía). Y para ver cómo un agente real administra su contexto: los conceptos de *Claude Code*, sección 4.

## Ver también
- [Tokens y tokenización](../tokens/README.md)
- [RAG](../rag/README.md)
- [Claude Code](../../agentes/claude-code/README.md)
- [LLM](../llm/README.md)
- [Muestreo](../muestreo/README.md)
- [Los conceptos de Claude Code](../../agentes/claude-code/conceptos.md)
