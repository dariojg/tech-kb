# Claude Code · Conceptos

Fuente: documentación oficial en [code.claude.com/docs](https://code.claude.com/docs/llms.txt). Este archivo explica **cómo pensar** cada pieza; las rutas, flags y tablas exactas están en `referencia.md`.

## 0. El mapa completo en un dibujo

```
                    ┌───────────────────────────────────────────┐
   vos ─ pedido ──▶ │  HARNESS (Claude Code)                    │
                    │                                           │
                    │   ┌─────────┐  pide usar   ┌──────────┐   │
                    │   │ MODELO  │ ───────────▶ │HERRAMIENT│   │──▶ tu disco, shell, web, MCP
                    │   │(Sonnet, │ ◀─────────── │  AS      │   │
                    │   │ Opus…)  │  resultado   └──────────┘   │
                    │   └────┬────┘                    ▲        │
                    │        │ lee                     │ filtra │
                    │        ▼                         │        │
                    │   CONTEXTO  ◀── CLAUDE.md, skills, memoria│
                    │                         PERMISOS + HOOKS ─┘
                    └───────────────────────────────────────────┘
```

Todo lo que sigue es un zoom a una de estas cajas.

## 1. Modelo, agente y harness: tres cosas distintas

- **Modelo (LLM):** un programa que recibe texto y devuelve texto. Por sí solo **no puede tocar nada**: no lee tu disco, no corre comandos, no recuerda la conversación anterior. Solo predice la continuación más plausible de lo que le dieron.
- **Herramienta (tool):** una acción concreta que alguien implementó (leer un archivo, correr un comando, buscar en la web).
- **Harness:** el programa que rodea al modelo. Hace tres trabajos: (1) le **describe las herramientas** disponibles, (2) **ejecuta** las que el modelo pide, y (3) **decide qué texto le muestra** al modelo en cada vuelta (el contexto).
- **Agente:** modelo + herramientas + un bucle que se repite hasta terminar la tarea.

**Claude Code es un harness.** El modelo (Sonnet, Opus, Haiku…) es intercambiable: cambiás el modelo con `--model` y el harness sigue igual. Por eso decir "Claude Code se equivocó" puede significar dos cosas distintas: el modelo razonó mal, o el harness le mostró contexto incompleto.

> **Idea clave para toda la ficha:** el modelo no "hace" nada; **pide** hacer cosas y el harness decide si las ejecuta. Los permisos y los hooks viven en esa frontera.

## 2. El bucle agéntico

El modelo no recibe tu pedido y contesta de una. Funciona así:

```
repetir:
    1. el harness le manda al modelo: instrucciones + conversación + resultados previos
    2. el modelo responde, y puede incluir un pedido de herramienta:
          "quiero usar Read con file_path=src/auth.py"
    3. el harness revisa permisos; si corresponde, ejecuta la herramienta
    4. el harness agrega el resultado a la conversación
hasta que el modelo responde sin pedir ninguna herramienta
```

Cada vuelta mejora la siguiente porque el modelo **ve** el resultado de la anterior. La documentación lo resume en tres fases que se mezclan: **reunir contexto** (leer, buscar), **actuar** (editar, ejecutar) y **verificar** (correr tests, mirar la salida).

Qué implica en la práctica:
- Un pedido bien dado incluye **cómo verificar**: "hacé que pasen los tests de `auth`" le da al agente una señal objetiva para saber que terminó. "Mejorá el login" no.
- Podés interrumpir: **Esc** frena la acción en curso; escribir y apretar Enter encola una corrección que Claude lee cuando terminan las llamadas en curso.

## 3. Herramientas: lo que el modelo puede pedir

Cinco familias: **archivos** (leer, editar, crear), **búsqueda** (por nombre, por contenido con regex), **ejecución** (shell, tests, git), **web** (buscar, traer páginas) e **inteligencia de código** (errores de tipos, ir a definición; requiere un plugin). Además hay herramientas para lanzar subagentes y para hacerte preguntas.

Cada herramienta tiene un **nombre** que se usa en permisos y hooks: `Read`, `Edit`, `Bash`, `WebFetch`… Las herramientas que vienen de un servidor MCP se llaman `mcp__<servidor>__<herramienta>`.

Por qué importa conocer esto: **todo control de seguridad se escribe como reglas sobre estos nombres** (ver sección 5).

## 4. El contexto: el recurso escaso

### Qué es
El modelo no tiene memoria entre llamadas. En cada vuelta del bucle, el harness le reenvía **todo** lo que debe "saber": instrucciones del sistema, CLAUDE.md, la conversación entera, el contenido de los archivos leídos y la salida de los comandos. A ese paquete se le llama **contexto**, y tiene un tamaño máximo (la *ventana de contexto*, medida en *tokens*, que son fragmentos de texto de unos pocos caracteres).

### Por qué es lo más importante de entender
- **Todo lo que Claude leyó ocupa lugar.** Leer un archivo de 3000 líneas gasta ventana aunque solo te importaran 10.
- **Cuanto más lleno, peor rinde y más cuesta.** El rendimiento de las instrucciones tempranas decae en conversaciones largas.
- **Cada sesión nueva arranca vacía.** Lo único que cruza de una sesión a otra es lo que está escrito en disco: **CLAUDE.md** y la **memoria automática**. Si no está ahí, Claude no lo sabe mañana.

### Cómo se administra
- **Autocompactación:** cuando se acerca al límite, el harness resume la conversación y reemplaza el historial por el resumen. Tiene un costo: se pueden perder instrucciones detalladas del principio.
- Control manual:
  ```text
  /compact focus on los cambios a la API      # resumir conservando lo que importa
  /context                                    # ver qué ocupa lugar
  /clear                                      # empezar de cero
  ```
- Podés dejar escrito qué debe sobrevivir a una compactación con una sección en CLAUDE.md:
  ```markdown
  ## Compact Instructions
  Al resumir, conservá siempre: la lista de archivos modificados y los comandos de test.
  ```
- **Subagentes** (sección 8): trabajan en su propio contexto y devuelven solo un resumen, así que la lectura masiva no ensucia tu conversación.

### Sesiones
Cada sesión se guarda como archivo (JSONL en `~/.claude/projects/`). Eso permite:
```bash
claude --continue            # retomar la última sesión de este directorio
claude --resume              # elegir una sesión anterior
claude --resume <id> --fork-session   # bifurcar: copia el historial a una sesión nueva
```

### Checkpoints
Antes de editar, Claude Code guarda una copia de los archivos. **Esc dos veces** rebobina. Importante: es independiente de git y **solo cubre archivos**; no puede deshacer lo que ya pasó en una base de datos, una API o un deploy.

## 5. Permisos: la frontera entre "pedir" y "hacer"

### El problema que resuelven
Un agente con shell puede borrar archivos, mandar datos por red o instalar cosas. Los permisos deciden **qué pedidos del modelo se ejecutan sin preguntarte, cuáles te consultan y cuáles se bloquean**.

### Modos (cuánto confiás por defecto)
| Modo | Idea |
|---|---|
| Manual (`default`) | pregunta antes de editar y de correr comandos |
| `acceptEdits` | edita y hace operaciones simples de archivos sin preguntar |
| `plan` | solo explora y propone un plan; no cambia nada hasta que lo aprobás |
| Auto | un clasificador revisa en segundo plano y bloquea lo riesgoso |
| `bypassPermissions` | no pregunta nada (solo para entornos aislados) |

Regla práctica: empezá en `plan` para tareas grandes (revisás la estrategia antes de que toque archivos) y pasá a `acceptEdits` cuando el plan te convence.

### Reglas (qué se permite en detalle)
Tres listas, evaluadas en este orden: **deny → ask → allow**; gana la primera que coincide. Un `deny` amplio siempre pisa un `allow` específico.

```json
{
  "permissions": {
    "allow": ["Bash(npm run test *)", "Read(./docs/**)"],
    "ask":   ["Bash(git push *)"],
    "deny":  ["Read(./.env)", "Bash(rm *)"]
  }
}
```
El espacio antes del `*` importa: `Bash(ls *)` coincide con `ls -la` pero no con `lsof`.

### Lo que los permisos **no** son
Una regla `Bash(curl *)` no impide `/usr/bin/curl` ni `sh -c 'curl …'`: **los permisos de Bash no son un límite de seguridad**, son una ayuda para no aprobar a ciegas. Para una garantía real hay que combinar hooks (sección 9) y aislamiento (contenedor, usuario sin acceso al secreto).

## 6. CLAUDE.md: la memoria que vos escribís

### Qué es
Un archivo de texto que Claude Code **inyecta al inicio de cada sesión**. Sirve para lo que el modelo no puede deducir leyendo el código: convenciones, comandos de build y test, decisiones de arquitectura, cosas a evitar.

### Cómo se carga
Se combinan **todos** los que correspondan, del más general al más específico: el de tu usuario (`~/.claude/CLAUDE.md`), el del proyecto (`./CLAUDE.md`) y los de las carpetas por las que subís. Los de subcarpetas se cargan cuando Claude trabaja ahí. Un `CLAUDE.local.md` queda fuera de git para notas personales.

### Qué poner y qué no
Como **se carga en cada pedido, cuesta contexto siempre**. Por eso: corto (menos de ~200 líneas), concreto y verificable.

```markdown
# Mi proyecto

## Comandos
- Tests: `npm test -- --watch=false`
- Lint: `npm run lint`

## Convenciones
- TypeScript estricto; nada de `any`.
- Los componentes viven en `src/components/<Nombre>/index.tsx`.

## No hacer
- No tocar `src/legacy/` (se reemplaza en Q2).

@docs/arquitectura.md      <!-- import: trae ese archivo al contexto -->
```
- `@ruta` **importa** otro archivo (hasta 4 niveles de profundidad).
- Malo: "escribí código limpio" (vago). Bueno: "usamos `pnpm`, no `npm`" (verificable).

### Limite fundamental
CLAUDE.md es **orientación, no obligación**: el modelo suele seguirlo pero no está garantizado. Si algo **debe** cumplirse siempre, va en un hook (sección 9).

### `.claude/rules/` y AGENTS.md
- `.claude/rules/*.md` divide las reglas en archivos temáticos. Con un frontmatter `paths:` se cargan **solo cuando Claude toca archivos que coinciden**, lo que ahorra contexto:
  ```markdown
  ---
  paths: ["src/api/**/*.ts"]
  ---
  Todos los endpoints validan la entrada con zod.
  ```
- **AGENTS.md** es el equivalente neutral entre herramientas. Claude lo lee **solo si no hay ningún CLAUDE.md**. Para usar ambos: poné `@AGENTS.md` como primera línea de tu `CLAUDE.md`.

### Memoria automática
Aparte de lo que escribís vos, Claude Code puede **anotar por su cuenta** aprendizajes (preferencias, correcciones) en archivos bajo `~/.claude/projects/<proyecto>/memory/`, con un índice `MEMORY.md` que se carga al inicio. Se administra con `/memory`.

## 7. Skills: conocimiento bajo demanda

### El concepto: *divulgación progresiva*
Poner todo en CLAUDE.md llena el contexto de cosas que casi nunca hacen falta. Una **skill** resuelve eso: es una carpeta con instrucciones que **solo se carga cuando se necesita**.
- Al iniciar, al modelo le llega **solo el nombre y la descripción** de cada skill (barato).
- Cuando el pedido coincide con la descripción, o vos la invocás con `/nombre`, **recién ahí se carga el contenido completo**.

La **descripción** es lo más importante: es lo que el modelo lee para decidir si la skill aplica.

### Anatomía
```
.claude/skills/revisar-pr/
├── SKILL.md          ← obligatorio: frontmatter + instrucciones
├── checklist.md      ← material de apoyo, se lee solo si hace falta
└── scripts/lint.sh   ← scripts que la skill puede ejecutar
```

```markdown
---
name: revisar-pr
description: Revisa un pull request contra el checklist del equipo. Usar cuando se pida revisar o auditar cambios.
disable-model-invocation: true   # solo se dispara a mano con /revisar-pr
---

Revisá los cambios actuales siguiendo `checklist.md`.
Para cada punto, respondé: cumple / no cumple / no aplica, con el archivo y la línea.
```

### Contexto dinámico
Una línea que empieza con `!` y va entre backticks se **ejecuta antes** de que Claude vea la skill, y se reemplaza por su salida. Así la skill llega con datos frescos:
```markdown
Estos son los cambios actuales:
!`git diff HEAD`
```

### Skill vs CLAUDE.md vs subagente
| Si lo que querés es… | Usá |
|---|---|
| una regla que siempre debe estar presente | CLAUDE.md |
| un procedimiento o conocimiento que se usa a veces | skill |
| que una tarea trabaje aparte y no ensucie tu conversación | subagente |

## 8. Subagentes: delegar en una ventana aparte

### El concepto
Un **subagente** es un segundo agente con **su propio contexto, su propio prompt y sus propias herramientas**. El agente principal le encarga una tarea; el subagente trabaja (lee 40 archivos si hace falta) y devuelve **solo un resumen**. Tu conversación principal queda limpia.

### Para qué sirve
- **Proteger el contexto:** investigaciones largas, revisiones, búsquedas.
- **Especializar:** un revisor con instrucciones estrictas, un agente que solo puede leer.
- **Restringir:** darle menos herramientas que al principal.

### Cómo se define
Un archivo Markdown en `.claude/agents/` (proyecto) o `~/.claude/agents/` (todos tus proyectos). El frontmatter configura y el cuerpo es su prompt de sistema:

```markdown
---
name: revisor-seguridad
description: Revisa código en busca de problemas de seguridad. Usar proactivamente tras cambios en autenticación o acceso a datos.
tools: Read, Grep, Glob
model: sonnet
---

Sos un revisor de seguridad. Buscá inyección, secretos hardcodeados y validación faltante.
Devolvé una lista priorizada con archivo y línea. No modifiques nada.
```
Detalles: [Subagents](https://code.claude.com/docs/en/sub-agents). El campo `description` cumple el mismo rol que en las skills: es lo que el principal lee para decidir cuándo delegar.

## 9. Hooks: garantías en lugar de pedidos

### El concepto
CLAUDE.md es un **pedido** al modelo ("por favor no toques `.env`"). Un **hook** es **código tuyo que el harness ejecuta en momentos fijos**, sin que el modelo decida. Pasa siempre.

| | CLAUDE.md | Hook |
|---|---|---|
| Quién lo aplica | el modelo, si se acuerda | el harness, siempre |
| Garantía | ninguna | determinística |
| Sirve para | orientar | hacer cumplir, automatizar |

### El modelo de eventos
El harness avisa cuando pasan cosas. Los más usados:

```
SessionStart ─▶ UserPromptSubmit ─▶ [ PreToolUse ─▶ (ejecuta) ─▶ PostToolUse ] ─┐
                                      ▲                                         │ (se repite)
                                      └─────────────────────────────────────────┘
                                                                               ─▶ Stop
```
- **`PreToolUse`:** *antes* de una herramienta. Puede **bloquear**.
- **`PostToolUse`:** *después*. Sirve para formatear, correr tests, registrar.
- **`UserPromptSubmit`:** al enviar un mensaje; permite agregar contexto.
- **`SessionStart`, `Stop`, `SubagentStop`, `PreCompact`, `SessionEnd`:** inicio, fin y compactación.

### Cómo se comunican
El harness le pasa al script un **JSON por stdin** (qué herramienta, con qué argumentos). El script responde con su **código de salida**:
- `0` → seguir (lo que imprima en JSON se aplica).
- **`2` → bloquear**; lo que escribas en stderr se le muestra a Claude como motivo.
- otro → error no bloqueante.

### Ejemplo 1: bloquear una acción (PreToolUse)
```bash
#!/usr/bin/env bash
command=$(jq -r '.tool_input.command // empty')
if echo "$command" | grep -qE '(^|[;&|] *)rm( |$)'; then
  echo "Bloqueado: no se permiten comandos rm" >&2
  exit 2
fi
```
```json
{
  "hooks": {
    "PreToolUse": [
      { "matcher": "Bash",
        "hooks": [ { "type": "command", "command": "${CLAUDE_PROJECT_DIR}/.claude/hooks/no-rm.sh" } ] }
    ]
  }
}
```

### Ejemplo 2: automatizar tras editar (PostToolUse)
Formatear cada archivo que Claude edita:
```json
{
  "hooks": {
    "PostToolUse": [
      { "matcher": "Edit|Write",
        "hooks": [ { "type": "command",
                     "command": "jq -r '.tool_input.file_path' | xargs -I{} prettier --write {}" } ] }
    ]
  }
}
```

### Ejemplo 3: sumar contexto al iniciar (SessionStart)
Lo que el script imprima por stdout con código 0 se le pasa a Claude como contexto:
```json
{ "hooks": { "SessionStart": [ { "hooks": [ { "type": "command", "command": "git status --short" } ] } ] } }
```

El `matcher` filtra por nombre de herramienta: `Bash`, `Edit|Write` (lista) o una regex. Referencia completa de eventos y campos en `referencia.md`.

## 10. MCP: conectar herramientas externas

### El concepto
Por defecto Claude Code solo sabe tocar tu disco y tu shell. **MCP (Model Context Protocol)** es un estándar para **enchufarle herramientas y datos de otros sistemas** (una base de datos, GitHub, Figma, tu propio servicio) sin escribir integraciones a medida. Pensalo como un puerto USB común: cualquier servidor que hable MCP funciona con cualquier agente que hable MCP. El detalle del protocolo está en *MCP (Model Context Protocol)*.

- **Servidor MCP:** programa que **expone** capacidades (herramientas, recursos, prompts).
- **Cliente MCP:** el agente (acá, Claude Code) que las **usa**.

### Cómo se conecta
```bash
# servidor remoto por HTTP, visible para todo el proyecto (queda en .mcp.json)
claude mcp add --scope project --transport http mi-servidor https://ejemplo.com/mcp
```
Queda registrado así en `.mcp.json`:
```json
{
  "mcpServers": {
    "mi-servidor": { "type": "http", "url": "https://ejemplo.com/mcp" }
  }
}
```
Al clonar el repo, cada persona recibe un aviso para **aprobar** ese servidor antes de que se conecte.

### Costo de contexto
Las definiciones de herramientas MCP se cargan de forma diferida: al inicio solo entran los nombres, y el esquema completo recién cuando se usan. Con `/context all` ves cuánto ocupa cada una. Más servidores = más superficie de ataque y más ruido, así que conectá solo los que usás.

### MCP vs skill
- **MCP** da **acceso** (puede ejecutar acciones y traer datos).
- **Skill** da **criterio** (cómo usar bien lo que ya tenés).
Suelen combinarse: el MCP expone la herramienta; la skill explica el procedimiento.

## 11. Modo no interactivo (`-p`): Claude Code como componente

### El concepto
Hasta acá vimos una conversación contigo. Con `-p` Claude Code se comporta como **un comando más de la terminal**: recibe un prompt, trabaja, imprime el resultado y termina. Eso permite **meterlo dentro de scripts, CI, cron o un flujo de automatización** (por ejemplo desde n8n).

```bash
# pregunta simple
claude -p "¿Qué hace la función parse_config?"

# entrada por pipe, salida a archivo
cat error.log | claude -p "explicá la causa raíz" > diagnostico.txt

# salida estructurada, validada contra un esquema
claude -p "listá las funciones de auth.py" \
  --output-format json \
  --json-schema '{"type":"object","properties":{"functions":{"type":"array","items":{"type":"string"}}},"required":["functions"]}'
```

### Lo que cambia respecto de lo interactivo
- **No hay a quién preguntarle:** lo que normalmente pediría aprobación se **deniega**, salvo que lo habilites con `--allowedTools` o `--permission-mode`.
- **Salida legible por máquinas:** `--output-format json` devuelve un objeto con `result`, `session_id`, `is_error`, `total_cost_usd`. Siempre revisá `is_error` antes de usar `result`.
- **Se puede encadenar:** guardá el `session_id` y retomá con `--resume`.
- **`--bare`** arranca sin hooks, skills, MCP ni CLAUDE.md autodescubiertos: más rápido y reproducible, ideal para scripts.

## 12. Cuándo usar cada pieza (resumen de decisión)

| Querés… | Usá |
|---|---|
| que Claude conozca convenciones y comandos del proyecto | **CLAUDE.md** |
| enseñarle un procedimiento que usás de vez en cuando | **Skill** |
| que una tarea larga trabaje aparte y te devuelva un resumen | **Subagente** |
| que algo ocurra **siempre**, sin depender del modelo | **Hook** |
| darle acceso a un sistema externo | **MCP** |
| controlar qué puede ejecutar sin preguntarte | **Permisos** |
| usarlo desde un script o un flujo | **`-p`** |
| empaquetar todo lo anterior para compartirlo | **Plugin** |

Orden sugerido para ir sumando: una regla en CLAUDE.md cuando Claude se equivoca dos veces → skill cuando repetís el mismo prompt → MCP cuando copiás datos de un sistema que Claude no ve → subagente cuando una tarea lateral inunda la conversación → hook cuando algo debe pasar siempre → plugin cuando necesitás lo mismo en otro repo.

Referencias: [Cómo funciona](https://code.claude.com/docs/en/how-claude-code-works) · [Extender Claude Code](https://code.claude.com/docs/en/features-overview) · [Subagentes](https://code.claude.com/docs/en/sub-agents) · [MCP](https://code.claude.com/docs/en/mcp)

## Ver también
- [MCP (Model Context Protocol)](../../protocolos/mcp/README.md)
