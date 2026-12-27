# Claude Code · Conceptos

Fuente: documentación oficial, consultada el 2026-12-27. Marca **(doc)** = leído en la doc oficial. Nada de este archivo está probado por mí todavía.

## 1. Qué es, en una frase
Claude Code es un **harness agéntico**: la capa que rodea al modelo, le da herramientas y administra lo que el modelo "ve". El modelo razona; las herramientas actúan. (doc: [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works))

Distinción clave: **el modelo** (Sonnet, Opus, Haiku…) y **el agente** (Claude Code) son cosas distintas. Podés cambiar el modelo sin cambiar el agente (`--model`).

## 2. El bucle agéntico
Tres fases que se mezclan, no son una secuencia fija (doc):
1. **Reunir contexto** (leer archivos, buscar).
2. **Actuar** (editar, correr comandos).
3. **Verificar** (tests, comprobar el resultado).

Cada paso se decide mirando el resultado del anterior. Podés interrumpir en cualquier momento:
- **Esc**: frena la acción en curso y espera tu instrucción.
- Escribir una corrección + Enter: queda en cola y Claude la lee cuando terminen las llamadas en curso.

## 3. Herramientas integradas (cinco categorías, doc)
| Categoría | Qué permite |
|---|---|
| Archivos | leer, editar, crear, renombrar |
| Búsqueda | por patrón, regex en contenido |
| Ejecución | shell, servidores, tests, git |
| Web | buscar, traer documentación |
| Inteligencia de código | errores de tipos, ir a definición (requiere un plugin) |

Además tiene herramientas para lanzar subagentes y para hacerte preguntas.

## 4. Sesiones y ventana de contexto
- Cada mensaje, uso de herramienta y resultado se guarda en un archivo **JSONL** en `~/.claude/projects/`. Eso habilita rebobinar, retomar y bifurcar. (doc)
- Cada sesión está atada al directorio actual. **Cada sesión nueva arranca con la ventana de contexto vacía**: lo único que cruza de una sesión a otra es **CLAUDE.md** y la **memoria automática**. (doc)
- `claude --continue` / `--resume` retoman; `--fork-session` o `/branch` copian el historial a una sesión nueva. (doc)

**Qué llena el contexto:** historial de la conversación, contenido de archivos, salida de comandos, CLAUDE.md, memoria automática, skills cargadas e instrucciones del sistema.

**Cómo se administra** (doc):
- **Autocompactación:** al acercarse al límite resume la conversación. Puede perder instrucciones detalladas del principio. Si un solo archivo es tan grande que el contexto se vuelve a llenar, se detiene tras varios intentos.
- Para controlar qué sobrevive: sección "Compact Instructions" en CLAUDE.md, o `/compact focus on ...`.
- `/context` muestra qué ocupa lugar; `/context all` lo desglosa por herramienta MCP.
- Las definiciones de herramientas MCP se cargan de forma diferida (solo nombres hasta que se usan).
- Los **subagentes** trabajan en su propio contexto y devuelven solo un resumen.

## 5. Checkpoints (rebobinar)
Claude Code saca una foto de los archivos que edita. **Esc dos veces** rebobina. (doc)
- Es independiente de git y sobrevive a retomar la conversación.
- **Solo cubre archivos.** No se pueden deshacer acciones en sistemas remotos (bases de datos, APIs, deploys): para eso están los permisos.

## 6. Modos de permisos (doc)
| Modo | Comportamiento |
|---|---|
| Auto | un clasificador revisa en segundo plano y bloquea lo riesgoso |
| Manual (`default`) | pregunta antes de editar archivos y correr comandos |
| Accept edits (`acceptEdits`) | edita y corre comandos simples de archivos sin preguntar |
| Plan (`plan`) | explora y propone un plan antes de cambiar nada |

En la CLI también existen `dontAsk` y `bypassPermissions` (doc de la CLI).

## 7. Los mecanismos de extensión: cuál usar para qué
Esta es la parte que más se confunde. Resumen de la doc ([Features overview](https://code.claude.com/docs/en/features-overview)):

| Mecanismo | Para qué | Cuándo carga | Costo de contexto |
|---|---|---|---|
| **CLAUDE.md** | reglas y convenciones permanentes | al inicio de sesión | en cada pedido (mantenelo corto, <200 líneas) |
| **Skills** | conocimiento o flujos bajo demanda (`/nombre`) | descripciones al inicio, contenido al usar | bajo |
| **Subagentes** | trabajadores aislados que devuelven un resumen | al lanzarse | aislado del principal |
| **MCP** | conexión a herramientas y datos externos | nombres al inicio, esquemas diferidos | bajo hasta usarse |
| **Hooks** | scripts en eventos del ciclo de vida | al dispararse | cero salvo que devuelvan salida |
| **Plugins** | empaquetan skills, hooks, subagentes y MCP | por sus componentes | por sus componentes |

**Las distinciones que importan** (doc):
- **CLAUDE.md vs skill:** CLAUDE.md siempre está cargado y no dispara flujos; una skill se carga bajo demanda.
- **Skill vs subagente:** la skill agrega contenido a tu ventana; el subagente trabaja en otra y te devuelve un resumen.
- **Hook vs skill/CLAUDE.md:** el hook es **determinístico** (se ejecuta sin que Claude decida). Una regla escrita en CLAUDE.md es un pedido, no una garantía. *Si algo debe cumplirse siempre, va en un hook.*
- **MCP vs skill:** MCP da acceso; la skill enseña a usarlo bien.

**Orden sugerido por la doc para ir sumando:** regla en CLAUDE.md cuando Claude se equivoca dos veces → skill cuando repetís el mismo prompt → MCP cuando copiás datos de un sistema que Claude no ve → subagente cuando una tarea lateral inunda la conversación → hook cuando algo debe pasar siempre → plugin cuando necesitás lo mismo en otro repo.

## 8. Configuración: las capas
Ver detalle de rutas en `referencia.md`. Idea central: hay cuatro ámbitos (gestionado, usuario, proyecto, local) con precedencia, y **las listas se combinan, los valores simples se pisan**.

## 9. Lo que NO es Claude Code
- Tener una regla en CLAUDE.md **no la hace cumplir**: es orientación, no aplicación (doc). Para hacer cumplir: permisos o hooks.
- Una regla de permiso sobre Bash **no es un límite de seguridad** (ver `problemas.md`).
