# Conceptos de bots de Telegram

## 1. El problema que resuelve
Querés darle una orden a tu sistema desde el celular ("armame el resumen de la semana") y que te responda ahí mismo, o que te avise cuando algo requiere tu aprobación, con dos botones. No querés construir una aplicación móvil. Telegram ya está instalado en tu teléfono y ofrece una API abierta para **bots**: cuentas controladas por un programa. Es la interfaz más barata para sistemas con persona en el medio.

## 2. Cómo funciona por dentro
```text
Vos (Telegram) ─► servidores de Telegram ─► [cola de novedades "updates"]
                                                    │
        ┌───────────────────────────────────────────┴──────────────────────┐
  sondeo: tu programa pregunta                              webhook: Telegram llama
  "getUpdates ¿hay algo?"                                   a tu URL HTTPS pública
        └───────────────────────────────────────────┬──────────────────────┘
                                                    ▼
                                  tu programa procesa y responde con sendMessage
```
Tu bot nunca "está conectado" como una persona: **Telegram guarda las novedades y vos las recogés** (sondeo) o **Telegram te las empuja** (webhook). Eso explica casi todos los problemas: si tu programa está apagado, con sondeo las novedades esperan hasta 24 horas; con webhook se pierden o se reintentan.

## 3. Un recorrido típico
1. Hablás con BotFather, creás el bot y recibís el token.
2. Le escribís al bot desde tu cuenta.
3. Tu programa llama `getUpdates`, recibe tu mensaje (con el `chat.id` de la conversación).
4. Responde con `sendMessage`, a veces con botones.
5. Si apretás un botón, llega un `callback_query` y el programa lo contesta con `answerCallbackQuery`.

## 4. Un bot es una cuenta con un token
Se crea hablando con **@BotFather** dentro de Telegram: `/newbot`, un nombre y un nombre de usuario que **termina en "bot"**. BotFather entrega un **token** con esta forma:
```text
123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11
```
Un ID numérico, dos puntos y un secreto. **Quien tiene el token controla el bot**: no lo subas a un repositorio. Si se filtra, se regenera con BotFather.

## 5. Todo es HTTP
Cada método se llama como:
```text
https://api.telegram.org/bot<token>/<método>
```
con parámetros en la URL, como formulario o como JSON. Toda respuesta trae un `ok` booleano: si es `true`, el dato está en `result`; si no, hay `error_code` y `description`. Primer paso para verificar un token: `getMe`.

```bash
curl https://api.telegram.org/bot$TOKEN/getMe
```

## 6. Dos formas excluyentes de recibir mensajes
La documentación las llama "mutuamente excluyentes":

| | Sondeo (`getUpdates`) | Webhook (`setWebhook`) |
|---|---|---|
| Quién inicia | tu bot pregunta | Telegram llama a tu URL |
| URL pública | no hace falta | **sí, HTTPS** |
| Mientras tanto | funciona en tu notebook | requiere túnel o servidor |
| Cuidado | recalcular `offset` | validar el secreto |

`getUpdates` **no funciona si hay un webhook activo**; `deleteWebhook` vuelve al sondeo. Las novedades se guardan en el servidor hasta 24 horas.

### Sondeo: el desplazamiento (`offset`)
Cada novedad (*update*) tiene un `update_id` creciente. Para no recibir lo mismo dos veces, la siguiente consulta pide `offset = último update_id + 1`. El ejemplo lo hace: tras procesar los updates 10 y 11, pidió `offset=12`.

### Webhook
`setWebhook` recibe la URL HTTPS (puertos permitidos: 443, 80, 88 y 8443) y, opcionalmente, un `secret_token` de 1 a 256 caracteres (`A-Z a-z 0-9 _ -`). Telegram lo manda en la cabecera `X-Telegram-Bot-Api-Secret-Token` en cada llamada. **Verificala**: sin eso, cualquiera que conozca tu URL puede enviarte mensajes falsos.

## 7. Qué trae una novedad
Un objeto `Update` con `update_id` y **como mucho uno** de los campos opcionales (`message`, `edited_message`, `callback_query`, `channel_post`...). Para un mensaje de texto:
```json
{ "update_id": 10,
  "message": { "message_id": 1, "chat": {"id": 555, "type": "private"}, "text": "hola" } }
```
Tu código debe tolerar que **no haya `message`**: el ejemplo ignora una novedad de mensaje editado. `chat.id` identifica la conversación; `chat.type` puede ser `private`, `group`, `supergroup` o `channel`.

## 8. Enviar un mensaje
```json
{ "chat_id": 555, "text": "Recibí: hola" }
```
a `sendMessage`. El texto admite de 1 a 4096 caracteres. `parse_mode` activa formato.

## 9. Botones en línea
`reply_markup` con `inline_keyboard`: una lista de filas de botones. Cada botón lleva texto y una acción, por ejemplo `callback_data` (de 1 a 64 bytes):
```json
{ "inline_keyboard": [[ {"text": "Aprobar", "callback_data": "aprobar"},
                        {"text": "Rechazar", "callback_data": "rechazar"} ]] }
```
Al tocar, el bot recibe un `Update` con `callback_query` (con `data`). Hay que responder con `answerCallbackQuery` para que el cliente deje de mostrar el indicador de progreso. Es la base de **"aprobar desde el celular"**.

## 10. Con n8n
El nodo **Telegram Trigger** usa un webhook: n8n registra su URL en Telegram, así que **necesita una URL HTTPS pública** (la documentación de n8n no lo dice expresamente; se deduce de la regla de Telegram). Con n8n local, ver el tema *Cloudflare Tunnel*. Eventos disponibles: mensaje, mensaje editado, consulta de callback, publicación de canal, consulta en línea, entre otros. Opciones: restringir a ciertos `chat_id` o `user_id`, algo muy recomendable para que **solo vos** puedas dar órdenes al bot. La credencial es el token de BotFather.

## 11. Seguridad
- **Un bot es público por defecto:** cualquiera que lo encuentre puede escribirle. Restringí por `user_id`.
- Un bot que ejecuta acciones por mensaje es una puerta de entrada: aprobación humana para lo importante.
- Token y `secret_token` en variables de entorno.

## Decisiones y trampas de diseño
- **Sondeo o webhook.** Para empezar y para una notebook, sondeo: no necesita URL pública ni túnel. Pasá a webhook cuando el bot deba estar siempre disponible o lo dispare n8n; recordá que son excluyentes.
- **El bot es público.** Cualquiera que encuentre su nombre puede escribirle. Si ejecuta acciones, **restringí por `user_id`**: es la única barrera real. Una orden desde un chat desconocido nunca debería llegar al sistema.
- **Aprobación desde el celular.** Los botones en línea son el patrón natural de "persona en el medio": el flujo propone ("¿envío este presupuesto?"), vos tocás Aprobar o Rechazar. Diseñá qué pasa si nadie responde (¿espera?, ¿cancela?, ¿reenvía?).
- **Qué no guardar en Telegram.** Los mensajes pasan por servidores de un tercero. No mandes por ahí datos sensibles de clientes.
- **Mensajes largos.** El texto tiene un tope de 4096 caracteres: un resultado extenso hay que partirlo o enviarlo como archivo.
- **Estado.** Telegram no recuerda la conversación por vos: el bot debe guardar qué pidió cada `chat.id`.

## Siguiente paso
`ejemplos/bot-eco/`.

## Ver también
- [Cloudflare Tunnel](../cloudflare-tunnel/README.md)
