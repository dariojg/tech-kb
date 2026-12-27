# Conceptos de FastMCP

## 0. El escenario
Tenés una función de Python que consulta el stock de un producto. Querés que cualquier agente (Claude Code, opencode, n8n) pueda usarla sin que cada uno necesite código propio. El protocolo para eso es MCP (ver `../mcp/`), pero implementarlo a mano exige manejar mensajes JSON-RPC, validar argumentos y describir la función en un formato exacto. FastMCP es la biblioteca de Python que **hace todo eso a partir de tu función**: le ponés un decorador y ya es una herramienta MCP.

## 0.1 Cómo funciona por dentro
```text
@mcp.tool
def stock(sku: str) -> int:
    """Unidades disponibles de un producto."""
        │
        ▼ FastMCP lee: el nombre, la docstring, los tipos de los parámetros y del resultado
        │
        ▼ y fabrica la descripción que verá el modelo (nombre, descripción, esquema de argumentos)
```
- El **nombre** de la herramienta sale del nombre de la función.
- La **descripción** sale de la docstring: es lo que el modelo lee para decidir cuándo usarla. Una docstring vaga produce un agente que la usa mal.
- El **esquema de argumentos** sale de las anotaciones de tipo (`sku: str`). Esos tipos también validan lo que llega.
- Cuando un cliente llama la herramienta, FastMCP valida los argumentos, ejecuta tu función y empaqueta el resultado en el formato del protocolo.

## 0.2 Un recorrido típico
1. Escribís la función con tipos y una buena docstring.
2. La decorás y arrancás el servidor (`mcp.run()`).
3. La probás en memoria con `Client(servidor)` y con el MCP Inspector (`../mcp-inspector/`).
4. La servís por stdio para un agente local, o por HTTP para n8n.
5. Conectás el agente y le pedís algo que requiera la herramienta.

## 1. De función a herramienta
```python
from fastmcp import FastMCP

mcp = FastMCP("Mi servidor")

@mcp.tool
def saludar(nombre: str) -> str:
    """Saluda a una persona por su nombre."""
    return f"Hola, {nombre}"
```
FastMCP toma el nombre de la función como nombre de la herramienta, el docstring como descripción y los tipos como esquema. Lo que el modelo ve es:

```json
{ "name": "saludar", "description": "Saluda a una persona por su nombre.",
  "inputSchema": { "type": "object", "properties": { "nombre": {"type": "string"} }, "required": ["nombre"] } }
```
**Escribir bien el docstring es escribir bien la herramienta**, porque el modelo decide usándolo.

## 2. Cómo se enriquece el esquema
Sin default = obligatorio; con default = opcional. Descripciones por parámetro con `Annotated` y restricciones con `Field` de Pydantic:

```python
from typing import Annotated
from pydantic import Field

@mcp.tool
def reponer(
    sku: Annotated[str, Field(description="Codigo del producto")],
    cantidad: Annotated[int, Field(description="Unidades a sumar", ge=1, le=1000)],
) -> dict:
    ...
```
Probado: el esquema generado incluyó `minimum: 1` y `maximum: 1000`, y llamar con `cantidad=0` fue rechazado antes de ejecutar la función. Así se valida sin escribir código de validación.

También se aceptan modelos Pydantic, `Literal`, `Enum`, uniones y `T | None`. No se admiten funciones con `*args` ni `**kwargs`.

Por defecto la validación es flexible: la cadena `"10"` se convierte en `10`. Con `FastMCP(..., strict_input_validation=True)` se vuelve estricta.

## 3. Recursos: datos con URI
```python
@mcp.resource("inventario://{sku}")
def ficha(sku: str) -> str:
    return f"{sku.upper()}: ..."
```
La parte entre llaves es un parámetro de la función. Un `str` es texto, `bytes` es binario, un dict o lista se serializa como JSON. FastMCP 4 rechaza por defecto parámetros con `..`, rutas absolutas o bytes nulos.

## 4. Prompts: pedidos reutilizables
```python
@mcp.prompt
def reporte(sku: str) -> str:
    return f"Consulta el stock de {sku} y redacta un reporte."
```
Si devolvés `str`, es un mensaje de usuario; con una lista de `Message` armás una conversación.

## 5. Dos transportes
```python
mcp.run()                                              # stdio (por defecto)
mcp.run(transport="http", host="127.0.0.1", port=8765) # HTTP, endpoint /mcp
```
- **stdio:** lo lanza el cliente como subproceso. Es lo que usa Claude Code.
- **HTTP:** el servidor queda escuchando. Es lo que necesita n8n.

En ambos casos nada de `print()` en servidores stdio.

## 6. Cliente: probar sin agente
```python
async with Client(mcp) as c:                       # en memoria, sin red
    r = await c.call_tool("stock", {"sku": "SILLA"})
    print(r.data)                                  # 12
```
Si en vez del objeto servidor le pasás una URL (`Client("http://127.0.0.1:8765/mcp")`), prueba el servidor real. `result.data` es el valor de Python y `result.content` los bloques MCP. El cliente es solo asíncrono.

Esto permite **probar tus herramientas con código**, sin gastar una sola llamada a un modelo.

## 7. Context
Una herramienta puede pedir el contexto de la petición para registrar mensajes o informar progreso:
```python
from fastmcp.dependencies import CurrentContext
from fastmcp.server.context import Context

@mcp.tool
async def procesar(archivo: str, ctx: Context = CurrentContext()) -> str:
    await ctx.info(f"Procesando {archivo}")
    await ctx.report_progress(progress=50, total=100)
    return "listo"
```

## 8. Línea de comandos
```bash
fastmcp run servidor.py                              # stdio
fastmcp run servidor.py --transport http --port 9000
fastmcp dev inspector servidor.py                    # abre el Inspector
fastmcp install claude-code servidor.py
```
`fastmcp run` busca un objeto llamado `mcp`, `server` o `app` e ignora el bloque `if __name__ == "__main__"`.

## 9. Conectarlo a Claude Code
```bash
claude mcp add inventario -- uv run --with fastmcp fastmcp run servidor.py
```
Para HTTP, consultá `claude mcp add --help`.

## 10. Estado que se pierde
Un servidor stdio vive lo que dura la sesión del cliente. En el ejemplo, `STOCK` es un diccionario en memoria: se reinicia al reiniciar. Para persistir, guardá en un archivo o base de datos.

## Siguiente paso
`ejemplos/servidor-inventario/` y `../mcp-inspector/`.
