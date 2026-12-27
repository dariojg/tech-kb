# Conceptos de skills y AGENTS.md

## 0. El escenario
Le explicaste a tu agente cómo querés que redacte una ficha de problema: qué secciones, qué tono, qué revisar. Al día siguiente, en una conversación nueva, no se acuerda. Pegar las instrucciones cada vez es tedioso y, si hay muchas, llena el contexto con cosas que no hacen falta ahora. Hay dos herramientas para eso, y resuelven problemas distintos: **AGENTS.md** (lo que el agente debe saber siempre sobre tu proyecto) y las **skills** (capacidades que el agente carga solo cuando las necesita).

## 0.1 Cómo funciona por dentro
```text
Al arrancar, el agente lee:
  · AGENTS.md completo                          ← siempre en el contexto
  · de cada skill, solo nombre y descripción    ← poquito

Cuando tu pedido coincide con la descripción de una skill:
  · carga el SKILL.md completo                  ← recién entonces
  · si hace falta, lee archivos de references/ o corre scripts/
```
Esa carga por etapas se llama **divulgación progresiva**. Permite tener muchas skills instaladas sin que ocupen espacio en la conversación: el agente solo "ve el índice" hasta que una skill es relevante. Por eso la **descripción** es la parte más importante de una skill: es lo único que el agente lee para decidir si la usa.

## 0.2 Un recorrido típico
Con el ejemplo `ejemplos/skill-ficha-de-problema/`:
1. La skill tiene un `SKILL.md` con nombre, descripción e instrucciones, un archivo de formato en `references/` y un script `revisar.py`.
2. La validás con el validador de skills.
3. Le pedís al agente "revisá esta ficha": coincide con la descripción, carga la skill y corre el script para comprobar que están todas las secciones.
4. Probás con una ficha completa y con una incompleta y verificás que el script distingue ambas.

## 1. Dos problemas distintos
| | AGENTS.md | Skill |
|---|---|---|
| Qué es | Instrucciones del proyecto | Una capacidad con pasos, scripts y materiales |
| Cuándo se carga | Siempre | Solo cuando hace falta |
| Ejemplo | "Respondé en español, no hagas push" | "Cómo armar una ficha de problema" |
| Pregunta que contesta | ¿Cómo se trabaja acá? | ¿Cómo se hace esto? |

Si algo debe valer **siempre** en un proyecto, va en AGENTS.md. Si es una tarea que aparece **a veces**, es una skill.

## 2. AGENTS.md
Un archivo Markdown común, sin campos obligatorios, en la raíz del proyecto:
```markdown
# Proyecto de ejemplo

- Respondé en español rioplatense.
- Antes de cambiar un archivo, explicá en una frase qué vas a hacer.
- No ejecutes `git push`: lo hago yo.
```
Secciones habituales: resumen del proyecto, comandos de compilación y prueba, estilo de código, seguridad.

**Archivos anidados:** podés poner otro `AGENTS.md` en una subcarpeta. El agente lee el **más cercano** al archivo que edita, y lo que le pidas en el chat pasa por encima de todo.

Lo leen, entre muchos otros, opencode, Codex, Gemini CLI, Cursor, Zed y VS Code.

### Con Claude Code
Claude Code lee `CLAUDE.md`. Si no hay ninguno, lee `AGENTS.md`; si hay `CLAUDE.md`, lee ese. Para compartir un único archivo entre herramientas, el `CLAUDE.md` puede importarlo:
```markdown
@AGENTS.md

## Claude Code
Usá el modo plan para los cambios en `src/billing/`.
```
Alternativa: un enlace simbólico `ln -s AGENTS.md CLAUDE.md`, pero la documentación advierte que las herramientas de edición de Claude Code no escriben a través de un enlace simbólico. opencode hace lo inverso: lee `CLAUDE.md` si no encuentra `AGENTS.md`.

## 3. Skill: estructura
```text
ficha-de-problema/
├── SKILL.md          obligatorio: metadatos + instrucciones
├── scripts/          opcional: código que el agente puede ejecutar
├── references/       opcional: documentación de apoyo
└── assets/           opcional: plantillas y recursos
```
`SKILL.md` es un encabezado YAML y un cuerpo en Markdown:
```markdown
---
name: ficha-de-problema
description: Ayuda a redactar una ficha de problema ... Usar cuando alguien quiera definir un problema propio.
---
# Ficha de problema
...
```

