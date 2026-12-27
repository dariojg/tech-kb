# Conceptos de AGENTS.md y skills

## 1. El problema que resuelve
Le explicaste a tu agente cómo querés que redacte una ficha de problema: qué secciones, qué tono, qué revisar. Al día siguiente, en una conversación nueva, no se acuerda. El agente **empieza cada conversación sin memoria de la anterior** (ver el tema *Contexto*).

Pegar las instrucciones cada vez es tedioso. Y si lo resolvés pegando *todo* lo que podría hacer falta en cada conversación, llenás el contexto con cosas que no se usan ahora, lo que sube el costo y empeora las respuestas. Hay dos herramientas para esto, que resuelven problemas distintos:

| | AGENTS.md | Skill |
|---|---|---|
| Qué es | Instrucciones del proyecto | Una capacidad con pasos, scripts y materiales |
| Cuándo se carga | **Siempre** | **Solo cuando hace falta** |
| Ejemplo | "Respondé en español, no hagas push" | "Cómo armar una ficha de problema" |
| Pregunta que contesta | ¿Cómo se trabaja acá? | ¿Cómo se hace esto? |

Criterio para decidir: si algo debe valer **siempre** en un proyecto, va en AGENTS.md. Si es una tarea que aparece **a veces**, es una skill. Poner una tarea ocasional en AGENTS.md carga el contexto en vano; poner una regla permanente en una skill hace que a veces no se aplique.

## 2. Cómo funciona por dentro
```text
Al arrancar la conversación, el agente carga:
  · AGENTS.md completo                               ← siempre, entero
  · de cada skill, solo nombre + descripción         ← un índice, muy poco

Le pedís: "revisá esta ficha de problema"
  · el agente compara tu pedido con las descripciones
  · coincide con "ficha-de-problema" ─► carga el cuerpo de SKILL.md       ← recién ahora
  · el cuerpo dice "ejecutá scripts/revisar.py" ─► lo ejecuta             ← recién ahora
  · el cuerpo dice "el formato está en references/formato.md" ─► lo lee   ← recién ahora
```
Esa carga por etapas se llama **divulgación progresiva** (sección 5). Es lo que permite tener muchas skills instaladas sin que ocupen espacio en cada conversación.

## 3. AGENTS.md
Un archivo Markdown común, sin campos obligatorios, en la raíz del proyecto:
```markdown
# Proyecto de ejemplo

- Respondé en español rioplatense.
- Antes de cambiar un archivo, explicá en una frase qué vas a hacer.
- No ejecutes `git push`: lo hago yo.
```
Secciones habituales: resumen del proyecto, comandos para compilar y probar, estilo de código, seguridad.

Qué poner: lo que el agente **no puede deducir leyendo el proyecto** y que cambia su comportamiento (convenciones, cosas prohibidas, cómo se prueba). Qué no poner: lo que ya se ve en el código, o textos larguísimos que gastan contexto en cada conversación.

**Archivos anidados:** podés poner otro `AGENTS.md` en una subcarpeta. El agente lee el **más cercano** al archivo que está editando, y lo que le pidas en el chat pasa por encima de todo. Sirve para reglas distintas en partes distintas del proyecto.

Lo leen, entre muchos otros, opencode, Codex, Gemini CLI, Cursor, Zed y VS Code: es un formato abierto, no de una herramienta.

### Con Claude Code
Claude Code lee `CLAUDE.md`. Si no hay ninguno, lee `AGENTS.md`; si hay `CLAUDE.md`, lee ese. Para compartir un único archivo entre herramientas, el `CLAUDE.md` puede importarlo:
```markdown
@AGENTS.md

## Claude Code
Usá el modo plan para los cambios en `src/billing/`.
```
Alternativa: un enlace simbólico `ln -s AGENTS.md CLAUDE.md`, pero la documentación advierte que las herramientas de edición de Claude Code no escriben a través de un enlace simbólico. opencode hace lo inverso: lee `CLAUDE.md` si no encuentra `AGENTS.md`.

## 4. Skill: estructura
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
Es una **carpeta**, no un archivo: la skill puede traer su propio código y sus propios documentos de apoyo.

### Reglas del encabezado (especificación)
| Campo | Obligatorio | Restricción |
|---|---|---|
| `name` | Sí | 1 a 64 caracteres; minúsculas, números y guiones; sin guion al inicio o al final; sin `--`; igual al nombre de la carpeta. |
| `description` | Sí | Hasta 1024 caracteres, no vacía. |
| `license` | No | Nombre de la licencia. |
| `compatibility` | No | Hasta 500 caracteres: requisitos del entorno. |
| `metadata` | No | Pares clave-valor de texto. |
| `allowed-tools` | No | Herramientas preaprobadas, separadas por espacio (experimental). |

