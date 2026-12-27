# Claude Code · Problemas conocidos y trampas

Formato: síntoma · causa · qué hacer · fuente. Todo (doc) salvo que diga lo contrario; consultado el 2026-12-27.

## Seguridad y permisos
- **Una regla `Bash(curl *)` no impide `/usr/bin/curl` ni `sh -c 'curl …'`.** Las reglas de Bash no son un límite de seguridad. Para algo crítico usá un hook `PreToolUse` y/o aislamiento del entorno. ([Permissions](https://code.claude.com/docs/en/permissions))
- **`.claudeignore` no hace nada.** Para ocultar archivos usá reglas `deny` sobre `Read`, por ej. `Read(./.env)`.
- **Una instrucción en CLAUDE.md no se hace cumplir.** Es orientación. Lo que debe cumplirse siempre va en un hook o en permisos.
- **Un deny amplio pisa un allow específico** (orden deny → ask → allow, gana el primero).
- `--dangerously-skip-permissions` = `bypassPermissions`: no preguntar nada. Solo en entornos aislados.

## Modo headless (`claude -p`)
- **`is_error: true` con `subtype: "success"`.** Una sesión no iniciada o un rate limit puede dar `subtype` "success" con `is_error` verdadero. Revisá siempre `is_error` antes de usar `result`.
- **Sin `--bare`, `claude -p` corre los hooks del proyecto y conecta los MCP de `.mcp.json` incluso en carpetas no confiables.** La doc recomienda `--bare` para scripts y dice que será el default de `-p` en el futuro.
- **`--bare` no usa tu login de suscripción.** Necesita `ANTHROPIC_API_KEY` (o `apiKeyHelper` en `--settings`) y además ignora `CLAUDE_CODE_OAUTH_TOKEN`. Esto choca con el plan de "una sola suscripción": decidilo antes de armar flujos.
- **Modo Manual + `-p` = todo lo que pida aprobación se deniega.** Para corridas desatendidas definí `--allowedTools` o `--permission-mode`.
- **`SIGTERM` sale con código 143 y deja sin registrar el turno en curso.** Mandá `SIGINT` primero para cerrar limpio.
- **Procesos en segundo plano:** si Claude lanza una tarea de Bash en background durante `-p`, el shell se cierra unos 5 segundos después del resultado final (v2.1.163+, según la versión en japonés de la doc).
- **`--mcp-config` con `-p` espera hasta `MCP_TIMEOUT` (30 s por defecto)** a que los servidores estén listos.
- `--bg` no se puede combinar con `-p`.
- `--continue` en general saltea sesiones creadas con `claude -p`; `claude -p --continue` sí las incluye.
- `total_cost_usd` y `--max-budget-usd` son **estimaciones del cliente** y pueden diferir de la factura.

## Facturación de `claude -p` con suscripción (sin resolver)
- Estaba anunciado que desde el 2026-06-15 el uso de `claude -p` y del Agent SDK saldría de un crédito mensual aparte (Pro 20 USD, Max 5x 100 USD, Max 20x 200 USD). Luego Anthropic **pausó** el cambio y siguió contando contra los límites de la suscripción. Un fragmento de la página de soporte menciona una actualización del 2026-10-07 sobre créditos de API en planes Max, Ultra y Team que **no pude confirmar**.
- **Qué hacer:** leer hoy la página oficial: [Use the Claude Agent SDK with your plan](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-plan). Es el pendiente "términos de uso de `claude -p` desde n8n" del proyecto de la materia.

## Contexto y memoria
- **La autocompactación puede perder instrucciones detalladas del inicio.** Mitigación: sección "Compact Instructions" en CLAUDE.md o `/compact focus on …`.
- **Un archivo gigante hace fallar la autocompactación** (se detiene tras varios intentos).
- **CLAUDE.md largo = costo en cada pedido.** Mantenerlo corto (<200 líneas) y mover lo ocasional a skills o `.claude/rules/` con `paths:`.
- **Si hay `AGENTS.md` y `CLAUDE.md`, Claude lee solo `CLAUDE.md`** salvo que importes `@AGENTS.md`.
- Los checkpoints **no deshacen acciones remotas** (bases de datos, APIs, deploys).

## Settings
- **JSON estricto:** un comentario o coma final rompe el archivo.
- `~/.claude.json` guarda cuenta, MCP y confianza por proyecto: **no es un archivo de settings para editar a mano**.
- Si un valor no se aplica, mirá `/status` para ver qué fuentes de settings están activas y quién gana.

## Pendiente de verificar (no confirmado por mí)
- Detalle exacto de las reglas de rutas en `Read`/`Edit` (leído en resumen).
- Rutas de `managed-settings.json` por sistema operativo (no estaban en lo que leí).
- Comportamiento real de `claude -p` desde el nodo Execute Command de n8n.
