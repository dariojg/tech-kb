# Problemas conocidos de bots de Telegram

## `getUpdates` no devuelve nada
Hay un webhook activo. `deleteWebhook`, o miralo con `getWebhookInfo`.

## Recibo los mismos mensajes una y otra vez
No avanzás el `offset`.

## El bot deja de responder cuando cierro la notebook
Con sondeo el bot vive mientras corra tu programa.

## El webhook no llega
Telegram exige HTTPS en 443, 80, 88 u 8443. Con n8n local necesitás un túnel (*Cloudflare Tunnel*). Revisá `getWebhookInfo` (`last_error_message`).

## Mensajes falsos al webhook
No validás `X-Telegram-Bot-Api-Secret-Token`.

## Cualquiera usa mi bot
Los bots son públicos: restringí por `user_id` o `chat_id`.

## Token filtrado
Regeneralo con BotFather.

## El nombre de usuario no se puede cambiar
El nombre de usuario del bot termina en "bot" y, según la documentación, no se modifica después.

## `parse_mode` rompe el mensaje
Caracteres especiales sin escapar. Probá sin formato primero.

## Ver también
- [Cloudflare Tunnel](../cloudflare-tunnel/README.md)