### Reglas del encabezado (especificación)
| Campo | Obligatorio | Restricción |
|---|---|---|
| `name` | Sí | 1 a 64 caracteres; minúsculas, números y guiones; sin guion al inicio o al final; sin `--`; igual al nombre de la carpeta. |
| `description` | Sí | Hasta 1024 caracteres, no vacía. |
| `license` | No | Nombre de la licencia. |
| `compatibility` | No | Hasta 500 caracteres: requisitos del entorno. |
| `metadata` | No | Pares clave-valor de texto. |
| `allowed-tools` | No | Herramientas preaprobadas, separadas por espacio (experimental). |

Verificado con el validador oficial: un nombre `Mal_Nombre` falla por mayúsculas y guion bajo; sin `description` falla; si el nombre difiere de la carpeta, falla.

## 4. Divulgación progresiva: por qué las skills no saturan el contexto
Un agente podría tener cien skills. Cargarlas completas en cada conversación sería ruinoso (ver `fundamentos/contexto/`). El estándar lo resuelve en tres niveles:
1. **Descubrimiento:** al arrancar solo se cargan `name` y `description` de cada skill (del orden de 100 tokens cada una).
2. **Activación:** cuando la tarea coincide con una descripción, se carga el cuerpo de `SKILL.md` (se recomienda menos de 5000 tokens).
3. **Ejecución:** los archivos de `scripts/`, `references/` y `assets/` se leen solo cuando el cuerpo los menciona.

Consecuencia de diseño: **la descripción es lo único que el agente ve para decidir si activar la skill.** Una descripción que diga qué hace *y cuándo usarla* vale más que un cuerpo largo. Con `agentskills to-prompt` se ve exactamente lo que recibe el agente en el nivel 1:
```xml
<available_skills>
<skill>
<name>ficha-de-problema</name>
<description>Ayuda a redactar una ficha de problema ... Usar cuando alguien quiera definir ...</description>
<location>/ruta/ficha-de-problema/SKILL.md</location>
</skill>
```

## 5. Dónde viven las skills
| Herramienta | Proyecto | Personal |
|---|---|---|
| Claude Code | `.claude/skills/<nombre>/SKILL.md` | `~/.claude/skills/<nombre>/SKILL.md` |
| opencode | `.opencode/skills/<id>/SKILL.md` (también lee `.claude/skills` y `.agents/skills`) | `~/.config/opencode/skills` |

Claude Code agrega campos propios al encabezado (invocación manual, ejecución en subagente, rutas). Esos no son parte del estándar.

## 6. Scripts: dónde poner lo que no debe depender del modelo
En el ejemplo, `scripts/revisar.py` verifica que la ficha tenga sus cuatro secciones con contenido. Un modelo puede olvidarse de una; un script no. Regla: **lo que se puede comprobar con código, que lo compruebe código**, y la skill le dice al agente que lo ejecute.

## 7. Cómo escribir una buena skill
- Descripción en dos partes: qué hace y cuándo usarla.
- Pasos numerados y concretos; reglas cortas con su razón.
- Cuerpo breve (el estándar sugiere menos de 500 líneas); el detalle, en `references/`.
- Un solo trabajo por skill.
- Probar con consignas que **deberían** activarla y con otras que **no**.

## 8. Seguridad
Una skill puede incluir scripts que el agente ejecuta con tus permisos. Instalá solo skills que leíste, y revisá sus `scripts/`. Es un vector real: una skill maliciosa es código con acceso a tu máquina.

## 9. Relación con lo demás del repo
- Skills y subagentes de Claude Code: `agentes/claude-code/conceptos.md` y su ejemplo `skill-resumen-diff`.
- opencode lee las mismas skills: `agentes/opencode/`.
- Un servidor MCP ofrece **herramientas**; una skill ofrece **procedimiento**. Suelen combinarse: la skill dice cuándo y cómo usar las herramientas de un MCP.

## Siguiente paso
`ejemplos/skill-ficha-de-problema/`.
