# Conceptos de FastMCP

## 1. El problema que resuelve
Tenés una función de Python que consulta el stock de un producto. Querés que cualquier agente (Claude Code, opencode, n8n) la pueda usar. El protocolo para eso es MCP (ver *MCP (Model Context Protocol)*), pero implementarlo a mano exige manejar mensajes JSON-RPC, hacer el handshake `initialize`, responder `tools/list` con un esquema exacto, validar los argumentos y empaquetar los resultados y errores en el formato correcto. Es mucho código que no tiene nada que ver con tu inventario.

FastMCP es una biblioteca de Python que **hace todo eso a partir de tu función**. Le ponés un decorador y la función queda publicada como herramienta MCP. Vos escribís la lógica; la biblioteca habla el protocolo.

## 2. Cómo funciona por dentro
```text
@mcp.tool
def stock(sku: str) -> int:
    """Unidades disponibles de un producto."""
    ...
        │
        ▼  FastMCP inspecciona la función: nombre, docstring, tipos de parámetros y de retorno
        │
        ▼  construye la descripción que verá el modelo:
           { name: "stock", description: "Unidades disponibles...", inputSchema: {sku: string, obligatorio} }
        │
        ▼  cuando llega un tools/call: valida los argumentos contra ese esquema,
           ejecuta tu función y empaqueta el resultado
```
Qué sale de dónde:
- **Nombre** de la herramienta = nombre de la función.
- **Descripción** = docstring. Es lo que el modelo lee para decidir cuándo usarla.
- **Esquema de argumentos** = anotaciones de tipo. También se usan para **validar**: si llega un texto donde se esperaba un entero, se rechaza antes de ejecutar tu función.

## 3. De función a herramienta
```python
from fastmcp import FastMCP

mcp = FastMCP("Mi servidor")

@mcp.tool
def saludar(nombre: str) -> str:
    """Saluda a una persona por su nombre."""
    return f"Hola, {nombre}"
```
Lo que el modelo ve:
```json
{ "name": "saludar", "description": "Saluda a una persona por su nombre.",
  "inputSchema": { "type": "object", "properties": { "nombre": {"type": "string"} }, "required": ["nombre"] } }
```
**Escribir bien el docstring es escribir bien la herramienta**: el modelo no ve tu código, solo esa descripción. Una docstring como "procesa datos" produce una herramienta que el agente no sabe cuándo usar; "devuelve las unidades disponibles de un producto dado su código; no modifica nada" le dice cuándo y qué esperar.

## 4. Enriquecer el esquema
Un parámetro sin valor por defecto es **obligatorio**; con valor por defecto, **opcional**. Para describir cada parámetro y limitar sus valores se usa `Annotated` con `Field` de Pydantic:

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
En la prueba, el esquema generado incluyó `minimum: 1` y `maximum: 1000`, y llamar con `cantidad=0` fue **rechazado antes de ejecutar la función**: se validó sin escribir una sola línea de validación. Es un buen hábito: poner los límites en el esquema, no dentro de la función, así el modelo también los ve y los respeta.

También se aceptan modelos Pydantic, `Literal`, `Enum`, uniones y `T | None`. No se admiten funciones con `*args` ni `**kwargs` (el esquema no podría describirlas).

Por defecto la validación es **flexible**: la cadena `"10"` se convierte en el entero `10`, porque los modelos a veces envían números como texto. Con `FastMCP(..., strict_input_validation=True)` se vuelve estricta.

## 5. Recursos y prompts: las otras dos primitivas
**Recursos** (datos con una dirección, que la aplicación agrega al contexto):
```python
@mcp.resource("inventario://{sku}")
def ficha(sku: str) -> str:
    return f"{sku.upper()}: ..."
```
La parte entre llaves es un parámetro de la función. Un `str` se entrega como texto, `bytes` como binario, un diccionario o lista se serializa como JSON. FastMCP 4 rechaza por defecto parámetros con `..`, rutas absolutas o bytes nulos, para evitar que alguien pida un archivo fuera de lo previsto.

**Prompts** (plantillas que elige la persona):
```python
@mcp.prompt
def reporte(sku: str) -> str:
    return f"Consulta el stock de {sku} y redacta un reporte."
```
Si devolvés `str`, es un mensaje de usuario; con una lista de `Message` armás una conversación.

