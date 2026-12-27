# Referencia de opencode

## Instalación
```bash
npm install -g @opencode/cli
curl -fsSL https://opencode.ai/v2/install | bash
```
Con npm 12, el `postinstall` queda bloqueado: `npm install-scripts approve @opencode/cli` y `npm rebuild @opencode/cli`. Sin eso, el comando falla con `postinstall script was not run`.

## Comandos
| Comando | Uso |
|---|---|
| `opencode [directorio]` | Interfaz interactiva. |
| `opencode run "..."` | Una consigna, sin interfaz. |
| `opencode mini` | Interfaz mínima. |
| `opencode models` | Listar modelos disponibles. |
| `opencode auth` | Credenciales. |
| `opencode mcp add/list/auth/logout` | Servidores MCP. |
| `opencode debug config/agents/paths` | Depuración. |
| `opencode service start/stop/status` | Servidor en segundo plano. |
| `opencode acp` | Servidor del protocolo de agentes para editores. |
| `opencode upgrade` | Actualizar. |

Banderas: `--standalone`, `--server <url>`, `--auto` (aprueba lo no denegado), `--continue`, `--session`, `--model`.

## Configuración (claves vistas)
`model`, `instructions`, `permissions`, `mcp.servers`, `agents`, `commands`, `providers`.

## Proveedor remoto o por proxy
```json
{ "providers": { "ollama": { "settings": { "baseURL": "https://host/v1", "apiKey": "{env:OLLAMA_API_KEY}" } } } }
```

## Archivos del proyecto
`opencode.json`, `AGENTS.md`, `.opencode/agents/*.md`, `.opencode/commands/*.md`, `.opencode/skills/<id>/SKILL.md`.

## Variables útiles
`OPENCODE_DISABLE_PROJECT_CONFIG=1`, `OPENCODE_DISABLE_FREE_MODELS=1`.
