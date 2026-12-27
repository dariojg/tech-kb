# Diálogo JSON-RPC crudo con un servidor MCP

## Escenario
Antes de usar un agente conviene ver qué se dicen cliente y servidor. Este script habla con un servidor MCP por HTTP usando solo `curl`.

## Requisito
Un servidor por HTTP. Usá el de el ejemplo «servidor-inventario» de *FastMCP* con `--http`.

## Correrlo
```bash
python servidor.py --http &          # en fastmcp/ejemplos/servidor-inventario
./dialogo.sh http://127.0.0.1:8765/mcp
```

## Qué hace cada paso
1. **initialize:** el cliente declara versión y capacidades. El servidor responde con las suyas y con su nombre. La respuesta trae la cabecera `mcp-session-id`, que el script guarda.
2. **notifications/initialized:** aviso sin respuesta; recién ahora se puede operar.
3. **tools/list:** el servidor describe sus herramientas.
4. **tools/call:** se llama a `stock` con `{"sku": "SILLA"}`.

## Qué se ve
El servidor responde en formato de eventos (`event: message` y `data: {...}`). El último paso devuelve:
```json
{"jsonrpc":"2.0","id":3,"result":{"content":[{"text":"12","type":"text"}],"isError":false,"structuredContent":{"result":12}}}
```

## Variaciones
- Saltá el paso 1 y llamá a `tools/list`: el servidor responde `Bad Request: Missing session ID`.
- Llamá a `reponer` con `"cantidad": 0` y mirá el error de validación.
- Pedí `resources/read` con `"uri": "inventario://silla"`.

## Ver también
- [El ejemplo «servidor-inventario» de FastMCP](../../../fastmcp/ejemplos/servidor-inventario/README.md)
