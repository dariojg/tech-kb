# Conceptos del SDK de TypeScript para MCP

## 1. El problema que resuelve
Tu proyecto ya está en TypeScript, o tu equipo no usa Python, y querés exponer una función tuya (consultar un inventario, buscar un cliente) para que un agente la use. El formato para hacerlo es un servidor MCP (ver *MCP (Model Context Protocol)*), pero hablar el protocolo a mano exige manejar mensajes JSON-RPC, el handshake, la lista de herramientas y la validación de argumentos.

El SDK oficial de TypeScript es la biblioteca que se ocupa del protocolo para que vos escribas solo la función. Es el equivalente de FastMCP (*FastMCP*) para TypeScript; el protocolo es el mismo y un cliente no distingue en qué lenguaje está hecho un servidor.

## 2. Cómo funciona por dentro
```text
Agente (cliente MCP) ◄── JSON-RPC por stdio o HTTP ──► Tu proceso
                                                         │
                                                  McpServer (el SDK)
                                                         │ ① recibe tools/call {nombre, argumentos}
                                                         │ ② valida los argumentos contra el esquema (Zod)
                                                         │ ③ si son válidos, ejecuta TU función
                                                         ▼ ④ empaqueta el resultado en el formato del protocolo
```
Escribís tres cosas por herramienta: su **nombre**, su **configuración** (descripción y esquema de argumentos) y la **función**. Todo lo demás (el handshake `initialize`, `tools/list`, los errores del protocolo, el transporte) lo hace el SDK.

El **esquema** cumple doble función: valida lo que llega y es lo que **ve el modelo** para saber cómo llamar a la herramienta. Por eso la descripción de cada campo importa tanto.

## 3. Registrar una herramienta
La diferencia con FastMCP: acá el esquema **se escribe explícitamente** con **Zod** (una biblioteca de validación), en lugar de inferirse de los tipos de una función.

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
Los argumentos llegan **ya validados y tipados** a la función. `.describe()` en cada campo es la forma de explicarle al modelo qué va ahí; usalo siempre.

## 4. Resultados y errores
Una herramienta devuelve `content`, una lista de bloques tipados (`text`, entre otros). Para datos tipados, se agrega `outputSchema` y `structuredContent` en el resultado.

Dos clases de error (ver los conceptos de *MCP (Model Context Protocol)*, sección 4):
- Si los argumentos **no cumplen el esquema**, el SDK devuelve un resultado con `isError: true` y el mensaje `Input validation error...`. Se probó con `cantidad: 0` y el mínimo 1. El modelo ve el error y puede corregirse.
- Una herramienta **inexistente** es un error de protocolo y lanza una excepción en el cliente.

## 5. Dos formas de servir

**stdio** (lo lanza un agente local):
```ts
void serveStdio(crearServidor);
```
`crearServidor` es una función que devuelve un `McpServer`. **Nada de `console.log`**: contamina el canal del protocolo; los logs van por `console.error`.

**HTTP** (para n8n, otra máquina o varios clientes):
```ts
const handler = createMcpHandler(() => { /* devuelve un McpServer */ });
const app = createMcpExpressApp();
app.all('/mcp', (req, res) => void toNodeHandler(handler)(req, res, req.body));
```
La fábrica corre **una vez por pedido**, así que **el servidor no guarda estado en memoria entre llamadas**; el estado va afuera (en el ejemplo, una constante a nivel de módulo). Por defecto escucha solo en `127.0.0.1` y valida `Host` y `Origin`, que protege de que una página web cualquiera le hable.

Probado: un `POST` directo a `tools/call` respondió **sin** hacer `initialize` antes, a diferencia de FastMCP, que exigió sesión. Cada servidor decide cuán estricto es; no asumas.

## 6. El cliente: probar tu servidor desde código
```ts
const client = new Client({ name: 'cliente', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'npx', args: ['tsx', 'src/servidor.ts'] }));
const { tools } = await client.listTools();
const r = await client.callTool({ name: 'stock', arguments: { sku: 'silla' } });
await client.close();   // en un finally
```
`connect` lanza el servidor y hace el handshake. Cerrar en un `finally` evita dejar procesos huérfanos. Es la forma de **probar tus herramientas con código**, sin un modelo de por medio, igual que el cliente en memoria de FastMCP. También podés usar el MCP Inspector (*MCP Inspector*).

## 7. Módulos ES y versión de Node
El SDK es solo ES modules: el `package.json` lleva `"type": "module"`. La guía de primer servidor pide Node 20 o superior; el tutorial del sitio pide Node 24. Se probó con Node 26. Un error de "cannot use import" casi siempre es falta de `"type": "module"`.

## 8. FastMCP o SDK de TypeScript
| | FastMCP | SDK TypeScript |
|---|---|---|
| Esquema | desde tipos y docstrings | Zod explícito |
| Lenguaje | Python | TypeScript |
| Cliente en memoria para pruebas | sí (`Client(servidor)`) | se prueba por stdio o HTTP |

Elegí según el lenguaje del resto del proyecto: el protocolo es el mismo.

## Siguiente paso
`ejemplos/servidor-inventario-ts/` y `practica.md`.

## Ver también
- [MCP (Model Context Protocol)](../mcp/README.md)
- [FastMCP](../fastmcp/README.md)
- [Los conceptos de MCP (Model Context Protocol)](../mcp/conceptos.md)
- [MCP Inspector](../mcp-inspector/README.md)
