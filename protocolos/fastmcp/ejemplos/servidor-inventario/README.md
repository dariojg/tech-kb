# Servidor MCP de inventario

## Escenario
Un pequeño negocio quiere que un agente pueda consultar y reponer el stock sin tocar una planilla. El servidor expone eso como herramientas.

## Qué contiene `servidor.py`
- `stock(sku)`: herramienta; devuelve unidades (0 si no existe).
- `reponer(sku, cantidad)`: herramienta; suma unidades. `cantidad` debe estar entre 1 y 1000.
- `inventario://{sku}`: recurso con la ficha de texto.
- `reporte(sku)`: prompt.

## Requisitos
```bash
uv venv .venv && uv pip install --python .venv/bin/python fastmcp
```
Probado con FastMCP 4.2.11 y Python 3.12.

## Probarlo
```bash
.venv/bin/python cliente.py                               # en memoria
.venv/bin/python servidor.py --http &                     # HTTP en :8765
.venv/bin/python cliente.py http://127.0.0.1:8765/mcp     # contra el servidor real
```

## Qué se ve
```text
herramientas: ['stock', 'reponer']
esquema de reponer: {'sku': {...}, 'cantidad': {'description': 'Unidades a sumar', 'maximum': 1000, 'minimum': 1, 'type': 'integer'}}
stock SILLA: 12
reponer: {'sku': 'MESA', 'stock': 8}
recurso: LAMPARA: 0 unidades
cantidad=0 rechazada: ToolError
```
La salida fue idéntica en memoria y por HTTP.

## Conectarlo a Claude Code
```bash
claude mcp add inventario -- /ruta/.venv/bin/python /ruta/servidor.py
```

## Variaciones
- Agregá una herramienta `vender` que reste stock y falle si no alcanza.
- Guardá `STOCK` en un archivo JSON.
- Mirá el diálogo crudo con el ejemplo «dialogo-jsonrpc» de *MCP (Model Context Protocol)*.

## Ver también
- [El ejemplo «dialogo-jsonrpc» de MCP (Model Context Protocol)](../../../mcp/ejemplos/dialogo-jsonrpc/README.md)
