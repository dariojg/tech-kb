# `claude -p` con salida estructurada: Claude Code como una pieza más de tu automatización

## El escenario
Tenés un flujo (un script, un cron, o un flujo de n8n) que necesita que alguien **lea código y devuelva datos**: "¿qué funciones expone este módulo?" para armar un índice, o "¿qué archivos de este PR tocan autenticación?" para decidir quién lo revisa.

En una conversación, Claude responde con texto libre que **un programa no puede leer con confianza**. Lo que necesitás es una respuesta con **forma fija**, que tu script pueda procesar sin adivinar.

## La idea
Con `-p` (de *print*), Claude Code deja de ser una conversación: recibe un prompt, trabaja, imprime el resultado y termina, como cualquier comando. Con `--json-schema` además **garantiza que lo que devuelve cumple una forma que vos definís**.

## El ejemplo
```bash
claude -p "Extraé los nombres de las funciones principales de auth.py" \
  --output-format json \
  --json-schema '{
    "type": "object",
    "properties": { "functions": { "type": "array", "items": { "type": "string" } } },
    "required": ["functions"]
  }'
```

- **`-p "…"`**: el pedido, sin interacción.
- **`--output-format json`**: la salida es un objeto JSON (no texto suelto).
- **`--json-schema`**: el contrato. Acá dice "un objeto con un campo `functions` que es una lista de textos".

## Qué devuelve
Un objeto con varios campos. Los que importan:
```json
{
  "result": "…",
  "session_id": "3f1c…",
  "is_error": false,
  "total_cost_usd": 0.02,
  "structured_output": { "functions": ["login", "logout", "verify_token"] }
}
```
Tu dato está en **`structured_output`**. El resto es información de la ejecución.

## El script completo (`ejemplo.sh`)
```bash
out=$(claude -p "Extraé los nombres de las funciones principales de auth.py" \
  --output-format json --json-schema '{…}')

if [ "$(echo "$out" | jq -r '.is_error')" = "true" ]; then
  echo "Falló: $(echo "$out" | jq -r '.result')" >&2
  exit 1
fi
echo "$out" | jq '.structured_output'
```
Siempre revisá **`is_error` antes de usar el resultado**. Un login vencido o un límite de uso pueden volver con `subtype: "success"` aunque haya fallado, así que no alcanza con mirar el código de salida.

## Variaciones

**Procesar muchos archivos con un bucle:**
```bash
for f in src/*.py; do
  claude -p "Listá las funciones públicas de $f" \
    --output-format json --json-schema "$(cat esquema.json)" \
  | jq -c --arg f "$f" '{archivo: $f, funciones: .structured_output.functions}'
done > indice.jsonl
```

**Pasar el contenido por pipe en vez de pedir que lo lea:**
```bash
git diff main | claude -p "¿Este cambio toca autenticación? Respondé sí o no y por qué" \
  --output-format json --json-schema '{"type":"object","properties":{"toca":{"type":"boolean"},"motivo":{"type":"string"}},"required":["toca","motivo"]}'
```

**Seguir una conversación en el paso siguiente** (guardando el `session_id`):
```bash
id=$(claude -p "Empezá a revisar auth.py" --output-format json | jq -r '.session_id')
claude -p "Ahora enfocate en el manejo de errores" --resume "$id"
```

**Darle permiso para escribir** (sin nadie para aprobar, lo que pida aprobación se deniega por defecto):
```bash
claude -p "Corregí los errores de lint" --permission-mode acceptEdits --allowedTools "Bash(npm run lint)" "Edit"
```

## Usarlo desde n8n
En n8n, el nodo **Execute Command** corre el comando en tu máquina. Ponés el `claude -p …` ahí, y el nodo siguiente recibe la salida JSON. Tres cuidados:
1. n8n tiene que correr **en tu máquina** (no en la nube ni en un contenedor aislado), para poder llamar a `claude`.
2. Pasá siempre `--output-format json` y revisá `is_error` en un nodo condicional.
3. Poné `--max-turns` o `--max-budget-usd` como tope para que un error no gaste de más.

## Para scripts reproducibles: `--bare`
`--bare` hace que Claude arranque **sin** leer hooks, skills, MCP ni CLAUDE.md del directorio. Es más rápido y el resultado no depende de la configuración de cada máquina. La contra: en ese modo **no usa el login de tu suscripción** y necesita `ANTHROPIC_API_KEY`. Detalle en los problemas conocidos de *Claude Code*.

## Qué aprendiste con este ejemplo
`-p` convierte a Claude Code en **un comando**; `--json-schema` convierte su respuesta en **un dato con forma garantizada**; y `is_error` es lo primero que se revisa. Con eso, un agente pasa de ser un chat a ser **una pieza de un sistema**.

Basado en: [Headless](https://code.claude.com/docs/en/headless) y [CLI reference](https://code.claude.com/docs/en/cli-reference). Concepto completo en los conceptos de *Claude Code*, sección 11.

## Ver también
- [Los problemas conocidos de Claude Code](../../problemas.md)
- [Los conceptos de Claude Code](../../conceptos.md)
