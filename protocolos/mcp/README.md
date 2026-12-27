# MCP (Model Context Protocol)

Estándar abierto para conectar aplicaciones de IA con sistemas externos: datos, herramientas y flujos de trabajo.

- **Categoría:** Protocolos

## Fuentes oficiales
- Sitio y documentación: https://modelcontextprotocol.io
- Índice para leer por páginas: https://modelcontextprotocol.io/llms.txt
- Especificación (transportes, herramientas, ciclo de vida): https://modelcontextprotocol.io/specification
- Tutorial oficial para construir un servidor: https://modelcontextprotocol.io/docs/develop/build-server
- Seguridad y autorización: https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices

## Qué es y para qué sirve
Sin un estándar, conectar M aplicaciones con N herramientas exige M×N integraciones a medida. Con MCP, cada herramienta se publica una vez como **servidor MCP** y cualquier aplicación compatible (Claude Code, n8n, otros) la puede usar. La documentación lo compara con un puerto USB-C.

MCP solo define cómo intercambiar contexto; no define cómo la aplicación usa el modelo.

## Orden de lectura

1. `quickstart.md` (instalar y hacer andar el hola mundo)
2. `conceptos.md`
3. `ejemplos/dialogo-jsonrpc/README.md` (los mensajes crudos)
4. *FastMCP* para construir un servidor
5. `practica.md`, `referencia.md`, `problemas.md`

## Ver también
- [FastMCP](../fastmcp/README.md)
