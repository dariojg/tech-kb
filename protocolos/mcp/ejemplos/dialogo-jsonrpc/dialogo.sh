#!/usr/bin/env bash
# Conversa con un servidor MCP por HTTP usando solo curl.
# Uso: ./dialogo.sh http://127.0.0.1:8765/mcp
set -euo pipefail
U=${1:?falta la URL del servidor}
H=(-H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream')
HDR=$(mktemp)

echo "1) initialize"
curl -s -D "$HDR" -X POST "$U" "${H[@]}" -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"curl","version":"1"}}}'
S=$(grep -i 'mcp-session-id' "$HDR" | awk '{print $2}' | tr -d '\r')

echo "2) notifications/initialized (sin respuesta)"
curl -s -o /dev/null -X POST "$U" "${H[@]}" -H "Mcp-Session-Id: $S" -d '{"jsonrpc":"2.0","method":"notifications/initialized"}'

echo "3) tools/list"
curl -s -X POST "$U" "${H[@]}" -H "Mcp-Session-Id: $S" -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}'

echo "4) tools/call"
curl -s -X POST "$U" "${H[@]}" -H "Mcp-Session-Id: $S" -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"stock","arguments":{"sku":"SILLA"}}}'