Verificado con el validador oficial (`agentskills validate`): un nombre `Mal_Nombre` falla por mayúsculas y guion bajo; sin `description` falla; si el nombre difiere de la carpeta, falla.

## 5. Divulgación progresiva: por qué las skills no saturan el contexto
Un agente podría tener cien skills. Cargarlas completas en cada conversación sería ruinoso. El estándar lo resuelve en tres niveles:
1. **Descubrimiento:** al arrancar solo se cargan `name` y `description` de cada skill (del orden de 100 tokens cada una).
2. **Activación:** cuando la tarea coincide con una descripción, se carga el cuerpo de `SKILL.md` (se recomienda menos de 5000 tokens).
3. **Ejecución:** los archivos de `scripts/`, `references/` y `assets/` se leen solo cuando el cuerpo los menciona.

Consecuencia de diseño, la más importante de esta ficha: **la descripción es lo único que el agente ve para decidir si activar la skill.** Una descripción que diga qué hace *y cuándo usarla* vale más que un cuerpo largo y cuidado: si la descripción no coincide con lo que pedís, la skill nunca se carga y es como si no existiera.

Comparación entre una mala y una buena descripción:
- Mala: `Ayuda con fichas.` (¿qué fichas? ¿cuándo?)
- Buena: `Ayuda a redactar una ficha de problema con cuatro secciones: qué duele, a quién, cómo se resuelve hoy y cómo se sabrá que mejoró. Usar cuando alguien quiera definir un problema propio o revisar una ficha existente.`

Con `agentskills to-prompt` se ve exactamente lo que recibe el agente en el nivel 1:
```xml
<available_skills>
<skill>
<name>ficha-de-problema</name>
<description>Ayuda a redactar una ficha de problema ... Usar cuando alguien quiera definir ...</description>
<location>/ruta/ficha-de-problema/SKILL.md</location>
</skill>
```

## 6. Dónde viven las skills
| Herramienta | Proyecto | Personal |
|---|---|---|
| Claude Code | `.claude/skills/<nombre>/SKILL.md` | `~/.claude/skills/<nombre>/SKILL.md` |
| opencode | `.opencode/skills/<id>/SKILL.md` (también lee `.claude/skills` y `.agents/skills`) | `~/.config/opencode/skills` |

Una skill de **proyecto** viaja con el repositorio y la tiene todo el que lo clone; una **personal** es solo tuya. Claude Code agrega campos propios al encabezado (invocación manual, ejecución en subagente, rutas); esos no son parte del estándar y no funcionan en otras herramientas.

## 7. Scripts: lo que no debe depender del modelo
En el ejemplo, `scripts/revisar.py` verifica que la ficha tenga sus cuatro secciones con contenido. Un modelo puede olvidarse de revisar una; un script no. Probado: sobre la ficha completa dice que está bien, y sobre una incompleta señala lo que falta.

Regla: **lo que se puede comprobar con código, que lo compruebe código.** La skill le indica al agente que ejecute el script y use el resultado. Así combinás lo que el modelo hace bien (entender, redactar, sugerir) con lo que una máquina hace mejor (verificar de forma exacta y repetible).

## 8. Cómo escribir una buena skill
- **Descripción en dos partes:** qué hace y cuándo usarla.
- **Pasos numerados y concretos**; reglas cortas con su razón (el modelo sigue mejor una regla que entiende).
- **Cuerpo breve** (el estándar sugiere menos de 500 líneas); el detalle, en `references/`, que solo se lee si hace falta.
- **Un solo trabajo por skill.** Una skill que hace tres cosas distintas se activa mal.
- **Probar con consignas que deberían activarla y con otras que no.** Una skill que se activa de más es tan molesta como una que no se activa.

## 9. Seguridad
Una skill puede incluir scripts que el agente ejecuta con **tus permisos**. Instalá solo skills que leíste, y revisá sus `scripts/`. Es un vector real: una skill maliciosa es código con acceso a tu máquina, escondido en algo que parece documentación.

## 10. Relación con lo demás del repo
- Skills y subagentes de Claude Code: los conceptos de *Claude Code* y su ejemplo `skill-resumen-diff`.
- opencode lee las mismas skills: *opencode*.
- Un servidor MCP ofrece **herramientas**; una skill ofrece **procedimiento**. Suelen combinarse: la skill dice *cuándo y cómo* usar las herramientas de un MCP (*MCP (Model Context Protocol)*).

## Siguiente paso
Corré `ejemplos/skill-ficha-de-problema/` y hacé `practica.md`.

## Ver también
- [Contexto](../../fundamentos/contexto/README.md)
- [Los conceptos de Claude Code](../claude-code/conceptos.md)
- [Opencode](../opencode/README.md)
- [MCP (Model Context Protocol)](../../protocolos/mcp/README.md)
