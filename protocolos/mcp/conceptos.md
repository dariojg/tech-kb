# Conceptos de MCP

## 1. Tres participantes
- **Host:** la aplicación de IA (Claude Code, un flujo de n8n). Coordina uno o más clientes.
- **Cliente:** componente del host que mantiene **una** conexión con **un** servidor.
- **Servidor:** programa que ofrece contexto o capacidades. Puede correr en tu máquina o remoto.

```text
Host (Claude Code)
 ├─ cliente 1 ──► servidor "inventario"
 └─ cliente 2 ──► servidor "archivos"
```

## 2. Dos capas
- **Datos:** mensajes JSON-RPC 2.0: qué se puede pedir y qué se responde.
- **Transporte:** cómo viajan esos mensajes. Los dos estándar son **stdio** y **HTTP en streaming**.

JSON-RPC es simple: un pedido lleva `id`, `method` y `params`; la respuesta repite el `id` y trae `result` o `error`. Una notificación no lleva `id` ni espera respuesta.

## 3. Lo que un servidor puede ofrecer: tres primitivas

| Primitiva | Quién decide usarla | Para qué |
|---|---|---|
| **Herramientas** (tools) | El modelo | Acciones: consultar stock, enviar un mensaje. |
| **Recursos** (resources) | La aplicación | Datos con una URI: un archivo, una ficha. |
| **Prompts** | La persona | Plantillas de pedido reutilizables. |

Esa distinción importa: una herramienta la invoca el modelo por su cuenta; un prompt lo elige el usuario.

### Una herramienta por dentro
Cada herramienta tiene `name`, una `description` y un `inputSchema` (JSON Schema). **El modelo decide si usarla leyendo esa descripción y ese esquema**, así que son la parte más importante de tu diseño. El resultado es una lista `content` (texto, imagen, audio, enlaces) y opcionalmente `structuredContent`.

Hay dos clases de error: los de protocolo (herramienta inexistente, argumentos inválidos), y los de ejecución, que se devuelven como resultado normal con `"isError": true` para que el modelo pueda corregirse.

## 4. Ciclo de una conversación (versión 2025-11-25)
```text
cliente ─ initialize ───────────────►  servidor
cliente ◄─ capacidades, serverInfo ──
cliente ─ notifications/initialized ─►
cliente ─ tools/list ───────────────►
cliente ◄─ [stock, reponer] ─────────
cliente ─ tools/call stock {SILLA} ─►
cliente ◄─ "12" ─────────────────────
```
Lo corriste de verdad en `ejemplos/dialogo-jsonrpc/`.

**Versiones.** La revisión más nueva que lista el sitio es `2026-07-28`; también figuran `2025-11-25`, `2025-06-18`, `2025-03-26` y `2024-11-05`. La `2026-07-28` quita el handshake `initialize` y las sesiones a nivel de protocolo. El servidor FastMCP 4.2.11 usado en los ejemplos respondió con `2025-11-25`. Antes de depender de `initialize`, mirá qué versión negocian tus dos extremos.

## 5. Transportes

**stdio.** El cliente lanza el servidor como subproceso y se hablan por entrada y salida estándar, un JSON por línea. Regla de oro: **el servidor no puede escribir nada que no sea un mensaje MCP en stdout**. Un `print()` de depuración rompe la conexión. Para logs, usar stderr.

**HTTP en streaming.** El servidor expone un único endpoint (por ejemplo `/mcp`). Cada mensaje es un POST; el cliente debe aceptar `application/json` y `text/event-stream`. Es el transporte para servidores remotos y el que necesitás para n8n, que no habla stdio.

**HTTP+SSE** (el transporte de 2024-11-05) está deprecado; no lo uses en proyectos nuevos.

## 6. Qué puede pedir un servidor al cliente
- **Elicitation:** pedirle un dato a la persona (un formulario). Nunca para contraseñas o claves.
- **Sampling** y **roots**: la revisión `2026-07-28` los marca como deprecados.

## 7. Seguridad
Puntos que la documentación enfatiza:
- Debe haber una persona que pueda negar la ejecución de herramientas.
- Un servidor local con HTTP debe validar la cabecera `Origin` y conviene que escuche solo en `127.0.0.1`.
- Para servidores remotos, la autorización usa OAuth 2.1. El servidor nunca debe aceptar tokens emitidos para otro servicio.
- Las anotaciones de una herramienta no son confiables si el servidor no lo es.
- Las `instructions` de un servidor son una sugerencia; los límites reales se imponen en el código.

## 8. Cómo se conecta con lo demás de este repo
- Construir un servidor: `../fastmcp/`.
- Probarlo sin un agente: `../mcp-inspector/`.
- Usarlo desde Claude Code: `agentes/claude-code/conceptos.md`.
- Consumirlo o exponerlo desde n8n: `automatizacion/n8n/conceptos.md`, sección 8.
