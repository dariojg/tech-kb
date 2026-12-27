# Reloj: una herramienta con interfaz

## Escenario
Una herramienta `hora` devuelve la hora del servidor. Con MCP Apps, además de texto devuelve un pequeño reloj con un botón "Actualizar" que vuelve a llamar a la herramienta.

## Archivos
- `src/servidor.ts`: servidor MCP con la herramienta `hora` y el recurso `ui://reloj/interfaz.html`.
- `src/interfaz.html`: la interfaz. No usa SDK: habla con la aplicación anfitriona por `postMessage`.
- `src/probar.ts`: cliente que comprueba el lado del servidor.

## Correrlo
```bash
npm install
npx tsx src/probar.ts
```
Salida:
```text
_meta de la herramienta: {"ui":{"resourceUri":"ui://reloj/interfaz.html"},"ui/resourceUri":"ui://reloj/interfaz.html"}
recursos: [ 'ui://reloj/interfaz.html (text/html;profile=mcp-app)' ]
mime: text/html;profile=mcp-app | html de 1716 caracteres | empieza con "<!doctype html>"
callTool: [{"type":"text","text":"02:02:05"}]
```
Eso comprueba las tres cosas que un anfitrión necesita: la herramienta apunta a la interfaz, el recurso se puede leer con el MIME correcto, y la herramienta responde.

## Verlo funcionando
Hace falta un cliente que muestre MCP Apps. Conectá el servidor (por stdio):
```bash
claude mcp add reloj -- npx tsx /ruta/a/src/servidor.ts
```
y pedí la hora en un cliente compatible. El README de `ext-apps` incluye `examples/basic-host`, un anfitrión mínimo para probar sin depender de un producto.

## Qué hace la interfaz
1. Envía `ui/initialize` y, al recibir respuesta, `ui/notifications/initialized`.
2. Escucha `ui/notifications/tool-result` para mostrar la hora que ya calculó la herramienta.
3. Al tocar el botón envía `tools/call` con la herramienta `hora` y muestra el resultado.

## Variaciones
- Agregá un parámetro `zona` y un selector en la interfaz.
- Hacé una segunda herramienta con `visibility: ["app"]` que solo use el botón.
- Reemplazá el JavaScript manual por la clase `App` de `@modelcontextprotocol/ext-apps`.
