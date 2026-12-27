# Formulario de pedido y chat de eco

## Escenario
Un negocio quiere recibir pedidos por un formulario y que el equipo pueda hablar con un asistente, sin construir ninguna aplicación.

## Archivos
- `formulario-pedido.json`: Form Trigger → Edit Fields (calcula el total) → Execute Command (agrega una línea a `/tmp/pedidos-n8n.txt`).
- `chat-eco.json`: Chat Trigger público → Edit Fields (arma el campo `output`).

## Requisitos
n8n instalado (ver la referencia de *n8n*) y `NODES_EXCLUDE='[]'` para habilitar Execute Command.

## Correrlo
```bash
export N8N_USER_FOLDER=$PWD/datos NODES_EXCLUDE='[]' N8N_PORT=5688
n8n import:workflow --input=formulario-pedido.json
n8n import:workflow --input=chat-eco.json
n8n publish:workflow --id=formPedido00001
n8n publish:workflow --id=chatEco000000001
n8n start
```

## Probar el formulario
```bash
curl -s -o /dev/null -w '%{http_code}\n' http://localhost:5688/form/pedido      # 200: la página existe
curl -X POST http://localhost:5688/form/pedido -F 'field-0=Ana' -F 'field-1=3'
cat /tmp/pedidos-n8n.txt
```
Resultado: `Ana;3;4500`. También podés abrir `http://localhost:5688/form/pedido` en el navegador.

## Probar el chat
```bash
curl -X POST http://localhost:5688/webhook/chat-eco-0001/chat \
  -H 'Content-Type: application/json' \
  -d '{"action":"sendMessage","sessionId":"sesion-1","chatInput":"hola equipo"}'
```
Resultado: `{"output":"Recibi: hola equipo (sesion sesion-1)"}`.

## Qué mirar
1. En el JSON del formulario, `webhookId` y `options.path` definen la URL. Sin un `webhookId` el flujo no se publica bien.
2. El nombre de campo (`nombre`) es el que se usa en las expresiones.
3. En el chat, `responseMode: "lastNode"` hace que la respuesta sea la salida del último nodo.

## Variaciones
- Cambiá el nodo "Armar respuesta" por un AI Agent con un modelo local (`modelos/ollama/`).
- En el formulario, reemplazá Execute Command por el nodo de Google Sheets (*Google Sheets en n8n*).
- Agregá autenticación Basic al formulario y probá con `curl -u`.

## Ver también
- [La referencia de n8n](../../../n8n/referencia.md)
- [Google Sheets en n8n](../../../google-sheets/README.md)
