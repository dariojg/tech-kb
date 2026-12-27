# Conceptos de MCP (Model Context Protocol)

## 1. El problema que resuelve
Quisiste que tu agente consulte el inventario de tu negocio. Para Claude Code escribiste una integración; para opencode, otra; para n8n, una tercera. Tres veces el mismo trabajo, en tres formatos, y cada vez que cambia el inventario hay que tocar las tres.

El problema es general: hay **N programas con IA** (Claude Code, opencode, n8n, un chat) y **M cosas a las que querés que accedan** (inventario, archivos, calendario, una API). Sin un acuerdo, hacen falta N × M integraciones. Con un acuerdo común, hacen falta N + M: cada programa aprende a hablar el formato una vez, y cada capacidad se publica una vez.

MCP es ese acuerdo. La analogía útil es un **enchufe estándar**: los aparatos (programas con IA) traen la ficha, los tomacorrientes (servidores MCP) siguen la norma, y cualquier aparato funciona en cualquier tomacorriente.

## 2. Los tres participantes

```text
Host (Claude Code, n8n, un chat)
 ├─ cliente 1 ──► servidor "inventario"
 └─ cliente 2 ──► servidor "archivos"
```

- **Host:** la aplicación de IA que usás. Contiene el modelo (o lo llama) y decide qué se le muestra.
- **Cliente:** una pieza interna del host que mantiene **una** conexión con **un** servidor. Si conectás tres servidores, el host crea tres clientes.
- **Servidor:** un programa que ofrece capacidades. Puede correr en tu máquina o en otra.

Confusión frecuente: "el cliente MCP" no es el modelo. **El modelo nunca habla MCP.** El modelo lee texto y produce texto (entre ellos, pedidos de usar herramientas). Quien habla MCP es el programa que lo rodea. Es lo mismo que en cualquier uso de herramientas (ver *Uso de herramientas (tool use)*): el modelo *pide*, el programa *ejecuta*.

## 3. Cómo se habla: mensajes JSON-RPC
Debajo de MCP hay dos capas.

**Capa de datos: JSON-RPC 2.0.** Un formato mínimo de mensajes:
- Un **pedido** lleva `id`, `method` y `params`. Ejemplo: "ejecutá la herramienta `stock` con estos argumentos".
- La **respuesta** repite el mismo `id` (así sabés a qué pedido contesta) y trae `result` o `error`.
- Una **notificación** no lleva `id` y no espera respuesta ("ya terminé de inicializar").

**Capa de transporte:** cómo viajan esos mensajes (ver sección 8).

## 4. Qué puede ofrecer un servidor: tres primitivas

| Primitiva | Quién decide usarla | Para qué | Ejemplo |
|---|---|---|---|
| **Herramientas** (tools) | El **modelo**, por su cuenta | Hacer cosas: acciones o consultas | `stock(sku)`, `enviar_mensaje(...)` |
| **Recursos** (resources) | La **aplicación** | Datos con una dirección (URI) que se agregan al contexto | `inventario://silla`, un archivo |
| **Prompts** | La **persona** | Plantillas de pedido que se eligen a mano | "resumir ficha de cliente" |

La diferencia importa porque cambia **quién tiene el control**: una herramienta se ejecuta cuando el modelo decide, así que es la que requiere más cuidado; un prompt solo se usa cuando la persona lo elige.

### Una herramienta por dentro
Cada herramienta tiene tres datos:
- `name`: cómo se la llama.
- `description`: para qué sirve y cuándo usarla.
- `inputSchema`: qué argumentos acepta, en JSON Schema (tipos, obligatorios, mínimos).

**El modelo decide si usar una herramienta leyendo su descripción y su esquema.** No ve el código. Por eso son la parte más importante de tu diseño: una descripción vaga ("hace cosas con productos") hace que el agente la use mal o no la use; una clara ("devuelve las unidades disponibles de un producto dado su código; no modifica nada") hace que la use bien. Pensá la descripción como el texto que le escribirías a un colega nuevo.

