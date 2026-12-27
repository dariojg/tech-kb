# Problemas conocidos de MCP

## Servidor stdio que "no conecta"
Casi siempre hay texto en stdout que no es un mensaje MCP. Log a stderr.

## `Bad Request: Missing session ID`
Se llamó a un método sin haber hecho `initialize` y sin mandar `Mcp-Session-Id`. Probado con un servidor FastMCP.

## `Not Acceptable` o respuesta vacía por HTTP
Falta `Accept: application/json, text/event-stream`.

## Dos versiones del protocolo conviviendo
La `2026-07-28` elimina el handshake `initialize`. Un cliente y un servidor de épocas distintas pueden no entenderse; la documentación indica que algunos SDK negocian ambas.

## n8n no habla stdio
Para n8n, publicá el servidor por HTTP. El nodo MCP Server Trigger no soporta stdio.

## Lo que el modelo "ve" depende de la descripción
Descripciones vagas llevan a que el modelo use mal la herramienta o no la use. Es un problema de diseño, no de código.
