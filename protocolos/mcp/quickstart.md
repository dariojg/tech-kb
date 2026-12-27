# Quick start: MCP

Objetivo: ver con tus ojos una conversación MCP completa, mensaje por mensaje.

## Requisitos
Python y `uv`, y el servidor de ejemplo de FastMCP.

## 1. Levantar un servidor MCP
```bash
cd protocolos/fastmcp/ejemplos/servidor-inventario
uv venv .venv && uv pip install --python .venv/bin/python fastmcp
.venv/bin/python servidor.py --http &
```
Queda escuchando en `http://127.0.0.1:8765/mcp`.

## 2. Hola mundo: la conversación a mano
```bash
cd protocolos/mcp/ejemplos/dialogo-jsonrpc
./dialogo.sh http://127.0.0.1:8765/mcp
```
El script hace, con `curl`: `initialize`, `notifications/initialized`, `tools/list` y `tools/call` de `stock` con `SILLA`. El último mensaje devuelve:
```json
{"jsonrpc":"2.0","id":3,"result":{"content":[{"text":"12","type":"text"}],"isError":false,"structuredContent":{"result":12}}}
```

## 3. Apagar el servidor
```bash
ss -ltnp | grep ':8765'     # buscá el PID y hacé kill <PID>
```

## Siguiente paso
`conceptos.md`; para construir tu propio servidor, el quick start de *FastMCP*.

## Ver también
- [El quick start de FastMCP](../fastmcp/quickstart.md)
