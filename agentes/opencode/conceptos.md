# Conceptos de opencode

## 0. El escenario
Pagás una suscripción de un modelo, pero un día querés probar otro modelo, uno gratuito, o uno local con Ollama, sin cambiar de herramienta ni rehacer tu configuración. O querés que tus reglas y tus agentes funcionen igual con cualquier proveedor. opencode es un **agente de código de terminal e independiente del proveedor**: el modelo es un parámetro, y lo demás (reglas, permisos, agentes, comandos, MCP) es tuyo y viaja con el proyecto.

## 0.1 Cómo funciona por dentro
```text
 carpeta del proyecto
 ├─ opencode.json          ─► proveedor y modelo, permisos, servidores MCP
 ├─ AGENTS.md              ─► reglas que el agente lee siempre
 └─ .opencode/
     ├─ agents/revisor.md  ─► agentes propios (rol, herramientas permitidas)
     └─ commands/revisar.md─► comandos propios (/revisar)
                │
                ▼  opencode lee todo al arrancar, arma el contexto y llama al modelo elegido
```
Es el mismo esquema de agente que en el resto del repo (ver `../../fundamentos/agente-y-harness/`): un **modelo** dentro de un **harness** (el armazón de reglas, permisos y herramientas). La diferencia es que acá el harness es explícito y está en archivos legibles que podés versionar.

## 0.2 Un recorrido típico
1. Instalás opencode y conectás un proveedor.
2. Abrís el proyecto de ejemplo (`ejemplos/proyecto-con-agente/`): ya trae reglas, un agente revisor y un comando.
3. Verificás cómo quedó configurado con `opencode debug config`.
4. Ejecutás el comando `/revisar` y mirás cómo el agente respeta los permisos.
5. Cambiás de modelo en `opencode.json` sin tocar nada más.

## 1. El modelo es un parámetro
En Claude Code el modelo viene con el producto. En opencode es un valor de configuración con el formato `proveedor/modelo`:
```json
{ "$schema": "https://opencode.ai/config.json", "model": "ollama/qwen3:8b" }
```
Se puede cambiar por sesión (`/models` dentro de la interfaz), por ejecución (`--model`) o por defecto (esta clave). Probado: al leer esa configuración, opencode la interpretó como proveedor `ollama` y modelo `qwen3:8b`.

## 2. Conectar un proveedor
Dentro de la interfaz, `/connect`, elegir el proveedor e ingresar credenciales; después `/models` para elegir. Según la documentación:
- **ChatGPT:** "Sign in with ChatGPT".
- **Claude:** iniciar sesión primero en Claude Code (`claude auth login`) y luego `/connect` y Claude Agent.
- **Gemini:** `/connect`, Google, y una clave de API de Google AI Studio.
- **Ollama:** sin configuración si corre en la dirección por defecto: opencode la detecta en `127.0.0.1:11434` y lista los modelos locales. Para un servidor remoto se declara `baseURL` (terminando en `/v1`).

Esto es lo que permite el plan de reemplazo: el mismo flujo de trabajo con un modelo gratuito o local.

## 3. Dónde vive la configuración
| Alcance | Ubicación |
|---|---|
| Proyecto | `opencode.json` (o `.jsonc`) en la raíz, o `.opencode/opencode.json` |
| Global | `~/.config/opencode/opencode.json` |
| Sistema | `/etc/opencode/` |

Prioridad: sistema, luego proyecto, luego global. Dentro de los textos se pueden usar `{env:VARIABLE}` y `{file:ruta}`; el `$VARIABLE` de shell no se expande. Para ver qué se cargó: `opencode --standalone debug config`.

## 4. Reglas del proyecto: AGENTS.md
`AGENTS.md` en la raíz (o en subcarpetas) le da al agente las instrucciones del proyecto. Si en una carpeta no hay `AGENTS.md`, opencode lee `CLAUDE.md`; y sin un global, lee `~/.claude/CLAUDE.md`. Así un mismo proyecto sirve para ambas herramientas. Más sobre el formato en `../skills-agents-md/`.

## 5. Permisos: una lista de reglas
En la V2, los permisos son una **lista ordenada** de reglas con `action`, `resource` y `effect` (`allow`, `ask` o `deny`). **Gana la última regla que coincide**; si ninguna coincide, pregunta.

```json
"permissions": [
  { "action": "shell", "resource": "*",           "effect": "ask"   },
  { "action": "shell", "resource": "git status *", "effect": "allow" },
  { "action": "shell", "resource": "git push *",   "effect": "deny"  }
]
```
Lee de abajo hacia arriba cuando dudes: `git push origin main` coincide con la primera y con la tercera, y gana la tercera: se rechaza. Es el equivalente a `deny → ask → allow` de Claude Code pero con orden, no con prioridad por tipo. Acciones: `shell`, `edit`, `read`, `glob`, `grep`, `webfetch`, `websearch`, `subagent`, `skill`, `external_directory`.

## 6. Agentes propios
Un agente es un archivo Markdown en `.opencode/agents/<nombre>.md`: el cuerpo es el prompt del sistema y el encabezado, la configuración.
```markdown
---
description: Revisa cambios y lista hallazgos por severidad
mode: subagent
permissions:
  - action: edit
    resource: "*"
    effect: deny
---
Revisa los cambios actuales. Lista hallazgos por severidad con archivo y linea.
```
`mode` puede ser `primary`, `subagent` o `all`. Este revisor **no puede editar**: un buen diseño de agente es, en buena parte, decidir qué no puede hacer. Probado: `opencode debug agents` lista a `revisor` como subagente con ese prompt, junto con los incluidos (`build`, `plan`, `general`, `explore`).

## 7. Comandos propios
`.opencode/commands/<nombre>.md`; el nombre del archivo es el comando.
```markdown
---
description: Revisar un archivo
agent: revisor
---
Revisa $ARGUMENTS y reporta primero los errores.
```
Se usa como `/revisar src/auth.ts`. `$ARGUMENTS` es todo el texto; `$1`, `$2`, los argumentos por posición.

## 8. MCP
Por línea de comandos:
```bash
opencode mcp add context7 --url https://mcp.context7.com/mcp
opencode mcp add everything -- npx -y @modelcontextprotocol/server-everything
```
O en la configuración, **bajo `mcp.servers`** en la V2:
```json
"mcp": { "servers": {
  "inventario": { "type": "remote", "url": "http://127.0.0.1:8765/mcp", "oauth": false }
} }
```
Los remotos usan OAuth por defecto; `"oauth": false` para los que no. Los locales llevan `"type": "local"` y `command` como lista. Las herramientas aparecen como `<servidor>_<herramienta>`. Ver `protocolos/mcp/` y `protocolos/fastmcp/`.

## 9. Uso sin interfaz y servicio en segundo plano
```bash
opencode run "Explicá este repositorio"
opencode run --model anthropic/claude-sonnet-5-5 "Refactorizá parseToken"
```
Por defecto opencode usa **un servidor compartido en segundo plano** por usuario. `--standalone` usa uno privado. Esto importa: el comando puede responder con el estado de ese servicio, no con el de la carpeta donde estás. `opencode service status|start|stop` lo administra. Ver `problemas.md`.

## 10. Skills
`.opencode/skills/<id>/SKILL.md`, y también lee `.claude/skills` y `.agents/skills`. El mismo formato sirve en ambas herramientas (`../skills-agents-md/`).

## Siguiente paso
`ejemplos/proyecto-con-agente/` y `practica.md`.
