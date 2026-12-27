"""Prueba el bot contra un simulador de la Bot API (no hay red ni token real)."""
import json
import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

os.environ["TELEGRAM_API"] = "http://127.0.0.1:8789"
import telegram_bot as tb

TOKEN = "123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11"
vistos = []
UPDATES = [
    {"update_id": 10, "message": {"message_id": 1, "chat": {"id": 555, "type": "private"}, "text": "hola"}},
    {"update_id": 11, "edited_message": {"message_id": 1, "chat": {"id": 555, "type": "private"}, "text": "otro"}},
]


class Falso(BaseHTTPRequestHandler):
    def do_POST(self):
        cuerpo = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        metodo = self.path.split("/")[-1]
        vistos.append((self.path.split("/")[1][:10], metodo, cuerpo))
        if metodo == "getMe":
            r = {"ok": True, "result": {"id": 123456, "is_bot": True, "username": "mi_prueba_bot"}}
        elif metodo == "getUpdates":
            nuevos = [u for u in UPDATES if u["update_id"] >= cuerpo.get("offset", 0)]
            r = {"ok": True, "result": nuevos}
        elif metodo == "sendMessage":
            r = {"ok": True, "result": {"message_id": 99}}
        else:
            r = {"ok": False, "error_code": 404, "description": "Not Found"}
        b = json.dumps(r).encode()
        self.send_response(200); self.send_header("Content-Type", "application/json"); self.end_headers(); self.wfile.write(b)

    def log_message(self, *a):
        pass


srv = HTTPServer(("127.0.0.1", 8789), Falso)
threading.Thread(target=srv.serve_forever, daemon=True).start()

print("getMe:", tb.llamar(TOKEN, "getMe")["username"])
tb.sondear(TOKEN, tandas=2)
print("llamadas al API:")
for ruta, metodo, cuerpo in vistos:
    print(f"  {ruta}... {metodo} {json.dumps(cuerpo, ensure_ascii=False)[:100]}")
print("secreto correcto:", tb.secreto_valido("mi-secreto", "mi-secreto"))
print("secreto incorrecto:", tb.secreto_valido("mi-secreto", "otro"))
print("sin cabecera:", tb.secreto_valido("mi-secreto", None))
try:
    tb.llamar(TOKEN, "metodoInexistente")
except RuntimeError as e:
    print("error de la API:", e)
