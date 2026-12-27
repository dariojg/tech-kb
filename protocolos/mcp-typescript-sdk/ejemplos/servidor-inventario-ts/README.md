# Servidor de inventario en TypeScript

## Escenario
El mismo inventario de el ejemplo «servidor-inventario» de *FastMCP*, ahora en TypeScript. Sirve para comparar los dos enfoques con el mismo problema.

## Archivos
- `src/servidor.ts`: servidor por stdio con `stock` y `reponer`.
- `src/servidor-http.ts`: el mismo `stock` por HTTP en `http://127.0.0.1:3000/mcp`.
- `src/cliente.ts`: cliente que lanza el servidor stdio y lo prueba.

## Correrlo
```bash
npm install
npx tsx src/cliente.ts
```
Salida:
```text
herramientas: [ 'stock', 'reponer' ]
stock SILLA: [ { type: 'text', text: '12' } ]
reponer: [ { type: 'text', text: 'MESA: 8' } ]
cantidad=0 -> isError: true [{"type":"text","text":"Input validation error: Invalid arguments for tool reponer: cantid...
```

## Por HTTP
```bash
npx tsx src/servidor-http.ts &
curl -s -X POST http://127.0.0.1:3000/mcp \
  -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"stock","arguments":{"sku":"MESA"}}}'
```
Respuesta: `{"result":{"content":[{"type":"text","text":"3"}]},"jsonrpc":"2.0","id":1}`. El Inspector también lo lista (ver `protocolos/mcp-inspector/`).

## Variaciones
- Agregá `outputSchema` y devolvé `structuredContent`.
- Agregá un recurso con `registerResource`.
- Sumá una tercera herramienta `vender`.

## Ver también
- [El ejemplo «servidor-inventario» de FastMCP](../../../fastmcp/ejemplos/servidor-inventario/README.md)
