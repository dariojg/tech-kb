"""Pruebas: vector de firma, ventana de tiempo, receptor HTTP y chat.postMessage contra un simulador."""
import hashlib
import hmac
import json
import threading
import time
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

from slack_eventos import crear_handler, firma_valida, publicar

# 1) Vector de ejemplo de la documentacion de Slack (verificacion de peticiones)
SECRETO_DOC = "8f742231b10e8888abcd99yyyzzz85a5"
TS_DOC = "1531420618"
CUERPO_DOC = (
    "token=xyzz0WbapA4vBCDEFasx0q6G&team_id=T1DC2JH3J&team_domain=testteamnow&channel_id=G8PSS9T3V"
    "&channel_name=foobar&user_id=U2CERLKJA&user_name=roadrunner&command=%2Fwebhook-collect&text="
    "&response_url=https%3A%2F%2Fhooks.slack.com%2Fcommands%2FT1DC2JH3J%2F397700885554%2F96rGlfmibIGlgcZRskXaIFfN"
    "&trigger_id=398738663015.47445629121.803a0bc887a14d10d2c447fce8b6703c"
).encode()
FIRMA_DOC = "v0=a2114d57b48eac39b9ad189dd8316235a7b4a8d21a10bd27519666489c69b503"

print("vector de la documentacion:", firma_valida(SECRETO_DOC, TS_DOC, CUERPO_DOC, FIRMA_DOC, ahora=int(TS_DOC) + 10))
print("cuerpo alterado:", firma_valida(SECRETO_DOC, TS_DOC, CUERPO_DOC + b"x", FIRMA_DOC, ahora=int(TS_DOC) + 10))
print("6 minutos despues:", firma_valida(SECRETO_DOC, TS_DOC, CUERPO_DOC, FIRMA_DOC, ahora=int(TS_DOC) + 360))

# 2) Receptor HTTP
recibidos = []
S = "secreto-de-prueba"
srv = HTTPServer(("127.0.0.1", 3001), crear_handler(S, recibidos.append))
threading.Thread(target=srv.serve_forever, daemon=True).start()


def enviar(obj, secreto=S, ts=None):
    cuerpo = json.dumps(obj).encode()
    ts = ts or str(int(time.time()))
    firma = "v0=" + hmac.new(secreto.encode(), f"v0:{ts}:".encode() + cuerpo, hashlib.sha256).hexdigest()
    req = urllib.request.Request("http://127.0.0.1:3001/", data=cuerpo, headers={
        "Content-Type": "application/json", "X-Slack-Request-Timestamp": ts, "X-Slack-Signature": firma})
    try:
        with urllib.request.urlopen(req) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, ""


print("desafio:", enviar({"type": "url_verification", "challenge": "abc123"}))
print("evento:", enviar({"type": "event_callback", "event": {"type": "app_mention", "text": "hola bot"}}))
print("firma de otro secreto:", enviar({"type": "event_callback", "event": {}}, secreto="otro"))
time.sleep(0.2)
print("eventos recibidos por el handler:", recibidos)

# 3) chat.postMessage contra un simulador
vistos = []


class API(BaseHTTPRequestHandler):
    def do_POST(self):
        vistos.append((self.path, self.headers["Authorization"], json.loads(self.rfile.read(int(self.headers["Content-Length"])))))
        b = json.dumps({"ok": True, "channel": "C123", "ts": "1.0"}).encode()
        self.send_response(200); self.send_header("Content-Type", "application/json"); self.end_headers(); self.wfile.write(b)

    def log_message(self, *a):
        pass


api = HTTPServer(("127.0.0.1", 3002), API)
threading.Thread(target=api.serve_forever, daemon=True).start()
print("postMessage:", publicar("xoxb-token-de-prueba", "C123", "Hola", base="http://127.0.0.1:3002/api"))
print("lo que recibio la API:", vistos)
