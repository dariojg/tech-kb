# Referencia del SDK de TypeScript

## Instalación
```bash
npm pkg set type=module
npm install @modelcontextprotocol/server @modelcontextprotocol/client zod
npm install -D tsx typescript
```
Para HTTP con Express: `@modelcontextprotocol/express`, `@modelcontextprotocol/node` y `express`. También hay adaptadores para Hono y Fastify.

## API principal
| Pieza | Paquete |
|---|---|
| `McpServer`, `createMcpHandler` | `@modelcontextprotocol/server` |
| `serveStdio` | `@modelcontextprotocol/server/stdio` |
| `createMcpExpressApp` | `@modelcontextprotocol/express` |
| `toNodeHandler` | `@modelcontextprotocol/node` |
| `Client` | `@modelcontextprotocol/client` |
| `StdioClientTransport` | `@modelcontextprotocol/client/stdio` |

Métodos: `server.registerTool(nombre, config, fn)`, `server.registerResource(...)`, `client.listTools()`, `client.callTool({name, arguments})`.

## Esquemas
Zod v4 (`import * as z from 'zod/v4'`); el README indica que se acepta cualquier librería compatible con Standard Schema.

## Probar con el Inspector
`npx @modelcontextprotocol/inspector npx tsx src/servidor.ts`
