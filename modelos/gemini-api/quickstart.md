# Quick start: API de Gemini

Objetivo: enviar un mensaje a Gemini desde un programa.

## Requisitos
- Una clave de API de Google AI Studio (https://aistudio.google.com/apikey). Una clave nueva puede tardar cerca de un minuto en activarse.
- Python y `uv`.

## 1. Instalar
```bash
uv venv .venv
uv pip install --python .venv/bin/python openai
export GEMINI_API_KEY=...        # tu clave; nunca en el código
```

## 2. Hola mundo (ruta compatible con OpenAI)
```python
import os
from openai import OpenAI
client = OpenAI(api_key=os.environ["GEMINI_API_KEY"],
                base_url="https://generativelanguage.googleapis.com/v1beta/openai/")
r = client.chat.completions.create(model="gemini-helium",
    messages=[{"role": "user", "content": "Deci hola en una palabra."}])
print(r.choices[0].message.content)
```
Los nombres de modelo cambian: consultá la lista vigente en la documentación.

## 3. Probarlo sin clave (simulador)
```bash
cd modelos/gemini-api/ejemplos/cliente-compatible-openai
uv venv .venv && uv pip install --python .venv/bin/python openai
.venv/bin/python servidor_falso.py &
GEMINI_BASE_URL=http://127.0.0.1:8788/v1beta/openai/ GEMINI_API_KEY=x .venv/bin/python cliente.py
```
Salida:
```text
respuesta: Hola
pide llamar a: stock {'sku': 'silla'}
```

## Atención con el nivel gratuito
Según la tabla de precios, el contenido enviado en el nivel gratuito se usa para mejorar productos de Google: no envíes datos confidenciales (ver `conceptos.md`, sección 8).

## Siguiente paso
`conceptos.md`.
