# Claude Code · Referencia

Fuente: documentación oficial en code.claude.com, consultada el 2026-12-27. **(doc)** = leído en la doc; **(resumen)** = lo leí a través de un resumen, conviene confirmar en la página. Nada está probado por mí todavía. Las versiones cambian rápido: verificá con `claude --version`.

## Instalación (doc: [Setup](https://code.claude.com/docs/en/setup))
```bash
# macOS, Linux, WSL (instalador nativo, recomendado)
curl -fsSL https://claude.ai/install.sh | bash
# Windows PowerShell
irm https://claude.ai/install.ps1 | iex
# Homebrew
brew install --cask claude-code
```
- Abrí una terminal nueva y verificá: `claude --version`, y `claude doctor` para diagnóstico.
- El instalador no imprime progreso mientras descarga: es normal.
- Si `claude` no se encuentra, el directorio de instalación (`~/.local/bin`) no está en el `PATH`.
- Se actualiza solo en segundo plano. Fijar versión: `bash -s 2.1.89` (ejemplo de la doc).
- Hay paquetes apt/dnf/apk. En Alpine hay que instalar dependencias extra.

## Comandos principales (doc: [CLI reference](https://code.claude.com/docs/en/cli-reference))
| Comando | Qué hace |
|---|---|
| `claude` | sesión interactiva |
| `claude "consulta"` | sesión interactiva con un prompt inicial |
| `claude -p "consulta"` | modo no interactivo: responde y sale |
| `claude update` | actualiza |
| `claude install [versión]` | instala/reinstala el binario (`stable`, `latest` o versión) |
| `claude doctor` | diagnóstico de solo lectura |
| `claude auth login [--console\|--sso\|--email]` | iniciar sesión (`--console` = facturación por API) |
| `claude auth status` | estado en JSON (sale con 0 si hay sesión, 1 si no) |
| `claude setup-token` | genera un token OAuth de larga duración para CI/scripts (requiere suscripción) |
| `claude mcp add\|login\|logout` | administrar servidores MCP |
| `claude plugin`, `claude agents` | plugins y agentes |

## Flags clave de `-p` / modo headless (doc)
| Flag | Efecto |
|---|---|
| `--output-format` | `text` (default), `json`, `stream-json` |
| `--input-format` | `text` o `stream-json` |
| `--json-schema '<schema>'` | valida la salida contra un JSON Schema (solo con `-p`) |
| `--allowedTools` | herramientas que corren sin preguntar, con sintaxis de reglas |
| `--disallowedTools` | reglas de denegación |
| `--tools` | restringe herramientas integradas (`""` = ninguna) |
| `--permission-mode` | `default`, `acceptEdits`, `plan`, `auto`, `dontAsk`, `bypassPermissions` |
| `--permission-prompts none` | niega todo lo que preguntaría (v2.1.259+) |
| `--continue`, `-c` | continúa la última conversación del directorio |
| `--resume`, `-r` | retoma por ID o nombre |
| `--fork-session` | con resume/continue, crea un ID nuevo |
| `--session-id` | fija un UUID |
| `--no-session-persistence` | no guarda la sesión (solo `-p`) |
| `--model` | alias (`sonnet`, `opus`, `haiku`, `fable`) o nombre completo |
| `--fallback-model` | lista de reemplazo, ej. `sonnet,haiku` |
| `--append-system-prompt[-file]` | agrega al prompt del sistema |
| `--system-prompt[-file]` | **reemplaza** todo el prompt del sistema |
| `--bare` | modo mínimo: no autodescubre hooks, skills, MCP, memoria ni CLAUDE.md |
| `--mcp-config`, `--strict-mcp-config` | cargar MCP desde JSON / solo esos |
| `--settings` | archivo o JSON de settings |
| `--add-dir` | directorios extra |
| `--max-turns` | tope de turnos (solo `-p`) |
| `--max-budget-usd` | corta al llegar a ese costo estimado (solo `-p`) |
| `--verbose` | obligatorio con `stream-json` |

