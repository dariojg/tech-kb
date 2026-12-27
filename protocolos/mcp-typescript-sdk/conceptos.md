# Conceptos del SDK de TypeScript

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
