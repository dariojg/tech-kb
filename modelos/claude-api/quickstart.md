# Quick start: API de Claude

Objetivo: enviar un mensaje a Claude desde un programa y leer la respuesta.

## Requisitos
- Una clave de API (se crea en la consola de Anthropic). La API se cobra por uso, aparte de cualquier suscripción de chat.
- Python y `uv`.

## 1. Instalar
```bash
uv venv .venv
uv pip install --python .venv/bin/python anthropic
export ANTHROPIC_API_KEY=...     # tu clave; nunca en el código
```

## 2. Hola mundo
```python
import anthropic
client = anthropic.Anthropic()          # lee ANTHROPIC_API_KEY
r = client.messages.create(model="claude-haiku-5-5", max_tokens=1024,
                           messages=[{"role": "user", "content": "Deci hola en una palabra."}])
print(r.content[0].text)
print(r.usage)
```
Salida: el texto de la respuesta y el conteo de tokens de entrada y salida (lo que se factura).

## 3. Probarlo sin gastar
El ejemplo `ejemplos/bucle-de-herramientas/` trae un servidor simulado (`servidor_falso.py`): redirigí el SDK con `ANTHROPIC_BASE_URL` y probás todo el bucle de herramientas sin llamar a la API real. Ver su README.

## Siguiente paso
`conceptos.md` y `ejemplos/bucle-de-herramientas/`.
