# Referencia de skills y AGENTS.md

## Validador oficial
```bash
uv pip install skills-ref
agentskills validate <carpeta-de-la-skill>
agentskills read-properties <carpeta>    # JSON con los metadatos
agentskills to-prompt <carpeta>          # XML <available_skills>
```
La especificación nombra la herramienta `skills-ref`; el comando instalado es `agentskills` (versión 0.1.1 en las pruebas).

## Encabezado de SKILL.md
`name`, `description` (obligatorios); `license`, `compatibility`, `metadata`, `allowed-tools` (opcionales). Ejemplo de `allowed-tools`: `Bash(git:*) Bash(jq:*) Read`.

## Ubicaciones
Claude Code: `.claude/skills/`, `~/.claude/skills/`. opencode: `.opencode/skills/`, `~/.config/opencode/skills`, y también `.claude/skills` y `.agents/skills`.

## Importar AGENTS.md desde CLAUDE.md
```markdown
@AGENTS.md
```
Las rutas relativas se resuelven desde el archivo que importa; se admiten hasta cuatro niveles.

## Configuración de otras herramientas
Aider: `read: AGENTS.md` en `.aider.conf.yml`. Gemini CLI: `{ "context": { "fileName": "AGENTS.md" } }` en `.gemini/settings.json`.

## Migrar de AGENT.md
```bash
mv AGENT.md AGENTS.md && ln -s AGENTS.md AGENT.md
```
