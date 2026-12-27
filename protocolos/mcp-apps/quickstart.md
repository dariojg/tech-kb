# Quick start: MCP Apps

Objetivo: comprobar que un servidor MCP entrega una herramienta con su interfaz.

## Requisitos
Node.js 20 o superior.

## 1. Instalar el ejemplo
```bash
cd protocolos/mcp-apps/ejemplos/reloj-app
npm install
```

## 2. Hola mundo
```bash
npx tsx src/probar.ts
```
Salida:
```text
_meta de la herramienta: {"ui":{"resourceUri":"ui://reloj/interfaz.html"},"ui/resourceUri":"ui://reloj/interfaz.html"}
recursos: [ 'ui://reloj/interfaz.html (text/html;profile=mcp-app)' ]
mime: text/html;profile=mcp-app | html de 1716 caracteres | empieza con "<!doctype html>"
callTool: [{"type":"text","text":"02:02:05"}]
```
Eso muestra las tres cosas que necesita un anfitrión: la herramienta apunta a la interfaz, el recurso se lee con el tipo correcto, y la herramienta responde.

## 3. Verlo con interfaz
Conectá el servidor a un anfitrión que soporte MCP Apps (consultá la matriz de clientes del sitio de MCP) y pedile la hora.

## Siguiente paso
`conceptos.md`.
