# Problemas conocidos de FastMCP

## `Tool.inputSchema` deprecado
FastMCP 4.2.11 avisa: el campo se llama ahora `input_schema`. Se ve al leer el esquema desde el cliente.

## El servidor stdio "se cuelga" al probarlo a mano
Es esperado: espera mensajes por stdin. Para probar a mano usá HTTP o el `Client`.

## El estado se pierde
Variables globales viven en el proceso. Con stdio, el proceso muere con la sesión.

## Validación flexible por defecto
`"10"` se acepta como `10`. Si importa, `strict_input_validation=True`.

## Llamar al servidor HTTP con `curl` falla sin `initialize`
`Bad Request: Missing session ID`. Seguí el diálogo de el ejemplo «dialogo-jsonrpc» de *MCP (Model Context Protocol)*.

## El Inspector funciona por stdio
Según la documentación, `fastmcp dev inspector` usa stdio; para probar HTTP, levantá el servidor aparte y apuntá el Inspector a la URL.

## Una función con `*args` no es herramienta
No se admiten `*args` ni `**kwargs`.

## Ver también
- [El ejemplo «dialogo-jsonrpc» de MCP (Model Context Protocol)](../mcp/ejemplos/dialogo-jsonrpc/README.md)
