"""Imita /v1beta/openai/chat/completions para comprobar el formato de las peticiones."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer


class H(BaseHTTPRequestHandler):
    def do_POST(self):
        c = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        print("PETICION", self.path, "| model:", c["model"], "| tools:", bool(c.get("tools")),
              "| authorization:", self.headers.get("authorization"), flush=True)
        if c.get("tools"):
            msg = {"role": "assistant", "content": None, "tool_calls": [
                {"id": "call_1", "type": "function",
                 "function": {"name": "stock", "arguments": json.dumps({"sku": "silla"})}}]}
            fin = "tool_calls"
        else:
            msg = {"role": "assistant", "content": "Hola"}
            fin = "stop"
        r = {"id": "x", "object": "chat.completion", "created": 0, "model": c["model"],
             "choices": [{"index": 0, "message": msg, "finish_reason": fin}],
             "usage": {"prompt_tokens": 5, "completion_tokens": 2, "total_tokens": 7}}
        b = json.dumps(r).encode()
        self.send_response(200); self.send_header("Content-Type", "application/json"); self.end_headers()
        self.wfile.write(b)

    def log_message(self, *a):
        pass


HTTPServer(("127.0.0.1", 8788), H).serve_forever()
