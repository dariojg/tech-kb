# Proyecto con agente, comando y reglas

## Escenario
Querés que opencode, en una carpeta de trabajo, use un modelo local, respete tus reglas, tenga un agente revisor que no pueda editar archivos y un comando para invocarlo.

## Estructura
```text
proyecto-con-agente/
├── opencode.json                    modelo, permisos, servidor MCP
├── AGENTS.md                        reglas del proyecto
└── .opencode/
    ├── agents/revisor.md            agente de solo lectura
    └── commands/revisar.md          comando /revisar
```

## Qué hace cada archivo
- `opencode.json`: usa `ollama/qwen3:8b`; pregunta antes de ejecutar comandos, permite `git status`, prohíbe `git push`; declara el servidor MCP de inventario por HTTP.
- `AGENTS.md`: tres reglas.
- `revisor.md`: subagente con `edit` denegado.
- `revisar.md`: comando que le pasa el argumento al agente revisor.

## Comprobarlo sin gastar un modelo
```bash
npm install @opencode/cli       # y aprobar su postinstall si npm lo bloquea
cd proyecto-con-agente
opencode --standalone debug config      # ¿se cargó opencode.json? (modelo, permisos, mcp)
opencode --standalone debug agents      # ¿aparece "revisor" como subagente?
```
Resultado probado: `debug config` mostró el modelo como `providerID: ollama, model: qwen3:8b`, las tres reglas de permisos y `mcp.servers.inventario`; `debug agents` listó `revisor` con su prompt y modo `subagent`.

## Usarlo
Con Ollama corriendo y el modelo descargado (`ollama pull qwen3:8b`):
```bash
opencode
# dentro:  /revisar AGENTS.md
```

## Variaciones
- Cambiá `model` por otro proveedor y compará respuestas.
- Agregá una regla `edit` con `ask` en el agente `build`.
- Pasá el servidor MCP a `"type": "local"` con `command`.
