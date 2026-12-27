# Bot de eco con sondeo

## Escenario
Querés un bot que reciba un mensaje y responda con un botón de confirmación, sin servidor público: corre en tu notebook.

## Archivos
- `telegram_bot.py`: funciones `llamar`, `responder`, `sondear` y `secreto_valido`, con solo la biblioteca estándar.
- `probar.py`: prueba todo contra un simulador de la Bot API (sin red y sin token real).

## Probarlo sin cuenta (simulador)
```bash
python3 probar.py
```
Salida:
```text
getMe: mi_prueba_bot
llamadas al API:
  bot123456:... getMe {}
  bot123456:... getUpdates {"offset": 0, "timeout": 0}
  bot123456:... sendMessage {"chat_id": 555, "text": "Recibi: hola", "reply_markup": {"inline_keyboard": [[{"text": "Entendido", ...
  bot123456:... getUpdates {"offset": 12, "timeout": 0}
secreto correcto: True
secreto incorrecto: False
sin cabecera: False
error de la API: metodoInexistente: 404 Not Found
```
Se ve el sondeo avanzar el `offset` a 12 tras procesar las novedades 10 y 11 (la 11 era un mensaje editado y se ignoró), y cómo se arma el mensaje con su botón. El simulador solo comprueba el formato de las llamadas.

## Con un bot real
1. En Telegram, hablá con @BotFather, `/newbot`, y copiá el token.
2. ```bash
   export TELEGRAM_BOT_TOKEN=123456:ABC...
   python3 telegram_bot.py
   ```
3. Escribile al bot desde tu cuenta y volvé a correr el script: contesta.

## Qué mirar en el código
- `llamar` levanta un error si `ok` es falso.
- `responder` ignora los updates sin `message` o sin `text`.
- `sondear` guarda `update_id + 1` como siguiente `offset`.
- `secreto_valido` compara en tiempo constante: es lo que usarías en un receptor de webhook.

## Variaciones
- Restringí las respuestas a tu `chat_id`.
- Atendé `callback_query` y respondé con `answerCallbackQuery`.
- Pasalo a webhook con `setWebhook` y un túnel (`../../cloudflare-tunnel/`).
- Reemplazá el eco por una llamada a un modelo (`modelos/ollama/`).
