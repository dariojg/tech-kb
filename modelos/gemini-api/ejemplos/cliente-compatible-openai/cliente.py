"""Llama a Gemini por su ruta compatible con OpenAI.

Uso real:  GEMINI_API_KEY=... python cliente.py
Pruebas:   GEMINI_BASE_URL=http://127.0.0.1:8788/v1beta/openai/ GEMINI_API_KEY=x python cliente.py
"""
import json
import os

from openai import OpenAI

BASE = os.getenv("GEMINI_BASE_URL", "https://generativelanguage.googleapis.com/v1beta/openai/")
MODELO = os.getenv("MODELO", "gemini-helium")

client = OpenAI(api_key=os.environ["GEMINI_API_KEY"], base_url=BASE)

# 1) pregunta simple
r = client.chat.completions.create(
    model=MODELO,
    messages=[{"role": "user", "content": "Deci hola en una palabra."}],
)
print("respuesta:", r.choices[0].message.content)

# 2) herramienta: el modelo pide llamar a una funcion
herramientas = [{
    "type": "function",
    "function": {
        "name": "stock",
        "description": "Unidades disponibles de un producto por codigo.",
        "parameters": {"type": "object", "properties": {"sku": {"type": "string"}}, "required": ["sku"]},
    },
}]
r = client.chat.completions.create(
    model=MODELO,
    messages=[{"role": "user", "content": "Cuantas sillas hay?"}],
    tools=herramientas,
)
llamada = r.choices[0].message.tool_calls[0]
print("pide llamar a:", llamada.function.name, json.loads(llamada.function.arguments))
