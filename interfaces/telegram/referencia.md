# Referencia de bots de Telegram

## Llamada
`https://api.telegram.org/bot<token>/<MÉTODO>` (GET o POST). Respuesta: `{"ok": true, "result": ...}` o `{"ok": false, "error_code": N, "description": "..."}`.

## Métodos usados
| Método | Parámetros principales |
|---|---|
| `getMe` | — |
| `getUpdates` | `offset`, `limit` (1-100), `timeout`, `allowed_updates` |
| `setWebhook` | `url` (HTTPS), `secret_token`, `max_connections` (1-100, por defecto 40), `allowed_updates`, `drop_pending_updates`, `certificate` |
| `deleteWebhook` | — |
| `getWebhookInfo` | — |
| `sendMessage` | `chat_id`, `text` (1-4096), `parse_mode`, `reply_markup` |
| `answerCallbackQuery` | Responder a un botón (hay que llamarlo siempre). |

## Objetos
`Update` (`update_id` y un campo opcional entre `message`, `edited_message`, `channel_post`, `callback_query`...), `Message` (`chat`, `text`), `Chat` (`id`, `type`), `InlineKeyboardMarkup` (`inline_keyboard`), `InlineKeyboardButton` (`text`, `callback_data`, `url`...), `CallbackQuery` (`id`, `from`, `message`, `data`).

## Webhook
Puertos 443, 80, 88 y 8443. Cabecera de verificación: `X-Telegram-Bot-Api-Secret-Token`.

## Límites
Texto de mensaje hasta 4096 caracteres; `callback_data` de 1 a 64 bytes. Las novedades pendientes se conservan hasta 24 horas.

## n8n
Telegram Trigger: eventos (mensaje, mensaje editado, callback, canal, consulta en línea...), "Restrict to Chat IDs" y "Restrict to User IDs". Credencial: el token de acceso del bot.
