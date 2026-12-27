# Referencia de apps de Slack

## `chat.postMessage`
`POST https://slack.com/api/chat.postMessage`. Alcance: `chat:write`. Parámetros: `channel` (obligatorio), `text`, y otros como `blocks` y `thread_ts`. Autenticación: cabecera `Authorization: Bearer <token>` o parámetro. Tipos de contenido: `application/json` y `application/x-www-form-urlencoded`. Respuesta: `{"ok": true, "channel": "...", "ts": "..."}` o `{"ok": false, "error": "..."}`.

## Tokens
- `xoxb-`: bot (OAuth & Permissions).
- `xapp-`: aplicación, para Socket Mode (`connections:write`).
- Signing Secret: Basic Information.

## Verificación de peticiones
```text
base  = "v0:" + X-Slack-Request-Timestamp + ":" + cuerpo_crudo
firma = "v0=" + HMAC_SHA256_hex(signing_secret, base)
```
Comparar con `X-Slack-Signature` en tiempo constante; rechazar si el tiempo difiere más de cinco minutos.

## Events API
Respuesta 2xx en tres segundos. Reintentos: hasta tres. Cabeceras: `x-slack-retry-num`, `x-slack-retry-reason`; `x-slack-no-retry: 1` (en una respuesta que no sea 200) detiene los reintentos. Tipo de callback para configurar: `url_verification`.

## Nodo Slack Trigger (n8n)
Eventos: cualquier evento, App Home abierto, mención al bot, archivo público, archivo compartido, mensaje nuevo en canal, canal público creado, usuario nuevo, reacción agregada. Opciones: vigilar todo el espacio, canal a vigilar, descargar archivos, resolver IDs.
