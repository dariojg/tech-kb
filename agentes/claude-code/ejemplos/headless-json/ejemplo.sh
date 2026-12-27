#!/usr/bin/env bash
# Claude Code en modo no interactivo con salida estructurada.
# Ejemplo de la doc (headless): extraer nombres de funciones con --json-schema.
set -euo pipefail
out=$(claude -p "Extraé los nombres de las funciones principales de auth.py" \
  --output-format json \
  --json-schema '{"type":"object","properties":{"functions":{"type":"array","items":{"type":"string"}}},"required":["functions"]}')

# Siempre revisar is_error antes de usar el resultado
if [ "$(echo "$out" | jq -r '.is_error')" = "true" ]; then
  echo "Falló: $(echo "$out" | jq -r '.result')" >&2
  exit 1
fi
echo "$out" | jq '.structured_output'
