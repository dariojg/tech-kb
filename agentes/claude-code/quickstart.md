# Quick start: Claude Code

Objetivo: instalar Claude Code y obtener tu primera respuesta.

## Requisitos
Una suscripción de Claude o acceso a la API, y una terminal.

## 1. Instalar
```bash
# macOS, Linux, WSL
curl -fsSL https://claude.ai/install.sh | bash
claude --version
```
Si `claude` no se encuentra, agregá `~/.local/bin` al `PATH`. En Windows: `irm https://claude.ai/install.ps1 | iex`.

## 2. Hola mundo
```bash
cd cualquier-proyecto
claude
```
La primera vez te pide iniciar sesión. Después escribí: `explicame qué hay en esta carpeta`. Claude lee archivos y responde.

Una sola consigna, sin interfaz:
```bash
claude -p "Deci hola en una palabra"
```

## 3. Primeros hábitos
- `/help` lista los comandos.
- Crear un `CLAUDE.md` con las reglas del proyecto (ver el quick start de *Skills y AGENTS.md*).
- Probá el ejemplo `skill-resumen-diff` de este repositorio.

## Siguiente paso
`conceptos.md`.

## Ver también
- [El quick start de Skills y AGENTS.md](../skills-agents-md/quickstart.md)
