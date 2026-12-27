"""Receptor minimo de la Events API de Slack: verifica la firma y responde en menos de 3 segundos."""
import hashlib
import hmac
import json
import time
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

VENTANA_SEGUNDOS = 5 * 60  # Slack: rechazar peticiones con mas de 5 minutos de diferencia


def firma_valida(secreto: str, timestamp: str, cuerpo: bytes, firma: str, ahora=None) -> bool:
    """Calcula v0=HMAC-SHA256('v0:<timestamp>:<cuerpo>') y la compara en tiempo constante."""
    ahora = time.time() if ahora is None else ahora
    try:
        if abs(ahora - int(timestamp)) > VENTANA_SEGUNDOS:
            return False
    except (TypeError, ValueError):
        return False
    base = b"v0:" + timestamp.encode() + b":" + cuerpo
    esperada = "v0=" + hmac.new(secreto.encode(), base, hashlib.sha256).hexdigest()
    return hmac.compare_digest(esperada, firma or "")


def publicar(token: str, canal: str, texto: str, base="https://slack.com/api") -> dict:
    """chat.postMessage con cuerpo JSON y el token de bot en la cabecera Authorization."""
    req = urllib.request.Request(
        f"{base}/chat.postMessage",
        data=json.dumps({"channel": canal, "text": texto}).encode(),
        headers={"Content-Type": "application/json; charset=utf-8", "Authorization": f"Bearer {token}"},
    )
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read())


def crear_handler(secreto, al_recibir_evento):
    class H(BaseHTTPRequestHandler):
        def do_POST(self):
            cuerpo = self.rfile.read(int(self.headers.get("Content-Length", 0)))
            ok = firma_valida(
                secreto,
                self.headers.get("X-Slack-Request-Timestamp"),
                cuerpo,
                self.headers.get("X-Slack-Signature"),
            )
            if not ok:
                self.send_response(401); self.end_headers(); return
            datos = json.loads(cuerpo)
            if datos.get("type") == "url_verification":
                # al configurar la URL, Slack manda un desafio que hay que devolver
                self._responder(200, datos["challenge"].encode(), "text/plain")
                return
            # responder 200 ya mismo; el trabajo real va despues (aca, un callback)
            self._responder(200, b"", "text/plain")
            if datos.get("type") == "event_callback":
                al_recibir_evento(datos["event"])

        def _responder(self, codigo, cuerpo, tipo):
            self.send_response(codigo)
            self.send_header("Content-Type", tipo)
            self.send_header("Content-Length", str(len(cuerpo)))
            self.end_headers()
            self.wfile.write(cuerpo)

        def log_message(self, *a):
            pass

    return H


if __name__ == "__main__":
    import os
    secreto = os.environ["SLACK_SIGNING_SECRET"]
    HTTPServer(("127.0.0.1", 3001), crear_handler(secreto, lambda e: print("evento:", e))).serve_forever()
