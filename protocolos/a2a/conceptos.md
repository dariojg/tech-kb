# Conceptos de A2A (Agent2Agent)

## 1. El problema que resuelve
Tenés un agente que resume documentos. Un compañero tiene otro que traduce, y otra persona uno que revisa estilo. Cada uno lo hizo con su modelo, sus herramientas y su proveedor. Querés armar un flujo donde el tuyo le encargue al de tu compañero "traducí este resumen al inglés" y siga con su trabajo, **sin conocer su código, su modelo ni sus herramientas**, y sin que él conozca los tuyos.

Esa es una necesidad distinta de la de MCP. Con MCP, un agente usa una **función** ("¿cuánto stock hay?") que responde y listo. Acá lo de enfrente es **otro agente**: puede tardar, hacer preguntas, trabajar en pasos y devolver un resultado elaborado. A2A (*Agent2Agent*) es el acuerdo que permite que agentes independientes se **descubran, se encarguen trabajo y sigan el avance**.

La idea de diseño central: tratar al otro agente como un **colaborador opaco**. No ves cómo piensa. Solo sabés qué dice que sabe hacer (su tarjeta) y qué le pedís.

## 2. A2A frente a MCP

| | MCP | A2A |
|---|---|---|
| Conecta | un agente con herramientas y datos | agentes entre sí |
| Dirección | vertical (hacia abajo: herramientas) | horizontal (entre pares) |
| Lo de enfrente | una función, normalmente sin estado | un agente autónomo, con estado y diálogo en varios turnos |
| Pregunta típica | "¿cuánto stock hay?" | "encargate de armar el informe del mes" |

La documentación las presenta como **complementarias**: A2A entre agentes, MCP dentro de cada agente (cada uno usa sus propias herramientas por MCP). Criterio práctico: si podés describirlo como una consulta o una acción puntual, es una herramienta (MCP); si es un encargo que requiere criterio, pasos o idas y vueltas, es un agente (A2A).

## 3. Los actores
- **Usuario:** una persona o un servicio que inicia el pedido.
- **Cliente A2A (agente cliente):** actúa en nombre del usuario y hace el encargo.
- **Servidor A2A (agente remoto):** expone un endpoint HTTP y hace el trabajo. Para el cliente es una **caja negra**: no ve su modelo ni sus herramientas internas.

Un mismo agente puede ser servidor para unos y cliente para otros (tu agente de resumen recibe encargos y, a la vez, le encarga la traducción a otro).

## 4. Cómo funciona por dentro: una colaboración completa

```text
Agente cliente                                              Agente servidor
     │ ① GET /.well-known/agent-card.json ─────────────────────►│
     │◄──────────── tarjeta: quién es, qué sabe, cómo hablarle ──│
     │ ② SendMessage {"resumí este texto..."} ──────────────────►│
     │◄───── ③ Tarea creada (id=t1), estado WORKING ─────────────│
     │              (el agente trabaja: puede tardar)            │
     │◄───── ④ Artefacto "resumen" + estado COMPLETED ───────────│
```

1. **Descubrimiento.** El cliente descarga la tarjeta del agente de una dirección fija. Con ella decide si el agente le sirve y cómo hablarle (qué transporte, qué versión del protocolo).
2. **Encargo.** Envía un **mensaje**.
3. **Tarea.** El servidor crea una tarea con un identificador y la informa. Desde ese momento el trabajo tiene **estado** que se puede consultar.
4. **Resultado.** El servidor produce **artefactos** (el resumen) y pasa la tarea a un estado terminal.

La diferencia con una llamada común a una API es el paso 3: el trabajo es una **cosa con identidad y ciclo de vida**, no una respuesta instantánea.

## 5. La tarjeta (Agent Card)
Cada agente publica un JSON en una ruta fija:
```text
https://{dominio}/.well-known/agent-card.json
```
La tarjeta dice quién es, qué sabe hacer y cómo hablarle. La que publicó el agente del ejemplo:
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
Cómo leerla:
- `supportedInterfaces`: **la URL ya no está en el nivel superior**; cada interfaz declarada trae la suya, con su transporte y su versión. Un mismo agente puede ofrecer varias.
- `capabilities`: qué opciones soporta (streaming, notificaciones push). Un cliente no debe pedir streaming si la tarjeta dice que no.
- `defaultInputModes` / `defaultOutputModes`: qué tipos de contenido entiende y produce.
- `skills`: **lo que otro agente lee para decidir si le sirve.**

Lección de diseño: igual que la descripción de una herramienta MCP, la descripción de las skills de la tarjeta es **parte de la interfaz**. Un agente que describe vagamente lo que hace recibe encargos que no sabe resolver.

## 6. Mensaje, tarea y artefacto
- **Mensaje:** una unidad de comunicación con un rol (`ROLE_USER` o `ROLE_AGENT`) y **partes**: texto, archivo (en bytes o por URL) o datos estructurados.
- **Tarea:** la unidad de trabajo, con identificador y ciclo de vida. Agrupa los mensajes y artefactos relacionados.
- **Artefacto:** el **resultado** de la tarea (un documento, un archivo, datos). Se distingue del mensaje: un mensaje es conversación, un artefacto es producto.

