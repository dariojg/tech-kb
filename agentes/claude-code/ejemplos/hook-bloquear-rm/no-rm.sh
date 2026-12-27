#!/usr/bin/env bash
# Hook PreToolUse: bloquea comandos Bash que empiecen con "rm" (o lo tengan tras ; & |).
# Entrada: JSON por stdin. Salida: exit 2 + motivo por stderr = bloquea la llamada.
command=$(jq -r '.tool_input.command // empty')
if echo "$command" | grep -qE '(^|[;&|] *)rm( |$)'; then
  echo "Bloqueado: no se permiten comandos rm" >&2
  exit 2
fi
exit 0
