# Skill `resumen-diff`

Ejemplo mínimo de skill con **contexto dinámico**: la línea que empieza con `!` corre `git diff HEAD` antes de que Claude vea el texto y la reemplaza por la salida. `disable-model-invocation: true` hace que solo se dispare a mano con `/resumen-diff`.

**Uso:** copiar la carpeta a `.claude/skills/resumen-diff/` (proyecto) o `~/.claude/skills/resumen-diff/` (personal).

**Estado:** escrita según la doc ([Skills](https://code.claude.com/docs/en/skills), consultada 2026-12-27). **No probada.**
