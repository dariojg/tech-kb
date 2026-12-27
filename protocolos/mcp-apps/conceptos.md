# Conceptos de MCP Apps

## 0. El escenario
Tu herramienta MCP devuelve la hora, una tabla de pedidos o un gráfico. Hoy el agente lo recibe como texto y se lo cuenta a la persona. Pero a veces conviene que la persona **vea y toque algo**: un reloj, un selector de fechas, un formulario. MCP Apps es la extensión que permite que una herramienta devuelva, además de datos, una **pequeña interfaz** que el programa anfitrión muestra dentro de la conversación.

## 0.1 Cómo funciona por dentro
```text
① El servidor declara en la herramienta: _meta.ui.resourceUri = "ui://reloj/vista"
② Cuando el agente llama la herramienta, el anfitrión ve esa referencia
③ El anfitrión pide el recurso "ui://reloj/vista" al servidor
④ El servidor responde con HTML (tipo text/html;profile=mcp-app)
⑤ El anfitrión lo muestra en un marco aislado dentro del chat
⑥ El HTML puede, a su vez, pedirle al servidor que llame herramientas
```
Dos ideas clave: la interfaz es un **recurso** del servidor (un HTML que él entrega), y se muestra **aislada** (un marco con permisos limitados), de modo que un servidor no pueda tocar el resto del programa. Por eso la comunicación entre la interfaz y el servidor pasa por el anfitrión.

## 0.2 Un recorrido típico
1. Declarás la herramienta con su referencia `ui://`.
2. Registrás el recurso `ui://` que devuelve el HTML.
3. Probás el lado servidor sin interfaz (`probar.ts`): que la herramienta devuelva lo esperado y que el recurso tenga el tipo correcto.
4. Abrís el servidor en un anfitrión que soporte MCP Apps para ver la interfaz.

## 1. Las tres piezas
```text
herramienta ──(_meta.ui.resourceUri)──► recurso ui://...  ──► HTML
     ▲                                                          │
     └────────── la interfaz llama herramientas (postMessage) ◄─┘
```
1. Una **herramienta** declara en su `_meta.ui.resourceUri` qué interfaz le corresponde.
2. Esa URI, que empieza con `ui://`, es un **recurso** MCP cuyo contenido es un documento HTML.
3. La aplicación anfitriona busca el recurso y lo muestra en un **iframe aislado**.

El MIME del recurso es `text/html;profile=mcp-app`; en el paquete está como `RESOURCE_MIME_TYPE`.

## 2. Cómo se ve en código
```ts
registerAppTool(server, 'hora', {
  description: 'Devuelve la hora y muestra un reloj.',
  _meta: { ui: { resourceUri: 'ui://reloj/interfaz.html' } }
}, async () => ({ content: [{ type: 'text', text: new Date().toLocaleTimeString() }] }));

registerAppResource(server, uri, uri, { mimeType: RESOURCE_MIME_TYPE }, async () => ({
  contents: [{ uri, mimeType: RESOURCE_MIME_TYPE, text: htmlComoTexto }]
}));
```
Probado: el servidor del ejemplo publica `_meta: {"ui":{"resourceUri":"ui://reloj/interfaz.html"}, "ui/resourceUri": ...}`. El segundo formato, plano, es el antiguo y está deprecado; el SDK emite ambos por compatibilidad.

## 3. La interfaz habla con la aplicación por mensajes
La vista corre aislada. No puede tocar la página que la contiene ni sus cookies. Su única vía es `postMessage` con mensajes JSON-RPC 2.0:

| Quién | Mensaje | Para qué |
|---|---|---|
| vista → host | `ui/initialize` | Presentarse. |
| vista → host | `ui/notifications/initialized` | Avisar que está lista. |
| host → vista | `ui/notifications/tool-result` | Entregar el resultado de la herramienta. |
| vista → host | `tools/call` | Pedir que se ejecute una herramienta del servidor. |
| vista → host | `ui/open-link`, `ui/message`, `ui/update-model-context` | Abrir un enlace, escribir en la conversación, informar al modelo. |

El ejemplo `reloj-app` usa estos mensajes a mano. Con el paquete, la clase `App` los envuelve:
```ts
const app = new App({ name: 'Reloj', version: '1.0.0' });
app.connect();
app.ontoolresult = (r) => { /* mostrar */ };
await app.callServerTool({ name: 'hora', arguments: {} });
```

## 4. Visibilidad de herramientas
`_meta.ui.visibility` admite `"model"` y `"app"`. Por defecto ambas. Una herramienta solo `["app"]` existe para los botones de la interfaz y no se le ofrece al modelo; el anfitrión debe rechazar llamadas desde la interfaz a herramientas sin `"app"`.

## 5. Seguridad
- El HTML se ejecuta en un **iframe con sandbox**. Los anfitriones web lo ponen detrás de un proxy en otro origen.
- Declarás qué dominios necesita en `_meta.ui.csp` (`connectDomains`, `resourceDomains`, ...). Sin eso, se aplican valores restrictivos que bloquean casi todo acceso a la red.
- Los permisos (cámara, micrófono, portapapeles) son solicitudes, no garantías.
- El HTML es contenido que viene de un servidor: un servidor malicioso puede intentar engañar a la persona. Por eso el sandbox y la aprobación de herramientas siguen importando.

## 6. Qué anfitriones lo muestran
El README de `ext-apps` menciona clientes como Claude (web y escritorio), VS Code, ChatGPT y Goose, aclarando que el soporte varía. Consultá la matriz de clientes del sitio de MCP antes de depender de una interfaz.

## 7. Cuándo conviene
- Para **decisiones humanas** dentro de un flujo con agente: aprobar, elegir una de varias opciones.
- Para mostrar **resultados visuales**: un gráfico, una tabla editable.
- No para reemplazar una aplicación completa.

## Siguiente paso
`ejemplos/reloj-app/`.