**`--dangerously-skip-permissions`** equivale a `--permission-mode bypassPermissions`. Evitalo salvo en entornos aislados.

### Cómo funciona `-p` (doc: [Headless](https://code.claude.com/docs/en/headless))
- El prompt puede venir por argumento o por stdin: `cat error.txt | claude -p 'explicá la causa' > salida.txt` (stdin tope 10 MB).
- Salida `json`: un objeto con `result`, `session_id`, `is_error`, `subtype`, `total_cost_usd` y `structured_output` (si usaste `--json-schema`). **Revisá `is_error` antes de usar `result`.**
- `stream-json`: JSON por línea (eventos `system/init`, `system/api_retry`, `result`, …).
- Sesiones en scripts:
  ```bash
  session_id=$(claude -p "Empezá una revisión" --output-format json | jq -r '.session_id')
  claude -p "Seguí con eso" --resume "$session_id"
  ```
- Los comandos de barra funcionan si el prompt empieza con `/nombre-de-skill`; los exclusivos de terminal (`/login`) no.
- Códigos de salida: 0 éxito, distinto de 0 falla. Algunas fallas dentro de la corrida (por ej. falta de autenticación) se imprimen como resultado en stdout.

### Permisos en headless (doc)
- `--allowedTools "Bash(git commit *)"`: el espacio antes de `*` importa (no matchea `git commit-tree`).
- En modo Manual con `-p`, todo lo que necesite aprobación se **deniega**, salvo que un hook `PermissionRequest` o `--permission-prompt-tool` lo apruebe.
- `acceptEdits` aprueba ediciones y comandos simples de archivos; el resto del shell y la red siguen necesitando una regla `allow`.
- Para corridas sin supervisión: `--permission-mode auto` + `--permission-prompts none`.

## CLAUDE.md (doc: [Memory](https://code.claude.com/docs/en/memory))
| Ámbito | Ruta |
|---|---|
| Gestionado | Linux/WSL `/etc/claude-code/CLAUDE.md`; macOS `/Library/Application Support/ClaudeCode/CLAUDE.md` |
| Usuario | `~/.claude/CLAUDE.md` |
| Proyecto | `./CLAUDE.md` o `./.claude/CLAUDE.md` |
| Local | `./CLAUDE.local.md` (agregar a `.gitignore`) |

- Se cargan **todos** los que correspondan (se concatenan, no se pisan): del directorio de trabajo y de cada directorio hacia arriba, desde el más general al más específico.
- Los de subdirectorios se cargan bajo demanda, cuando Claude lee o edita archivos ahí.
- Los comentarios HTML `<!-- -->` se quitan antes de inyectar.
- **Imports:** `@ruta/al/archivo` (relativa al archivo que importa). Recursivo hasta 4 niveles. Se ignoran dentro de bloques de código.
- **`.claude/rules/*.md`:** se cargan al inicio con la misma prioridad que `.claude/CLAUDE.md`. Con frontmatter `paths:` solo cuando se tocan archivos que coinciden.
- **AGENTS.md:** por defecto Claude lo lee **solo si no existe ningún CLAUDE.md**. Para tener ambos, poné `@AGENTS.md` al principio de tu `CLAUDE.md` (o un symlink, con la salvedad de que Edit/Write no escriben a través del link). Requiere v2.1.277+.
- **Memoria automática:** tipos `user`, `feedback`, `project`, `reference`; índice en `MEMORY.md` (se cargan las primeras 200 líneas o 25 KB). Se administra con `/memory`. (parte en resumen)

## Settings (doc: [Settings](https://code.claude.com/docs/en/settings))
| Ámbito | Archivo |
|---|---|
| Usuario | `~/.claude/settings.json` |
| Proyecto compartido | `.claude/settings.json` (se commitea) |
| Proyecto local | `.claude/settings.local.json` (fuera de git) |
| Gestionado | `managed-settings.json` |

