"""Imita POST /v1/messages con respuestas guionadas: primero tool_use, luego texto."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

USO = {"input_tokens": 50, "output_tokens": 20, "cache_creation_input_tokens": 0, "cache_read_input_tokens": 0}


class H(BaseHTTPRequestHandler):
    def do_POST(self):
        cuerpo = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        ultimo = cuerpo["messages"][-1]["content"]
        con_resultado = isinstance(ultimo, list) and ultimo[0].get("type") == "tool_result"
        print("PETICION", self.path, "| tools:", [t["name"] for t in cuerpo.get("tools", [])],
              "| ultimo bloque:", "tool_result" if con_resultado else "texto",
              "| x-api-key:", self.headers.get("x-api-key"), "| authorization:", self.headers.get("authorization"), "| anthropic-version:", self.headers.get("anthropic-version"), flush=True)
        if con_resultado:
            r = {"id": "msg_2", "type": "message", "role": "assistant", "model": cuerpo["model"],
                 "content": [{"type": "text", "text": f"Hay {ultimo[0]['content']} sillas."}],
                 "stop_reason": "end_turn", "stop_sequence": None, "usage": USO}
        else:
            r = {"id": "msg_1", "type": "message", "role": "assistant", "model": cuerpo["model"],
                 "content": [{"type": "tool_use", "id": "toolu_01", "name": "stock", "input": {"sku": "silla"}}],
                 "stop_reason": "tool_use", "stop_sequence": None, "usage": USO}
        b = json.dumps(r).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(b)

    def log_message(self, *a):
        pass


HTTPServer(("127.0.0.1", 8787), H).serve_forever()
