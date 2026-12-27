# Quick start: AGENTS.md y skills

Objetivo: crear un `AGENTS.md` y validar tu primera skill.

## 1. Hola mundo de AGENTS.md
En la raíz de cualquier proyecto, creá `AGENTS.md`:
```markdown
# Mi proyecto

- Respondé en español rioplatense.
- Antes de cambiar un archivo, explicá en una frase qué vas a hacer.
```
Abrí un agente (Claude Code, opencode...) en esa carpeta y preguntale "¿qué reglas tenés para este proyecto?". Las repite.

(Claude Code lee `CLAUDE.md`; si no existe, lee `AGENTS.md`. Ver `conceptos.md`.)

## 2. Hola mundo de una skill
Instalá el validador y probá la skill de ejemplo:
```bash
uv venv .venv && uv pip install --python .venv/bin/python skills-ref
cd agentes/skills-agents-md/ejemplos/skill-ficha-de-problema
.venv/bin/agentskills validate ficha-de-problema
.venv/bin/agentskills to-prompt ficha-de-problema
```
`validate` confirma que cumple la especificación; `to-prompt` muestra lo que el agente ve en el nivel de descubrimiento (nombre y descripción).

Probar el script que la skill ejecuta:
```bash
python3 ficha-de-problema/scripts/revisar.py ficha-ejemplo.md
python3 ficha-de-problema/scripts/revisar.py ficha-incompleta.md
```
La primera pasa; la segunda señala lo que falta.

## 3. Usarla con un agente
Copiá la carpeta `ficha-de-problema/` a `.claude/skills/` (Claude Code) o `.opencode/skills/` (opencode) de un proyecto y pedí "revisá esta ficha de problema".

## Siguiente paso
`conceptos.md`.
