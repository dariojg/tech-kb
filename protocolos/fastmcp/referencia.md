# Referencia de FastMCP

## Instalación
```bash
uv add fastmcp        # o: pip install fastmcp
fastmcp version
```
Para producción conviene fijar la versión (la documentación advierte que `fastmcp>=4.0.0` puede traer cambios incompatibles). Si al actualizar con pip desde 3.3 falta algo, la documentación sugiere `pip install --force-reinstall fastmcp`.

## Decoradores
| Decorador | Argumentos útiles |
|---|---|
| `@mcp.tool` | `name`, `description`, `title`, `tags`, `annotations`, `timeout` |
| `@mcp.resource("uri")` | `name`, `description`, `mime_type`, `tags` |
| `@mcp.prompt` | `name`, `description` |
| `@mcp.custom_route("/health", methods=["GET"])` | Rutas HTTP extra. |

## Plantillas de recursos
`{x}` un segmento; `{x*}` varios segmentos; `{?x}` parámetro opcional con valor por defecto.

## Ejecución
| Opción de `fastmcp run` | Por defecto |
|---|---|
| `--transport`, `-t` | `stdio` (`http`, `sse`) |
| `--host` | `127.0.0.1` |
| `--port`, `-p` | `8000` |
| `--path` | `/mcp` (http), `/sse` (sse) |

`--reload` recarga al cambiar el archivo. Opciones para el servidor, después de `--`.

## Cliente
```python
Client(servidor)                 # en memoria
Client("http://host:8765/mcp")   # HTTP
Client(Path("servidor.py"))      # lanza por stdio
await c.list_tools(); await c.call_tool(nombre, args)
await c.read_resource(uri); await c.get_prompt(nombre, args)
```
En objetos de herramienta, el esquema está en `.input_schema`.

## Context
`ctx.info`, `ctx.debug`, `ctx.warning`, `ctx.error`, `ctx.report_progress`, `ctx.elicit`.