- **Precedencia (mayor a menor):** gestionado → línea de comandos (`--settings`) → proyecto local → proyecto compartido → usuario.
- Las **listas se combinan** (por ej. `permissions.allow`); los valores simples (por ej. `model`) los decide el de mayor prioridad.
- JSON estricto (sin comentarios ni comas finales). Se recarga al cambiar el archivo.
- `/status` muestra las fuentes de settings en uso. `$schema`: `https://json.schemastore.org/claude-code-settings.json`.

## Permisos (doc: [Permissions](https://code.claude.com/docs/en/permissions))
- Formato: `Herramienta` o `Herramienta(especificador)`. Nombre solo = todos los usos.
- **Orden de evaluación: deny → ask → allow. Gana la primera coincidencia.** Un deny amplio pisa un allow más específico.
- Ejemplos: `Bash(npm run *)`, `Read(./.env)`, `WebFetch(domain:example.com)`, `mcp__servidor__herramienta`, `mcp__servidor__*`.
- `Bash(ls *)` matchea `ls` pero no `lsof`; `Bash(ls*)` matchea ambos.
- Rutas en Read/Edit (resumen): `//ruta` absoluta, `~/ruta` home, `ruta` relativa al directorio actual.
- Otras claves: `defaultMode`, `permissions.additionalDirectories`.

## Hooks (doc: [Hooks](https://code.claude.com/docs/en/hooks))
- Se configuran en cualquier archivo de settings, en `hooks/hooks.json` de un plugin, o en el frontmatter de una skill/subagente. Se combinan entre niveles.
- Estructura: `hooks` → evento → lista de grupos con `matcher` → lista de handlers.
- Tipos de handler: `command`, `http`, `mcp_tool`, `prompt`, `agent`.
- Campos: `timeout` (600 s por defecto en command/http/mcp), `if` (sintaxis de permisos), `async`, `once`, `onFailure` (`continue` o `block`).
- `matcher`: `*`/vacío = todo; letras/dígitos/`_`/`-`/`|` = nombres exactos; cualquier otro carácter = regex.
- **Eventos más usados:** `SessionStart`, `UserPromptSubmit`, `PreToolUse`, `PermissionRequest`, `PostToolUse`, `Stop`, `SubagentStop`, `PreCompact`, `SessionEnd` (la lista completa tiene 34).
- **Entrada:** JSON por stdin (`session_id`, `transcript_path`, `cwd`, `hook_event_name`; en `PreToolUse` además `tool_name`, `tool_input`).
- **Códigos de salida:** `0` éxito (el JSON de stdout se aplica); **`2` bloqueo** (stderr es el motivo; en `PreToolUse` bloquea la llamada, en `PostToolUse` no); otro = error no bloqueante.
- **Salida JSON:** `continue`, `stopReason`, `systemMessage`, `decision`/`reason`; en `PreToolUse`, `permissionDecision` = `allow`/`deny`/`ask`/`defer`.
- Ejemplo completo en `ejemplos/hook-bloquear-rm/`.

## Skills (doc: [Skills](https://code.claude.com/docs/en/skills))
| Ámbito | Ruta |
|---|---|
| Personal | `~/.claude/skills/<nombre>/SKILL.md` |
| Proyecto | `.claude/skills/<nombre>/SKILL.md` |
| Anidada | `<subdir>/.claude/skills/<nombre>/SKILL.md` |
| Plugin | `<plugin>/skills/<nombre>/SKILL.md` → `/plugin:nombre` |

- Estructura: `SKILL.md` (obligatorio) + archivos de apoyo (`reference.md`, `scripts/…`). Mantené `SKILL.md` bajo 500 líneas.
- Frontmatter (todos opcionales): `name`, `description`, `argument-hint`, `disable-model-invocation`, `user-invocable`, `allowed-tools`, `model`, `effort`, `context: fork`, `agent`, `hooks`, `paths`.
- Contexto dinámico: una línea `` !`git diff HEAD` `` corre el comando antes de que Claude vea la skill y la reemplaza por la salida.
- Ejemplo en `ejemplos/skill-resumen-diff/`.
