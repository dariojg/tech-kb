# Conceptos de opencode

## 1. El problema que resuelve
Usás un agente de código con un modelo de un proveedor. Un día querés probar un modelo gratuito, o uno local con Ollama porque el texto es confidencial, o tu suscripción se agotó o cambió de condiciones. Si tus reglas, tus agentes y tus comandos están atados al producto de ese proveedor, **cambiar de modelo es rehacer todo**.

opencode es un agente de código de terminal e **independiente del proveedor**: el modelo es un parámetro, y todo lo demás (reglas del proyecto, permisos, agentes propios, comandos, servidores MCP, skills) vive en archivos de tu proyecto y viaja con él. Es una decisión de **soberanía**: tu forma de trabajar no depende de una empresa.

## 2. Cómo funciona por dentro
Un agente de código es un **modelo** dentro de un **harness** (ver *Agente y harness*): el armazón que le da herramientas (leer y editar archivos, ejecutar comandos), reglas y permisos. En opencode el harness es explícito, está en archivos legibles y versionables:

```text
 tu proyecto
 ├─ opencode.json            proveedor y modelo, permisos, servidores MCP
 ├─ AGENTS.md                reglas que el agente lee siempre
 └─ .opencode/
     ├─ agents/revisor.md    agentes propios (rol, qué puede y qué no puede hacer)
     ├─ commands/revisar.md  comandos propios (/revisar)
     └─ skills/...           capacidades que se cargan cuando hacen falta

al arrancar:  lee todo eso ─► arma el contexto ─► llama al modelo elegido ─► el modelo pide herramientas ─► opencode las ejecuta (si los permisos lo dejan)
```
La pieza que hace que el modelo sea intercambiable es una capa de **proveedores**: opencode sabe hablar con muchos (Anthropic, Google, OpenAI, Ollama...) y tu configuración solo elige uno.

## 3. El modelo es un parámetro
En Claude Code el modelo viene con el producto. En opencode es un valor de configuración con el formato `proveedor/modelo`:
```json
{ "$schema": "https://opencode.ai/config.json", "model": "ollama/qwen3:8b" }
```
Se puede cambiar por sesión (`/models` dentro de la interfaz), por ejecución (`--model`) o por defecto (esta clave). Probado: al leer esa configuración, opencode la interpretó como proveedor `ollama` y modelo `qwen3:8b`.

## 4. Conectar un proveedor
Dentro de la interfaz, `/connect`, elegir el proveedor e ingresar credenciales; después `/models` para elegir. Según la documentación:
- **ChatGPT:** "Sign in with ChatGPT".
- **Claude:** iniciar sesión primero en Claude Code (`claude auth login`) y luego `/connect` y Claude Agent.
- **Gemini:** `/connect`, Google, y una clave de API de Google AI Studio.
- **Ollama:** sin configuración si corre en la dirección por defecto: opencode la detecta en `127.0.0.1:11434` y lista los modelos locales. Para un servidor remoto se declara `baseURL` (terminando en `/v1`).

Esto es lo que permite un **plan B**: el mismo flujo de trabajo con un modelo gratuito o local si el principal no está disponible. Un modelo local o chico va a ser menos capaz; la ventaja es que tu configuración sigue funcionando.

## 5. Dónde vive la configuración
| Alcance | Ubicación |
|---|---|
| Proyecto | `opencode.json` (o `.jsonc`) en la raíz, o `.opencode/opencode.json` |
| Global | `~/.config/opencode/opencode.json` |
| Sistema | `/etc/opencode/` |

Prioridad: sistema, luego proyecto, luego global. Dentro de los textos se pueden usar `{env:VARIABLE}` y `{file:ruta}`; el `$VARIABLE` de shell **no** se expande. Para ver qué se cargó realmente: `opencode --standalone debug config`. Mirar la configuración **resuelta** es el primer paso para depurar "¿por qué no usa mi regla?".

Criterio: lo que es del proyecto (reglas, agentes, permisos) va en la carpeta del proyecto y se versiona; lo personal (tu proveedor preferido) va en la configuración global.

## 6. Reglas del proyecto: AGENTS.md
`AGENTS.md` en la raíz (o en subcarpetas) le da al agente las instrucciones del proyecto: cómo responder, qué no tocar, qué comandos usar. Si en una carpeta no hay `AGENTS.md`, opencode lee `CLAUDE.md`; y sin uno global, lee `~/.claude/CLAUDE.md`. Así un mismo proyecto sirve para ambas herramientas. Más sobre el formato y su diferencia con una skill en *Skills y AGENTS.md*.

