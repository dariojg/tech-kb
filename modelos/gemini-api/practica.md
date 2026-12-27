# Práctica de la API de Gemini

## Ejercicios
**1.** Creá una clave en Google AI Studio y guardala en `GEMINI_API_KEY`.
**2.** Hacé la primera llamada con `curl` a la API nativa.
**3.** Repetí con `google-genai`. Mirá `usage` en la respuesta.
**4.** Corré `ejemplos/cliente-compatible-openai/` con el simulador y con Gemini.
**5.** Apuntá el mismo cliente a Ollama cambiando solo tres valores.
<details><summary>Pista</summary>`base_url`, `api_key` y `model`.</details>
**6.** Leé la tabla de precios y anotá, por modelo, si hay nivel gratuito y si el contenido se usa para mejorar productos.
**7.** Probá la salida estructurada y validala con un esquema.
**8.** Generá embeddings de tres frases y calculá la similitud (`fundamentos/embeddings/`).

## Proyecto integrador
Tu sistema con dos proveedores intercambiables: uno principal y uno de reemplazo, con una prueba que verifique que ambos devuelven un resultado válido para las mismas tres consignas.

## Autoevaluación
- ¿Qué tres valores cambian al pasar de Gemini a Ollama por la ruta compatible?
- ¿Por qué no usar el nivel gratuito con datos de terceros?
- ¿Por qué hay que reenviar las herramientas en cada llamada en la API nativa?
- ¿Qué riesgo tiene un alias como `gemini-flash-latest`?
