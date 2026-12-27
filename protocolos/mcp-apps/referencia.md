# Referencia de MCP Apps

## Instalación
```bash
npm install @modelcontextprotocol/ext-apps @modelcontextprotocol/server @modelcontextprotocol/client zod
```
Subrutas: `@modelcontextprotocol/ext-apps` (clase `App`), `/server` (registro), `/react`, `/app-bridge` (para quien implementa el anfitrión).

## Exportaciones de `/server`
`registerAppTool`, `registerAppResource`, `RESOURCE_MIME_TYPE`, `RESOURCE_URI_META_KEY`, `EXTENSION_ID`, `getUiCapability`.

## Metadatos de la herramienta
```json
{ "_meta": { "ui": { "resourceUri": "ui://servidor/pagina.html", "visibility": ["model", "app"] } } }
```

## Recurso de interfaz
URI `ui://...`, MIME `text/html;profile=mcp-app`, contenido HTML5 (texto o blob en base64). Metadatos opcionales en `_meta.ui`: `csp`, `permissions`, `domain`, `prefersBorder`.

## Mensajes de la vista
Peticiones: `ui/initialize`, `ui/open-link`, `ui/message`, `ui/request-display-mode`, `ui/update-model-context`, `tools/call`, `resources/read`, `ping`.
Notificaciones del anfitrión: `ui/notifications/tool-input`, `tool-input-partial`, `tool-result`, `tool-cancelled`, `host-context-changed`.
Notificaciones de la vista: `ui/notifications/initialized`, `ui/notifications/size-changed`.

Versión del protocolo de la extensión usada en el ejemplo: `2026-01-26`.
