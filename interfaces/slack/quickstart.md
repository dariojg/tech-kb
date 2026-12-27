# Quick start: app de Slack

Objetivo: publicar un mensaje en un canal con una app propia.

## Requisitos
Un espacio de trabajo de Slack donde puedas instalar apps (conviene uno de prueba).

## 1. Crear la app
En https://api.slack.com/apps: **Create New App**, elegí el espacio de trabajo. En **OAuth & Permissions** agregá el alcance `chat:write` e instalá la app. Copiá el **Bot User OAuth Token** (empieza con `xoxb-`).

## 2. Hola mundo
Invitá al bot al canal (`/invite @tu-app`) y copiá el identificador del canal. Después:
```bash
export SLACK_BOT_TOKEN=xoxb-...
curl -X POST https://slack.com/api/chat.postMessage \
  -H "Authorization: Bearer $SLACK_BOT_TOKEN" \
  -H "Content-Type: application/json; charset=utf-8" \
  -d '{"channel": "C123ABC456", "text": "Hola desde mi app"}'
```
Mirá siempre el campo `ok` de la respuesta: Slack contesta 200 aun cuando falla.

## 3. Sin cuenta: la verificación de firma
```bash
cd interfaces/slack/ejemplos/verificar-firma
python3 probar.py
```
Valida el algoritmo con el ejemplo oficial de Slack.

## Siguiente paso
`conceptos.md`.
