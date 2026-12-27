# `claude -p` con salida estructurada

Corre Claude Code sin interacción y valida la salida contra un JSON Schema. Chequea `is_error` porque un login faltante o un rate limit pueden venir con `subtype: "success"`.

**Estado:** adaptado de la doc ([Headless](https://code.claude.com/docs/en/headless), 2026-12-27). **No ejecutado.** Para usarlo en scripts, la doc recomienda sumar `--bare` (pero entonces necesita `ANTHROPIC_API_KEY`; ver `../problemas.md`).
