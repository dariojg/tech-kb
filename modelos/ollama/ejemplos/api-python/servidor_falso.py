"""Imita 3 endpoints de Ollama para comprobar que cliente.py arma bien las peticiones."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer


class H(BaseHTTPRequestHandler):
    def _json(self, obj):
        b = json.dumps(obj).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        assert self.path == "/api/tags"
        self._json({"models": [{"name": "llama3.2:latest"}]})

    def do_POST(self):
        cuerpo = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        assert self.path == "/api/chat" and cuerpo["stream"] is False
        if "format" in cuerpo:
            contenido = json.dumps({"pais": "Argentina", "capital": "Buenos Aires"})
        else:
            contenido = "Hola"
        print("PETICION", self.path, json.dumps(cuerpo)[:90], flush=True)
        self._json({"message": {"role": "assistant", "content": contenido}, "done": True})

    def log_message(self, *a):
        pass


HTTPServer(("127.0.0.1", 11434), H).serve_forever()
