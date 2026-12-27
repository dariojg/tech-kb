# Quick start: formularios y chat en n8n

Objetivo: tener un formulario web y un chat funcionando en tu n8n local.

## Requisitos
n8n instalado y funcionando (ver el quick start de *n8n*).

## 1. Importar y publicar los dos flujos
```bash
cd automatizacion/formularios-chat-n8n/ejemplos/pedido-y-chat
export N8N_USER_FOLDER=$PWD/datos NODES_EXCLUDE='[]' N8N_PORT=5688
n8n import:workflow --input=formulario-pedido.json
n8n import:workflow --input=chat-eco.json
n8n publish:workflow --id=formPedido00001
n8n publish:workflow --id=chatEco000000001
n8n start
```

## 2. Hola mundo del formulario
Abrí http://localhost:5688/form/pedido, completá nombre y cantidad y enviá. O desde la terminal:
```bash
curl -X POST http://localhost:5688/form/pedido -F 'field-0=Ana' -F 'field-1=3'
cat /tmp/pedidos-n8n.txt
```
Resultado: `Ana;3;4500`.

## 3. Hola mundo del chat
```bash
curl -X POST http://localhost:5688/webhook/chat-eco-0001/chat \
  -H 'Content-Type: application/json' \
  -d '{"action":"sendMessage","sessionId":"sesion-1","chatInput":"hola equipo"}'
```
Resultado: `{"output":"Recibi: hola equipo (sesion sesion-1)"}`.

## Siguiente paso
`conceptos.md` y `practica.md`.

## Ver también
- [El quick start de n8n](../n8n/quickstart.md)
