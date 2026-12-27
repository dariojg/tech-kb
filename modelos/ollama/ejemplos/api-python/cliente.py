"""Cliente minimo de la API de Ollama, solo con la biblioteca estandar."""
import json
import sys
import urllib.request

BASE = "http://localhost:11434"


def post(ruta, cuerpo):
    req = urllib.request.Request(
        BASE + ruta,
        data=json.dumps(cuerpo).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read())


def get(ruta):
    with urllib.request.urlopen(BASE + ruta) as r:
        return json.loads(r.read())


def chat(modelo, mensajes, **opciones):
    """stream=False: una sola respuesta JSON en vez de lineas NDJSON."""
    cuerpo = {"model": modelo, "messages": mensajes, "stream": False}
    if opciones:
        cuerpo["options"] = opciones
    return post("/api/chat", cuerpo)["message"]["content"]


def json_estructurado(modelo, pregunta, esquema):
    """format con un esquema JSON obliga a responder con esa forma."""
    r = post("/api/chat", {
        "model": modelo,
        "messages": [{"role": "user", "content": pregunta}],
        "format": esquema,
        "stream": False,
        "options": {"temperature": 0},
    })
    return json.loads(r["message"]["content"])


def embeddings(modelo, textos):
    return post("/api/embed", {"model": modelo, "input": textos})["embeddings"]


if __name__ == "__main__":
    modelo = sys.argv[1] if len(sys.argv) > 1 else "llama3.2"
    print("modelos:", [m["name"] for m in get("/api/tags")["models"]])
    print(chat(modelo, [{"role": "user", "content": "Deci hola en una palabra."}], temperature=0))
    esquema = {
        "type": "object",
        "properties": {"pais": {"type": "string"}, "capital": {"type": "string"}},
        "required": ["pais", "capital"],
    }
    print(json_estructurado(modelo, "Datos de Argentina", esquema))