El resultado de una herramienta es una lista `content` (texto, imagen, audio, enlaces) y opcionalmente `structuredContent`, con el dato tipado.

### Dos clases de error
- **De protocolo:** herramienta inexistente, mensaje mal armado. Son errores JSON-RPC.
- **De ejecución:** la herramienta corrió y falló (argumento fuera de rango, producto inexistente). Se devuelve como un resultado normal con `"isError": true`.

La razón de la segunda forma es de diseño: el modelo **ve el error y puede corregirse** (reintentar con otro argumento). Un error de protocolo suele cortar el intento. Por eso un buen servidor devuelve mensajes de error claros ("la cantidad debe ser mayor a 0") y no trazas ilegibles.

## 5. Una conversación completa, paso a paso
Esto es lo que ocurre cuando le pedís al agente "¿cuántas sillas hay?", y es lo que reproduce `ejemplos/dialogo-jsonrpc/` con `curl`.

```text
① cliente ─ initialize {versión, capacidades} ───────────►  servidor
   cliente ◄─ {versión acordada, capacidades, nombre} ─────
② cliente ─ notifications/initialized ────────────────────►  (aviso, sin respuesta)
③ cliente ─ tools/list ───────────────────────────────────►
   cliente ◄─ [ stock, reponer ] con descripciones y esquemas
④ (el host le muestra esa lista al modelo junto con tu pregunta)
   (el modelo responde: "quiero usar stock con sku=SILLA")
⑤ cliente ─ tools/call {name: stock, arguments: {sku: SILLA}} ►
   cliente ◄─ {content: [{type: text, text: "12"}], isError: false}
⑥ (el host le entrega "12" al modelo, que redacta: "Hay 12 sillas.")
```

1. **initialize:** cada lado declara qué versión del protocolo habla y qué capacidades ofrece. El servidor responde con las suyas y su nombre. Con HTTP, la respuesta trae una cabecera de sesión que el cliente debe repetir.
2. **initialized:** aviso de que el cliente está listo. Antes de esto no se puede operar.
3. **tools/list:** el cliente descubre qué existe. **Las herramientas no están "grabadas" en el cliente**: se descubren en cada conexión, por eso podés agregar una herramienta al servidor sin tocar el agente.
4. y 6. ocurren **dentro del host**, no en MCP: el modelo decide, el host actúa.
5. **tools/call:** la ejecución real, con los argumentos que eligió el modelo.

En la prueba con el servidor de inventario, el último mensaje fue:
```json
{"jsonrpc":"2.0","id":3,"result":{"content":[{"text":"12","type":"text"}],"isError":false,"structuredContent":{"result":12}}}
```

### Cosas que se ven al romper el orden
- Llamar `tools/list` **sin** hacer antes `initialize` hizo que ese servidor respondiera `Bad Request: Missing session ID`. Cada servidor decide cuán estricto es: el servidor de ejemplo del SDK de TypeScript, en cambio, aceptó un `tools/call` directo.
- Llamar una herramienta con un argumento fuera del esquema devuelve un error de validación, no un resultado.

## 6. Versiones
El sitio de MCP lista revisiones: `2024-11-05`, `2025-03-26`, `2025-06-18`, `2025-11-25` y `2026-07-28`. La `2026-07-28` quita el handshake `initialize` y las sesiones a nivel de protocolo. El servidor FastMCP 4.2.11 usado en los ejemplos respondió con `2025-11-25`. Consecuencia: **no des por hecho que existe `initialize`**; mirá qué versión negocian tus dos extremos.

## 7. Lo que un servidor puede pedirle al cliente
El flujo normal es cliente → servidor, pero hay pedidos en el otro sentido:
- **Elicitation:** el servidor le pide un dato a la persona (un formulario) a través del host. Nunca debe usarse para contraseñas o claves.
- **Sampling** y **roots**: la revisión `2026-07-28` los marca como deprecados.

