#!/usr/bin/env bash
# Genera un .png por cada .mmd del repositorio (los fuentes de los diagramas).
# Uso: ./render-diagramas.sh            (todos)
#      ./render-diagramas.sh ruta.mmd   (uno)
set -euo pipefail
AQUI="$(cd "$(dirname "$0")" && pwd)"
RAIZ="$(dirname "$AQUI")"
MMDC="$AQUI/node_modules/.bin/mmdc"
renderizar() {
  local f="$1"; local out="${f%.mmd}.png"
  "$MMDC" -q -i "$f" -o "$out" -c "$AQUI/mermaid.json" -b white -s 3 >/dev/null
  echo "ok  ${f#$RAIZ/}"
}
if [ $# -gt 0 ]; then for f in "$@"; do renderizar "$(realpath "$f")"; done
else find "$RAIZ" -name '*.mmd' -not -path '*/node_modules/*' | sort | while read -r f; do renderizar "$f"; done
fi
