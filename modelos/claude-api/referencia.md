# Referencia de la API de Claude

## Punto de acceso
`POST https://api.anthropic.com/v1/messages`

## Cabeceras
| Cabecera | Valor |
|---|---|
| `x-api-key` | clave (o `Authorization: Bearer <token>`) |
| `anthropic-version` | versión de la API (ejemplo de la documentación: `2026-10-21`) |
| `content-type` | `application/json` |
| `anthropic-workspace-id` | solo para claves que abarcan varios espacios de trabajo |

## Cuerpo
`model`, `max_tokens`, `messages`, `system`, `tools`, `stream`, `cache_control`, `tool_choice`, `stop_sequences`, `thinking`, `output_config`.

## Valores de `stop_reason`
`end_turn`, `max_tokens`, `stop_sequence`, `tool_use`, `pause_turn`, `refusal`, entre otros.

## Bloques
`text`, `tool_use` (`id`, `name`, `input`), `tool_result` (`tool_use_id`, `content`, `is_error`).

## SDK de Python
```bash
pip install anthropic
```
```python
import anthropic
client = anthropic.Anthropic()          # lee ANTHROPIC_API_KEY
r = client.messages.create(model="claude-haiku-5-5", max_tokens=1024,
                           messages=[{"role": "user", "content": "Hola"}])
print(r.content[0].text, r.usage)
```
`ANTHROPIC_BASE_URL` redirige el SDK (útil para pruebas con un servidor simulado).

## Conteo de tokens
`POST /v1/messages/count_tokens` → `{"input_tokens": N}`.

## Caché
`"cache_control": {"type": "ephemeral"}` o `{"type": "ephemeral", "ttl": "1h"}`; hasta 4 puntos de corte; mínimo de tokens según modelo.

## Cabeceras de límites
`retry-after`, `anthropic-ratelimit-requests-*`, `-tokens-*`, `-input-tokens-*`, `-output-tokens-*` (cada una con `limit`, `remaining` y `reset`).

## Modelos
Lista vigente: https://platform.claude.com/docs/en/about-claude/models/overview. Identificadores de la documentación consultada: `claude-fable-5-2`, `claude-opus-5-6`, `claude-sonnet-5-6`, `claude-haiku-5-5`.
