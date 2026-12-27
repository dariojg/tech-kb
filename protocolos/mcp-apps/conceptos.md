# Conceptos de MCP Apps

## 1. El problema que resuelve
Tu herramienta MCP devuelve una tabla de pedidos, la hora o un gráfico. Hoy el agente recibe eso como **texto** y se lo cuenta a la persona. Pero hay momentos en los que conviene que la persona **vea y toque algo**: un selector de fechas, un botón para aprobar, un gráfico que se pueda recorrer. Pedirle que lo haga conversando ("decime la fecha en formato año-mes-día") es torpe, y es justo el tipo de interacción donde una interfaz gana.

MCP Apps es una extensión de MCP que permite que una herramienta devuelva, además de datos, una **pequeña interfaz** (un documento HTML) que el programa anfitrión muestra dentro de la conversación. La persona interactúa con ella y la interfaz puede, a su vez, pedirle cosas al servidor.

Para esta materia importa por un motivo concreto: es una forma de construir la **persona en el medio** (aprobar, elegir, corregir) sin armar una aplicación aparte.

## 2. Las tres piezas
```text
herramienta ──(_meta.ui.resourceUri)──► recurso ui://...  ──► HTML
     ▲                                                          │
     └────────── la interfaz llama herramientas (postMessage) ◄─┘
```
1. Una **herramienta** declara en su `_meta.ui.resourceUri` qué interfaz le corresponde.
2. Esa URI, que empieza con `ui://`, es un **recurso** MCP (ver *MCP (Model Context Protocol)*, sección 4) cuyo contenido es un documento HTML.
3. La aplicación anfitriona busca el recurso y lo muestra en un **iframe aislado**.

El tipo de contenido del recurso es `text/html;profile=mcp-app`; en el paquete está como `RESOURCE_MIME_TYPE`. Esa etiqueta le dice al anfitrión "esto es una interfaz de MCP Apps, no una página cualquiera".

## 3. Cómo funciona por dentro: una interacción completa
```text
① El modelo decide llamar la herramienta "hora"
② El servidor ejecuta y devuelve el resultado; la herramienta declaró _meta.ui.resourceUri = "ui://reloj/interfaz.html"
③ El anfitrión ve esa referencia y pide el recurso ui://reloj/interfaz.html al servidor
④ El servidor responde con el HTML
⑤ El anfitrión lo muestra en un marco aislado dentro del chat
⑥ El anfitrión le entrega a la interfaz el resultado de la herramienta (ui/notifications/tool-result)
⑦ La persona toca un botón: la interfaz le pide al anfitrión ejecutar otra herramienta (tools/call)
⑧ El anfitrión la ejecuta contra el servidor y devuelve el resultado a la interfaz
```
Dos ideas clave. Primera: **la interfaz es un recurso del servidor**: el servidor entrega su propio HTML. Segunda: la interfaz **nunca habla directo con el servidor**: todo pasa por el anfitrión, que puede decidir qué permitir. Esa mediación es lo que mantiene el control.

## 4. Cómo se ve en código
```ts
registerAppTool(server, 'hora', {
  description: 'Devuelve la hora y muestra un reloj.',
  _meta: { ui: { resourceUri: 'ui://reloj/interfaz.html' } }
}, async () => ({ content: [{ type: 'text', text: new Date().toLocaleTimeString() }] }));

registerAppResource(server, uri, uri, { mimeType: RESOURCE_MIME_TYPE }, async () => ({
  contents: [{ uri, mimeType: RESOURCE_MIME_TYPE, text: htmlComoTexto }]
}));
```
Se registran dos cosas: la herramienta (con su referencia a la interfaz) y el recurso (que entrega el HTML). La herramienta sigue funcionando para anfitriones que no muestran interfaz: devuelve su texto igual.

Probado: el servidor del ejemplo publica `_meta: {"ui":{"resourceUri":"ui://reloj/interfaz.html"}, "ui/resourceUri": ...}`. El segundo formato, plano, es el antiguo y está deprecado; el SDK emite ambos por compatibilidad.

## 5. La interfaz habla con la aplicación por mensajes
La vista corre aislada. **No puede tocar la página que la contiene ni sus cookies.** Su única vía es `postMessage`, con mensajes JSON-RPC 2.0 (el mismo formato de MCP):

| Quién | Mensaje | Para qué |
|---|---|---|
| vista → host | `ui/initialize` | Presentarse. |
| vista → host | `ui/notifications/initialized` | Avisar que está lista. |
| host → vista | `ui/notifications/tool-result` | Entregar el resultado de la herramienta. |
| vista → host | `tools/call` | Pedir que se ejecute una herramienta del servidor. |
| vista → host | `ui/open-link`, `ui/message`, `ui/update-model-context` | Abrir un enlace, escribir en la conversación, informar al modelo. |

El ejemplo `reloj-app` usa estos mensajes a mano, para que se vea el mecanismo. Con el paquete, la clase `App` los envuelve:
```ts
const app = new App({ name: 'Reloj', version: '1.0.0' });
app.connect();
app.ontoolresult = (r) => { /* mostrar */ };
await app.callServerTool({ name: 'hora', arguments: {} });
```

## 6. Visibilidad de herramientas
`_meta.ui.visibility` admite `"model"` y `"app"`. Por defecto ambas. Una herramienta solo `["app"]` existe para los botones de la interfaz y **no se le ofrece al modelo**; el anfitrión debe rechazar llamadas desde la interfaz a herramientas que no tengan `"app"`. Úsalo para separar lo que el modelo decide (consultar) de lo que solo debe disparar una persona con un clic (confirmar un pago).

## 7. Seguridad
- El HTML se ejecuta en un **iframe con sandbox**. Los anfitriones web lo ponen detrás de un proxy en otro origen, para que no pueda acceder a lo del anfitrión.
- Declarás qué dominios necesita en `_meta.ui.csp` (`connectDomains`, `resourceDomains`, ...). Sin eso, se aplican valores restrictivos que **bloquean casi todo acceso a la red**.
- Los permisos (cámara, micrófono, portapapeles) son **solicitudes, no garantías**.
- El HTML es contenido que viene de un servidor: un servidor malicioso puede intentar engañar a la persona con una interfaz que parece otra cosa. Por eso el sandbox y la aprobación de herramientas siguen importando.

## 8. Qué anfitriones lo muestran
El README de `ext-apps` menciona clientes como Claude (web y escritorio), VS Code, ChatGPT y Goose, aclarando que el soporte varía. Consultá la matriz de clientes del sitio de MCP antes de depender de una interfaz. Como la herramienta funciona también sin interfaz, el diseño recomendable es que **el texto siga siendo suficiente** y la interfaz sea una mejora.

## 9. Cuándo conviene
- Para **decisiones humanas** dentro de un flujo con agente: aprobar, elegir una de varias opciones, corregir un dato.
- Para mostrar **resultados visuales**: un gráfico, una tabla editable.
- **No** para reemplazar una aplicación completa: es una vista chica dentro de una conversación.

## Siguiente paso
`ejemplos/reloj-app/`.

## Ver también
- [MCP (Model Context Protocol)](../mcp/README.md)
