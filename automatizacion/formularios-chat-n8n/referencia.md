# Referencia de formularios y chat en n8n

## Form Trigger
Tipo `n8n-nodes-base.formTrigger`, versión 2.2 en las pruebas. Parámetros: `formTitle`, `formDescription`, `formFields.values[]` (`fieldLabel`, `fieldType`, `requiredField`), `options.path`, `options.buttonLabel`, `options.ignoreBots`, `options.customCss`. Respuesta: al enviar o al terminar el flujo. Autenticación: ninguna, Basic, n8n User Auth. Requiere `webhookId` en el nodo.

URL: `/form/<path>`. Envío: `POST` con campos `field-0`, `field-1`...

## Chat Trigger
Tipo `@n8n/n8n-nodes-langchain.chatTrigger`, versión 1.4. Parámetros: `public`, `mode` (alojado o incrustado), `authentication`, `options` (`responseMode`, `loadPreviousSession`, título, subtítulo, mensaje inicial, origen permitido para CORS). Modos de respuesta: al terminar el último nodo, con nodos de respuesta, o por transmisión.

URL del chat: `/webhook/<webhookId>/chat`. Cuerpo: `{"action":"sendMessage","sessionId":"...","chatInput":"..."}`. Respuesta: el campo `output` o `text`.

## Widget incrustado
Paquete `@n8n/chat` (`createChat` con la URL del chat).

## Comandos
```bash
n8n import:workflow --input=archivo.json
n8n publish:workflow --id=<id>
n8n unpublish:workflow --id=<id>
n8n start
```
`publish:workflow` avisa que un n8n en marcha aplica el cambio poco después.