## 7. Permisos: una lista de reglas
Un agente que edita archivos y ejecuta comandos necesita límites. En la V2, los permisos son una **lista ordenada** de reglas con `action`, `resource` y `effect` (`allow` permite, `ask` pregunta, `deny` prohíbe). **Gana la última regla que coincide**; si ninguna coincide, pregunta.

```json
"permissions": [
  { "action": "shell", "resource": "*",           "effect": "ask"   },
  { "action": "shell", "resource": "git status *", "effect": "allow" },
  { "action": "shell", "resource": "git push *",   "effect": "deny"  }
]
```
Cómo leerla: `git status` coincide con la primera (preguntar) y con la segunda (permitir); gana la segunda, la última. `git push origin main` coincide con la primera y con la tercera; gana la tercera: se rechaza. **Patrón útil:** primero una regla amplia y prudente (`ask` para todo), después excepciones cada vez más específicas.

Acciones disponibles: `shell`, `edit`, `read`, `glob`, `grep`, `webfetch`, `websearch`, `subagent`, `skill`, `external_directory`.

Frente a Claude Code, que ordena por tipo de regla (`deny` pesa más que `ask`, que pesa más que `allow`), opencode ordena por **posición**. Es una diferencia de modelo mental importante si usás las dos herramientas.

## 8. Agentes propios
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
`mode` puede ser `primary` (con el que conversás), `subagent` (al que otro agente le delega) o `all`. Este revisor **no puede editar**: un buen diseño de agente es, en buena parte, decidir **qué no puede hacer**. Un revisor que puede editar termina "arreglando" cosas que debía solo señalar.

Probado: `opencode debug agents` lista a `revisor` como subagente con ese prompt, junto con los incluidos (`build`, `plan`, `general`, `explore`).

## 9. Comandos propios
`.opencode/commands/<nombre>.md`; el nombre del archivo es el comando.
```markdown
---
description: Revisar un archivo
agent: revisor
---
Revisa $ARGUMENTS y reporta primero los errores.
```
Se usa como `/revisar src/auth.ts`. `$ARGUMENTS` es todo el texto escrito después del comando; `$1`, `$2`, los argumentos por posición. Un comando es una **consigna guardada**: la que repetís seguido, con el agente que corresponde.

## 10. MCP: darle herramientas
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
Los servidores remotos usan OAuth por defecto; `"oauth": false` para los que no lo necesitan. Los locales llevan `"type": "local"` y `command` como lista. Las herramientas aparecen como `<servidor>_<herramienta>`. Ver *MCP (Model Context Protocol)* y *FastMCP*.

## 11. Uso sin interfaz y servicio en segundo plano
```bash
opencode run "Explicá este repositorio"
opencode run --model anthropic/claude-sonnet-5-5 "Refactorizá parseToken"
```
`opencode run` ejecuta una consigna y devuelve el resultado, sin interfaz: es la forma de llamar al agente desde un script o desde un flujo de n8n.

Por defecto opencode usa **un servidor compartido en segundo plano** por usuario. `--standalone` usa uno privado. Esto importa: el comando puede responder con el estado de ese servicio, no con el de la carpeta donde estás parado. En la prueba, `mcp list` no mostró un servidor declarado en el proyecto por esa razón (ver `problemas.md`). `opencode service status|start|stop` lo administra.

## 12. Skills
`.opencode/skills/<id>/SKILL.md`; también lee `.claude/skills` y `.agents/skills`. El mismo formato sirve en ambas herramientas (ver *Skills y AGENTS.md*).

## 13. Cuándo opencode y cuándo Claude Code
- **opencode:** querés independencia del proveedor, un plan B con modelos gratuitos o locales, o configuración 100% en archivos tuyos.
- **Claude Code:** querés la integración más profunda con los modelos de Anthropic y sus funciones propias (hooks, subagentes, modo plan, etc.; ver *Claude Code*).
- **Ambos:** el `AGENTS.md`, las skills y los servidores MCP funcionan en las dos, así que invertir en ellos no te ata a ninguna.

## Siguiente paso
Corré `ejemplos/proyecto-con-agente/` y hacé `practica.md`.

## Ver también
- [Agente y harness](../../fundamentos/agente-y-harness/README.md)
- [Skills y AGENTS.md](../skills-agents-md/README.md)
- [MCP (Model Context Protocol)](../../protocolos/mcp/README.md)
- [FastMCP](../../protocolos/fastmcp/README.md)
- [Claude Code](../claude-code/README.md)
