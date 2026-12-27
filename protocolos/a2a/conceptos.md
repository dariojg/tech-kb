# Conceptos de A2A

## 0. El escenario
Tenés un agente que resume documentos y un compañero tiene otro que traduce. Hecho por distintas personas, con distintos modelos y herramientas. Querés que el tuyo le pida al suyo "traducí este resumen" **sin conocer su código ni su proveedor**, y que él pueda hacer lo mismo. Hace falta un lenguaje común para que agentes independientes se descubran, se encarguen trabajo y sigan el avance. Eso es A2A (*agent-to-agent*).

La idea central: tratar al otro agente como un **colaborador opaco**. No ves cómo piensa ni qué herramientas usa; solo sabés qué sabe hacer (su tarjeta) y le mandás encargos.

## 0.1 Cómo funciona por dentro
```text
Agente cliente                                         Agente servidor
     │ ① GET /.well-known/agent-card.json  ──────────►│  (¿quién sos y qué hacés?)
     │◄──────────────── tarjeta (habilidades, URL, seguridad)
     │ ② SendMessage { "resumí esto..." }  ──────────►│
     │◄── ③ Tarea creada: estado "working" ───────────│
     │                      (el servidor trabaja)      │
     │◄── ④ Tarea: estado "completed" + artefacto ────│  (el resumen)
```
- La **tarjeta** es un documento público que dice qué habilidades ofrece el agente y cómo hablarle.
- Un **mensaje** es un turno de conversación; una **tarea** es el trabajo con ciclo de vida (creada, trabajando, pidiendo más información, completada, fallida); un **artefacto** es lo que produjo.
- Como las tareas pueden tardar, el cliente puede esperar, consultar o recibir avisos (ver sección 6).

## 0.2 Un recorrido típico
Es lo que hace `ejemplos/agente-resumen/`: levantás el agente, el cliente lee su tarjeta, le envía un mensaje y recibe el resultado; con `curl` podés repetir la misma conversación a mano. El A2A Inspector (`../a2a-inspector/`) te deja mirar cada paso.

## 1. A2A frente a MCP

| | MCP | A2A |
|---|---|---|
| Conecta | un agente con herramientas y datos | agentes entre sí |
| Dirección | vertical | horizontal |
| Lo de enfrente | una función, normalmente sin estado | un agente autónomo, con estado y diálogo en varios turnos |
| Pregunta típica | "¿cuánto stock hay?" | "encargate de armar el informe del mes" |

La documentación las presenta como complementarias: A2A entre agentes, MCP dentro de cada agente.

## 2. Los actores
- **Usuario:** una persona o un servicio que inicia el pedido.
- **Cliente A2A (agente cliente):** actúa en nombre del usuario.
- **Servidor A2A (agente remoto):** expone un endpoint HTTP. Para el cliente es una caja negra.

## 3. Agent Card: la tarjeta de presentación
Cada agente publica un JSON en una ruta fija:
```text
https://{dominio}/.well-known/agent-card.json
```
Dice quién es, qué sabe hacer y cómo hablarle. La que publicó el agente del ejemplo:
```json
{
  "name": "Agente de resumen",
  "description": "Cuenta las palabras de un texto y devuelve su primera oracion.",
  "supportedInterfaces": [
    { "url": "http://127.0.0.1:9999", "protocolBinding": "JSONRPC", "protocolVersion": "1.0" }
  ],
  "version": "1.0.0",
  "capabilities": { "streaming": false },
  "defaultInputModes": ["text/plain"],
  "defaultOutputModes": ["text/plain"],
  "skills": [{ "id": "resumen", "name": "Resumen basico", "tags": ["texto"] }]
}
```
La **URL ya no está en el nivel superior**: cada interfaz declarada en `supportedInterfaces` trae la suya. Las **skills** son lo que otro agente lee para decidir si te sirve. Como el modelo con una herramienta de MCP, la claridad de esa descripción es parte del diseño.

## 4. Mensaje, tarea y artefacto
- **Mensaje:** una unidad de comunicación, con un rol (`ROLE_USER` o `ROLE_AGENT`) y **partes** (`text`, `raw`, `url` o `data`).
- **Tarea:** unidad de trabajo con identificador y ciclo de vida. Es lo que distingue a A2A de una simple llamada.
- **Artefacto:** el resultado de la tarea (un documento, un archivo, datos).

### Estados de una tarea
No terminales: `SUBMITTED`, `WORKING`, `INPUT_REQUIRED` (el agente necesita algo de quien lo llamó), `AUTH_REQUIRED`.
Terminales: `COMPLETED`, `FAILED`, `CANCELED`, `REJECTED`.

`INPUT_REQUIRED` es lo que permite el diálogo en varios turnos: el agente remoto puede devolver una pregunta en vez de un resultado.

## 5. Operaciones y transportes
Tres vinculaciones: **JSON-RPC sobre HTTP**, **gRPC** y **HTTP+JSON (REST)**.

| Operación | JSON-RPC |
|---|---|
| Enviar mensaje | `SendMessage` |
| Enviar con transmisión | `SendStreamingMessage` |
| Consultar tarea | `GetTask` |
| Listar tareas | `ListTasks` |
| Cancelar | `CancelTask` |
| Suscribirse | `SubscribeToTask` |

**Cuidado con los nombres.** Las versiones anteriores (0.3) usaban `message/send` y `tasks/get`. En la prueba hecha con un servidor que implementa la 1.0, `message/send` devolvió `Method not found` (-32601). Verificá la versión de ambos lados.

## 6. Tres formas de recibir el resultado
1. **Pedido y respuesta**, con consulta posterior (polling).
2. **Streaming** por SSE: llegan los cambios de estado y los artefactos a medida que ocurren. Requiere `capabilities.streaming`.
3. **Notificaciones push:** el agente avisa a una URL del cliente. Requiere `capabilities.pushNotifications`.

## 7. Cómo se escribe un agente con el SDK de Python
Un agente es una clase con `execute`, que publica eventos en una cola:
```python
class ResumenExecutor(AgentExecutor):
    async def execute(self, context, event_queue):
        tarea = context.current_task or new_task_from_user_message(context.message)
        await event_queue.enqueue_event(tarea)                       # nace la tarea
        await event_queue.enqueue_event(new_text_status_update_event(
            tarea.id, tarea.context_id, TaskState.TASK_STATE_WORKING, "Leyendo"))
        await event_queue.enqueue_event(new_text_artifact_update_event(
            tarea.id, tarea.context_id, "resumen", "8 palabras", last_chunk=True))
        await event_queue.enqueue_event(new_text_status_update_event(
            tarea.id, tarea.context_id, TaskState.TASK_STATE_COMPLETED, "Listo"))
```
El resto es armar la tarjeta, un manejador con almacén de tareas, y publicarlo con Starlette y uvicorn. Código completo y probado en `ejemplos/agente-resumen/`.

## 8. Seguridad
La tarjeta puede declarar esquemas de seguridad; una tarjeta con datos sensibles debe exigir autenticación. El agente remoto es una caja negra de terceros: tratá lo que devuelve como entrada no confiable, igual que la salida de una herramienta MCP.

## Siguiente paso
`ejemplos/agente-resumen/` y `../a2a-inspector/`.
