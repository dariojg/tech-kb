# Contexto: conceptos

El contexto es todo lo que un modelo tiene delante cuando responde. Entender qué entra en él, cuánto cabe y cómo se reenvía explica varias cosas que desconciertan al principio: por qué el modelo "se olvida", por qué las conversaciones largas cuestan más y por qué la memoria de un sistema con IA es una decisión de diseño.

## 1. El modelo no tiene memoria

Esto sorprende a casi todos: **un modelo no recuerda nada entre una llamada y la siguiente.** Cada vez que le escribís, parte de cero, y sus parámetros no cambian con la conversación.

Entonces, ¿cómo "recuerda" lo que dijiste hace un minuto? Porque **la aplicación le reenvía la conversación completa en cada turno**. En el turno 2 le manda las instrucciones, tu primera pregunta, la respuesta que dio y tu segunda pregunta. En el turno 3 le manda todo eso más lo nuevo, y así sucesivamente.

![Cada turno envía las instrucciones y todo el historial anterior; solo lo marcado en amarillo es nuevo](diagramas/reenvio.png)

Lo marcado en amarillo es lo único nuevo en cada turno. Todo lo demás se vuelve a enviar. El modelo no "recuerda" el turno 1 cuando está en el turno 3: **lo vuelve a leer**. Es como un asistente que, cada vez que lo consultás, recibe el cuaderno completo de la charla y lo lee de arriba abajo antes de contestar.

## 2. Qué es el contexto

El **contexto** es todo el texto que el modelo recibe en una llamada. Incluye:

- las **instrucciones del sistema**, que dicen cómo debe comportarse;
- los **mensajes anteriores** de la conversación, tanto los tuyos como los del modelo;
- los **documentos o datos** que hayas pegado;
- los **resultados de herramientas**, si las usa;
- y la **respuesta que está generando**.

En una API, esto se ve como una estructura de mensajes con roles:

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

Cada mensaje tiene un **rol**: `system` para las reglas, `user` para vos y `assistant` para el modelo. La API **no guarda estado**: cada llamada lleva todo lo necesario.

## 3. La ventana de contexto

El contexto tiene un **tamaño máximo**, medido en tokens, que se llama **ventana de contexto**. Su tamaño depende del modelo y cambia mucho entre modelos y con el tiempo, así que conviene consultarlo en la documentación del que uses.

Hay dos reglas importantes:

1. **La entrada y la salida comparten la misma ventana.** Si el modelo puede ver 100 unidades y tu pedido ocupa 90, solo le quedan 10 para responder.
2. **Si el contexto se pasa del límite, la llamada falla o hay que recortarlo.** El modelo no puede leer lo que no entra.

## 4. Por qué el costo crece más rápido de lo que parece

Como cada turno reenvía todo lo anterior, lo que se envía en cada turno aumenta, y el total acumulado de la conversación crece más que de manera lineal. El simulador del tema lo muestra:

```bash
python3 ejemplos/simulador_contexto.py
```

![Barras de los tokens enviados en cada uno de cinco turnos: crecen de 22 en el primer turno a 128 en el quinto](diagramas/crecimiento.png)

El turno 5 envía casi seis veces más que el turno 1, aunque la pregunta sea igual de corta. Una conversación larga cuesta mucho más que la suma de sus partes. (Los números son estimaciones del simulador, no de un tokenizador real.)

Existe una optimización llamada **caché de prompts**: si el comienzo del contexto se repite igual entre llamadas, el proveedor puede reutilizar lo ya procesado y cobrar menos. Por eso conviene poner lo estable (las instrucciones y los documentos) al principio y lo que cambia al final. Los detalles y los precios están en la documentación de cada proveedor.

## 5. Más contexto no siempre es mejor

Que la ventana sea enorme no significa que el modelo use bien todo lo que hay adentro. Hay cuatro razones:

- **Se pierde lo del medio.** Los modelos tienden a aprovechar mejor la información que está al principio y al final del contexto que la del medio (Liu et al.). Un dato clave enterrado en el centro de un documento largo puede pasar inadvertido.
- **El ruido estorba.** Cuanto más texto irrelevante hay, más difícil resulta encontrar lo importante.
- **Las instrucciones se diluyen.** En conversaciones largas, las instrucciones del comienzo pesan menos frente a todo lo que se acumuló después.
- **El costo y la demora aumentan.** Más tokens de entrada significan más precio y más tiempo de espera.

De ahí sale la regla práctica: el mejor contexto no es el más grande, es el más relevante.

## 6. Estrategias para administrar el contexto

| Estrategia | En qué consiste | Cuándo conviene |
|---|---|---|
| **Empezar de cero** | Abrir una conversación nueva | Al cambiar de tema. Es la más simple y la más subestimada |
| **Resumir** | Reemplazar lo viejo por un resumen | En conversaciones largas con una sola línea de trabajo |
| **Recortar** | Sacar lo que ya no hace falta | Cuando el historial tiene partes irrelevantes |
| **Ordenar** | Poner lo importante al principio y al final | En documentos largos |
| **RAG** | Traer desde afuera solo los fragmentos relevantes | Cuando hay mucho material y una pregunta puntual |
| **Memoria externa** | Guardar notas en archivos y releerlas cuando hagan falta | Cuando un conocimiento debe sobrevivir entre sesiones |
| **Delegar a otro agente** | Una tarea con su propio contexto devuelve solo el resumen | En tareas que generarían mucho material intermedio |

El tema *RAG* desarrolla la quinta estrategia, y el tema *Claude Code* muestra cómo un agente real combina varias de estas.

## 7. Cómo se relaciona con lo que sabe el modelo

Como se explicó en el tema *LLM*, el modelo tiene dos fuentes de información:

- Los **parámetros** guardan lo aprendido en el entrenamiento. Es un conocimiento fijo, con fecha de corte y difuso.
- El **contexto** contiene lo que le das ahora. Es exacto y actualizado, pero **temporal**: desaparece cuando termina la llamada.

La conclusión es que **la memoria de un sistema con IA es una decisión de diseño**. Si querés que el sistema "recuerde" algo entre sesiones, alguien tiene que escribirlo en algún lado y volver a ponerlo en el contexto. Así funcionan los archivos de memoria y de instrucciones persistentes de las herramientas de agentes.

## 8. Qué cambia en cómo lo usás

1. **Una conversación larga no es gratis.** Cada mensaje nuevo reenvía todo el historial.
2. **Si el modelo "se olvidó" de algo, probablemente ya no está en su contexto**, porque se recortó, se resumió o quedó diluido.
3. **Reiniciar la conversación es una herramienta**, no un fracaso.
4. **Dale el material necesario en la misma llamada.** No supongas que ya lo sabe por una charla anterior.
5. **Escribí las instrucciones críticas donde no se pierdan**: al principio (en el sistema) y repetidas al final si el contexto es largo.

## Para seguir

El tema *Muestreo* explica cómo se elige el siguiente token. Y para ver cómo un agente real administra su contexto, están los conceptos de *Claude Code*.

## Ver también
- [Tokens y tokenización](../tokens/README.md)
- [RAG](../rag/README.md)
- [LLM](../llm/README.md)
- [Muestreo](../muestreo/README.md)
- [Claude Code](../../agentes/claude-code/README.md)
