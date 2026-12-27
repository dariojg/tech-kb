"""Bot de Telegram minimo, solo con la biblioteca estandar.

Dos formas de recibir mensajes (son excluyentes):
  - sondeo (getUpdates): el bot pregunta cada tanto. No necesita URL publica.
  - webhook: Telegram llama a tu URL HTTPS. Verifica la cabecera X-Telegram-Bot-Api-Secret-Token.
"""
import hmac
import json
import os
import urllib.request

API = os.getenv("TELEGRAM_API", "https://api.telegram.org")


def llamar(token: str, metodo: str, **parametros):
    """POST https://api.telegram.org/bot<token>/<metodo> con cuerpo JSON. Devuelve 'result' si ok."""
    req = urllib.request.Request(
        f"{API}/bot{token}/{metodo}",
        data=json.dumps(parametros).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as r:
        respuesta = json.loads(r.read())
    if not respuesta.get("ok"):
        raise RuntimeError(f"{metodo}: {respuesta.get('error_code')} {respuesta.get('description')}")
    return respuesta["result"]


def responder(token: str, update: dict) -> None:
    """Contesta a un mensaje de texto repitiendo lo recibido, con un boton en linea."""
    msg = update.get("message")
    if not msg or "text" not in msg:
        return  # un Update trae como mucho un campo opcional: puede no ser un mensaje
    llamar(
        token, "sendMessage",
        chat_id=msg["chat"]["id"],
        text=f"Recibi: {msg['text']}",
        reply_markup={"inline_keyboard": [[{"text": "Entendido", "callback_data": "ok"}]]},
    )


def sondear(token: str, tandas: int = 1) -> None:
    """Long polling: pide novedades y avanza 'offset' para no recibir duplicados."""
    offset = 0
    for _ in range(tandas):
        for update in llamar(token, "getUpdates", offset=offset, timeout=0):
            responder(token, update)
            offset = update["update_id"] + 1


def secreto_valido(esperado: str, recibido: str | None) -> bool:
    """Comparacion en tiempo constante de la cabecera X-Telegram-Bot-Api-Secret-Token."""
    return hmac.compare_digest(esperado, recibido or "")


if __name__ == "__main__":
    t = os.environ["TELEGRAM_BOT_TOKEN"]
    print("bot:", llamar(t, "getMe")["username"])
    sondear(t, tandas=1)
