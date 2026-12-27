# Práctica de FastMCP

## Ejercicios
**1. Instalar.** Entorno virtual, `fastmcp version`.
**2. Primera herramienta.** Una función `sumar(a: int, b: int)`. Probala con `Client` en memoria.
<details><summary>Pista</summary>`async with Client(mcp) as c: await c.call_tool(...)`.</details>
**3. Mejorar el esquema.** Agregá descripciones con `Annotated` y un límite con `Field(ge=...)`. Verificá que un valor fuera de rango se rechaza.
**4. Recurso.** Un recurso con plantilla `notas://{tema}`.
**5. HTTP.** Corré el servidor por HTTP y probalo con `curl` siguiendo el ejemplo «dialogo-jsonrpc» de *MCP (Model Context Protocol)*.
**6. Claude Code.** Conectalo con `claude mcp add` y pedile al agente que use tu herramienta.
**7. Descripción.** Reescribí el docstring de una herramienta tres veces y observá si cambia cuándo la usa el agente.
**8. Context.** Usá `ctx.info` para registrar cada llamada.

## Proyecto integrador
Un servidor MCP para tu problema propio: 3 herramientas, datos persistidos en un archivo, una prueba automática con `Client` en memoria, y publicado por HTTP.

## Autoevaluación
- ¿De dónde sale el esquema de una herramienta?
- ¿Por qué se puede probar sin modelo?
- ¿Cuándo stdio y cuándo HTTP?
- ¿Qué pasa con el estado cuando se reinicia el servidor?
- ¿Por qué no usar `print()` en un servidor stdio?

## Ver también
- [El ejemplo «dialogo-jsonrpc» de MCP (Model Context Protocol)](../mcp/ejemplos/dialogo-jsonrpc/README.md)
