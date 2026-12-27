# Quick start: MCP Inspector

Objetivo: probar un servidor MCP sin ningún agente.

## Requisitos
Node.js (para `npx`) y un servidor MCP funcionando. Para el hola mundo, el del repositorio:
```bash
cd protocolos/fastmcp/ejemplos/servidor-inventario
uv venv .venv && uv pip install --python .venv/bin/python fastmcp
.venv/bin/python servidor.py --http &
```

## 1. Listar las herramientas
```bash
npx @modelcontextprotocol/inspector --cli http://127.0.0.1:8765/mcp \
    --transport http --method tools/list
```
Ves `stock` y `reponer`, con su descripción y esquema: lo que vería el modelo.

## 2. Hola mundo: llamar una herramienta
```bash
npx @modelcontextprotocol/inspector --cli http://127.0.0.1:8765/mcp \
    --transport http --method tools/call --tool-name stock --tool-arg sku=SILLA
```
Resultado:
```json
{ "content": [{ "type": "text", "text": "12" }], "structuredContent": { "result": 12 }, "isError": false }
```

## 3. Modo web
```bash
npx @modelcontextprotocol/inspector
```
Abre una interfaz en el navegador: elegí el transporte, pegá la URL y probá las herramientas con formularios.

## Siguiente paso
`conceptos.md` y `practica.md`.
