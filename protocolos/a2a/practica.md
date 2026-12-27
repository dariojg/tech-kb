# Práctica de A2A

## Ejercicios
**1.** Levantá `ejemplos/agente-resumen/` y leé su tarjeta con `curl`. ¿Qué le dice a otro agente?
**2.** Corré el cliente y señalá en la salida: la tarea, el estado final, el artefacto y el historial.
<details><summary>Pista</summary>Buscá `status`, `artifacts` y `history`.</details>
**3.** Mandá el mensaje a mano con `curl` y `SendMessage`. Después probá `message/send`.
<details><summary>Pista</summary>Compará los códigos de error.</details>
**4.** Cambiá la habilidad del agente (por ejemplo, que devuelva la oración más larga) y actualizá la tarjeta.
**5.** Hacé que el agente responda con `INPUT_REQUIRED` cuando el texto está vacío.
**6.** Activá streaming y observá los estados intermedios.
**7.** Conectá el ejecutor a un modelo local (*Ollama*).
**8.** Explicá con tus palabras cuándo usarías MCP y cuándo A2A para un mismo problema.

## Proyecto integrador
Dos agentes: uno de redacción y otro de revisión. El primero le delega la revisión al segundo por A2A y devuelve el resultado.

## Autoevaluación
- ¿Qué distingue una tarea de A2A de una llamada a herramienta de MCP?
- ¿Dónde se publica la tarjeta y qué dice?
- ¿Qué estado permite que el agente remoto haga una pregunta?
- ¿Por qué `message/send` falló contra un servidor 1.0?
- ¿Qué desconfianza hay que tener con un agente remoto?

## Ver también
- [Ollama](../../modelos/ollama/README.md)
