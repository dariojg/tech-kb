# Permisos de proyecto

`allow` corre sin preguntar, `ask` pregunta, `deny` bloquea. Orden de evaluación: deny → ask → allow, gana la primera coincidencia.
Va en `.claude/settings.json` (compartido) o `.claude/settings.local.json` (personal).
Recordatorio: las reglas de Bash no son un límite de seguridad (ver `../problemas.md`).

**Estado:** basado en los ejemplos de la doc ([Settings](https://code.claude.com/docs/en/settings), 2026-12-27). **No probado.**
