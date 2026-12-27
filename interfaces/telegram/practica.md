# Práctica de bots de Telegram

## Ejercicios
**1.** Creá un bot con BotFather y verificá el token con `getMe` y `curl`.
**2.** Escribile al bot y leé tu mensaje con `getUpdates`. Identificá `update_id`, `chat.id` y `text`.
**3.** Enviate un mensaje con `sendMessage`.
**4.** Corré `ejemplos/bot-eco/probar.py` y explicá por qué el `offset` pasó de 0 a 12.
<details><summary>Pista</summary>El último `update_id` fue 11.</details>
**5.** Escribile al bot dos veces seguidas sin `offset`: ¿recibís duplicados?
**6.** Agregá botones Aprobar y Rechazar y atendé el `callback_query`.
**7.** Restringí el bot a tu `user_id`. Probá con otra cuenta.
**8.** Configurá un webhook (con túnel) y probá que `getUpdates` deja de funcionar. Después `deleteWebhook`.
**9.** Conectá el nodo Telegram Trigger de n8n y registrá cada mensaje en una hoja.

## Proyecto integrador
Un agente que reciba una consigna por Telegram, la procese con un modelo y pida tu aprobación con botones antes de ejecutar la acción final.

## Autoevaluación
- ¿Por qué no se pueden usar sondeo y webhook a la vez?
- ¿Para qué sirve `offset`?
- ¿Qué protege el `secret_token`?
- ¿Por qué un bot necesita una lista de usuarios permitidos?
- ¿Por qué n8n necesita una URL pública para el disparador?