Recordatorio de quién decide: la herramienta la usa **el modelo**, el recurso lo agrega **la aplicación**, el prompt lo elige **la persona** (ver los conceptos de *MCP (Model Context Protocol)*, sección 4).

## 6. Dos formas de servirlo
```python
mcp.run()                                              # stdio (por defecto)
mcp.run(transport="http", host="127.0.0.1", port=8765) # HTTP, endpoint /mcp
```
- **stdio:** el agente lanza tu programa como subproceso. Es lo que usa Claude Code. Nada de `print()` en el servidor: contamina el canal del protocolo.
- **HTTP:** el servidor queda escuchando. Es lo que necesita n8n, porque n8n no habla stdio.

Probado: el servidor HTTP del ejemplo exige la secuencia `initialize` antes de `tools/list`; saltearla devuelve `Missing session ID`.

## 7. Probar sin agente: el cliente
```python
async with Client(mcp) as c:                       # en memoria, sin red ni procesos
    r = await c.call_tool("stock", {"sku": "SILLA"})
    print(r.data)                                  # 12
```
Si en vez del objeto servidor le pasás una URL (`Client("http://127.0.0.1:8765/mcp")`), prueba el servidor real. `result.data` es el valor de Python y `result.content` son los bloques MCP. El cliente es solo asíncrono.

Esto importa mucho: permite **probar tus herramientas con código**, de forma repetible y sin gastar una sola llamada a un modelo. Probá primero la herramienta con el cliente; recién después conectá un agente. Si algo falla con el agente, ya sabés que la herramienta anda y el problema está en cómo se la describiste.

## 8. Context: hablarle al cliente mientras trabajás
Una herramienta que tarda puede pedir el contexto de la petición para informar qué está haciendo:
```python
from fastmcp.dependencies import CurrentContext
from fastmcp.server.context import Context

@mcp.tool
async def procesar(archivo: str, ctx: Context = CurrentContext()) -> str:
    await ctx.info(f"Procesando {archivo}")
    await ctx.report_progress(progress=50, total=100)
    return "listo"
```
Sirve para mensajes de registro y barras de progreso, y para otras funciones del protocolo.

## 9. La línea de comandos
```bash
fastmcp run servidor.py                              # stdio
fastmcp run servidor.py --transport http --port 9000
fastmcp dev inspector servidor.py                    # abre el MCP Inspector
fastmcp install claude-code servidor.py
```
`fastmcp run` busca en el archivo un objeto llamado `mcp`, `server` o `app`, e **ignora** el bloque `if __name__ == "__main__"`: si tenías código de arranque ahí, no se ejecuta.

## 10. Conectarlo a Claude Code
```bash
claude mcp add inventario -- uv run --with fastmcp fastmcp run servidor.py
```
Para el modo HTTP consultá `claude mcp add --help`. Una vez agregado, Claude Code lanza el servidor, hace el handshake, lista las herramientas y se las muestra al modelo.

## 11. El estado que se pierde
Un servidor stdio vive lo que dura la sesión del cliente. En el ejemplo, `STOCK` es un diccionario en memoria: **se reinicia cuando se reinicia el servidor**. Si el estado importa (un inventario real), guardalo en un archivo o una base de datos, y pensá qué pasa si dos clientes llaman a la vez.

## 12. Cuándo FastMCP y cuándo el SDK de TypeScript
Si el resto de tu proyecto está en Python, FastMCP: el esquema sale de los tipos y es poco código. Si está en TypeScript, el SDK oficial (*SDK de TypeScript para MCP*), donde el esquema se escribe explícitamente con Zod. El protocolo es el mismo; un cliente no distingue en qué lenguaje está hecho el servidor.

## Siguiente paso
Corré `ejemplos/servidor-inventario/` y probalo con *MCP Inspector*.

## Ver también
- [MCP (Model Context Protocol)](../mcp/README.md)
- [Los conceptos de MCP (Model Context Protocol)](../mcp/conceptos.md)
- [SDK de TypeScript para MCP](../mcp-typescript-sdk/README.md)
- [MCP Inspector](../mcp-inspector/README.md)
