# Quick start: FastMCP

Objetivo: publicar una función de Python como herramienta MCP y llamarla.

## Requisitos
Python y `uv`.

## 1. Instalar
```bash
uv venv .venv && uv pip install --python .venv/bin/python fastmcp
.venv/bin/fastmcp version
```

## 2. Hola mundo: tu primer servidor
Guardá esto como `hola.py`:
```python
from fastmcp import FastMCP

mcp = FastMCP("Hola")

@mcp.tool
def saludar(nombre: str) -> str:
    """Saluda a una persona por su nombre."""
    return f"Hola, {nombre}"

if __name__ == "__main__":
    mcp.run()
```

## 3. Llamarlo desde un cliente (en memoria, sin red)
Guardá esto como `probar.py` en la misma carpeta:
```python
import asyncio
from fastmcp import Client
from hola import mcp

async def main():
    async with Client(mcp) as c:
        print([t.name for t in await c.list_tools()])
        r = await c.call_tool("saludar", {"nombre": "Ana"})
        print(r.data)

asyncio.run(main())
```
```bash
.venv/bin/python probar.py
```
Resultado: `['saludar']` y `Hola, Ana`.

## 4. Servirlo por HTTP
```bash
.venv/bin/fastmcp run hola.py --transport http --port 8765
```
Endpoint: `http://127.0.0.1:8765/mcp`. Probalo con el Inspector (el quick start de *MCP Inspector*).

## Siguiente paso
`conceptos.md` y `ejemplos/servidor-inventario/`.

## Ver también
- [El quick start de MCP Inspector](../mcp-inspector/quickstart.md)