## 8. Transportes: cómo viajan los mensajes

**stdio (entrada y salida estándar).** El host lanza tu servidor como un subproceso y se hablan por los canales estándar del proceso, un JSON por línea. Es lo más simple y lo que usa Claude Code para servidores locales. **Regla de oro:** el servidor no puede escribir nada que no sea un mensaje MCP en stdout. Un `print("depurando")` olvidado **rompe la conexión**, porque el cliente intenta leerlo como mensaje. Para logs se usa stderr.

**HTTP en streaming.** El servidor expone un único endpoint (por ejemplo `/mcp`); cada mensaje es un POST, y el cliente debe aceptar `application/json` y `text/event-stream`. Es el transporte para servidores remotos y el que necesitás para **n8n, que no habla stdio**. Un servidor local por HTTP debería escuchar solo en `127.0.0.1`.

**HTTP+SSE** (de 2024-11-05) está deprecado: no lo uses en proyectos nuevos.

Cuál elegir: **stdio** si lo lanza un agente en tu misma máquina; **HTTP** si lo va a llamar n8n, otra máquina o varios clientes a la vez.

## 9. Seguridad: el servidor es código que actúa por vos
Un servidor MCP no es un documento: es un programa. Puntos que la documentación enfatiza:
- **Una persona debe poder negar** la ejecución de una herramienta. Por eso los hosts piden aprobación.
- Un servidor local por HTTP debe **validar la cabecera `Origin`**, para que una página web cualquiera no pueda hablarle.
- Para servidores remotos, la autorización usa **OAuth 2.1**, y el servidor nunca debe aceptar tokens emitidos para otro servicio.
- Las **anotaciones** de una herramienta ("solo lectura") son una pista, **no una garantía**, si el servidor no es confiable.
- Las `instructions` de un servidor son una sugerencia al modelo; los límites reales se imponen en el código.

Criterio práctico: instalar un servidor MCP ajeno es como instalar un programa. Preguntate quién lo escribió, qué puede hacer y si tiene acceso a datos que no querés exponer.

## 10. Cuándo MCP y cuándo no
- **Sí:** una capacidad que querés usar desde varios programas, o que un agente debe descubrir y combinar con otras.
- **Quizá no:** una acción puntual que un script resuelve sin que ningún agente intervenga; ahí un script o un nodo de n8n alcanza.
- **Alternativa para agentes de código:** una skill con un script (ver *Skills y AGENTS.md*) es más simple si solo la usa un agente y no hace falta un proceso aparte.

## 11. Cómo se conecta con el resto del repo
- Construir un servidor: *FastMCP* (Python) y *SDK de TypeScript para MCP* (TypeScript).
- Probarlo sin un agente: *MCP Inspector*.
- Agregarle interfaz: *MCP Apps*.
- Usarlo desde Claude Code: los conceptos de *Claude Code*.
- Consumirlo o exponerlo desde n8n: los conceptos de *n8n*, sección 9.
- Comparar con la comunicación entre agentes: *A2A (Agent2Agent)*.

## Siguiente paso
Corré `ejemplos/dialogo-jsonrpc/` y mirá cada mensaje. Después, `practica.md`.

## Ver también
- [Uso de herramientas (tool use)](../../fundamentos/tool-use/README.md)
- [Skills y AGENTS.md](../../agentes/skills-agents-md/README.md)
- [FastMCP](../fastmcp/README.md)
- [SDK de TypeScript para MCP](../mcp-typescript-sdk/README.md)
- [MCP Inspector](../mcp-inspector/README.md)
- [MCP Apps](../mcp-apps/README.md)
- [Los conceptos de Claude Code](../../agentes/claude-code/conceptos.md)
- [Los conceptos de n8n](../../automatizacion/n8n/conceptos.md)
- [A2A (Agent2Agent)](../a2a/README.md)
