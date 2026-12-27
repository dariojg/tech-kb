# Conceptos del SDK de TypeScript

## 0. El escenario
Tu proyecto ya está en TypeScript, o tu equipo no usa Python, y querés exponer una función tuya (consultar un inventario, buscar un cliente) a un agente. Un servidor MCP es el formato para hacerlo: el agente descubre la función, entiende sus argumentos y la llama (ver `../mcp/`). El SDK oficial de TypeScript es la biblioteca que se ocupa de hablar el protocolo, para que vos solo escribas la función.

## 0.1 Cómo funciona por dentro
```text
Agente (cliente MCP) ◄── JSON-RPC por stdio o HTTP ──► Tu proceso
                                                         │
                                                  McpServer (el SDK)
                                                         │  ① recibe tools/call {nombre, argumentos}
                                                         │  ② valida los argumentos contra el esquema (Zod)
                                                         │  ③ si son válidos, ejecuta TU función
                                                         ▼  ④ empaqueta el resultado como respuesta
                                                    registerTool('stock', ...)
```
Vos escribís tres cosas por herramienta: su nombre, su descripción con el esquema de argumentos, y la función. Todo lo demás (el handshake `initialize`, `tools/list`, los errores del protocolo, el transporte) lo hace el SDK. El **esquema** cumple doble función: valida lo que llega y es lo que ve el modelo para saber cómo llamar la herramienta; por eso la descripción de cada campo importa tanto.

## 0.2 Un recorrido típico
1. Instalás el SDK y Zod (el `package.json` es de módulos ES).
2. Creás un `McpServer` y registrás la herramienta `stock`.
3. Lo servís por **stdio** si lo va a lanzar un agente local (Claude Code, opencode), o por **HTTP** si lo va a llamar n8n u otro servicio.
4. Lo probás con el MCP Inspector (`../mcp-inspector/`) antes de conectar ningún agente.
5. Lo conectás al agente y le pedís algo que requiera la herramienta.

## 1. Mismo problema, otra herramienta
`../fastmcp/` genera el esquema desde los tipos de Python. Acá el esquema se escribe explícitamente con **Zod** y la herramienta se registra con `registerTool`:

```ts
server.registerTool(
  'stock',
  {
    description: 'Devuelve las unidades disponibles de un producto.',
    inputSchema: z.object({ sku: z.string().describe('Codigo del producto') })
  },
  async ({ sku }) => ({ content: [{ type: 'text', text: '12' }] })
);
```
Tres partes: el **nombre**, la **configuración** (descripción y esquema, lo que ve el modelo) y la **función** que se ejecuta. Los argumentos llegan ya validados.

## 2. Resultados y errores
Una herramienta devuelve `content`, una lista de bloques tipados (`text`, entre otros). Cuando los argumentos no cumplen el esquema, el SDK devuelve un resultado con `isError: true` y el mensaje `Input validation error...`; se probó con `cantidad: 0` y el mínimo 1. Una herramienta inexistente, en cambio, es un error de protocolo que lanza una excepción en el cliente.

Para datos tipados, `outputSchema` más `structuredContent` en el resultado.

## 3. Dos formas de servir

**stdio:**
```ts
void serveStdio(crearServidor);
```
`crearServidor` es una función que devuelve un `McpServer`. Nada de `console.log`: va `console.error`.

**HTTP:**
```ts
const handler = createMcpHandler(() => { /* devuelve un McpServer */ });
const app = createMcpExpressApp();
app.all('/mcp', (req, res) => void toNodeHandler(handler)(req, res, req.body));
```
La fábrica corre **una vez por pedido**, así que el servidor no guarda estado en memoria entre llamadas; el estado va afuera (en el ejemplo, una constante a nivel de módulo). Por defecto escucha solo en `127.0.0.1` y valida `Host` y `Origin`.

Probado: un `POST` directo a `tools/call` respondió sin hacer `initialize` antes, a diferencia de FastMCP, que exigió sesión. Cada servidor decide.

## 4. El cliente
```ts
const client = new Client({ name: 'cliente', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'npx', args: ['tsx', 'src/servidor.ts'] }));
const { tools } = await client.listTools();
const r = await client.callTool({ name: 'stock', arguments: { sku: 'silla' } });
await client.close();   // en un finally
```
`connect` lanza el servidor y hace el handshake.

## 5. Módulos ES y Node
El SDK es solo ES modules: el `package.json` lleva `"type": "module"`. La guía de primer servidor pide Node 20 o superior; el tutorial del sitio pide Node 24. Se probó con Node 26.

## 6. FastMCP o SDK de TypeScript
| | FastMCP | SDK TypeScript |
|---|---|---|
| Esquema | desde tipos y docstrings | Zod explícito |
| Lenguaje | Python | TypeScript |
| Cliente en memoria para pruebas | sí (`Client(servidor)`) | se prueba por stdio o HTTP |

Elegí según el lenguaje del resto del proyecto.

## Siguiente paso
`ejemplos/servidor-inventario-ts/`.
