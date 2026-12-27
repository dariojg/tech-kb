# Referencia de la API de Gemini

## Instalación
```bash
pip install -U google-genai         # SDK de Google
pip install openai                  # para la ruta compatible
```
JavaScript: `@google/genai`.

## Autenticación
Variable `GEMINI_API_KEY` o `GOOGLE_API_KEY`. En REST, cabecera `x-goog-api-key`. En la ruta compatible, `Authorization: Bearer`.

## Puntos de acceso
| Uso | URL |
|---|---|
| API nativa (Interactions) | `https://generativelanguage.googleapis.com/v1beta/interactions` |
| Embeddings | `https://generativelanguage.googleapis.com/v1beta/models/<modelo>:embedContent` |
| Compatible con OpenAI | `https://generativelanguage.googleapis.com/v1beta/openai/` |

## Interactions: campos de la petición
`model`, `input`, `system_instruction`, `generation_config`, `tools`, `response_format`, `previous_interaction_id`, `store`, `stream`.
Respuesta: `id`, `status`, `model`, `usage` (`total_tokens`, `total_input_tokens`, `total_output_tokens`), `steps`.

## Embeddings
`client.models.embed_content(model="gemini-embedding-2", contents="...")`. Dimensión por defecto 3072; `output_dimensionality` la reduce.

## Límites y precios
Tablas por modelo en las páginas de límites y de precios; cambian.
