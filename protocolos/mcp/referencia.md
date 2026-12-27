# Referencia de MCP

## Métodos principales
| Método | Dirección | Uso |
|---|---|---|
| `initialize` | cliente → servidor | Negociar versión y capacidades (hasta 2025-11-25). |
| `notifications/initialized` | cliente → servidor | Confirmar. |
| `tools/list`, `tools/call` | cliente → servidor | Herramientas. |
| `resources/list`, `resources/templates/list`, `resources/read` | cliente → servidor | Recursos. |
| `prompts/list`, `prompts/get` | cliente → servidor | Prompts. |
| `completion/complete` | cliente → servidor | Autocompletar argumentos. |
| `elicitation/create` | servidor → cliente | Pedir un dato a la persona. |

## Definición de herramienta
```json
{
  "name": "stock",
  "description": "Devuelve las unidades disponibles de un producto.",
  "inputSchema": {
    "type": "object",
    "properties": { "sku": { "type": "string" } },
    "required": ["sku"]
  }
}
```
`name`: único por servidor, 1 a 128 caracteres entre letras, números, `_`, `-`, `.`. Sin parámetros: `{ "type": "object", "additionalProperties": false }`. Campos opcionales: `title`, `outputSchema`, `annotations`, `icons`.

## Contenido del resultado
Tipos en `content`: `text`, `image`, `audio`, `resource_link`, `resource`.

## Cabeceras HTTP
`Accept: application/json, text/event-stream` es obligatoria. `Mcp-Session-Id` identifica la sesión en las versiones con sesiones.

## Códigos
`-32602`: parámetros inválidos (por ejemplo herramienta desconocida).