### Estados de una tarea
```text
SUBMITTED ─► WORKING ─► COMPLETED
                │  ├──► FAILED
                │  ├──► CANCELED
                │  └──► REJECTED
                ├──► INPUT_REQUIRED  (necesita algo de quien la llamó)
                └──► AUTH_REQUIRED   (necesita credenciales)
```
- **No terminales:** `SUBMITTED`, `WORKING`, `INPUT_REQUIRED`, `AUTH_REQUIRED`: la tarea sigue viva.
- **Terminales:** `COMPLETED`, `FAILED`, `CANCELED`, `REJECTED`: no cambia más.

`INPUT_REQUIRED` es lo que **habilita el diálogo en varios turnos**: en lugar de resolver mal una consigna ambigua, el agente remoto devuelve una pregunta ("¿resumen de cuántas líneas?") y espera. El cliente responde dentro de la misma tarea. Es la diferencia más visible entre pedirle algo a una función y encargarle algo a un agente.

## 7. Operaciones y transportes
Tres vinculaciones posibles: **JSON-RPC sobre HTTP**, **gRPC** y **HTTP+JSON (REST)**. La tarjeta declara cuál habla cada interfaz.

| Operación | JSON-RPC | Para qué |
|---|---|---|
| Enviar mensaje | `SendMessage` | Hacer el encargo. |
| Enviar con transmisión | `SendStreamingMessage` | Encargo con avances en vivo. |
| Consultar tarea | `GetTask` | Ver el estado. |
| Listar tareas | `ListTasks` | Ver las tareas del contexto. |
| Cancelar | `CancelTask` | Pedir que pare. |
| Suscribirse | `SubscribeToTask` | Seguir una tarea existente. |

**Cuidado con los nombres.** Las versiones anteriores (0.3) usaban `message/send` y `tasks/get`. En la prueba hecha contra un servidor que implementa la 1.0, `message/send` devolvió `Method not found` (-32601). Si un cliente y un servidor no se entienden, lo primero que hay que comparar es la versión de cada uno (el A2A Inspector la detecta desde la tarjeta).

## 8. Tres formas de recibir el resultado
Una tarea puede tardar. Hay tres formas de enterarte:
1. **Pedido y respuesta, con consulta posterior (polling):** enviás el encargo y, más tarde, preguntás por el estado con `GetTask`. Simple y robusto.
2. **Streaming (SSE):** la conexión queda abierta y llegan los cambios de estado y los artefactos a medida que ocurren. Requiere que la tarjeta declare `capabilities.streaming`.
3. **Notificaciones push:** el agente llama a una URL tuya cuando algo cambia. Requiere `capabilities.pushNotifications` y que tengas una URL alcanzable.

Cuál elegir: polling para empezar; streaming si querés mostrar el avance a una persona; push para tareas muy largas.

## 9. Cómo se escribe un agente con el SDK de Python
Un agente es una clase con un método `execute`, que **publica eventos en una cola**. Lo que publica son los hitos de la tarea:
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
Leelo como una narración: "nació la tarea", "estoy trabajando", "acá está el resultado", "terminé". El SDK convierte esos eventos en lo que ve el cliente (respuesta, o flujo de eventos si pidió streaming). El resto es armar la tarjeta, un manejador con un almacén de tareas, y publicarlo con Starlette y uvicorn. Falta el extra `a2a-sdk[http-server]` para eso: si no, no arranca. Código completo y probado en `ejemplos/agente-resumen/`.

## 10. Seguridad
- La tarjeta puede declarar **esquemas de seguridad**; una tarjeta que describe datos sensibles debe exigir autenticación.
- El agente remoto es una **caja negra de terceros**: tratá lo que devuelve como entrada no confiable, igual que la salida de una herramienta MCP. Un agente ajeno podría devolver texto pensado para manipular al tuyo.
- No delegues acciones irreversibles a un agente que no controlás sin aprobación humana.
- Cada agente que expongas es una **puerta**: decidí quién puede encargarle trabajo y qué costo (en modelo, en tiempo) puede generarte.

## 11. Cuándo A2A y cuándo no
- **Sí:** agentes de personas o equipos distintos que tienen que colaborar; un agente especializado que querés ofrecer a otros; reemplazar una pieza sin tocar a las demás (la **prueba de reemplazo** de la materia).
- **Quizá no:** si ambos "agentes" están en el mismo programa y comparten código, una llamada directa o un subagente es más simple. A2A paga su complejidad cuando hay **límites reales** (otro equipo, otro proveedor, otra máquina).

## Siguiente paso
Corré `ejemplos/agente-resumen/` y mirá la conversación con *A2A Inspector*.

## Ver también
- [A2A Inspector](../a2a-inspector/README.md)
