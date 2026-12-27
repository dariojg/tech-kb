# Cliente de Gemini por la ruta compatible con OpenAI

## Escenario
Querés poder cambiar de proveedor sin reescribir tu código. Con la ruta compatible de Gemini, un cliente escrito para OpenAI sirve también para Gemini.

## Archivos
- `cliente.py`: una pregunta simple y un pedido de herramienta.
- `servidor_falso.py`: imita `/v1beta/openai/chat/completions` para probar sin clave.

## Requisitos
```bash
uv venv .venv
uv pip install --python .venv/bin/python openai
```

## Probarlo sin gastar (simulador)
```bash
.venv/bin/python servidor_falso.py &
GEMINI_BASE_URL=http://127.0.0.1:8788/v1beta/openai/ GEMINI_API_KEY=x .venv/bin/python cliente.py
```
Salida:
```text
respuesta: Hola
pide llamar a: stock {'sku': 'silla'}
```
El simulador comprobó que el SDK envía a la ruta `/v1beta/openai/chat/completions`, con `Authorization: Bearer <clave>` y el modelo pedido, y que acepta `tools`. Las respuestas son fijas.

## Con Gemini real
```bash
export GEMINI_API_KEY=...        # de https://aistudio.google.com/apikey
.venv/bin/python cliente.py
```
Usa el modelo `gemini-helium` por defecto (variable `MODELO`); comprobá en la página de modelos cuáles existen. Recordá que en el nivel gratuito lo que envíes puede usarse para mejorar los productos de Google.

## Cambiar de proveedor
```bash
# Ollama local
GEMINI_BASE_URL=http://localhost:11434/v1/ GEMINI_API_KEY=ollama MODELO=llama3.2 .venv/bin/python cliente.py
```
(Los nombres de variables dicen "GEMINI" por el ejemplo, pero el código solo usa una URL base, una clave y un modelo.)

## Variaciones
- Completá el bucle: devolvé el resultado de `stock` con un mensaje de rol `tool` y leé la respuesta final.
- Pedí salida estructurada con `response_format`.
- Comparalo con el ejemplo «bucle-de-herramientas» de *API de Claude*: ¿qué cambia en el formato?

## Ver también
- [El ejemplo «bucle-de-herramientas» de API de Claude](../../../claude-api/ejemplos/bucle-de-herramientas/README.md)
