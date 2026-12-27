# Claude Code

Agente de programación de Anthropic para la terminal (también disponible en IDE, app de escritorio y navegador). Es un *harness agéntico*: le da herramientas a un modelo y administra su contexto.

- **Categoría:** Agentes y código
- **Licencia:** software propietario de Anthropic _(verificar términos exactos)_
- **Versión probada:** ninguna todavía
- **Estado:** leído en la documentación oficial (2026-12-27); **nada probado por mí**. Ver "Estado de verificación".

## Fuentes oficiales
Abiertas y leídas el 2026-12-27: how-claude-code-works, features-overview, cli-reference, headless, memory, settings, permissions, hooks y skills. Solo vistas en resultados de búsqueda (sin abrir): llms.txt, overview, setup, changelog y la página de soporte de facturación.
- Documentación (índice): https://code.claude.com/docs/llms.txt
- Visión general: https://code.claude.com/docs/en/overview
- Cómo funciona: https://code.claude.com/docs/en/how-claude-code-works
- Extender (CLAUDE.md, skills, hooks, MCP, plugins): https://code.claude.com/docs/en/features-overview
- Instalación: https://code.claude.com/docs/en/setup
- Referencia de la CLI: https://code.claude.com/docs/en/cli-reference
- Modo headless (`-p`): https://code.claude.com/docs/en/headless
- Memoria y CLAUDE.md: https://code.claude.com/docs/en/memory
- Settings: https://code.claude.com/docs/en/settings
- Permisos: https://code.claude.com/docs/en/permissions
- Hooks: https://code.claude.com/docs/en/hooks
- Skills: https://code.claude.com/docs/en/skills
- Changelog: https://code.claude.com/docs/en/changelog
- Facturación del Agent SDK / `claude -p` con suscripción: https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-plan

El sitio `docs.claude.com/en/docs/claude-code` es una versión vieja; la vigente está en `code.claude.com`.

## Qué es y para qué sirve
Lee tu proyecto, edita archivos, corre comandos y verifica el resultado en un bucle. Se usa de tres maneras: **interactivo** (conversación en la terminal), **no interactivo** (`claude -p`, para scripts y automatización) y **como biblioteca** (Agent SDK).

Se vuelve realmente útil cuando lo configurás: CLAUDE.md (reglas), skills (procedimientos), hooks (garantías), MCP (conexiones) y permisos.

## Cómo leer esta carpeta (orden sugerido)
1. `conceptos.md`: el modelo mental. Leelo primero.
2. `referencia.md`: instalación, flags, rutas y formatos para tener a mano.
3. `problemas.md`: trampas y límites. Importante antes de automatizar.
4. `ejemplos/`: cuatro ejemplos chicos (hook, skill, permisos, `-p` estructurado).

## Alternativas y cuándo conviene cada una
- **opencode** (`../opencode/`): agente de terminal abierto, agnóstico del proveedor del modelo; sirve cuando querés usar un modelo gratuito o local.
- Los demás agentes de terminal existen pero no los analicé todavía.

## Estado de verificación
| Parte | Estado |
|---|---|
| Conceptos, referencia, problemas | leído en la doc oficial; algunas secciones vía resumen (marcadas) |
| Ejemplo hook `no-rm.sh` | probado a mano con entradas simuladas; **no** dentro de una sesión real |
| Ejemplos skill, permisos, `-p` | escritos según la doc; **no probados** |
| `claude -p` desde n8n | sin probar |

## Contenido de esta carpeta
- `conceptos.md`, `referencia.md`, `problemas.md`
- `ejemplos/hook-bloquear-rm/`, `ejemplos/skill-resumen-diff/`, `ejemplos/settings-permisos/`, `ejemplos/headless-json/`
